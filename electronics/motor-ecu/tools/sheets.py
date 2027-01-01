"""Placement and wiring of each sheet. Units: 2.54 mm, y down."""

def build(S):
    out = []
    # ------------------------------------------------------------------ 1
    s = S("1-controller", "supply and ESP32-S3"); out.append(s)
    s.text(5, 6, "Supply: 24 V always-on branch, own 1 A fuse F9 at the bus bar", 1.8, True)
    s.part("J1", 8, 9, mir="y", rt=(0, -1.6), vt=(0, 2.8), just="")
    s.part("D1", 13, 9, rot=180); s.w("J1.1", "D1.2")
    s.part("D2", 16, 11.5, rot=270); s.part("C1", 20.5, 11.5); s.part("U1", 29, 9, rt=(0, -2.3), vt=(0, -1.6), just="")
    s.w("D1.1", "U1.1"); s.w("D2.1", (16, 9)); s.w("C1.1", (20.5, 9))
    s.pwr("J1.2", "GND", 2, "d") if False else None
    s.w("J1.2", (11, 10), (11, 12)); s.pwr((11, 12), "GND")
    for a in ("D2.2", "C1.2", "U1.2"): s.pwr(a, "GND")
    s.lab((25, 9), "VBAT_P", 0.5, "d")
    s.part("C2", 34, 11.5); s.w("U1.3", (34, 9), "C2.1"); s.pwr("C2.2", "GND"); s.pwr((34, 9), "+5V", 1, "u")
    s.part("D3", 39, 9, rot=180); s.w((34, 9), "D3.2"); s.lab("D3.1", "VDEV", 1)
    s.text(36, 13, "D3: a USB cable cannot", 1.1); s.text(36, 13.8, "feed the 5 V rail", 1.1)
    # ESP32
    s.part("U2", 72, 24, rt=(0, -13.2), vt=(0, -12.5), just="")
    nets = {"4": "CAN_RX", "5": "CAN_TX", "6": "BRAKE_L", "7": "BRAKE_R", "8": "ALIVE", "9": "ESTOP_OK", "10": "RS_TX", "11": "RS_RX",
            "12": "I_BRK_R", "15": "VMOT_ADC", "16": "BSW_ADC", "17": "K1_EN", "18": "LED", "19": "PERMIT_MON", "20": "CHOP_MON", "21": "VDEV",
            "J3_4": "VBAT_ADC", "J3_5": "I_BRK_L", "J3_18": "DRV_ARM"}
    for n, net in nets.items(): s.lab("U2." + n, net, 1.5)
    s.w("U2.1", (None, None) if False else (60, s.at("U2.1")[1]), (60, 11)); s.pwr((60, 11), "+3V3")
    s.part("C3", 56, 15); s.w((60, s.at("U2.1")[1]), (56, s.at("U2.1")[1]), "C3.1"); s.pwr("C3.2", "GND")
    s.w("U2.22", (60, s.at("U2.22")[1]), (60, 37)); s.pwr((60, 37), "GND")
    s.nc("U2.2", "U2.3", "U2.13", "U2.14", *[f"U2.J3_{i}" for i in range(1, 23) if i not in (4, 5, 18)])
    s.text(84, 33, "Do not use: IO0, 3, 45, 46 (boot straps),", 1.1); s.text(84, 33.9, "IO35-37 (memory on R8 boards), IO19-20 (USB)", 1.1)
    # LED
    s.part("R1", 52, 42, rot=90); s.part("LED1", 57, 42, rot=180); s.w("R1.2", "LED1.2"); s.lab("R1.1", "LED", 1); s.w("LED1.1", (60, 42), (60, 43)); s.pwr((60, 43), "GND")
    # dividers
    s.text(5, 21, "Voltage sensing: 1/16, so 29.2 V reads 1.83 V", 1.8, True)
    for i, (net, adc, rt, rb, c, dd) in enumerate([("VBAT_P", "VBAT_ADC", "R2", "R3", "C4", "D4"), ("VMOT", "VMOT_ADC", "R4", "R5", "C5", "D5"), ("VBRK_SW", "BSW_ADC", "R6", "R7", "C6", "D6")]):
        x = 7 + i*16
        s.part(rt, x, 27); s.lab(rt+".1", net, 1, "u") if False else s.lab((x, 25.5), net, 0, "r") if False else None
        s.w(rt+".1", (x, 24.5)); s.lab((x, 24.5), net, 1, "r")
        s.part(rb, x, 33); s.w(rt+".2", rb+".1"); s.part(c, x+4, 33); s.w((x, 30), (x+4, 30), c+".1")
        s.pwr(rb+".2", "GND"); s.pwr(c+".2", "GND")
        s.part(dd, x+6, 28, rot=270, rt=(0.9, -0.45), vt=(0.9, 0.45)); s.w(dd+".2", (x+6, 30), (x+4, 30)); s.pwr(dd+".1", "+3V3")
        s.lab((x+6, 30), adc, 1, "r")
    s.part("D7", 51, 34, rot=270); s.lab("D7.1", "BSW_ADC", 0.5, "u"); s.pwr("D7.2", "GND")
    # ------------------------------------------------------------------ 2
    s = S("2-links", "CAN to the AI-64, RS232 to the motor driver"); out.append(s)
    s.text(5, 6, "CAN 500 kbit/s and the R5F pulse", 1.8, True)
    s.part("U3", 24, 15, rt=(-5.5, 3.8), vt=(1, 3.8))
    s.w("U3.3", (24, 10)); s.pwr((24, 10), "+3V3"); s.w((24, 11), (30, 11)); s.part("C7", 30, 12.5) if False else None
    s.part("C7", 32, 12.5); s.w((30, 11), "C7.1"); s.pwr("C7.2", "GND")
    s.pwr("U3.2", "GND"); s.nc("U3.5")
    s.w("U3.8", (18, 17), (18, 19)); s.pwr((18, 19), "GND")
    s.part("R8", 14, 11.5); s.pwr("R8.1", "+3V3"); s.w("U3.1", (14, 14), "R8.2"); s.lab((14, 14), "CAN_TX", 2, "l"); s.lab("U3.4", "CAN_RX", 8)
    s.part("JP1", 38, 18.5, rot=90, rt=(1.2, -.4), vt=(1.2, .4)) if False else None
    s.part("R9", 38, 16.5+.0); s.part("JP1", 38, 21, rot=270, rt=(1.0, -0.4), vt=(1.0, 0.4))
    s.w("U3.7", (34, 15), (38, 15), "R9.1"); s.w("R9.2", "JP1.1"); s.w("U3.6", (34, 16), (34, 25), (38, 25), "JP1.2")
    s.part("D8", 46, 20, rt=(2.2, -0.4), vt=(2.2, 0.4))
    a, b = s.at("D8.1"), s.at("D8.2"); g = s.at("D8.3")
    s.part("J3", 60, 17, rt=(0, -2.2), vt=(0, 3.2), just="")
    s.w((38, 15), (57, 15)) if False else None
    s.w((38, 15), (55, 15), (55, 16), "J3.1"); s.w((38, 25), (52, 25), (52, 17), "J3.2")
    up = min(a, b, key=lambda p: p[0]); ri = max(a, b, key=lambda p: p[0])
    s.w("D8.1", (a[0], 15 if a[1] < 20 else 25)) if a[0] != b[0] else None
    s.w("D8.2", (b[0], b[1]-1 if b[1] < 20 else b[1]+1), (50 if b[1] < 20 else b[0], b[1]-1 if b[1] < 20 else b[1]+1), (50 if b[1] < 20 else b[0], 25)) if a[0] != b[0] else None
    s.pwr("D8.3", "GND")
    s.w("J3.3", (56, 18), (56, 20)); s.pwr((56, 20), "GND")
    s.w("J3.4", (58, 19), (58, 29)) ; s.part("R10", 52, 29, rot=270); s.w((58, 29), "R10.2") if False else None
    s.w((58, 29), (53.5, 29))
    s.part("R11", 46, 31.5); s.part("C8", 42, 31.5); s.w((50.5, 29), (42, 29), "C8.1"); s.w("R11.1", (46, 29)); s.pwr("R11.2", "GND"); s.pwr("C8.2", "GND"); s.lab((42, 29), "DRV_ARM", 2, "l")
    s.text(66, 14, "To the AI-64 cape: twisted pair for CAN, 1 m or less for DRV_ARM.", 1.2)
    s.text(66, 15, "The AI-64 end needs its own SN65HVD230 and 120 R.", 1.2)
    s.text(66, 16, "Proposed pins: TX P8_10, RX P8_09 (check in Zephyr), DRV_ARM P8_14.", 1.2)
    s.text(5, 40, "RS232 to the motor driver", 1.8, True)
    s.part("U4", 36, 56, rt=(4, -12.3), vt=(4, -11.6)); s.w("U4.16", (36, 43)); s.pwr((36, 43), "+3V3"); s.pwr("U4.15", "GND")
    s.part("C13", 30, 42); s.w((36, 44), (34, 44), (34, 40.5), "C13.1"); s.pwr("C13.2", "GND")
    s.part("C9", 24, 48.5); s.w("U4.1", (24, 47), "C9.1"); s.w("U4.3", (24, 50), "C9.2")
    s.part("C10", 48, 48.5); s.w("U4.4", (48, 47), "C10.1"); s.w("U4.5", (48, 50), "C10.2")
    s.w("U4.2", (50, 52)); s.part("C11", 51.5, 52, rot=90, rt=(0, -1.9), vt=(0, -1.2), just=""); s.w((50, 52), "C11.1"); s.w("C11.2", (54, 52), (54, 56)); 
    s.w("U4.6", (50, 55)); s.part("C12", 51.5, 55, rot=90, rt=(0, 1.5), vt=(0, 2.2), just=""); s.w("C12.2", (54, 55)); s.pwr((54, 56), "GND")
    s.part("R12", 22, 54.5-0); s.pwr("R12.1", "+3V3"); s.w("U4.11", (26, 57), (22, 57), "R12.2"); s.lab((22, 57), "RS_TX", 3, "l"); s.lab("U4.12", "RS_RX", 9)
    s.w("U4.10", (26, 59), (26, 70)) ; s.pwr((26, 70), "GND"); s.w("U4.8", (46, 63), (46, 65)); s.pwr((46, 65), "GND"); s.nc("U4.7", "U4.9")
    s.part("J4", 68, 59, rt=(0, -3.2), vt=(0, 4.2), just="")
    s.w("U4.14", (62, 57), "J4.1"); s.w("U4.13", (60, 61), (60, 58), "J4.2")
    s.part("R13", 57, 65, rot=90); s.pwr("R13.1", "GND", 2, "l"); s.w("R13.2", (62, 65), (62, 59), "J4.3")
    s.lab((63, 60), "5V_DRV", 0, "l") if False else None
    s.w("J4.4", (64, 60), (64, 67)); s.lab((64, 67), "5V_DRV", 0.5, "d"); s.w("J4.5", (65, 61), (65, 67)); s.lab((65, 67), "EN1", 0.5, "d"); s.w("J4.6", (66, 62), (66, 67)) ; s.lab((66, 67), "EN2", 0.5, "d")
    for i, t in enumerate(["J4 to the driver's 2 x 10 plug (names from the seller's photo):", "1 to RX, 2 to TX, 3 to GND, 4 to +5V, 5 to EN1, 6 to EN2.",
                           "Check TX/RX direction before plugging in: the output idles at about -5 V.", "R13 burns open if the driver's heavy ground comes loose."]):
        s.text(72, 57 + i*1.1, t, 1.2)
    # ------------------------------------------------------------------ 3
    s = S("3-permit", "permit logic and e-stop sense"); out.append(s)
    s.text(5, 6, "Two pulse monitors: static high, static low or a broken wire all end the permit", 1.8, True)
    for u, y, r, c, dd, inp, clr, o, rn in ((1, 20, "R14", "C14", "D9", "DRV_ARM", "+5V", "Q_R5F", ("15", "14", "1", "2", "3", "13", "4")),
                                            (2, 46, "R15", "C15", "D10", "ALIVE", "ESTOP_OK", "Q_ESP", ("7", "6", "9", "10", "11", "5", "12"))):
        rc, cx, a, b, cl, qq, qn = rn
        s.part("U5", 36, y, unit=u, rt=(2.5, -4.4), vt=(2.5, -3.7))
        s.w(f"U5.{rc}", (26, y-2), (24, y-2)); s.part(c, 24, y-0.5-0) if False else None
        s.part(c, 27, y-0.5+0) if False else None
        s.part(r, 24, y-5.5); s.pwr(r+".1", "+5V"); s.w(r+".2", (24, y-2)); s.part(dd, 20, y-5.5, rot=270); s.pwr(dd+".1", "+5V"); s.w(dd+".2", (20, y-2), (24, y-2))
        s.part(c, 24, y-0.5); s.w(c+".2", (24, y+1), (28, y+1), (28, y-1), f"U5.{cx}")
        s.w(f"U5.{a}", (29, y+1), (29, y+3.5)); s.pwr((29, y+3.5), "GND")
        s.w(f"U5.{b}", (30, y+2), (30, y+6)) if False else s.w(f"U5.{b}", (30, y+2), (30, y+7), (24, y+7)); s.lab((24, y+7), inp, 3 if u == 1 else 7, "l")
        if clr == "+5V": s.w(f"U5.{cl}", (36, y+6), (41, y+6)); s.pwr((41, y+6), "+5V")
        else: s.w(f"U5.{cl}", (36, y+6)); s.lab((36, y+6), clr, 1, "r")
        s.nc(f"U5.{qn}"); s.lab(f"U5.{qq}", o, 1)
    s.part("R16", 20, 55.5-.0+.0); s.w("R16.1", (20, 53)); s.pwr("R16.2", "GND")
    s.text(8, 9.5, "470 k x 4.7 uF: 1.0 s", 1.2); s.text(8, 35.5, "100 k x 1 uF: 45 ms", 1.2)
    # supply units
    s.part("U5", 10, 68, unit=3, rt=(1.8, -.4), vt=(1.8, .4)); s.pwr("U5.16", "+5V"); s.pwr("U5.8", "GND"); s.part("C16", 21, 68); s.pwr("C16.1", "+5V"); s.pwr("C16.2", "GND")
    s.part("U6", 29, 68, unit=5, rt=(1.8, -.4), vt=(1.8, .4)); s.pwr("U6.14", "+5V"); s.pwr("U6.7", "GND"); s.part("C17", 40, 68); s.pwr("C17.1", "+5V"); s.pwr("C17.2", "GND")
    s.text(54, 9, "Permit and the three outputs", 1.8, True)
    for u, y, i1, i2, o, n1, n2, no, rpd in ((1, 15, "1", "2", "3", "Q_R5F", "Q_ESP", "PERMIT", None), (2, 24, "4", "5", "6", "PERMIT", "BRAKE_L", "GATE_L", "R17"),
                                         (3, 34, "9", "10", "8", "PERMIT", "BRAKE_R", "GATE_R", "R18"), (4, 44, "12", "13", "11", "K1_EN", "Q_ESP", "K1_LOGIC", "R19")):
        s.part("U6", 70, y + (2 if u > 1 else 0), unit=u, rt=(-1, -2.4), vt=(-1, 2.9), just="")
        for pn, nn in ((i1, n1), (i2, n2)):
            if rpd and nn in ("BRAKE_L", "BRAKE_R", "K1_EN"):
                py = s.at("U6."+pn)[1]; yy = py if nn != "K1_EN" else py
                s.w("U6."+pn, (62, yy)); s.lab((62 if nn != "K1_EN" else 58, yy), nn, 1, "l")
                s.part(rpd, 63.5, yy+1.5+ (0 if nn != "K1_EN" else 0)) if nn != "K1_EN" else s.part(rpd, 58, yy+3.5)
                if nn != "K1_EN": s.pwr(rpd+".2", "GND")
                else: s.w(rpd+".1", (58, yy), (62, yy)); s.pwr(rpd+".2", "GND")
            else: s.lab("U6."+pn, nn, 1)
        if u == 1: s.w("U6.3", (78, y)); s.lab((78, y), o if False else "PERMIT", 1, "r")
        else: s.lab("U6."+o, no, 1)
    s.part("R22", 76, 17.5); s.w("R22.1", (76, 15)); s.part("R23", 76, 21.5); s.w("R22.2", "R23.1"); s.pwr("R23.2", "GND"); s.lab((76, 19.5), "PERMIT_MON", 1, "r")
    s.text(54, 53, "E-stop sense", 1.8, True)
    s.part("U7", 76, 61, rt=(0, -2.9), vt=(0, 2.7), just="")
    s.part("R20", 64, 60, rot=90); s.w("R20.2", "U7.1"); s.lab("R20.1", "VBRK", 1)
    s.part("D11", 69, 62.5+.0, rot=270); s.w("D11.1", (69, 60)); s.w("D11.2", (69, 64), (73, 64), "U7.2"); s.w((69, 64), (69, 65)); s.pwr((69, 65), "GND")
    s.w("U7.4", (82, 60), (82, 59)); s.pwr((82, 59), "+3V3"); s.w("U7.3", (82, 62)); s.part("R21", 82, 63.5+.5) ; s.w((82, 62), "R21.1"); s.pwr("R21.2", "GND"); s.lab((82, 62), "ESTOP_OK", 2, "r")
    s.text(54, 54.4, "HIGH = e-stop closed. Pressed, fuse blown or wire broken = LOW (the cape's own ESTOP_SENSE is the other way round).", 1.1)
    # ------------------------------------------------------------------ 4
    s = S("4-brakes", "brake switches and current sense"); out.append(s)
    def high(s, x, y, rail, pg, rz, rgs, rgd, qn, rb, qp, ctrl, out_net, dclamp, longrail):
        s.part(qp, x+14, y+5, mir="x", rt=(1.9, -0.4), vt=(1.9, 0.4))
        s.w(f"{qp}.3", (x+15, y)); s.w((x, y), (x+15, y)); s.lab((x, y), rail, 1, "l")
        s.part(rz, x+5, y+2.5, rot=270); s.part(rgs, x+10, y+2.5)
        s.w(rz+".1", (x+5, y)); s.w(rgs+".1", (x+10, y)); s.w(f"{qp}.1", (x+5, y+5), rz+".2"); s.w(rgs+".2", (x+10, y+5))
        s.part(rgd, x+10, y+7.5); s.w((x+10, y+5), rgd+".1")
        s.part(qn, x+9, y+12); s.w(rgd+".2", f"{qn}.3"); s.pwr(f"{qn}.1", "GND")
        s.part(rb, x+4, y+12, rot=90); s.w(rb+".2", f"{qn}.2"); s.lab(rb+".1", ctrl, 1)
        s.w(f"{qp}.2", (x+15, y+9)); s.lab((x+15, y+9), out_net, 2, "r")
        if dclamp == "D13": s.part("D13", x+0, y+2.5, rot=270); s.w("D13.1", (x+0, y)); s.pwr("D13.2", "GND")
        else: s.part(dclamp, x+15, y+12.5, rot=270); s.w(dclamp+".1", (x+15, y+9)); s.pwr(dclamp+".2", "GND")
    s.text(5, 6, "Common switch for both brakes: closed by the permit logic only", 1.8, True)
    high(s, 12, 12, "VBRK", "PG1", "D12", "R24", "R25", "Q2", "R26", "Q1", "PERMIT", "VBRK_SW", "D13", True)
    for k, (x, br, net, dz, df, q, rg, rpd, rs, rf, cf, gate, op, pins) in enumerate((
        (50, "L", "BRK_L_N", "D16", "D17", "Q5", "R31", "R32", "R35", "R37", "C18", "GATE_L", 1, ("3", "2", "1")),
        (84, "R", "BRK_R_N", "D18", "D19", "Q6", "R33", "R34", "R36", "R40", "C19", "GATE_R", 2, ("5", "6", "7")))):
        s.text(x-5, 6, ("Left" if br == "L" else "Right") + " brake: ESP32 and permit", 1.8, True)
        s.w((x+4, 10), (x+6, 10)); s.lab((x+4, 10), "VBRK_SW", 1, "l")
        s.part(dz, x+6, 12.5, rot=90, rt=(0.9, -0.45), vt=(0.9, 0.45), just="right"); s.w((x+6, 10), dz+".2"); s.part(df, x+6, 16.5, rot=270); s.w(dz+".1", df+".1")
        s.w(df+".2", (x+6, 19), (x+14, 19)); s.lab((x+14, 19), net, 0, "r")
        s.part(q, x+9, 22); s.w(q+".2", (x+10, 19)); s.part(rg, x+4, 22, rot=90); s.w(rg+".2", q+".1"); s.lab(rg+".1", gate, 1)
        s.part(rpd, x+6.5, 24.5); s.w(rpd+".1", (x+6.5, 22)); s.pwr(rpd+".2", "GND")
        s.part(rs, x+10, 27.5); s.w(q+".3", rs+".1"); s.pwr(rs+".2", "GND"); s.lab((x+10, 25), "ISH_"+br, 2, "r")
        # amplifier
        y = 48; x0 = x-36 if br == "L" else x-22
        x0 = 12 if br == "L" else 62
        s.part(rf, x0+4, y-1, rot=90); s.lab(rf+".1", "ISH_"+br, 1)
        s.part("U8", x0+16, y, unit=op, rt=(1, -2.4), vt=(1, -1.7)) ; s.w(rf+".2", f"U8.{pins[0]}")
        s.part(cf, x0+9, y+1.5); s.w(cf+".1", (x0+9, y-1)); s.pwr(cf+".2", "GND")
        fb, gr = (("R39", "R38") if br == "L" else ("R42", "R41"))
        s.w(f"U8.{pins[1]}", (x0+12, y+1), (x0+12, y+5)); s.part(fb, x0+16, y+5, rot=90); s.w((x0+12, y+5), fb+".1"); s.w(fb+".2", (x0+20, y+5), (x0+20, y), f"U8.{pins[2]}")
        s.part(gr, x0+12, y+8); s.w((x0+12, y+5), gr+".1"); s.pwr(gr+".2", "GND"); s.lab((x0+20, y), "I_BRK_"+br, 1, "r")
    s.text(5, 42, "Brake current: 0.1 R x 11 = 1.1 V per ampere", 1.8, True)
    s.part("U8", 100, 50, unit=3, rt=(1, -.4), vt=(1, .4)); s.pwr("U8.8", "+3V3"); s.pwr("U8.4", "GND"); s.part("C20", 107, 50); s.pwr("C20.1", "+3V3"); s.pwr("C20.2", "GND")
    s.part("J2", 34, 66, rt=(0, -4.2), vt=(3.4, 0), just="") if False else s.part("J2", 30, 66, rt=(0, -4.3), vt=(0, 5.3), just="")
    for n, net in zip("1234567", ("VBRK", "VESTOP", "K1_COIL", "VBRK_SW", "BRK_L_N", "VBRK_SW", "BRK_R_N")): s.lab("J2."+n, net, 2)
    s.w("J2.8", (26, 70)); s.pwr((26, 70), "GND")
    for i, t in enumerate(["J2: 1 from F4 (3 A), 2 from S1, 3 to K1 coil +, 4 and 5 left brake, 6 and 7 right brake, 8 to XN.",
                           "The brake coils go to these pins only: never to the chassis or to XN.",
                           "D16-D19: the coil current ends in about 10 to 17 ms (simulated with assumed coils).",
                           "Part sizes cover 2 A per brake. Measure the coil resistance before building."]):
        s.text(38, 62 + i*1.4, t, 1.3)
    # ------------------------------------------------------------------ 5
    s = S("5-contactor-enable", "motor contactor and driver enable"); out.append(s)
    s.text(5, 6, "Contactor K1: opens if the ESP32 stops, asks for it, or the brake resistor is too hot", 1.8, True)
    high(s, 40, 14, "VESTOP", "PG3", "D14", "R28", "R29", "Q4", "R30", "Q3", "K1_ARM", "K1_COIL", "D15", True)
    s.part("J5", 18, 26, mir="y", rt=(0, -1.6), vt=(0, 2.3), just="") if False else s.part("J5", 20, 26, rt=(0, -1.6), vt=(0, 2.3), just="")
    s.lab("J5.1", "K1_LOGIC", 1); s.w("J5.2", (16, 27), (16, 31), (24, 31)); s.lab((24, 31), "K1_ARM", 1, "r"); s.part("R53", 16, 34) ; s.w((16, 31), "R53.1"); s.pwr("R53.2", "GND")
    s.text(5, 20.5, "J5: thermostat on the brake resistor, closed when cold.", 1.2); s.text(5, 21.6, "A broken wire opens K1.", 1.2)
    s.text(5, 43, "Driver enable: two dry contacts, open when there is no permit", 1.8, True)
    s.part("K2", 40, 54, rt=(6.3, -.4), vt=(6.3, .4)); s.w("K2.A1", (36, 48)); s.pwr((36, 48), "+5V")
    s.part("D20", 30, 54, rot=270); s.w("D20.1", (30, 49), (36, 49)); s.w("K2.A2", (36, 59), (30, 59), "D20.2")
    s.part("Q9", 35, 63); s.w("Q9.3", (36, 59)); s.pwr("Q9.1", "GND"); s.part("R43", 28, 63, rot=90); s.w("R43.2", "Q9.2"); s.lab("R43.1", "PERMIT", 1)
    s.w("K2.14", (41, 48)); s.lab((41, 48), "EN1", 1, "u"); s.w("K2.24", (45, 48)); s.lab((45, 48), "EN2", 1, "u"); s.nc("K2.12", "K2.22")
    s.w("K2.11", (40, 59), (54, 59)); s.w("K2.21", (44, 59))
    s.part("JP2", 60, 55, rt=(0, -2.2), vt=(0, -1.5), just=""); s.w((54, 59), (60, 59), "JP2.2"); s.lab("JP2.1", "5V_DRV", 1); s.w("JP2.3", (64, 55), (64, 56)); s.pwr((64, 56), "GND")
    for i, t in enumerate(["JP2 stays open until the driver's manual says whether EN1 and EN2 need +5 V or GND to run.", "If the driver runs with EN open, move the wires to the closed contacts (12 and 22)."]): s.text(70, 54+i*1.2, t, 1.2) if False else s.text(50, 62+i*1.3, t, 1.2)
    # ------------------------------------------------------------------ 6
    s = S("6-brake-chopper", "brake resistor switch on the motor bus"); out.append(s)
    s.text(5, 6, "Works without the ESP32: on at 30.2 V, off at 29.7 V (calculated)", 1.8, True)
    s.w((8, 12), (96, 12)); s.lab((8, 12), "VMOT", 0, "l") if False else None
    s.part("C21", 8, 15); s.part("C22", 14, 15); s.w("C21.1", (8, 12)); s.w("C22.1", (14, 12)); s.pwr("C21.2", "GND"); s.pwr("C22.2", "GND"); s.lab((20, 12), "VMOT", 1, "u")
    s.part("R44", 30, 20); s.w("R44.1", (30, 12)); s.part("R45", 30, 30); s.w("R44.2", "R45.1"); s.pwr("R45.2", "GND")
    s.part("C23", 26, 30); s.w("C23.1", (26, 26), (30, 26)); s.pwr("C23.2", "GND")
    s.part("U10", 44, 27, unit=1, rt=(1, -2.4), vt=(1, -1.7)); s.w((30, 26), "U10.3")
    s.part("R46", 44, 21, rot=90); s.w("R46.1", (39, 21), (39, 26)); s.w("R46.2", (50, 21), (50, 27), "U10.1")
    s.part("U9", 36, 35.5, rot=90, rt=(-1.5, 2.0) if False else (-3.3, -.4), vt=(-3.3, .4), just="")
    a = s.at("U9.1"); k = s.at("U9.3"); g = s.at("U9.2")
    s.pwr("U9.2", "GND", 1, "d")
    s.part("R47", k[0], 30.5); s.pwr("R47.1", "+5V"); s.w("R47.2", "U9.3"); s.w("U10.2", (40, 28), (40, 33), (k[0], 33)); s.w("U9.1", (a[0], a[1]), (a[0]-1 if a[0] < k[0] else a[0]+1, a[1]), (a[0]-1 if a[0] < k[0] else a[0]+1, 33), (k[0], 33)); s.lab((40, 33), "REF", 4, "r")
    s.part("C25", 42, 35.5); s.w("C25.1", (42, 33)); s.pwr("C25.2", "GND")
    s.part("R48", 53, 23); s.pwr("R48.1", "+5V"); s.w("R48.2", (53, 27), (50, 27)); s.lab((53, 27), "CHOP", 0.0, "r") if False else None
    s.part("U11", 64, 28, rt=(0, -3.8), vt=(0, -3.1), just=""); s.w((53, 27), "U11.2")
    s.w("U11.4", (59, 28), (59, 31)); s.w("U11.3", (59, 29)); s.pwr((59, 31), "GND")
    s.w("U11.6", (70, 27), (70, 24)); s.pwr((70, 24), "+5V"); s.nc("U11.5"); s.part("C26", 75, 25.5-.0); s.w((70, 24), "C26.1"); s.pwr("C26.2", "GND")
    s.w("U11.7", (70, 28), (70, 31)); s.part("R49", 76, 31, rot=90); s.w((70, 31), "R49.1")
    s.part("Q7", 84, 31); s.w("R49.2", "Q7.1"); s.part("R50", 80, 33.5); s.w("R50.1", (80, 31)); s.pwr("R50.2", "GND"); s.pwr("Q7.3", "GND")
    s.part("D21", 85, 17, rot=270); s.w("D21.1", (85, 12)); s.w("D21.2", "Q7.2"); s.lab((85, 24), "CHOP_R", 3, "r")
    s.part("J6", 103, 14, rt=(0, -2.2), vt=(0, 3.3), just=""); s.w((96, 12), (98, 12), (98, 13), "J6.1"); s.w("J6.2", (97, 14)); s.lab((97, 14), "CHOP_R", 0, "l"); s.w("J6.3", (99, 15), (99, 18)); s.w("J6.4", (99, 16)); s.pwr((99, 18), "GND")
    s.part("R51", 53, 31); s.w("R51.1", (53, 27)); s.part("R52", 53, 36); s.w("R51.2", "R52.1"); s.pwr("R52.2", "GND"); s.lab((53, 33.5), "CHOP_MON", 1, "r")
    s.part("U10", 12, 46, unit=2, rt=(1, -2.4), vt=(1, -1.7)); s.w("U10.5", (7, 45), (7, 49)); s.pwr((7, 49), "GND"); s.lab("U10.6", "REF", 1, "d") if False else s.w("U10.6", (9, 50)); s.lab((9, 50), "REF", 1, "r"); s.nc("U10.7")
    s.part("U10", 25, 46, unit=3, rt=(1, -.4), vt=(1, .4)); s.pwr("U10.8", "+5V"); s.pwr("U10.4", "GND"); s.part("C24", 33, 46); s.pwr("C24.1", "+5V"); s.pwr("C24.2", "GND")
    for i, t in enumerate(["J6: 1 from XM through fuse F10 (15 A), 2 to the brake resistor, 3 and 4 to XN with 2.5 mm2.",
                           "Brake resistor: 2 x 4.7 R 100 W in parallel (2.35 R) on a metal plate, from VMOT to J6.2. 12.8 A and 387 W while on.",
                           "It takes stopping energy and short descents. It cannot hold a long descent with a full battery.",
                           "If Q7 fails closed, the thermostat opens K1."]): s.text(8, 58+i*1.5, t, 1.4)
    return out
