# Test plan

In this order. Stop at the first result that is wrong. Stages 1 to 4: **wheels off the ground, chair on blocks, nobody on it.**
From stage 3 on, a second person holds the e-stop.

| Nr | Test | Pass |
|---|---|---|
| 0.1 | Brake disconnected: measure each coil, and coil to motor case | 12 ohm or more at 24 V; open to the case |
| 0.2 | Seller's manual read: RS232, EN1/EN2, DC_IN, OUT | written into WIRING.md, JP2 set |
| 1.1 | Board alone, lab supply 24 V, 0.3 A limit on J1, U2 unplugged | +5 V = 4.9 to 5.1 V |
| 1.2 | U2 plugged in | +3.3 V present, LED works |
| 1.3 | Scope: stop each pulse, high and low | Q_ESP falls after 35 to 60 ms, Q_R5F after 0.7 to 1.3 s |
| 1.4 | J4.1 without the driver | about -5 V at rest |
| 2.1 | 24 V lamps or 47 ohm 25 W resistors instead of brakes | light only when all four conditions are true |
| 2.2 | Pull one wire at a time: J3.4, J5, VBRK, GND, U2 out of its socket | lamps go off each time |
| 2.3 | Bridge Q1, then Q5, then Q6 | self-test finds each one |
| 2.4 | Chopper with a lab supply, 1 k instead of the resistor | on 29.9 to 30.4 V, off 29.4 to 30.0 V |
| 2.5 | Open the thermostat | K1 opens |
| 3.1 | Real brakes, motors disconnected | each brake clicks alone; current as measured in 0.1 |
| 3.2 | Scope on brake current, press the e-stop | below 0.1 A in less than 50 ms |
| 4.1 | Driver and motors, 20 %, 30 A fuse, clamp meter | both turn the right way; current under 5 A |
| 4.2 | Pull CAN while turning | ramp to 0, then brakes, within 1 s |
| 4.3 | **Pull RS232 while turning, measure the time** | motors stop. If slower than 0.5 s, shorten it in the driver or use EN1/EN2 |
| 4.4 | Reset the ESP32 while turning | brakes close, K1 opens |
| 4.5 | Halt the R5F while turning | ramp to 0, then brakes |
| 4.6 | E-stop while turning | K1 open, brakes closed, no restart when released |
| 4.7 | Fast stop from full speed, battery at 28 V | motor bus stays under 31.5 V; resistor housing under 90 C |
| 5.1 | On the floor, ballast on the seat, walking pace, flat | stopping distance and jerk recorded for each kind of stop |
| 5.2 | 30 minutes, with a slope | driver, Q7 and motors: temperatures recorded |
| 6 | **Review of stop, brake and e-stop by a qualified engineer** | signed, before any person rides |
