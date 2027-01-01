# Parts to design or print

Revision 1 · 2027-01-01. **This list may be incomplete.** It was made from documents, not from the chair. Only the camera holders have CAD here, as drafts.

| Part | Quantity | Must hold or allow | Known | Open |
|---|---:|---|---|---|
| Camera holder, front left and right. **Draft r1:** [left](parts/camera-holder-front-left/README.md), [right](parts/camera-holder-front-right/README.md) | 2, mirrored | camera; camera node beside it; opening for the microphone; the IMU rigid with the camera; two cables with strain relief | on the front of the armrest loops; yaw ±25°, pitch −15° | r1 looks level, not −15°; r1 has no room for the node; lens offset to be measured |
| Camera holder, rear left and right. **Draft r1, on hold:** [left](parts/camera-holder-rear-left/README.md), [right](parts/camera-holder-rear-right/README.md) | 2, mirrored | the same | on the back tubes just below the push bar's foam; yaw ±140°, pitch −15° | r1 needs holes in the chair, so it is on hold; r1 looks level, not −15°; no room for the node; the backrest moves a little, so the camera moves too |
| Camera pod, in all four holders. **Draft r1:** [pod](parts/camera-pod/README.md) | 4, all the same | camera with its lens on; rain off the camera; air; cable tied | 50 mm aluminium tube with a printed carrier; camera only, no node | fit, heat and rain not tested |
| Housing for a camera node | 4, or part of the holder | ESP32-C3, 12 V to 5 V converter, IMU, microphone, lamp switches | the microphone needs a free path for sound, the node needs 12 V and SPI sockets that cannot be swapped | no board is designed |
| Enclosure for BeagleBone and cape | 1 | board, cape, 5 V fan and its air, cable exits, access to the serial console and sockets | the design puts the cape near the chair's middle and the IMUs rigid on it | size, mounting place, heat in a closed box |
| Enclosure or plate for power parts | 1 | fuses, switch, converters, contactor, drivers | separate from the logic board | depends on the motor driver and the protection design |
| Lamp holder, front left and right | 2 | one 12 V LED strip each: blinker | no front light | strip size, place, cover |
| Lamp holder, rear left and right | 2 | 12 V LED strips: blinker, tail and stop, reversing light | each rear node switches its own side | strip size, place, cover |
| Joystick knob with push button | 1 | one button on top of the stick, usable with the thumb | one button only (owner, 2026-12-31) | button, cable path, shape for a weak hand |
| Joystick base with end stops | 1 | two bar load cells on one bolt, 60° apart; stops on both axes | stops are mandatory: a hand can overload a 2 kg cell. Three-dimensional load cells come later | gap of the stops, printed or metal, mounting on the armrest |
| Joystick housing | 1 | ESP32-C3, two load-cell converters, connector | | size |
| Cable clips and guides | to count | folding the chair without pinching a cable | | routes |
| Holder for the phone | 1 | the passenger's phone as display | the phone is the display (owner) | place, phone size; no source asks for a printed holder yet |
| Holder for the GPS antenna | 1 | free view of the sky, away from USB 3 and motors | | place |
| Sound outlet for horn and chime | 1 | | on the chair controller (owner) | device not chosen |

## Before the first camera holder

- Measure the outer diameter of the armrest loop and of the back tube.
- Measure camera module, lens and connector.
- Keep the folding path free.
- Keep the whole holder inside the side limit of 0.45 m from the chair's middle
  ([chariot-device, safety limits](https://github.com/chariot-ai-dev/chariot-device/blob/main/geometry/safety-limits.yaml)). The mount points are at 0.290 m in front and 0.210 m behind.
- After printing, measure tube to lens centre in three directions and enter it in chariot-device.

Sources: [chair geometry](https://github.com/chariot-ai-dev/chariot-device/blob/main/geometry/CHAIR-GEOMETRY.md),
[electrical design](https://github.com/chariot-ai-dev/chariot-device/blob/main/docs/DESIGN.md) sections 6 and 10, [CONFIGURATION.md](CONFIGURATION.md).
