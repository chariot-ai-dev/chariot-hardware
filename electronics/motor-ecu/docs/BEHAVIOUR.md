# What the ESP32 program must do

Firmware belongs in chariot-firmware. This is its specification. Values marked * are first proposals: set them in tests.

## States

| State | K1 | Motors | Brakes | Leaves when |
|---|---|---|---|---|
| START | open | 0 | closed | self-test passed: READY. Failed: FAULT |
| READY | closed | 0 | closed | arm request, e-stop closed, fresh CAN, command 0, no fault: RELEASE |
| RELEASE | closed | 0, then a small holding torque* | released | brake current is right and 150 ms* have passed: DRIVE |
| DRIVE | closed | follow the command, limited | released | command 0 and standing for 0.5 s*: HOLD. Lost CAN or fault: STOP |
| HOLD | closed | 0 after the brake has closed | closed | new command above 0: RELEASE |
| STOP | closed | ramp to 0 within 0.8 s | closed at 0 | done: READY, needs a new arm request. After a fault: FAULT |
| ESTOP | open | 0 | closed (no supply) | e-stop closed again: START, needs a new arm request |
| FAULT | open | 0 | closed, **alive pulse stopped** | a person clears it, then START |

- A new arm request means: the arm bit goes from 0 to 1 while the command is 0.
- The STOP ramp must end before the R5F timer does (1.0 s), because the hardware then closes the brakes anyway.
- "Standing" is a guess without wheel sensors: command 0 for a fixed time. The time must cover the slowest stop.

## Alive pulse

GPIO15 toggles from the control task, once per 1 ms cycle, and only if in that cycle the RS232 send worked, the CAN and limit checks ran,
and the state is valid. Never make it with PWM, RMT or a timer: those keep running after the program has crashed.

Use the task and interrupt watchdogs as well. Turn Wi-Fi and Bluetooth off.

## CAN, 500 kbit/s, 11-bit identifiers*

**0x101, R5F to ECU, every 10 ms**

| Byte | Content |
|---|---|
| 0-1 | left drive, signed, -1000 to 1000 (0.1 %) |
| 2-3 | right drive, the same |
| 4 | bit 0 arm, bit 1 clear fault |
| 5 | 0 |
| 6 | counter, +1 each message |
| 7 | CRC-8 (polynomial 0x1D) over the identifier and bytes 0-6 |

**0x181, ECU to R5F, every 20 ms**

| Byte | Content |
|---|---|
| 0 | state |
| 1 | bit 0/1 left/right brake released, 2 e-stop closed, 3 permit, 4 K1 requested, 5 resistor on |
| 2 | fault code |
| 3 | battery, 0.2 V steps |
| 4 | motor bus, 0.2 V steps |
| 5 | driver fault or current, when the protocol is known |
| 6 | counter |
| 7 | CRC-8, as above |

Low byte first. A wrong CRC, a counter that does not move, a drive value out of range, or 100 ms without a good message: STOP.

## Limits

| | Value |
|---|---|
| Drive at first tests | 20 %* |
| Ramp up / down | 0 to 100 % in 2.0 s* / 0.8 s* |
| Motor current limit in the driver | 24 A, if the manual allows it |
| Do not start to drive | battery above 28.5 V* or below 22 V* |
| Motor bus above 31.5 V for 50 ms | STOP, fault |
| Resistor on for more than 5 s* of any 20 s | STOP, fault |

## Self-test at every start, standing

Motors at 0. A test only passes if nothing moves.

| Step | Do | Expect |
|---|---|---|
| 1 | nothing on | both brake currents 0. Motor bus not at battery voltage, or K1 is welded (allow it time to discharge) |
| 2 | permit on, both brake outputs off | switched brake supply = brake supply; both currents 0. Otherwise Q5 or Q6 conducts |
| 3 | stop the alive pulse 100 ms, outputs off | switched brake supply 0. Otherwise Q1 conducts |
| 4 | permit on, one brake on for 50 ms, then the other, never both | only that brake's current rises to its stored value |

Step 4 releases one brake for a moment: the other wheel must hold the chair. On a slope the chair may turn. Run it only after a person
switches the chair on, not after each e-stop.

## Brake current while released

Scale 1.1 V per ampere, full scale about 2.8 A. Below 50 %* of the stored value: the coil or wire is broken, go to STOP.
Current above 0.1 A* while the brake should be closed: FAULT within 20 ms, and the alive pulse stops. This is the only thing that
closes a brake again if Q5 or Q6 has failed. The program cannot see a brake opened with its hand lever.
