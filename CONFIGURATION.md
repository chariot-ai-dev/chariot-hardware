# The chair's hardware as configured

Revision 1 · 2027-01-01

**No source says that any of these electronics are fitted to the chair, and the chair has never driven under this system.** Each row says how far it is.

| State | Means |
|---|---|
| built | exists as described; not fitted to the chair. The row says whether it has run |
| measured | a value taken on the real part |
| chosen by owner | decided, not built |
| planned | proposed in a design, not decided or not built |
| open | not known or not decided |

Sources: **D** = [electrical design](https://github.com/chariot-ai-dev/chariot-device/blob/main/docs/DESIGN.md), **P** =
[pin table](https://github.com/chariot-ai-dev/chariot-device/blob/main/docs/pin-allocation.md), **B** =
[device parts list](https://github.com/chariot-ai-dev/chariot-device/blob/main/bom/bom.md), **F** =
[hardware facts](https://github.com/chariot-ai-dev/chariot-device/blob/main/docs/FACTS.md), **G** =
[chair geometry](https://github.com/chariot-ai-dev/chariot-device/blob/main/geometry/CHAIR-GEOMETRY.md), **N** = the camera node draft in chariot-device,
`camera-node/` (not published yet), **bench** = read or measured on the board, **owner** = the owner's word, with its date.

## Chair

| Item | Today | State | Source |
|---|---|---|---|
| Chair | MobilityPlus+ Ultra-Light Instant Folding. The label of the actual chair is not recorded | open | G |
| Outline | 1.007 m long | measured | G |
| Track, axle to caster wheels | 0.565 m, 0.570 m | measured | G |
| Driving box | 0.95 m ahead of the axle, 0.25 m behind, 0.45 m to each side | chosen by owner | [safety limits](https://github.com/chariot-ai-dev/chariot-device/blob/main/geometry/safety-limits.yaml), 2026-12-29 |
| Speed limit of the software | 1.5 m/s, on no board yet | chosen by owner | owner, 2027-01-01 |
| Real top speed, braking distance | | open | not measured |
| Mass, centre of mass, ground clearance, anti-tippers | | open | G, section 6 |

## Main computer

| Item | Today | State | Source |
|---|---|---|---|
| Board | BeagleBone AI-64 (TI TDA4VM), Debian 13 on its internal storage | built | bench |
| Two A72 cores | Linux; to run the driving software under the Theia supervisor | planned | owner, 2027-01-01 |
| C7x with matrix accelerator | neural networks. A 16-bit network with four camera pictures: about 40 ms, the network alone | measured | bench, 2027-01-01 |
| Two C66x, MAIN R5F 0_0 and 0_1 | TI's vision firmware | built | bench |
| MAIN R5F 1_0 and 1_1 | one lockstep core: Zephyr and ArduRover. Installed is an older image that simulates the chair and has no motor code | built | bench |
| Fan | 5 V fan on the board's fan header. The Linux kernel sets its speed: always slow, and four faster steps at 50, 60, 70 and 80 °C | built | owner and board overlay, 2027-01-01 (overlay not published yet) |
| Temperature in a closed box on the chair | | open | |
| Cape | level shifter, hardware dead-man, brake switches, sensor connectors. Drawn for a proto cape | planned | D, P |

## Cameras

| Item | Today | State | Source |
|---|---|---|---|
| Cameras | four Ethernet fisheye cameras, 12 V. Settings by protocol, video by streaming | chosen by owner | owner, 2027-01-01 |
| Module | SigmaStar SSC377D, Sony IMX335, lens MCL12D2_AF, 135° × 100.7° nominal. Four on hand; one was on the bench | built | B, F |
| Mount points | front (0.425, ±0.290, 0.500) m, rear (−0.005, ±0.210, 0.700) m from the rear axle's middle | measured | G, section 5 |
| Angles | yaw ±25° front, ±140° rear; pitch −15°; roll 0° | chosen by owner | G, section 5 |
| Holders, offset from tube to lens | holders being designed; offset unknown | open | G, section 5 |
| Lens calibration | one camera provisional, the others borrow its values | open | [chariot-perception](https://github.com/chariot-ai-dev/chariot-perception) |
| Rear cameras | on the backrest, which moves a little. Correcting this with an IMU is an idea, not tested | open | owner, 2027-01-01 |
| Ethernet switch | HORACO LG720S-4T1GT, 5 ports: four cameras and the board, none free. On hand; supply range to be read on the label | open | B, D |

## Cables to each camera

| Item | Today | State | Source |
|---|---|---|---|
| Cable 1 | Ethernet cable: network and 12 V | chosen by owner | owner, 2027-01-01 |
| How 12 V gets onto cable 1 | the switch uses all four pairs of a port, and 12 V must never reach it. A splitter or injector is needed at both ends, or a camera link that leaves two pairs free | open | D, section 9 |
| Cable 2 | Ethernet cable, only for SPI. One pair for each signal, with its ground: clock, data to the node, data from the node, chip select. No pair is left for an interrupt | chosen by owner | owner, 2027-01-01 |
| Connectors | different connectors, or at least key and colour | open | N |

> **Danger: the 12 V cable and the SPI cable must not be interchangeable.** They are the same kind of cable. 12 V in an SPI socket destroys the
> BeagleBone. The two motor-driver links also use RJ45 and carry 5 V and motor signals: never plug them into the network.

## Camera nodes

One small controller beside each camera. It is not connected to the camera. Nothing is wired and no node program exists.

| Item | Today | State | Source |
|---|---|---|---|
| Controller | ESP32-C3 beside each camera, 5 V from a buck converter there | chosen by owner | owner, 2027-01-01 |
| Link | SPI7 of the board, owned by Linux; 512 bytes, 100 times a second, 4 MHz | planned | N |
| IMU | LSM6DS3 on the node | planned | N |
| How many IMUs are needed | two (front), three or four | open | |
| Microphone | I2S microphone on the node, for sound direction on the Linux cores. Only an outlet and space are needed now | planned | N |
| Lamps | 12 V LED strips switched by the node: blinkers left and right; stop and tail; reversing. **No front light** | chosen by owner | owner, 2027-01-01 |
| Strips, switches, currents | | open | |

## Horn and chime

| Item | Today | State | Source |
|---|---|---|---|
| Place | on the chair controller (R5F), not on the camera nodes | chosen by owner | owner, 2027-01-01 |
| Device | | open | owner is looking |

## Joystick

| Item | Today | State | Source |
|---|---|---|---|
| Operation | one push button on top of the stick, no stop button. Button alone stops | chosen by owner | owner, 2026-12-31 |
| Sensors | two 2 kg bar load cells, 60° apart, 1.0 mV/V by their label. No run is recorded | built | D, section 10 |
| Electronics | two HX711 converters and an ESP32-C3, serial link to the R5F. No run is recorded | built | D, section 10 |
| Firmware | older rule: grip switch and a mode button. Not yet changed to the one-button rule; not run on hardware | open | [joystick firmware](https://github.com/chariot-ai-dev/chariot-firmware/tree/main/joystick) |
| End stops | mandatory | open | D, section 10 |
| Three-dimensional load cells | to replace the bars later | planned | owner, 2026-12-29 |
| Independent stop that does not pass through the stick | emergency-stop button in the electrical design; no qualified design | open | D, section 2 |

## Radio

| Item | Today | State | Source |
|---|---|---|---|
| Transmitter | an ordinary RadioMaster radio; model not recorded | chosen by owner | owner, 2026-12-29 |
| Receiver | ExpressLRS, MAVLink, serial port of the R5F. On hand, model not recorded | planned | B, P |
| Channel 5 | arms. Arming does not open the brake | planned | receiver design, 2026-12-29 |
| Channel 7 | releases the brake, spring switch | planned | the same |
| Channel 8 | driving mode | planned | the same |
| Video for a remote helper | separate link | open | [CH-DES-005](https://github.com/chariot-ai-dev/chariot-docs/blob/main/design/CH-DES-005-hardware-integration.md) |

## Motors, brakes, power

| Item | Today | State | Source |
|---|---|---|---|
| Motors | two 24 V brushed gear motors, type ZD101AZ / MY1016Z, 250 W, listed as on hand. Whether they are the chair's own is not recorded | open | B, F |
| Motor drivers | two BTS7960 modules on hand and drawn into the prototype. They lock out from 27.6 V; the full battery has 29.2 V | open | B, D section 2 |
| Brakes | electromagnetic, on the motors, closed without power. Coil current not measured | open | F, D |
| Brake rule | always closed unless the chair moves; only a person releases it after a motor stop | chosen by owner | owner, 2026-12-29 |
| Battery | LiFePO4, 8 cells in series, 25.6 V nominal, with BMS. Listed as on hand; capacity and model not recorded | open | B, F |
| Charger | | open | |
| Converters | 24 V to 5 V, 10 A, and 24 V to 12 V, 3 A. On hand | planned | B, D |
| 12 V budget with lamps and nodes | the design counts only cameras and a fan | open | D, section 2 |
| Main fuse, isolator, contactor, emergency stop | drawn, to buy | planned | B, D |
| Wheel sensors | none in the design; probably none later | planned | F; owner, 2027-01-01 |

## Position and motion sensors

| Item | Today | State | Source |
|---|---|---|---|
| GPS | u-blox module, serial port of the R5F. On hand, model not recorded | planned | B, P |
| IMU on the cape, I2C | GY-521 (MPU-6050). On hand | planned | B, D section 6 |
| IMU on the cape, SPI | LSM6DS3. On hand | planned | B, D section 6 |
| Compass | LIS3MDL with LSM6DSOX on one board. On hand | planned | B, D section 6 |
| Kerb or depth sensor | needed before self-driving near roads | open | |

## Display

| Item | Today | State | Source |
|---|---|---|---|
| Display | the passenger's own phone; no display on the chair | chosen by owner | owner, 2026-12-28 |
| Phone link to the board | | open | |

## Where sources disagree

| Subject | One source | Another |
|---|---|---|
| Camera IMUs | D, P: two, in front, read by the R5F on SPI6 with interrupt wires | N: on the camera nodes, read by Linux on SPI7, no interrupt wire. Both use header pins P9_23 and P8_21, so only one can be built |
| 12 V for the cameras | D and the wiring: a separate 12 V lead | owner: in the network cable |
| Fan | D, B: 60 mm fan, drawn on 12 V | bench: 5 V fan on the board's header |
| Joystick | D, P and the frame: grip switch, mode button with forward, back and pivot | owner: one button |
| Motor drivers | B: on hand and drawn in | CH-DES-005: not selected |
| Microphones | D, section 11: a card in the board's M.2 slot | N: on the camera nodes |
