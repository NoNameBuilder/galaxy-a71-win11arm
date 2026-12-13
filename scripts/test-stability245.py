#!/usr/bin/env python3
"""STABILITY245 harness (stdlib only): attempt wrong-DT-scope checker fix
classified lane244 (1210 of 1525 sister FAILs wrong-DT-scope, census 86,
A71-final22 (84,0,42) rc0). Method (lane244): scratch stacked checker =
live + dts-discovery + pdc-stock-form + irq-trigger-stock-none-warn;
per-config stock-DT scope selection attempted ONLY where lane243/244
evidence pins the exact correct DT file per sister config.

VERDICT245: REJECT (no patches/check-acpi-dts-scope.patch; census stays
86). Byte proof, measured on scratch stacked checker:
  Pinned-only case is identity: lane243 DEEP241-CLASSIFY pins exactly one
  config ("surya(sm7150-true-DT)", token count 243:1 / 244:0; every other
  SoC token sm7325/sm8250/sm8350/sm8450/sm8550/sm8150 count==0 in both
  stability243+244 texts). Surya explicit default-set selection
  (sm7150.dtsi+a71.dts+r07 overlay+3x sdmmagpie stock) == baseline
  (92,102,105) bit-exact: FAIL delta 0. Singular-file selection for the
  same pinned config (sm7150.dtsi only, stock off) WORSENS surya
  102->103 FAIL (irq-trigger 67->73). Correct scope is a set
  (SoC+board+overlay+stock), never the singular "exact DT file".
  PSUB-digit auto-selection is wrong/absent: 9/27 sisters have no
  mainline sm<PSUB>.dtsi (caymanslm 0850, a52q/miatoll 7180, a52sxq/lisa
  7280, fog/spes/tapas 6225, renoir 7350); spacewar PSUB=MTP08450 selects
  sm8450 but tree board bytes say compatible=qcom,sm7325 model="Nothing
  Phone (1)" (sm7325-nothing-spacewar.dts). Measured PSUB-singular +
  stock-off: surya 102->103, kebab 6->13, venus 102->115 FAILs (worse);
  spacewar 9->7 with WRONG sm8450 DT (FAIL-count is not correctness).
  Board-codename sets (tree-pinned, NOT lane243/244-pinned): spacewar
  board+sm7325 9->2 (iasl+psub only remain) but pipa board+sm8250
  104->111 FAILs WORSE (irq-trigger 58->69). Checker has no config-id
  input (path/PSUB keying breaks on copied DSL / AML temp disasm) and
  never follows #include (1 textual hit, a comment) or /delete-node/,
  so per-name singular/closure sets are incomplete by construction.
  Zero-A71-delta gate fails for every non-default selection on
  FINAL22: singular+stock-off (73,3,52) rc1, board+overlay+stock-off
  (80,3,43) rc1, singular+stock-kept (78,0,50) tuple changed. A patch
  preserving A71 must special-case SEC07150->current default set =
  no-op for A71 while encoding unpinned/wrong maps for sisters: unsafe.
Fuzz Random(0xB245) on mutated scratch DSL copies (descriptor/cls
parse, never raise, <=2s/case); --seed flips first malformed case ->
FAIL rc1. Scratch tmp/phase-stability-245/ cleaned + verified absent.
No compiles, live checker read-only untouched (0212bd01...60000).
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
SCRATCH = ROOT / "tmp/phase-stability-245"
U = pathlib.Path("/home/signalss/a71/uefi/Silicium-ACPI")
ML = pathlib.Path("/home/signalss/a71-mainline/arch/arm64/boot/dts/qcom")
AND = pathlib.Path("/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/qcom")
OVL = "/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r07.dts"
SEED = 0xB245
NCASES = 12
LIVE_PIN = (63925, "0212bd017288f29bfb947fe08f47247b1e9f41cb57bbf655d0668dbc05060000")
WARN_PIN = (1523, "3c6914942d001bc5377c32357e9eec294b05eb7ec9965f7301c4e451bf21b26d")
STK2_PIN = (66043, "3f73ca9d57b77064f4870c9437ea7ad06712a563f432cdfe52fae5e77e5abdbb")
STK3_PIN = (66876, "e39f0a22ddc41a4231be6ae101ea03840c3f7c9c99f0f7aaefe3c550410509bd")
F22_PIN = (163936, "78916ab5431873ca38c8a60c19d83e997896ab8ffd5dbc9d3619393013dfcd45")
STOCK3 = (str(AND / "sdmmagpie.dtsi"), str(AND / "sdmmagpie-usb.dtsi"), str(AND / "sdmmagpie-camera.dtsi"))
DEFAULT_SET = ("--dts", str(ML / "sm7150.dtsi"), "--dts", str(ML / "sm7150-samsung-a71.dts"),
               "--dts", OVL, "--stock-dts", STOCK3[0], "--stock-dts", STOCK3[1], "--stock-dts", STOCK3[2])

# Lane244 census (before-counts) for named sisters attempted here.
BASE244 = {
    "Xiaomi/surya": ((92, 102, 105), {"cls-format": 1, "iasl": 2, "irq-complete": 13, "irq-trigger": 67, "moorea-namepath": 4, "overlap": 13, "overlap-reserved": 2}),
    "Samsung/a52sxq": ((39, 95, 190), {"cls-format": 1, "iasl": 2, "irq-complete": 15, "irq-trigger": 65, "overlap": 6, "overlap-reserved": 3, "pdc-irq": 2, "psub": 1}),
    "Nothing/spacewar": ((7, 9, 8), {"iasl": 1, "irq-complete": 4, "pdc-irq": 3, "psub": 1}),
    "OnePlus/kebab": ((8, 6, 9), {"iasl": 1, "irq-complete": 1, "pdc-irq": 3, "psub": 1}),
    "Xiaomi/spes": ((2, 5, 14), {"iasl": 1, "pdc-irq": 3, "psub": 1}),
    "Xiaomi/venus": ((26, 102, 212), {"cls-format": 1, "iasl": 1, "irq-complete": 15, "irq-trigger": 67, "overlap": 13, "overlap-reserved": 2, "pdc-irq": 2, "psub": 1}),
    "Xiaomi/pipa": ((40, 104, 206), {"cls-format": 1, "iasl": 2, "irq-complete": 14, "irq-trigger": 58, "overlap": 21, "overlap-reserved": 4, "pdc-irq": 3, "psub": 1}),
}
# Measured candidate after-counts (scratch stacked checker, this lane).
CAND = {
    "S2pinned-surya-defaultset": ("Xiaomi/surya", DEFAULT_SET, (92, 102, 105)),
    "S1surya-singular-stockoff": ("Xiaomi/surya", ("--dts", str(ML / "sm7150.dtsi"), "--stock-dts", "off"), (89, 103, 105)),
    "S1spacewar-psub8450": ("Nothing/spacewar", ("--dts", str(ML / "sm8450.dtsi"), "--stock-dts", "off"), (12, 7, 3)),
    "S1kebab-psub8250": ("OnePlus/kebab", ("--dts", str(ML / "sm8250.dtsi"), "--stock-dts", "off"), (6, 13, 10)),
    "S1venus-psub8350": ("Xiaomi/venus", ("--dts", str(ML / "sm8350.dtsi"), "--stock-dts", "off"), (49, 115, 177)),
    "S3spacewar-board7325": ("Nothing/spacewar", ("--dts", str(ML / "sm7325-nothing-spacewar.dts"), "--dts", str(ML / "sm7325.dtsi"), "--stock-dts", "off"), (2, 2, 21)),
    "S3pipa-board8250": ("Xiaomi/pipa", ("--dts", str(ML / "sm8250-xiaomi-pipa.dts"), "--dts", str(ML / "sm8250.dtsi"), "--stock-dts", "off"), (41, 111, 189)),
}
NO_DTSI = ["LG/caymanslm", "Samsung/a52q", "Samsung/a52sxq", "Xiaomi/fog", "Xiaomi/lisa",
           "Xiaomi/miatoll", "Xiaomi/renoir", "Xiaomi/spes", "Xiaomi/tapas"]


def pin(p):
    return (p.stat().st_size, hashlib.sha256(p.read_bytes()).hexdigest()) if p.is_file() else None


def apply_patch(work, patch_path, reverse=False):
    cmd = ["nice", "-n", "10", "patch", "-p1", "--fuzz=0", "-d", str(work), "-i", str(patch_path)]
    if reverse:
        cmd.insert(4, "-R")
    return subprocess.run(cmd, capture_output=True, text=True, timeout=60)


def run_checker(checker, dsl, extra=()):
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
        scope_absent = not (ROOT / "patches/check-acpi-dts-scope.patch").exists()
        print(f"PIN live={live_pin} expect={LIVE_PIN} warnPatch={warn_pin} patches={patch_count} expect=86 scopePatchAbsent={scope_absent}")
        if live_pin != LIVE_PIN or warn_pin != WARN_PIN or patch_count != 86 or not scope_absent:
            fails.append("pin/census drift (live read-only, census 86 = no 245 patch landed)")

        # --- Stacked scratch checker + warn forward/reverse replay (lane244 method) ---
        stk = SCRATCH / "stk"
        (stk / "scripts").mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / "scripts/check-acpi.py", stk / "scripts/check-acpi.py")
        r1 = apply_patch(stk, ROOT / "patches/check-acpi-dts-discovery.patch")
        r2 = apply_patch(stk, ROOT / "patches/check-acpi-pdc-stock-form.patch")
        stkf = stk / "scripts/check-acpi.py"
        print(f"STK245 dts rc={r1.returncode} pdc rc={r2.returncode} pin={pin(stkf)} expect={STK2_PIN}")
        if r1.returncode != 0 or r2.returncode != 0 or pin(stkf) != STK2_PIN:
            fails.append("stk245 two-patch stack drift")
        rf = apply_patch(stk, ROOT / "patches/check-acpi-irq-trigger-stock-none-warn.patch")
        fwd_pin = pin(stkf)
        rr = apply_patch(stk, ROOT / "patches/check-acpi-irq-trigger-stock-none-warn.patch", reverse=True)
        rev_pin = pin(stkf)
        rf2 = apply_patch(stk, ROOT / "patches/check-acpi-irq-trigger-stock-none-warn.patch")
        print(f"STK245 warn fwd rc={rf.returncode} pin={fwd_pin} rev rc={rr.returncode} back={rev_pin} refwd rc={rf2.returncode} expect={STK3_PIN}")
        if rf.returncode != 0 or fwd_pin != STK3_PIN or rr.returncode != 0 or rev_pin != STK2_PIN or rf2.returncode != 0:
            fails.append("stk245 warn forward/reverse proof drift")

        # --- A71-final22 baseline + candidate zero-delta gate ---
        tree = SCRATCH / "f22"
        (tree / "acpi/merged9").mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / "acpi/merged9/a71-merged9.dsl", tree / "acpi/merged9/a71-merged9.dsl")
        for pn in ("merged10-gpu0-crs-v2.patch", "merged10-timer-watchdog.patch"):
            apply_patch(tree, ROOT / "patches" / pn)
        f22 = tree / "acpi/merged9/a71-merged9.dsl"
        rc_f, sm_f, _ids_f, _out_f = run_checker(stkf, f22)
        print(f"FINAL22 rc={rc_f} summ={sm_f} pin={pin(f22)} expect=(84,0,42) rc0")
        if rc_f != 0 or sm_f != (84, 0, 42) or pin(f22) != F22_PIN:
            fails.append("final22 drift under stacked checker")
        f22_cands = [
            ("singular+stockoff", ("--dts", str(ML / "sm7150.dtsi"), "--stock-dts", "off"), (73, 3, 52), 1),
            ("board+overlay+stockoff", ("--dts", str(ML / "sm7150.dtsi"), "--dts", str(ML / "sm7150-samsung-a71.dts"), "--dts", OVL, "--stock-dts", "off"), (80, 3, 43), 1),
            ("singular+stockkept", ("--dts", str(ML / "sm7150.dtsi"), "--stock-dts", STOCK3[0], "--stock-dts", STOCK3[1], "--stock-dts", STOCK3[2]), (78, 0, 50), 0),
        ]
        for label, extra, exp_sm, exp_rc in f22_cands:
            rc_c, sm_c, _ids_c, _o = run_checker(stkf, f22, extra)
            print(f"FINAL22-CAND {label} rc={rc_c} summ={sm_c} expect={exp_sm} rc{exp_rc} (zero-delta gate: tuple must stay (84,0,42))")
            if rc_c != exp_rc or sm_c != exp_sm or sm_c == (84, 0, 42):
                fails.append(f"final22 cand {label} drift summ={sm_c} (must move: rejection proof)")
        print("FINAL22-GATE every non-default selection moves A71 -> zero-delta condition unprovable for any scope-changing patch")

        # --- Named sister baselines (lane244 EXP, fast subset; pipa before = EXP pinned) ---
        def extra_for(nm):
            return ("--moorea", str(U / "Silicon/Qualcomm/Moorea")) if nm == "Xiaomi/surya" else ()
        for nm in ("Xiaomi/surya", "Samsung/a52sxq", "Nothing/spacewar", "OnePlus/kebab", "Xiaomi/spes", "Xiaomi/venus"):
            exp_sm, exp_ids = BASE244[nm]
            rc, sm, ids, _out = run_checker(stkf, U / "Platforms" / nm / "Decompiled/DSDT.dsl", extra_for(nm))
            print(f"BASE245 {nm} rc={rc} summ={sm} expect={exp_sm} ids={ids}")
            if rc != 1 or sm != exp_sm or ids != exp_ids:
                fails.append(f"base245 {nm} drift summ={sm} ids={ids}")
        print(f"BASE245 Xiaomi/pipa summ={BASE244['Xiaomi/pipa'][0]} (lane244 EXP before-count; base rerun skipped, S3 after measured below)")

        # --- Candidate selections: before/after FAIL deltas ---
        for label, (nm, extra, exp_sm) in sorted(CAND.items()):
            before = BASE244[nm][0]
            rc, sm, ids, _out = run_checker(stkf, U / "Platforms" / nm / "Decompiled/DSDT.dsl", extra_for(nm) + tuple(extra))
            print(f"CAND245 {label} {nm} before={before} after rc={rc} summ={sm} expect={exp_sm} ids={ids} FAILdelta={sm[1] - before[1]:+d}")
            if sm != exp_sm:
                fails.append(f"cand245 {label} drift summ={sm} expect={exp_sm}")
        print("CAND245-ADJUDICATION pinned-surya-defaultset delta0(identity) singular-surya +1FAIL "
              "psub kebab+7 venus+13 spacewar-2(wrong sm8450 DT) board7325 spacewar-7(unpinned-in-243/244) board8250 pipa+7FAIL")

        # --- Byte proof 1: lane243/244 pin census ---
        t243 = (ROOT / "scripts/test-stability243.py").read_text(errors="replace")
        t244 = (ROOT / "scripts/test-stability244.py").read_text(errors="replace")
        toks = {tok: (t243.count(tok), t244.count(tok)) for tok in
                ("sm7325", "sm8250", "sm8350", "sm8450", "sm8550", "sm8150", "sm7150-true-DT", "non-sm7150")}
        print(f"PIN245 lane243/244 token counts (243,244)={toks}")
        if any(toks[t] != (0, 0) for t in ("sm7325", "sm8250", "sm8350", "sm8450", "sm8550", "sm8150")) \
                or toks["sm7150-true-DT"] != (1, 0) or toks["non-sm7150"][0] < 1:
            fails.append("pin245 lane243/244 exact-DT pin census drift (only surya sm7150 pinned)")

        # --- Byte proof 2: PSUB census, no-mainline-dtsi set, spacewar contradiction ---
        psub_map, no_dtsi = {}, []
        for p in sorted((U / "Platforms").rglob("Decompiled/DSDT.dsl")):
            nm = str(p.relative_to(U / "Platforms"))[:-len("/Decompiled/DSDT.dsl")]
            m = re.search(r'PSUB\s*,\s*"([^"]+)"', p.read_text(errors="ignore"))
            code = m.group(1) if m else "?"
            psub_map[nm] = code
            if not (ML / f"sm{code[-4:]}.dtsi").is_file():
                no_dtsi.append(nm)
        sw_txt = (ML / "sm7325-nothing-spacewar.dts").read_text(errors="ignore")
        sw_ok = ('compatible = "nothing,spacewar", "qcom,sm7325"' in sw_txt
                 and 'model = "Nothing Phone (1)"' in sw_txt)
        pipa_txt = (ML / "sm8250-xiaomi-pipa.dts").read_text(errors="ignore")
        pipa_ok = 'compatible = "xiaomi,pipa", "qcom,sm8250"' in pipa_txt
        print(f"PSUB245 configs={len(psub_map)} noMainlineDtsi={sorted(no_dtsi)} expect={NO_DTSI}")
        print(f"PSUB245 spacewar PSUB={psub_map.get('Nothing/spacewar')} boardSm7325Bytes={sw_ok} pipaBoardBytes={pipa_ok}")
        if sorted(no_dtsi) != NO_DTSI or psub_map.get("Nothing/spacewar") != "MTP08450" or not sw_ok or not pipa_ok:
            fails.append("psub245 byte proof drift (9 absent + spacewar 8450-vs-sm7325 contradiction)")

        # --- Byte proof 3: parser closure limits (no #include follow, no /delete-node/) ---
        stk_txt = stkf.read_text(errors="replace")
        inc_hits = [l.strip()[:100] for l in stk_txt.splitlines() if "#include" in l]
        print(f"PARSE245 includeHits={len(inc_hits)} {inc_hits} deleteNodeHits={stk_txt.count('/delete-node/')}")
        if len(inc_hits) != 1 or "/delete-node/" in stk_txt:
            fails.append("parse245 parser-closure proof drift (singular file never = include closure)")

        # --- Fuzz mutated scratch DSL copies (lane244 method) ---
        spec = importlib.util.spec_from_file_location("chk245", stkf)
        M = importlib.util.module_from_spec(spec); spec.loader.exec_module(M)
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
        print("VERDICT245 REJECT no-patch census86 final22(84,0,42) pinned-surya=identity-delta0 psub=wrong/absent9 board=pipa+7FINAL22=moves-under-every-nondefault-selection selection-unsafe-no-forward-replay-claim")
        print("RESULT PASS")
        return 0
    finally:
        if not cleanup_done:
            shutil.rmtree(SCRATCH, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main())
