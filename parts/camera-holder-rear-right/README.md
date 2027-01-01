# Camera holder, rear right

> **On hold. Do not print it and do not drill the chair.** This revision is bolted through two 5.5 mm holes in the back tube. Those tubes hold the passenger's back and the push bar, and the holes weaken them sideways by about 40 % (estimate; wall and alloy unknown). The lower bolt also meets the backrest's fabric. A clamp without drilling is to replace it.

**Draft. Not tested on the chair, not approved for a person or for driving.** Have someone qualified check it before it is used.

A printed wedge on the back tube. It takes up the tube's lean of about 13° and holds the 50 mm tube of the [camera pod](../camera-pod/README.md) upright.

| | |
|---|---|
| What it holds, where on the chair | camera pod, on the right back tube below the push bar's foam |
| Status | draft, **on hold** |
| Revision, date | r1, 2027-01-01 |
| CAD source | `cad/` (STEP); editable source in [`../camera-pod/cad/source`](../camera-pod/cad/source) (`rear_mount.part.txt`) |
| Print files | `print/` (STL, in mm) |
| Material, layer height, infill, walls | ASA, 0.2 mm, 100 %, 6 walls. The strength estimates assume a solid print |
| Orientation on the bed, supports | as exported; needs supports |
| Screws, inserts | see below |
| Measured against | chariot-device `geometry/chair-geometry.yaml`, v4 (2026-12-29) |
| Photo | none yet |
| Lens centre, from the model | (-0.073, -0.218, +0.636) m in base_link, 0.795 m above the ground |
| From the mount point to the lens centre, from the model | (-0.068, -0.008, -0.064) m |
| Yaw, pitch, roll as drawn | -140°, 0°, 0° |

## Print

| Piece | Quantity | Colour | Walls | Infill | Mass, model | On the bed | Supports |
|---|---|---|---:|---:|---:|---|---|
| wedge | 1 per rear mount | blue | 6 | 100 % | 477 g | thick outer side on the bed | yes, about 890 mm2 |

## Screws

- 1 x M5 x 60 (top) and 1 x M5 x 50 (low) ISO 7380 A2 button head, each with 2 x 15 mm DIN 9021 washers and a DIN 985 nyloc nut, through 5.5 mm holes in the back tube
- 1 x M4 x 25 ISO 4762 A2, 2 x 9 mm washers, 1 x DIN 985 nyloc nut (pinch)

The slots for band clamps are untested, and the lower band would cross the fabric.

## Strength of the wedge, estimates only

Solid ASA at 40 °C, 200 N for a few seconds, factor 2 wanted. The chair's own tube is not included.

| Load | Factor |
|---|---:|
| Sideways knock | 3.30 |
| Leaning down | 2.88 |
| Knock at the tube's lower end | 4.50 |

## Open

- **Pitch.** chair-geometry.yaml says −15° (owner's decision). This holder keeps the tube upright, so the camera looks level, 0°. One of the two must change before printing.
- **Camera node.** PRINT-LIST.md asks for a node, a microphone and an IMU in the holder. This revision holds the camera only (owner, 2026-12-29).
- The lens centre above assumes that it lies 4.5 mm behind the front of the lens. Measure it after printing, then enter the offset in chariot-device, not here.

What was wrong with the last revision, and what changed: first revision in this repository.
