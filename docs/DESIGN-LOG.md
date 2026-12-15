# Daily Driver — Design Log

For an open design, the log *is* part of the product. Every decision, every
measurement, every iteration goes here so anyone can follow the reasoning, not
just the result. Newest entries at the top.

---

## 2026-12-14 — Driver switched to the 50 mm Peerless; a ring takes a 40 mm driver

Maker's call: build around the **Peerless by Tymphany HPD-50N25PR00-32** (50 mm, 32 Ω), which is in stock at
DigiKey in quantity, and keep the option of a good 40 mm driver later. His words: *"let's switch it but could we
build it so that it could also accommodate a 40mm if we find a good option?"*

**Driver numbers** come from the Rev1 product sheet (printed June 2024): Ø50 +0/−0.2 frame (set 49.9), 7 ±0.1 body,
10 ±0.2 overall with the rear magnet cup (so magnet depth 3), flat front face (dome proud 0), Xmax 1.1 used as the
forward excursion. Diaphragm 45 mm is calculated from Sd 15.9 cm². The magnet diameter is not dimensioned: 34 is
scaled off the drawing, an ESTIMATE to measure. The 40 mm reference numbers stay in the params comments.

**How the 40 mm fits:** the adapter ring now copies the 50 mm driver's envelope (OD = `driver_od`, height =
`driver_body_depth`, both derived), so it drops into the same baffle recess and the same clamp holds it. The 40 mm
driver (39.5 MEASURED) sits in the ring's back pocket on a 2 mm front ledge; the pocket depth (5.0) matches its
body. The clamp's open centre went from Ø34 to Ø38: it clears the ~34 Peerless magnet and still overlaps the
39.5 driver's rim, so one baffle and one clamp hold either driver. New hard checks: ring pocket depth, clamp
catches the 40 mm rim, clamp clears the magnet.

**Not acoustically neutral:** the ring puts the 40 mm diaphragm 2 mm further back and adds a step in front of it.
Measure each driver in its own setup; don't assume the tuning carries over.

**Also:** the driver mockup no longer builds a dome when `driver_dome_proud` is 0 (it failed on a zero-height cone).

Gate: PASS, 0 hard, 0 soft. Build: 17/17. Nothing printed; nothing ordered.

**To measure when the Peerless arrives:** magnet diameter, front face (really flat?), whether the rear tuning
paper sits inside the clamp's Ø38 opening, and the true OD against the 49.9 seat.

---

## 2026-06-28 — Cup back: CONVEX DOMED form (was cylinder + plain roundover)

Maker: the cup wall→back transition is abrupt/clunky (a straight cylinder meeting the flat grille face via
a single 5.5 mm roundover). Wants it rounder/more stylish — the DT880 / Denon D-series family. Picked a
"blend leaning convex": sleek + convex as much as possible, a flat face where needed (grille), built so the
closed Studio clone shares it (the open DD and closed Studio share yoke/slider/headband; the cup may differ
but stays in the family).

**Done (`parts/cup.py` step 1 + params):** replaced the cylinder + roundover with a CONVEX DOMED back. The
front stays a CYLINDER (pad seat + void + pivot bosses); the rear `cup_dome_height` (12 mm) flows into a
convex dome — a sin-profile LOFT bulging from the OD at the dome top inward to a FLAT grille face of
`cup_back_face_radius` (35 mm) at the back, where the open grille / closed-back ports sit. `cup_back_round`
2.5 softens the dome→flat edge.

**Geometric CAP (surfaced, not silently resolved):** the dome height is limited to ~13 mm by the ⌀78 void —
above that the wall over the void thins below ~3 mm. So this is a clear, refined convex dome (rounds the
rear ~half) but NOT a full Denon bulge. For a fuller dome (the closed Studio) the lever is a thicker back
band or a smaller cup ID — flagged for that pass. **Build note:** the loft must be `ruled=True`; a smooth/
spline loft OVERSHOOTS and balloons the dome (x ballooned to ±84 before the fix).

**Closed Studio clone setup:** the SAME domed cup serves both — `cup_open_back=False` drops the grille and
puts the tuning ports on the same flat back face. So the Studio is a near-trivial clone (close the back +
its baffle tweaks), as the maker wanted; yoke/slider/headband are shared untouched.

Gate **0/0** (cup a single valid solid; pivot-tilt-clearance holds), build 17/17. On BETA — maker reviews
before promote. NB the earlier cup_depth 30→20 (shallow) change is ALSO beta-only (pushed after the last
promote) — both ride together.

## 2026-06-28 — Earcup SHALLOWER (cup_depth 30→20, DT880/770 reference) — sleeker + lighter

Maker (planning the eventual closed-back Studio clone): the earcup is too deep. Measured a **DT880**
(same cup as the closed **DT770**): interior depth ~**0.8 in ≈ 20 mm**. A Denon D2000 is even shallower
(but wider / semi-closed). His planar-closed experience: thinner sounded better. Wants sleek + light but
"enough chamber for tuning" on the closed version.

**Investigation (what's limiting the sound):** the FRONT cavity (pad depth, 68 cc) is the dominant bass
*pressure chamber* and is UNCHANGED by shaving the back. The REAR cavity (cup interior) is the closed-back
*air spring* — at 143 cc it was generous (well past the knee for a 40 mm driver), so shaving it is
low-risk for bass; it modestly stiffens the rear spring (∝ 1/V). For the OPEN-back default the rear is
vented, so shaving is essentially free acoustically; the rear volume only really matters for the closed
Studio clone.

**Decision:** `cup_depth` **30 → 20 mm** (≈ the measured DT880/770 interior — a proven closed chamber).
Rear cavity **143 → 96 cc** (still healthy for tuning), `cup_total_height` **36 → 26 mm** — sleeker, less
material/weight. Benefits both the open Daily Driver and the closed Studio clone (one shared param).

**Ripple (all auto-tracked, gate 0/0):** `baffle_seat_z` 30.5→20.5 (baffle bosses shorter; gate
boss-height 24.5→14.5, still ≥ insert 6). `pivot_boss_z` 22→17 (pivot sits at the cup's mid-depth, so a
shallower cup pulls it inboard) → the worn pose goes a touch more COMPACT: band 6.49→**6.30 in**, junction
tilt 6.9→5.4°, rod extension 4.1→2.9 mm — still lands within post travel, junction still parallel.

**MEASUREMENT-GATED / could go thinner:** 18 mm (rear 86 cc) is available if the maker wants it sleeker,
but I anchored to the DT880/770 number (a dynamic-driver closed reference; planars are far less rear-
volume-sensitive). The real floor needs the driver **Fs/Qts/Vas** measured. ID/OD of the cup are NOT
changed (maker: not needed). On BETA — maker reviews before promote.

## 2026-06-28 — Baffle venting → HOLES + 4 hot-dog paper strips; common-40 mm driver assumptions

Maker on the arc-slot venting: the big open slots will be hard to glue paper onto consistently. Prefer a
**series of HOLES** covered by **separate ARC STRIPS** of acoustic paper ("hot dogs") instead of one
annular piece — cut more strips from a sheet with less waste. **Four** strips (not three) so they sit
between the 4 mounting screws and don't weaken them. Also: pick **common 40 mm-driver assumptions** for
now (real test drivers measured later).

**Venting redesign (`parts/baffle.py`):**
- The 3 arc-slots → **4 "hot-dog" zones** centred at 0/90/180/270 (BETWEEN the 4 screws at 45/135/…, so
  the screw bosses keep strength), each a shallow front DEPRESSION holding one glued **acoustic-paper
  arc strip** over a **series of round holes** (⌀3.5, pitch 6) through the ring. Holes auto-**skip** any
  that cross a clamp standoff (0/120/240) — 3 dropped, logged. New params `baffle_vent_strip_count/
  _strip_half/_hole_diameter/_hole_pitch`; the arc-slot params are gone.
- `gate.py`: the clamp↔vent check → **`vent-strips-clear-screws`** (strips clear the 45° screw spacing by
  10.1°). Assembly paper viz + BOM updated to **4 strips/ear** (low-waste cut).

**Common-40 mm driver ASSUMPTIONS (`params.py`):** the dome/diaphragm figures are now set to the typical
consumer 40 mm range as deliberate placeholders until the real test drivers are measured — notably
`driver_dome_excursion` **1.0 → 0.5** (common one-way Xmax ~0.3–0.6; 1.0 was conservative). That drops
the dome stack, so the **driver/guard HUB thins 6 → 5.5 mm** (still dome-gated; re-measure to reclaim
more). `driver_od`/body_depth stay MEASURED. Knock-on: the cup's baffle bosses grow 0.5 mm (baffle seats
higher) — gate boss-height 24.0→24.5, still PASS.

Build **17/17**, gate **0 HARD / 0 SOFT** (manifold:baffle = 1 valid solid). design-spec + BOM updated.
On BETA — maker reviews before promote.

## 2026-06-28 — Baffle: stepped (thinner) plate + OPEN arc-slot venting + acoustic-paper recess

Maker: the baffle plate looks too thick; keep material for the driver mount + grille but slim the
plate. Also reconsider the front venting — modern open-backs run this area MORE OPEN with an acoustic
paper/mesh setting the resistance, not a few small holes. Plan for gluing acoustic paper to the OUTSIDE
of the baffle (where it meets the pad), cut to a small depression in the faceplate. (Approved: do it all
together, arc-slots + ribs, mind FDM printability.)

**Diagnosis:** the 6 mm was only justified in the CENTRAL driver/guard zone — it's dome-gated there
(recess 1 + dome 1.5 + excursion 1 + clearance 0.5 + guard 1.5 + setback 0.5 = 6). The outer ring
(r17→r38.5, ~21 mm wide) was solid 6 mm for no reason — that was the bulk. Old front venting was tiny:
6 × ⌀2 = **19 mm²**.

**Done (one coherent baffle v0.4 — `parts/baffle.py`):**
- **STEPPED thickness:** full-thickness driver/guard **HUB** (`baffle_hub_radius` ≈ 24, kept at 6 mm —
  still dome-gated; flag: measuring a shallower real dome could reduce it) + a **thinned outer RING**
  (`baffle_ring_thickness` 4 mm, FRONT recessed). Back face stays flat (driver-mount + print bed). Sheds
  bulk, keeps stiffness (bolted rim + ribs + hub). Screw counterbores now reference the ring front.
- **OPEN arc-slot venting:** the 6 holes → **3 big ARC-SLOTS** (one centred between each pair of clamp
  standoffs, at 60/180/300), with the **3 standoff SECTORS** (0/120/240) left solid to host the bosses
  and tie hub↔rim. Open area **≈ 642 mm² (34× the old 19)**, parametric (`baffle_vent_sector_half` /
  `_slot_gap` / zone radii). Exact open area / paper grade = MEASUREMENT-GATED.
- **Acoustic-paper recess:** a shallow **front DEPRESSION** (`baffle_paper_recess_depth` 0.8) over the
  vent zone; the slots open up into it; a glued acoustic **paper/mesh** disc (annular, around the guard)
  sits in it flush and sets the back→front resistance. Added as a viz layer (`paper_R/L`, FOAM-tan) in
  the assembly + manifest "acoustic" group + a BOM line; grade TBD-measured.
- **Printable (back-face-down, unchanged):** every new recess (ring front, depression, slots) opens
  UPWARD; guard spokes still bridge fine; ribs/sectors ≥ FDM minimums.

`gate.py`: the old round-hole clamp↔vent check is replaced with an arc-slot one (slots at 60/180/300
clear the standoffs at 0/120/240 by 10.3°). Gate **0 HARD / 0 SOFT**, baffle is a single valid solid,
build **17/17**. (The viewer's "Acoustic paper" toggle label is a WEBSITE change — separate commit.)
On BETA — maker reviews before promote.

## 2026-06-28 — Pivot moved FORWARD (toward the head) — tighter, more compact fit

Maker: would moving the yoke↔earcup attachment closer to the head improve the fit? It does — so moved it
in. The pivot bosses sat at the cup MID-depth (z=18, balanced); they now sit **+4 mm forward** (toward the
pad/head side, z=22) via new param `pivot_boss_forward`. `pivot_boss_z = cup_total_height/2 + forward`.

Effect: the cup FRONT→pivot offset drops (18→14), so the cup pivot — and with it the whole yoke→slider→band
junction — pulls **inboard**: cup-pivot x 105.5→101.5 (M). The band tightens **6.64→6.49 in** dia and the
junction tilt eases **9.8°→7.9°** (band enters the slider closer to straight), the assembly hugs the head
more, and the clamp line runs more directly into the head. Still lands (float 0); rod extension 6.8→5.0 mm
(still visible). Capped at +4: the Ø12 boss then spans z[16,28], clearing the baffle seat (z=30) + front
flange (z=34).

`assembly.py` Xe_cup now uses the real front→pivot offset (`cup_total_height − pivot_boss_z`), not pbz
(only equal at mid). Build **17/17**, gate **0/0** (pivot-tilt-clearance still PASS: cup∩yoke +20% bound
holds at the new pivot). GLB + cup/asm renders regenerated. On BETA — maker to review before promote.

## 2026-06-28 — Reference head: shorter neck (bust cut) so the viewer ground stops chopping it

Maker: in the 3D viewer the "ground" (the soft contact-shadow blob) parked at the bottom of the EARCUPS,
so toggling the reference head on put the ground through the middle of the head (the head hangs well
below the cups). Wanted the ground moved so the head isn't chopped — neck shortened a bit, ground just
below the chin.

- **head_reference.py (this repo):** the NECK stub is now SHORT — a bust cut ending just below the chin
  (neck bottom global ≈ −123 mm, ~10 mm under the chin/jaw at −113; was a long stub to −158). Crown +129,
  ears at 0 unchanged. VIZ-only, gate untouched. Build 17/17, gate 0/0, GLB + worn poster regenerated.
- **parts-viewer.js (WEBSITE repo, separate commit):** the contact shadow now parks at the bottom of the
  VISIBLE model, not the fixed real-parts bottom — at the earcups with the head OFF (unchanged default),
  and at the head's neck-bottom (just below the chin) when the head is toggled ON. So the ground never
  cuts through the head, in either state. (`placeShadow()` recomputes on every visibility toggle.)

NB the viewer/ground lives in the website (the daily-driver repo only produces the GLB + manifest); this
needed a change in BOTH repos. Maker confirms on the live beta page.

## 2026-06-28 — Worn pose: FULL earpad + clamp contact + rods extended (pad-burial bug fixed)

Maker on the worn render: (1) drop the compressed half-depth earpad, show the FULL pad; (2) the arc
still looks too extended / "no clamping force" — make it look like a real headphone gripping the head;
(3) the yoke extension rods should show some extension.

Found these are mostly ONE bug: the height solve landed the bow's metal APEX *directly on the crown*,
which crushed the 8 mm headband pad to nothing AND bottomed the slider (rods fully retracted). The pad
belongs BETWEEN the band and the head, so the band must ride a pad-thickness ABOVE the crown.

**Changes (pose + viz only — no printed geometry):**
- **FULL-depth earpad** shown (`make_earpad(earpad_depth)`, 24 mm) instead of the stubby 12 mm. Repurposed
  `earpad_worn_depth` 12→**14** = the worn SEATED-CONTACT gap (cup-front→head); the full pad then
  COMPRESSES `earpad_depth − 14 ≈ 10 mm` (~42%) into the head = the **clamp contact** (the "clamping
  force" look — a real pad squished on the head, not a loose stubby one).
- **Band rides on the pad:** apex now targets `crown + headband_pad_thickness`. The pad rests on the
  crown (was buried), and lifting the band raises the slider → the posts show **~7 mm of rod extension
  on M** (more on L), so the cups visibly hang on extended rod (the maker's note). Junction stays
  parallel (post ∥ band 0.00°), band 6.6 in dia.

Per head (worn): S 6.5 in / rod 0 (small head bottoms, pad bridges) · **M 6.6 in / rod 6.8 mm** · L 6.7
in / rod 14.8 mm. All within post travel. Build **17/17**, gate **0 HARD / 0 SOFT**. GLB regenerated.

**Floor noted (honest):** the worn band can't go below ~6.5–6.6 in dia — it has to span the head + the
cup/pad stack; the 5 in rest circle is the OFF-head state (cups touching). Tighter than this needs a
SMALLER cup (the 91 mm/4 in cup pins a tall yoke). Flagged to the maker as the next lever if they want
more clamp/tighter still. Maker confirms on the live beta page.

## 2026-06-28 — Junction FIXED by TILTING the post chain to the band (option b dropped)

The maker pushed back on the queued option-b (verticalise the prongs) with the real Beyer band in hand
+ a flat-lay photo, and REVERSED the approach. Two observations, one root cause:

1. **The worn arc was too EXTENDED.** At rest the band is a tight 5 in circle (R 63.5, ~213°, ends
   curling to near-vertical). The old worn pose flexed it flat to **R 98 (7.7 in dia)** to spread the
   cups — looked nothing like the real part.
2. **The slider face shouldn't be vertical.** "The ends of the band are parallel to the slider face,
   there are no bends in the headband other than the arc." So verticalising the prongs (a bend) was
   wrong — the band is a PURE ARC and the *slider* must meet it at the band's natural end angle.

Maker's mechanism, locked: **WIDTH is taken by the bow SPRING (its flex); HEIGHT by the slider POST
(travel).**

**ROOT CAUSE:** the old pose put the band end at the cup-stack x (±91.5) with a VERTICAL post, so the
uniform arc crossed the vertical clamp recess at its tangent (~21° at M) — the visible angle.

**FIX (pose-only — no printed geometry changed):** TILT the whole yoke+post+slider chain by the band's
end-tangent angle `psi` about the cup pivot (the cup swivels to stay flat on the ear). A pure arc's end
tangent equals its end param angle, so tying the post tilt to the tangent makes the post (and thus the
clamp face, recess, inserts, cover, all built in the slider frame) **parallel to the band end** by
construction — `arc_worn = 180 − 2·psi`, `R = L/(2·rad(90−psi))`. `psi` is solved (bisection in
`assembly.py`) so the bow's prong-tip hole lands on the rotated clamp hole with the apex on the crown.

Tilting also pulls the band ends INBOARD, which **tightens the arc back toward rest** — fixing both
complaints at once:

| head | tilt psi | worn R | (was) | lands |
|---|---|---|---|---|
| S | 8.1° | 6.5 in dia | 7.2 | +8.6 mm float, pad bridges (small head bottoms out) |
| **M** | **9.5°** | **6.6 in** | **7.7** | **+1.6 mm float, 8 mm pad bridges** |
| L | 10.9° | 6.7 in | 8.4 | lands flush |

Verified: posed post-axis ∥ band end tangent to **0.0°**; bow prong hole lands on the slider insert
within **0.26 mm**. **`slider.py` and `bow.py` geometry are UNCHANGED** — only the assembly POSE moved,
so the printed parts (and the gate) are untouched. Build **17/17**, gate **0 HARD / 0 SOFT**. GLB +
`daily-driver.groups.json` regenerated (manifest contract unchanged); junction/worn renders show the
band meeting the clamp parallel. NB `params.bow_worn_radius` (78, ESTIMATE) is now superseded by the
tilt-derived `R_worn` (~84 at M) for the pose — left as-is (only feeds the descriptive gate check +
`ear_half_spacing` helper now). Maker confirms the 3D viewer on the live beta page.

## 2026-06-27 — Assembly sequence written (`docs/ASSEMBLY.md`)

Sixth readiness-batch item. Wrote the canonical **build order**, grounded in the real interfaces +
the BOM part numbers: Stage 0 all heat-sets first → driver+front-gasket+clamp ring → baffle+damping
felt into the cup → cup↔yoke **pivot washer-stack** `[head|wave|nylon|eye|nylon|boss]` (the friction
hinge) → **shoe-drops-in-before-the-post** → post/slider/8-32 knob → bow sandwich → cable/pads/measure.
The order is chosen so nothing traps a part you still need to reach and every screw threads into an
already-seated insert. The doc also names itself as the **explode tool's intended step order**.

Remaining item-6 polish (parked, both "as we go" per the maker): draw the washer stack in the assembly
render, and refine the explode to step through the ASSEMBLY.md stages + keep parts in frame.

## 2026-06-28 — Junction parallel-angle: ANALYSIS + plan for verticalised bow prongs (option b)

Pinned down the angle precisely. The slider's band RECESS (slider.py) is a VERTICAL slot — a box cut
in the lozenge's −Y face, `bow_width+1` along X, `rec_d` (≈band thickness) along Y, spanning Z; the two
M3 inserts enter along +Y (the clamp normal). After T_yoke the recess is vertical in global Z, width
along Y, shallow along X. The BOW is a UNIFORM ARC (bow.py), so at the worn radius its prong leaves at
the arc TANGENT (~21° off vertical at M) — tangent-vs-vertical = the visible angle.

**FIX (option b, maker-approved) — verticalise the bow prong ends.** Plan for the next pass:
1. **bow.py:** split the developed length — `L_arc = bow_developed_length − 2·Lp` (Lp ≈ `bow_endtab_length`).
   Build the ARC over the crown with L_arc, then at each arc end add a STRAIGHT VERTICAL prong (a band
   segment: thickness `bow_thickness` along X, width along Y, length Lp along −Z). Move the prong-tip
   HOLE onto the vertical prong, drilled along X (matching the +Y/clamp-normal inserts). A ~21° kink at
   the arc→prong junction = the band bending to vertical at the slider (real headbands do this).
2. **assembly.py worn-pose:** the ARC flexes so its ends land at ±Xe (bow_radius_for_ear_half on L_arc);
   the vertical prongs hang DOWN from the arc ends to the slider clamp; recompute `zh` (hole now on the
   prong, lower) and the slider_z / cup attachment so the cup hangs at the prong base. The slider's
   vertical recess then receives the vertical prong PARALLEL.
3. Size the recess (`rec_d`, width) so the parallel prong seats fully (the "sufficient cutout").
4. Build + RENDER-iterate (the OCC arc+prong union + the kink will need a couple of passes).

NOT done in-session (it's a real bow + worn-pose rework needing render iteration, deferred from the tail
of a very long session). The bigger retaining block + recessed screws (below) ARE done + live.

## 2026-06-28 — Band↔slider junction: bigger retaining block + recessed screws (parallel-angle TBD)

Maker flagged the band↔slider junction: the steel band comes in at an ANGLE (not parallel to the
slider/block faces), the screws need recessed heads, the retaining block should be bigger to hold the
band, and there should be sufficient cutout for the metal.

**DONE:**
- **Bigger retaining block** (`headband_clamp.py`): the cover now matches the slider LOZENGE perimeter
  (X40×Z18 vs lozenge 44×22, a 2 mm margin — was grip-only −6 mm / partial height), centred on the
  barrel mid like the lozenge, so it grips the band over the full block.
- **Recessed screw heads:** cover thickened 3→5 mm + the two M3 holes **counterbored** (⌀6.2 × 2.6 deep)
  from the head side so nothing stands proud. New params `slider_clamp_cover_margin/_cbore_diameter/_cbore_depth`.
- Build 17/17, gate 0/0.

**REMAINING (the parallel angle + cutout — the harder part, scoped for a focused pass):** the bow is a
UNIFORM arc, so its prong ends meet the slider at the arc TANGENT (~21° from vertical at the M worn pose),
while the slider's clamp lozenge + recess are vertical (aligned with the post) → the band crosses at ~21°.
Two fixes: (a) TILT the slider's clamp lozenge + recess + rib + inserts + the cover by the worn-tangent
angle so the clamp face is parallel to the band (post bore stays vertical; bake a representative angle —
localized but the lozenge has bevel/recess/rib/inserts/gussets to carry); or (b) VERTICALISE the bow's
prong ends — add a straight vertical extension at each bow end (real-headband shape: arc over the crown +
vertical ends into the sliders) so the prong enters the vertical slider parallel (bow.py + worn-pose +
developed-length rework). Then size the recess so the parallel prong seats fully. Wants render iteration —
its own pass, not a tail-of-session change to a printed part.

## 2026-06-28 — REVERTED the S/M/L fit selector (kept the M fit)

Maker's call: the S/L poses showed a distorted (coarse-tessellated) head and the per-head comparison
wasn't worth the effort. Reverted the SELECTOR only: removed the viewer "Fit on head" control + the
`showFit` logic (parts-viewer.js), dropped the per-head GLB generation (build.py), deleted
`daily-driver-{s,l}.glb` (beta + stable). KEPT (maker said "M looks ok"): the head-driven M worn pose
(flush earpads + band flex + cup spread) and the KU100 reference head (off by default). `make_assembly`
keeps its `worn_head` param (M default) for the single fitted pose. Next: fix the band↔slider junction.

## 2026-06-28 — Viewer "Fit on head" selector (S/M/L worn poses)

The interactive delivery of the head-driven fit. The viewer gets a **Fit on head** control:
- **Off** — the default explode/parts view (M pose, head off) — untouched.
- **S / M / L** — the headphone fitted to that head (band flexed, cups spread, pads flush), on the
  translucent head, framed.

KEY size finding: the assembly GLB is ~14 MB at tol ≤0.3 but **1.7 MB at tol ≥0.5** (a cliff). So
`build.py` emits **coarse** `daily-driver-{s,l}.glb` (~1.7 MB) for the fit previews; the default
`daily-driver.glb` stays fine (14 MB) for exploding. The viewer loads S/L on demand + caches.

**Additive, low-risk by design:** the M explode/parts/toggle path is untouched; `showFit()` just hides
the M parts and adds the coarse pose group (or restores M). No reload of the core viewer, so no
duplicate-listener risk. NB: the headless preview can't load WebGL (`window.innerHeight 0`), so this was
shipped verified by JS syntax + the live GLB/manifest reachability — the interactive behaviour is
confirmed in a real browser on the beta page.

## 2026-06-28 — Worn pose RE-ARCHITECTED head-driven (flush pads + band flex + cup spread)

Fixed the fit from yesterday's diagnosis. The worn pose is now **head-driven**, not bow-driven, and is
parametric on `worn_head` ∈ {s,m,l}:

- **Compressed worn-earpad** (`earpad_worn_depth 12`, half the relaxed 24) shown FLUSH on the head ear —
  `make_earpad(depth)` now takes a depth. Verified: earpad inner face sits **+1.5 mm** on the head
  surface for all three sizes (was buried −24 mm).
- **Cup spacing is head-driven:** `Xe_cup = eh + earpad_worn_depth + pbz` (head ear + flush pad + the
  cup's front→pivot offset). Cups spread per head (cup front x = 82 / 85.5 / 89.5 for S/M/L).
- **Bow FLEXES to span:** `R_worn = bow_radius_for_ear_half(Xe)` — same strap, conserved length, flatter
  for a wider head (R≈98 at M vs the old fixed 78).
- **Band lands on the crown:** slider drops so the flexed bow's apex (measured at R_worn) hits the crown,
  clamped to the post travel. Apex vs crown: M −0, L −0, S +7 (small head bottoms at the retract limit;
  the pad bridges).

So picking a bigger head spreads the cups, flexes the band flatter, and lifts the crown — like a real
headphone adjusting. The worn render now shows the cups ON the head with pads flush, not consumed.

The assembly now emits ONE fitted head (`head_ref`, the worn_head size) instead of three toggles; the
manifest carries `head_sizes:[s,m,l]` for the viewer. The DEFAULT GLB is the **M fit** (live now). The
per-head SELECTOR (swap to the S/L pose on pick) is the next step — 3 full GLBs are 14 MB each (too big
to commit ×3), so the viewer will re-pose via per-head transforms + swapped flex parts, not 3 GLBs.
Build 17/17, gate 0/0. Removed the old vertical-only `head_fit` auto-fit (superseded).

## 2026-06-28 — KU100-style head + ears (done); worn-fit re-pose DIAGNOSED (next)

Maker feedback: the worn viz fakes the fit — the band doesn't flex per head, the earpads are consumed
by the head, and there are no ears to read the cup fit. Asked for a KU100-style head with ears + a
proper per-head re-pose (flex + spread + flush pads).

**DONE — reference head rebuilt** (`head_reference.py`): an egg ovoid + nose/brow + neck stub + a
simplified PINNA (concha dish + canal) per side at the ear position, scaled-sphere ovoids unioned,
uniform S/M/L scale. `render_asm` now tessellates the REAL head (matches the viewer). Shipped + live.

**DIAGNOSED — the fit is a head-driven re-pose (next task).** Measured the M pose: the earpad's head-side
face sits at x=**49 mm** but the head surface is at **73.5 mm** — the head pokes ~24 mm past the earpad
(buried). Two causes: (1) the earpad is modeled UNCOMPRESSED (24 mm = the acoustic front-cavity depth;
worn it'd be ~12 mm); (2) the cup spacing is BOW-driven (worn R 78 → cups 156 mm), so the cup front (72)
lands just inside the head surface (73.5) — the cups are too far in for the head. The band doesn't flex
because the auto-fit only shifts VERTICALLY (dz) at a fixed radius.

**THE FIX (scoped, next):** re-derive the worn pose HEAD-DRIVEN, per head — head ear surface → a
*compressed* worn-earpad (~12 mm) flush on it → cup position from that → bow flexes (`bow_radius_for_ear_half`)
to span the cups → band height to the crown. Then the viewer re-poses on head selection (swap a pre-flexed
bow + apply the per-head rigid transforms, or per-head fitted GLBs). It's a kinematic re-architecture +
render-tune cycles + viewer work — its own focused pass, not a tail-of-session cram. The head + this
diagnosis are the foundation.

## 2026-06-27 — Draw the gasket + damping in the model; surface the acoustic volumes

Closing the two no-hardware acoustic loose ends (the rest is measurement-gated tuning).

- **Gasket + damping disc now DRAWN** in the assembly (were params-only). Built inline (soft-good viz,
  posed with T_cup): the **rear damping felt disc** (⌀38 × 3 mm, in the cup's damping ring over the
  grille) and the **front-seal foam gasket** (ring on the driver rim against the baffle seat). New
  manifest group **"Felt + gasket"** + viewer TYPE_LABELs (`damping` / `gasket`) so they toggle/isolate.
  A muted teal-grey foam colour. They're internal, so the static posters are unchanged (occluded); the
  3D viewer shows them on toggle/isolate.
- **Acoustic VOLUMES surfaced.** New generated **`docs/ACOUSTICS.md`** (build.py, drift-proof from
  params): rear **143 cc** + front cavity **68 cc** = **211 cc**, plus the parametric tuning controls
  (open/closed back, pluggable vents, damping, gasket squeeze, pad-depth lever). The website design-spec
  page now lists all three figures.

Build 17/17, gate 0/0. NB the acoustic *tuning* (real damping amount, vent open-area, exact target) is
still measurement-gated — these are the parametric starting points; the maker is finalizing the driver.

## 2026-06-27 — Band-float RESOLVED (it was the head model + pose, not the bow)

The maker pushed back on the "shorten the headband" framing: real DT880s fit fine with this exact 9.3″
bow + ~91 mm cup, so the model had to be wrong. He was right — the ~34 mm "float" was TWO modeling
errors, neither in the band:

1. **The reference head was ~15 mm too short.** The ovoid put the ear at its vertical CENTRE → ear→crown
   only 114 mm. Real tragion→vertex is ~129 mm (the ear sits *below* centre). Fix: `head_ref_height_half
   114 → 121`, `head_ref_z 5 → 8` → ear→crown **129 mm**, and S/M/L now land at **123 / 129 / 135 mm**
   (matching 5th/50th/95th-pct anthropometry). `render_asm.py`'s own head now READS these params
   (drift-proof) instead of hardcoding 114.
2. **The worn pose was at mid-travel.** An average head should sit near-RETRACTED — the 91 mm cup (a disc
   spanning ±51 mm) forces the band block high, so an average head rides near the bottom of the post
   travel, with extension for bigger heads. Fix: `assembly_worn_slider_frac 0.5 → 0.9`.

Result: bow apex is now **+5 mm over the L crown / +11 over M**, and the 8 mm headband pad hanging under
the bow closes that — **the pad contacts the M (average) crown (~+2 mm). The stock 9.3″ Beyer bow LANDS.
No shorter/DIY band, no cutting + bending.** The worn render shows the band sitting on the head. The S/M/L
toggle now reads true: M fits the default pose, S wants a touch of retraction, L fills the pad / wants
extension — the real per-head adjustment. Confirmed the bow model is faithful to the measured part
(236.2 mm = 9.30″, 5″ at-rest circle, 33 mm wide). Gate 0/0, build 17/17, viz-only params (no printed
geometry changed). The earlier "stack trim" theory was a red herring — the stack is fine; the head was short.

## 2026-06-27 — S/M/L reference heads + sprung-bow helper (worn-fit made visible)

Fifth readiness-batch item, and the start of the worn-fit blocker. The maker asked for three head
sizes to compare how the band lands + how the cups clamp.

- **Three reference heads — S / M / L** (`head_s_ear_half 70` / `head_ref_ear_half 73.5` / `head_l_ear_half
  77.5` → ~140 / 147 / 155 mm bitragion). `make_head_reference(ear_half)` scales the medium ovoid
  UNIFORMLY, so a bigger head is wider AND taller-crowned. All centred at x=0 with the ear at `head_ref_z`,
  so ears stay aligned and only the size differs: a wider head reads as a tighter cup clamp, a
  taller-crowned head as the band landing closer. The viewer shows them as **three separate toggles**
  (`head_ref_s/m/l`, off by default, translucent, held out of the explode).
- **Sprung-bow helper.** `bow_radius_for_ear_half(eh)` solves R·sin(L/2R)=eh — the radius the steel band
  flexes to on a head of that breadth, CONSERVING the measured developed length (236.2 mm). So the bow
  "flex per head" is now explicit/parametric (`bow_worn_radius_s/l`). For this ~180° worn arc R≈eh (the
  ends sit near the diameter), so the flex is real but subtle in radius.
- **Viewer + render fixes for the rename:** `parts-viewer.js` `typeKey` maps `head_ref_{s,m,l}` →
  `head_s/m/l` (clean three-way toggle); `render_asm.py` skip widened to the `head_ref` prefix so the
  static posters draw their own glass head, not the three GLB ovoids.

**WORN-FIT BLOCKER — diagnosed + made visible, fix scoped.** Measured the worn pose: the bow apex sits
**~34 mm above the medium-head crown** (the band floats), and that float slightly EXCEEDS the full slider
travel (32 mm) — i.e. the yoke+post stack is ~2 cm too TALL to ever land the band on the head within
travel. The honest fix (next pass): **trim the stack** (`yoke_fork_height` and/or a shorter post) ~20 mm
so the band comes down to the crown, then **map the slider travel S↔L** (full extension = largest head)
so the band lands across the range. NOT done here — it ripples through the yoke geometry + gate + renders
and wanted its own careful pass; the three heads now make the gap visible to calibrate against.

Build **17/17**, gate **0 HARD / 0 SOFT**.

## 2026-06-27 — Acoustic geometry as params + the closed-back conversion designed in

Fourth readiness-batch item — the weakest-scoring area (acoustics was intention, not geometry). Turned
the acoustic story into real, gated geometry, and built the **closed-back conversion in from the start**
so it's a regenerate, not a redesign.

- **`cup_open_back` toggle.** ONE param yields both variants: True = the open rear grille (default);
  False = a **solid back + a ring of pluggable tuning PORTS**. Verified the closed-back cup builds as a
  single valid solid (104 cm³ material). Shared across both: the damping disc + the front-seal gasket.
- **Pluggable tuning ports + `parts/vent_plug.py`.** A press-fit printed plug per port → rear openness
  becomes a **measurable, reversible** knob (plug N of `cup_port_count`), no reprint. New printable part
  (17/17 build).
- **Rear DAMPING seat.** A thin retaining RING on the cup's interior back floor locates a felt disc over
  the grille (⌀38 × 3 mm, soft good). Embedded 0.5 mm so it fuses to the lattice in open-back mode; sized
  inside the port circle + the baffle bosses (gate-checked).
- **Front-seal GASKET + gate check.** Dimensioned foam ring (driver↔baffle), `front_gasket_*` params, and
  a HARD `front-seal-squeeze` check holding the compression in **30–50 %** (33 % now) — too little leaks,
  too much bottoms.
- **Acoustic-VOLUME helpers (fix the 143 cc in CODE).** `cup_interior_volume_cc` (= π·39²·30 ≈ **143.4
  cc** — the figure the old spec mis-stated as ~90) and `front_cavity_volume_cc` (= ear-opening × pad
  depth ≈ **67.9 cc**), both derived so they can't drift. `front_gasket_squeeze` likewise.
- **Pad depth = front cavity.** New `earpad_depth = 24 mm` (Beyer DT-family, published — no caliper); the
  pad mockup torus is Z-scaled to it, so the assembly shows the true front-cavity depth + it drives the
  front-cavity volume.
- **New gate checks:** `front-seal-squeeze`, `closed-back-ports-clear` (the variant is coherent even
  though the default build is open), + `vent_plug` in the manifold loop.

Build **17/17**, gate **0 HARD / 0 SOFT**. Deferred (parked): drawing the gasket/damping discs in the
assembly viz, and tuning the real vent open-area against a REW sweep (needs the printer + driver).

## 2026-06-27 — Stale-doc sweep + auto-generated parts inventory

Third readiness-batch item: kill the doc drift, then make the drift-prone facts generate themselves.

- **Active-code comments reconciled** to the current design: Ø8→Ø6 (slider_shoe.py + params), and the
  lock screw M4/4-40 → **8-32** (hardware.py docstring, slider.py, assembly.py). The DESIGN-LOG itself is
  left as-is — it's append-only history; "Ø8" in a June-24 entry was true then.
- **`print-guide.md`** refreshed: dropped the removed over-rotation stop (2 places), build-count "8/8" →
  "all green (see PARTS.md)", inserts M3 → **M3/M5/8-32** (+BOM link), the dead "over-rotation SOFT" item
  → the live driver-excursion note, and **orientation rows added** for the parts it was missing
  (slider_shoe, driver_clamp, headband_clamp, coupons). Template docs (`starting-a-new-product`,
  `decision-tree`, `new-build-intake`, `measurement-priorities`) '8/8' → **'N/N'** (count-agnostic).
- **AUTO-GENERATION (the real fix):** new `gen_parts_doc()` in build.py writes **`docs/PARTS.md`** — the
  live part inventory (16 parts: 4 printed / 6 accessory / 2 coupon / 4 reference) + the **16/16** count,
  all DERIVED from the part-category dicts (only a one-line role per part is hand-kept). Emitted next to
  the already-auto-gen `BOM.md`. So the "N parts" figure can't go stale again.
- **Published specs** (website `.mdx` + local `design-spec.md`): corrected the actively-wrong facts —
  the "~90 cc" arithmetic slip → **~143 cc** (⌀78×30 ≈ π·39²·30), pads → **Beyer default** — plus a
  status note. A FULL spec architecture refresh (both still describe the old spring-steel-arc layout) is
  **parked** until items 4-5 settle acoustics + headband, so it's rewritten once.

Gate **0 HARD / 0 SOFT**, 16/16, build.py imports clean. No geometry changed (comments + docs + a
generated doc), so the published model is untouched.

## 2026-06-27 — Close gate coverage gaps (shoe + coupons + clamp now validated)

Second readiness-batch item. The gate built 8 parts but left four printable parts UNCHECKED and the
captive shoe interface unvalidated. Closed both:

- **+4 parts in the manifold loop:** `slider_shoe`, `headband_clamp`, `driver_coupon`, `pad_coupon`.
  All build as exactly one valid solid — the two **fit coupons** (the highest-leverage print-verify
  tools) were never gate-checked before; now they can't regress silently.
- **+3 shoe-interface HARD checks** (the no-gouge height lock — screw → conformal shoe → post, never
  metal-on-post): `shoe-saddle-reaches-post` (pocket breaches the bore so the saddle contacts the post),
  `shoe-saddle-cradles-post` (saddle radius wraps the post yet stays within 0.6 mm → area cradle, not a
  marring point-load), `shoe-fits-pocket` (pocket deep enough for shoe+clearance, shorter than the barrel).
  New named threshold `SHOE_SADDLE_CONFORMAL_MAX = 0.6`.
- **guard-dome-excursion stays SOFT, precondition sharpened:** driver_od/body_depth are MEASURED, but
  `driver_dome_excursion` is still an estimate — that is the one term gating this check, so it flips to
  HARD only when the Kingstate dome excursion is measured (documented in the check + params).

Gate now covers **12 parts + the shoe interface**, **0 HARD / 0 SOFT**. No geometry changed (gate-only),
so the published model is untouched.

## 2026-06-27 — Pin fastener SKUs + part numbers (BOM gets a part-number column)

First item of the build-readiness batch (see `docs/BUILD-READINESS-PLAN.md`). Researched real,
**sourceable** part numbers for every fastener against live supplier catalogs — two passes (research +
adversarial verify), strictly honouring the project rule: *no invented part number, supplier, or price.*
Every number below was read on a real page; McMaster numbers were deliberately NOT cited (their site
blocks automated reads — left to "verify live" rather than fabricated).

- **`bom.py` rewritten** with a **Part # — supplier** column (clickable source links), a Spec/length
  column, and confidence flags (VERIFIED / REF / SPEC / MAKER / ESTIMATE) + a Sourcing-notes section for
  alternates and caveats. Pinned: post = **Mädler 619806050** (ISO 7379 Ø6×M5×50, $6.65); pivot = **Accu
  49844-SKH-M3-8-A2** (Ø4×M3×8; read-verified-price US buy = Mädler 619804008 $5.41); knob = **Grand Brass
  SCK35** (8-32, ½″ head); bow = **Beyerdynamic 917017/973361**; M3/M5/8-32 heat-sets = **Ruthex
  RX-M3x5.7 / RX-M5x9.5 / RX-8-32x4.7**; M3 SHCS = **FMW 2170021 (×8) / 2170020 (×6)**; wave washer =
  **BelMetric WW3BSS**; nylon washer = **Accu HPW-3-2-7-0-5-N**; cable = **Parts Express 240-1032**.
- **Stale BOM rows fixed:** driver → **Kingstate 40 mm (maker-supplied)** (was Parts Express/Peerless
  candidate); pads → **Beyerdynamic default, Dekoni/Brainwavz premium alt** (was Dekoni default).
- **Two real fit findings from the research, folded in:** (1) the actual Ruthex 8-32 insert wants a
  **⌀5.6 mm** install bore, not 5.0 → `slider_thumbscrew_insert_hole 5.0 → 5.6` (use the SHORT 4.7 mm
  insert to fit the ~5 mm boss). (2) A true **⌀5⁄8″ all-metal 8-32 knurled head is non-stock** — ½″
  (SCK35) is the practical max; flagged for the maker (a plastic GN82-style knob is the only ≥5⁄8″ 8-32).
  M3 insert note: Ruthex OD is 4.6; params keep McMaster 4.70 as the conservative wall-check value.

Adversarial verify caught three real errors before they landed: a wrong Amazon ASIN on the M5 insert, a
404'd BelMetric drawing link, and a false "Accu has no 50 mm" claim (Accu 436268-SSH-M5-6-50-A2 exists).
Build **16/16**, gate **0 HARD / 0 SOFT** with the new ⌀5.6 bore. Driver/pads stay parametric+maker-gated.

## 2026-06-27 — Cup↔yoke pivot: fix the eye-bore BUG + tilt-friction washer stack

Maker asked to double-check the tilt pivot mount + whether bushings/spacers are needed. Investigation
(2 research lenses + eval) confirmed the scheme is sound — M3 SHOULDER SCREW through the yoke eye into
an M3 heat-set in the cup boss, eye meant to ride the smooth Ø4 shoulder (free ±20°, Grado-style) — but
found a real **latent BUG**: the eye bore was **Ø3.4** (M3 clearance) while the shoulder is **Ø4.0**, so
the Ø4 shoulder physically can't enter the hole — the eye couldn't ride the shoulder at all. The gate
*missed it* (it checked the shoulder LENGTH spans the eye, never the bore-vs-shoulder DIAMETER).

- **Eye-bore fix.** `yoke_pivot_hole_diameter 3.4 → 4.2` (Ø4 shoulder + 0.2 running fit). That drops the
  eye web to (12−4.2)/2 = 3.9 < the 4.0 structural floor, so grew `yoke_pivot_eye_diameter 12 → 12.5`
  (web 4.15). Corrected `shoulder_screw_head_diameter 6.5 → 7.0` (ISO 7379-4-M3 actual).
- **New gate check** `pivot-bore-clears-shoulder` (bore ≥ shoulder + 0.15) — the missing coupled
  constraint, paired with the eye-web check. Also folded the washer stack into the spans check
  (`pivot-shoulder-spans-stack`: shoulder 8 ≥ eye 6 + washers 1.6).
- **Bushings/washers (maker's Q): NO bushing, NO spacer — YES washers.** A bushing is overkill (low-load,
  occasionally-tilted pivot on polished steel won't wear loose, and it'd force the eye bigger). The
  shoulder LENGTH is the spacer (captures the eye without clamping). Added a **tilt-friction washer
  stack**: `[head | M3 wave/Belleville | nylon flat | eye | nylon flat | boss]` — nylon protects the PETG
  from the steel head + adds drag; the wave washer preloads so the cup HOLDS its tilt angle (friction
  hinge, no detent). New params `pivot_nylon_washer_thickness 0.5`, `pivot_wave_washer_height 0.6`. BOM:
  +8 nylon washers, +4 wave washers.
- **Screw choice (maker's Q: low-profile wide allen + partial thread):** no single M3 part is low-head
  AND wide AND allen AND partial-thread — pick two. Kept the **ISO 7379 Ø4×M3 shoulder screw** (true
  partial-thread + ground Ø4 bearing = what matters for the pivot); its taller cap head is hidden by the
  washer stack. (Low-wide heads — DIN 7984 / ISO 7380 button — are fully threaded; rejected.)

Build 16/16, gate **0 HARD / 0 SOFT**. Washer stack is BOM/gate-spec'd but not yet drawn in the assembly
viz (a manual nicety for later). The fix is yoke-side only; the cup boss is unchanged.

## 2026-06-27 — Post → bought SHOULDER SCREW (no rod machining); 3 parts → 1 fastener

Maker: drilling+tapping a tiny Ø6 rod end is fiddly — is there a PRE-MADE part? Yes, and it's
exactly his "thread the end + screw into the yoke" idea in one stock fastener: an **ISO 7379
socket SHOULDER SCREW, Ø6 shoulder × M5 × 50 mm, 18-8 SS**.
- The ground **Ø6 shoulder IS the post** — the slider slides + swivels on it (f9 ground ≈ Ø5.96–5.99
  → ~0.4 mm clearance in the Ø6.4 bore, matching `slider_post_clearance`); ground is *what shoulder
  screws are for* (bearing journals), so it's at least as good a bearing as the loose ground shaft.
- The **M5 thread screws into an M5 heat-set in the printed fork** (the easy step — tap plastic, not
  the rod); serviceable, not epoxied.
- The **head (≈Ø10.2 × 4.5) is the built-in TOP STOP** — wider than the bore, catches the slider.
- **Nothing is machined on the rod.** This collapses THREE parts (tapped rod + epoxy socket + separate
  stop-knob) into ONE bought fastener.

Reworked: `yoke.py` boss now hosts an **M5 heat-set** (`m5_insert_hole_diameter`, `yoke_rod_mount_depth`)
instead of the epoxy socket; `yoke_rod.py` re-spec'd as the shoulder-screw viz (head+shoulder+M5);
**deleted `parts/rod_stop.py`** (head does its job). `yoke_post_length 52→50` (stock shoulder → ~32 mm
slide travel, ample; step to 60 mm for more headroom). BOM: shoulder screw ×2 + M5 heat-set ×2 (dropped
the rod/knob/epoxy lines). **Gate caught a real regression** — my new params reused the name
`shoulder_screw_thread_length`, which already belongs to the M3 TILT-PIVOT screw; the collision silently
broke `pivot-thread-engages-insert`. Renamed mine `yoke_rod_*`; gate back to **0 HARD / 0 SOFT**, 16/16.
Head has a hex socket (industrial look) — fine, or a printed cap can hide it later. Assembly: heat-set
the fork → slide slider on over the M5 thread → drive the screw into the fork. Captive, serviceable.

## 2026-06-27 — Post → BOUGHT Ø6 metal rod (socketed), slider shrunk, top-stop knob

The yoke's adjustment post is no longer a printed-integral part — it's a **bought Ø6 304-SS ground
shaft** epoxy-bonded into a socket in the fork. Three connected decisions (maker's calls, McMaster
research informed):

- **Separate the post (maker's Q: one-piece vs split).** A printed slender post is a poor
  slide/swivel BEARING (layer lines, wear) and forces a bad print orientation (the fork wants to
  print flat, a post wants to print vertical — one part can't do both, and a flat-printed Ø-post
  snaps at a layer line). Splitting it into a **metal rod** gives a smooth durable bearing (the
  printed barrel is the sacrificial surface), lets the fork print flat, and won't gouge. Fits the
  project (the bow is already bought metal). `yoke.py`: the integral post is gone; the apex hub is
  now a **Ø13 SOCKET BOSS** (`yoke_socket_boss_diameter`) with a blind `yoke_rod_socket_depth 10`
  bore (`+clearance 0.2` epoxy slip-bond). Boss Ø13 > barrel Ø12 so it stays the **bottom end-stop**.
  New reference part `parts/yoke_rod.py` (the shaft); shown in the assembly, in the Gimbal group.
- **Ø8 → Ø6 (maker's Q: is 8 too big).** Research: Ø8 is overkill for the few-N clamp load (steel
  stiffness ∝ d⁴) and chunky. **Ø6 304-SS ground shaft** is the pick — dead-rigid, planted swivel
  (bore L/D ~3:1), most-common stock, non-rusting, and soft enough to face + **tap M3** for the top
  knob (a hardened dowel pin can't be tapped — that's why a ground SHAFT, not a pin). Scaled the
  slider off it: bore Ø6.4, **barrel OD Ø14 → Ø12** (same 2.8 wall — sleeker/lighter), shoe saddle
  r 4.4 → 3.4. Gate collar-wall still 2.8 ≥ 2.0; slider one solid, symmetric.
- **Top-stop knob (maker's Q: anti-fall-out).** The rod top is faced + tapped M3; a small bought
  **knurled knob** (`parts/rod_stop.py`, Ø10 × 4) screws in. It's wider than the bore, so a loosened
  slider can't slide off the rod top — the cup can't drop out (boss = bottom stop, knob = top stop).
  Assembly: slide the slider on, THEN screw the knob. Full adjust range KEPT (post not trimmed).

Build **17/17**, gate **0 HARD / 0 SOFT**. BOM adds: Ø6 304-SS rod ×2, M3 top-stop knob ×2, epoxy.
Renders show the slimmer rod + the top knob; the metal rod also makes the marring concern near-moot
(the shoe stays as belt-and-suspenders). To validate: print the fork, bond a rod, feel the swivel/lock.

## 2026-06-27 — Worn pose: slider at mid-travel (rod up in the slider, cups up)

Maker: the assembly looked unworn — cups hanging low on a long exposed rod. Right call: the pose had
the barrel at the very TOP of the post (fully-extended / biggest-head extreme), so all of the
exposed rod showed BELOW the slider. Added `assembly_worn_slider_frac` (viz only) and set it **0.5**
— the barrel now rides at MID-travel (an average head): the band/cover/knob drop ~17 mm toward the
cups (worn look) and the rod pokes ~17 mm UP through the slider (as a Grado-style rod does when
adjusted in). Renders read far more worn.

**Glass-head reference (render aid).** Added a translucent, deliberately non-real ovoid head to
`render_asm.py` (`renders/asm_worn.png`) sized to an average adult head (ear-to-ear ~147 mm, ear→crown
~120 mm), placed from the cup geometry (ears = cup-centre level). Cups land at the ears nicely — but it
surfaces that the **band floats ~35 mm above the crown** at the mid pose (and still ~18 mm at full
retraction). The worn band radius/pose is an ESTIMATE (band is posed representatively), so this is a flag
to validate the headband fit, not a confirmed flaw — but the head can't reach the band in the current
travel, so the worn fit needs a look (band radius, or how far the cups hang below the band).

**Ergonomic note / design question:** the exposed rod = `post_length − barrel = 52 − 18 = 34 mm`,
and that total is FIXED — sliding the barrel only moves where it shows (below vs above). At mid it's
~17 below + ~17 above. The 17 mm poking up reads OK but is the trade-off. If a cleaner look (less
rod showing) is wanted, the lever is `yoke_post_length`: it's 52 but the minimum for the full 18 mm
adjust range is barrel 18 + travel 18 = ~36–40, so it could trim ~10 mm. Shorter post = less exposed
rod, same range. Flagged for the maker — keep mid-pose as the render default for now.

## 2026-06-27 — Slider lock: CAPTIVE PRESSURE SHOE (don't gouge the post) + 4-40 spec

Maker: a metal thumbscrew pressing straight on the round post will destroy it — and the screw
sticks out too far; he wants the screw to press *something* that clamps the rod, and to use his
4-40 knurled thumbscrews. A research pass (Beyer sprung clip, Grado HP1000, McMaster tip styles)
confirmed it: our post is **printed PETG**, so a metal point ploughs a progressive divot in the
very surface that must keep sliding + swivelling. The best-match precedent is the aftermarket
aluminium Grado rod-block, which puts a **silicone 'slider pill'** between screw and rod — screw
presses the pill, the pill grips the rod, positive lock *without* damaging it. We're copying that.

- **Captive pressure SHOE (new part, `parts/slider_shoe.py`, ×2).** A small pad (printed PETG or a
  Delrin blank) with a concave **saddle** (`slider_shoe_saddle_r 4.4`) that cradles the Ø8 post over
  an AREA. It sits in a rectangular **pocket** milled in the barrel wall on the +Y outboard face; the
  4-40 screw threads a heat-set in the boss ABOVE the pocket and its tip presses the shoe — **metal
  never touches the post**. Keeps the HP1000 positive lock; no marring. Assembly: drop the shoe in
  through the bore, then insert the post to trap it. Shoe ~6×7×2.2 mm; slider stays one valid solid,
  L/R symmetric (pocket on the x=0 centreline). Build 15/15, gate **0 HARD / 0 SOFT**.
- **4-40 spec + less protrusion.** Switched the lock screw M3 → **4-40** (the maker's knurled lab
  thumbscrews; `slider_thumbscrew_diameter 2.84`, a **4-40** brass heat-set `_insert_hole 3.8`
  ESTIMATE — MEASURE the real insert), boss → Ø7.6. With the shoe taking up the gap the screw is
  SHORT, so trimmed `_boss_proud 6 → 5` and shortened the mockup shaft — the head sits much closer
  to the barrel. BOM reconciled (was wrongly M4): **4-40 thumbscrew + 4-40 heat-set + shoe ×2**.
- **STANDARDIZED the lock screw (2026-06-27, maker's call: pick one, move forward), then sized the
  GRIP.** First targeted a stock 4-40 × 1/4" knurled-head thumb screw — but its tiny **Ø6.35 head was
  too small to twist comfortably**. Key realization: the lock is LOW-LOAD (it only presses the shoe), so
  the head is fully decoupled from the thread. Maker picked a **big ⌀5/8" (≈Ø15.9 mm) knurled KNOB on
  8-32**: easy finger grip, with the bigger thread buying a sturdier stud + far better knob/large-head
  availability (McMaster knurled knobs / thumb-screw knobs). Set the head dims + 8-32 thread
  (`slider_thumbscrew_diameter 4.17`, `_insert_hole 5.0` ESTIMATE for an **8-32 brass heat-set**, boss
  Ø8→**9.0** for ~2 mm heat-set wall). The short ~1/4–3/8" shaft keeps the big head **close to the
  barrel** (the old protrusion was the long SHAFT, not the head). Renders show a proper grippable knob,
  bigger than the Ø14 barrel by design. **Head counterbore dropped** (co-tunes fragilely w/ screw length
  for ~1 mm; close boss + short shaft already do it). Boss parametric so a near-equivalent knob line
  adapts. Saddle depth/contact + the 8-32 heat-set bore still to be print-/datasheet-validated.
- **Off-the-shelf check (McMaster), maker asked.** Confirmed the bought "thumbscrew + non-marring
  pad" — McMaster **Swivel-Pad Thumb Screws** — starts at **1/4-20** (too big/proud for our 4-40
  scale, and chunkier = the opposite of the protrusion goal). Press-on **Swivel Pads** (~Ø4.7 mm
  acetal) need a special turned/grooved screw end and start ~#8–10 — they don't fit a plain 4-40.
  The only 4-40 off-the-shelf non-marring option is a **nylon-tip SET screw**, but it's HEADLESS
  (hex-key adjust, no finger grip). So the printed shoe + the maker's 4-40 knurled thumbscrew is the
  deliberate call: it keeps a small, finger-adjustable lock, and the saddle wraps the round post
  (area contact) better than a flat bought pad. **Maker confirmed: keep the shoe.**

## 2026-06-26 — Slider: PROVE + enforce L/R symmetry (one print both ears) + centre the thumbscrew

Maker: the thumbscrew should sit on the OUTSIDE, 90° to the block face, so each slider is
symmetric and you print ONE part, not two. The thumbscrew was already on the +Y outboard face
on the x=0 centreline (that part was fine) — but checking the geometry surfaced a real ~0.8 mm
asymmetry the eye missed. Pinned it down by building incrementally and measuring the optimal
(tight) bbox + a vertex mirror-residual: barrel + lozenge + gussets + recess + rib + bores +
boss are all perfectly symmetric (sum 0.000) — the **grip-scallop cuts** were the sole culprit.
The two cuts are mirror-image cylinders, but this OCC kernel trims the lofted lozenge ends a hair
unevenly (a single fused tool didn't help → it's the cut-vs-loft B-rep, not cut order).

- **Enforced symmetry (done):** fold the finished part onto its own YZ mirror — keep the +X
  half (half-space cut) and union its mirror. Drives the **mirror residual to exactly 0.00000 mm**
  (was 1.99); bbox X now ±21.61 symmetric, COM.x 0. (`intersect(part, mirror(part))` silently
  no-ops on this build; the half-space-keep + mirror-union is the reliable route.) Part stays
  ONE valid solid (`manifold:slider` PASS). So `make_slider()` is achiral → the **same print
  serves both ears**; the assembly's `mirror_L` is pure posing, not a second part.
- **Thumbscrew centred (done):** dropped the earlier +5 lift — `slider_thumbscrew_boss_z 0`, dead
  centre on the outboard face. The lift was to "clear the gusset band," but the gussets are on the
  opposite (head, −Y) face, so it bought nothing; centred reads cleaner and is the natural pinch.
- Verified with a side-by-side render of slider_R vs slider_L — congruent (same part, rotated
  180° for the other ear). Build 1/1, gate **0 HARD / 0 SOFT**.

## 2026-06-26 — Slider POLISH pass: constructed chamfers + bow prong-tip rounding

The deferred fillet/chamfer pass, done AFTER the ergonomics (so nothing eased then re-cut). This
OCC build's edge `.fillet` fails, so every ease is built BY CONSTRUCTION (cones/lofts, which the
kernel is happy with):

- **Barrel end rims (done):** replaced the silently-skipped `.fillet` with a 4-circle LOFT —
  a smaller ring at each end face flares to full R one `slider_collar_rim_round 2` in, giving a
  real 45° chamfer top and bottom. Mid-wall stays full R (gate's collar-wall = 2.8 ≥ 2.0).
- **Post-bore mouths (done):** a `slider_bore_chamfer 1.0` countersink cone at each bore end —
  a lead-in for the post and a clean printed edge.
- **Thumbscrew insert mouth (done):** a small `slider_boss_chamfer 0.8` countersink (kept ≤ the
  1.5 mm boss wall) eases the heat-set start. Built in the same place the boss now lives (no
  chamfer-then-move). Build 1/1, gate **0 HARD / 0 SOFT**.
- **Bow prong tips (done):** the two rails ended in square radial corners; clipped each prong
  tip's outer + inner corner with a 45° chamfer (`bow_prong_tip_r 2.0`) via the existing radial
  cutter, so they end rounded. The clip is shorter than the 5 mm tip-hole inset, so the holes
  stay clear. Bow is a reference body (STEP-only) but it's what the manual/renders show. Gate
  **0 HARD / 0 SOFT** (bow-arc/flex unchanged).
- **Website slider card (done):** the PartsGallery card still described the *pre-lozenge* block
  ("bolts to the bow end tab… carries the fork swivel"). Rewrote it for the lozenge clamp +
  post-bore barrel + thumbscrew lock + band sandwich, at a level accurate for BOTH the stable
  and beta channels (the card text is shared; kept it off the beta-only specifics so the
  promoted page stays correct). Also recorded that the **slider is fully symmetric about x=0**
  (lozenge, recess, rib, gussets, inserts, the +Y boss at x=0, scallops) — so the **same print
  serves both ears** (×2 identical; the assembly just mirror-poses it). Lives in the website repo.

## 2026-06-26 — Slider ERGONOMICS pass (pill kept): head relief, thumbscrew→outboard, grab

The ergonomics-before-polish work the last entry queued. A critique panel (frame-verify +
3 lenses + synthesis) first corrected a load-bearing error baked into the old comments: the
thumbscrew was NOT on an "outer/front" face in any useful sense — local +X maps (via T_yoke's
−90° about Z) to global **−Y = front/back**, i.e. tucked along the temple in the sagittal
plane, the *worst* reach while worn. The fixes below follow from the verified worn-pose frame
(local −Y → head, +Y → straight outboard, +Z → up the post, X = the 44 mm front-back axis).

- **Head/temple contact (done).** The lozenge's sleek bevel used to be on the *outer* face,
  leaving the **head-side perimeter as the widest, proudest square lip pointing at the temple**.
  Reversed it: the lozenge is now a shallow **lens** in section — a 3-wire loft that eases to
  BOTH faces from a widest mid-band. The head face (−Y) is **inset `slider_clamp_bevel_head 3`**
  so its perimeter recedes from skin (eased pillow, not a proud edge); the mid-band is the full
  stadium set 3 mm back; the outer keeps its cosmetic bevel. The **cover plate** — which stands
  proud of the lozenge and so *touches the head first* — now **drafts inward `slider_clamp_cover_ease
  1.2`** on its head face into a soft central crown instead of a square rim. Build 2/2, gate
  **0 HARD / 0 SOFT**; renders confirm the head side now eases back.
- **Thumbscrew → OUTBOARD (done).** Moved the boss/insert/clearance from local +X (front/back
  = worst worn reach) to local **+Y** (`slider_thumbscrew_boss_z 5` lift, `_boss_proud 6`), so
  in the worn pose the knurled Ø12 head faces straight out the side of the head — pinchable with
  the phones on — and the screw drives the post into the FULL lozenge backing (firmer lock) vs
  the thin 2.8 mm barrel ring. Lifted toward the crown so the head clears the gusset band (z±7)
  and the band sweep above. Boss is at x=0 on the +Y centreline, clear of the gussets (nearest
  vertices x=±4.3). Fixed the two stale/contradictory comments (slider.py "+X front face";
  assembly.py "(M4)" + "+Y faces outward" — the geometry was actually +X). Updated the assembly
  mockup (shaft → +Y, lifted). Gate **0 HARD / 0 SOFT** (bore + walls untouched; boss adds
  material outboard).
- **Adjust motion (done).** Travel/engagement was already sound (Ø8×52 post, Ø14×18 barrel,
  18 mm range, post stays 100 % engaged across it — *don't* shorten it), and the lock is
  intentionally pure friction (HP1000-style, no detents). Two changes: (1) the block grab was
  ambiguous, so added **finger SCALLOPS** — a shallow concave channel down each ±X end
  (`slider_grip_scallop_r 6`, `_depth 1.2`), outboard of the inserts/recess so the gate is
  untouched — giving a defined thumb/finger pinch for the vertical slide. (2) Documented that
  the **Ø12 yoke hub is already the bottom END-STOP** (the loosened block bottoms on it ~16 mm
  below full travel, can't fall off the post) — added the note in `yoke.py`, no geometry needed.
  Gate **0 HARD / 0 SOFT**.

## 2026-06-26 — Slider: tube gusset (grown-in), pill kept; ergonomics is next

Maker on the two open form choices: **keep the pill** (no flatter/teardrop) — improve it for
**ergonomics** first, and keep the thumbscrew that locks the post. **Fair the tube in with a
small gusset** so it looks grown-in, not stuck-on.

- **Tube gusset (done):** a small triangular web on each side of the vertical tube↔lozenge
  junction (`slider_tube_gusset 5`, `_z 14`), each burying one vertex deep in the lozenge
  and one in the tube wall so the union stays one solid (no tangent-kiss split). The tube
  now flares into the body instead of meeting the back face as a bare cylinder. Built by
  construction (extruded triangle), clear of the post bore. Pill shape + M3 thumbscrew
  unchanged. Build **14/14**, gate **0 HARD / 0 SOFT**.
- **Promoted** this build to the website's *current build* channel (`promote.py`).

**NEXT SESSION — lead item: slider ERGONOMICS.** The maker wants ergonomics improved before
any more aesthetic shaping (pill stays). Open questions to work through: (1) head/temple
contact — does the inner cover/lozenge sit comfortably, any edges to ease; (2) hand access to
the height-adjust **thumbscrew** — is it reachable and pinchable with the headphone on/off,
is the front face the right spot vs. the outer face; (3) the adjust motion itself
(loosen → slide the block on the post → retighten) — is the block grabbable and the travel
sensible. Then the deferred fillet/chamfer pass. Prong-tip rounding still pending.

---

## 2026-06-26 — Slider v0.9: flat rounded LOZENGE (Beyerdynamic end-cap form)

Maker: the v0.8 block was "closer but a little clunky." Reference = the real Beyerdynamic
headband end-cap (and a 3D-printed clone): a flat, rounded, low-profile LOZENGE with a
central band channel, two screws, and beveled edges. Ours differs only in that our riser is
an external post, so the tube protrudes from the outer wall — plus material for the
thumbscrew. "Notice the sleekness and size and angles."

- **Clamp body is now a flat rounded LOZENGE**, not a trapezoid slab. A stadium outline
  (`slider_clamp_width 44 × height 22`, `corner_r 9`) built as a hand-made arc wire
  (`_rounded_rect_wire`, since this OCC build won't fillet) and **lofted** from a full inner
  face to a smaller outer face — giving the perimeter **bevel** (`bevel 2`, the sleek
  "angle"). The band channel/recess + rib + two screw holes sit on the big inner face, just
  like the Beyer cap.
- **Post tube on the outer wall:** the Ø14 barrel rides on the lozenge's outer (+Y) face —
  the external rod housing — with the M3 thumbscrew boss in its front.
- **Cover** is now a small **rounded** plate (lofted stadium) over the grip region only.
- Recess widened-band-safe inside the rounded ends; bolts/rib unchanged.

Build **14/14**, gate **0 HARD / 0 SOFT** (slider one solid, wall 2.8 ≥ 2.0). The part
render reads like the Beyer end-cap; junction renders confirm the band seats + sweeps out.
Next form choices to offer: flatter still / teardrop taper, then the deferred fillet pass.

---

## 2026-06-26 — Slider v0.8: sleek lofted wing, clean band exit, smaller boss

Maker: the band should exit the recess/block cleanly (the tall flat clamp + cover were
fighting the band as it curves inward to leave), and the whole block should be sleeker —
less mass, less wasted material, easier to print. Also shrink the thumbscrew boss.

- **Clamp wing is now LOFTED, not a slab.** Two sections (`cq.Solid.makeLoft`): full width
  (36) + full depth at the bolts (`z_lo −6`), tapering to a narrower top (`top_width 26`)
  with the inner face **RECEDING** (`top_recede 5`) toward `z_hi +8`. So the metal band
  SWEEPS OUT above the grip into open air instead of hitting a flat wall — and the wasted
  upper corners are gone. The **cover** now only spans the grip region (ends just above the
  bolts), so nothing on the head side blocks the exit either.
- **Compact clamp:** rib shortened (`z 0..3`) so it registers without blocking the exit;
  recess limited to the lower grip. Barrel `22 → 18`. Block is now a small tube + a
  short tapered wing.
- **Thumbscrew boss 9 → 7 mm:** the lock only friction-holds the post (no structural
  load), so the **shaft** drops M4 → **M3** (insert bore 5.6 → 4.0, boss wall back to a
  safe 1.5 mm) while the **knurled head stays Ø12** — grip preserved, boss slim. Recorded
  here per working-rule #2 (M4 was a maker SET decision; this trades it down deliberately,
  keeping the grip intent). If they want M4 back, the boss floor is ~8.5 mm.

Build **14/14**, gate **0 HARD / 0 SOFT** (slider one solid; wall 2.8 ≥ 2.0). Verified the
clean exit + seating in colored junction renders (`render_asm.py`, side + front + iso).
Still ahead of the cosmetic fillet/chamfer pass: any further sculpt, then prong-tip
rounding, then the rounding pass itself.

---

## 2026-06-26 — Slim + shorten the slider block

Maker: the slider block is too thick and too tall. The offset-outer layout (band inside,
tube outside) inherently puts the block's depth at `2·barrelR + standoff + cover`, which
was heavy. Trimmed all the padding (no design change — just dimensions in `params.py`):

- **Thinner (head→out):** barrel OD `18 → 14` (wall 4.8 → 2.8 mm, gate floor 2.0),
  clamp-plate standoff `7 → 6`, cover `4 → 3`. Block depth **29 → 23 mm**.
- **Shorter (Z):** barrel height `26 → 22`, clamp height `28 → 22` (now flush with the
  barrel), rib `z 6→4 / height 12→8` so it still fits the shorter clamp. Block height
  **28 → 22 mm**.
- **Bonus:** the cup outboard step is `barrelR + standoff`, so it dropped `16 → 13 mm` —
  cups sit a touch closer.

Build **14/14**, gate **0 HARD / 0 SOFT** (slider wall 2.8 ≥ 2.0). Still pending before
the cosmetic fillet/chamfer pass: any further form work on the block (taper/sculpt), the
thumbscrew boss now reads large on the smaller barrel (Ø9 on Ø14), and prong-tip rounding.

---

## 2026-06-26 — Headband junction: OFFSET-OUTER (band inside, rod + tube outside)

The maker's correction on the in-line stack (entry below): the rod and the tube that holds
it should sit on the **OUTSIDE** of the metal band + slider block (not stacked directly
under the band), the band should drop into a **recess** in the slider, and the prong-tip
holes were set too far from the ends. Rebuilt the junction to match:

- **Slider (v0.7, offset-outer):** the post-bore TUBE (the barrel) is now the OUTER body.
  The band attaches on the barrel's INNER (−Y, head-side) face via a clamp plate, so the
  rod + tube ride OUTSIDE the band. The band's two prongs drop into a milled RECESS
  (`bow_width + 1.5` wide, `thickness + 0.6` deep) that registers them laterally; the
  anti-rotation RIB protrudes from the recess floor into the bow's open channel (overlapped
  deep into the plate so the union stays one solid — a tangent kiss split it into two, the
  usual kernel trap). Clamp is centred on the barrel mid (z=0); the post slides the full
  barrel height and may poke past it (nothing stacks on the post now). Thumbscrew on +X.
- **Cover** (`headband_clamp.py`) flipped to the INNER (head-side) face — it sits on the
  band's inner face and bolts through the prong holes into the plate's inserts; rib slot on
  its outer face.
- **Prong-tip holes** moved to the very ends: new `bow_endtab_hole_inset` (10 mm → **5 mm**
  from the tip).
- **Assembly:** the cups step OUTBOARD by `barrel R + plate depth` (≈16 mm) so the post
  lands under the band's clamp while the plate's inner face returns to the band end Xe; the
  bow is posed so the prong-tip hole lands at the clamp centre. Stack reads (head→out):
  cover │ band │ clamp-plate + rib │ barrel + post.

Build **14/14**, gate **0 HARD / 0 SOFT**. Rendered colored junction views
(`render_asm.py`) to confirm the band-inside / tube-outside arrangement. Open follow-ups:
the post pokes a short stub above the barrel at this size setting (cosmetic / adjustment
range), and whether the maker wants the tube as a *separate* outboard piece vs. integrated
into the clamp block as built. Prong-tip rounding still pending.

---

## 2026-06-26 — Bow ends: two separate PRONGS (not a solid tab), per the flat-lay photo

The maker's flat-lay photo (finally clear): the real band's END is two SEPARATE prongs —
the two rails running all the way out — with a big open GAP between them and a screw hole
near each prong tip. My end was a solid tab with 2 punched holes (wrong, flagged
repeatedly). Fixed: the between-rails open region now extends to the very ends (no solid
tab), so each end is two prongs with the gap; the 2 holes moved to the rail CENTRES (the
prong tips, `bow_endtab_hole_spacing` 22→26 = bow_width − rail_width); rails widened to 7
to host the holes. The slider clamp + cover + rib follow automatically (the rib registers
in the big gap between the prongs). Central X bracing unchanged. Build **14/14**, gate
**0 HARD / 0 SOFT**. Prong-tip rounding (the photo's rounded ends) is a cosmetic follow-up.

---

## 2026-06-26 — Headband junction corrected to an IN-LINE stack

The first junction pass (entry below) mounted the band OUTBOARD of the post and shifted
the cups inboard — which pushed the post to the INSIDE of the band (read as inverted; the
maker flagged it). The thin metal band can't be perfectly co-axial with the round post
(one would pass through the other), so the right build is the Grado/Beyer STACK: the post
slides into the slider's LOWER barrel bore and stops at the barrel top, and the band clamps
directly ABOVE it — band → slider → post → yoke → cup in one vertical line, post directly
under the band, no sideways offset. Cups back to normal spacing.

Slider reworked: post bore in the lower barrel (z 0..collar_height), the band clamp above
(inner wall on −Y seating the band at Y=0 directly over the post bore), thumbscrew moved to
the +X front. The two-piece clamp + rib-into-the-open-channel + cover plate are unchanged in
function — just stacked instead of offset. Build **14/14**, gate **0 HARD / 0 SOFT**.

---

## 2026-06-26 — Headband↔slider junction: Beyer-style two-piece clamp

Maker review: the bow was posed THROUGH the slider (intersecting the post) and never
actually mounted. Designed the real junction — a Beyer-style two-piece clamp.

- The slider collar's OUTBOARD (+X) face is now the INNER plastic piece: the band's metal
  end seats on it, a registering RIB enters the bow's open CHANNEL (between the rails) for
  anti-rotation + stiffness, and two M3 inserts sit at the band's end-hole pitch.
- A new COVER plate (`parts/headband_clamp.py`, ACCESSORY) is the OUTER piece: it sandwiches
  the metal and bolts down (2 screws through the band holes into the slider), with a SLOT
  that receives the rib so the band is locked from both sides.
- The thumbscrew moved to the front (+X local) to clear the outboard clamp face.

Pose fix: the band now mounts ALONGSIDE the post (band outermost) — the cup/yoke/post sit a
clamp-offset INBOARD of the bow end, so the post slides PAST the band instead of through it
(fixing the odd intersection). The solid end tab is now purposeful (clamped); the rib does
the anti-rotation, so the band's open pattern stays open. Build **14/14**, gate **0 HARD /
0 SOFT**. First pass — clamp bulk, exact mating, and the worn-pose proportions can be tuned.

---

## 2026-06-26 — Removed the pivot over-rotation stop (free rotation, Grado-style)

Maker's call: the cup now rotates FREELY in the yoke. Dropped the over-rotation hard
stop — the pin on each cup pivot boss + the arc slot in each yoke eye. Reasons: the pin
was a snap-off risk, the slot notch weakened the eye (and made the junction look weak),
and free rotation is a non-issue in practice (Grado headphones rotate freely in the yoke
+ slider with no adoption problem). The M3 shoulder screw is the only tilt joint now; the
eye is a clean bored cylinder. Removed from cup.py (pins), yoke.py (slot fan), gate.py
(`pivot-overrotation-stop` hard + `yoke-stop-slot-web` soft + `_stop_engagement`), and the
`pivot_stop_*` params. Build 13/13, gate **0 HARD / 0 SOFT** (the lone soft warn WAS the
stop-slot web — now gone). `pivot-tilt-clearance` still verifies the ±20° tilt.

---

## 2026-06-26 — Sleek yoke arms (step 2): blocky bars → lofted rounded tubes

The wraparound yoke arms were flat tapered bars (a chain of ~32 trapezoid extrusions)
and read "blocky" — sharp 90° edges ran the length of each arm. The build-notes had
logged this as accept-and-flag (#5) because every rounded-tube attempt previously
fragmented on this OCC build, with a build123d port as the escape hatch. This pass
de-blocks the arms in **pure cadquery, no port**.

**What changed.** Each arm is now a single `cq.Solid.makeLoft` through ~13
rounded-rectangle sections placed perpendicular to the quarter-ellipse tangent (width
tapers 9→6, thickness 6, `yoke_arm_corner_radius` 2 mm corner arcs). The rounding lives
in the swept 2D section — a hand-built wire of 4 line segments + 4 tangent arcs (the
`.fillet()`/`fillet2D` paths are dead once the part has cuts/unions, so the arc wire is
built by hand). A plane cut across an arm now shows ARCS, not a rectangle: no sharp edge
runs along the arm. Eyes, Ø3.4 bores, junction hub, Ø8 post, and the 25-cylinder stop-slot
fan are copied verbatim; bores + slots still cut LAST. The post stays a clean Ø8 cylinder
(it slides + swivels in the slider collar bore — must not be tapered).

**Why loft.** Three constructions (sweep, loft, rounded-bar-chain) were spiked and
adversarially verified on the real OCP 7.8 kernel (workflow). loft + sweep both scored
STRONG (0.95); the bar-chain was only WORKABLE (a knuckled segmented form with non-manifold
STL seams). loft won the tie — the smoothest *continuous* tube, built via `makeLoft` + a
hand-built arc wire rather than the less-reliable Sketch-fillet path.

**Verification.** make_yoke() → 1 valid solid (~10.6 cm³). Gate 0 HARD: manifold:yoke,
pivot-tilt-clearance (1055 ≤ 1237 mm³), pivot-overrotation-stop (free ±20°, blocked ±35°),
and all structural checks PASS. No assembly.py / gate.py / params edits needed beyond
promoting the corner radius to `yoke_arm_corner_radius` (project rule 1) — a clean drop-in.
The old best-effort yoke fillet (which always warn-skipped) is gone. Updated
cadquery-build-notes #5: the "yoke stays a flat bar" workaround is superseded — a
perpendicular-section loft rounds it in pure cadquery, no build123d port.

Open: corner radius is `yoke_arm_corner_radius` 2.0 (verified; 2.5 also builds for a
rounder read). Test print to confirm arm stiffness + pivot friction/feel with the new
section.

---

## 2026-06-26 — Yoke mechanism de-bulk (step 1): slider block → slim clamp collar

Maker review: the yoke / post / slider reads blocky, and the lengthened post poked into
the bow at the slider. Talked through the design space (DT770 blade-in-fork, minimal rod
gimbal, self-adjusting band). The deciding constraint: the maker needs SWIVEL without a
weak joint — and the round post is exactly that (slide + swivel in ONE robust bearing; a
flat blade can't swivel, so it'd force a separate small joint = the weak point we're
avoiding). So we KEEP the round post and attack the bulk directly instead.

Step 1: replaced the box slider (42×26×18) with a slim CLAMP COLLAR — a rounded barrel
around the post + a slim 2-bolt mount tab for the bow + the side thumbscrew. The post
slides + swivels in the barrel bore; the thumbscrew clamps both (Grado set-and-lock,
unchanged). Gate slider checks reworked (`slider-collar-wall`, `slider-mount-bores-in-tab`,
dropped the box-only ones). Interference fixed: the collar sits at the post TOP, so the
post no longer pokes up into the bow.

Build note (kernel): a cylinder boss/tab that tangent-KISSES the curved barrel left two
disjoint solids (the manifold gate caught it) — both now overlap DEEP into the barrel to
fuse to one solid. A flat-faced block hid this; a round barrel surfaces it.

Still to do (de-bulk 2…n): taper/flute the post (slimmer look, same Ø8 strength), sleek
the yoke arms as swept rounded sections, and optionally a more skeletal mount. Build
13/13, gate 0 HARD.

---

## 2026-06-26 — Bow X-pattern (from the maker's photo) + leather-look headband pad

Maker sent photos of the real metal bow + a Beyerdynamic leather headband pad.

**Bow — open rails + central X (corrected, twice).** My earlier "solid strip" call was
wrong, and so was the first redo (a central X cut into an otherwise SOLID band — it filled
the space between the rails). The real bow is HOLLOW between two outer rails: the rails run
the full length, the space between them is open, the solid END TABS carry the holes, and a
single central X braces the middle. Final build does exactly that — open the between-rails
space over the spans outside the centre, then the X's four-triangle voids in the middle
(`bow_pattern_enabled=True`, `bow_pattern_length` 110 mm, `bow_pattern_bays` 2), defined by
developed LENGTH so the span is the same at any radius. Length UNCHANGED — the maker's flat
sample is longer than the Beyer, so per their note I referenced only the PATTERN + holes,
not its length. End holes stay outboard (spacing 22) per the photo; exact layout dialable.

**Headband pad — leather cushion look, no buttons.** Added transverse PLEAT seams
(`headband_pad_pleats` 7, rounded grooves) quilting the head-side face so it reads like a
Beyerdynamic leather headband pad — deliberately WITHOUT the snap buttons (kept generic,
not a specific product). Still wraps the band over the full central arc.

Build 13/13, gate 0 HARD.

---

## 2026-06-26 — Maker review: cable exits, longer post + thumbscrew, wrapping headband pad, earpad, solid bow

A batch of maker-review fixes toward a finished-looking headphone. Build **13/13** (new
earpad reference), gate **0 HARD**.

**Cable exits.** A hole through each cup's −Y wall — the BOTTOM when worn (T_cup maps cup
−Y → global −Z) — for the driver cable (`cable_exit_diameter` 5, at the pivot mid-height,
clear of the ±X pivot bosses). Sized for a cable + optional grommet (TBD).

**Yoke post + thumbscrew.** The travel post was too short for real use: `yoke_post_length`
34 → **52** (≥ slider block 26 + travel 18 + grip), so the slider stays engaged across the
whole head-size range. Added the M4 thumbscrew (the height lock) as a knurled mockup
(`hardware.make_thumbscrew`), posed in the assembly tip-on-the-post, head out the slider's
+Y boss — the Grado-style lock now reads in the model.

**Headband pad — full arc + wraps the band.** Was an 80° crown sliver on the bow's inner
face. Now a full-arc cushion (spanning between the end tabs) that WRAPS the band: head-side
cushion + a lip over the top + walls up both edges, with the band nested in a channel
(`headband_pad_wrap`, `headband_pad_channel_clearance`). Split into its OWN toggle group
(`headband_pad`) so the website explode view can disable it on its own.

**Earpad mockup (new `parts/earpad.py`, REFERENCE).** A generalised round cushion (torus
primitive + flat base; OD 100 / ID 60 / ~18 mm tall) so the assembly + site read like a
real headphone. Builders bring their own from the Beyerdynamic range or aftermarket
(Brainwavz, Dekoni); dims are a generic ESTIMATE to refine. Posed on each cup front, own
toggle group (`earpad`), listed as `bought` in the manifest.

**Bow → solid band (mimic the real Beyer bow); end holes outboard.** The all-over X-truss
was a printed/DIY aesthetic; the bought metal head bow is a SOLID strip, so the truss is
now OFF by default (`bow_truss_enabled=False`) and the reference reads like the real band.
Moved the end-tab screw holes toward the outer edges (`bow_endtab_hole_spacing` 14 → 22;
the slider's mount bores follow). EXACT hole layout still TBD — no headband photo is in the
repo; flagged to re-share/measure it to match the real part.

Website: the parts viewer is data-driven from `daily-driver.groups.json`, so the new
`earpad` + `headband_pad` toggle groups appear automatically once the GLB + manifest deploy.

---

## 2026-06-26 — Guard clears the dome's DYNAMIC (excursed) travel, not just its rest height

Maker flagged that the diaphragm MOVES — the grille has to clear the dome's forward-most
*in-play* (excursed) position, not just its rest height, or it rubs at high SPL. Added
`driver_dome_excursion` (ESTIMATE **1.0**, a conservative 40 mm-driver placeholder —
MEASURE) and reworked the guard budget: floor = seat + dome_proud + **excursion** +
clearance. With the 1 mm seat the excursed dome peaks at z3.5; the guard sits z4.0–5.5
(0.5 mm margin beyond excursion, 0.5 mm pad setback) — fits the 6 mm baffle. New SOFT
gate check `guard-dome-excursion` tracks it, and baffle.py warns (incl. "BLOWN") if a
measured dome/excursion overruns the budget — levers in order: shallower seat, thinner
guard, deeper baffle. Build 12/12, gate 0 HARD.

---

## 2026-06-26 — Driver mount reworked: shallow seat + collar (not a deep recess); rings+spokes grille

Maker review of the baffle front: the driver cone poked through the guard, and the
6-spoke guard read too open/fragile. Both fixed — and the root cause was the driver
MOUNT, not the guard.

**Shallow seat + locating collar, not a deep recess (maker's idea).** The 3 mm back
recess pushed the driver forward so its dome (proud 1.5) sat at z4.5 — jammed against
the 3 mm front lamina, fighting the guard for room (0.3 mm). Reworked to a **1 mm seat**
the driver rim registers into, plus a short **collar wall** (`driver_collar_height` 2.5,
`driver_collar_wall` 2.0) around the driver on the back for lateral location. The driver
now sits 2 mm further back → dome tip at z2.5, a clean **1 mm clearance** to the guard
with NO extra baffle thickness. The collar is kept SHORTER than the driver's
behind-baffle protrusion (4 mm) so the clamp ring still presses the rear rim to seal —
and the 1 mm seat leaves a lip for a foam gasket the clamp compresses (maker's intent).
`driver_clamp_standoff` is now DERIVED (= body_depth − seat = 4); the assembly and the
`driver_coupon` follow automatically (coupon updated to include the collar).

**Driver guard → concentric rings + radial spokes.** Replaced the bare 6 spokes (too
open, fragile) with 2 concentric rings tying 6 radial spokes — a classic driver grille,
far stiffer, still airy. With the dome dropped, it sits at full thickness (1.5) with
1 mm dome clearance + 1 mm pad setback (no more squeeze warn).

Build 12/12, gate 0 HARD / 1 SOFT (the yoke stop-slot web). NB `driver_dome_proud` is
still a REF estimate (1.5) — the 1 mm clearance is real margin above it, but measure the
real dome to lock it; small deltas retune the seat/clearance with no baffle-thickness change.

---

## 2026-06-26 — Fit coupons, driver-clamp soft-round, build123d port deferred

Build **12/12** (two new coupons), gate **0 HARD / 1 SOFT** (the pre-existing yoke
stop-slot web).

**build123d yoke port — DEFERRED (not now).** The open "soft-round yoke" item is gated
on the full build123d pipeline port already scoped in `docs/cadquery-build-notes.md`
(2026-06-25): build123d builds the round-section yoke this OCC build can't, but it's a
*planned* port of every part + build/gate/assembly into a clean isolated venv — not a
one-part scramble (installing build123d into this venv pulls OCP 7.9.3 alongside the
pinned 7.8.1 and silently swaps the kernel under the verified build). Decision: the yoke
stays the gate-clean flat bracket; the port is a dedicated future effort. Form waits on
function — nothing is print-verified yet, so this session went to fit coupons instead.

**Fit coupons (new `parts/coupon.py`, two ACCESSORY pieces).** Small printable QA parts
that isolate a toleranced interface so it's checked against real hardware BEFORE a full
cup/baffle print. Every FIT dimension DERIVES from the real interface params (the coupon
can't drift from the part it validates); only coupon scaffolding (`coupon_*`) is local.

- `driver_coupon` — the baffle's BACK driver interface: recess Ø39.8 × 3 (the 39.5
  driver nests, 0.3 clr), 3 standoff bosses (h2 = body 5 − recess 3) at the Ø60 clamp
  BCD with M3 insert bores. The real `driver_clamp` ring bolts on → confirms the
  rear-rim capture + standoff height against the real driver. Central recess puck + 3
  spokes (trims the full Ø77 plate to just the bits under test). 1 solid, ~6 cm³.
- `pad_coupon` — FULL grip ring at OD 91.44 + the DT770 lip (ext 5.08 × 2.0). Full ring,
  not an arc: "does the body grip ~91.4?" is a HOOP question; an arc lets the elastic
  skirt splay and under-reads the grip. 1 solid, Ø101.6 brim × 15.

Coupons get STL+STEP but are skipped from the web GLB/render (QA tools, not gallery).

**Driver clamp soft-round (maker request).** Rounded the sharp 90° corners: necked the
posts (`driver_clamp_post_width` 6 < ear pad 9) so the post↔ring and post↔pad junctions
are real reflex corners, blended with a 3D fillet, plus a perimeter rim roundover. This
OCC build's ceiling here is tight — an empirical probe found the junction fillet VALID
only at **0.8 mm** (0.9–1.1 silently invalidate the solid, ≥1.2 hard-fail), rim roundover
at **0.6**. Locked those, and made the fillet application defensive (`_safe_fillet`: keep
only if the solid stays valid, else skip). Subtle but real soft; that a bigger radius
won't take is one more reason the build123d port (its fillets hold where OCC's refuse)
earns its place.

---

## 2026-06-26 — Driver MEASURED (39.5 mm OD, 5 mm tall, magnet 27×3)

Real driver measured, replacing the REF estimates. `driver_od` 42 → **39.5**,
`driver_body_depth` 8 → **5**, magnet **Ø27 × 3** (was 26 × 5). Cascade: the diaphragm/
dome dropped to **34** (must be < the 39.5 frame) and `driver_seat_ledge` 3.5 → **2.5**
so the derived aperture (od − 2·ledge = 34.5) still clears the 34 diaphragm. Clamp
follows the thinner driver: recess depth 3 → **2**, standoff 5 → **2** (= body_depth −
baffle recess_depth). Mockup updated (basket Ø39.5 × 5 + magnet behind; the wider front
flange dropped since the outermost dia IS the 39.5 rim). Build 10/10, gate 0 HARD / 1
SOFT; the assembly stack (driver seated, clamp on the rear, magnet through the centre)
still reads. Diaphragm + the clamp recess/standoff stay estimates pending a fit print.

---

## 2026-06-26 — Driver mockup + clamp-ring orientation fix + baffle back to 4 screws

Maker review of the one-piece cup. Build 10/10, gate 0 HARD / 1 SOFT.

- **Baffle screws 3 → 4** (maker's choice; reverts my "lighter" 3). The 6 small holes
  the maker saw AROUND the driver are the controlled VENTS (`baffle_vent_count=6`,
  Ø2) in the flat ring between the aperture and the bolt circle — they connect the
  front ear-cavity to the rear cup-cavity (a minor tuning knob; largely redundant with
  the wide-open lattice back, so a candidate to drop in the acoustic loop).
- **Driver MOCKUP added** (`parts/driver.py`, REFERENCE — not printed): a representative
  40 mm dynamic driver (frame + mounting flange + dome + rear magnet) so the
  driver↔baffle↔clamp fit reads in the assembly.
- **Clamp-ring orientation FIXED.** It was a proud LIP pressing the flange (wrong, per
  the maker). Now it's a RECESS: the driver's rear nests slightly INTO the ring, the
  recess wall captures the driver's outer edge, and the recess floor (an inner
  shoulder) bears on the back of the frame rim — pressing the driver forward into the
  baffle. The magnet protrudes back through the open centre.
- **Clamp now IN the assembly** (was accessory-only): posed behind the driver, bolting
  to baffle-back STANDOFF bosses that reach back ≈ `driver_body_depth − driver_recess_
  depth` to meet the ring at the driver's rear. Added driver + clamp to the parts
  viewer's earcup group. Verified the stack geometrically (driver seated, clamp on the
  rear rim, magnet through the centre, standoffs meeting the ears).
- Driver-fit dims (flange/magnet/standoff/recess depth) are REF / driver-measured-pending.

---

## 2026-06-26 — Reverted the separating earcup → back to ONE-PIECE cup

The maker reconsidered the modular split and decided the tradeoffs weren't worth it:
the printed THREAD is the finickiest thing in the build (FDM threads need a clearance
coupon, can cross-thread, wear), and the whole split added real assembly/seal
complexity for a benefit (swap open↔sealed / change damping without reprinting the
front) that doesn't justify it for a build-once product — especially since damping is
already reachable from the FRONT (pull the baffle + driver). So: back to a one-piece
cup. (The modular Stages 1/1b/2/3 — split, lattice grille, thread, O-ring seal — and
their eval reasoning stay in git history + the entries below if it's ever revisited.)

**Removed:** the `frame`/`module` split + `_frame_module_split` (cup is one printed
part again); the single-start thread + `parts/thread.py` + the `joint_thread*` params;
the Stage-3 collar + axial O-ring groove + bottoming shoulder + all `joint_*` params;
the joint + Stage-3 + forward-pivot gate checks; the stale frame/module GLBs + renders.
`cq_warehouse` stays pinned in dev reqs (still used for the heat-set-insert viz).

**Kept (all independent of the split):** the triangular ×3 lattice grille + flush
logo, the buttressed baffle bosses (now floored on the back floor again, full-height +
base flare), `baffle_screw_count=3`, the 3-bolt driver clamp ring, the Grado-style
yoke post + thumbscrew height adjust, the 4 in cup OD + lip.

**Pivot moved back to mid-height** (`cup_total_height/2`) — it was only forced forward
to land on the frame for the split; mid is the balanced clamp position again.

**Open/sealed + damping, the one-piece way:** damping is set/changed from the FRONT
(baffle + driver off, then the clamp ring back on); open vs sealed = two cup variants
you reprint (the grille is integral). Build 9/9, gate 0 HARD / 1 SOFT.

---

## 2026-06-26 — Stage 3: axial O-ring seal + hard bottoming shoulder

The frame↔module joint now SEALS for the closed-back variant. Per the eval, the
O-ring squeeze is set by GEOMETRY, not thread torque. Build 10/10, gate 0 HARD /
1 SOFT; frame + module each one valid solid.

- **Local COLLAR** (`joint_collar_diameter=98`, ≤ the 101.6 lip envelope): both parts
  bulge the OD at the joint band to make a seal face OUTBOARD of the thread — the
  6.7 mm wall is fully spent on the thread, so a 3.3 mm axial groove has nowhere else
  to go (the eval anticipated this collar). Module flange below the parting plane,
  frame collar above; their flat faces meet at z=parting.
- **Axial O-ring** (not radial — a radial gland leaks along FDM layer lines):
  AS568 dash-2xx, **CS 2.62**, mean seal Ø **92**. The GROOVE is on the MODULE's
  up-facing flange so it prints **floor-up** (the only FDM-airtight sealing face).
  Groove **depth 2.1 → ~20% squeeze**, **width 3.3 → 78% fill** (< 85%, no hydraulic
  lock). The OPEN lattice module just omits the O-ring; the SEALED module fits it.
- **Hard bottoming SHOULDER:** the collar lands either side of the groove (in 1.0 /
  out 1.4 mm) bottom plastic-to-plastic; the spigot top is held `joint_seat_clearance`
  (0.3 mm) short of the socket ceiling so this z=parting shoulder is the stop. So the
  squeeze (and the cavity volume) is capped by geometry — independent of how hard the
  thread is twisted.
- **Gate +5:** `joint-gasket-squeeze` (12–25%), `joint-groove-fill` (≤85%),
  `joint-shoulder-lands` (≥0.8 both sides), `joint-collar-within-lip` (≤101.6); the
  frame/module manifold checks confirm the collar+groove still build as one solid.
- **Open / not verified:** needs a print + the actual sourced O-ring to confirm the
  seal and the seated squeeze (the eval's Stage-3 seal coupon — water/pressure or an
  REW low-freq sweep). The collar adds a joint band (a few grams) — the cost of the
  integrated seal; a smaller O-ring (CS 1.78) would shrink it if weight bites. Driver
  clamp + thread-coupon prints still pending before this is print-and-assemble ready.

---

## 2026-06-26 — Driver clamp ring, buttressed bosses, Grado-style yoke height adjust

A batch of maker-driven mechanical changes (3 committed checkpoints). Build 10/10,
gate 0 HARD / 1 SOFT throughout.

**Driver clamp ring (new part, `driver_clamp`).** The maker wants the driver held by
a 3-ear clamp ring (their exhaust-flange-style prototype) instead of just dropping it
in. `make_driver_clamp` is a 3-ear ring with a raised inner LIP that presses the
driver's mounting flange and an open centre clearing the magnet; it bolts to 3 M3
heat-set inserts on the baffle BACK (small bosses at bcd 60 / r30), independent of
the baffle→frame mount. The bolt circle sits BETWEEN the vents (r26) and the frame
holes (r35), and the 3 clamp bosses (0/120/240) interleave with the 6 vents (offset
30°) → 21° clear. Gate: manifold + bcd-band + clears-vents + catches-flange. It's an
ACCESSORY (printed, gallery-shown; not posed in the assembly since the driver itself
is a bought part not modelled). Driver-fit dims are driver-pending.

**Baffle screws 4 → 3.** Lighter, a stable 3-point plane, matches the 3-fold clamp.
(The maker counted "6 holes" — those are the 6 acoustic VENTS; the mount screws were 4.)

**Frame baffle-bosses buttressed.** The maker flagged the bare boss columns as
snap-off fragile. They're now built as a column + a wider base FLARE that merges into
the cup wall over a much wider arc than the thin lens, built solid THEN bored
(round-before-cut — a base fillet here makes an invalid solid). `baffle_boss_diameter`
10 → 12 (deeper embedment + thicker bore wall). Reach (col 41 / flare 42.5) clears the
female-thread valley.

**Yoke height adjustment — Grado HP1000-style post + thumbscrew (`#4`).** Replaced the
fixed swivel hub/bore with a real vertical SIZE adjustment: the yoke carries a round
POST (Ø8) that SLIDES through the slider block, locked by an M4 THUMBSCREW pressing
the post (friction, no detent — like Joe Grado's HP1/HP1000; Beyer's friction-clip in
the block is the noted alternative). The round post in the round bore also lets the
cup SWIVEL (fore-aft seal conform) when the screw is loose; tightening locks both
height + swivel. `slider_block_depth` 16 → 18 so the central post bore keeps a ≥2 mm
wall to the bow-tab seat. Gate: `yoke-post-structural`, `slider-postbore-wall` (2.8),
`slider-mount-clears-postbore`; the old swivel-hub checks retired. BOM gains the clamp
screws + the M4 thumbscrew/insert.
- **Trade-off logged:** a single round post + side thumbscrew locks height AND swivel
  together; if a free-in-use swivel proves worth it, add a separate swivel joint below
  the slide (or a height-only key). Set-and-lock is the HP1000 norm and fine for now.
- **Not verified:** the post slide fit (0.4 mm) + the thumbscrew grip want a print;
  the clamp's exact lip/standoff is driver-measured-pending.

---

## 2026-06-26 — Stage 2: single-start coarse thread on the joint (twist-lock)

The frame↔module joint now carries a real printable THREAD (was a plain slip
register): the module spigot gets the EXTERNAL/male thread, the frame socket the
INTERNAL/female thread, via `cq_warehouse` `IsoThread` (single-start, coarse). Build
9/9, gate 0 HARD / 1 SOFT. Both parts build as ONE valid solid — the eval-flagged
union fragmentation did NOT occur at this sizing.

- **Sizing — Ø86 / pitch 3, NOT the eval's Ø84 / pitch 4.** In THIS shiplap the
  6.7 mm wall must hold: male core + thread depth + clearance + frame outer wall.
  At Ø84/pitch-4 the male solid core collapsed to ~0.8 mm (well under the 2 mm
  floor). A coarser-but-SHALLOWER pitch-3 thread at Ø86 (r43) is the sweet spot —
  verified in the venv: male core **2.38**, frame wall **2.37**, female crest **41.7**
  (clears the baffle bosses at r40). New params: `joint_interface_radius` 42 → **43**
  (the thread major radius + lap interface), `joint_thread=True`, `joint_thread_pitch=3`.
- **Fit:** 0.35 mm radial clearance — female valley = male major + 2·clr (Ø86.7). The
  spigot core is sized just past the external thread root (`min_radius + 0.15`) so the
  thread fuses to the core as one solid.
- **Import-guarded (`parts/thread.py`):** the thread wraps `IsoThread` (re-wrapped as a
  plain `cq.Solid` so OCC transforms don't re-invoke its constructor). If `cq_warehouse`
  is absent or a thread won't build, the joint DEGRADES to the plain slip register
  (still one valid solid) — VERIFIED — so build + gate stay green on core deps.
  `cq_warehouse` PINNED to its verified commit in `requirements-dev.txt`.
- **Gate:** `joint-module-spigot-wall` is now thread-aware (checks the solid core@root,
  not the crest envelope); added `joint-female-clears-bosses`. The frame/module
  one-valid-solid manifold checks remain the real go/no-go for the thread.
- **Still open / NOT verified:** the thread fit is unprinted — needs a 2–3-turn male+
  female COUPON print to confirm it hand-threads at the 0.35 clearance (the eval's
  Stage-2 coupon). The hard bottoming SHOULDER + axial O-ring GASKET are Stage 3. The
  3-lug bayonet remains the live fallback if a print shows the thread won't seat.

---

## 2026-06-25 — Per-part GLBs for the website's 3D parts gallery

`build.py` now exports a per-part GLB to `docs/models/<part>.glb` (committed,
Pages-served) for every printed + accessory part, alongside the existing assembly
GLB — so the makerphones website's parts gallery can show each part in 3D (not just
the static render poster), letting the maker spin/inspect individual geometry. A
neutral mid-grey colour so parts read in the viewer's neutral environment (the dark
charcoal was hard to see). No geometry change; build 9/9. (Paired with website-side
viewer upgrades: brighter lighting, a bigger explode, a fullscreen button, and the
per-part 3D cards — those live in the makerphones repo, not here.)

---

## 2026-06-25 — Bottom-seal homework: asymmetric pins vs asymmetric pads

The maker asked us to do the homework on the IDEAL yoke↔cup pivot placement —
front-to-back and ASYMMETRIC pin positioning — as a possible alternative to the
expensive/hard-to-source asymmetric earpads makers use to fix the weak bottom seal. A
focused 4-lens adversarial workflow (corrected kinematics, pads-vs-geometry, prior
art, this-design) answered it. (This also CORRECTS a DOF mislabel in the earlier
pivot/seal entry: the TILT DOF — rotation about the front-back axis — IS the
top-vs-bottom seal adjuster; the SWIVEL is front-vs-back.)

- **Fore-aft placement: wrong knob.** Fore-aft of the cup↔yoke attachment is the
  SWIVEL's domain (front-vs-back balance), orthogonal to the bottom (top-vs-bottom)
  seal. Don't chase the bottom seal with it.
- **Asymmetric pins ALONE: do nothing.** A free, low-friction hinge self-seats to the
  one angle of ZERO net moment, so any static axis change (off-centre, canted, or a
  built-in toe-in *at rest*) only relocates the REST ANGLE — the hinge launders the
  bias away. Keep the pins EXACTLY COLLINEAR (a bearing/anti-bind requirement, NOT a
  seal lever). Put all seal asymmetry in the STOP / SPRING / DETENT, never the pin line.
- **What actually holds bottom pressure** (ranked): (1) a light SPRUNG/preloaded
  toe-in about the existing M3 axis (~150–250 N·mm → ~3–5 N bottom-rim force) — best,
  force-regulating, conforms across heads/glasses; (2) an ASYMMETRIC TOE-IN hard stop
  by re-clocking the existing `pivot_stop_slot` (~1.5–2°) — but a bare stop carries ~0
  load unless a preload or sub-centroid clamp drives the cup into it; (3) an asymmetric
  DETENT/friction (Bose US10334352B2 pattern) — position-holding, drifts; (4) biasing
  the CLAMP RESULTANT ~5–15 mm below cup centre via the slider/hub — front/back-neutral.
- **Can geometry replace an asymmetric pad? PARTIALLY.** It fixes a PRESSURE deficit
  (bottom touches but lightly) — so the expensive asymmetric pad is avoidable there.
  It CANNOT fill a SHAPE GAP (daylight at the jaw/temple/glasses); that needs added
  material — but the cheap in-house substitute is **cup-rim bottom loft** or a 2–3 mm
  **foam wedge shim** under the pad arc, NOT a custom pad. Open-back forgiveness (a
  small leak ≠ bass roll-off) makes symmetric-pad-plus-geometry viable here.
- **Hybrid-D needed? NO (reconfirmed).** Every held-pressure lever acts ABOUT the
  existing collinear axis at `pivot_boss_z=24`; none needs the axis relocated. Moving
  the axis forward/high is the hybrid-D move and only changes rest angle on a free
  hinge — the least useful lever. Mid-split stands.
- **DIAGNOSE FIRST (print-dependent), so nothing is implemented yet:** print the
  symmetric Dekoni + leak/pressure-paper the bottom rim to tell PRESSURE deficit from
  SHAPE gap; that decides whether we add the sprung toe-in (RANK 1) or rim loft. When
  we do: PREREQUISITE = re-clock `pivot_stop_slot` to the worn rest pose (still
  symmetric about −Z / ~90° off per the assembly flag) before any toe-in. Planned
  params (default off): `pivot_tilt_preload_Nmm`, `pivot_toein_degrees`(+location).

---

## 2026-06-25 — Assembly/preview now shows the modular split (explodable at the joint)

The web preview + parts viewer were still posing the unified `make_cup` shell — they
now use the real split. `assembly.py` poses `make_frame` + `make_module` as separate
nodes (`frame_R/_L`, `module_R/_L`), so the GitHub-Pages GLB the makerphones manual
loads shows the modular earcup and the parts viewer can EXPLODE it at the joint. The
`SUBASSEMBLIES` earcup group is updated to `frame/module/baffle` (the public node
contract the viewer reads); the rear module is a touch darker so the split reads when
exploded. Dropped the orange `grille_dot` accent cap from the assembly (the logo is
flush single-colour now — the cap stays a buildable optional accessory). No geometry
change; build 9/9, gate 0 HARD / 1 SOFT. (If the website viewer hardcodes any old
`cup_*` node name rather than reading the manifest, it needs the matching rename.)

---

## 2026-06-25 — Stage 1b: structural lattice grille; pivot/seal eval → mid-split confirmed

Two outcomes this session: the new grille, and the architecture decision that settles
whether to keep the mid-split or go hybrid-D. Build 9/9, gate 0 HARD / 1 SOFT.

**Grille (Stage 1b) — triangular ×3 lattice, flush logo.** Replaced the old
"logo-as-structure" grille (fragile yet bulky at once) with a rigid TRIANGULAR ×3
mesh (three opposing bar layers at 0/60/120°) carrying the protection + stiffness,
and the LOGO rings + dot riding FLUSH on top (single colour, co-planar — the maker
will paint/sticker/leave-black). The mesh prints self-supporting (cup builds
grille-face-down). New params `grille_lattice_member_width=2.2`, `grille_lattice_pitch`,
`grille_lattice_angles=(0,60,120)`; retired the spoke/support-ring params; gate's
`grille-member-width` now measures the lattice bar + logo rings.
- **Pitch opened 11.5 → 16.** The maker's explorer settings (member 2.2 / pitch 11.5)
  gave only **0.274 open** against the real BOLD logo (the rings alone cover ~45% of
  the zone) — below the 0.30 floor. Pitch 16 → **0.385** (near the 0.40 target, in
  band), bold logo preserved. Denser mesh later is possible by thinning the logo rings.

**Pivot / seal eval — DECISION: keep the MID-SPLIT, no ribs.** A 4-lens adversarial
workflow (kinematics, seal/acoustics, real-headphone prior art, this-design fit)
answered the maker's questions:
- **Ideal pivot:** collinear pins, 180° opposed, axis through the cup centre, kept
  FREE/low-friction so the cup self-seats — the design already has this. Axis height
  ideally near the pad plane (z36); current z24 is 12 mm behind, but raising it is
  only **second-order** (friction lock-in, contact smear, donning — NOT a static
  moment: a free hinge self-seats to zero net moment regardless of depth).
- **Exactly-opposing pins: YES, keep them.** Crux distinction the maker asked for —
  pin COLLINEARITY is a BEARING requirement (clean revolute, no binding/insert-saw),
  NOT a seal lever. Don't cant/stagger/offset the pins (over-constrains, kills
  self-seating). The seal lever is the CLAMP RESULTANT vs the pad centroid.
- **Bottom seal is won in the SHARED clamp path**, identical for both architectures:
  clamp-resultant position + magnitude (primary), pad compliance at the bottom, a
  small ~2° toe-in, and free tilt+swivel joints. The vertical swivel equalizes
  FRONT-vs-BACK, not top-vs-bottom (there is no roll DOF).
- **Hybrid-D gives NO first-order seal advantage** (all 4 lenses converge). Its only
  seal-relevant freedom — advancing the axis forward to the pad plane, which the
  mid-split can't reach (capped at `pivot_boss_z=24` by `parting_z+lap ≤ 24`) — is
  second-order and pad-absorbed. Not worth the ribs + fatigue on a seal-forgiving
  OPEN back. **Reserve hybrid-D** as a documented upgrade path only if a test print
  shows real pad cocking, or for a NON-seal reason (boss packaging, cable routing).
- **Seal levers to apply later** (architecture-independent, when we tune fit): bias
  the clamp resultant toward the bottom-front of the centroid; ~2° rest toe-in; keep
  the shoulder-screw + swivel back-driving freely (slip fit, no preload); a softer/
  taller bottom pad segment; do NOT offset the axis high or break collinearity.
- **Open (test-print items):** confirm the printed joints self-seat (low friction);
  measure the compressed-pad skin-contact centroid; pressure-map whether the 12 mm
  axis setback actually cocks the pad before spending any pivot-height work.

---

## 2026-06-25 — Modular earcup: split into FRONT FRAME + REAR MODULE (Stage 1)

The earcup is now a two-part interchangeable design (maker goal: swap the grille,
change damping, run open↔sealed without reprinting the structure). Decided after a
5-lens adversarial eval of "Architecture D + coarse multi-start thread + gasket"
(see the workflow synthesis): commit to D, but **single-start** thread, an **axial
O-ring seal set by a hard bottoming shoulder**, and **all hinge load in the frame**
— staged so the unproven thread joint is isolated/gated before it's fused in, with
a bayonet as the live fallback. This entry is **Stage 1**: the split + parting line
+ forward pivot + a simple slip register. Build 9/9, gate 0 HARD / 1 SOFT.

- **`cup.make_cup` stays the whole reference shell**; two PRINTED parts derive from
  it by splitting at `parting_z` (co-located in `cup.py`, no cross-part import):
  - **`make_frame`** — permanent FRONT frame: baffle seat, pad lip, the yoke pivots,
    and the joint socket. The hinge load path lives here, intact.
  - **`make_module`** — removable REAR module: cavity + grille + joint spigot.
- **Joint = a telescoping SHIPLAP** (continuous 91.44 OD, no external collar): the
  module's inner spigot `[cav_r .. joint_interface_radius=42]` rises one `lap` (6 mm)
  and the frame's outer wall sleeves down over it; the spigot top bottoms on the
  frame wall (the seat). Stage-1 retention is this slip register. New params:
  `parting_z=18`, `joint_register_lap=6`, `joint_interface_radius=42`,
  `joint_register_clearance=0.35`.
- **GEOMETRY FINDING — "forward pivot, no ribs" lands the split at MID, not behind
  the baffle.** The Ø12 pivot boss must sit on the frame; pivot(12) + lap + baffle
  boss(6) must fit between `parting_z` and the 36 mm rim → `parting_z + lap ≤ 24`,
  so the most-forward no-rib parting is ~18 (≈ architecture B). A *truly* forward
  parting (module owns most of the cavity) needs the hybrid-D **ribs** to move the
  pivot off the frame — the documented upgrade path (the code is `parting_z`-driven,
  so that's a param + rib change, not a redo). The module still does the core job:
  grille swap, damping access, open↔sealed.
- **Forward pivot** (`pivot_boss_z` now `parting_z + boss_radius` = 24, was mid 18):
  boss spans z18..30 on the frame's intact outer wall. **Baffle bosses** now floor
  at `parting_z + lap` (24, frame-only) so the lap relief never severs them; their
  base fillet is dropped (the boss floors in open cavity now — no floor to round to,
  and filleting the floating base made an invalid solid; the wall blend still ties it).
- **Gate +8 HARD** (all PASS): `frame`/`module` manifold (one valid solid each — the
  real buildability gate), `joint-clears-baffle-bosses`, `joint-frame-wall` (3.37),
  `joint-module-spigot-wall` (3.0), `joint-seat-land` (3.0), `joint-bosses-above-lap`,
  `baffle-boss-houses-insert`, `pivot-on-frame`, `pivot-within-rim`.
- **Not yet** (next): swap the module grille to the triangular-×3 lattice + flush
  logo (Stage 1b); single-start thread on the lap faces (Stage 2); axial O-ring +
  bottoming shoulder (Stage 3). The **assembly/GLB still pose the unified shell**
  (`make_cup`) so the website parts-viewer node contract (`cup_R/_L`) is unchanged —
  splitting the assembly viz + updating the viewer is a follow-up.

---

## 2026-06-25 — Overall cup OD SET to 4 in (lip 0.2 in); cup body back-solved

First real number from the maker's measurement/decision pass. The maker fixed the
**overall cup size from the outside in**: the very outside diameter, INCLUDING the
retaining lip, is **4 in (101.6 mm)**, and the lip itself sticks out **0.2 in
(5.08 mm)** radially. Overall OD is now the master dimension; the cup body OD
back-solves from it. Build 8/8, gate 0 HARD / 1 SOFT (unchanged yoke-stop-slot web).

- **New tag `SET`** (added to the estimate policy): a dimension the maker fixed by
  DESIGN DECISION — a target to build to — distinct from `ESTIMATE` (a guess) and
  `MEASURED` (a caliper reading).
- `pad_lip_extension` 5.0 → **5.08** (`SET`, = 0.2 in).
- `cup_outer_diameter` (cup-BODY OD, the dia the pad skirt grips behind the lip)
  90 → **91.44** (`SET`), back-solved: `101.6 − 2·5.08 = 91.44`. Verified the model
  measures exactly 4.000 in across the outside.
- **Cascade:** `cup_wall_thickness` 6.0 → **6.72 mm** (still well over the 3 mm
  floor); pivot bosses now **3.28 mm proud**/side (was 4.0) — still proud enough to
  house the M3 insert; gate's boss/wall/pivot checks all still PASS unchanged.
- **OPEN (unchanged):** this is a *sizing decision*, not a pad measurement. Still
  need the Dekoni pad's actual cup-mount skirt Ø to confirm it grips ~91.4 (the body
  OD) — if it grips a different dia, the lip/overall split re-derives but the 4 in
  target can hold by adjusting the lip.

---

## 2026-06-25 — Driver LOCKED: 40 mm (closes the 40-vs-50 question)

The maker locked the driver at the **40 mm class** (not 50). The design already
models this — `driver_diaphragm_diameter` 40, `driver_od` (frame) 42 — so no geometry
change; the open "40 vs 50" decision is now closed. The exact frame OD (`driver_od`,
REF 42) still confirms against the chosen driver's measured frame; aperture / recess
/ guard derive from it. The 50 mm worked example in the adapter-ring comment stays as
an illustration of the parametric step-down, not a target.

---

## 2026-06-25 — Pipeline/process docs + DRAFT print guide (design NOT print-ready)

Correction: an earlier draft of this entry called #1 "print-prototype ready" — it
is NOT. The parts build + pass the printability linter, but the design still needs
real work (measurements, fit, acoustics, the soft yoke, the headband pad, mechanism
detail, + the maker's tweak list). Geometry unchanged here; this is the wrap of
tooling/process. The print guide is a forward reference, clearly marked not-ready.
- **`docs/print-guide.md`** — per-part orientation/supports/material, baseline
  settings, and the first-prototype order (baffle-first against a real driver →
  measure the pad mount → set cup OD → dry-fit → bow). The parts are gate-clean;
  the first set exists to nail the Tier-1 unknowns.
- **`docs/decision-tree.md`** — the order to lock choices (inputs → cup → mechanism
  → chain → style).
- **`docs/measurement-priorities.md`** — Tier 1 (blocks first print) vs Tier 2.
- **`docs/starting-a-new-product.md`** — the product template (fork this repo;
  reuse-vs-reset param map + the cross-cutting checklist).
- **build123d eval** (in `cadquery-build-notes.md`) — it builds the round-tube yoke
  OCC fragments; a planned port is the path to the soft yoke.
- A public **/request intake form** went up on makerphones.com (backend-free,
  unlinked) + the `/headphone-intake` skill for here.

---

## 2026-06-25 — Pipeline docs: build-notes + new-build intake (process, not geometry)

Captured the program-level process so product #2+ start from structure, not a blank
page. No geometry change.
- **`docs/cadquery-build-notes.md`** — the OCC kernel limits this build keeps hitting
  (round before cut; revolve dead; sweep needs `moveTo`; big unions fragment). The
  reference that explains why fillets skip and the yoke stays a flat bar.
- **`docs/new-build-intake.md`** — the intake→brief→build→gate→log pipeline, the
  9-block questionnaire, and a `BRIEF.md` template (grounded in the decisions that
  actually drove this product).
- **`/headphone-intake` skill** (in the project's `.claude/skills/`) — runs the
  intake interactively and writes a brief.

---

## 2026-06-25 — Soft-form pass (cup + slider) + thinner lip; yoke hit a build wall

Softening the design's hard 90° edges for a better in-hand feel — within what this
OCC/CadQuery build allows. Key constraint discovered: **OCC here declines fillets
on any part that already has pockets/bores cut**, so roundovers must go on CLEAN
geometry *before* the cuts (this is also why the boss/yoke fillets have warned-and-
skipped all along). Build 8/8, gate 0 HARD / 1 SOFT.

- **Slider** — all block edges rounded (fillet on the clean box, before the seat +
  bores are cut). A hand-friendly block instead of a hard prism.
- **Cup back** — the 45° chamfer is now a ROUNDOVER (`cup_back_round`, fillet on the
  clean blank). Softer transition.
- **Cup brim** — the front flange edges are rounded (fillet on the clean disc before
  the union), not chamfered.
- **Lip refined** (maker feedback — it was a chunky stub): `pad_lip_thickness` 4 → 2
  (a thin printed brim) and `pad_lip_extension` 3 → 5 (sticks out more). NOTE: at
  5 mm the brim reaches ⌀100 = the pad's outer foam; the exact value is TBD on the
  measured Dekoni pad (may shrink the cup instead).
- **Yoke — NOT rounded (build limit, flagged).** Tried a round-section tube (cf. the
  ddrum wire bracket) four ways — incremental union, batch `combine()`, per-arm
  `combine()`, and a swept circle. Each built a clean single ARM, but every one
  FRAGMENTED into invalid solids the moment the two arms were fused with the
  eyes/hub and the bores were cut. This OCC build can't fuse/cut that geometry
  reliably. **Reverted to the flat-bracket yoke** (robust, the approved wraparound
  shape). Its wraparound curve is smooth but the cross-section edges stay square —
  a future pass (a different kernel for this one part, or hand-finishing the print)
  can soften it.

---

## 2026-06-25 — Earpad lip: radial FLANGE (corrected direction)

The cup lip was extruding the wrong way — an axial wall ringing the baffle's
perimeter (toward the head), which made the baffle look recessed. Corrected per the
maker: the lip is now a radial **flange** at the cup's front OUTER edge that extends
the perimeter OUTWARD (the DT770 "extension of the circumference"), so the pad's
skirt wraps over it and hooks BEHIND. The brim sticks out (to ~r 49), the wall steps
back behind it (the pad's grip undercut), and the **baffle sits flush** (not
recessed) — confirmed by a y=0 cross-section. Build 8/8, gate 0 HARD / 1 SOFT.

- Params: replaced `pad_lip_height`/`pad_lip_wall` with `pad_lip_extension` (3 mm,
  radial) + `pad_lip_thickness` (4 mm, axial); kept `pad_lip_leadin`.
- Gate: swapped `pad-lip-wall`/`pad-lip-clears-baffle` for `pad-flange-extension`
  /`pad-flange-thickness` (both printable).

**OPEN:** exact flange size TBD — measure the Dekoni pad's mounting skirt/groove.

---

## 2026-06-25 — Wraparound yoke (follows the cup, oval, more top clearance)

Restyled the yoke from a straight wishbone to a bracket that **wraps the round
cup** (cf. the Extreme Isolation / ddrum headphones the maker referenced). Build
8/8, gate PASS (0 HARD / 1 SOFT). Verified by a 2-agent adversarial pass.

- **Elliptical wrap.** Each arm now follows a quarter-ellipse from the eye (a, 0)
  at the cup's side up and over to the hub (0, b) at the top — semi-axes
  a = `yoke_pivot_centres`/2 = 49, b = `yoke_fork_height` = 55. Because b > a it's
  **oval, not round**: the gap to the cup grows from ~4 mm at the sides to ~10 mm
  over the top — the extra top room the cup needs to tilt in/out without striking
  the bracket (the maker's exact point). The arm only hugs the cup at the pivots
  (the proud boss = the bearing); it clears the cup shell everywhere else.
- **Beefier for print strength** (the maker flagged the Extreme Isolation plastic
  thickness): `yoke_arm_thickness` 5 → 6, `yoke_arm_width` 8 → 9, hub width 5 → 6.
- Fixed a latent bug uncovered by the rewrite: the stop-slot loop's angle variable
  shadowed the new ellipse semi-axis `a` — renamed it `ang`.
- Pivot kinematics intact: tilt-clearance delta ~1.7% (cup never reaches the arms
  through ±20°), over-rotation stop still engages ≈±29°, all yoke webs structural
  (≥6 mm). Eyes, M3 bores, swivel hub/bore, and stop arc slot unchanged.

---

## 2026-06-25 — Switch to Dekoni 100 mm pad; cup OD → 90 (pad-driven)

The maker chose the **Dekoni Audio Universal 100 mm** (Beyer-type) earpad as the
target. Its outer foam is ⌀100 and the ear opening is ⌀60 (the 60 is the EAR hole,
not the cup mount); the pad's skirt wraps a cup edge smaller than 100 — estimated
**~90 mm** (exact TBD, maker will measure the pad's mounting lip). Build 8/8, gate
PASS (0 HARD / 1 SOFT). Verified by a 2-agent adversarial pass.

- **Cup OD decoupled + set to 90.** `cup_outer_diameter` is now a DIRECT,
  pad-driven field (was a derived `id + 2·wall` = 84). The acoustic cavity
  (`cup_interior_diameter`) is **kept at 78** on purpose — this is a pad/mounting
  change, not an acoustic one — so the wall falls out at `(90−78)/2 = 6 mm`: a
  roomier pad seat that also fully houses the pivot bosses. Added a derived
  `cup_wall_thickness` helper; `wall_thickness` (3) is now just the min-wall floor.
- **Pivot bosses cascade wider.** `yoke_pivot_centres` 92 → **98** so the boss
  outer face stays ~4 mm proud of the wider 90 cup (`pivot_boss_outer_radius` 46 →
  49). Bonus: with the 6 mm wall the boss inner end now stops *in* the wall
  (r_in 40 vs cavity r 39) — the old thin-wall lug into the cavity is gone.
- **Gate +1 HARD** (`cup-wall`: the pad-driven wall must clear the floor). Pivot
  kinematics unchanged at the new span — tilt clearance 523 vs 523, over-rotation
  stop still engages ≈±29°, all yoke webs structural.

**OPEN:** measure the Dekoni pad's actual cup-mount opening and set
`cup_outer_diameter` to it (the lip + pivot proud + everything regenerate).

---

## 2026-06-25 — Earpad retaining lip → cup rim (DT770-style); baffle de-lipped

The maker chose the DT770 approach (from a peeled-back-pad photo): the earpad slips
over a lip at the **cup's outer edge**, so retention lives on the structural cup,
not the baffle. Cup-lip > baffle-lip = simpler/more elegant (their call). Build
8/8, gate PASS (0 HARD / 1 SOFT). Verified by a 2-agent adversarial pass.

- **Cup lip** (`cup.py` step 7): a raised ring at the cup's front OUTER rim — outer
  radius = cup OD/2 (the lip is the outer wall continued forward), wall
  `pad_lip_wall` 2.5 inward, standing `pad_lip_height` **3.5** proud of the rim
  (≈ the Beyer's ~3 mm), with a lead-in chamfer. The pad seats on the rim / baffle
  face inside the lip and its skirt wraps the lip.
- **Baffle de-lipped** (`baffle.py`): removed the old 62 mm FRONT pad lip
  (HM5-style central-ring mount); the baffle is now a clean driver-mount plate.
  Vents re-homed to the ring between the aperture and the bolt circle.
- **Params**: removed `pad_lip_outer_diameter` — the lip OD now = `cup_outer_diameter`,
  so the lip sizes WITH the cup; `pad_lip_height` 5 → 3.5.
- **Gate +2 HARD**: lip wall printable; lip inner bore clears the baffle (the baffle
  still seats inside the lip).

**OPEN:** the cup OD (currently 84) should match the **Brainwavz** pad's mounting
opening — TBD, measure the pad; may shrink the cup. To resize, set the cup OD via
`cup_interior_diameter` and the lip follows automatically.

---

## 2026-06-25 — Headband X-truss + bolt-on slider (mechanism decided)

The maker settled the band styling AND the attachment mechanism. Build 8/8, gate
PASS (0 HARD / 1 SOFT). Verified by a 3-agent adversarial pass (geometry /
faithfulness / consistency) — no blockers.

- **Bow X-truss.** The reference band's central span is now an **X-truss** — two
  outer rails (`bow_rail_width` 4) braced by crossing diagonal struts
  (`bow_strut_width` 3.5) over `bow_truss_bays` (6) cells — replacing the solid
  strap, matching the maker's fabricated reference band. Solid end tabs
  (`bow_endtab_length` 28) are left to carry the holes. Cut per-bay via radial
  polygon prisms (`_radial_cutter`): four void triangles leave the X; the band
  stays one valid solid.
- **Two holes per end, across the width.** The band bolts to the slider with two
  M3 screws per end. The pair sits side-by-side **across** the tab width (pitch
  `bow_endtab_hole_spacing` 14) so it resists tab twist *and* the slider's two
  bores clear its central swivel bore.
- **Slider → BOLT-ON.** Reworked from the friction clamp-ride to a positive
  bolt-on: the band end tab fastens to the slider's **inside** (−Y, head-side)
  face via two heat-set-insert bores at `slider_mount_bore_z` (above the swivel).
  The grub-screw boss + `slider_grub_hole_diameter` were removed. A shallow
  tab-seat pocket registers the tab.
- **Gate +3 HARD**: mount bores clear the swivel / fit within the block (≥2 mm
  insert top cap) / the across-width pair fits the tab seat.
- Post-verify polish: renamed the slider's `channel` → `tab_seat` (it's a bolt
  seat now, not a slide) and lowered the mount bore for a ≥2 mm insert cap.

This **resolves the ride-vs-bolt mechanism fork → bolt-on**. Still ESTIMATE: the
hole dia/pitch + end-tab geometry (confirm against the real tab) and the worn
radius / head-fit.

---

## 2026-06-25 — Bow → MEASURED Beyer head bow + flexed worn pose

**First real-world data into the design.** The maker measured the actual
Beyerdynamic metal head bow (rolled across a ruler + a top-down cross-section).
Build 8/8, gate PASS (0 HARD / 1 SOFT).

- **Measured geometry** (were ESTIMATE 81 / — / 16): relaxed band = 5 in circle
  → **R 63.5**; rolls out to 9.3 in → **236.2 mm developed**; strap 1.3 in →
  **33 mm** wide. All flagged MEASURED in params.
- **At-rest arc now DERIVES** from R + developed length (θ = L/R = **213°**), so it
  lands >180° — the ends sit past the half-circle, exactly as observed. The three
  independent reads (dia, roll-out, ">half") are self-consistent.
- **Spring-steel flex.** `make_bow(radius, arc_degrees)` now takes optional
  overrides; the assembly poses the band **flexed** to `bow_worn_radius` (78,
  ESTIMATE) → ~173° worn arc, **conserving developed length** (same physical
  strap). Ear spacing falls out at **~156 mm** cup centres — keeps the proportions
  we liked, vs the 122 mm the tight at-rest circle would otherwise force.
- **End MOUNTING HOLES**: 2 per end, marching inboard from each tip (matches the
  real end tab + the maker's reference band). Dia/pitch still ESTIMATE.
- **Cascade.** The 33 mm band forced the slider to grow to ride it (block 22→42,
  channel 17→34) and the crown pad wider (26→40). Removed the old placeholder
  central relief slot — unverified geometry of a bought part; the band's
  cutout styling (cf. the maker's X-pattern band) is a separate pass.
- **Gate +4 HARD**: arc derives >180°; flex opens (R up / arc down) & conserves
  length; slider channel clears the band; block walls the channel.

**OPEN (flagged, not resolved):** the end mounting holes imply the bow may
**bolt** to the slider/fork at its tabs rather than the slider clamp-**riding** a
continuous band — a real mechanism fork to settle next. `bow_thickness` and the
hole dia/pitch still need a caliper reading; the worn radius (head fit) is still
ESTIMATE. One thing to watch when fitting on a real head: at `bow_worn_radius` 78
the worn arc is **173.5°, just under 180°**, so the flexed band's widest point is
at the cups rather than above them. If clamp-at-the-ears feel is weak, drop the
worn radius to ≤ **75.2 mm** (= developed/π) to push the worn arc back past 180°
so the ends pinch inward — at the cost of slightly tighter cup spacing (~150 mm).

---

## 2026-06-24 — Re-clock the over-rotation stop to the worn rest + tighten head spacing

Two follow-ups from the orientation rework. Build 8/8, gate PASS (stop unchanged
numerically — free ±20°, engages ≈±29°).

- **Stop pin/slot re-clocked.** The worn pose mounts the cup 90° clocked vs the
  yoke, so the stop pin (was cup −Z) and slot (yoke −Z) read 90° apart. Moved the
  pin to **cup −Y**, which maps to global −Z in the worn pose — landing it in the
  slot at the tilt rest. The yoke slot is unchanged. The gate's `_stop_engagement`
  now applies `STOP_REST_CLOCK=90°` before the ±tilt sweep, so it tests the stop
  around the **actual worn rest** (it previously tested around the old, wrong
  pad-up rest). Pin↔slot now align in the assembly view; stop still engages ≈±29°.
- **Head spacing tightened.** Ear spacing ties to the bow span (`Xe =
  bow_radius·cos(end_a)`). `bow_radius` 100 → **81**, so cups go from ~193 mm apart
  to **~156 mm** (a real head width); the bow tightens to match. Still ESTIMATE —
  TBD from the measured Beyerdynamic bow.

---

## 2026-06-24 — Head orientation + kinematics rework (resolves the deferred item)

The assembly now poses like a **worn headphone** — cups vertical with pads facing
inward, yokes arching up, bow over the crown — instead of the cups lying face-up.
Assembly-only (no part geometry changed); build 8/8, gate PASS.

- **Root cause (from the earlier flag):** the cup and yoke are co-designed with
  the pad axis colinear with the yoke arch (both cup-local +Z), so any rigid pose
  put the pad and the headband in the same direction. Fix = mount them at the
  correct **90° relative clocking** in `make_assembly`:
  - `T_cup`: cup +Z (pad) → −X (inward), cup ±X (pivot bosses) → ±Y (front-back),
    cup +Y → +Z (up); pivot centre → (Xe, 0, 0).
  - `T_yoke`: a −90° clock about Z so the eyes go to ±Y (mating the bosses) while
    the arch stays +Z (up); pivot centre → (Xe, 0, 0).
  Verified the bosses and eyes coincide at (Xe, ±~46, 0). Left ear = mirror across
  x=0. Confirmed by render: pads inward, yokes up, bow over the top.
- **Head spacing** ties to the bow: `Xe = bow_radius·cos(end_a)` so the bow ends
  land on the two sliders. The bow is oversized/REF, so the spacing is wide and
  still representative — tighten once the real bow is measured.
- **FLAGGED follow-up:** the over-rotation stop pin/slot are still clocked for the
  old pad-up rest, so they read ~90° off in the assembly view (cosmetic — the gate
  verifies the stop at the part level). Re-clock them to this rest pose next.
- The published GLB carries the new pose, so the manual's 3D viewer shows the worn
  orientation on next load (cross-origin, nothing to re-sync).

---

## 2026-06-24 — Sub-assembly manifest for the manual's parts viewer

Groundwork for an interactive per-part / sub-assembly / explode viewer on the
website manual (built in the separate makerphones repo). No geometry change; build
8/8, gate PASS.

- **`assembly.SUBASSEMBLIES`** — the single source for the three sub-assembly
  groups (Earcup / Gimbal / Headband) as lists of GLB node names. The node names
  are now a documented **public contract** (the manual's viewer isolates/toggles by
  them; renaming a part means updating this + the manual).
- **`build.py` emits `docs/models/daily-driver.groups.json`** next to the GLB, from
  `SUBASSEMBLIES`, served from the same Pages origin (committable; not gitignored).
- The viewer reuses the **existing** `daily-driver.glb` (20 named per-part nodes,
  verified) and the committed per-part PNG renders — no per-part GLB exports, no
  baked explode animation. The explode + isolate are done at runtime in the
  manual's three.js viewer; this repo just publishes the geometry + the manifest.

---

## 2026-06-24 — Accent dot in the assembly; head-orientation rework deferred (flagged)

- **Orange dot live.** The assembly now places the warm-orange `grille_dot` at
  both grille centres (and the retentioned headband pad is now in use). 20 children.
- **FLAGGED, NOT rushed — the cup orientation / head kinematics / bow↔slider
  connection is a frame re-derivation, deferred to a focused pass.** Why it's not
  a quick pose tweak: (1) the pivot/tilt axis runs along the **same axis the two
  ears are separated on** (the bow spans it), so a cup pivoting about it can never
  face its pad toward the other ear — the inter-ear axis and the pivot axis must be
  *separated*, i.e. a different head frame; (2) the slider's bow channel and the
  bow's plane only coincide in the current (pads-up) frame, so re-orienting the
  cups breaks the slider↔bow seating — which IS the "headband doesn't connect to
  the slider" symptom. Doing it right means re-deriving the head frame + the
  cup↔yoke base clocking (arch ⟂ pad) + the slider/bow planes, **and re-clocking
  the over-rotation stop pin/slot 90°** to match the new rest pose (a real
  follow-up — the stop is currently calibrated to the pads-up rest). Planned as
  the next dedicated, render-verified pass. Build 8/8, gate PASS.

---

## 2026-06-24 — Orange accent dot + headband pad retention

- **Orange accent dot** (`parts/grille_dot.py`): the makerphones mark's dot is its
  only accent, so the grille center gets a separate warm-orange cap (press-in;
  single-extruder builds can't print two-tone in one part — modular + on-brand).
  Seats on the grille hub, stands `grille_dot_proud=1.5` mm proud of the grille
  face. Placed + coloured in the assembly (next).
- **Headband pad retention**: the pad was a floating band. Cut a retention channel
  (`headband_pad_channel_depth=3`) into its bow-facing face — the bow nests in and
  the pad's ~4 mm side rails grip its edges (rough press/snap fit; exact retention
  TBD). Build 8/8, gate PASS (both new parts manifold).

---

## 2026-06-24 — Form polish: smoother yoke + clearer baffle pad lip

Two refinements from the live-model review. Build 7/7, gate PASS.

- **Yoke facets.** The curved arm's chord segments read as visible steps ("lines
  cut in"). Bumped the ease sampling 12 → 28 segments so the facets are fine and
  read as a smooth curve (and the GLB's smooth-shaded normals soften them further;
  the flat-shaded PNG exaggerates them). Still one solid — the "missing fill" was a
  flat-shading artifact of the coarse facets, not an actual gap.
- **Baffle pad lip.** The raised pad lip existed but was subtle. Made it a clear
  retaining lip: `pad_lip_height` 3.5 → 5.0, `pad_lip_wall` 2.0 → 2.5, plus a
  `pad_lip_leadin` 0.8 mm top chamfer so the HM5 pad's ring slides over it. The
  HM5 still slips over the ⌀62 lip.

---

## 2026-06-24 — Two-sided assembly (full-headphone preview)

`make_assembly` now builds **both ears + the shared headband**, so the GLB reads
as a real headphone instead of one side. Build 7/7, gate PASS.

- **Right ear** is the real kinematic chain at the origin; the **left ear** is its
  **true mirror across the bow's apex plane** (`x = -ex`, `ex = bow_radius·cos(end_a)`)
  — a reflection (correct chirality for the opposite ear), done with
  `Workplane.mirror("YZ", (mx,0,0))` on each posed part. 18 children: cup/baffle/
  yoke/slider ×(R,L), shared `bow_ref` + `headband_pad`, and pivot hardware on both
  ears.
- The **bow and crown pad are single shared parts** (one headband), placed with
  the bow's transform so the pad hugs its inner face at the crown.
- Still representative: the bow pose + full head-size kinematics (ear spacing,
  slider travel) are ESTIMATE — the preview reads correctly but isn't a fitted
  head model yet.

---

## 2026-06-24 — Headband pad (rough draft)

Added `parts/headband_pad.py` — a soft comfort cushion hugging the bow's concave
underside at the crown, so the assembly reads as a real headphone. Rough first
pass: an arc band on the bow's inner radius (`headband_pad_arc_degrees=80`,
`_thickness=8`, `_width=26` — wider than the steel band). Form, retention (how it
clips to the bow), and material (foam vs printed TPU) are all TBD — ESTIMATE.
Builds as an accessory (STL+STEP), manifold-gated; wired into the assembly in the
two-sided rebuild next. Build 7/7, gate PASS.

---

## 2026-06-24 — Yoke: smooth curved arms (de-blocked)

Replaced the yoke's angular straight-bar-with-knee arms with a **smooth curve**:
straight up the cup side to clear it, then a **cosine-eased sweep into the hub**.
The ease has a vertical tangent at the knee, matching the straight part, so it's
C1-continuous — no visible corner. Build 6/6, gate PASS.

- Geometry note: the cup forces the arm outward until it clears the top (~18 mm
  above the pivot), then the arm must reach the centered hub — so the inward
  travel is unavoidably in the upper span. The ease makes that read as a graceful
  arch instead of a hard knee (the "blocky/angular" the human flagged).
- Built from short tapered segments (12 up the ease), width still tapering
  eye→hub — robust, since OCC sweep/fillet are unreliable here (the standing
  junction-fillet warn is unchanged). Cup tilt clearance re-verified (512 vs
  512 mm³) and the over-rotation stop still engages ≈±29°.

---

## 2026-06-24 — Grille support lattice (stable, not brittle)

The thin logo-grille spokes were weak/pokeable. Added a **fine concentric support
lattice** so no thin member has a long unsupported span — explicitly trading some
openness for stability (the build's "stable not brittle" requirement). Build 6/6,
gate PASS.

- 3 fine support rings (`grille_lattice_ring_count=3`, width 2.0) distributed
  across the open zone, braced by **more, thicker spokes** (`grille_spoke_count`
  6→10, `grille_spoke_width` 2.0→2.5). The bold hero rings + dot still read as the
  makerphones mark on top of the finer mesh.
- **Open area 0.486 → 0.313** — still inside the gate band and open-back, but
  deliberately denser. This is the human's call ("goes against the open
  requirement … needs to be stable too"); the 0.30 floor still holds with margin.
  If we want it denser still, lower `OPEN_MIN` (logged) rather than under-support.
- Thinnest member now 2.5 mm (≥ 2 mm floor); cup stays one solid.

---

## 2026-06-24 — Form pass: tapered wishbone yoke

Styled the fork-yoke from constant-width bars into a **tapered wishbone**: full
width at the load-bearing eye, slimming toward the swivel hub. Build 6/6, gate
PASS (0 hard / 1 soft).

- **How (OCC-safe, no fillets).** Generalised `_bar` to taper width from end to
  end via a trapezoid profile (`polyline`), not edge fillets/chamfers — the OCC
  junction fillet still declines on this build (the standing cosmetic warn), so
  styling that depends on it would be fragile. The eye→knee segment stays full
  (`yoke_arm_width=8`, the load end); the knee→hub segment tapers to
  `yoke_arm_hub_width=5`.
- **Respects the structural floor + echoes the TopOpt hint.** Thinnest arm point
  is now 5.0 mm (hub end) — still ≥ the 4 mm structural floor; the gate's
  `yoke-arm-structural` check now takes the min of thickness/eye-width/hub-width.
  Keeping material at the eye and relieving toward the hub matches the yoke
  TopOpt spike's "material on the pivot→hub load path" reading.
- The OCC junction-fillet warn is unchanged (cosmetic, deferred — not relied on).
- Form pass remaining: the warm-orange **accent** (deferred — decided to leave the
  grille open at 0.486 and tackle the accent as the logo's center dot later);
  optional deeper yoke moves (eye/hub edge chamfers, thickness taper) if wanted.

---

## 2026-06-24 — Form pass: rear grille echoes the makerphones mark

Re-proportioned the rear grille from a uniform mesh into the **makerphones mark** —
a center DOT + two concentric rings with the **outer ring ~2× the inner's weight**,
plus thin structural spokes (the mark has none; they're the minimum to hold the
rings). Re-derived from the live logo (`src/components/illustration/DriverMark.astro`
/ `favicon.svg`): 64-grid outer r24/stroke5, inner r13.5/stroke2.5, dot r4.2 —
scaled into the grille zone. Build 6/6, gate PASS.

- **Per-element widths** replace the single `grille_member_width`:
  `grille_outer_ring_width=6`, `grille_inner_ring_width=3` (the 2:1 mark ratio),
  `grille_spoke_width=2` (×6, thin), `grille_hub_diameter` 16→10 (the dot),
  rings at r17/r30 (logo radii). Gate updated: zone radius + the member-width
  floor now use the per-element widths (thinnest member 2.0 ≥ 2.0).
- **FLAGGED — brief-vs-spec tension on open area (do not silently resolve).** The
  industrial-design brief wants the vent "**as open as possible**"; the spec/gate
  target **~40% open (cap 0.50)** for controlled venting. A logo-faithful thin
  grille is inherently open (~0.60 → over the cap). I leaned the rings heavier to
  **land at open 0.486 — passes, near the open end** (honoring "as open as
  possible" within the current ceiling). **Open decision for the human:** raise
  the gate's 0.50 cap for a more-open, more-logo-faithful signature look (thinner
  rings), or hold the 40% acoustic target. Resolve by ear/REW + taste, not silently.
- Still open in the form pass: the warm-orange **accent ring** (geometry vs.
  finish — the logo's dot is *the* accent, so the grille hub is the natural place)
  and **yoke styling**.

---

## 2026-06-24 — Form pass: chamfered cup back (direction "A")

First real form-pass move on the cup — turning the bare cylinder into a
considered profile. Direction **"A · chamfered"** (chosen over tapered/domed): a
45° bevel on the back-outer edge down to a smaller flat back face. Build 6/6,
gate PASS (0 hard / 1 soft). This is the GLB the live preview will show.

- **How it's built (no wall/grille regression).** Switched the cup from a uniform
  `shell` to an explicit acoustic-void cut, so the closed back band can be thicker
  than the side wall: `cup_back_thickness=6` (was an implicit 3) while the side
  wall stays 3 mm. The `cup_back_chamfer=5.5` 45° bevel lives **entirely in that
  back band** — the structural side wall (z ≥ back band) and the grille zone
  (r ≤ 34) are untouched. Back face lands at r≈36.5 (2.5 mm rim around the grille).
- **Acoustics unchanged.** The air space behind the baffle is still 24 mm (both
  the void floor and the rim shift up together); only the grille substrate is
  deeper (6 mm) and the cup is ~3 mm taller. Grille open area still 0.397.
- **Cleared the long-deferred warn.** The no-op "outer-edge comfort fillet" warn
  was explicitly waiting for "the outer profile to be set" — it now is, and the
  chamfer *is* the edge break, so that fillet code is retired. The only remaining
  build warn is the yoke junction fillet (OCC declines it; cosmetic).
- **Ripple checked:** `cup_total_height` 33 → 36 and `cup_interior_floor_z` 3 → 6
  now derive from `cup_back_thickness`; the baffle boss height is unchanged (24),
  pivot bosses/stop/tilt re-verified (tilt 520 vs 515 mm³; stop still ≈±29°).
- Still open from the form pass: the rear-vent → logo grille refinement, the
  accent ring (geometry vs finish), and yoke styling — next moves.

---

## 2026-06-24 — Settled decisions from the prior-art review (no geometry)

Recorded rulings from the clean-room prior-art review (Open-Omega CERN-OHL-P;
Capra/Variable Openmod). Logging + parking only — no params, parts, or gate
touched. Each is a decision, not a maybe.

- **DECISION — treble is the unit-to-unit variance budget.** Open-Omega's
  multi-unit FR overlay shows bass/mids clustered to ~±1.5 dB but the treble
  (>3 kHz) fanning to ~±5 dB across nominally identical printed units. So for a
  build-in-public design: **lock the near-ear variables that drive treble** — pad
  seat, baffle-to-ear distance, driver seating, and vent consistency — and
  **publish an FR *band*, not a single "golden" curve.** This shapes the REW loop
  (measure the spread, not one unit) and the eventual FR-publication format in the
  manual. Credit Open-Omega.
- **DECISION — headband is a SOURCED metal bow.** The Beyerdynamic Metal Head Bow
  is the **recommended** part; DIY 1095 spring steel is the metal fallback. A
  printable headband *may* be documented later but is **explicitly not
  recommended** — printed spring arms creep/snap under sustained clamp load
  (Capra's own PETG-arm "breaks if under-printed" warning is the evidence). The
  printed parts are the cup / yoke / baffle / adapter; **the spring stays metal.**
  (The BOM already encodes this: Beyer bow as REF, DIY 1095 as the alt.)
- **DECISION — reference pad locked to Brainwavz HM5 (large velour).** The DIY
  community default (Openmod also uses HM5; ~10 cm velour is the open-back norm).
  Already carried in the BOM and the baffle pad-lip params.
- **PARKED — laser-cut baffle + bonded stainless mesh variant.** Open-Omega's
  approach gives finer treble control, but it **adds a fabrication method (laser
  cut + adhesive bond) that cuts against first-timer buildability.** Keep
  everything printable or easily purchasable for the reference build. Revisit only
  **after the printed baffle is measured** and if treble control demands it.
- **OPEN (do not resolve in CAD) — 40 mm vs 50 mm reference driver.** Held at
  40 mm for identity + first-build forgiveness; the baffle is now parametric so
  the lock is a one-line change. **Resolve by REW measurement, not a spec guess.**
  (Full rationale in the driver-parametric entry below.)

---

## 2026-06-24 — Driver size is now a parameter + a step-down adapter ring

Made driver size a regenerate, not a commitment, and added an accessory ring so
one baffle can host several drivers without a reprint. Build **6/6** (adapter_ring
joins), gate PASS — 21 hard checks, 1 soft (the carried-over stop-slot flag).
Credit: prior-art review (Open-Omega driver-specific vs Openmod's "most 40–52 mm"
+ 52 mm adapter) — re-derived, nothing copied.

- **Parametric baffle.** `driver_aperture` and `driver_recess_diameter` now DERIVE
  from `driver_od` (new `driver_seat_ledge=3.5`: aperture = od − 2·ledge; recess =
  od + cutout_tolerance). The guard spans the derived aperture and the vent ring
  `vent_r` now derives midway between aperture and pad lip, so all of
  aperture/guard/vents stay coherent when `driver_od` changes. **Verified** by
  regenerating at od = 42/50/58: aperture 35/43/51, recess 42.3/50.3/58.3, guard
  span 37/45/53 — baffle stays one valid solid throughout. At od = 64 the new
  **coherence flag fires** (aperture crowds the pad lip → vent ring gone) rather
  than silently breaking — exactly the "FLAG it" ask.
- **Reference build unchanged where it matters.** `driver_od` stays 42 (40 mm
  class, HPD-40N16 candidate); the acoustic aperture stays **35** (unchanged). The
  only delta: the back recess now applies the documented 0.3 mm fit tolerance
  (42 → 42.3) — a coherence fix, not a redesign.
- **Step-down adapter ring** (`parts/adapter_ring.py`, accessory — STL+STEP, NOT
  in the assembly). Worked example: a **50 mm-class host hosting the 40 mm
  reference driver** (params `adapter_*`, independent of `driver_od`). Gated:
  `adapter-ring-wall` 4.0 ≥ 2, `adapter-seat-ledge` 3.5 ≥ 2, manifold 1 solid.
  **Acoustic honesty (flagged):** a step-down ring lengthens/steps the front
  cavity — NOT acoustically neutral. Ring variants are **REW-loop items**, not a
  free swap.
- **Non-round / planar future (hook + TODO).** Added `driver_aperture_shape`
  ("round" only today); `baffle.py` raises `NotImplementedError` for anything
  else. Round-only is built now; an oval / planar-magnetic aperture is a future
  variant — the param surface is ready before the geometry is.
- **Open decision (flagged, do NOT resolve in CAD): 40 mm vs 50 mm reference
  driver.** Community converges on the Peerless/Tymphany HPD family — the 50 mm
  HPD-50N25 is the open-back favorite (Kennerton Vali), while the 40 mm HPD-40N16
  leans closed-back. Held at 40 mm for identity + first-build forgiveness; the
  baffle is now parametric so the lock is a one-line change. **Resolve by REW
  measurement, not by spec guess.**

---

## 2026-06-24 — Yoke structural-floor gate checks (credit: Openmod v1→Mk2)

Codified that the load-bearing yoke can't regress into under-thickness — the
lesson behind Variable Openmod's v1→Mk2 fix (a 1 mm section snapped, thickened to
2 mm) and Open-Omega's analogue. No geometry change; build 5/5, gate **0 hard /
1 soft** (the soft is an intended flag, below). Now 18 hard checks.

- **Current floors (reported) + flagged conflict.** The gate's load-bearing wall
  floor is `MIN_WALL=2.0`; the spec calls for **4.0 mm at structural points**
  (`wall_thickness_structural`). The yoke is load-bearing but had **no dimensional
  gate check at all** (only manifold). Flagged and resolved by adding yoke checks
  at the **4 mm structural floor** (not 2 mm). Did **not** lower the cup's 2 mm
  `MIN_WALL` — that's correct for the 3 mm cup wall.
- **New HARD checks** (`MIN_YOKE_STRUCTURAL = wall_thickness_structural = 4`):
  `yoke-arm-structural` (min arm t/w 5.0 ≥ 4), `yoke-eye-web` (bearing ring 4.3 ≥
  4), `yoke-hub-wall` ((14−6)/2 = **4.0, exactly at the floor** — flagged as
  no-margin; a measured slider pin or any hub shrink would breach it).
- **Discovered + FLAGGED — the Task-1 stop slot is itself a thin section.** The
  over-rotation slot notches the ⌀12 eye; the web between the slot and the pivot
  bore is **~0.7 mm**, below the 2 mm print floor. New SOFT check
  `yoke-stop-slot-web` surfaces it. It's a non-load-path clearance notch at the
  *unloaded* eye bottom, but it's thin/fragile and **a slot in a ⌀12 eye can't
  keep a ≥2 mm bore web** (would need a much larger eye, or relocating the stop
  off the eye entirely). **Open decision for the human:** accept pending a test
  print, enlarge the eye, or relocate the stop. Not silently resolved.

---

## 2026-06-24 — Pivot over-rotation hard stop (credit: Open-Omega)

Added a physical hard stop to the yoke↔cup pivot so the cup can't be forced past
its range and shear the M3 shoulder screw. The ±20° tilt *clearance* was already
verified; this is the *stop*. Build 5/5, gate PASS (0/0) — now 15 hard checks.
**Re-derived independently from Open-Omega's separate `cup rotation limiter`
(CERN-OHL-P); nothing was copied** — different mechanism, our own geometry.

- **Mechanism:** a small pin on each cup pivot boss (`pivot_stop_pins()` in
  `cup.py`) rides an arc slot cut in the mating yoke eye (`yoke.py`); the slot
  **ends** are the hard stop. Placed at the **bottom of the eye (−Z)**, clear of
  the arm bar that joins at the top — a first attempt at the top (+Z) buried the
  pin in the bar and fragmented the yoke into 13 solids. Slot built from a fan of
  cylinders (this OCP build's `revolve` is unusable — see bow.py).
- **Tuned empirically via the gate probe:** engagement angle ≈ `slot_halfangle +
  deg(clearance/rp)`. Set `pivot_stop_slot_halfangle=22°` → **free through the
  full ±20° working range (0.00 mm³ pin∩yoke), engages ≈ ±29°** (blocked well by
  ±35°). ~9° margin past the working range; never interferes with normal tilt.
- **Gate check `pivot-overrotation-stop`** (new): asserts the working ±tilt rides
  free AND the stop engages before `STOP_OVER_ANGLE` (35°). Uses the shared
  `pivot_stop_pins()` so it verifies exactly what ships; isolated to the pins so
  the eye/boss bearing overlap doesn't pollute the reading.
- **Side change (flagged):** bumped `yoke_pivot_eye_diameter` 11 → 12 so the slot
  clears both the pivot bore and the eye rim without fragmenting (ESTIMATE). The
  tilt-clearance baseline shifted 494 → 515 mm³ accordingly, still well within
  the +20% bound.
- **Scope (flagged):** primary purpose is protecting the pivot/screw. **Cable
  routing isn't designed yet**, so cable protection is a *secondary* benefit to
  revisit once routing exists. All stop dims are ESTIMATE; the engagement angle
  is geometric and should be re-confirmed on a test print (and re-checked once the
  pre-existing eye/boss bearing fit is cleaned up — it currently interferes by
  design as a representative first pass).

---

## 2026-06-24 — build.py emits a hardware BOM (BOM.md)

`build.py` now writes `BOM.md` (new `bom.py`) on a full build — part of the open
product, like the DESIGN-LOG: what a forker needs to source the build. Build 5/5,
gate PASS (0/0), no geometry change.

- **Quantities derived from the design, not hand-typed.** Counts come from
  `params.py` × 2 ears (`baffle_screw_count=4` → 8 baffle screws + 8 inserts;
  `pivot_boss_count=2` → 4 M3 shoulder screws + 4 inserts → 12 inserts total), so
  the BOM tracks the model automatically.
- **Flags carried through:** the Beyer Metal Head Bow is `REF` (~$11,
  north-america.beyerdynamic.com); the shoulder screws, inserts, driver, pads,
  cable, damping, and printed parts are `ESTIMATE` — starting points, with the
  header repeating the project rule to verify prices against the live supplier
  page (never present a guessed price as confirmed). The driver carries the widest
  estimate since it's still unlocked (candidate Peerless HPD-40N16).
- Emitted in the full-build block (a partial `build.py cup` won't rewrite it);
  guarded so the BOM never fails the build. Committed alongside the model.

---

## 2026-06-24 — Real pivot hardware + geometric fit checks (cq_warehouse)

Replaced the placeholder pivot arithmetic with REAL fastener geometry and wired it
into the gate, so the yoke↔cup pivot fit is validated against actual parts. Build
5/5, gate PASS (0 hard / 0 soft) — now 14 hard checks (was 10).

- **cq_warehouse — evaluated, partially adopted (flagged).** It's **git-only**
  (not on PyPI), **dormant since 2023** (gumyr moved to build123d/bd_warehouse),
  and has **NO `ShoulderScrew` class** (confirmed by introspection). But it
  installs `--no-deps` and **imports + builds cleanly on our cadquery 2.7 / OCP
  7.8 stack**, and `HeatSetNut("M3-0.5-Standard","McMaster-Carr")` measures
  **OD 4.70 / length 5.70** — now the REF insert dims. Added to
  `requirements-dev.txt` as an OPTIONAL visualisation dep (declares no runtime
  deps, so it won't disturb the pinned cadquery). The shoulder screw is composed
  from primitives instead (no library class).
- **`parts/hardware.py`** — geometry source of truth is **pure-cadquery primitive
  envelopes** (`shoulder_screw_envelope`, `heatset_insert_envelope`), always
  available on core deps, so the gate + STL build never need cq_warehouse (CI stays
  core-deps-only — verified the gate path doesn't import it). `make_heatset_insert`
  uses the accurate cq_warehouse `HeatSetNut` for the ASSEMBLY VIZ when present,
  else the primitive at the same envelope — so a clearance result never depends on
  which path ran.
- **`params.py`** — added the pivot-hardware block. Insert dims REF (verified);
  shoulder-screw dims ESTIMATE / caliper-pending. **Clarified, not "fixed":**
  `m3_insert_hole_diameter` (4.0) is the *correct undersized thermal-install bore*
  for the 4.70 OD insert (the brass melts/knurls in) — not a mismatch. Wall checks
  use the 4.70 INSTALLED OD (conservative).
- **Gate — 4 new pivot checks, 2 of them geometric:** `pivot-shoulder-spans-eye`
  (8≥5), `pivot-thread-engages-insert` (thread∩insert = 1.00, no bottoming),
  `pivot-insert-wall` (3.65 mm around the 4.70 OD ≥ 1.0), and
  **`pivot-tilt-clearance`** — rotating the cup through the full ±20° about the
  pivot axis adds <1% to the 0° bearing overlap (497 vs 494 mm³). **This resolves
  the open yoke `TODO (tilt clearance)` in-CAD**: the cup shell (≤42 mm) never
  reaches the arms (at x=46) and the boss is coaxial with the tilt axis, so the
  bearing is invariant. A test print should still confirm friction/feel, but
  geometric collision is ruled out. Updated the yoke comment to match.
- **`assembly.py`** — places the shoulder screw + heat-set insert at both pivot
  bosses (viz), guarded so the build never fails on hardware.

---

## 2026-06-24 — Filesystem MCP groundwork (chat-side read access)

Config + docs only — **no geometry change**, build still 5/5, gate PASS (0/0).
Goal: let a chat-side review session read this live working tree, since the
GitHub MCP connector is platform-blocked on this account.

- **No move needed.** `daily-driver` is its own repo nested at
  `~/Projects/makerphones/builds/daily-driver` (gitignored by the parent website
  repo), so it is *already* under `~/Projects`. Verified there are no absolute
  paths baked into the tree (`git grep /Users/...` → none). Added a convenience
  top-level alias `~/Projects/daily-driver -> makerphones/builds/daily-driver`
  (symlink resolves within `~/Projects`, so it stays in-scope for a `~/Projects`
  server).
- **Read-only is a client-side lockdown, not a server flag — flagged finding.**
  Checked the installed `@modelcontextprotocol/server-filesystem` (v2026.1.14)
  source directly rather than guessing: it has **no `--readonly` flag**, takes
  allowed dirs as positional args, and always registers the write tools
  (`write_file`/`edit_file`/`create_directory`/`move_file`). The `readOnly`
  strings in it are only advisory `readOnlyHint` annotations. So the setup doc
  enforces read-only by **denying those four write tools client-side**, and
  documents that "switch to read-write" = drop the deny list. Did not invent a
  flag that doesn't exist.
- Wrote `docs/filesystem-mcp-setup.md` (scoped to `~/Projects` only, the config
  snippet, the read-only mechanism, and the exact manual enable step) + a one-line
  pointer in `CLAUDE.md`. **Nothing is enabled by the repo** — adding the
  connector is a manual step the human takes in the Claude app.

---

## 2026-06-15 — Embed the 3D preview in the manual (keep it on-site)

Follow-up to the entry below. The manual's link-out card sent readers to the
GitHub Pages viewer with no navigation back to makerphones.com. Switched the
manual's Daily Driver page to an **inline `<model-viewer>` embed** so the preview
renders within the site (sidebar/nav intact). To keep it fully on-site the GLB is
now also **hosted on makerphones.com** at `public/models/daily-driver.glb`
(served `/models/daily-driver.glb`); the model-viewer script loads via per-page
Starlight frontmatter `head` (only that page). Verified the Astro build serves
the GLB and injects the viewer + script.

- **Cross-repo artifact — RESOLVED (same day).** Initially copied the GLB into
  the manual's `public/models/`, but that meant re-syncing on every geometry
  change. Switched the manual's `<model-viewer src>` to load the GLB
  **cross-origin** from this repo's GitHub Pages
  (`makerphones.github.io/daily-driver/models/daily-driver.glb`) — a single
  source of truth, no duplicate, nothing to re-sync. Verified the URL is live
  (HTTP 200, `model/gltf-binary`, `access-control-allow-origin: *`, so CORS
  permits the fetch from makerphones.com). Trade-off accepted: the manual's
  preview now depends on this repo's Pages staying up — fine, since this repo IS
  the canonical home for the design files.
- The README + design-spec callouts (this repo, viewed on GitHub — which strips
  custom elements/scripts) stay as **links** to the Pages viewer; embedding only
  works on the manual.

---

## 2026-06-15 — Surface the live 3D preview from the docs

Linked the published viewer (<https://makerphones.github.io/daily-driver/>, the
`docs/` Pages build page from the prior entry) from the three places people land:

- **README.md** and **docs/design-spec.md** — a blockquote callout near the top
  ("🧊 Spin it in 3D → live 3D preview"), so GitHub readers can inspect before they
  build.
- **The manual's Daily Driver page** (`learn/daily-driver-design-spec.md`, in the
  separate Astro repo) — a branded HTML callout card (charcoal `#2d3748` / orange
  `#ea580c` accent) at the top of the page. Verified the Astro build renders it
  (51 pages built, card + link present in the output HTML); committed in the
  manual repo, noted here.

No geometry change.

---

## 2026-06-14 — Renders, in-browser 3D viewer, and a committed CI gate

Three pieces of build infrastructure so the open design is inspectable and
unprintable parts can't slip through.

**1 · Headless multi-view renders.** New `render.py` parses a binary STL with
numpy and writes front/iso/side PNGs via matplotlib's Agg backend — no display,
no GL, no VTK, so it can't reintroduce the OCP-viewer port/version problems.
`build.py` calls it behind a guarded import (`_HAVE_RENDER`): after each STL
export it renders, wrapped so a render failure never fails the build, and a
forker with only the core deps still builds parts (rendering just skips).
`matplotlib>=3.8` is **render-only** — it lives in `requirements-dev.txt`, not
`requirements.txt`, keeping the core build pure. Renders land in `renders/`
(repo root, NOT gitignored — they ship with the design). Sample:

![cup · iso](../renders/cup_iso.png)

**2 · In-browser 3D viewer.** `build.py` now also exports the assembly to
`docs/models/daily-driver.glb` via CadQuery's glTF exporter
(`asm.export(..., exportType="GLTF")`). **GLB export worked first try** (valid
`glTF` binary, ~1.6 MB) — no three.js/STLLoader fallback needed. A branded
`docs/index.html` build page embeds it with Google `<model-viewer>` (orbit,
auto-rotate, AR) so anyone can spin the assembly before downloading, from any
device. The GLB is an **intentional published artifact**, so it's committed
(unlike the gitignored working STL/STEP); `docs/.nojekyll` serves the GLB + HTML
statically.

**3 · Printability gate → committed CI linter.** The verification ritual we'd
been running by hand is now `gate.py`: it builds the printed parts in-process and
asserts they're printable, exiting non-zero on any HARD failure. Checks are
unchanged, just enforceable — manifold/single-solid (all 4 parts), wall ≥ floor,
grille member ≥ 2 mm, grille open area in range (measured 0.397), pivot clearance,
pivot-insert depth, boss-wall blend, boss-bore wall. Cosmetic/deferred items
(fillets, guard-setback-vs-lamina) are SOFT — they print but don't fail.
Confirmed it passes clean (0 hard, 0 soft) AND fails (exit 1) when a check is
violated. `.github/workflows/gate.yml` runs `build.py` then `gate.py` on push +
PR (incl. forks) with **core deps only** — no render/viewer extras in CI.

**Decisions (logged, not silently resolved):**
- *Where the site lives.* This CAD repo has no web site of its own and the Astro
  manual is a separate repo; `build.py` writes relative paths within this repo.
  The task's example path (`docs/models/…`) and relative embed `src` both fit
  **this repo's `docs/` as the GitHub Pages source**. So the GLB + build page
  live here. **One-time human step:** set the repo's Pages source to
  *Deploy from branch → `main` → `/docs`* for the viewer to go live.
- *"The gate" didn't exist as a file* — it was the inline verification I'd run
  each session. Promoted to `gate.py` without changing any check.

Build stays green (5/5 + assembly + GLB + 12 renders); the only `[warn]`s are the
two carried-forward cosmetic fillet deferrals.

---

## 2026-06-14 — Two flagged fits resolved (baffle lamina, pivot clearance)

Cleared the two real fit flags from the engineering pass, both as ESTIMATE param
bumps (still driver-/print-measured later):

- **Baffle guard lamina.** `baffle_thickness` 4 → **6**, so the front lamina
  (`th − recess_depth`) is now 3 mm — enough to hold the 1.5 mm guard plus the
  full **1.5 mm guard_setback**. The guard-setback `[warn]` is gone (verified:
  guard recessed 1.5 below the front face, baffle still one solid). `recess_depth`
  and `guard_setback` stay parametric; the clamp still warns if a measured driver
  later forces a deeper recess than the lamina can hold.
- **Pivot clearance.** `yoke_pivot_centres` 88 → **92**, putting the boss outer
  face ~4 mm proud of the cup wall (was ~2 mm) — room for boss + insert + fork-arm
  seat. Cup and yoke both still one solid; eyes and bosses align at r=46. **±20°
  tilt clearance is left as a TODO to verify on a test print.**

`build.py` green (5/5 + assembly). Left as-is per scope: grille open fraction
(0.398), the bow extruded-sector workaround (revolve still broken), and the two
cosmetic best-effort fillet `[warn]`s (cup outer edge, yoke junction).

---

## 2026-06-14 — Engineering pass: CAD reconciled to v0.3, all parts authored

Full engineering pass — the CAD now matches the v0.3 spec and every part has real
geometry. We are **not** waiting on measured parts: every dimension is an
ESTIMATE flagged in `params.py` (with `REF` for bought-part references and `TODO`
for genuine unknowns) so a measured value overwrites cleanly later. Worked part
by part, building and verifying after each; `python build.py` is green
(cup/baffle/yoke/slider STL+STEP, bow STEP-only reference, + assembly).

- **params.py** reorganised to the v0.3 stack with an explicit ESTIMATE policy
  banner. Grille **decoupled** from the bosses (its own `grille_outer_ring_radius`);
  bolt circle is now explicit (`baffle_bolt_circle_diameter=70`), not a fraction.
- **Cup.** Bosses moved OFF the grille and BLENDED into the perimeter wall
  (`baffle_boss_diameter=10` so each reaches the inner wall at the bolt circle and
  merges). Grille cleaned (hub 16 / rings 24+32 / 8 spokes). Two **pivot bosses**
  added at 0/180 on the side walls (mid-height), each a through-wall radial boss
  housing an M3 heat-set insert for the fork shoulder screw. Verified: single
  connected solid; **measured open fraction 0.398** (target 0.40).
  - *Deviation flagged:* spec listed `member_w=3`, but at the new ring radii 3.0
    gives 0.51 open. Tuned to **4.0** to hit the 0.40 target (still ≫ 2 mm floor),
    per the standing "size member width to the open-area target" rule. Documented
    in `params.py`, not silently changed.
- **Baffle.** Front-mount plate (od 77, th 4): back driver recess (42×3), raised
  front pad lip (od 62, h 3.5), 4 M3 holes counterbored from the front, controlled
  vent holes. Integral driver guard (6 spokes, 2 mm) across the aperture.
  - *Conflict flagged (not forced):* recess 3 of a 4 mm plate leaves only a ~1 mm
    front lamina — the only solid the guard can anchor to — so the requested
    1.5 mm guard setback can't fit. The guard seats in the lamina and the build
    **warns**; TODO to deepen the plate or shallow the recess once the driver is
    measured. The REF dome-proud vs recess-depth also suggests a dome/guard
    clearance check — flagged in `baffle.py`.
- **Fork-yoke.** DT880 wishbone: two arms from a top swivel hub (vertical bore,
  mates the slider) down to two pivot eyes (M3 clearance) at `yoke_pivot_centres`.
  Arms routed vertically past the cup then angled in — a straight eye→hub bar would
  pass through the cup. TODO: ±tilt clearance against the real cup pose.
- **Slider.** Clamp block with a vertical bow channel, a bottom swivel bore
  (mates the fork hub), and an M3 grub boss pressing a friction pad onto the bow.
- **Bow (REFERENCE only).** Bought Beyer / DIY 1095 — modelled as a reference
  body (arc band + relief slot + end-tab holes), STEP only, excluded from the
  printed-STL set. NOTE: this OCP build's `revolve` fails outright (`BRep_API:
  command not done`) even on a textbook offset revolve — built the band from
  **extruded annular sectors** instead. Bow dims are TBD from the measured part.
- **assembly.py / build.py / show.py.** Assembly now poses the full one-side chain
  (cup → baffle → yoke → slider → bow ref); the bow pose is representative
  (full head-size kinematics TBD). build.py splits PRINTED (STL+STEP) from
  REFERENCE (STEP only). Assembly loads and exports (5 parts).

Carried-forward `[warn]`s unchanged: cup outer-edge comfort fillet (no-op on the
cylinder) and the yoke junction fillet (OCC declines it) — both best-effort and
caught, geometry is unaffected.

---

## 2026-06-14 — Off EOL Python 3.9 → 3.13; stack updated; ocp_vscode matches the extension

Moved the repo's environment off end-of-life Python 3.9 (EOL Oct 2025) to
**Python 3.13.14**, and updated the CAD stack to match the installed OCP CAD
Viewer extension (3.4.0) — chosen over downgrading the extension now that we're
on a current Python.

- **Why 3.13.** Newest Python with prebuilt macOS-arm64 wheels across the whole
  stack: `cadquery-ocp` ships arm64 wheels for cp310–cp313 (no cp314 yet), so
  3.13 is the ceiling. `ocp_vscode` 3.4.0 and `cadquery` 2.7.0 both need >=3.10.
- **Interpreter source.** The Homebrew `python@3.13` bottle was unusable on
  macOS 26.2 — its `pyexpat` failed to load (`Symbol not found:
  _XML_SetAllocTrackerActivationThreshold` vs the system libexpat), which breaks
  pip bootstrap. Switched to the **python.org 3.13.14 universal2 installer**
  (`/Library/Frameworks/Python.framework/Versions/3.13`), which bundles its own
  libexpat — `pyexpat`/pip/ssl all clean.
- **New stack.** Python 3.13.14 · CadQuery **2.7.0** · cadquery-ocp
  **7.8.1.1.post1** · ocp_vscode **3.4.0** (matches the 3.4.0 extension —
  resolves the viewer mismatch by upgrading) · fal-client 1.0.0.
- **Verified.** `build.py` exports all four parts + assembly.step on 3.13 (same
  pre-existing fillet [warn]s, unchanged). `show.py` now gets past port discovery
  ("Using port 3939") with no TypeError and no `find_port()` ValueError — the
  3.4.0 package fixed that; full connect just needs the live panel.
- **Env swap.** New env built at `.venv-new`, then swapped into `.venv` (the path
  VS Code points at) with relocated script paths fixed; the old 3.9 env is kept
  as `.venv-old` (backup, not deleted until confirmed working).
- **Pins.** `requirements.txt` → `cadquery>=2.7,<2.8`; `requirements-dev.txt` →
  `ocp_vscode==3.4.0`. Both verified to resolve against the new env with no
  changes needed.

---

## 2026-06-14 — Direction locked: DT880-family, around-ear (docs-only pass)

Settled the Daily Driver's direction and rewrote the spec to match — **docs only, no CAD/geometry
touched** (no `params.py`, no `parts/*.py`). The form is the **Beyerdynamic DT880 family**:
spring-steel **bow** → printed **slider** (height + swivel) → printed **fork-yoke** (±20° tilt) →
printed **cup** → printed **baffle** → driver → pad. Explicitly **not** Grado-minimal (on-ear,
too small/fiddly) and **not** DCA thin-metal (only makes sense in metal fab, not FDM).

Resolved decisions captured in `design-spec.md` (→ **v0.3**):

- **Headband.** Design the slider/mount to accept the **Beyerdynamic Metal Head Bow as a drop-in**
  (~$11, sourced); DIY 1095 spring steel to the same geometry stays as the maker option. Exact bow
  dims are **TBD from the measured part** — slider + jig geometry derive from a real bow on the bench.
- **Pivot (yoke↔cup).** **Screw-pin** — M3 shoulder screw through the fork arm into a heat-set
  insert in the cup. **Supersedes** the old "project's own 6 mm pivot post" interface.
- **Baffle.** **Front-mount** plate (OD ~77, ~4 mm); **integral raised pad lip ⌀62** (pad-lip
  location now resolved to the baffle, not the cup); **⌀35 aperture with an integral printed driver
  guard**; **⌀42 driver pocket** on the back; 4 M3 rim screws **counterbored from the front, hidden
  under the pad**; controlled venting + a damping spot, **not a hard seal**.
- **Cup.** Shell + integral grille (hub + 2 rings + 8 spokes, ~40% open, members ≥ 2 mm). The 4 M3
  bosses move to **blended-into-the-perimeter-wall**, clocked off the pivot axis — **supersedes** the
  free-standing 70%-radius posts, and decouples the grille's outer ring from the boss radius.
- **Driver.** ~40 mm dynamic, **candidate Peerless HPD-40N16** (not locked — baffle stays
  parametric), damped with a rear air space. **Pad:** Brainwavz HM5 oval velour ~90 mm.
- Every dimension flagged as a **first-pass starting value pending measured parts.**

Added three sections to the spec — **Parts table**, **Interfaces** (the 3 joints: cup↔baffle
front-mount, yoke↔cup screw-pin, yoke↔bow slider), and an updated **BOM** with the bow sourcing
link. Created **`docs/drawings/`** with schematic SVG sheets (assembly + cup/baffle/yoke/slider/bow),
each referenced from its spec section; all six render clean. Added a reconciliation banner to
`industrial-design-brief.md` so its older "Locked" bullets point to the resolved spec.

**Deferred to the next engineering pass (NOT this pass):** clean grille, relocating the cup bosses
to the perimeter wall, the integral driver guard, and real yoke/slider/bow geometry — the current
CAD still reflects the older boss placement and stubbed yoke/slider.

---

## 2026-06-14 — Design-pipeline doc: one workflow (Diverge → Resolve → Engineer)

Captured the refined workflow in `docs/design-pipeline.md` (→ v0.2). Added a
top-level **Diverge → Resolve → Engineer** section near the start and folded the
old "three stages" under it as tooling detail, so the doc now has ONE model, not
two competing ones. **Resolve** was the missing layer: developing a picked
direction into a buildable design in chat (parts/fit/fasteners + the
engineering-taste calls — connector, acoustics, wall, weight, cross-part design
language), via schematic SVG sketches and reasoning, before any geometry. Diverge
= old Stage 1 (Stage 2 image→3D is an optional sub-tool); Engineer = old Stage 3.
Handoffs: picked screenshots into chat (Diverge→Resolve), a precise CC prompt
carrying resolved intent (Resolve→Engineer). The boundary (no render →
engineered CAD) and taste-vs-convention sections were reconciled to read
alongside it (taste is decided in Resolve, only encoded in Engineer).

---

## 2026-06-14 — Real concentric-ring grille authored (replaces placeholder vents)

Authored the real rear grille into the cup, replacing the placeholder slot ring
entirely. This **closes the "first-pass vent grille" carry-forward** (#2 in the
2026-06-13 form-direction entry).

**Structure (v1, fully parametric so it tunes after we see it).** Remaining
material = a center hub + two concentric rings + 8 radial spokes; the gaps
between them open to the driver. Spokes: 4 aligned to the baffle-boss positions,
4 between them. Built as an annular CUTTER (zone disc minus the kept members)
cut from the closed back, *before* the bosses are added so no boss column is
sliced.

**Boss/vent collision resolved.** The outer ring's centerline lands on the
baffle-boss radius — `P.grille_outer_radius` is a property that returns
`P.baffle_screw_radius`, so it references the boss radius instead of duplicating
it. The 4 bosses now sit as NODES on the outer ring (verified: back plate is
solid under each boss, columns intact), so the screws reinforce the grille
rather than colliding with a slot. The outer ring's outer edge meets the solid
rim, so the grille is continuous with the shell.

**Open area.** New params in `params.py` (all flagged): `grille_ring_count=2`,
`grille_spoke_count=8`, `grille_hub_diameter=12`, `grille_inner_ring_radius=15`,
`grille_member_width=3.8`, `grille_member_min_width=2.0` (FDM floor),
`grille_target_open_fraction=0.40`. Member width was sized by area-sampling the
2D pattern to hit ~0.40 open; 3.8 mm lands it and every member stays well above
the 2 mm print floor (no need to hold the floor and report a worse number).
**Measured open fraction from the built solid = 0.401** over the grille zone
(radius 29.2 mm) — on target.

**Verified.** `python build.py` green (cup/baffle/yoke/slider + assembly all
export). Cup body is a single connected solid with the grille. (The separate
2nd solid is the pre-existing floating yoke boss — confirmed it was already
detached on HEAD; untouched this pass per scope.) The pre-existing fillet
[warn]s are unchanged and unrelated.

Not touched this pass: yoke/slider form, the floating-yoke-boss carry-forward,
boss screw direction, pad-lip interface — all still open.

---

## 2026-06-14 — Pin the VS Code viewer extension to 2.6.x (match the package)

Reconciled the OCP CAD Viewer mismatch the low-risk way: **downgrade the VS Code
extension to match the Python package**, not the reverse. The package stays
`ocp_vscode==2.6.2` and the env is untouched (Python 3.9.6 / CadQuery 2.5.2 /
OCP 7.7.2).

- **Why not bump the package.** `ocp_vscode` 3.4.0 declares `requires_python
  >=3.10` (confirmed via PyPI); 2.6.2 is `>=3.9`. Bumping to 3.4 would force a
  Python upgrade off the working 3.9.6 and likely reinstalls of OCP/CadQuery —
  exactly the disruption to avoid for a viewer convenience.
- **Action.** Pin the `bernhard-42.ocp-cad-viewer` extension to **2.6.2** (exact
  match; 2.6.1/2.6.3/2.6.4 also exist on the Marketplace, major.minor 2.6 is what
  must match). The `code` CLI isn't on PATH, so it's installed manually via the
  Extensions panel → "Install Specific Version…" → 2.6.2, then disable auto-update
  for that extension so it can't jump back to 3.4.0.
- **Unchanged:** ocp_vscode, CadQuery, OCP, Python, and requirements-dev.txt
  (pin stays 2.6.2).

---

## 2026-06-14 — Fix show.py for the ocp_vscode 2.6.2 API

`show.py` was written against an older API and crashed with
`TypeError: show() got an unexpected keyword argument 'name'`. In 2.6.2 the
signature is `show(*cad_objs, names=None, ...)` — `names` is a list, no singular
`name=`. Fixed to `show(make_assembly(), names=["daily_driver_cup_baffle"])`;
`show()` is the only ocp_vscode call in the repo. Confirmed it now runs past the
`show()` call with no TypeError.

Noted for later (NOT fixed): with no viewer running it then fails in
`find_port()` with a `ValueError` (port discovery), and there's a likely
version mismatch — VS Code extension `bernhard-42.ocp-cad-viewer` is **3.4.0**
while the `ocp_vscode` package is pinned to **2.6.2**. Line these up to clear the
port/`--backend measure-tool` errors in a later pass.

---

## 2026-06-14 — Viewer dev-deps split out

Split the live-viewer dependency from the core build deps: `ocp_vscode==2.6.2`
now lives in a new `requirements-dev.txt` (which pulls in `requirements.txt` via
`-r`), not in `requirements.txt` — `build.py` doesn't need it. README and a
`requirements.txt` comment point to it. Confirmed `.vscode/` is gitignored so a
machine-specific interpreter path never gets committed.

---

## 2026-06-14 — Stage 3 opened: convention primitives, floating-boss fix, cup+baffle assembly

First real-geometry pass. Foundation + convention only — the grille and the
yoke/slider **form** are deliberately untouched (taste passes).

- **Mechanical primitives implemented (`parts/features.py`).** `boss()` (cylinder
  + central blind bore for a brass heat-set insert) and `screw_post()` (same, but
  the bore is a screw clearance/pilot) — both stand on a host plane, merge into
  the host, and fillet the base junction so features are tied and printable.
  Shared `_studs()` body; these are convention, reused, not regenerated per part.
  Verified on a clean host: 1 valid solid with 4 base-fillet faces.
- **Params added (flagged defaults).** `boss_base_fillet` (1.0), `screw_post_diameter`
  (7.0), `screw_post_pilot_diameter` (2.5, FLAGGED — confirm vs real screw); plus
  derived `cup_interior_floor_z`, `baffle_seat_z`, `baffle_boss_height`. The
  baffle **flush-seat** at the front rim is a flagged PROVISIONAL assumption (the
  front/pad-lip interface is still open).
- **Floating-boss bug fixed + migrated (`parts/cup.py`).** The inline boss code is
  gone; the cup now calls `features.boss()`. The old bosses were short cylinders
  near the rim touching nothing (unioned as disconnected solids). They're now
  columns standing on the interior back floor, merged + filleted into it — the
  cup (excluding the provisional yoke boss, below) is a single connected solid.
  Vents are now cut **before** the bosses so the cut never slices the columns.
- **Flagged — boss/vent ring collision.** `baffle_screw_radius` (~70% R, 27.3 mm)
  nearly coincides with the placeholder vent ring (~62% R, 26 mm), so the boss
  bases overlap vent slots and the base fillet skips there (it works fine on a
  clean host). The bosses are still merged/connected. To resolve in the **grille
  taste pass**: pattern the real grille around the four boss footprints.
- **Flagged — provisional yoke boss is barely connected.** The cup-side yoke-mount
  placeholder (a cylinder tangent to the curved wall) only touches along a line,
  so the cup currently reports **2 disjoint solids** (cup body + that boss). Left
  untouched on purpose — cup-side yoke attachment is an open question and yoke
  **form** is deferred. Resolve when the yoke-to-cup interface is designed.
- **Basic assembly added (`assembly.py`, `show.py`).** Cup + baffle in their real
  relationship: the baffle flipped so its driver recess faces into the cup, seated
  flush at the front rim on the boss tops. `build.py` exports `output/assembly.step`
  (error-isolated); `python show.py` opens it in OCP CAD Viewer. Assembly verified
  valid and exporting; open it in the viewer to check proportions.
- **Build.** `python build.py` → 4/4 parts export + `assembly.step`. Yoke/slider
  still stubs.

### Carry-forward

- Grille **form** (and patterning it around the boss footprints) — taste pass.
- Yoke/slider **form** + the cup-side yoke mount (fix its connectivity then) —
  taste pass.
- Confirm `screw_post_pilot_diameter` and the provisional baffle flush-seat once
  the real screws and front/pad-lip interface are settled.

---

## 2026-06-14 — Concepts moved to a 3D-printed maker direction

Retuned `VISUAL_DESCRIPTORS` (a human taste call, encoded as written) to aim the
concept exploration at a **high-quality 3D-printed object** — precisely printed
and well-finished, explicitly neither injection-molded polish nor a crude
prototype. Print quality is expressed positively (clean, precise, even,
well-finished); no negative prompt.

- **Printed-maker surface + form.** Matte charcoal printed parts with a fine,
  even, intentional printed texture (described as fine-layer sintered nylon, not
  by acronym); designed-for-print cues: generous fillets, chamfered edges,
  uniform walls, monolithic forms.
- **Architecture cues.** A slim **exposed spring-steel metal band** anchored into
  printed sliders (bright metal contrasting the matte printed parts); **printed**
  yoke/gimbal arms with rounded filleted edges and visible pivot screws (not thin
  wire, not a blocky molded gimbal); maker/serviceable detail — exposed stainless
  socket-head fasteners, brass heat-set inserts, intentional seams, openable.
- **Grille tuning.** Open back is a printed spoked concentric grille: central hub
  + two **bold concentric rings** joined by a **small number of thick radial
  spokes**, coarse/open enough to see the driver — explicitly not a fine
  turbine/fan.
- **Orange restraint.** Matte charcoal throughout with a **single small**
  warm-orange accent (grille hub or a small yoke tag); never painted across whole
  parts.

Ran one default Stage-1 set (4 images) into gitignored `design/_scratch/`. Reads
clearly printed-maker now (matte, filleted, monolithic, visible fasteners), a
strong shift away from the molded-consumer look. Partial on the finer asks: the
grille landed as concentric rings on most views but still drifted to a fine
turbine on one, the spring-steel band read matte rather than bright metal, and
one cup's pad interior came through fully orange. Useful steer for the next
iteration; left in scratch for me to curate.

---

## 2026-06-14 — Open-back descriptor tuning; scripts now default to _scratch

Two refinements to Stage 1 after the first run read **closed-back**.

- **Open-back is now described, not named.** "Open-back" is category jargon, not
  an appearance, so the model rendered a solid shell. `VISUAL_DESCRIPTORS` now
  spells out the visual signature (a human taste call, encoded as written — not
  reinterpreted): the entire rear of each cup is an open metal grille with the
  driver visible behind it; a spoked concentric grille (center hub, two rings,
  radial spokes, echoing the brand mark); see-through and airy; matte charcoal
  with a single warm-orange accent and visible fasteners. The words "open-back"
  stay, paired with the look.
- **Camera view is varied across the N images.** A front-only batch reads closed
  regardless of wording, so `gen_concepts.py` now makes one call per image and
  cycles a `VIEWS` list (rear / front / side) with the **rear/grille view first
  so it's always present**. No negative prompt — FLUX.1 [dev] doesn't reward
  negation; concrete positive description is the lever. Re-ran (4 images): both
  rear views now read clearly open-back.
- **Scripts default to `_scratch`; curation is manual.** Reconciled the code with
  the scratch-vs-curated convention: `gen_concepts.py` and `gen_reference_mesh.py`
  now always write raw runs to gitignored `design/_scratch/<timestamp>/`. The
  `--curated` flag is gone — promoting keepers into `design/explorations/` and
  `design/reference-meshes/` is a manual curation step. Doc layout/how-to-run
  lines updated to match. The earlier `explorations/2026-06-13T214426Z/` run is
  left in place as history.

---

## 2026-06-13 — AI-assisted design pipeline set up (FAL Stages 1 & 2)

Stood up the AI design pipeline that feeds the form pass. It generates **options
and references** — it never produces engineered CAD.

- **Toolchain.** Official FAL Python client (`fal-client`, import `fal_client`,
  reads `FAL_KEY`) confirmed from fal.ai docs and pinned in `requirements.txt`.
  `FAL_KEY` lives in a gitignored `.env`; the key is never committed. Smoke test
  (`pipeline/smoke_test.py`, one minimal `flux/schnell` call) passed — auth +
  connectivity good.
- **Scripts (config-driven, swappable models).** All under `pipeline/`:
  `config.py` is the single place model slugs, output dirs, counts, and seed
  handling live — swapping a model is a one-line edit. `gen_concepts.py`
  (Stage 1) and `gen_reference_mesh.py` (Stage 2) read everything from it.
  Confirmed current slugs: Stage 1 default `fal-ai/flux/dev` (FLUX.1 [dev]);
  Stage 2 default `fal-ai/trellis` (~$0.02/call). Hunyuan3D and FLUX.2 noted as
  documented swap-ins.
- **Stage 1 verified.** Ran one curated generation (3 images, `flux/dev`) →
  `design/explorations/2026-06-13T214426Z/` with a manifest (prompt, model,
  resolved seed, brief hash). Output is on-brief (charcoal + orange, modular).
  Prompts are built from a **curated visual-descriptor template**, not a raw
  dump of the brief.

### The boundary this pipeline encodes

- **No render → engineered-CAD step.** Meshes (Stage 2) are triangle soup, not
  B-rep; and engineered features (screw locations, cup depth, vent area) are
  decisions and measurements, not pixels. Stage 3 — the real parts — is authored
  by hand in CadQuery, on purpose.
- **Taste is human, encoded in code.** Some taste is a number (→ `params.py`),
  some is form (vent shape, grille, cup profile → parametric geometry in
  `parts/*.py`). AI informs taste by showing options; it never sets a dimension
  or authors a part.
- **Convention is reused, not regenerated.** Mechanical primitives (boss, post,
  fillet, thread, snap) live in `parts/features.py`, authored once from
  established practice and reused across parts.
- **Scratch vs. curated.** Raw bulk runs go to gitignored `design/_scratch/`;
  only curated picks land in `design/explorations/` and
  `design/reference-meshes/` and get committed (the open-design story).

### Carry-forward

- **Migrate primitives into `parts/features.py`.** `features.py` is a stub
  (signatures only). `cup.py` step 3 still inlines its baffle-mounting boss +
  insert-bore logic; that convention should move into `features.py` and be
  reused once the primitives are implemented. Not done now (no refactor this
  session) — flagged for a future step. Joins the earlier carry-forwards
  (floating baffle bosses, first-pass vent grille).

---

## 2026-06-13 — Entering the form / industrial-design pass

The functional skeleton is proven — parametric CAD, build pipeline, four parts
exporting as valid solids — so the next pass is **form**. Added
`docs/industrial-design-brief.md`, built from the spec's locked-vs-open section:
it defines what the Daily Driver should look and feel like and frames the form
exploration (cup profile, rear grille, yoke/slider styling, finish) as 3–5
directions to choose from before any more geometry work. The chosen direction
then gets translated back into the parametric model, respecting everything the
brief locks.

**Carry-forward issues to fix when the chosen form goes back into the model**
(noting now so they aren't lost — not fixing here, no geometry changes this
session):

1. **Floating baffle bosses.** The four baffle-mounting bosses are currently
   posts that aren't anchored to the cup wall — they need to tie into the wall
   when the form is rebuilt.
2. **Clunky first-pass vent grille.** The rear vent array is the crude
   area-driven placeholder; the real grille is a form decision (it's the
   signature look) and gets designed in this pass.

---

## 2026-06-13 — First build runs; all four parts export; cup fillet was masking a failure

First time the toolchain ran against the geometry kernel. Set up a venv and
installed CadQuery, then ran `python build.py`.

- **Environment.** Only system Python (3.9.6) is available on this machine — no
  3.10–3.12 as the requirements note prefers. Tried 3.9 anyway since it's the
  empirical path, and it worked: `pip install -r requirements.txt` pulled
  **CadQuery 2.5.2** with **cadquery-ocp 7.7.2** (3.9 wheels exist), and import
  succeeded. No newer Python needed for now.
- **Result.** All four parts export to both STL and STEP, and all four are valid
  solids (`isValid() == True`): cup (65 faces), baffle (13), yoke (9, stub),
  slider (13, stub). The two flagged trouble spots that *did* hold up:
  - **Cup front-face shell** (`faces(">Z").shell(-wall_thickness)`) — works,
    clean open cup.
  - **Side yoke boss** (`Workplane("XZ")` boss union) — works, unions cleanly.
- **The real problem: the cup edge fillet was failing silently.** Step 6
  (`cup.edges("|Z").fillet(edge_fillet)`) raises `BRep_API: command not done`
  every run, and the old `except: pass` swallowed it — so the build printed
  `[ok]` while shipping a cup with **no fillet applied**. Diagnosed why:
  `"|Z"` selects all 51 vertical edges, but ~32 of those are the **vent-slot
  walls** and the rest are boss edges. A 1.5 mm fillet overruns the slot
  geometry and OCC aborts the whole operation. Scoping to the outer wall doesn't
  rescue it either — the cup is a **cylinder**, so its only outer vertical edges
  are the yoke-boss/cylinder intersection (a curved-on-curved saddle), which OCC
  refuses to fillet even at 0.5 mm.
- **Conclusion (not silently resolved).** A cylindrical first-pass form has no
  sharp outer vertical edges worth softening. **Which edges get a comfort fillet
  is a form-pass decision** that depends on the real outer profile — and the
  outer profile is an explicitly OPEN form question in the spec. So I did *not*
  invent a new filleting scheme.
- **Fix applied (cup.py step 6).** Scoped the fillet to the outer wall only (so
  it stops trying to fillet the vent slots — that was never the intent), and
  replaced the silent `except: pass` with a printed `[warn]` so a skipped fillet
  is **visible in the build**, not hidden behind `[ok]`. `edge_fillet` stays in
  `params.py`, flagged; the fillet activates once the form pass gives the cup
  real edges to soften. Build now reports the skip honestly and still produces
  all four valid solids.

### Repo location

The CAD repo now lives at `builds/daily-driver/` inside the MakerPhones working
tree (it had been dropped at the wrong path). It remains its own standalone git
repo (`github.com/makerphones/daily-driver`); the website repo gitignores
`builds/` so the two stay cleanly decoupled. Room for sibling builds later.

### Next

- Open `output/cup.stl` and `output/baffle.stl` in a viewer and sanity-check
  proportions (human review — not assessed here).
- Print the **baffle first** (flat, fast) against a real driver to confirm the
  cutout, seat, and gasket channel before committing a cup print.
- When the cup's outer **form pass** happens, decide which edges the comfort
  fillet should soften — the `[warn]` will clear once it has real edges.
- Stubs still TODO: `yoke` real gimbal geometry + cup-side mount, `slider`
  friction clamp — both gated on open questions (yoke-to-cup interface, headband
  arc radius).

---

## 2026-06-13 — Switched to a single MIT license

Replaced the split CERN-OHL-P-2.0 (source) + CC-BY-4.0 (docs) setup with one
**MIT** license over the whole repo.

- **Why MIT.** Simplicity — one short, universally understood license instead
  of two, and it's code-native, which fits a design that's *defined in code*
  rather than shipped as discrete hardware files.
- **Why permissive.** The whole point is for the design to spread — get used,
  forked, built, and sold freely. There's no moat here to defend with copyleft
  or a non-commercial clause.
- **Where the value actually lives.** Kits (sourced, matched parts in a box), a
  finished Warren Labs product for people who don't want to build, and merch.
  None of those depend on the design being closed — a published model doesn't
  make the kit or the assembled unit any less worth buying.
- **What stays protected.** The makerphones and Warren Labs *names and brands*
  are held back by trademark, separately from the code license. Anyone can build
  and sell the design; nobody can sell it *as* makerphones.

---

## 2026-06-13 — Licensed open, permissive with attribution

Picked the licenses and made the repo properly open.

- **Source / design files:** CERN-OHL-P-2.0 (CERN Open Hardware Licence v2,
  Permissive). **Docs** (spec, this log, README prose): CC-BY-4.0. SPDX headers
  on every `.py`; `LICENSE` + `LICENSE-docs` carry the full legal text.
- **Why permissive.** The whole point is for the design to spread — get built,
  forked, remixed, sold by whoever wants to. A copyleft or non-commercial clause
  would slow that down to protect a moat that isn't there. The design being open
  costs nothing, because the commercial value doesn't live in the geometry.
- **Where the value actually lives.** Kits (sourced, matched parts in a box), a
  finished Warren Labs product for people who don't want to build, and merch.
  None of those depend on the CAD being secret — a published STL doesn't make
  the kit or the assembled unit any less worth buying.
- **What stays protected.** The MakerPhones and Warren Labs *names and brands*
  are held back by trademark, separately from the design license. Anyone can
  build and sell the design; nobody can sell it *as* MakerPhones. Open design,
  protected brand — the two don't conflict.

---

## 2026-06-13 — Repo scaffolded, code-CAD toolchain chosen

Moved the Daily Driver from spec-only into a parametric CAD repo.

- **Toolchain:** CadQuery (code-based, B-rep, exports STL + STEP). Chosen over
  Fusion/MCP for this project specifically because the files are text — they
  version-control and diff naturally, and anyone can fork and modify. Trade-off
  (known going in): weaker at taste-driven surfaces and complex fillets than a
  GUI. Those get handled in the form pass; functional geometry lives in code.
- **Structure:** `params.py` is the single source of truth; one file per part
  in `parts/`; each part builds independently (matches the spec's modular,
  independently-iterable interface goal).
- **State:** `cup` and `baffle` are real first-pass geometry. `yoke` and
  `slider` are wired stubs (parameters exercised, real geometry TODO).

### Open questions carried from the spec (do NOT silently resolve)

1. **Pad lip vs. cup interior.** `pad_lip_od` = 62 sits well inside
   `cup_interior_diameter` = 78. The spec lists both but doesn't fully say
   where the lip lives — a raised ring on the cup front, or a feature of the
   baffle. Resolve cup + baffle together. Confirm HM5 inner-ring dia with
   calipers first.
2. **Baffle screw direction.** Current model puts heat-set inserts in the cup
   bosses and clearance holes in the baffle (screw from the front, into the
   cup). Spec lists "insert placement" under the baffle, which could mean the
   reverse. Pick one, note it here.
3. **Yoke-to-cup attachment.** Not specified. The cup currently has a
   placeholder boss on the +X side. Design the yoke and the cup mount together.
4. **Headband arc radius.** Spec's own open question — print jigs at 95/105/115
   mm inside radius, form blanks, test clamping force across head sizes before
   committing. Drives the slider and the whole fit.
5. **Production driver.** Baffle is parametric so the driver locks late. Update
   `driver_od` / `driver_aperture` in `params.py` once a specific driver with
   published measurements is chosen.
6. **Vent open area.** The rear vent slots are sized toward ~40% open with a
   crude area calc and a fixed 5 mm slot width. Exact open area + slot shape is
   both an acoustic tuning lever and the signature look — iterate by eye and by
   measurement.

### Next

- Run `python build.py` on the machine, open `output/cup.stl` and
  `output/baffle.stl` in a slicer/viewer, sanity-check proportions.
- Print the baffle first (flat, fast) against a real driver to confirm the
  cutout, seat, and gasket channel before committing a cup print.
