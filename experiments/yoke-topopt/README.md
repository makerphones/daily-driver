# Yoke topology-optimization spike (EXPLORATORY — do not merge to main)

Branch: `spike/yoke-topopt`. This whole directory is a spike. It is **not** part
of the build pipeline, has its **own** `requirements.txt`, and produces **no
part** — only a 2D density picture to eyeball where material wants to be in the
yoke arm.

## TL;DR — go/no-go

**No-go on `dl4to` / `dl4to4ocp`.** Full reasoning in `docs/DESIGN-LOG.md`. In short:

- `dl4to4ocp` (the tool named in the task) **does not exist** — no PyPI project,
  no GitHub repo.
- `dl4to` is git-only (no installable PyPI release), v0.0.1 research code, and
  pulls a **multi-GB stack** (`torch`, `vtk`, `pyvista==0.38.1`, `scikit-image`,
  `plotly`, `pandas`). Its output is a **voxel density field, not B-rep** — it
  can't be reconciled with our printability rules (3 mm walls, ≤45° overhangs,
  stress along layer lines) without a mesh→surface→solid step this project
  deliberately doesn't do (the standing no-render→engineered-CAD boundary).
- The yoke is lightly loaded (≈5 N headband clamp), so it's stiffness- and
  print-orientation-driven, not mass-minimization-driven — the thing TO is best at
  isn't the binding constraint here.

So: don't bring in dl4to. If TO guidance is ever wanted, a **light numpy/scipy
SIMP** (this script) is the right weight — a shape hint to hand-author from, never
a pipeline dependency, never auto-CAD.

## What's here

- `topopt_yoke.py` — a classic SIMP topology optimizer in **pure numpy** (no
  torch), with the yoke load case (pivot eye loaded, hub/top fixed). Writes
  `yoke_topopt.png`.
- `requirements.txt` — `numpy` + `matplotlib` only. **Never promote to the repo
  requirements.**
- `yoke_topopt.png` — the eyeball output.

## Run

```bash
# from the repo root, with the dev venv active
python experiments/yoke-topopt/topopt_yoke.py
```

## Reading the result

Material (dark) concentrates along the **outboard load path** from the loaded
pivot eye up to the fixed hub, voiding the inboard side — i.e. a uniform straight
bar carries material where it isn't structurally needed. A useful *hint* for an
eventual hand-authored yoke form pass (thin/relieve the inboard side, keep the
outboard spar), not a part and not a validated FEA — it's 2D, coarse, and
schematic by design.
