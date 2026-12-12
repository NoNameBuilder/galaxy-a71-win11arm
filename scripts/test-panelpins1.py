#!/usr/bin/env python3
"""PANELPINS1 harness: live &tlmm census + flagged pins 10/11/64/69 (stdlib).
--seed flips verdict token in scratch copy -> FAIL rc1, scratch removed.
ponytail: substring/regex grep only, no dtc resolution."""
import hashlib, os, re, shutil, sys
ROOT = "/home/signalss/galaxy-a71-win11arm"
AUDIT = os.path.join(ROOT, "PANELPINS1-AUDIT.md")
DTS = "/home/signalss/a71-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71.dts"
SCRATCH = os.path.join(ROOT, "tmp/phase-panelpins1")
SIZE, SHA = 59218, "a3375aa9b2d19e5b420b477076a49300528b7ba117c9ff8d90bb3fd534060bed"
ALL = [(739, 'gpios = <&tlmm 91 GPIO_ACTIVE_LOW>;'), (749, 'gpios = <&tlmm 93 GPIO_ACTIVE_LOW>;'),
 (781, 'gpio = <&tlmm 69 GPIO_ACTIVE_HIGH>;'), (789, 'gpio = <&tlmm 64 GPIO_ACTIVE_HIGH>;'),
 (801, 'gpio = <&tlmm 4 GPIO_ACTIVE_HIGH>;'), (810, 'gpio = <&tlmm 56 GPIO_ACTIVE_HIGH>;'),
 (819, 'sda-gpios = <&tlmm 101 GPIO_ACTIVE_HIGH>;'), (820, 'scl-gpios = <&tlmm 102 GPIO_ACTIVE_HIGH>;'),
 (832, 'interrupt-parent = <&tlmm>;'), (862, 'interrupt-parent = <&tlmm>;'),
 (876, 'sda-gpios = <&tlmm 42 GPIO_ACTIVE_HIGH>;'), (877, 'scl-gpios = <&tlmm 43 GPIO_ACTIVE_HIGH>;'),
 (905, 'flash-gpios = <&tlmm 22 GPIO_ACTIVE_HIGH>;'), (906, 'torch-gpios = <&tlmm 24 GPIO_ACTIVE_HIGH>;'),
 (924, 'sda-gpios = <&tlmm 46 GPIO_ACTIVE_HIGH>;'), (925, 'scl-gpios = <&tlmm 47 GPIO_ACTIVE_HIGH>;'),
 (1222, '&tlmm {'), (1568, 'reset-gpios = <&tlmm 119 GPIO_ACTIVE_LOW>;'),
 (1892, 'cd-gpios = <&tlmm 88 GPIO_ACTIVE_HIGH>;'), (1937, 'reset-gpios = <&tlmm 58 GPIO_ACTIVE_HIGH>;'),
 (1957, 'interrupt-parent = <&tlmm>;'), (1959, 'reset-gpios = <&tlmm 8 GPIO_ACTIVE_HIGH>;'),
 (1977, 'interrupt-parent = <&tlmm>;'), (2006, '<&tlmm 41 IRQ_TYPE_EDGE_FALLING>;'),
 (2082, 'interrupt-parent = <&tlmm>;'), (2085, 'enable-gpios = <&tlmm 12 GPIO_ACTIVE_HIGH>;'),
 (2086, 'firmware-gpios = <&tlmm 36 GPIO_ACTIVE_HIGH>;'),
 (2211, 'reset-gpios = <&tlmm 11 GPIO_ACTIVE_HIGH>;'), (2212, 'te-gpios = <&tlmm 10 GPIO_ACTIVE_HIGH>;')]
OMITTED = [2006, 2082, 2085, 2086]
TABULATED = [x for x in ALL if x[0] not in OMITTED]
FLAGGED = {69: 781, 64: 789, 11: 2211, 10: 2212}
NEITHER = [832, 862, 1222, 1957, 1977, 2006, 2082]
TOKENS = ["PANELPINS-REFS-NAMED", SHA, "59218", DTS, "2454",
 "TLMM_LINES=29 OCC=29 HIGH=19/19 LOW=3/3 NEITHER=7", "FLAGGED pin69", "FLAGGED pin64",
 "FLAGGED pin11", "FLAGGED pin10", "panel_vddi: fixed_reg_octa_vddi {", "panel_vddr: fixed_reg_octa_vddr {",
 "panel_default: panel-default-state {", 'pins = "gpio10";', 'pins = "gpio11";',
 "pinctrl-0 = <&panel_default>;", '"gpio64"', '"gpio69"', "sm7150-samsung-a71.dts:2006",
 "sm7150-samsung-a71.dts:2082", "sm7150-samsung-a71.dts:2085", "sm7150-samsung-a71.dts:2086",
 "GPIO_ACTIVE_HIGH", "GPIO_ACTIVE_LOW"]
def nearest_label(lines, n):
    for k in range(n - 1, max(0, n - 16), -1):
        s = lines[k - 1].strip()
        if re.match(r"[A-Za-z0-9_]+:", s): return (k, s)
    return None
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
    def L(n): return lines[n - 1].strip() if 1 <= n <= len(lines) else "<missing>"
    rows = [(i, l.strip()) for i, l in enumerate(lines, 1) if "&tlmm" in l]
    ok(rows == ALL, f"&tlmm lines 29 verbatim got={rows}")
    ok(len(rows) == 29 and sum(l.count("&tlmm") for _, l in rows) == 29,
       f"tlmm lines/occ 29/29 got={len(rows)}/{sum(l.count('&tlmm') for _, l in rows)}")
    hi = sum(l.count("GPIO_ACTIVE_HIGH") for _, l in rows); lo = sum(l.count("GPIO_ACTIVE_LOW") for _, l in rows)
    ok((sum(1 for _, l in rows if "GPIO_ACTIVE_HIGH" in l), hi) == (19, 19), f"HIGH lines/occ 19/19 got={hi}")
    ok((sum(1 for _, l in rows if "GPIO_ACTIVE_LOW" in l), lo) == (3, 3), f"LOW lines/occ 3/3 got={lo}")
    neither = [n for n, l in rows if "GPIO_ACTIVE_HIGH" not in l and "GPIO_ACTIVE_LOW" not in l]
    ok(neither == NEITHER, f"neither 7 lines got={neither}")
    ok(len(TABULATED) == 25, f"tabulated cap 25 got={len(TABULATED)}")
    for pin, ln in FLAGGED.items():
        hits = [n for n, l in rows if re.search(rf"<&tlmm\s+{pin}\b", l)]
        ok(hits == [ln], f"flagged pin{pin} only :{ln} got={hits}")
        ok("GPIO_ACTIVE_HIGH" in L(ln) and "GPIO_ACTIVE_LOW" not in L(ln), f"pin{pin} polarity HIGH :{ln} got={L(ln)!r}")
    ok(nearest_label(lines, 781) == (778, "panel_vddi: fixed_reg_octa_vddi {"), f"2a pin69 ctx got={nearest_label(lines,781)}")
    ok(nearest_label(lines, 789) == (786, "panel_vddr: fixed_reg_octa_vddr {"), f"2a pin64 ctx got={nearest_label(lines,789)}")
    ok(nearest_label(lines, 2211) is None, f"2a pin11 ctx NONE got={nearest_label(lines,2211)}")
    ok(nearest_label(lines, 2212) is None, f"2a pin10 ctx NONE got={nearest_label(lines,2212)}")
    for pin, ln in ((10, 1541), (11, 1548)):
        hits = [i for i, l in enumerate(lines, 1) if l.strip() == f'pins = "gpio{pin}";']
        ok(hits == [ln], f'pins gpio{pin} only :{ln} got={hits}')
        ok(nearest_label(lines, ln) == (1539, "panel_default: panel-default-state {"),
           f"2b pin{pin} ctx :1539 panel_default got={nearest_label(lines,ln)}")
    for pin in (64, 69):
        hits = [i for i, l in enumerate(lines, 1) if f'"gpio{pin}"' in l]
        ok(hits == [], f'2b pin{pin} pins NONE got={hits}')
    ok(L(2217) == "pinctrl-0 = <&panel_default>;", f":2217 link got={L(2217)!r}")
    audit = open(audit_path).read() if os.path.exists(audit_path) else ""
    for t in TOKENS: ok(t in audit, f"audit token {t!r}")
    for _, exp in TABULATED: ok(exp in audit, f"audit quotes tabulated line {exp!r}")
    if not seed: ok(not os.path.exists(SCRATCH), "scratch absent")
    return fails
def main():
    if "--seed" in sys.argv:
        sd = os.path.join(SCRATCH, "seed"); os.makedirs(sd, exist_ok=True)
        copy = os.path.join(sd, "PANELPINS1-AUDIT.md")
        open(copy, "w").write(open(AUDIT).read().replace("PANELPINS-REFS-NAMED", "PANELPINS-REFS-NAMEX"))
        fails = check(copy, seed=True)
        shutil.rmtree(SCRATCH, ignore_errors=True)
        print("seed scratch removed:", not os.path.exists(SCRATCH))
        print("SEED FAIL" if fails else "SEED UNEXPECTED PASS"); return 1 if fails else 0
    fails = check(AUDIT); print("RESULT " + ("PASS" if not fails else f"FAIL n={len(fails)}")); return 1 if fails else 0
if __name__ == "__main__": sys.exit(main())
