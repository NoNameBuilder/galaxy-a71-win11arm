#!/usr/bin/env python3
"""OCTASUPPLY1 harness: live octa regulator blocks panel_vddi/panel_vddr + tlmm spot (stdlib).
--seed flips verdict token in scratch copy -> FAIL rc1, scratch removed.
ponytail: substring grep only, no dtc resolution."""
import hashlib, os, shutil, sys
ROOT = "/home/signalss/galaxy-a71-win11arm"
AUDIT = os.path.join(ROOT, "OCTASUPPLY1-AUDIT.md")
QDIR = "/home/signalss/a71-mainline/arch/arm64/boot/dts/qcom"
DTS = os.path.join(QDIR, "sm7150-samsung-a71.dts")
DTSI = os.path.join(QDIR, "sm7150.dtsi")
SCRATCH = os.path.join(ROOT, "tmp/phase-octasupply1")
SIZE, SHA = 59218, "a3375aa9b2d19e5b420b477076a49300528b7ba117c9ff8d90bb3fd534060bed"
VDDI = (778, ['panel_vddi: fixed_reg_octa_vddi {', 'compatible = "regulator-fixed";', 'regulator-name = "vddi";',
  'gpio = <&tlmm 69 GPIO_ACTIVE_HIGH>;', 'enable-active-high;', 'regulator-boot-on;', '};'])
VDDR = (786, ['panel_vddr: fixed_reg_octa_vddr {', 'compatible = "regulator-fixed";', 'regulator-name = "vddr";',
  'gpio = <&tlmm 64 GPIO_ACTIVE_HIGH>;', 'enable-active-high;', 'regulator-boot-on;', '};'])
TLMM = (1294, ['required-opps = <&rpmhpd_opp_turbo>;', '};', '};', '};', '',
  'tlmm: pinctrl@3500000 {', 'compatible = "qcom,sm7150-tlmm";', 'reg = <0 0x03500000 0 0x300000>,',
  '<0 0x03900000 0 0x300000>,', '<0 0x03d00000 0 0x300000>;', 'reg-names = "west", "north", "south";'])
TOKENS = ["OCTASUPPLY-BLOCKS-NAMED", SHA, "59218", DTS, DTSI, "2454",
  "panel_vddi: fixed_reg_octa_vddi {", "panel_vddr: fixed_reg_octa_vddr {",
  'gpio = <&tlmm 69 GPIO_ACTIVE_HIGH>;', 'gpio = <&tlmm 64 GPIO_ACTIVE_HIGH>;',
  'regulator-name = "vddi";', 'regulator-name = "vddr";', "regulator-min-microvolt",
  "Voltage microvolt literals", "pinctrl@3500000", 'compatible = "qcom,sm7150-tlmm";',
  "sm7150.dtsi:1299", "vddi-supply = <&panel_vddi>;", "vddr-supply = <&panel_vddr>;"]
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
    def L(ls, n): return ls[n - 1].strip() if 1 <= n <= len(ls) else "<missing>"
    ok(L(lines, 2213) == "vddi-supply = <&panel_vddi>;", f":2213 supply ref got={L(lines,2213)!r}")
    ok(L(lines, 2214) == "vddr-supply = <&panel_vddr>;", f":2214 supply ref got={L(lines,2214)!r}")
    for lab, dn in (("panel_vddi", 778), ("panel_vddr", 786)):
        hits = [i for i, l in enumerate(lines, 1) if l.strip().startswith(lab + ":")]
        ok(hits == [dn], f"def {lab} only at :{dn} got={hits}")
    for name, (start, exp) in (("panel_vddi", VDDI), ("panel_vddr", VDDR)):
        span = [lines[start - 1 + i].strip() if start + i <= len(lines) else "<missing>" for i in range(len(exp))]
        ok(span == exp, f"{name} block :{start}-{start+len(exp)-1} verbatim span={span}")
        ok(len(exp) <= 15, f"{name} span <=15 got={len(exp)}")
        ok(not any("microvolt" in s for s in span), f"{name} voltage ABSENT (no microvolt in span)")
        ok(not any("regulator-*-microvolt" in s or s.startswith("regulator-min") or s.startswith("regulator-max") for s in span),
           f"{name} no min/max voltage lines")
    ok(os.path.exists(DTSI), "sm7150.dtsi exists")
    dl = open(DTSI, errors="replace").read().splitlines() if os.path.exists(DTSI) else []
    start, exp = TLMM
    span = [dl[start - 1 + i].strip() if start + i <= len(dl) else "<missing>" for i in range(len(exp))]
    ok(len(exp) == 11, f"tlmm ±5 span 11 lines got={len(exp)}")
    ok(span == exp, f"tlmm sm7150.dtsi:1294-1304 verbatim span={span}")
    ok(L(dl, 1300) == 'compatible = "qcom,sm7150-tlmm";', f"tlmm compatible :1300 got={L(dl,1300)!r}")
    audit = open(audit_path).read() if os.path.exists(audit_path) else ""
    for t in TOKENS: ok(t in audit, f"audit token {t!r}")
    for _, exp in (VDDI, VDDR):
        for t in exp: ok(t in audit, f"audit quotes block line {t!r}")
    for t in TLMM[1]:
        if t: ok(t in audit, f"audit quotes tlmm line {t!r}")
    if not seed: ok(not os.path.exists(SCRATCH), "scratch absent")
    return fails
def main():
    if "--seed" in sys.argv:
        sd = os.path.join(SCRATCH, "seed"); os.makedirs(sd, exist_ok=True)
        copy = os.path.join(sd, "OCTASUPPLY1-AUDIT.md")
        open(copy, "w").write(open(AUDIT).read().replace("OCTASUPPLY-BLOCKS-NAMED", "OCTASUPPLY-BLOCKS-NAMEX"))
        fails = check(copy, seed=True)
        shutil.rmtree(SCRATCH, ignore_errors=True)
        print("seed scratch removed:", not os.path.exists(SCRATCH))
        print("SEED FAIL" if fails else "SEED UNEXPECTED PASS"); return 1 if fails else 0
    fails = check(AUDIT); print("RESULT " + ("PASS" if not fails else f"FAIL n={len(fails)}")); return 1 if fails else 0
if __name__ == "__main__": sys.exit(main())
