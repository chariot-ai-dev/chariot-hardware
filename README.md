# chariot-hardware

The chair's mechanical parts and its hardware as configured: CAD, print files, configuration, bill of materials.

| File or folder | What |
|---|---|
| [CONFIGURATION.md](CONFIGURATION.md) | the chair's hardware by area, with the state and source of each statement |
| [BOM.md](BOM.md) | parts on hand, to buy, open |
| [PRINT-LIST.md](PRINT-LIST.md) | parts to design or print |
| `parts/<name>/` | one folder for each mechanical part |
| [`electronics/motor-ecu/`](electronics/motor-ecu/README.md) | motor and brake ECU: schematic, wiring, behaviour, tests (draft r1) |
| [`parts/_template/`](parts/_template/README.md) | copy this for a new part |

Revision 1 · 2027-01-01. No part is designed here yet. Nothing here is approved for a person or for driving.

## Add a part

1. Copy `parts/_template` to `parts/<name>`.
2. Put the editable CAD file and a STEP file in `cad/`.
3. Put the STL or 3MF file in `print/`.
4. Fill in the part's `README.md`: where it sits, status, revision, material, print settings, screws, photo.
5. Add or update its line in [PRINT-LIST.md](PRINT-LIST.md). If it changes what is on the chair, update [CONFIGURATION.md](CONFIGURATION.md) too.

## Rules

| Subject | Rule |
|---|---|
| Units | millimetres in CAD and print files. Export STL in mm: the format does not store the unit |
| Folder names | lower case with hyphens, what and where: `camera-holder-front-left` |
| File names | folder name and revision: `camera-holder-front-left-r2.step`, `-r2.stl` |
| Left, right | the chair's own, seen by the passenger. A mirrored part gets its own print file |
| Formats | prefer all three: editable source, STEP, STL. 3MF is welcome beside STL |
| Large files | over 50 MB: not in Git. Name the file, its sha256 and where to get it in the part's README |
| Revision | a new number when a printed part would differ. Say what was wrong before |
| Foreign parts | only with a licence that allows it. Keep author, source and licence in the part's README |

## Boundary

| Here | In [chariot-device](https://github.com/chariot-ai-dev/chariot-device) |
|---|---|
| mechanical CAD, print files | pin table, schematics, board layout |
| hardware as configured, with its state | wiring diagrams and the scripts that generate them |
| BOM and print list for people | geometry numbers and safety limits |

Firmware and simulators are generated from the files in chariot-device, so those numbers have one home. This repository links to them. A number
repeated here names its source, and the source wins.

Exception, by the owner's decision of 2027-01-02: the motor ECU's schematic is here, in `electronics/motor-ecu`.

After a holder is made, measure the offset from tube to lens and enter it in chariot-device,
[`geometry/chair-geometry.yaml`](https://github.com/chariot-ai-dev/chariot-device/blob/main/geometry/chair-geometry.yaml), not here.

The reasons behind the design are in chariot-docs:
[CH-DES-005](https://github.com/chariot-ai-dev/chariot-docs/blob/main/design/CH-DES-005-hardware-integration.md),
[CH-HW-001](https://github.com/chariot-ai-dev/chariot-docs/blob/main/hardware/CH-HW-001-camera-rig-v2.md).

## Licence

Apache-2.0 ([LICENSE](LICENSE)).
