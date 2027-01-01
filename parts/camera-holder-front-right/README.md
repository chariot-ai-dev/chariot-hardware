# Camera holder, front right

**Draft. Not tested on the chair, not approved for a person or for driving.** Have someone qualified check it before it is used.

Two printed discs clamp the armrest loop from both sides. The outer disc carries two rings that hold the 50 mm tube of the [camera pod](../camera-pod/README.md).

| | |
|---|---|
| What it holds, where on the chair | camera pod, on the right armrest loop |
| Status | draft |
| Revision, date | r1, 2027-01-01 |
| CAD source | `cad/` (STEP); editable source in [`../camera-pod/cad/source`](../camera-pod/cad/source) (`front_mount.part.txt`, `front_clamp.part.txt`) |
| Print files | `print/` (STL, in mm) |
| Material, layer height, infill, walls | ASA, 0.2 mm, 100 %, 6 walls. **Print solid: the strength estimates assume it** |
| Orientation on the bed, supports | as exported; both pieces need supports |
| Screws, inserts | see below |
| Measured against | chariot-device `geometry/chair-geometry.yaml`, v4 (2026-12-29) |
| Photo | none yet |
| Lens centre, from the model | (+0.478, -0.287, +0.403) m in base_link, 0.562 m above the ground |
| From the mount point to the lens centre, from the model | (+0.053, +0.003, -0.097) m |
| Yaw, pitch, roll as drawn | -25°, 0°, 0° |

## Print

| Piece | Quantity | Colour | Walls | Infill | Mass, model | On the bed | Supports |
|---|---|---|---:|---:|---:|---|---|
| outer disc | 1 per front mount | blue | 6 | 100 % | 587 g | outer face on the bed | yes, about 870 mm2 |
| inner disc | 1 per front mount | blue | 6 | 100 % | 264 g | seat-side face on the bed | yes, about 450 mm2 |

Print one inner disc first and try it in the loop. The loop's opening, 78 mm, was read from photos to about ±3 mm.

## Screws

- 1 x M8 x 55 ISO 7380 A2 button head, 2 x 24 mm DIN 9021 washers, 1 x DIN 985 nyloc nut
- 1 x M6 x 55 ISO 7380 A2 button head, 2 x 18 mm DIN 9021 washers, 1 x DIN 985 nyloc nut
- 1 x M4 x 25 ISO 4762 A2, 2 x 9 mm washers, 1 x DIN 985 nyloc nut (pinch)

## Strength, estimates only

Solid ASA at 40 °C, 200 N for a few seconds, factor 2 wanted. Nothing was tested physically.

| Load | Factor |
|---|---:|
| Sideways knock, 200 N | 2.25 |
| Leaning down, 200 N | 2.46 |
| Pull on the inner disc, 400 N | 2.13 |
| M8 bolt, 3300 N, factor 1.5 wanted | 3.19 |

A poor print can break at about 65 % of these loads. Not covered: impact, vibration, creep under the bolts. **It is not a handle:** in an estimate at 800 N, a person's weight, it failed.

## Open

- **Pitch.** chair-geometry.yaml says −15° (owner's decision). This holder keeps the tube upright, so the camera looks level, 0°. One of the two must change before printing.
- **Camera node.** PRINT-LIST.md asks for a node, a microphone and an IMU in the holder. This revision holds the camera only (owner, 2026-12-29).
- The lens centre above assumes that it lies 4.5 mm behind the front of the lens. Measure it after printing, then enter the offset in chariot-device, not here.

- **Joystick cable.** Trace it first and lead it outside the discs. The bolts can crush it.

What was wrong with the last revision, and what changed: first revision in this repository.
