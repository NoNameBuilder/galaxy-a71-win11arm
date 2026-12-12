#!/usr/bin/env python3
"""PANELGPIO1 harness: live board DTS panel@0 power/GPIO census (stdlib).
--seed flips verdict token in scratch copy -> FAIL rc1, scratch removed.
ponytail: substring CI counts only, no dtc resolution."""
import hashlib, os, shutil, sys
ROOT = "/home/signalss/galaxy-a71-win11arm"
AUDIT = os.path.join(ROOT, "PANELGPIO1-AUDIT.md")
DTS = "/home/signalss/a71-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71.dts"
SCRATCH = os.path.join(ROOT, "tmp/phase-panelgpio1")
SIZE, SHA = 59218, "a3375aa9b2d19e5b420b477076a49300528b7ba117c9ff8d90bb3fd534060bed"
BLOCK = [(2211, "reset-gpios = <&tlmm 11 GPIO_ACTIVE_HIGH>;"),
 (2212, "te-gpios = <&tlmm 10 GPIO_ACTIVE_HIGH>;"),
 (2213, "vddi-supply = <&panel_vddi>;"), (2214, "vddr-supply = <&panel_vddr>;")]
ELSEWHERE = [(1568, "reset-gpios = <&tlmm 119 GPIO_ACTIVE_LOW>;"),
 (1937, "reset-gpios = <&tlmm 58 GPIO_ACTIVE_HIGH>;"),
 (1959, "reset-gpios = <&tlmm 8 GPIO_ACTIVE_HIGH>;"),
 (2085, "enable-gpios = <&tlmm 12 GPIO_ACTIVE_HIGH>;"),
 (2285, "reset-gpios = <&lpass_tlmm 24 GPIO_ACTIVE_LOW>;")]
# tok -> (whole_lines, whole_occ, block_lines, block_occ)
WHOLE = {"reset-gpios": (5, 5, 1, 1), "enable-gpios": (1, 1, 0, 0), "en-gpios": (0, 0, 0, 0),
 "supply": (35, 35, 2, 2), "backlight": (0, 0, 0, 0), "reset": (40, 43, 1, 1),
 "enable": (19, 19, 0, 0), "vdd": (46, 55, 2, 4), "vcc": (2, 2, 0, 0),
 "gpio": (141, 202, 2, 4), "te-gpios": (1, 1, 1, 1), "power": (5, 5, 0, 0)}
TIMING = ["panel-width", "panel-height", "width", "height", "refresh", "hfp", "porch", "pulse", "clock"]
TOKENS = ["PANELGPIO-LINES-NAMED", SHA, "59218", DTS, "2454", "BLOCK-NO-TIMING",
 "WG_RESETGPIOS=5/5 BLOCK=1/1 ELSE=4 WG_ENABLEGPIOS=1/1 BLOCK=0/0 ELSE=1 WG_ENGPIOS=0/0",
 "WG_SUPPLY=35/35 BLOCK=2/2 ELSE=33 WG_BACKLIGHT=0/0 WG_RESET=40/43 WG_ENABLE=19/19",
 "WG_VDD=46/55 WG_VCC=2/2", "2207-2224",
 "/home/signalss/a71-mainline/linux-android/drivers/gpu/drm/msm/samsung/S6E3FA9_AMB667UM06/dsi_panel_S6E3FA9_AMB667UM06_fhd_octa_cmd.dtsi",
 "PRESENT", "ABSENT"]
def stats(lines, tok, lo=None, hi=None):
    idx = range(lo, hi + 1) if lo else range(1, len(lines) + 1)
    ls = [n for n in idx if tok.lower() in lines[n - 1].lower()]
    occ = sum(lines[n - 1].lower().count(tok.lower()) for n in ls)
    return len(ls), occ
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
    ok(lines[2206].strip() == "panel@0 {" and lines[2223].strip() == "};",
       f"panel@0 span 2207-2224 got={lines[2206].strip()!r}..{lines[2223].strip()!r}")
    for n, t in BLOCK + ELSEWHERE:
        ok(lines[n - 1].strip() == t, f"line{n} verbatim {t!r} got={lines[n - 1].strip()!r}")
    for tok, (wl, wo, bl, bo) in WHOLE.items():
        gl, go = stats(lines, tok); gb_l, gb_o = stats(lines, tok, 2207, 2224)
        ok((gl, go, gb_l, gb_o) == (wl, wo, bl, bo),
           f"whole {tok!r} lines={gl} occ={go} block={gb_l}/{gb_o} exp={wl}/{wo} block={bl}/{bo} else={wl-bl}")
    b_comb_l, b_comb_o = stats(lines, "enable-gpios", 2207, 2224)[0] + stats(lines, "en-gpios", 2207, 2224)[0], 0
    ok(stats(lines, "enable-gpios")[0] + stats(lines, "en-gpios")[0] == 1 and b_comb_l == 0,
       f"combined en/enable-gpios whole=1 block=0 got_block={b_comb_l}")
    for tok in TIMING:
        gl, go = stats(lines, tok, 2207, 2224)
        ok((gl, go) == (0, 0), f"timing {tok!r} in block 0/0 got={gl}/{go}")
    ok(stats(lines, "width") == (1, 1) and stats(lines, "height") == (1, 1), "whole width/height 1/1 each, elsewhere only")
    audit = open(audit_path).read() if os.path.exists(audit_path) else ""
    for t in TOKENS: ok(t in audit, f"audit token {t!r}")
    for n, t in BLOCK + ELSEWHERE: ok(t in audit, f"audit quotes line{n} {t!r}")
    if not seed: ok(not os.path.exists(SCRATCH), "scratch absent")
    return fails
def main():
    if "--seed" in sys.argv:
        sd = os.path.join(SCRATCH, "seed"); os.makedirs(sd, exist_ok=True)
        copy = os.path.join(sd, "PANELGPIO1-AUDIT.md")
        open(copy, "w").write(open(AUDIT).read().replace("PANELGPIO-LINES-NAMED", "PANELGPIO-LINES-NAMEX"))
        fails = check(copy, seed=True)
        shutil.rmtree(SCRATCH, ignore_errors=True)
        print("seed scratch removed:", not os.path.exists(SCRATCH))
        print("SEED FAIL" if fails else "SEED UNEXPECTED PASS"); return 1 if fails else 0
    fails = check(AUDIT); print("RESULT " + ("PASS" if not fails else f"FAIL n={len(fails)}")); return 1 if fails else 0
if __name__ == "__main__": sys.exit(main())
