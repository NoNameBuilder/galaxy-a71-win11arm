#!/usr/bin/env python3
"""BUGLESSLANE13 harness (stdlib only): leave-one-out (skip-step) necessity
map for the canonical 21-step patch replay.

Basis quoted: replay dicts/order imported live from
scripts/test-buglesslane10.py (lane6 verbatim there), canonical numbering
as stated in scripts/test-buglesslane12.py: 1 windows-acpi 2 mu-sister-sync
3 fv-trim-fix 4 moorea-fixed-acpi 5 memmap-msa 6 memmap-fwregions
7 memmap-reserved 8 memmap-reserved2 9 gic.fuzz0 10 memmap-modem
11 memmap-heap-fix 12 heap2.fuzz0 13 el3-cnt-enable 14 xhci-input
15 dwc3-host 16 sec-heap-lookup-fix(D1) 17 silicbug1-d2(D2) 18 silicbug1-d3(D3)
19 silicbug1-d4(D4) 20 silicbug1-d5(D5) 21 merged10-gpu0-crs-v2.
(1) Baseline canonical 21 fuzz0 on scratch copies (tmp/phase-buglesslane13/
only), finals vs lane6 POST_SHA (MM/DSC headline), baseline final pins
captured. (2) Leave-one-out: for i=1..21 fresh copies replay canonical-minus-i
stop-at-first-failure, timeout 2s/step, no force; 21-row table with FAILED
hunk first line verbatim. (3) For all-0 skip-cases: final MM/DSC vs
baseline finals (MATCH/differ) plus full differing-rel list vs all-11
baseline finals. (4) Necessity classification evidence-only:
REQUIRED-FAIL (removal breaks a later step), SILENT-DELTA (rc-clean,
all-11 finals differ), REDUNDANT-EVIDENCED (rc-clean, all-11 finals
identical); MM/DSC-identical sub-verdict recorded separately. No canonical
change claimed. (5) Reverse spot-check: first 2 all-0 skip-cases reverse
in exact reverse of the applied (canonical-minus-skipped) order — skipped
step absent from reverse list by construction — else baseline order;
patch -R fuzz0, pristine return 11/11 with lane8 INF zero-byte guard.
--seed asserts first REQUIRED-FAIL skip all-0 -> FAIL rc1. Wall <=300s
asserted. patches/ + reference trees read-only. nice -n 10 patch.
Default run removes scratch; PASS rc0, scratch absent.
"""
import hashlib
import importlib.util
import pathlib
import shutil
import subprocess
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parent.parent
UEFI = pathlib.Path("/home/signalss/a71/uefi")
SCRATCH = ROOT / "tmp/phase-buglesslane13"
PATCHDIR = ROOT / "patches"
LANE10_SCRIPT = ROOT / "scripts/test-buglesslane10.py"
EMPTY_PIN = (0, "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855")


def load_basis():
    spec = importlib.util.spec_from_file_location("lane10basis", LANE10_SCRIPT)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def pin_of(p):
    p = pathlib.Path(p)
    return (p.stat().st_size, hashlib.sha256(p.read_bytes()).hexdigest()) if p.is_file() else None


def fmt_pin(pin):
    return "ABSENT" if pin is None else f"size={pin[0]} sha={pin[1]}"


def failed_line(out):
    for line in out.splitlines():
        if "FAILED" in line:
            return line.strip()
    ls = [l for l in out.splitlines() if l.strip()]
    return ls[0].strip() if ls else "<no output>"


def run_patch(tree, patch_path, tag, timeout=2, reverse=False, label="APPLY"):
    cmd = ["nice", "-n", "10", "patch", "--batch", "--fuzz=0"]
    if reverse:
        cmd.append("-R")
    cmd += ["-p1", "-d", str(tree), "-i", str(pathlib.Path(patch_path).resolve())]
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, stdin=subprocess.DEVNULL)
        rc, out = r.returncode, r.stdout + r.stderr
    except subprocess.TimeoutExpired as e:
        rc, out = "TIMEOUT", ""
        for part in (getattr(e, "stdout", None), getattr(e, "stderr", None)):
            if part:
                out += part.decode(errors="replace") if isinstance(part, bytes) else str(part)
    if rc != 0:
        print(f"{label} {tag} rc={rc} fuzz=0 timeout={timeout}s")
        for line in out.splitlines()[:10]:
            print(f"  | {line}")
    return rc, out


def main(argv):
    t0 = time.time()
    seed = "--seed" in argv
    fails = []
    print(f"SCRATCH {SCRATCH}")
    print("CANON-NUMBERING (lane12 basis) 1 windows-acpi 2 mu-sister-sync 3 fv-trim-fix 4 moorea-fixed-acpi "
          "5 memmap-msa 6 memmap-fwregions 7 memmap-reserved 8 memmap-reserved2 9 gic.fuzz0 10 memmap-modem "
          "11 memmap-heap-fix 12 heap2.fuzz0 13 el3-cnt-enable 14 xhci-input 15 dwc3-host 16 D1 17 D2 18 D3 19 D4 20 D5 21 gpu-v2")
    if seed:
        print("SEED-ARMED expectation-flip: first REQUIRED-FAIL skip asserted all-0 -> FAIL expected")

    L = load_basis()
    PATCHES, SOURCE_PINS, POST_SHA = L.PATCHES, L.SOURCE_PINS, L.POST_SHA
    FORWARD_SEQ, TARGET_RELS = L.FORWARD_SEQ, L.TARGET_RELS
    canon_no = {tag: i + 1 for i, tag in enumerate(FORWARD_SEQ)}
    patch_paths = {tag: PATCHDIR / PATCHES[tag][0] for tag in PATCHES}
    for tag, (fname, pin, size, files, hunks) in PATCHES.items():
        if pin_of(PATCHDIR / fname) != (size, pin):
            fails.append(f"{tag}: replay patch pin mismatch {fname}")
        fails += L.scope(tag, PATCHDIR / fname, files, hunks)

    def stage(work):
        for rel in TARGET_RELS:
            src = L.src_path(rel)
            if src.is_file():
                dst = work / rel
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(src, dst)

    def replay_order(work, order, label, timeout=2):
        for pos, tag in enumerate(order, 1):
            rc, out = run_patch(work, patch_paths[tag], f"{label}/pos{pos}/{tag}", timeout=timeout)
            if rc == 0:
                continue
            ff = (pos, tag, canon_no[tag], failed_line(out), rc)
            print(f"{label.upper()}-FIRSTFAIL pos={pos} canon-step={canon_no[tag]} tag={tag} rc={rc} line={ff[3]!r}")
            return ("timeout" if rc == "TIMEOUT" else "first-fail"), ff, pos - 1
        return "all-0", None, len(order)

    shutil.rmtree(SCRATCH, ignore_errors=True)
    baseline_work = SCRATCH / "baseline/work"
    baseline_work.mkdir(parents=True, exist_ok=True)
    stage(baseline_work)
    kept = []  # (label, work, applied_order) all-0 skip-cases for reverse
    loo_results = []  # (i, skipped_tag, kind, ff, final_pins|None)
    try:
        # --- Task 1: baseline canonical 21 ---
        rcs = []
        for i, tag in enumerate(FORWARD_SEQ, 1):
            rc, out = run_patch(baseline_work, patch_paths[tag], f"base/{i}/{tag}", timeout=10)
            rcs.append(rc)
            print(f"BASELINE step={i} tag={tag} patch={PATCHES[tag][0]} rc={rc}")
        print(f"BASELINE-RCS {rcs}")
        if rcs != [0] * 21:
            fails.append(f"baseline rcs {rcs} != all 0 x21")
        baseline_finals = {rel: pin_of(baseline_work / rel) for rel in TARGET_RELS}
        match = 0
        for rel in TARGET_RELS:
            got, want = baseline_finals[rel], POST_SHA[rel]
            ok = got == want
            match += ok
            print(f"BASELINE-FINAL {rel} {fmt_pin(got)} expect={fmt_pin(want)} {'MATCH' if ok else 'DRIFT'}")
        print(f"BASELINE-FINAL-MATCH {match}/{len(TARGET_RELS)}")
        print(f"BASELINE-HEADLINE-MM {fmt_pin(baseline_finals[L.MM_REL])} "
              f"{'MATCH' if baseline_finals[L.MM_REL] == POST_SHA[L.MM_REL] else 'DRIFT'}")
        print(f"BASELINE-HEADLINE-DSC {fmt_pin(baseline_finals[L.DSC_REL])} "
              f"{'MATCH' if baseline_finals[L.DSC_REL] == POST_SHA[L.DSC_REL] else 'DRIFT'}")
        if match != len(TARGET_RELS):
            fails.append(f"baseline finals {match}/{len(TARGET_RELS)} != all")

        # --- Task 2+3: leave-one-out 1..21 + finals for all-0 cases ---
        for i, skipped in enumerate(FORWARD_SEQ, 1):
            order = [t for t in FORWARD_SEQ if t != skipped]
            lid = f"skip{i:02d}"
            print(f"{lid.upper()} skipped={i}:{skipped} orderlen={len(order)}")
            ldir = SCRATCH / lid
            work = ldir / "work"
            work.mkdir(parents=True, exist_ok=True)
            stage(work)
            kind, ff, applied = replay_order(work, order, lid)
            finals = None
            if ff is None:
                finals = {rel: pin_of(work / rel) for rel in TARGET_RELS}
                print(f"LOO-ROW skip={i}:{skipped} outcome=all0 applied=20/20")
                if len(kept) < 2:
                    kept.append((lid, work, list(order)))
            else:
                print(f"LOO-ROW skip={i}:{skipped} outcome={kind} failpos={ff[0]} failtag={ff[1]} "
                      f"canon={ff[2]} rc={ff[4]} line={ff[3]!r} applied-before={applied}")
                shutil.rmtree(ldir, ignore_errors=True)
            loo_results.append((i, skipped, kind, ff, finals))
        print(f"LOO-TABLE-ROWS {len(loo_results)} (expect 21)")

        # --- Task 4: necessity classification (evidence only) ---
        required_fail, silent_delta, redundant = [], [], []
        mmdsc_identical_other_delta = []
        for i, skipped, kind, ff, finals in loo_results:
            if kind != "all-0":
                required_fail.append((i, skipped, ff[1] if ff else None, ff[2] if ff else None, ff[3] if ff else None))
                continue
            diff_rels = sorted(r for r in TARGET_RELS if finals[r] != baseline_finals[r])
            mm_ok = finals[L.MM_REL] == baseline_finals[L.MM_REL]
            dsc_ok = finals[L.DSC_REL] == baseline_finals[L.DSC_REL]
            print(f"FINALS skip={i}:{skipped} MM={'MATCH' if mm_ok else 'DIFFER'} pin={fmt_pin(finals[L.MM_REL])} "
                  f"DSC={'MATCH' if dsc_ok else 'DIFFER'} pin={fmt_pin(finals[L.DSC_REL])} "
                  f"differing-rels={diff_rels}")
            if not diff_rels:
                redundant.append((i, skipped))
            else:
                silent_delta.append((i, skipped, diff_rels))
                if mm_ok and dsc_ok:
                    mmdsc_identical_other_delta.append((i, skipped, diff_rels))
        print(f"CLASSIFY REQUIRED-FAIL count={len(required_fail)} {required_fail}")
        print(f"CLASSIFY SILENT-DELTA count={len(silent_delta)} {silent_delta}")
        print(f"CLASSIFY REDUNDANT-EVIDENCED count={len(redundant)} {redundant}")
        print(f"CLASSIFY MMDSC-IDENTICAL-OTHER-DELTA count={len(mmdsc_identical_other_delta)} {mmdsc_identical_other_delta}")
        print("CLASSIFY-NOTE evidence-only from these 21 leave-one-out runs; no canonical-order change claimed")

        # --- Task 5: reverse spot-check ---
        selected = list(kept[:2])
        if len(selected) < 2:
            print(f"REVERSE-FILL baseline order used x{2 - len(selected)} (all-0 skip-cases kept={len(kept)})")
            for j in range(2 - len(selected)):
                selected.append((f"baseline{j}", baseline_work, list(FORWARD_SEQ)))
        print(f"REVERSE-SELECT {[s[0] for s in selected]} basis=exact-reverse-of-applied-order (skipped step absent from reverse list)")
        seen_baseline = False
        for label, work, order in selected:
            if order == FORWARD_SEQ:
                if seen_baseline:
                    print(f"REV-SKIP {label} baseline already reversed once (tree pristine)")
                    continue
                seen_baseline = True
            rev_rcs = []
            for i, tag in enumerate(reversed(order), 1):
                rc, out = run_patch(work, patch_paths[tag], f"rev/{label}/{i}/{tag}", timeout=2, reverse=True, label="REVERSE")
                rev_rcs.append(rc)
                print(f"REV {label} step={i} tag={tag} rc={rc}" + (f" first={failed_line(out)!r}" if rc != 0 else ""))
                if rc == "TIMEOUT":
                    break
            inf_path = work / L.INF_REL
            leftover = pin_of(inf_path)
            print(f"REV-INF {label} after-reverse {fmt_pin(leftover)} pristine={fmt_pin(SOURCE_PINS[L.INF_REL])}")
            if leftover == EMPTY_PIN and SOURCE_PINS[L.INF_REL] is None:
                inf_path.unlink()
                print(f"REV-INF-RM {label} removed 0B leftover (lane8 guard)")
            same = 0
            for rel in TARGET_RELS:
                got = pin_of(work / rel)
                ok = got == SOURCE_PINS[rel]
                same += ok
                print(f"REV-RETURN {label} {rel} pristine={fmt_pin(SOURCE_PINS[rel])} after={fmt_pin(got)} identical={'YES' if ok else 'NO'}")
            rej = sorted(str(p.relative_to(work)) for p in work.rglob("*.rej"))
            nsteps = len(order)
            print(f"REV-RESULT {label} rcs={rev_rcs} return={same}/11 rej={rej} applied-steps={nsteps}")
            if rev_rcs != [0] * nsteps:
                fails.append(f"reverse {label} rcs != all0 x{nsteps}: {rev_rcs}")
            if same != 11:
                fails.append(f"reverse {label} return {same}/11 != 11/11")
            if rej:
                fails.append(f"reverse {label} rej: {rej}")

        # --- seed expectation-flip ---
        if seed:
            if required_fail:
                i0, sk0, ft0, cn0, ln0 = required_fail[0]
                fails.append(f"SEED expectation-flip: asserted skip{i0:02d}:{sk0} REQUIRED-FAIL all-0 (actual fail {ft0} canon{cn0} {ln0!r})")
                print(f"SEED-FLIP asserted skip{i0:02d} all-0 -> FAIL required")
            else:
                fails.append("SEED expectation-flip: asserted baseline MM final == lane9 post15 13937B (actual 13947B)")
                print("SEED-FLIP fallback -> FAIL required")
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
        print(f"SCRATCH-CLEANED present={SCRATCH.exists()}")

    if SCRATCH.exists():
        fails.append("scratch still present after cleanup")
    if hasattr(L, "sources_intact"):
        L.sources_intact(fails, "post-cleanup")
    else:
        for rel, want in SOURCE_PINS.items():
            if pin_of(L.src_path(rel)) != want:
                fails.append(f"source changed by harness: {rel}")
    for tag, (fname, pin, size, _f, _h) in PATCHES.items():
        if pin_of(PATCHDIR / fname) != (size, pin):
            fails.append(f"patches/ file changed by harness: {fname}")
    elapsed = time.time() - t0
    print(f"WALL total={elapsed:.1f}s cap=300s")
    if elapsed > 300:
        fails.append(f"wall {elapsed:.1f}s > 300s")
    all0c = sum(1 for _i, _s, k, _f, _fin in loo_results if k == "all-0")
    print("checks: baseline 21 rc0 + POST_SHA finals MM/DSC headline, 21 leave-one-out runs stop-at-first-fail "
          "2s/step timeout no-force, all-0 finals MM/DSC + all-11 differ table, necessity classification "
          "evidence-only, reverse spot-check INF guard 11/11, seed-flip in --seed mode, sources+patches "
          "re-hash, scratch clean, wall<=300s")
    print(f"LOO-SUMMARY all0={all0c}/21 required-fail={len(required_fail)} silent-delta={len(silent_delta)} redundant={len(redundant)}")
    print(f"ELAPSED-S {elapsed:.1f}")
    if fails:
        for f in fails:
            print(f"FAIL: {f}")
        print(f"RESULT FAIL ({len(fails)} failures)")
        return 1
    print("RESULT PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
