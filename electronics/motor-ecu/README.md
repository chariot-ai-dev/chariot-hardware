# Motor ECU r1

Moves the two drive motors and releases the two magnetic brakes. It does nothing else.

**Status: draft. Not built, not tested, not reviewed. Not for use with a person on the chair.**

![Brake switches](docs/sheets/motor-ecu-5.png)

| File | What |
|---|---|
| [docs/motor-ecu-r1.pdf](docs/motor-ecu-r1.pdf) | the schematic, 7 sheets |
| [kicad/](kicad/) | the schematic as a KiCad project (7 or newer) |
| [docs/WIRING.md](docs/WIRING.md) | every connector, wire size and fuse |
| [docs/BEHAVIOUR.md](docs/BEHAVIOUR.md) | what the ESP32 must do: states, messages, limits |
| [docs/TEST-PLAN.md](docs/TEST-PLAN.md) | tests in order, before anyone sits on the chair |
| [docs/BOM.md](docs/BOM.md) | parts |
| [sim/brake-switch.cir](sim/brake-switch.cir) | brake switch simulation (ngspice) |
| [tools/](tools/) | the scripts that draw and check the schematic |

## How it fits together

```mermaid
flowchart LR
  R5F["AI-64, R5F core<br/>decides speed"] -- "CAN: commands, status" --> ESP["ESP32-S3"]
  R5F -- "DRV_ARM pulse" --> PERMIT["Permit logic"]
  ESP -- "ALIVE pulse" --> PERMIT
  ESP -- RS232 --> DRV["Motor driver LKDS48502"]
  PERMIT -- "enable contacts" --> DRV
  DRV --> ML["Left motor"] & MR["Right motor"]
  PERMIT --> BRK["Brake switches"]
  ESP -- "left, right" --> BRK
  BRK --> BL["Left brake"] & BR["Right brake"]
  ESTOP["E-stop S1"] -- "cuts brake supply" --> BRK
  ESTOP -- "cuts coil supply" --> K1["Contactor K1"]
  ESP --> K1
  K1 --> DRV
  CHOP["Brake resistor switch"] --- DRV
```

## When the brakes are released

All of these must be true. If one fails, the spring closes the brakes.

| Condition | How it is checked | Brakes close after |
|---|---|---|
| e-stop not pressed | the e-stop cuts the brake supply itself | about 10 to 17 ms (coil only, simulated) |
| ESP32 program running | pulse, hardware timer | 45 ms + coil |
| R5F program running | pulse, hardware timer | 1.0 s + coil; before that the ESP32 ramps down |
| ESP32 asks for this brake | one output for each brake | coil |

Each brake has two transistors in series, and the other one can still close the brake.
This needs the ESP32's help in one case: if Q5 or Q6 fails closed, that brake opens whenever the permit is on. The ESP32 then sees
brake current where there should be none and stops its pulse, which opens Q1. It also tests all three transistors at every start.

## Design values

| | Value | Basis |
|---|---|---|
| Motors | 2 x ZD101AZ, 250 W, 24 V | motor label, one motor seen |
| Motor current, continuous / peak | 16.3 A / 24 A each | seller's 14.8 A and test sheet's 21.9 A, plus 10 % |
| Driver | 2 x 30 A, 2 x 50 A for 10 s | seller's page |
| Brake coil | sized for 2 A each | **assumed**, not measured |
| Brake resistor switch | on 30.2 V (29.9 to 30.4), off 29.7 V (29.4 to 30.0) | calculated with part tolerances |
| Brake resistor | 2.35 R: 12.8 A, 387 W while on | calculated |
| Energy of one stop | about 210 J at 6 km/h, 150 kg | calculated, mass assumed |
| 5 degree descent | about 210 W for as long as it lasts | calculated, no friction |

## Open points

1. **Brake coils:** measure both. Above 2 A, the parts must change.
2. **Driver manual:** RS232 protocol, EN1/EN2 level, DC_IN and OUT. JP2 stays open until then. The seller's page names
   the model LKDS24502, not LKDS48502: confirm.
3. **Driver timeout:** the owner reports that the motors stop when RS232 goes silent. Measure how long it takes (test 4.3).
4. **PS1 (5 V converter for the AI-64) is rated to 30 V.** While the contactor is closed, the bus can reach 30.4 V before the
   resistor switches on. Use a converter rated 36 V or more.
5. **Sudden stop:** a pressed e-stop or a crashed ESP32 closes the brakes without a ramp, which can throw the rider forward.
   A qualified engineer must decide how fast the chair may stop.
6. **Long descent with a full battery:** the resistor cannot take it. Charge to 28.0 V at most, as chariot-device already says.
7. **No wheel sensors:** the command sets motor voltage, not speed. The driver has encoder inputs if sensors are added.
8. **Contactor inrush:** the driver's input capacitance is unknown. K1 has no pre-charge, as in chariot-device.
9. **Shared parts in the permit logic:** U5 and U6 serve both brakes. If U6 fails in the worst way, both brakes could open. The e-stop
   still closes them. Whether that is enough is part of the engineer's review.
10. **No circuit board layout yet.** r1 is for a hand-wired board. Lay out a PCB after points 1 and 2.

## What was checked

| Check | Result |
|---|---|
| KiCad's netlist against the intended one, pin by pin (`tools/check.py`) | 85 nets, 362 pins, identical |
| Brake switch-off simulated with three assumed coils | 10 to 17 ms to 0.1 A; transistors see about 58 V of their 100 V |
| Resistor switch limits with worst-case tolerances | stays off at 29.2 V, a full battery |
| KiCad electrical rules check | **not run**: the KiCad 7 command line has none. Run it in the schematic editor |

## Changes needed in chariot-device

That repository still describes two BTS7960 boards driven by the R5F. If this ECU is adopted:

- remove M1, M2, the driver links J2/J3 and the brake switches from the cape;
- keep DRV_ARM on P8_14, and keep the cape's own e-stop sense;
- the two brake outputs P8_09 and P8_10 become free. Proposed for CAN: TX P8_10, RX P8_09. Check this in Zephyr first;
- the voltage limits for the BTS7960 (stop above 27.4 V) no longer apply to the motor driver.

## Rebuild

`cd tools && python3 draw.py && python3 check.py && python3 bom.py` (needs KiCad with its symbol libraries).
Change `tools/design.py` and `tools/sheets.py`, not the KiCad files: they are overwritten.
