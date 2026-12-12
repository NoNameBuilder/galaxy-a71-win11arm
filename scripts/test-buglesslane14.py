#!/usr/bin/env python3
"""BUGLESSLANE14 harness (stdlib only): pair-skip (double leave-out) probes
grouped by shared target file, over the lane13 silent-15 set.

Basis quoted: replay dicts/order imported live from
scripts/test-buglesslane10.py (lane6 verbatim there); canonical numbering
lane12/13: 1 windows-acpi 2 mu-sister-sync 3 fv-trim-fix 4 moorea-fixed-acpi
5 memmap-msa 6 memmap-fwregions 7 memmap-reserved 8 memmap-reserved2
9 gic.fuzz0 10 memmap-modem 11 memmap-heap-fix 12 heap2.fuzz0 13 el3-cnt-enable
14 xhci-input 15 dwc3-host 16 D1 17 D2 18 D3 19 D4 20 D5 21 gpu-v2.
Lane13 quoted sets: SILENT15=[2,3,4,9,10,12,13,14,15,16,17,18,19,20,21]
(rc-clean on leave-one-out, finals differ), REQUIRED6=[1,5,6,7,8,11]
(removal breaks a later step). (1) Baseline canonical 21 fuzz0 on scratch
copies (tmp/phase-buglesslane14/ only), finals vs lane6 POST_SHA (MM/DSC
headline); step->target map parsed live from each patch's --- a/ header
lines (basis stated; cross-checked vs lane10 PATCHES via scope()).
(2) Groups = silent steps sharing >=1 target file; probe ALL within-group
pairs (cap 36: if total >36, Random(0xB14).sample 36, stated). REQUIRED6
singles never skipped; pairs mixing required+silent NOT probed (stated
scope). Each probe: fresh copies canonical-minus-pair, stop-at-first-
failure, timeout 2s/step, no force; FAILED hunk first line verbatim.
(3) All-0 pair final MM/DSC vs baseline finals MATCH/differ + all-11
differing rels; MM/DSC-identical pairs named. (4) Reverse: first all-0
pair-skip exact-reverse of applied order (19 steps, pair absent) else
baseline; patch -R fuzz0, pristine return 11/11 lane8 INF guard.
--seed flips expectation on first first-fail pair (or DSC-differ pair)
-> FAIL rc1. Wall <=300s asserted. patches/+references read-only.
nice -n 10 patch. Default removes scratch; PASS rc0, scratch absent.
"""
import collections
import hashlib
import importlib.util
import pathlib
import random
import shutil
import subprocess
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parent.parent
UEFI = pathlib.Path("/home/signalss/a71/uefi")
SCRATCH = ROOT / "tmp/phase-buglesslane14"
PATCHDIR = ROOT / "patches"
LANE10_SCRIPT = ROOT / "scripts/test-buglesslane10.py"
EMPTY_PIN = (0, "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855")
SILENT15 = [2, 3, 4, 9, 10, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21]  # lane13 quoted
REQUIRED6 = [1, 5, 6, 7, 8, 11]  # lane13 quoted, never skipped here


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


def header_targets(patch_path):
    """Target rels from '--- a/<rel>' header lines (basis: patch headers)."""
    rels = []
    for line in patch_path.read_bytes().decode(errors="replace").splitlines():
        if line.startswith("--- a/"):
            rels.append(line[len("--- a/"):].strip())
    return rels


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
    print("CANON-NUMBERING (lane12/13 basis) 1 windows-acpi 2 mu-sister-sync 3 fv-trim-fix 4 moorea-fixed-acpi "
          "5 memmap-msa 6 memmap-fwregions 7 memmap-reserved 8 memmap-reserved2 9 gic.fuzz0 10 memmap-modem "
          "11 memmap-heap-fix 12 heap2.fuzz0 13 el3-cnt-enable 14 xhci-input 15 dwc3-host 16 D1 17 D2 18 D3 19 D4 20 D5 21 gpu-v2")
    print(f"SILENT15(lane13 quoted)={SILENT15}")
    print(f"REQUIRED6(lane13 quoted)={REQUIRED6} never skipped in this round; required+silent mixed pairs NOT probed (stated scope)")
    if sorted(SILENT15 + REQUIRED6) != list(range(1, 22)):
        fails.append(f"lane13 sets do not partition 1..21: {SILENT15}+{REQUIRED6}")
    if seed:
        print("SEED-ARMED expectation-flip -> FAIL expected")

    L = load_basis()
    PATCHES, SOURCE_PINS, POST_SHA = L.PATCHES, L.SOURCE_PINS, L.POST_SHA
    FORWARD_SEQ, TARGET_RELS = L.FORWARD_SEQ, L.TARGET_RELS
    canon_no = {tag: i + 1 for i, tag in enumerate(FORWARD_SEQ)}
    patch_paths = {tag: PATCHDIR / PATCHES[tag][0] for tag in PATCHES}
    for tag, (fname, pin, size, files, hunks) in PATCHES.items():
        if pin_of(PATCHDIR / fname) != (size, pin):
            fails.append(f"{tag}: replay patch pin mismatch {fname}")
        fails += L.scope(tag, PATCHDIR / fname, files, hunks)

    # Task 1 target map from patch --- headers
    step_targets = {}
    for i, tag in enumerate(FORWARD_SEQ, 1):
        tg = header_targets(patch_paths[tag])
        step_targets[i] = tg
        print(f"STEP-TARGETS step={i} tag={tag} targets={tg} basis=patch-header-lines")
        if tg != PATCHES[tag][3]:
            fails.append(f"step{i} header targets {tg} != PATCHES files {PATCHES[tag][3]}")
    per_target_steps = collections.defaultdict(list)
    for i, tg in step_targets.items():
        for rel in tg:
            per_target_steps[rel].append(i)
    for rel in sorted(per_target_steps):
        steps = per_target_steps[rel]
        silent_steps = [s for s in steps if s in SILENT15]
        print(f"TARGET-GROUP {rel} steps={steps} count={len(steps)} silent15-steps={silent_steps}")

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
    kept = []  # first all-0 pair-skip for reverse
    pair_results = []  # (a,b,shared,kind,ff,finals|None)
    try:
        # --- Task 1: baseline ---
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

        # --- Task 2: within-group pairs over silent15 (cap 36, Random(0xB14)) ---
        pair_set = set()
        for a in SILENT15:
            for b in SILENT15:
                if b > a and set(step_targets[a]) & set(step_targets[b]):
                    pair_set.add((a, b))
        all_pairs = sorted(pair_set)
        sampled_note = f"probed={len(all_pairs)}/total={len(all_pairs)} (no sampling needed, <=36)"
        pairs = all_pairs
        if len(all_pairs) > 36:
            pairs = sorted(random.Random(0xB14).sample(all_pairs, 36))
            sampled_note = f"probed=36/total={len(all_pairs)} Random(0xB14).sample"
        print(f"PAIR-SCOPE {sampled_note}")
        print(f"PAIR-LIST total={len(all_pairs)} {all_pairs}")
        for a, b in pairs:
            shared = sorted(set(step_targets[a]) & set(step_targets[b]))
            skip_tags = {FORWARD_SEQ[a - 1], FORWARD_SEQ[b - 1]}
            order = [t for t in FORWARD_SEQ if t not in skip_tags]
            pid = f"pair{a:02d}-{b:02d}"
            print(f"{pid.upper()} skip=({a}:{FORWARD_SEQ[a - 1]},{b}:{FORWARD_SEQ[b - 1]}) shared-targets={shared}")
            pdir = SCRATCH / pid
            work = pdir / "work"
            work.mkdir(parents=True, exist_ok=True)
            stage(work)
            kind, ff, applied = replay_order(work, order, pid)
            finals = None
            if ff is None:
                finals = {rel: pin_of(work / rel) for rel in TARGET_RELS}
                print(f"PAIR-ROW pair=({a},{b}) outcome=all0 applied=19/19")
                if not kept:
                    kept.append((pid, work, list(order)))
            else:
                print(f"PAIR-ROW pair=({a},{b}) outcome={kind} failpos={ff[0]} failtag={ff[1]} "
                      f"canon={ff[2]} rc={ff[4]} line={ff[3]!r} applied-before={applied}")
                shutil.rmtree(pdir, ignore_errors=True)
            pair_results.append((a, b, shared, kind, ff, finals))
        print(f"PAIR-TABLE-ROWS {len(pair_results)} probed={len(pairs)} total={len(all_pairs)}")

        # --- Task 3: finals for all-0 pair-skips ---
        identical_pairs = []
        for a, b, shared, kind, ff, finals in pair_results:
            if kind != "all-0":
                continue
            mm_ok = finals[L.MM_REL] == baseline_finals[L.MM_REL]
            dsc_ok = finals[L.DSC_REL] == baseline_finals[L.DSC_REL]
            diff_rels = sorted(r for r in TARGET_RELS if finals[r] != baseline_finals[r])
            print(f"PAIR-FINALS pair=({a},{b}) shared={shared} MM={'MATCH' if mm_ok else 'DIFFER'} "
                  f"pin={fmt_pin(finals[L.MM_REL])} DSC={'MATCH' if dsc_ok else 'DIFFER'} "
                  f"pin={fmt_pin(finals[L.DSC_REL])} differing-rels={diff_rels}")
            if mm_ok and dsc_ok:
                identical_pairs.append((a, b))
        print(f"PAIR-MMDSC-IDENTICAL count={len(identical_pairs)} {identical_pairs}")
        all0_pairs = [(a, b) for a, b, _s, k, _f, _fin in pair_results if k == "all-0"]
        print(f"PAIR-ALL0 count={len(all0_pairs)}/{len(pair_results)} {all0_pairs}")

        # --- Task 5: reverse spot-check ---
        if kept:
            selected = [kept[0]]
            print(f"REVERSE-SELECT {kept[0][0]} basis=exact-reverse-of-applied canonical-minus-pair order (19 steps)")
        else:
            selected = [("baseline", baseline_work, list(FORWARD_SEQ))]
            print("REVERSE-SELECT baseline (no all-0 pair-skip)")
        for label, work, order in selected:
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
            print(f"REV-RESULT {label} rcs={rev_rcs} return={same}/11 rej={rej} applied-steps={len(order)}")
            if rev_rcs != [0] * len(order):
                fails.append(f"reverse {label} rcs != all0 x{len(order)}: {rev_rcs}")
            if same != 11:
                fails.append(f"reverse {label} return {same}/11 != 11/11")
            if rej:
                fails.append(f"reverse {label} rej: {rej}")

        # --- seed expectation-flip ---
        if seed:
            ff_pairs = [(a, b, ff) for a, b, _s, k, ff, _fin in pair_results if k != "all-0"]
            if ff_pairs:
                a0, b0, ff0 = ff_pairs[0]
                fails.append(f"SEED expectation-flip: asserted pair({a0},{b0}) first-fail all-0 (actual {ff0})")
                print(f"SEED-FLIP asserted pair{a0}-{b0} all-0 -> FAIL required")
            else:
                dsc_diff = [(a, b) for a, b, _s, k, _f, fin in pair_results
                            if k == "all-0" and fin[L.DSC_REL] != baseline_finals[L.DSC_REL]]
                if dsc_diff:
                    a0, b0 = dsc_diff[0]
                    fails.append(f"SEED expectation-flip: asserted pair({a0},{b0}) DSC MATCH baseline (actual DIFFER)")
                    print(f"SEED-FLIP asserted pair{a0}-{b0} DSC MATCH -> FAIL required")
                else:
                    fails.append("SEED expectation-flip: asserted baseline MM final==13937B lane9-post15 (actual 13947B)")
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
    print("checks: baseline 21 rc0 + POST_SHA finals MM/DSC headline, step->target header map + scope, "
          "all within-group silent15 pairs (cap36 Random(0xB14) if needed) stop-at-first-fail 2s/step no-force, "
          "required6 never skipped stated, all-0 pair MM/DSC finals table, reverse INF guard 11/11, "
          "seed-flip in --seed mode, sources+patches re-hash, scratch clean, wall<=300s")
    print(f"PAIR-SUMMARY probed={len(pairs)} total={len(all_pairs)} all0={len(all0_pairs)} mmdsc-identical={identical_pairs}")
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
