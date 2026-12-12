#!/usr/bin/env python3
"""MDSSNODE1 harness: live sm7150.dtsi mdss/dsi0 blocks + reg vs MDSS descriptor (stdlib).
--seed flips verdict token in scratch copy -> FAIL rc1, scratch removed.
ponytail: line-grep + reg parse only, no dtc/build resolution."""
import hashlib, os, re, shutil, sys
ROOT = "/home/signalss/galaxy-a71-win11arm"
AUDIT = os.path.join(ROOT, "MDSSNODE1-AUDIT.md")
DTSI = "/home/signalss/a71-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi"
SCRATCH = os.path.join(ROOT, "tmp/phase-mdssnode1")
SIZE, SHA = 96217, "17659622728b95c1543c7e8f528152fa0f52630d931579708e67320d425b6471"
DESC_BASE, DESC_SIZE = 0x0AE00000, 0x00134000
MDSS = [(1992, "mdss_mdp: mdss: display-subsystem@ae00000 {"),
 (1993, 'compatible = "qcom,sm7150-mdss";'),
 (1994, "reg = <0 0x0ae00000 0 0x1000>;"),
 (1995, 'reg-names = "mdss";'), (2012, "ranges;"),
 (2013, 'status = "disabled";')]
DSI = [(2177, "mdss_dsi0: dsi0: dsi@ae94000 {"),
 (2178, 'compatible = "qcom,sm7150-dsi-ctrl",'),
 (2179, '"qcom,mdss-dsi-ctrl";'),
 (2180, "reg = <0 0x0ae94000 0 0x400>;"),
 (2198, "phys = <&mdss_dsi0_phy>;"),
 (2199, 'phy-names = "dsi";'), (2202, 'status = "disabled";'),
 (2204, "ports {"), (2208, "port@0 {"),
 (2210, "dsi0_in: endpoint {"),
 (2211, "remote-endpoint = <&mdp_intf1_out>;"),
 (2215, "port@1 {"), (2217, "dsi0_out: endpoint {"), (2218, "};")]
TOKENS = ["MDSSNODE-BLOCKS-NAMED", SHA, "96217", DTSI, "3798", "MemoryMapLib.c:107",
 "0x0AE00000", "0x00134000", 'compatible = "qcom,sm7150-mdss";',
 "reg = <0 0x0ae00000 0 0x1000>;", "ranges;", 'status = "disabled";',
 'compatible = "qcom,sm7150-dsi-ctrl",', '"qcom,mdss-dsi-ctrl";',
 "reg = <0 0x0ae94000 0 0x400>;", "phys = <&mdss_dsi0_phy>;",
 "remote-endpoint = <&mdp_intf1_out>;", "panel-ref NONE", "0x133000", "0x94000",
 "0x0ae00000-0x0AE00000 = 0x0", "0x134000-0x1000 = 0x133000"]
def reg2(line):  # <0 BASE 0 SIZE>
    v = [int(x, 0) for x in re.findall(r"0x[0-9a-fA-F]+|\d+", line.split("=", 1)[1])]
    return v[1], v[3]
def check(audit_path, seed=False):
    fails = []
    def ok(c, m):
        print(("PASS " if c else "FAIL ") + m)
        if not c: fails.append(m)
    ok(os.path.exists(DTSI), "dtsi exists")
    data = open(DTSI, "rb").read() if os.path.exists(DTSI) else b""
    ok(len(data) == SIZE, f"size {SIZE} got={len(data)}")
    ok(hashlib.sha256(data).hexdigest() == SHA, f"sha256 MATCH got={hashlib.sha256(data).hexdigest()}")
    lines = data.decode(errors="replace").splitlines()
    ok(len(lines) == 3798, f"total lines 3798 got={len(lines)}")
    for n, t in MDSS + DSI:
        ok(lines[n-1].strip() == t, f"line{n} verbatim {t!r} got={lines[n-1].strip()!r}")
    ok("remote-endpoint" not in lines[2216] + lines[2217], "dsi0_out 2217-2218 no remote-endpoint (panel-ref NONE)")
    seg = "\n".join(lines[2176:2215])
    ok(seg.count("remote-endpoint") == 1 and "mdp_intf1_out" in seg, "2177-2215 sole remote-endpoint mdp_intf1_out")
    mb, ms = reg2(lines[1993]); db, ds = reg2(lines[2179])
    print(f"mdss base={mb:#x} size={ms:#x} dsi0 base={db:#x} size={ds:#x} desc base={DESC_BASE:#x} size={DESC_SIZE:#x}")
    ok(mb == DESC_BASE and mb - DESC_BASE == 0, f"base EQUAL delta={mb-DESC_BASE:#x}==0x0")
    ok(DESC_SIZE - ms == 0x133000, f"size delta desc-dtsi={DESC_SIZE-ms:#x}==0x133000")
    ok(db - mb == 0x94000 and db - mb < DESC_SIZE, f"dsi0 offset={db-mb:#x}==0x94000 inside desc span")
    ok(ms == 0x1000 and ds == 0x400, "reg size literals 0x1000 / 0x400")
    for t in TOKENS: ok(t in open(audit_path).read(), f"audit token {t!r}")
    if not seed: ok(not os.path.exists(SCRATCH), "scratch absent")
    return fails
def main():
    if "--seed" in sys.argv:
        sd = os.path.join(SCRATCH, "seed"); os.makedirs(sd, exist_ok=True)
        copy = os.path.join(sd, "MDSSNODE1-AUDIT.md")
        open(copy, "w").write(open(AUDIT).read().replace("MDSSNODE-BLOCKS-NAMED", "MDSSNODE-BLOCKS-NAMEX"))
        fails = check(copy, seed=True)
        shutil.rmtree(SCRATCH, ignore_errors=True)
        print("seed scratch removed:", not os.path.exists(SCRATCH))
        print("SEED FAIL" if fails else "SEED UNEXPECTED PASS"); return 1 if fails else 0
    fails = check(AUDIT); print("RESULT " + ("PASS" if not fails else f"FAIL n={len(fails)}")); return 1 if fails else 0
if __name__ == "__main__": sys.exit(main())
