#!/usr/bin/env python3
"""STABILITY244 harness (stdlib only): next checker false-positive hunt after
irq-trigger stock-NONE WARN landing (patches census 86, live checker
0212bd01...60000 read-only untouched).

Method (lane243): scratch stacked checker = live + dts-discovery +
pdc-stock-form + irq-trigger-stock-none-warn; A71-final22 must stay
(84,0,42) rc0; run over all 27 Silicium sister DSDTs; classify every
remaining FAIL.

VERDICT: no patchable wrong-scope/stock-form false-positive class proven.
Remaining FAILs over 27 sisters: 1525 lines =
  genuine        127 = iasl36 + cls-format14 + overlap-genuine-window77
  wrong-DT-scope 1210 = irq-trigger939 + irq-complete211 + pdc-irq50
                          + overlap-reserved-partial10
  placeholder    159 = overlap131 + overlap-reserved28 (sentinel windows
                          0x11111111/0x33333333/0x88888888/0xdeadbeef in DSL bytes)
  A71-scope       29 = psub25 + moorea-namepath4
Two stock-form candidates examined and rejected with byte proof:
  (a) macro-first stock interrupts <IRQ_TYPE_NONE N IRQ_TYPE_NONE>
      (sdhc_1 641/644, sdhc_2 204/222 in sdmmagpie.dtsi): parser classes
      them other -> irq-complete falls back to mainline source (25 SDC
      FAIL lines). Stock and mainline expected sets are numerically
      identical {641,644}/{204,222}; DSL missing/extra are genuine vs
      both. Macro-first parser patch changes zero summaries (proven).
  (b) stock DT set not following sdmmagpie.dtsi #includes (25 files):
      all 75 remaining irq-trigger SPIs are IRQ_TYPE_LEVEL_HIGH in the
      included stock bytes (agree mainline), and enabling all includes
      moves final22 (84,0,42)->(87,0,39) and worsens surya 102->104.
No patch drafted (census stays 86). Fuzz Random(0xB244) on mutated
scratch DSL copies (descriptor/cls parse, never raise, <=2s/case);
--seed flips first malformed case -> FAIL rc1. Scratch
tmp/phase-stability-244/ cleaned + verified absent. No compiles.
"""
import collections
import hashlib
import importlib.util
import pathlib
import random
import re
import shutil
import subprocess
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-stability-244"
U = pathlib.Path("/home/signalss/a71/uefi/Silicium-ACPI")
SEED = 0xB244
NCASES = 12
LIVE_PIN = (63925, "0212bd017288f29bfb947fe08f47247b1e9f41cb57bbf655d0668dbc05060000")
WARN_PIN = (1523, "3c6914942d001bc5377c32357e9eec294b05eb7ec9965f7301c4e451bf21b26d")
STK2_PIN = (66043, "3f73ca9d57b77064f4870c9437ea7ad06712a563f432cdfe52fae5e77e5abdbb")
STK3_PIN = (66876, "e39f0a22ddc41a4231be6ae101ea03840c3f7c9c99f0f7aaefe3c550410509bd")
F22_PIN = (163936, "78916ab5431873ca38c8a60c19d83e997896ab8ffd5dbc9d3619393013dfcd45")
PLACEHOLDER_BASES = ("0x11111111", "0x33333333", "0x88888888", "0xdeadbeef")

# (summary, per-FAIL-id) per sister under stacked checker (lane244 census).
EXP = {
    "LG/caymanslm": ((42, 83, 114), {"cls-format": 1, "iasl": 2, "irq-complete": 12, "irq-trigger": 53, "overlap": 13, "overlap-reserved": 1, "psub": 1}),
    "LG/mh2": ((46, 100, 203), {"cls-format": 1, "iasl": 2, "irq-complete": 10, "irq-trigger": 58, "overlap": 25, "overlap-reserved": 3, "psub": 1}),
    "Lenovo/9707f": ((8, 6, 8), {"iasl": 1, "irq-complete": 1, "pdc-irq": 3, "psub": 1}),
    "Lenovo/j706f": ((8, 3, 3), {"pdc-irq": 3}),
    "Nothing/pong": ((7, 9, 8), {"iasl": 1, "irq-complete": 4, "pdc-irq": 3, "psub": 1}),
    "Nothing/spacewar": ((7, 9, 8), {"iasl": 1, "irq-complete": 4, "pdc-irq": 3, "psub": 1}),
    "OnePlus/aston": ((9, 11, 16), {"iasl": 1, "irq-complete": 6, "pdc-irq": 3, "psub": 1}),
    "OnePlus/kebab": ((8, 6, 9), {"iasl": 1, "irq-complete": 1, "pdc-irq": 3, "psub": 1}),
    "OnePlus/lemonade": ((24, 91, 176), {"cls-format": 1, "iasl": 1, "irq-complete": 15, "irq-trigger": 64, "overlap": 5, "overlap-reserved": 2, "pdc-irq": 2, "psub": 1}),
    "Realme/bitra": ((7, 9, 8), {"iasl": 1, "irq-complete": 4, "pdc-irq": 3, "psub": 1}),
    "Samsung/a52q": ((62, 103, 113), {"cls-format": 1, "iasl": 2, "irq-complete": 14, "irq-trigger": 71, "overlap": 11, "overlap-reserved": 3, "psub": 1}),
    "Samsung/a52sxq": ((39, 95, 190), {"cls-format": 1, "iasl": 2, "irq-complete": 15, "irq-trigger": 65, "overlap": 6, "overlap-reserved": 3, "pdc-irq": 2, "psub": 1}),
    "Samsung/r9qb2": ((9, 5, 7), {"irq-complete": 1, "pdc-irq": 3, "psub": 1}),
    "Xiaomi/alioth": ((27, 76, 136), {"cls-format": 1, "iasl": 1, "irq-complete": 6, "irq-trigger": 64, "overlap": 1, "overlap-reserved": 1, "pdc-irq": 1, "psub": 1}),
    "Xiaomi/cepheus": ((44, 99, 200), {"cls-format": 1, "iasl": 2, "irq-complete": 9, "irq-trigger": 58, "overlap": 24, "overlap-reserved": 4, "psub": 1}),
    "Xiaomi/fog": ((2, 5, 18), {"iasl": 1, "pdc-irq": 3, "psub": 1}),
    "Xiaomi/lisa": ((36, 95, 191), {"iasl": 2, "irq-complete": 17, "irq-trigger": 65, "overlap": 6, "overlap-reserved": 2, "pdc-irq": 2, "psub": 1}),
    "Xiaomi/miatoll": ((63, 102, 107), {"cls-format": 1, "iasl": 2, "irq-complete": 14, "irq-trigger": 71, "overlap": 11, "overlap-reserved": 2, "psub": 1}),
    "Xiaomi/nabu": ((44, 99, 203), {"cls-format": 1, "iasl": 2, "irq-complete": 9, "irq-trigger": 58, "overlap": 24, "overlap-reserved": 4, "psub": 1}),
    "Xiaomi/pipa": ((40, 104, 206), {"cls-format": 1, "iasl": 2, "irq-complete": 14, "irq-trigger": 58, "overlap": 21, "overlap-reserved": 4, "pdc-irq": 3, "psub": 1}),
    "Xiaomi/renoir": ((25, 93, 149), {"cls-format": 1, "iasl": 1, "irq-complete": 13, "irq-trigger": 62, "overlap": 11, "overlap-reserved": 2, "pdc-irq": 2, "psub": 1}),
    "Xiaomi/spes": ((2, 5, 14), {"iasl": 1, "pdc-irq": 3, "psub": 1}),
    "Xiaomi/surya": ((92, 102, 105), {"cls-format": 1, "iasl": 2, "irq-complete": 13, "irq-trigger": 67, "moorea-namepath": 4, "overlap": 13, "overlap-reserved": 2}),
    "Xiaomi/tapas": ((2, 5, 14), {"iasl": 1, "pdc-irq": 3, "psub": 1}),
    "Xiaomi/vayu": ((46, 99, 204), {"cls-format": 1, "iasl": 2, "irq-complete": 10, "irq-trigger": 58, "overlap": 24, "overlap-reserved": 3, "psub": 1}),
    "Xiaomi/venus": ((26, 102, 212), {"cls-format": 1, "iasl": 1, "irq-complete": 15, "irq-trigger": 67, "overlap": 13, "overlap-reserved": 2, "pdc-irq": 2, "psub": 1}),
    "ZTE/nx729j": ((7, 9, 8), {"iasl": 1, "irq-complete": 4, "pdc-irq": 3, "psub": 1}),
}


def pin(p):
    return (p.stat().st_size, hashlib.sha256(p.read_bytes()).hexdigest()) if p.is_file() else None


def apply_patch(work, patch_path, reverse=False):
    cmd = ["nice", "-n", "10", "patch", "-p1", "--fuzz=0", "-d", str(work), "-i", str(patch_path)]
    if reverse:
        cmd.insert(4, "-R")
    return subprocess.run(cmd, capture_output=True, text=True, timeout=60)


def run_checker(checker, dsl, extra=()):
    # Retry only on checker's own 2s iasl timeout (borderline on large
    # sister DSLs, e.g. pipa: timeout collapses errors+warnings+remarks
    # lines into one FAIL). Deterministic completed-iasl output pinned.
    for _attempt in range(8):
        r = subprocess.run(["nice", "-n", "10", "timeout", "300", "python3", str(checker), *extra, str(dsl)],
                           cwd=ROOT, capture_output=True, text=True, timeout=360)
        out = r.stdout + r.stderr
        if "iasl compile failed to run within 2s" not in out:
            break
    m = re.search(r"SUMMARY pass=(\d+) fail=(\d+) warn=(\d+)", out)
    summ = tuple(int(x) for x in m.groups()) if m else None
    ids = dict(sorted(collections.Counter(
        l.split()[1] for l in out.splitlines() if l.startswith("FAIL ") and len(l.split()) > 1).items()))
    return r.returncode, summ, ids, out


def main():
    t0 = time.time()
    seed_mode = "--seed" in sys.argv[1:]
    fails = []
    SCRATCH.mkdir(parents=True, exist_ok=True)
    cleanup_done = False
    try:
        # --- Pins + census ---
        live_pin = pin(ROOT / "scripts/check-acpi.py")
        warn_pin = pin(ROOT / "patches/check-acpi-irq-trigger-stock-none-warn.patch")
        patch_count = len(list((ROOT / "patches").glob("*.patch")))
        print(f"PIN live={live_pin} expect={LIVE_PIN} warnPatch={warn_pin} patches={patch_count} expect=86")
        if live_pin != LIVE_PIN or warn_pin != WARN_PIN or patch_count != 86:
            fails.append("pin/census drift (live checker read-only, census 86 = warn patch landed, no 244 patch)")

        # --- Stacked scratch checker + warn forward/reverse replay ---
        stk = SCRATCH / "stk"
        (stk / "scripts").mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / "scripts/check-acpi.py", stk / "scripts/check-acpi.py")
        r1 = apply_patch(stk, ROOT / "patches/check-acpi-dts-discovery.patch")
        r2 = apply_patch(stk, ROOT / "patches/check-acpi-pdc-stock-form.patch")
        stkf = stk / "scripts/check-acpi.py"
        print(f"STK244 dts rc={r1.returncode} pdc rc={r2.returncode} pin={pin(stkf)} expect={STK2_PIN}")
        if r1.returncode != 0 or r2.returncode != 0 or pin(stkf) != STK2_PIN:
            fails.append("stk244 two-patch stack drift")
        rf = apply_patch(stk, ROOT / "patches/check-acpi-irq-trigger-stock-none-warn.patch")
        fwd_pin = pin(stkf)
        rr = apply_patch(stk, ROOT / "patches/check-acpi-irq-trigger-stock-none-warn.patch", reverse=True)
        rev_pin = pin(stkf)
        rf2 = apply_patch(stk, ROOT / "patches/check-acpi-irq-trigger-stock-none-warn.patch")
        print(f"STK244 warn fwd rc={rf.returncode} pin={fwd_pin} rev rc={rr.returncode} back={rev_pin} refwd rc={rf2.returncode} expect={STK3_PIN}")
        if rf.returncode != 0 or fwd_pin != STK3_PIN or rr.returncode != 0 or rev_pin != STK2_PIN or rf2.returncode != 0:
            fails.append("stk244 warn forward/reverse proof drift")

        # --- A71-final22 ---
        tree = SCRATCH / "f22"
        (tree / "acpi/merged9").mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / "acpi/merged9/a71-merged9.dsl", tree / "acpi/merged9/a71-merged9.dsl")
        for pn in ("merged10-gpu0-crs-v2.patch", "merged10-timer-watchdog.patch"):
            apply_patch(tree, ROOT / "patches" / pn)
        f22 = tree / "acpi/merged9/a71-merged9.dsl"
        rc_f, sm_f, _ids_f, out_f = run_checker(stkf, f22)
        print(f"FINAL22 rc={rc_f} summ={sm_f} pin={pin(f22)} expect=(84,0,42) rc0")
        if rc_f != 0 or sm_f != (84, 0, 42) or pin(f22) != F22_PIN:
            fails.append("final22 drift under stacked checker")

        # --- All 27 sisters ---
        present = sorted(str(p.relative_to(U / "Platforms"))[:-len("/Decompiled/DSDT.dsl")]
                         for p in (U / "Platforms").rglob("Decompiled/DSDT.dsl"))
        print(f"SISTER244 configs={len(present)} expect={len(EXP)}")
        if present != sorted(EXP):
            fails.append(f"sister244 config-set drift {present}")
        outs = {}
        for nm in sorted(EXP):
            extra = ("--moorea", str(U / "Silicon/Qualcomm/Moorea")) if nm == "Xiaomi/surya" else ()
            rc, sm, ids, out = run_checker(stkf, U / "Platforms" / nm / "Decompiled/DSDT.dsl", extra)
            outs[nm] = out
            exp_sm, exp_ids = EXP[nm]
            print(f"SISTER244 {nm} rc={rc} summ={sm} ids={ids}")
            if rc != 1 or sm != exp_sm or ids != exp_ids:
                fails.append(f"sister244 {nm} drift summ={sm} ids={ids}")

        # --- Classification aggregation (every remaining FAIL line) ---
        spec = importlib.util.spec_from_file_location("chk244", stkf)
        M = importlib.util.module_from_spec(spec); spec.loader.exec_module(M)
        stock_files = M.default_stock_dts(ROOT)
        sflags = {}
        for n in M.parse_dt_nodes(stock_files):
            for e in n["irq_entries"]:
                if e["num"] is not None and e["kind"] == "gic-spi":
                    sflags.setdefault(e["num"], set()).add(e["flags"])
        tot = collections.Counter()
        trig_sub = collections.Counter()
        trig_spis = set()
        ic_sub = collections.Counter()
        pdc_sub = collections.Counter()
        for nm, out in outs.items():
            for l in out.splitlines():
                if not l.startswith("FAIL "):
                    continue
                fid = l.split()[1] if len(l.split()) > 1 else "?"
                tot[fid] += 1
                if fid == "irq-trigger":
                    if "trigger mismatches=" in l:
                        trig_sub["summary"] += 1
                    else:
                        m = re.search(r"ACPI-(\d+)", l)
                        spi = int(m.group(1)) - 32 if m else -1
                        trig_spis.add(spi)
                        trig_sub["stock-level-agree" if sflags.get(spi) == {4} else "stock-absent-parsed"] += 1
                elif fid == "irq-complete":
                    kind = "missing" if " missing-" in l else "extra"
                    srcm = re.search(r"source-set=([^\s]+)", l)
                    ic_sub[(srcm.group(1) if srcm else "?", kind)] += 1
                    if "_SB.SDC1" in l or "_SB.SDC2" in l:
                        ic_sub[("SDC-input-fallback", kind)] += 1
                elif fid == "pdc-irq":
                    m = re.search(r"expected ACPI-(\d+)", l)
                    pdc_sub[m.group(1) if m else "?"] += 1
                elif fid == "overlap":
                    tot["overlap-placeholder" if any(b in l for b in PLACEHOLDER_BASES) else "overlap-genuine"] += 1
                elif fid == "overlap-reserved":
                    tot["ovres-placeholder" if any(b in l for b in PLACEHOLDER_BASES) else "ovres-partial-plain"] += 1
        exp_ic = {("input:sm7150.dtsi", "missing"): 38, ("input:sm7150.dtsi", "extra"): 16,
                  ("stock:sdmmagpie.dtsi", "missing"): 32, ("stock:sdmmagpie.dtsi", "extra"): 29,
                  ("stock:sdmmagpie-usb.dtsi", "missing"): 15, ("stock:sdmmagpie-usb.dtsi", "extra"): 24,
                  ("stock:sdmmagpie-camera.dtsi", "missing"): 27, ("stock:sdmmagpie-camera.dtsi", "extra"): 30,
                  ("SDC-input-fallback", "missing"): 18, ("SDC-input-fallback", "extra"): 7}
        exp_tot = {"iasl": 36, "cls-format": 14, "irq-trigger": 939, "irq-complete": 211,
                   "pdc-irq": 50, "overlap": 208, "overlap-reserved": 38, "psub": 25,
                   "moorea-namepath": 4, "overlap-placeholder": 131, "overlap-genuine": 77,
                   "ovres-placeholder": 28, "ovres-partial-plain": 10}
        print(f"CLASS244 totals={ {k: tot[k] for k in sorted(exp_tot)} }")
        print(f"CLASS244 trigger-sub={dict(trig_sub)} distinctSPIs={len(trig_spis)}")
        print(f"CLASS244 irq-complete-sub={dict(sorted((str(k), v) for k, v in ic_sub.items()))}")
        print(f"CLASS244 pdc-sub={dict(sorted(pdc_sub.items()))}")
        if any(tot[k] != v for k, v in exp_tot.items()) or dict(trig_sub) != {"summary": 19, "stock-absent-parsed": 916, "stock-level-agree": 4} \
                or dict(ic_sub) != exp_ic or dict(pdc_sub) != {"518": 13, "520": 19, "521": 18} \
                or len(trig_spis) != 75:
            fails.append("class244 aggregation drift vs pinned table")
        print("CLASS244-TABLE genuine=127(iasl36+cls14+overlap-genuine77) wrong-DT-scope=1210(trigger939+complete211+pdc50+ovres-partial10) "
              "placeholder=159(overlap131+ovres28) A71-scope=29(psub25+moorea-namepath4) total=1525")

        # Placeholder semantics from DSL bytes (surya RFS0/TREE sentinel windows).
        surya_txt = (U / "Platforms/Xiaomi/surya/Decompiled/DSDT.dsl").read_text(errors="ignore")
        ph_toks = ["0x88888888", "0x99999999", "0x11111111", "0x22222222", "0x33333333", "0x44444444", "0xDEADBEEF", "0xBEEFDEAD"]
        ph_ok = all(t in surya_txt for t in ph_toks)
        print(f"CLASS244 placeholder-bytes surya tokensOK={ph_ok} tokens={ph_toks}")
        if not ph_ok:
            fails.append("class244 surya placeholder byte tokens drift")

        # --- Candidate (a): macro-first stock form ---
        combo = pathlib.Path("/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/qcom")
        stock_txt = (combo / "sdmmagpie.dtsi").read_text(errors="ignore")
        ml_txt = pathlib.Path("/home/signalss/a71-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi").read_text(errors="ignore")
        macro_spis = sorted(re.findall(r"<IRQ_TYPE_NONE (\d+) IRQ_TYPE_NONE>", stock_txt))
        ml_ok = all(s in ml_txt for s in ("<GIC_SPI 641 IRQ_TYPE_LEVEL_HIGH>", "<GIC_SPI 644 IRQ_TYPE_LEVEL_HIGH>",
                                          "<GIC_SPI 204 IRQ_TYPE_LEVEL_HIGH>", "<GIC_SPI 222 IRQ_TYPE_LEVEL_HIGH>"))
        trig_macro_lines = sum(1 for out in outs.values() for l in out.splitlines()
                               if l.startswith("FAIL irq-trigger") and any(f"ACPI-{int(s) + 32}" in l for s in macro_spis))
        print(f"CAND-A macro-first stockSPIs={macro_spis} mainlineSameSPIsLEVEL={ml_ok} sisterTriggerFAILlines-on-those={trig_macro_lines}")
        if macro_spis != ["204", "222", "641", "644"] or not ml_ok or trig_macro_lines != 0:
            fails.append("cand-a macro-first byte proof drift")
        # Experimental parser patch in scratch: summaries must be identical.
        macro_dir = SCRATCH / "macro/scripts"
        macro_dir.mkdir(parents=True, exist_ok=True)
        _old = ('                    elif ctrl in pdc_labels:\n'
                '                        kind, num, rest = "pdc", parse_int(toks[0]), toks[1:]')
        _new = ('                    elif not ctrl and len(toks) >= 2 and toks[0] == "IRQ_TYPE_NONE" and parse_int(toks[1]) is not None:\n'
                '                        kind, num, rest = "gic-spi", parse_int(toks[1]), toks[2:]\n'
                '                    elif ctrl in pdc_labels:\n'
                '                        kind, num, rest = "pdc", parse_int(toks[0]), toks[1:]')
        _mtxt = stkf.read_text(errors="replace")
        if _mtxt.count(_old) != 1:
            fails.append("cand-a macro patch anchor count drift")
        else:
            macro_chk = macro_dir / "check-acpi.py"
            macro_chk.write_text(_mtxt.replace(_old, _new))
            _rcm1, _smm1, _idm1, _outm1 = run_checker(macro_chk, f22)
            _rcm2, _smm2, _idm2, _outm2 = run_checker(macro_chk, U / "Platforms/Xiaomi/surya/Decompiled/DSDT.dsl",
                                                      ("--moorea", str(U / "Silicon/Qualcomm/Moorea")))
            _sdc_m = "source-set=stock:sdmmagpie.dtsi" in _outm1 and any(
                "irq-complete _SB.SDC2" in l for l in _outm1.splitlines())
            print(f"CAND-A macro-patch final22 rc={_rcm1} summ={_smm1} surya rc={_rcm2} summ={_smm2} sdcSourceFlip={_sdc_m} (expect identical summaries, tag only)")
            if _rcm1 != 0 or _smm1 != (84, 0, 42) or _rcm2 != 1 or _smm2 != (92, 102, 105) or not _sdc_m:
                fails.append("cand-a macro patch zero-delta proof drift")
        print("CAND-A-ADJUDICATION macro-first=stock-form-parser-gap proven, FAILs genuine vs stock+mainline identical sets, zero-delta -> NOT a false-positive class, no patch")

        # --- Candidate (b): following sdmmagpie #includes into stock set ---
        incs = []
        for n in re.findall(r'#include "([^"]+\.dtsi)"', stock_txt):
            if n not in incs and (combo / n).is_file():
                incs.append(n)
        if "sdmmagpie.dtsi" not in incs:
            incs.insert(0, "sdmmagpie.dtsi")
        raw_flags = collections.defaultdict(set)
        for n in incs:
            text = M.blank_comments((combo / n).read_text(errors="ignore"))
            for m in re.finditer(r"interrupts(?:-extended)?\s*=\s*((?:<[^>]*>\s*,?\s*)+);", text, re.S):
                for grp in re.findall(r"<([^>]*)>", m.group(1)):
                    toks = grp.split()
                    cand = fl = None
                    if "GIC_SPI" in toks:
                        i = toks.index("GIC_SPI")
                        cand = int(toks[i + 1]) if i + 1 < len(toks) and toks[i + 1].isdigit() else None
                        fl = " ".join(toks[i + 2:])
                    elif toks and toks[0] == "IRQ_TYPE_NONE" and len(toks) > 1 and toks[1].isdigit():
                        cand, fl = int(toks[1]), " ".join(toks[2:])
                    elif toks and toks[0] in ("0", "1") and len(toks) > 1 and toks[1].isdigit():
                        cand, fl = int(toks[1]), " ".join(toks[2:])
                    if cand in trig_spis and fl is not None:
                        raw_flags[cand].add(M.dt_flags_value(fl))
        all_level = all(raw_flags.get(s) == {4} for s in trig_spis)
        print(f"CAND-B includes={len(incs)} triggerSPIs={len(trig_spis)} allLEVEL_HIGH-in-full-stock={all_level}")
        if len(incs) != 25 or not all_level:
            fails.append("cand-b full-stock byte scan drift")
        _allargs = []
        for n in incs:
            _allargs += ["--stock-dts", str(combo / n)]
        _rca1, _sma1, _ida1, _oa1 = run_checker(stkf, f22, tuple(_allargs))
        _rca2, _sma2, _ida2, _oa2 = run_checker(stkf, U / "Platforms/Xiaomi/surya/Decompiled/DSDT.dsl",
                                                ("--moorea", str(U / "Silicon/Qualcomm/Moorea")) + tuple(_allargs))
        print(f"CAND-B all-includes final22 rc={_rca1} summ={_sma1} expect=(87,0,39)-changed surya rc={_rca2} summ={_sma2} expect=(94,104,101)-worse")
        if _sma1 != (87, 0, 39) or _rca1 != 0 or _sma2 != (94, 104, 101):
            fails.append("cand-b all-includes empirical drift")
        print("CAND-B-ADJUDICATION include-expansion=full-stock-agrees-LEVEL_HIGH(zero trigger relief)+final22-moved -> NOT patchable under final22-unchanged, no patch")

        # --- Fuzz mutated scratch DSL copies ---
        rng = random.Random(SEED)
        src_text = (U / "Platforms/Xiaomi/surya/Decompiled/DSDT.dsl").read_text(errors="ignore")
        classes = ["truncate", "byteflip", "line-delete", "garbage"]
        rows = []
        flipped = False
        for ci in range(NCASES):
            caseid = f"case{ci:02d}"
            cls = classes[ci % 4]
            data = bytearray(src_text.encode(errors="ignore"))
            if cls == "truncate" and data:
                data = data[:rng.randrange(len(data))]
            elif cls == "byteflip" and data:
                for _ in range(8):
                    data[rng.randrange(len(data))] ^= 0xFF
            elif cls == "line-delete":
                lines = bytes(data).decode(errors="ignore").splitlines()
                if lines:
                    del lines[rng.randrange(len(lines))]
                data = bytearray("\n".join(lines).encode(errors="ignore"))
            elif cls == "garbage":
                data = bytearray(rng.randbytes(1024))
            mutant = SCRATCH / f"{caseid}.dsl"
            mutant.write_bytes(bytes(data))
            t1 = time.time()
            try:
                txt = M.blank_comments(mutant.read_text(errors="ignore"))
                verdict = "parse-ok" if (M.dsl_descriptors(txt) or M.parse_cls(txt)) else "parse-malformed"
            except Exception as e:  # must never happen
                verdict = f"CRASH:{type(e).__name__}"
            dt = time.time() - t1
            if dt > 2.0:
                fails.append(f"fuzz {caseid} wall {dt:.2f}s > 2s")
            if verdict.startswith("CRASH"):
                fails.append(f"fuzz {caseid} crash {verdict}")
            if seed_mode and not flipped and verdict == "parse-malformed":
                flipped = True
                print(f"SEED-FLIP asserted {caseid} parse-malformed == parse-ok -> FAIL required")
                fails.append(f"SEED expectation-flip: asserted {caseid} malformed parse-ok (actual malformed)")
                verdict = "parse-ok"
            rows.append((caseid, cls, verdict))
            mutant.unlink(missing_ok=True)
        print(f"FUZZ-SUMMARY cases={NCASES} seed=0x{SEED:X} rows={rows}")

        # --- Cleanup + live-pin recheck ---
        shutil.rmtree(SCRATCH, ignore_errors=True)
        cleanup_done = True
        print(f"CLEANUP scratchAbsent={not SCRATCH.exists()}")
        if SCRATCH.exists():
            fails.append("scratch cleanup verify failed")
        print(f"LIVE-END pin={pin(ROOT / 'scripts/check-acpi.py')} expect={LIVE_PIN}")
        if pin(ROOT / "scripts/check-acpi.py") != LIVE_PIN:
            fails.append("live checker mutated during run")

        wall = time.time() - t0
        print(f"WALL {wall:.1f}s")
        if wall > 600:
            fails.append(f"wall {wall:.1f}s > 600s")
        if fails:
            for f in fails:
                print(f"FAIL: {f}")
            print(f"RESULT FAIL ({len(fails)} failures)")
            return 1
        print("VERDICT244 no-patch-proven census86 final22(84,0,42) class=genuine127/wrong-scope1210/placeholder159/A71-scope29 macro-first+include-expansion rejected-with-byte-proof")
        print("RESULT PASS")
        return 0
    finally:
        if not cleanup_done:
            shutil.rmtree(SCRATCH, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main())
