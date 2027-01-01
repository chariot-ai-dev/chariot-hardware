"""Compares KiCad's own netlist with design.NETS, pin by pin. Exit 1 on any difference."""
import subprocess, sys, pathlib, xml.etree.ElementTree as ET
import design as d
K = pathlib.Path(__file__).resolve().parent.parent / "kicad"
x = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "/tmp/ecu-net.xml")
r = subprocess.run(["kicad-cli", "sch", "export", "netlist", "--format", "kicadxml", "-o", str(x), str(K/"motor-ecu.kicad_sch")], capture_output=True, text=True)
if not x.exists(): sys.exit(r.stdout + r.stderr)
root = ET.parse(x).getroot()
kn = [sorted({f"{n.get('ref')}.{n.get('pin')}" for n in net.iter("node")}) for net in root.iter("net") if not net.get("name").startswith("unconnected-")]
where = {p: (i, m) for i, m in enumerate(kn) for p in m}
names = {i: net.get("name") for i, net in enumerate([n for n in root.iter("net") if not n.get("name").startswith("unconnected-")])}
bad = 0
for n, m in d.NETS.items():
    got = where.get(m[0], (None, []))[1]
    if got != m:
        bad += 1; print("DIFF", n, "missing", sorted(set(m)-set(got)), "extra", sorted(set(got)-set(m)))
for m in kn:
    if not any(p in d.OF for p in m): bad += 1; print("EXTRA NET", m)
refs = {c.get("ref") for c in root.iter("comp")}
if refs != set(d.P): bad += 1; print("PARTS differ", refs ^ set(d.P))
vals = {c.get("ref"): c.findtext("value") for c in root.iter("comp")}
bad += sum(vals.get(r) != v[1] for r, v in d.P.items())
print(f"{len(d.NETS)} nets, {len(d.OF)} pins, {len(d.P)} parts:", "IDENTICAL" if not bad else f"{bad} PROBLEMS")
sys.exit(bool(bad))
