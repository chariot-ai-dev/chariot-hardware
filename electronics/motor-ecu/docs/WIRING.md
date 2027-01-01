# Wiring

Battery off and isolator S0 open for all wiring. Names S0, S1, K1, XP, XM, XN, F1 to F7 are those of chariot-device `docs/DESIGN.md`.

## Board connectors

| Pin | Net | Goes to | Wire |
|---|---|---|---|
| J1.1 | 24 V logic | XP through **F9 1 A** | 0.75 mm2 |
| J1.2 | GND | XN | 0.75 mm2 |
| J2.1 | VBRK | F4 (3 A), after the e-stop | 0.75 mm2 |
| J2.2 | VESTOP | S1 output, before F4 | 0.75 mm2 |
| J2.3 | K1_COIL | K1 coil +. Coil - goes to XN | 0.75 mm2 |
| J2.4, J2.5 | left brake + and - | left brake coil, two wires | 0.75 mm2 |
| J2.6, J2.7 | right brake + and - | right brake coil, two wires | 0.75 mm2 |
| J2.8 | GND | XN | 0.75 mm2 |
| J3.1, J3.2 | CANH, CANL | AI-64 cape transceiver | twisted pair |
| J3.3 | GND | AI-64 cape GND | 0.25 mm2 |
| J3.4 | DRV_ARM | AI-64 P8_14 | 0.25 mm2, 1 m or less |
| J4.1 | RS232 out | driver RX | 0.25 mm2 |
| J4.2 | RS232 in | driver TX | 0.25 mm2 |
| J4.3 | driver GND | driver GND beside TX/RX | 0.25 mm2 |
| J4.4 | driver +5V | driver +5V | 0.25 mm2 |
| J4.5, J4.6 | EN1, EN2 | driver EN1, EN2 | 0.25 mm2 |
| J5.1, J5.2 | thermostat | TH1 on the brake resistor | 0.25 mm2 |
| J6.1 | VMOT | XM through **F10 15 A** | 2.5 mm2 |
| J6.2 | brake resistor | resistor. Its other end goes to J6.1, after F10 | 2.5 mm2 |
| J6.3, J6.4 | GND | XN, both pins | 2.5 mm2 |

**K1's coil + moves from S1 to J2.3.** Before, the coil was wired straight to the e-stop.
**Brake - must not go to XN or the chassis.** It returns through the board. This differs from chariot-device.

The brake resistor current (12.8 A) flows through J6.3 and J6.4. On the board, join this ground to the logic ground at one point, beside J6.

## Motor driver

| Terminal (name on the housing) | Goes to | Wire |
|---|---|---|
| DC+ | XM (after K1) | 6 mm2 |
| DC- | XN | 6 mm2 |
| M1+, M1- | left motor | 4 mm2 |
| M2+, M2- | right motor | 4 mm2 |
| DC_IN, OUT, FR1, FR2, SIN1, SIN2, A1, B1, A2, B2, CAN_H, CAN_L | not connected in r1 | |

The names come from the seller's photo, not from a manual. If a motor turns the wrong way, swap its two wires.

## Jumpers

| | r1 |
|---|---|
| JP1, 120 R | closed: the ECU is one end of the CAN cable. The AI-64 board is the other end |
| JP2, level for EN1/EN2 | **open** until the driver manual says +5 V or GND |

Relay K2 is drawn with function numbers: A1/A2 coil, 11/21 common, 12/22 closed at rest, 14/24 open at rest.
Take the real pin numbers from the relay's datasheet.

## Board build

- Heatsink on Q7 and D21, electrically insulated. Keep the resistor away from cables, plastic and the passenger: it gets very hot.
- U9 to U11, R44 to R52 and Q7 close together. C26 directly at U11.
- U3 as a breakout board: remove its own 120 R, or leave JP1 open.
