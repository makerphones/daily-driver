# Measurement priorities — what to measure, when, and why

The design churns when measurements arrive out of order or get re-taken. This is
the ranked list of open measurements: **Tier 1 blocks the first print**, Tier 2 can
wait for the second print / acoustic loop. Each one says which param it sets, the
risk if it's wrong, and how to capture it. Measure Tier 1 with calipers + a photo
(scale reference in frame) before printing anything load-bearing.

> Rule of thumb: if a part **regenerates from** the number, it's Tier 1. If the
> number only **tunes** a part, it's Tier 2.

## Tier 1 — measure before the first print

| # | Measurement | Sets (param) | Risk if wrong | How |
|---|---|---|---|---|
| 1 | **Earpad cup-mount skirt Ø** (the diameter the pad's inner skirt stretches over — NOT the 60 mm ear hole, NOT the 100 mm foam OD) | `cup_outer_diameter` → cascades to lip, pivot bosses, `yoke_pivot_centres`, ear spacing | Pad won't seat, or the whole cup is the wrong size and everything downstream regenerates wrong | Turn the Dekoni pad inside-out; caliper the mounting opening / groove ID. Photo top-down with a ruler. |
| 2 | **Bow relaxed radius** + **developed (rolled-out) length** | `bow_radius`, `bow_developed_length` → ear spacing, slider height, arc angle | Wrong ear spacing → fit is off; worn-pose geometry wrong | Roll the bow across a ruler (length); lay it on paper, trace the arc, R = chord/sagitta or fit a circle. Photo with ruler. |
| 3 | **Driver OD** (40 / 42 / 50 mm class) + frame depth | `driver_od` → aperture, recess, guard all derive | Driver won't drop into the baffle recess; aperture wrong | Caliper the frame OD and the seat-flange depth. |

These three are the spine: pad → cup size, bow → fit, driver → baffle. Lock them
and most of `params.py` regenerates coherently.

## Tier 2 — measure before the second print or the REW/acoustic loop

| Measurement | Tunes (param) | How |
|---|---|---|
| Pad flange/groove depth + skirt thickness | `pad_lip_extension`, `pad_lip_thickness` (how far the lip sticks out / how thin) | Caliper the pad's mounting groove depth |
| Bow end-tab hole Ø + pitch | `bow_endtab_hole_*`, slider mount-bore pattern | Caliper hole Ø + centre-to-centre |
| Bow thickness + width confirm | `bow_thickness`, `bow_width` (33 mm looked wide — confirm flat-strap width) | Caliper the flat strap, not across a curve |
| Bow **worn** radius (on a head) | `bow_worn_radius` → ear spacing fine-tune | Pose on a head/form; note arc ≥180° for clamp |
| Baffle screw head height | insert/counterbore depth floor | Caliper the M3 head |
| Damping material + mass | acoustic tuning (later) | Scale + notes |

## Driver sound measurements: plan, 2026-12-14

The tables above are calipers. This is the sound side, starting with the Peerless HPD-50N25PR00-32. Jamey:
*"They're common so doing measurements and testing with them could be helpful, especially if I publish
findings."* A common driver measured three ways, against its own datasheet, is worth publishing.
Same order for every later driver (his Kingstate samples, Pablo's 40 mm and older single-sided 70 mm planars).

| Step | What | Gear | Status |
|---|---|---|---|
| A | **Impedance in free air** → Re, Fs, Qts, compared with the datasheet (Re 31 Ω, Fs 64 Hz, Qts 0.53) | The jig already designed in `caliper/docs/IMPEDANCE-JIG.md` (100 Ω sense resistor, under $20, a separate interface); REW meanwhile | Caliper's engine has the math; wiring it in is backlog #1 |
| B | **Bare driver on the EARS Pro**: a printed flat test plate that holds the driver and seats on the EARS like a headphone | The plate, drawn here in CadQuery once the EARS coupler face is measured | Plan only; needs the coupler dimensions |
| C | **In the Daily Driver cup** on the EARS Pro, then tuning | The first printed cup and baffle | Waits on a printer |

- A and B use the same plate and the same setup for every driver, so results compare from driver to driver.
- **Step B fixture, his design (2026-12-14):** a printed test cup that stands in for a cup and pad, made of
  rigid plastic so every seat on the EARS is the same. The driver mounts on a swappable plate (the adapter
  ring idea: one cup, a plate per driver size). A rigid ring won't leak or damp like a foam pad, so it's for
  comparing drivers with each other, not for final tuning. Possible addition: a small, fixed leak hole, so
  the bass looks more like a real pad's.
- **Reference driver:** something kept unmodified in the same cup and measured every session, so a change in
  the rig shows up before it's mistaken for a difference in a driver. His idea is an HD 650 or similar. The
  catch: it has to be one we can mount on our plate and buy again. The HD 600 family driver comes built into
  its own baffle, and no current listing for it was found. One untouched Peerless kept as the "golden" unit
  is the easy choice. Open, his call. **His reply, 2026-12-14:** a Beyerdynamic could still be a good
  reference; *"I have a bunch of those parts we could play with and I could buy one for testing if it makes
  sense. But, it's not a screw in baffle."*
- **How many Peerless (recommendation, not decided):** 5 to start: 2 for the first headphone, 1 untouched
  reference, 1 to take apart, 1 spare. $53.45 at $10.69 each, before shipping. Buy 5 more only when measuring
  unit-to-unit variation is next; ten units is a fair sample to publish. He offered 4 to 10.
- The plate is a new fixture: when it's first used, it gets an entry in `warren-labs/measurements/RIG.md`,
  and its captures are kept apart from the headphone corpus.
- To measure for the plate: the EARS Pro coupler face (outer size, flat area, how a headphone pad seats).
- Optional, his plywood baffle: 12 × 12 in, about 1.5 in thick, rounded back edge, takes a printed plate about
  4 in across. It answers a different question from step B: the driver on its own in open air, which is how
  Peerless drew its datasheet curve (2.83 V at 1 m). Step B is what predicts the headphone. Limits: by the common
  rule of thumb (baffle step near 4,560 ÷ width in inches Hz) a 12 in baffle stops acting infinite below about
  380 Hz (an earlier note here said 1 kHz, which was wrong). The IEC 60268-5 standard baffle is roughly
  1.35 × 1.65 m (per a diyAudio thread, not the standard's text). Reaching the Peerless's 64 Hz Fs would take a
  baffle about 6 ft wide, and the 4 × 6 × 8 ft room's reflections would spoil the low end anyway, so a bigger
  baffle isn't worth building. The mic is his **Dayton EMM-6** (XLR, serial 8797, Dayton's cal file; the USB
  one is unreliable), already used for the room (`hq/SPACES.md`). Use the baffle to check a driver against its
  datasheet above a few hundred hertz, not to tune.
- **Donor headphone (his idea, 2026-12-14):** a stock headphone whose cups, headband, yokes and pads we keep,
  swapping in our printed baffle and driver. A faster test bed than printing the whole Daily Driver.
  His words: *"Finding the right headphone for this is going to be interesting."* What a donor needs: cups
  that open with screws, not glue; a baffle we can replace with a printed one; spare parts sold separately;
  common enough that others can repeat the test. Candidates, all unverified until a teardown is checked:
  see the ranking below.
- **Donor ranking, researched 2026-12-14 (ranking is Claude's judgement; fit for a 50 × 10 mm driver is
  unverified in every case):**
  1. **Fostex T50RP mk3:** the baffle is a separate plate screwed to the cup, and Fostex sold it as a part
     (1412003700, $15.90 at Full Compass, mostly out of stock). Biggest mod scene, including Dan Clark's
     "Open Alpha" printed parts that use the stock headband and hardware (M2.5 × 8 and M2.5 × 6 screws, per a
     forum post). Catch: the mk4 housing was redesigned, so mk3 parts may not fit it.
  2. **Beyerdynamic DT 770 Pro:** best factory parts support: driver system €48.70, headband €9.30, pads €21,
     service kit €7 (beyerdynamic EU). He has many Beyer parts already. Catch: no screws; the driver is glued
     and the baffle is a press-fit ring, so a printed baffle has to copy that fit. Closed back.
  3. **Audio-Technica ATH-M50x:** the driver plate is held by 4 screws (iFixit teardown); official driver
     $26.35 at Full Compass. Closed back.
  4. **Sennheiser HD 600/650:** official spares with exploded views, but clips, not screws, and $450 new.
  5. **Philips SHP9500, Superlux HD 668B:** already 50 mm drivers, cheap, but no spare parts and glue is likely.
  Only the Sony MDR-7506 and AKG K240 had a published service manual or parts sheet, and both use smaller
  drivers. Key sources: fullcompass.com/prod/528524,
  head-fi.org thread 825868 (Open Alpha), europe.beyerdynamic.com/spare-parts,
  ifixit.com/Teardown/Audio-Technica+ATH-M50x+Teardown/135646.
- Caliper changes these steps need are logged in `~/Projects/caliper/docs/BACKLOG.md` (impedance, raw driver
  numbers, a fixture field on every capture).

## What's currently a guess (so you know what you're de-risking)

From the DESIGN-LOG, these ship as `ESTIMATE`/`TBD` today and want Tier-1/2 numbers:
`cup_outer_diameter=90` (Tier 1, pad), the whole bow block (Tier 1/2),
`driver_od=42` (Tier 1), `pad_lip_extension=5`/`thickness=2` (Tier 2, reaches Ø100
so likely shrinks once the real groove is measured), `bow_worn_radius=78` (Tier 2).

## Capture standard (so a number is never ambiguous later)

- **Scale reference in every photo** — a steel ruler, or a printed Ø25 mm
  calibration disk you keep on the bench. Caliper readings beat photos; photos
  catch what you forgot to measure.
- **Record the number AND its confidence** in the brief / params comment:
  `MEASURED` / `ESTIMATE` / `TBD`. Never invent a number to make geometry "work".
- After measuring: set the param → `build.py` (N/N) → `gate.py` (0 HARD) →
  DESIGN-LOG entry → commit → push. The ESTIMATE is overwritten cleanly.
