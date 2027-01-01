# Bill of materials

Revision 3 · 2027-01-01. Moved from chariot-docs, where it was revision 2.

| Status | Means |
|---|---|
| on hand | a source says the owner has it. It does not mean fitted, tested or approved |
| to buy | needed by a design, not on hand by any source |
| open | not chosen |

No source says that a part is fitted to the chair. Do not order or connect parts from this list alone. The parts of the electrical prototype, down to each resistor, are in the
[device parts list](https://github.com/chariot-ai-dev/chariot-device/blob/main/bom/bom.md), generated from the schematic; "on hand" below comes from there unless another source is named.
Write serial numbers and order data elsewhere, not here.

## Chair and mechanics

| Item | Quantity | Status | Note |
|---|---:|---|---|
| [MobilityPlus+ Ultra-Lightweight Instant Folding chair](https://mobilitypluswheelchairs.co.uk/products/mobilityplus-ultra-lightweight-instant-folding-electric-wheelchair?variant=55714122793338) | 1 | on hand | a real chair was measured on 2026-11-22; its label, year and differences from the shop's page are not recorded |
| Rear wheels, 12.5 in | 2 | on hand | rolling radius not measured |
| Front casters, 8 in | 2 | on hand | trail 60 mm, measured |
| Camera holders | 4 | open | see [PRINT-LIST.md](PRINT-LIST.md) |
| Enclosures, mounting plate, cable guides | | open | see [PRINT-LIST.md](PRINT-LIST.md) |

## Computer

| Item | Quantity | Status | Note |
|---|---:|---|---|
| BeagleBone AI-64 | 1 | on hand | running on the bench. Board revision not recorded |
| Heat sink | 1 | open | type not recorded |
| 5 V fan for the board's fan header | 1 | on hand | running under kernel control since 2027-01-01. Model not recorded |
| 60 mm fan, voltage not recorded | 1 | open | the older design's fan. Is it the same as the one above? |
| Proto cape and its parts | 1 | to buy | device parts list |

## Cameras and camera nodes

| Item | Quantity | Status | Note |
|---|---:|---|---|
| Ethernet camera module SSC377D + IMX335, lens MCL12D2_AF, 12 V | 4 | on hand | lens label of each camera to be confirmed |
| Ethernet switch HORACO LG720S-4T1GT | 1 | on hand | 5 ports, none free; supply range to be read |
| Ethernet cable, network and 12 V | 4 | to buy | one for each camera |
| 12 V injector or splitter for the network cable | | open | four RJ45 terminal boards on hand are planned for the motor-driver links |
| Ethernet cable, board to switch | 1 | to buy | |
| Cable for SPI, four pairs | 4 | to buy | connector must not fit the 12 V cable |
| ESP32-C3 for the nodes | 4 | to buy | one is on hand, meant for the joystick |
| Buck converter 12 V to 5 V for the nodes | 4 | open | not chosen |
| LSM6DS3 breakout | 3 | on hand | the older design uses one on the cape and two at the front cameras |
| LSM6DS3 for rear nodes | 2 | open | number of IMUs not decided |
| I2S microphone | 4 | open | not chosen |
| SPI buffers, cape and node side | | open | parts named in the draft as examples only |
| 12 V LED strips: blinkers, tail and stop, reversing | | open | no front light |
| Switches for the strips | | open | |
| Calibration board | 1 | open | |

## Controls, sound, radio, display

| Item | Quantity | Status | Note |
|---|---:|---|---|
| Bar load cell, 2 kg, 1.0 mV/V | 2 | on hand | |
| HX711 converter | 2 | on hand | the source says to buy a second if only one is there: count them |
| ESP32-C3 for the joystick | 1 | on hand | |
| Push button | 1 | on hand | was the mode button; whether it suits the top of the stick is open |
| Grip switch | 1 | open | in the older design. Owner's one-button rule of 2026-12-31 makes it doubtful |
| Three-dimensional load cells | | open | for a later stick |
| Horn and chime | 1 | open | owner is looking for a device |
| ExpressLRS receiver | 1 | on hand | model not recorded |
| RadioMaster radio with an on/off switch, a spring switch and a mode switch | 1 | open | chosen by the owner; no source says it is on hand |
| Video link for a helper | 1 | open | |
| Passenger's phone | 1 | on hand | model not recorded |
| Powered USB 2.0 hub | 1 | to buy | |

## Position and motion sensors

| Item | Quantity | Status | Note |
|---|---:|---|---|
| u-blox GPS module | 1 | on hand | model and antenna not recorded |
| GY-521 (MPU-6050) | 1 | on hand | |
| LSM6DSOX + LIS3MDL board | 1 | on hand | compass |
| Wheel sensors | 0 | open | none planned |
| Sensor for kerb height | | open | |

## Drive

| Item | Quantity | Status | Note |
|---|---:|---|---|
| Gear motor with electromagnetic brake, 24 V | 2 | on hand | listed as type ZD101AZ / MY1016Z, 250 W. Label, and whether they are the chair's own motors, to be confirmed |
| Motor driver BTS7960 | 2 | on hand | for bench tests only. **Not selected for the chair** |
| Motor driver for the chair | | open | must suit 29.2 V, regeneration and the motor current |

**The motor driver is not ready.** A full battery has 29.2 V. The BTS7960 locks out from 27.6 V, and nothing takes up regenerated energy.

## Battery, power, protection

| Item | Quantity | Status | Note |
|---|---:|---|---|
| LiFePO4 battery, 8 in series, with BMS | 1 | on hand | capacity, currents and model not recorded |
| Charger | 1 | open | |
| Converter 24 V to 5 V, 10 A, Daygreen B10-1224-05 | 1 | on hand | not isolated |
| Converter to 12 V, 3 A, QIF-0840-12-36W | 1 | on hand | enough for lamps and nodes? Not calculated |
| Main fuse, branch fuses, holders | | to buy | ratings in the device parts list |
| Battery isolator | 1 | to buy | |
| Contactor, 24 V coil | 1 | to buy | |
| Emergency-stop button | 1 | to buy | part of the independent stop, whose design is open |
| Power wire, terminals, distribution blocks | | to buy | |

## Hand-carried camera frame (V2)

| Item | Quantity | Status | Note |
|---|---:|---|---|
| Frame with the chair's camera places | 1 | open | [CH-HW-001](https://github.com/chariot-ai-dev/chariot-docs/blob/main/hardware/CH-HW-001-camera-rig-v2.md) |
| Portable supply, recorder, storage | 1 each | open | |

It uses the cameras and the switch above. It has no motors.
