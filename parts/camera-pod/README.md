# Camera pod

**Draft. Not tested on the chair, not approved for a person or for driving.** Have someone qualified check it before it is used.

One closed unit for each camera; all four are the same. The camera, with its lens on, is screwed to the camera plate and the plate to the mushroom. That unit slides into a 50 mm aluminium tube. A clear sheet, bent round the tube, covers the window.

| | |
|---|---|
| What it holds, where on the chair | one IMX335 camera module, lens 135° × 100.7°; in each of the four camera holders |
| Status | draft |
| Revision, date | r1, 2027-01-01 |
| CAD source | `cad/` (STEP), `cad/source/` (Partdown text, for the 3D Builds editor in Claude; covers the holders too) |
| Print files | `print/` (STL, in mm) |
| Material, layer height, infill, walls | ASA, 0.2 mm; infill and walls below |
| Orientation on the bed, supports | as exported; see below |
| Screws, inserts | see below |
| Measured against | camera: owner's sizes, 2026-12-29 (board 38 × 38 × 1.6 mm, holes 34 × 34 mm M2, lens Ø 28 mm and 25 mm above the board, 10 mm below) |
| Photo | none yet |

## Print

| Piece | Quantity | Colour | Walls | Infill | Mass, model | On the bed | Supports |
|---|---|---|---:|---:|---:|---|---|
| fit gauge | 1, print first | any | 4 | 40 % | 8 g | standing, as exported | none |
| camera plate | 1 per pod, 4 in all | matt black | 4 | 60 % | 4 g | flat | none |
| mushroom | 1 per pod, 4 in all | off-white | 4 | 40 % | 50 g | upside down: cap top on the bed | yes, in the camera bay, about 390 mm2 |
| window frame | 1 per pod, 4 in all | matt black | 4 | 60 % | 15 g | standing on one ring end, as exported | yes, small (130 to 160 mm2) |

Print the fit gauge and one camera plate first. Screw the camera on and slide it through a piece of the tube.

## Tube: cut, not printed

Aluminium tube 50 × 2 mm, 150 mm long, one for each pod. Window: one 48 mm hole, its centre 63 mm from the top end. Two 3.4 mm holes at 32.5 mm and 93.5 mm from the top end, in line with the window. `cad/camera-pod-tube-r1-reference.stl` is only for looking at.

The 48 mm saw is nearly as wide as the tube and can grab. Put a round piece of wood inside, clamp the tube in a V-block, wear eye protection, never hold it by hand.

## Screws and other parts, for one pod

- 6 x M3 x 5.7 brass heat-set, 4.0 mm holes (4 for the camera plate, 2 for the window frame)
- 4 x M2 x 6 pan head A2 (ISO 7045) into the camera ears; 4 x M3 x 8 button head A2 (ISO 7380) with 4 x M3 washers (DIN 125) into the mushroom
- 2 x M3 x 10 button head A2 (ISO 7380), through the tube into the mushroom
- clear PETG sheet 0.5 mm, 79 x 54 mm
- closed-cell foam 1 mm, one side sticky, 79 x 54 mm with a 49 mm hole
- 3 cable ties, 3 mm wide
- short lens lock screw, sticking out 5 mm or less

## Check on the real camera first

- The front of the lens holder's ears is drawn 5 mm above the board, read from a photo. 1 mm more or less can make the lens scrape in the tube.
- The ears' holes are taken as threaded M2. If not: M2 × 14 with nuts behind the board.
- The lens's thumb screw is too long. Use a screw that sticks out 5 mm or less.
- The cable connector must point down.

## View

Traced in the model, for an evenly spaced fisheye: the pod cuts 0 % of the 135° × 100.7° picture if the lens centre is 2 mm behind the front of the lens, 0.3 % at 4.5 mm and about 1.3 % at 6 mm, always in the far corners. Not checked with the real lens.

## Not tested

Heat, rain, reflections in the clear sheet. The bottom of the tube is open.

What was wrong with the last revision, and what changed: first revision in this repository.
