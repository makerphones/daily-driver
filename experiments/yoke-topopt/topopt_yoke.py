# SPDX-FileCopyrightText: 2026 Jamey Warren
# SPDX-License-Identifier: MIT

"""
Yoke topology-optimization SPIKE — classic SIMP, pure numpy (NO torch, NO dl4to).

EXPLORATORY / branch-isolated. This is NOT part of the build pipeline and does not
produce a part — it produces a 2D density picture to EYEBALL where material wants
to be in the yoke arm, as a sanity check on the current solid wishbone.

Why numpy-SIMP and not dl4to: the go/no-go (DESIGN-LOG) found "dl4to4ocp" doesn't
exist and dl4to drags a multi-GB torch/vtk stack to emit a voxel density field
(not B-rep). A 2D SIMP in ~100 lines of numpy gives the same eyeball value here
with zero new dependency footprint. Either way the output is a SHAPE HINT to
hand-author in CadQuery, never an auto-generated part (the project's standing
no-render→CAD boundary).

LOAD CASE (schematic, documented — not a validated FEA):
  Design domain = the side elevation of one fork arm, pivot eye at the bottom,
  hub/headband attachment along the top.
    - Support: the TOP edge is fixed (the slider/bow holds the hub).
    - Load: the headband CLAMP FORCE (spring pushing the cup onto the head,
      ~5 N/side, ESTIMATE) reacts at the PIVOT eye, modelled as a unit load at the
      bottom outer corner (down + inward). SIMP topology is load-MAGNITUDE
      invariant, so a unit load gives the right layout; the ~5 N is for context.

Run:  python experiments/yoke-topopt/topopt_yoke.py
Out:  experiments/yoke-topopt/yoke_topopt.png
"""

import os
import numpy as np
import matplotlib
matplotlib.use("Agg")  # headless, like render.py — no display/GL
import matplotlib.pyplot as plt

OUT = os.path.join(os.path.dirname(__file__), "yoke_topopt.png")


def _KE():
    """8x8 plane-stress Q4 element stiffness (E=1, nu=0.3) — standard 88-line."""
    E, nu = 1.0, 0.3
    k = np.array([0.5 - nu / 6, 0.125 + nu / 8, -0.25 - nu / 12, -0.125 + 3 * nu / 8,
                  -0.25 + nu / 12, -0.125 - nu / 8, nu / 6, 0.125 - 3 * nu / 8])
    return E / (1 - nu ** 2) * np.array([
        [k[0], k[1], k[2], k[3], k[4], k[5], k[6], k[7]],
        [k[1], k[0], k[7], k[6], k[5], k[4], k[3], k[2]],
        [k[2], k[7], k[0], k[5], k[6], k[3], k[4], k[1]],
        [k[3], k[6], k[5], k[0], k[7], k[2], k[1], k[4]],
        [k[4], k[5], k[6], k[7], k[0], k[1], k[2], k[3]],
        [k[5], k[4], k[3], k[2], k[1], k[0], k[7], k[6]],
        [k[6], k[3], k[4], k[1], k[2], k[7], k[0], k[5]],
        [k[7], k[2], k[1], k[4], k[3], k[6], k[5], k[0]]])


def topopt(nelx=60, nely=30, volfrac=0.4, penal=3.0, rmin=2.4, n_iter=45):
    KE = _KE()
    ndof = 2 * (nelx + 1) * (nely + 1)

    # element -> 8 dof map (standard 88-line ordering)
    edof = np.zeros((nelx * nely, 8), dtype=int)
    for elx in range(nelx):
        for ely in range(nely):
            el = ely + elx * nely
            n1 = (nely + 1) * elx + ely
            n2 = (nely + 1) * (elx + 1) + ely
            edof[el] = [2 * n1, 2 * n1 + 1, 2 * n2, 2 * n2 + 1,
                        2 * n2 + 2, 2 * n2 + 3, 2 * n1 + 2, 2 * n1 + 3]

    # density filter weights H (cone of radius rmin)
    H = np.zeros((nelx * nely, nelx * nely))
    for i in range(nelx):
        for j in range(nely):
            e1 = j + i * nely
            for ii in range(max(i - int(rmin), 0), min(i + int(rmin) + 1, nelx)):
                for jj in range(max(j - int(rmin), 0), min(j + int(rmin) + 1, nely)):
                    e2 = jj + ii * nely
                    H[e1, e2] = max(0.0, rmin - np.hypot(i - ii, j - jj))
    Hs = H.sum(1)

    # supports: whole TOP edge fixed (hub / headband attachment)
    top_nodes = np.array([(nely + 1) * elx for elx in range(nelx + 1)])
    fixed = np.r_[2 * top_nodes, 2 * top_nodes + 1]
    free = np.setdiff1d(np.arange(ndof), fixed)

    # load: unit force at the pivot eye (bottom outer corner): down + inward
    F = np.zeros(ndof)
    eye = (nely + 1) * nelx + nely        # bottom-right node
    F[2 * eye + 1] = -1.0                 # downward
    F[2 * eye] = -0.4                     # slight inward component

    Emin, E0 = 1e-9, 1.0   # modified SIMP: void keeps a tiny stiffness (no singular K)
    x = np.full(nelx * nely, volfrac)
    for it in range(n_iter):
        E = Emin + x ** penal * (E0 - Emin)
        K = np.zeros((ndof, ndof))
        for el in range(nelx * nely):     # dense assembly (small grid → fine)
            ed = edof[el]
            K[np.ix_(ed, ed)] += E[el] * KE
        U = np.zeros(ndof)
        U[free] = np.linalg.solve(K[np.ix_(free, free)], F[free])

        ce = np.einsum("ej,jk,ek->e", U[edof], KE, U[edof])
        c = float((E * ce).sum())
        dc = -penal * x ** (penal - 1) * (E0 - Emin) * ce
        dc = (H @ (x * dc)) / Hs / np.maximum(1e-3, x)   # sensitivity filter

        # optimality-criteria update
        l1, l2, move = 0.0, 1e9, 0.2
        while (l2 - l1) / (l1 + l2 + 1e-9) > 1e-3:
            lmid = 0.5 * (l1 + l2)
            xnew = np.clip(x * np.sqrt(-dc / lmid), x - move, x + move)
            xnew = np.clip(xnew, 0.0, 1.0)
            if xnew.mean() > volfrac:
                l1 = lmid
            else:
                l2 = lmid
        ch = float(np.abs(xnew - x).max())
        x = xnew
        if it % 5 == 0 or it == n_iter - 1:
            print(f"  it {it:2d}  compliance {c:8.2f}  vol {x.mean():.3f}  change {ch:.3f}")
        if ch < 0.01:
            print(f"  converged at it {it}")
            break

    return x.reshape(nelx, nely).T


def main():
    print("Yoke TO spike — pure-numpy SIMP (no torch / no dl4to)\n")
    rho = topopt()
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.imshow(-rho, cmap="gray", interpolation="bilinear", origin="upper")
    ax.set_title("Yoke arm — SIMP material layout (eyeball only, not a part)", fontsize=10)
    ax.set_xlabel("hub/top fixed · pivot eye loaded at bottom-right · vol≈0.4")
    ax.set_xticks([]); ax.set_yticks([])
    fig.tight_layout()
    fig.savefig(OUT, dpi=130)
    print(f"\nwrote {OUT}")


if __name__ == "__main__":
    main()
