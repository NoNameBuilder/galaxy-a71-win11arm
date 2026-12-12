#!/usr/bin/env python3
"""PANELBLOCK1 harness: live board DTS segment 2195-2240 (stdlib).
--seed flips verdict token in scratch copy -> FAIL rc1, scratch removed.
ponytail: line asserts only, no dtc/build resolution."""
import hashlib, os, shutil, sys
ROOT = "/home/signalss/galaxy-a71-win11arm"
AUDIT = os.path.join(ROOT, "PANELBLOCK1-AUDIT.md")
DTS = "/home/signalss/a71-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71.dts"
SCRATCH = os.path.join(ROOT, "tmp/phase-panelblock1")
SIZE, SHA = 59218, "a3375aa9b2d19e5b420b477076a49300528b7ba117c9ff8d90bb3fd534060bed"
SEG = [(2195, 'status = "okay";'), (2196, "};"), (2198, "&mdp {"),
 (2199, 'status = "okay";'), (2200, "};"), (2202, "&dsi0 {"),
 (2203, "/* Stock vdda-1p2 = pm6150l_l3 (1.144-1.232 V). */"),
 (2204, "vdda-supply = <&pm6150l_l3>;"), (2205, 'status = "okay";'),
 (2207, "panel@0 {"), (2208, 'compatible = "samsung,s6e3fa9-amb667um06";'),
 (2209, "reg = <0>;"), (2211, "reset-gpios = <&tlmm 11 GPIO_ACTIVE_HIGH>;"),
 (2212, "te-gpios = <&tlmm 10 GPIO_ACTIVE_HIGH>;"),
 (2213, "vddi-supply = <&panel_vddi>;"), (2214, "vddr-supply = <&panel_vddr>;"),
 (2216, 'pinctrl-names = "default";'), (2217, "pinctrl-0 = <&panel_default>;"),
 (2219, "port {"), (2220, "panel_in: endpoint {"),
 (2221, "remote-endpoint = <&dsi0_out>;"), (2222, "};"), (2223, "};"),
 (2224, "};"), (2225, "};"), (2227, "&dsi0_out {"),
 (2228, "remote-endpoint = <&panel_in>;"), (2229, "data-lanes = <0 1 2 3>;"),
 (2230, "};"), (2232, "&mdss_dsi0_phy {"),
 (2233, "vdds-supply = <&pm6150_l4>;"), (2234, 'status = "okay";'),
 (2235, "};"), (2237, "&mdss_dsi1_phy {"),
 (2238, "vdds-supply = <&pm6150_l4>;"), (2239, "};")]
BLANK = [2197, 2201, 2206, 2210, 2215, 2218, 2226, 2231, 2236, 2240]
SEGTOK = {"port {": (1, 1), "endpoint {": (1, 1), "endpoint": (3, 3), "panel_in": (2, 2),
 "remote-endpoint": (2, 2), "dsi0_out": (2, 2)}
STATUS = [("&mdss {", 2194, 2196, 2195), ("&mdp {", 2198, 2200, 2199),
 ("&dsi0 {", 2202, 2225, 2205), ("&dsi0_out {", 2227, 2230, None),
 ("panel@0 {", 2207, 2224, None), ("&mdss_dsi0_phy {", 2232, 2235, 2234)]
TOKENS = ["PANELBLOCK-SEGMENT-NAMED", SHA, "59218", DTS, "2454",
 'compatible = "samsung,s6e3fa9-amb667um06";', "&mdss {", "&dsi0_out {",
 "panel@0 {", "port {", "panel_in: endpoint {",
 "remote-endpoint = <&dsi0_out>;", "remote-endpoint = <&panel_in>;",
 "ABSENT", "2195-2240", "36"]
def check(audit_path, seed=False):
    fails = []
    def ok(c, m):
        print(("PASS " if c else "FAIL ") + m)
        if not c: fails.append(m)
    ok(os.path.exists(DTS), "board dts exists")
    data = open(DTS, "rb").read() if os.path.exists(DTS) else b""
    ok(len(data) == SIZE, f"size {SIZE} got={len(data)}")
    ok(hashlib.sha256(data).hexdigest() == SHA, f"sha256 MATCH got={hashlib.sha256(data).hexdigest()}")
    lines = data.decode(errors="replace").splitlines()
    ok(len(lines) == 2454, f"total lines 2454 got={len(lines)}")
    seg = lines[2194:2240]
    ok(len(seg) == 46, f"segment 2195-2240 lines 46 got={len(seg)}")
    ok(sum(1 for l in seg if l.strip()) == 36, f"segment nonblank 36 got={sum(1 for l in seg if l.strip())}")
    ok(len(SEG) == 36 and len(BLANK) == 10, f"SEG table 36 BLANK 10 got={len(SEG)}/{len(BLANK)}")
    for n, t in SEG:
        ok(lines[n-1].strip() == t, f"line{n} verbatim {t!r} got={lines[n-1].strip()!r}")
    for n in BLANK:
        ok(lines[n-1].strip() == "", f"line{n} blank got={lines[n-1]!r}")
    for tok, (nl, occ) in SEGTOK.items():
        gl = sum(1 for l in seg if tok in l); go = sum(l.count(tok) for l in seg)
        ok((gl, go) == (nl, occ), f"seg token {tok!r} lines={gl} occ={go} exp={nl}/{occ}")
    okay = absent = 0
    for label, a, b, at in STATUS:
        ok(lines[a-1].strip() == label, f"label {label!r} @{a} got={lines[a-1].strip()!r}")
        span = "\n".join(lines[a-1:b])
        if at is None:
            ok("status" not in span, f"{label} span {a}-{b} ABSENT"); absent += 1
        else:
            ok(lines[at-1].strip() == 'status = "okay";', f"{label} status @{at} got={lines[at-1].strip()!r}"); okay += 1
    ok((okay, absent, okay + absent) == (4, 2, 6), f"status arithmetic okay=4 absent=2 total=6 got={okay}/{absent}/{okay+absent}")
    audit = open(audit_path).read() if os.path.exists(audit_path) else ""
    for t in TOKENS: ok(t in audit, f"audit token {t!r}")
    for n, t in SEG: ok(t in audit, f"audit quotes seg line{n} {t!r}")
    if not seed: ok(not os.path.exists(SCRATCH), "scratch absent")
    return fails
def main():
    if "--seed" in sys.argv:
        sd = os.path.join(SCRATCH, "seed"); os.makedirs(sd, exist_ok=True)
        copy = os.path.join(sd, "PANELBLOCK1-AUDIT.md")
        open(copy, "w").write(open(AUDIT).read().replace("PANELBLOCK-SEGMENT-NAMED", "PANELBLOCK-SEGMENT-NAMEX"))
        fails = check(copy, seed=True)
        shutil.rmtree(SCRATCH, ignore_errors=True)
        print("seed scratch removed:", not os.path.exists(SCRATCH))
        print("SEED FAIL" if fails else "SEED UNEXPECTED PASS"); return 1 if fails else 0
    fails = check(AUDIT); print("RESULT " + ("PASS" if not fails else f"FAIL n={len(fails)}")); return 1 if fails else 0
if __name__ == "__main__": sys.exit(main())
