"""Motor ECU r1: parts and the intended netlist. This file is the reference;
draw.py draws the sheets, check.py compares KiCad's netlist with NETS pin by pin."""

# ref: (KiCad symbol, value shown, full description / example part, status)
P = {}
def p(refs, sym, val, desc, status="buy"):
    for r in refs.split():
        P[r] = (sym, val, desc, status)

# supply and controller
p("J1", "Connector_Generic:Conn_01x02", "24 V LOGIC", "Screw terminal 2-way 5.08 mm")
p("D1", "Device:D_Schottky", "SB1100", "Schottky 1 A 100 V, reverse polarity (SB1100)")
p("D2", "Device:D_Zener", "P6KE39A", "TVS 600 W unidirectional, 33.3 V stand-off (P6KE39A)")
p("C1", "Device:C_Polarized", "47u 63V", "Electrolytic 47 uF 63 V")
p("U1", "Regulator_Switching:R-78HB5.0-0.5", "R-78HB5.0-0.5", "Switching regulator 9-72 V in, 5 V 0.5 A out (RECOM R-78HB5.0-0.5)")
p("C2", "Device:C_Polarized", "470u 16V", "Electrolytic 470 uF 16 V")
p("D3", "Device:D_Schottky", "1N5819", "Schottky 1 A 40 V: keeps USB power off the 5 V rail")
p("U2", "ecu:ESP32-S3-DevKitC-1", "ESP32-S3-DevKitC-1", "ESP32-S3-DevKitC-1 (N8R2, N16R8 or similar), on 2 x 22 sockets")
p("C3", "Device:C", "10u 16V", "Ceramic 10 uF 16 V X7R")
p("R1", "Device:R", "1k", "Resistor 1 k 1/4 W")
p("LED1", "Device:LED", "green", "LED 3 mm green")
# supply voltages
for a, r in (("VBAT", "R2 R3 C4"), ("VMOT", "R4 R5 C5"), ("BSW", "R6 R7 C6")):
    rt, rb, c = r.split()
    p(rt, "Device:R", "150k 1%", "Resistor 150 k 1 % 1/4 W")
    p(rb, "Device:R", "10k 1%", "Resistor 10 k 1 % 1/4 W")
    p(c, "Device:C", "100n", "Ceramic 100 nF 50 V X7R")
p("D4 D5 D6", "Device:D_Schottky", "BAT85", "Schottky signal diode, clamp to 3.3 V (BAT85)")
p("D7", "Device:D_Schottky", "BAT85", "Schottky signal diode, clamp to GND (BAT85)")
# CAN
p("U3", "Interface_CAN_LIN:SN65HVD230", "SN65HVD230", "CAN transceiver 3.3 V (SN65HVD230, SO-8 on adapter, or breakout: remove the breakout's own 120 R)")
p("C7", "Device:C", "100n", "Ceramic 100 nF 50 V X7R")
p("R8", "Device:R", "10k", "Resistor 10 k 1/4 W")
p("R9", "Device:R", "120R", "Resistor 120 R 1/4 W")
p("JP1", "Jumper:Jumper_2_Open", "TERM", "2-pin header + jumper: closed = 120 R on")
p("D8", "Power_Protection:NUP2105L", "NUP2105L", "CAN bus TVS (NUP2105L, SOT-23 on adapter)")
p("J3", "Connector_Generic:Conn_01x04", "TO AI-64", "JST-XH 4-pin header B4B-XH-A + housing")
p("R10", "Device:R", "1k", "Resistor 1 k 1/4 W")
p("R11", "Device:R", "10k", "Resistor 10 k 1/4 W")
p("C8", "Device:C", "1n", "Ceramic 1 nF 50 V")
# RS232
p("U4", "Interface_UART:MAX3232", "MAX3232", "RS232 transceiver 3.3 V (MAX3232EPE+, DIP-16)")
p("C9 C10 C11 C12 C13", "Device:C", "100n", "Ceramic 100 nF 50 V X7R")
p("R12", "Device:R", "10k", "Resistor 10 k 1/4 W")
p("J4", "Connector_Generic:Conn_01x06", "TO DRIVER", "JST-XH 6-pin header B6B-XH-A + housing")
p("R13", "Device:R", "10R fusible", "Resistor 10 R 1/2 W flameproof, fusible")
# permit logic
p("U5", "74xx:74HC123", "CD74HCT123E", "Dual retriggerable monostable, TTL inputs, DIP-16 (CD74HCT123E)")
p("R14", "Device:R", "470k", "Resistor 470 k 1 % 1/4 W")
p("C14", "Device:C", "4u7 film", "Film capacitor 4.7 uF 50 V, 5 mm (WIMA MKS2)")
p("R15", "Device:R", "100k", "Resistor 100 k 1 % 1/4 W")
p("C15", "Device:C", "1u film", "Film capacitor 1 uF 50 V, 5 mm (WIMA MKS2)")
p("D9 D10", "Device:D_Schottky", "BAT85", "Schottky signal diode (BAT85), empties the timing capacitor at power-off")
p("R16", "Device:R", "10k", "Resistor 10 k 1/4 W")
p("U6", "74xx:74LS08", "SN74HCT08N", "Quad AND gate, TTL inputs, DIP-14 (SN74HCT08N)")
p("R17 R18 R19", "Device:R", "10k", "Resistor 10 k 1/4 W")
p("C16 C17", "Device:C", "100n", "Ceramic 100 nF 50 V X7R")
p("U7", "Isolator:PC817", "PC817", "Optocoupler, CTR 50 % or more, DIP-4 (PC817)")
p("R20", "Device:R", "10k 0.5W", "Resistor 10 k 1/2 W")
p("D11", "Device:D", "1N4148", "Signal diode 1N4148")
p("R21", "Device:R", "10k", "Resistor 10 k 1/4 W")
p("R22", "Device:R", "10k", "Resistor 10 k 1/4 W")
p("R23", "Device:R", "15k", "Resistor 15 k 1/4 W")
p("R53", "Device:R", "10k", "Resistor 10 k 1/4 W")
# brakes
p("J2", "Connector_Generic:Conn_01x08", "BRAKES + K1", "Screw terminal 8-way 5.08 mm, 10 A")
p("Q1 Q3", "Device:Q_PMOS_GDS", "IRF9540N", "P-MOSFET -100 V TO-220 (IRF9540N)", "have")
p("Q2 Q4 Q9", "Device:Q_NPN_EBC", "2N3904", "NPN transistor TO-92 (2N3904)", "have")
p("R24 R28", "Device:R", "10k", "Resistor 10 k 1/4 W")
p("R25 R29", "Device:R", "10k", "Resistor 10 k 1/4 W")
p("R26 R30", "Device:R", "10k", "Resistor 10 k 1/4 W")
p("D12 D14", "Device:D_Zener", "1N4744A", "Zener 15 V 1 W (1N4744A)")
p("D13 D15", "Device:D", "UF4007", "Ultrafast diode 1 A 1000 V (UF4007)")
p("Q5 Q6", "Device:Q_NMOS_GDS", "IRL540N", "N-MOSFET 100 V logic level TO-220 (IRL540N)")
p("D16 D18", "Device:D_Zener", "P6KE24A", "TVS 600 W unidirectional 24 V (P6KE24A)")
p("D17 D19", "Device:D", "UF4007", "Ultrafast diode 1 A 1000 V (UF4007)")
p("R31 R33", "Device:R", "100R", "Resistor 100 R 1/4 W")
p("R32 R34", "Device:R", "10k", "Resistor 10 k 1/4 W")
p("R35 R36", "Device:R", "0R1 1W", "Resistor 0.1 R 1 % 1 W")
p("U8", "Amplifier_Operational:MCP6002-xP", "MCP6002", "Dual rail-to-rail op-amp DIP-8 (MCP6002-I/P)")
p("R37 R40", "Device:R", "1k", "Resistor 1 k 1/4 W")
p("C18 C19", "Device:C", "100n", "Ceramic 100 nF 50 V X7R")
p("R38 R41", "Device:R", "10k 1%", "Resistor 10 k 1 % 1/4 W")
p("R39 R42", "Device:R", "100k 1%", "Resistor 100 k 1 % 1/4 W")
p("C20", "Device:C", "100n", "Ceramic 100 nF 50 V X7R")
# enable relay, contactor
p("K2", "Relay:Relay_DPDT", "TQ2-5V", "Signal relay DPDT, 5 V coil (Panasonic TQ2-5V)")
p("D20", "Device:D", "1N4148", "Signal diode 1N4148")
p("R43", "Device:R", "4k7", "Resistor 4.7 k 1/4 W")
p("JP2", "Jumper:Jumper_3_Open", "EN LEVEL", "3-pin header + jumper: sets what EN1/EN2 are switched to")
p("J5", "Connector_Generic:Conn_01x02", "THERMOSTAT", "JST-XH 2-pin header + bimetal switch KSD301 90 C, normally closed, on the brake resistor")
# brake chopper
p("J6", "Connector_Generic:Conn_01x04", "MOTOR BUS", "Screw terminal 4-way 7.62 mm, 30 A")
p("C21", "Device:C_Polarized", "470u 63V", "Electrolytic 470 uF 63 V low-ESR")
p("C22", "Device:C", "1u 100V", "Film capacitor 1 uF 100 V")
p("R44", "Device:R", "100k 0.1%", "Resistor 100 k 0.1 %")
p("R45", "Device:R", "9k09 0.1%", "Resistor 9.09 k 0.1 %")
p("R46", "Device:R", "1M 1%", "Resistor 1 M 1 %")
p("C23", "Device:C", "1n", "Ceramic 1 nF 50 V")
p("R47", "Device:R", "1k", "Resistor 1 k 1/4 W")
p("U9", "Reference_Voltage:TL431LP", "TL431B", "Voltage reference 2.495 V 0.5 % TO-92 (TL431BCLP)")
p("U10", "Comparator:LM393", "LM393", "Dual comparator DIP-8 (LM393N)")
p("R48", "Device:R", "4k7", "Resistor 4.7 k 1/4 W")
p("C24 C25", "Device:C", "100n", "Ceramic 100 nF 50 V X7R")
p("U11", "ecu:TC4427", "TC4427ACPA", "Dual gate driver, non-inverting, DIP-8 (TC4427ACPA)")
p("C26", "Device:C", "1u 25V", "Ceramic 1 uF 25 V X7R")
p("R49", "Device:R", "10R", "Resistor 10 R 1/4 W")
p("R50", "Device:R", "10k", "Resistor 10 k 1/4 W")
p("Q7", "Device:Q_NMOS_GDS", "IRLB4030", "N-MOSFET 100 V 4.3 mOhm logic level TO-220 (IRLB4030PbF) on a small heatsink")
p("D21", "Device:D_Schottky", "MBR20100CT", "Schottky 20 A 100 V TO-220 (MBR20100CT, both anodes joined)")
p("R51", "Device:R", "10k", "Resistor 10 k 1/4 W")
p("R52", "Device:R", "15k", "Resistor 15 k 1/4 W")

# intended netlist, written from the circuit description, not from the drawing
NETS = {
"VBAT_IN": "J1.1 D1.2",
"VBAT_P": "D1.1 D2.1 C1.1 U1.1 R2.1",
"+5V": "U1.3 C2.1 D3.2 U5.16 U6.14 C16.1 C17.1 R14.1 R15.1 D9.1 D10.1 U5.3 K2.A1 D20.1 R47.1 U10.8 C24.1 R48.1 U11.6 C26.1",
"VDEV": "D3.1 U2.21",
"+3V3": "U2.1 C3.1 D4.1 D5.1 D6.1 U3.3 C7.1 R8.1 U4.16 C13.1 R12.1 U7.4 U8.8 C20.1",
"GND": "J1.2 D2.2 C1.2 U1.2 C2.2 U2.22 C3.2 LED1.1 R3.2 C4.2 R5.2 C5.2 R7.2 C6.2 D7.2 "
       "U3.2 U3.8 C7.2 D8.3 J3.3 R11.2 C8.2 U4.15 C13.2 C11.2 C12.2 R13.1 U4.8 U4.10 "
       "U5.1 U5.9 U5.8 U6.7 C16.2 C17.2 R16.2 R17.2 R18.2 R19.2 U7.2 D11.2 R21.2 R23.2 "
       "Q2.1 Q4.1 Q9.1 D13.2 R32.2 R34.2 R35.2 R36.2 R38.2 R41.2 C18.2 C19.2 U8.4 C20.2 JP2.3G "
       "J2.8 J6.3 J6.4 C21.2 C22.2 R45.2 C23.2 U9.2 U10.4 U10.5 C24.2 U11.3 U11.4 C26.2 R50.2 Q7.3 R52.2 C25.2",
"LED": "U2.18 R1.1", "LED_A": "R1.2 LED1.2",
"VBAT_ADC": "R2.2 R3.1 C4.1 D4.2 U2.J3_4",
"VMOT_ADC": "R4.2 R5.1 C5.1 D5.2 U2.15",
"BSW_ADC": "R6.2 R7.1 C6.1 D6.2 D7.1 U2.16",
"CAN_TX": "U2.5 U3.1 R8.2", "CAN_RX": "U2.4 U3.4",
"CANH": "U3.7 R9.1 D8.1 J3.1", "CANL": "U3.6 JP1.2 D8.2 J3.2", "CAN_T": "R9.2 JP1.1",
"DRV_ARM_IN": "J3.4 R10.1", "DRV_ARM": "R10.2 R11.1 C8.1 U5.2 U2.J3_18",
"RS_TX": "U2.10 U4.11 R12.2", "RS_RX": "U2.11 U4.12",
"C1P": "U4.1 C9.1", "C1N": "U4.3 C9.2", "C2P": "U4.4 C10.1", "C2N": "U4.5 C10.2",
"VSP": "U4.2 C11.1", "VSN": "U4.6 C12.1",
"RS232_TO_DRV": "U4.14 J4.1", "RS232_FROM_DRV": "U4.13 J4.2",
"GND_DRV": "R13.2 J4.3", "5V_DRV": "J4.4 JP2.1", "EN1": "J4.5 K2.14", "EN2": "J4.6 K2.24",
"EN_COM": "JP2.2 K2.11 K2.21",
"RC1": "U5.15 R14.2 C14.1 D9.2", "CX1": "U5.14 C14.2",
"RC2": "U5.7 R15.2 C15.1 D10.2", "CX2": "U5.6 C15.2",
"ALIVE": "U2.8 U5.10 R16.1",
"Q_R5F": "U5.13 U6.1", "Q_ESP": "U5.5 U6.2 U6.13",
"PERMIT": "U6.3 U6.4 U6.9 R22.1 R26.1 R43.1",
"PERMIT_MON": "R22.2 R23.1 U2.19",
"BRAKE_L": "U2.6 U6.5 R17.1", "BRAKE_R": "U2.7 U6.10 R18.1", "K1_EN": "U2.17 U6.12 R19.1",
"GATE_L": "U6.6 R31.1", "GATE_R": "U6.8 R33.1", "K1_LOGIC": "U6.11 J5.1", "K1_ARM": "J5.2 R30.1 R53.1",
"VBRK": "J2.1 R20.1 R24.1 D12.1 Q1.3 D13.1", "OPTO_A": "R20.2 U7.1 D11.1",
"ESTOP_OK": "U7.3 R21.1 U5.11 U2.9",
"PG1": "R24.2 D12.2 Q1.1 R25.1", "PC1": "R25.2 Q2.3", "PB1": "R26.2 Q2.2",
"VBRK_SW": "Q1.2 J2.4 J2.6 D16.2 D18.2 R6.1",
"BRK_L_N": "J2.5 D17.2 Q5.2", "BRK_R_N": "J2.7 D19.2 Q6.2",
"KL": "D16.1 D17.1", "KR": "D18.1 D19.1",
"GL": "R31.2 Q5.1 R32.1", "GR": "R33.2 Q6.1 R34.1",
"ISH_L": "Q5.3 R35.1 R37.1", "ISH_R": "Q6.3 R36.1 R40.1",
"OPL": "R37.2 C18.1 U8.3", "OPR": "R40.2 C19.1 U8.5",
"FBL": "U8.2 R38.1 R39.1", "FBR": "U8.6 R41.1 R42.1",
"I_BRK_L": "U8.1 R39.2 U2.J3_5", "I_BRK_R": "U8.7 R42.2 U2.12",
"VESTOP": "J2.2 R28.1 D14.1 Q3.3",
"PG3": "R28.2 D14.2 Q3.1 R29.1", "PC3": "R29.2 Q4.3", "PB3": "R30.2 Q4.2",
"K1_COIL": "Q3.2 J2.3 D15.1",
"RLY": "K2.A2 D20.2 Q9.3", "PB9": "R43.2 Q9.2",
"VMOT": "J6.1 C21.1 C22.1 R44.1 R4.1 D21.1",
"CHOP_R": "J6.2 Q7.2 D21.2",
"CMP_P": "R44.2 R45.1 R46.1 C23.1 U10.3",
"REF": "R47.2 U9.3 U9.1 C25.1 U10.2 U10.6",
"CHOP": "U10.1 R46.2 R48.2 U11.2 R51.1", "CHOP_MON": "R51.2 R52.1 U2.20",
"CGO": "U11.7 R49.1", "CG": "R49.2 R50.1 Q7.1",
}
NETS["GND"] = NETS["GND"].replace("JP2.3G", "JP2.3") + " D15.2 R53.2"
NETS = {k: sorted(v.split()) for k, v in NETS.items()}
_seen = {}
for n, m in NETS.items():
    for x in m:
        assert x not in _seen, (x, n, _seen[x]); _seen[x] = n
        assert x.split(".")[0] in P, x
OF = _seen
