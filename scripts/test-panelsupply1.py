#!/usr/bin/env python3
"""PANELSUPPLY1 harness: live panel@0 supply/GPIO values + label resolution (stdlib).
--seed flips verdict token in scratch copy -> FAIL rc1, scratch removed.
ponytail: substring/regex grep only, no dtc resolution."""
import hashlib, os, re, shutil, sys
ROOT = "/home/signalss/galaxy-a71-win11arm"
AUDIT = os.path.join(ROOT, "PANELSUPPLY1-AUDIT.md")
QDIR = "/home/signalss/a71-mainline/arch/arm64/boot/dts/qcom"
DTS = os.path.join(QDIR, "sm7150-samsung-a71.dts")
SCRATCH = os.path.join(ROOT, "tmp/phase-panelsupply1")
SIZE, SHA = 59218, "a3375aa9b2d19e5b420b477076a49300528b7ba117c9ff8d90bb3fd534060bed"
LINES = [(2211, "reset-gpios = <&tlmm 11 GPIO_ACTIVE_HIGH>;", "tlmm"),
 (2212, "te-gpios = <&tlmm 10 GPIO_ACTIVE_HIGH>;", "tlmm"),
 (2213, "vddi-supply = <&panel_vddi>;", "panel_vddi"),
 (2214, "vddr-supply = <&panel_vddr>;", "panel_vddr")]
# label -> (file, def_line_no, def_verbatim, compat_line_no, compat_verbatim, dir_count)
DEFS = {
 "tlmm": ("sm7150.dtsi", 1299, "tlmm: pinctrl@3500000 {", 1300, 'compatible = "qcom,sm7150-tlmm";', 43),
 "panel_vddi": ("sm7150-samsung-a71.dts", 778, "panel_vddi: fixed_reg_octa_vddi {", 779, 'compatible = "regulator-fixed";', 1),
 "panel_vddr": ("sm7150-samsung-a71.dts", 786, "panel_vddr: fixed_reg_octa_vddr {", 787, 'compatible = "regulator-fixed";', 1),
}
TOKENS = ["PANELSUPPLY-REFS-NAMED", SHA, "59218", DTS, "2454", "sm7150.dtsi",
 "FILES=300/209 DEF_TLMM=43 DEF_PANEL_VDDI=1 DEF_PANEL_VDDR=1 RESOLVED=3/3 UNRESOLVED=NONE",
 "Unresolved labels: NONE", "fixed_reg_octa_vddi", "fixed_reg_octa_vddr",
 "regulator-fixed", "pinctrl@3500000", "qcom,sm7150-tlmm",
 "first whitespace-separated token inside `<...>`"]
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
    for n, t, lab in LINES:
        got = lines[n - 1].strip() if n <= len(lines) else ""
        ok(got == t, f"line{n} verbatim {t!r} got={got!r}")
        m = re.search(r"<\s*&?([A-Za-z0-9_]+)", got)
        tok = m.group(1) if m else ""
        ok(tok == lab, f"line{n} ref-token (<...> first, & stripped) exp={lab!r} got={tok!r}")
    # board arch dir scope: file + definition counts (live grep)
    files = sorted(os.listdir(QDIR)) if os.path.isdir(QDIR) else []
    ndts = sum(1 for f in files if f.endswith(".dts")); ndtsi = sum(1 for f in files if f.endswith(".dtsi"))
    ok((ndts, ndtsi) == (300, 209), f"dir {QDIR} files .dts/.dtsi=300/209 got={ndts}/{ndtsi}")
    cache = {}
    def getlines(name):
        if name not in cache:
            p = os.path.join(QDIR, name)
            cache[name] = open(p, errors="replace").read().splitlines() if os.path.exists(p) else []
        return cache[name]
    for lab, (fname, dn, dverb, cn, cverb, cnt) in DEFS.items():
        pat = re.compile(r"^\s*" + re.escape(lab) + r"\s*:")
        hits = []
        for f in files:
            if f.endswith((".dts", ".dtsi")):
                for i, l in enumerate(getlines(f), 1):
                    if pat.search(l): hits.append((f, i, l.strip()))
        ok(len(hits) == cnt, f"def-count {lab!r} exp={cnt} got={len(hits)}")
        ls = getlines(fname)
        dgot = ls[dn - 1].strip() if dn <= len(ls) else ""
        ok(dgot == dverb, f"{lab} def {fname}:{dn} verbatim {dverb!r} got={dgot!r}")
        ok((fname, dn, dgot) in hits, f"{lab} selected def present in dir grep")
        # compatible within +5 lines of definition
        cand = [(dn + j, ls[dn + j - 1].strip()) for j in range(1, 6)
                if dn + j <= len(ls) and "compatible" in ls[dn + j - 1]]
        ok(cn - dn <= 5 and (cn, cverb) in cand, f"{lab} compatible within+5 exp=:{cn} {cverb!r} got={cand}")
        cgot = ls[cn - 1].strip() if cn <= len(ls) else ""
        ok(cgot == cverb, f"{lab} compat verbatim got={cgot!r}")
    # tlmm selection basis: board includes sm7150.dtsi and compatible qcom,sm7150
    ok('#include "sm7150.dtsi"' in lines[22], f"board include sm7150.dtsi :23 got={lines[22].strip()!r}")
    ok('"qcom,sm7150"' in lines[26], f"board compatible :27 got={lines[26].strip()!r}")
    audit = open(audit_path).read() if os.path.exists(audit_path) else ""
    for t in TOKENS: ok(t in audit, f"audit token {t!r}")
    for n, t, lab in LINES: ok(t in audit, f"audit quotes line{n} {t!r}")
    for lab, (fname, dn, dverb, cn, cverb, cnt) in DEFS.items():
        ok(dverb in audit, f"audit quotes def {lab} {dverb!r}")
        ok(cverb in audit, f"audit quotes compat {lab} {cverb!r}")
    if not seed: ok(not os.path.exists(SCRATCH), "scratch absent")
    return fails
def main():
    if "--seed" in sys.argv:
        sd = os.path.join(SCRATCH, "seed"); os.makedirs(sd, exist_ok=True)
        copy = os.path.join(sd, "PANELSUPPLY1-AUDIT.md")
        open(copy, "w").write(open(AUDIT).read().replace("PANELSUPPLY-REFS-NAMED", "PANELSUPPLY-REFS-NAMEX"))
        fails = check(copy, seed=True)
        shutil.rmtree(SCRATCH, ignore_errors=True)
        print("seed scratch removed:", not os.path.exists(SCRATCH))
        print("SEED FAIL" if fails else "SEED UNEXPECTED PASS"); return 1 if fails else 0
    fails = check(AUDIT); print("RESULT " + ("PASS" if not fails else f"FAIL n={len(fails)}")); return 1 if fails else 0
if __name__ == "__main__": sys.exit(main())
