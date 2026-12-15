# Kit list: everything the headphone build needs

Started 2026-12-14. Jamey: *"I just received my order from StewMac for my guitar tune up tools, and I've realized
that I'm really short on what I need. I don't want to have the same issue with this headphone project."* **[Q]**

**Checked 2026-12-14:** Jamey has the ✓ items, and several irons. Inserts: has some, will buy M3 hardware.

How to use it: go through the shop with this list and tick **Have** first. Buy only what's left, and only for the
stage you're starting. Prices are estimates **[E]** unless a source is named. Part numbers for the Daily Driver
hardware are in [`BOM.md`](../BOM.md); this list doesn't repeat them.

## Stage 1: the NSC test bed (about two weeks after ordering)

| Item | Have? | Buy | Note |
|---|---|---|---|
| NSC housing, headband, drivers, damping (the AliExpress order) | | in the cart; order not confirmed | `warren-labs/docs/hardware/sourcing-outreach-2026-12.md` |
| 6 × Peerless HPD-50N25PR00-32 | | in the DigiKey cart, $78.33 with shipping and tariff; not ordered | the main driver |
| Small Phillips and hex screwdrivers (#0, #1; 1.5 to 3 mm hex) | ✓ | ~$15 | the housing is screwed together |
| Soldering iron, temperature controlled, with a fine tip | ✓ | | driver leads are thin |
| Solder: 63/37 or SAC, 0.5 to 0.8 mm, with flux | ✓ | ~$15 | |
| Flux pen, solder wick | ✓ | ~$10 | |
| Thin stranded wire (28 to 30 AWG), heat shrink | ✓ | ~$10 | |
| A cable that fits the housing socket | ✓ | | Jamey has plenty (2026-12-15); socket type unknown until it arrives |
| Digital calipers, 150 mm | ✓ | ~$25 | every measurement in the CAD comes from these |
| Multimeter | ✓ | | driver resistance; also the impedance jig resistor |
| Tweezers, small flush cutters, hobby knife | ✓ | ~$20 | cutting damping and foam |
| Small scissors and a circle cutter or punches (6 to 40 mm) | ☐ | ~$20 | round damping discs, foam rings |
| Glue: CA (thin and gel), and a removable one (rubber cement or Blu Tack) | ☐ | ~$15 | removable for tuning tests, CA once final |
| Foam tape, ~1.5 mm, for the driver gasket | ☐ | ~$8 | |
| Your ear pads from the shop, measured | ☐ | $0 | see the pad section below |

## Stage 2: the printer and printed parts

| Item | Have? | Buy | Note |
|---|---|---|---|
| Bambu X2D AMS Combo | ☐ | $799 to 2027-01-05 | decided; reasons in `warren-labs/designs/daily-driver/DESIGN-SPEC.md` |
| Filament: matte PETG 2 kg, PLA 1 kg, support filament 0.5 kg | ☐ | ~$60 to $90 | ASA later for parts you paint; TPU for the headband pad |
| A sturdy table, about 500 × 700 mm, near a window or vent | ✓ | | the exhaust matters for ASA |
| 99% isopropyl alcohol, lint-free wipes | ☐ | ~$10 | cleaning the build plate |
| Deburring tool, needle files | ✓ | ~$20 | |
| Sandpaper 220 to 800, sanding block | ✓ | ~$15 | |
| Heat-set insert tip set for the soldering iron | ☐ | ~$20 | the Daily Driver uses M3, M5 and 8-32 inserts |
| Heat-set inserts M3 × 5.7 (100), M5, 8-32 | ☐ | ~$27 | part numbers in `BOM.md` |
| M3 screws 6 and 8 mm, washers, wave washers, shoulder screws | ☐ | ~$40 | the rest of `BOM.md`, from several suppliers: order them in one go |
| Metric hex keys / drivers (2, 2.5, 3 mm) | ☐ | ~$15 | |

## Stage 3: measuring

| Item | Have? | Buy | Note |
|---|---|---|---|
| EARS Pro and its interface | ✓ | | |
| Dayton EMM-6 (XLR, serial 8797) and its calibration file | ✓ | | for the plywood baffle |
| Plywood baffle | ✓ | | |
| Impedance jig: 100 Ω resistor, connectors, clip leads | ✓ | under $20 | `caliper/docs/IMPEDANCE-JIG.md`; a drawer resistor is fine |
| Second input on an interface for the impedance sweep | ☐ | | the jig doc says to keep it off the EARS interface |
| A notebook or the rig log for every session | ✓ | | `warren-labs/measurements/RIG.md` |

## Stage 4: finishing (after the first cups print)

| Item | Have? | Buy | Note |
|---|---|---|---|
| High-build filler primer (aerosol) | ☐ | | plan in DESIGN-SPEC, "Sanding and painting" |
| Colour coat and a 2K clear | ☐ | | test over primer first |
| Respirator for 2K and sanding dust | ☐ | ~$40 | 2K clear needs one rated for isocyanates |

## Ear pads

Start with what's in the shop. Measure each pad that's near 100 to 105 mm across: outside and inside diameter,
depth, and how it mounts (a stretch skirt over a lip, or Beyer's clip ring). The Daily Driver's default pad is the
Beyer DT 770/880/990 family (`BOM.md`), so any Beyer pads on the shelf are already the right fit for it.
