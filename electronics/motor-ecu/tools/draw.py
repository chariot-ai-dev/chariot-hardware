"""Draws the motor ECU sheets as KiCad 7+ files from design.py (parts) and the placement below.
Coordinates are in units of 2.54 mm from the sheet's top left corner, y down."""
import pathlib, re, uuid
import design as d
G = 2.54
HERE = pathlib.Path(__file__).resolve().parent
KDIR = HERE.parent / "kicad"
LIBS = pathlib.Path("/usr/share/kicad/symbols")
NS = uuid.UUID("6f0a8c0e-5d1b-4c57-9a55-77c1d3a4e0ec")
PROJECT, REV, DATE = "motor-ecu", "1", "2027-01-02"
uid = lambda *k: str(uuid.uuid5(NS, "/".join(map(str, k))))
f = lambda x: f"{round(x, 3):g}"
q = lambda s: '"' + str(s).replace('"', "'") + '"'

def block(s, i):
    depth, inq = 0, False
    for j in range(i, len(s)):
        c = s[j]
        if c == '"' and s[j-1] != "\\": inq = not inq
        if inq: continue
        if c == "(": depth += 1
        if c == ")":
            depth -= 1
            if depth == 0: return s[i:j+1]

def box(name, w, h, left, right, power=()):
    """own rectangular symbol; left/right = [(number, name, y)]"""
    o = [f'(symbol "{name}" (pin_names (offset 0.5)) (in_bom yes) (on_board yes)',
         f'(property "Reference" "U" (at 0 {h/2+1.3} 0) (effects (font (size 1.27 1.27))))',
         f'(property "Value" "{name}" (at 0 {-h/2-1.3} 0) (effects (font (size 1.27 1.27))))',
         '(property "Footprint" "" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))',
         '(property "Datasheet" "" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))',
         f'(symbol "{name}_0_1" (rectangle (start {-w/2} {h/2}) (end {w/2} {-h/2}) (stroke (width 0.254) (type default)) (fill (type background))))',
         f'(symbol "{name}_1_1"']
    for side, lst in ((-1, left), (1, right)):
        for num, nm, y in lst:
            o.append(f'(pin passive line (at {side*(w/2+G)} {y*G} {0 if side < 0 else 180}) (length 2.54)'
                     f' (name "{nm}" (effects (font (size 1.27 1.27)))) (number "{num}" (effects (font (size 1.0 1.0)))))')
    return "\n".join(o) + "))"

J1 = "3V3 3V3 RST IO4 IO5 IO6 IO7 IO15 IO16 IO17 IO18 IO8 IO3 IO46 IO9 IO10 IO11 IO12 IO13 IO14 5V GND".split()
J3 = "GND TX RX IO1 IO2 IO42 IO41 IO40 IO39 IO38 IO37 IO36 IO35 IO0 IO45 IO48 IO47 IO21 IO20 IO19 GND GND".split()
OWN = {
 "ESP32-S3-DevKitC-1": box("ESP32-S3-DevKitC-1", 12*G, 23*G,
    [(str(i+1), n, 10.5-i+0.5) for i, n in enumerate(J1)], [(f"J3_{i+1}", n, 10.5-i+0.5) for i, n in enumerate(J3)]),
 "TC4427": box("TC4427", 6*G, 5*G, [("2", "INA", 1), ("4", "INB", 0), ("3", "GND", -1)],
    [("6", "VDD", 1), ("7", "OUTA", 0), ("5", "OUTB", -1)]),
}

class Sym:
    cache = {}
    def __new__(cls, lid):
        if lid in cls.cache: return cls.cache[lid]
        o = cls.cache[lid] = object.__new__(cls); o.load(lid); return o
    def load(self, lid):
        lib, name = lid.split(":")
        if lib == "ecu": b = OWN[name]
        else:
            s = (LIBS / f"{lib}.kicad_sym").read_text()
            b = block(s, s.index(f'(symbol "{name}"'))
            m = re.search(r'\(extends "([^"]+)"\)', b)
            if m:
                base = m.group(1)
                b = block(s, s.index(f'(symbol "{base}"')).replace(f'(symbol "{base}', f'(symbol "{name}')
        self.text = b.replace(f'(symbol "{name}"', f'(symbol "{lid}"', 1)
        self.pins = {}
        for m in re.finditer(r'\(symbol "[^"]+_(\d+)_(\d+)"', b):
            u, sub = int(m.group(1)), block(b, m.start())
            for pm in re.finditer(r'\(pin ', sub):
                pb = block(sub, pm.start())
                x, y, a = map(float, re.search(r'\(at ([-\d.]+) ([-\d.]+) (\d+)\)', pb).groups())
                num = re.search(r'\(number "([^"]*)"', pb).group(1)
                self.pins[num] = (u, x, y, int(a))

class Sheet:
    def __init__(s, name, title, w=297, h=210):
        s.name, s.title, s.o, s.pos, s.wires, s.libs = name, title, [], {}, [], {}
        s.pts, s.npwr = [], 0
        s.uuid = uid("sheet", name)
    def part(s, ref, x, y, rot=0, mir="", unit=1, rt=None, vt=None, just="left"):
        """rt/vt: text offset (dx, dy) of reference and value in grid units"""
        lid, val, desc, _ = d.P[ref]
        sy = Sym(lid); s.libs[lid] = sy
        for n, (u, px, py, a) in sy.pins.items():
            if u not in (0, unit): continue
            vx, vy = {0: (px, py), 90: (-py, px), 180: (-px, -py), 270: (py, -px)}[rot]
            dirx, diry = {0: (-1, 0), 180: (1, 0), 90: (0, -1), 270: (0, 1)}[a]
            dx, dy = {0: (dirx, diry), 90: (-diry, dirx), 180: (-dirx, -diry), 270: (diry, -dirx)}[rot]
            if mir == "x": vy, dy = -vy, -dy
            if mir == "y": vx, dx = -vx, -dx
            s.pos[f"{ref}.{n}"] = (x + vx/G, y - vy/G, dx, -dy)
            s.pts.append((x + vx/G, y - vy/G))
        small = lid.startswith("Device:") and ":Q_" not in lid
        vert = small and ((rot in (0, 180)) == (lid[7:] in ("R", "C", "C_Polarized", "Fuse")))
        if rt is None:
            if small: rt, vt = ((0.9, -0.45), (0.9, 0.45)) if vert else ((0, -1.75 if lid[7:8] != 'L' else -2.0), (0, -1.0 if lid[7:8] == 'R' else 1.6))
            elif ":Q_" in lid: rt, vt = (1.8, -0.4), (1.8, 0.4)
            else: rt, vt = (0, -3), (0, -2.3)
            just = "left" if vert or ":Q_" in lid else ""
        def prop(k, v, o, hide=False, ang=0):
            # the text turns with the symbol: counter it for 90/270
            a = 90 if rot in (90, 270) else 0
            j = just
            if j == "left" and ((rot in (180, 270)) != (mir == "y" and rot == 0)): j = "right" if rot in (180,) or mir == "y" else "left"
            js = f' (justify {j})' if j else ""
            return (f'(property {q(k)} {q(v)} (at {f((x+o[0])*G)} {f((y+o[1])*G)} {a})'
                    f' (effects (font (size 1.27 1.27)){js}{" hide" if hide else ""}))')
        m = f" (mirror {mir})" if mir else ""
        s.o.append(f'(symbol (lib_id {q(lid)}) (at {f(x*G)} {f(y*G)} {rot}){m} (unit {unit}) (in_bom yes) (on_board yes) (dnp no)'
                   f' (uuid {uid("s", ref, unit)})\n {prop("Reference", ref, rt)}\n {prop("Value", val, vt)}\n'
                   f' {prop("Footprint", "", (0,0), True)}\n {prop("Datasheet", "", (0,0), True)}\n {prop("Description", desc, (0,0), True)}\n'
                   + "".join(f' (pin {q(n)} (uuid {uid("p", ref, n)}))\n' for n in sy.pins)
                   + f' (instances (project {q(PROJECT)} (path {q("/"+uid("root")+"/"+s.uuid)} (reference {q(ref)}) (unit {unit})))))')
    def at(s, a):
        return s.pos[a][:2] if isinstance(a, str) else a
    def w(s, *pts):
        """wire through pins ("R1.1") or points (x, y); None in a tuple copies the coordinate of the point before/after"""
        P = []
        for a in pts:
            a = s.at(a) if isinstance(a, str) else a
            P.append(list(a))
        for i, a in enumerate(P):
            for k in (0, 1):
                if a[k] is None: a[k] = P[i-1][k] if i and P[i-1][k] is not None else P[i+1][k]
        for a, b in zip(P, P[1:]):
            assert abs(a[0]-b[0]) < 1e-6 or abs(a[1]-b[1]) < 1e-6, (s.name, pts, a, b)
            if a != b: s.wires.append((tuple(a), tuple(b)))
    def _end(s, a, n, dirn):
        if isinstance(a, str):
            x, y, dx, dy = s.pos[a]
        else: x, y = a; dx, dy = 1, 0
        if dirn: dx, dy = {"r": (1, 0), "l": (-1, 0), "u": (0, -1), "d": (0, 1)}[dirn]
        x2, y2 = x + dx*n, y + dy*n
        if n: s.w((x, y), (x2, y2))
        return x2, y2, round(dx), round(dy)
    def lab(s, a, net, n=1, dirn=""):
        x, y, dx, dy = s._end(a, n, dirn)
        ang, j = {(1, 0): (0, "left"), (-1, 0): (180, "right"), (0, -1): (90, "left"), (0, 1): (270, "right")}[(dx, dy)]
        s.pts.append((x, y))
        s.o.append(f'(global_label {q(net)} (shape passive) (at {f(x*G)} {f(y*G)} {ang}) (fields_autoplaced)'
                   f' (effects (font (size 1.27 1.27)) (justify {j})) (uuid {uid("l", s.name, a, net)})'
                   f' (property "Intersheetrefs" "${{INTERSHEET_REFS}}" (at 0 0 0) (effects (font (size 1.27 1.27)) hide)))')
    def pwr(s, a, net, n=0, dirn=""):
        x, y, dx, dy = s._end(a, n, dirn) if n else (*s.at(a), 0, 0)
        lid = "power:" + net; s.libs[lid] = Sym(lid); s.npwr += 1
        ref = f"#PWR{s.name[:2].upper()}{s.npwr:02d}"; s.pts.append((x, y))
        vy = y + 1.5 if net == "GND" else y - 1.4
        s.o.append(f'(symbol (lib_id {q(lid)}) (at {f(x*G)} {f(y*G)} 0) (unit 1) (in_bom yes) (on_board yes) (dnp no) (uuid {uid("pw", s.name, s.npwr)})'
                   f' (property "Reference" {q(ref)} (at {f(x*G)} {f(y*G)} 0) (effects (font (size 1.27 1.27)) hide))'
                   f' (property "Value" {q(net)} (at {f(x*G)} {f(vy*G)} 0) (effects (font (size 1.0 1.0))))'
                   f' (pin "1" (uuid {uid("pwp", s.name, s.npwr)}))'
                   f' (instances (project {q(PROJECT)} (path {q("/"+uid("root")+"/"+s.uuid)} (reference {q(ref)}) (unit 1)))))')
    def nc(s, *pins):
        for a in pins:
            x, y = s.at(a)
            s.o.append(f'(no_connect (at {f(x*G)} {f(y*G)}) (uuid {uid("nc", s.name, a)}))')
    def text(s, x, y, t, size=1.5, bold=False):
        s.o.append(f'(text {q(t)} (at {f(x*G)} {f(y*G)} 0) (effects (font (size {size} {size}){" bold" if bold else ""}) (justify left bottom)) (uuid {uid("t", s.name, x, y)}))')
    def done(s, page):
        from collections import Counter
        ends = Counter()
        R = lambda p: (round(p[0], 3), round(p[1], 3))
        for a, b in s.wires: ends[R(a)] += 1; ends[R(b)] += 1
        for p_ in s.pts: ends[R(p_)] += 1
        for pt in list(ends):
            for a, b in s.wires:
                a, b = R(a), R(b)
                if pt in (a, b): continue
                if (a[0] == b[0] == pt[0] and min(a[1], b[1]) < pt[1] < max(a[1], b[1])) or \
                   (a[1] == b[1] == pt[1] and min(a[0], b[0]) < pt[0] < max(a[0], b[0])): ends[pt] += 2
        # KiCad joins wires at their ends only: split every wire where something else touches it
        cut = []
        for a, b in s.wires:
            a, b = R(a), R(b)
            k = 0 if a[1] == b[1] else 1
            on = sorted({p_ for p_ in ends if p_[1-k] == a[1-k] and min(a[k], b[k]) <= p_[k] <= max(a[k], b[k])}, key=lambda p_: p_[k])
            cut += list(zip(on, on[1:]))
        s.wires = list(dict.fromkeys(cut))
        out = [f'(kicad_sch (version 20230121) (generator eeschema)\n(uuid {uid("file", s.name)})\n(paper "A4")',
               f'(title_block (title {q("Motor ECU: " + s.title)}) (date {q(DATE)}) (rev {q(REV)}) (company "chariot-hardware")'
               ' (comment 1 "DRAFT, not built, not tested. Generated by tools/draw.py"))', '(lib_symbols']
        out += [sy.text for sy in s.libs.values()] + [')']
        out += [f'(junction (at {f(x*G)} {f(y*G)}) (diameter 0) (color 0 0 0 0) (uuid {uid("j", s.name, x, y)}))' for (x, y), n in ends.items() if n >= 3]
        out += [f'(wire (pts (xy {f(a[0]*G)} {f(a[1]*G)}) (xy {f(b[0]*G)} {f(b[1]*G)})) (stroke (width 0) (type default)) (uuid {uid("w", s.name, i)}))' for i, (a, b) in enumerate(s.wires)]
        out += s.o + [')']
        (KDIR / f"{s.name}.kicad_sch").write_text("\n".join(out) + "\n")

from sheets import build            # the placement itself
if __name__ == "__main__":
    KDIR.mkdir(exist_ok=True)
    sheets = build(Sheet)
    for i, s in enumerate(sheets): s.done(i + 2)
    r = [f'(kicad_sch (version 20230121) (generator eeschema)\n(uuid {uid("root")})\n(paper "A4")',
         f'(title_block (title "Motor ECU: overview") (date {q(DATE)}) (rev {q(REV)}) (company "chariot-hardware") (comment 1 "DRAFT, not built, not tested. Generated by tools/draw.py"))\n(lib_symbols)']
    def t(x, y, s, size=1.8, b=False):
        r.append(f'(text {q(s)} (at {x} {y} 0) (effects (font (size {size} {size}){" bold" if b else ""}) (justify left bottom)) (uuid {uid("rt", x, y)}))')
    t(20, 22, "Motor ECU r1: moves two motors and releases two brakes, nothing else", 3, True)
    for i, line in enumerate([
        "Brakes release only while ALL of these are true: the e-stop is closed (brake supply present), the ESP32 pulse runs (45 ms window),",
        "the R5F pulse runs (1 s window, so the ECU can ramp down first), and the ESP32 asks for that brake.",
        "Each brake has two switches in series: Q1 (both brakes, from the permit logic) and Q5 or Q6 (one brake, from the ESP32).",
        "Equal names on different sheets are the same net. GND is one net: see docs/WIRING.md for the two heavy ground wires."]):
        t(20, 32 + i*6, line, 1.7)
    for i, s in enumerate(sheets):
        x, y = 20 + (i % 2)*130, 66 + (i//2)*34
        r.append(f'(sheet (at {x} {y}) (size 115 20) (fields_autoplaced) (stroke (width 0.2) (type solid)) (fill (color 255 255 225 1.0)) (uuid {s.uuid})'
                 f' (property "Sheetname" {q(s.name)} (at {x} {y-0.8} 0) (effects (font (size 1.8 1.8) bold) (justify left bottom)))'
                 f' (property "Sheetfile" {q(s.name+".kicad_sch")} (at {x} {y+20.8} 0) (effects (font (size 1.27 1.27)) (justify left top)))'
                 f' (instances (project {q(PROJECT)} (path {q("/"+uid("root"))} (page {q(i+2)})))))')
        t(x+4, y+12, s.title, 2)
    r.append('(sheet_instances (path "/" (page "1")))\n)')
    (KDIR / f"{PROJECT}.kicad_sch").write_text("\n".join(r) + "\n")
    pro = KDIR / f"{PROJECT}.kicad_pro"
    pro.write_text('{"meta": {"filename": "motor-ecu.kicad_pro", "version": 1}, "schematic": {"legacy_lib_dir": "", "legacy_lib_list": []}, "sheets": [], "text_variables": {}}\n')
    lib = ['(kicad_symbol_lib (version 20220914) (generator kicad_symbol_editor)'] + list(OWN.values()) + [')']
    (KDIR / "ecu.kicad_sym").write_text("\n".join(lib) + "\n")
    (KDIR / "sym-lib-table").write_text('(sym_lib_table\n  (lib (name "ecu")(type "KiCad")(uri "${KIPRJMOD}/ecu.kicad_sym")(options "")(descr "own symbols"))\n)\n')
