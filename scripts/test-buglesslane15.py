#!/usr/bin/env python3
"""BUGLESSLANE15 harness (stdlib only): triple-skip probes within target-file
groups (silent steps only) + one quadruple probe.

Basis quoted: replay dicts/order imported live from
scripts/test-buglesslane10.py (lane6 verbatim there); canonical numbering
lane12/13/14: 1 windows-acpi 2 mu-sister-sync 3 fv-trim-fix 4 moorea-fixed-acpi
5 memmap-msa 6 memmap-fwregions 7 memmap-reserved 8 memmap-reserved2
9 gic.fuzz0 10 memmap-modem 11 memmap-heap-fix 12 heap2.fuzz0 13 el3-cnt-enable
14 xhci-input 15 dwc3-host 16 D1 17 D2 18 D3 19 D4 20 D5 21 gpu-v2.
Lane13/14 quoted: SILENT15=[2,3,4,9,10,12,13,14,15,16,17,18,19,20,21],
REQUIRED6=[1,5,6,7,8,11] never skipped; target groups from patch --- a/
headers (lane14 basis): MM silent [10,12,18,19], DXE [3,14,15],
Sec.c [16,17,20], DSC [2,9], APRIORI [3,15].
(1) Baseline canonical 21 fuzz0 on scratch copies (tmp/phase-buglesslane15/
only), finals vs lane6 POST_SHA (MM/DSC headline); target-group table
re-derived live from headers. (2) Eight triple probes: DXE {3,14,15},
Sec {16,17,20}, MM {10,12,18} {10,12,19} {10,18,19} {12,18,19},
DSC+MM mixed {2,9,12}, {2,3,9} (replaces APRIORI+DXE dup {3,14,15}).
Each: fresh copies canonical-minus-triple, stop-at-first-failure,
timeout 2s/step, no force; FAILED hunk first line verbatim.
(3) All-0 probe finals: MM/DSC vs baseline finals MATCH/differ + full
11-file identity count vs baseline finals (lane13 11-file basis);
11/11-identical probes named. (4) Quadruple probe: full MM silent group
{10,12,18,19} skip, outcome + finals. (5) Reverse: first all-0 triple
exact-reverse of applied order (18 steps) else baseline; patch -R fuzz0,
pristine return 11/11 lane8 INF zero-byte guard. --seed flips an
expectation on an actual observed outcome -> FAIL rc1. Wall <=300s
asserted. patches/ + reference trees read-only. nice -n 10 patch.
Default run removes scratch; PASS rc0, scratch absent.
"""
import collections
import hashlib
import importlib.util
import pathlib
import shutil
import subprocess
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parent.parent
UEFI = pathlib.Path("/home/signalss/a71/uefi")
SCRATCH = ROOT / "tmp/phase-buglesslane15"
PATCHDIR = ROOT / "patches"
LANE10_SCRIPT = ROOT / "scripts/test-buglesslane10.py"
EMPTY_PIN = (0, "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855")
SILENT15 = [2, 3, 4, 9, 10, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21]  # lane13 quoted
REQUIRED6 = [1, 5, 6, 7, 8, 11]  # lane13 quoted, never skipped here
TRIPLES = [
    ((3, 14, 15), "DXE-triple"),
    ((16, 17, 20), "Sec-triple"),
    ((10, 12, 18), "MM-triple-a"),
    ((10, 12, 19), "MM-triple-b"),
    ((10, 18, 19), "MM-triple-c"),
    ((12, 18, 19), "MM-triple-d"),
    ((2, 9, 12), "DSC+MM-mixed"),
    ((2, 3, 9), "DSC+APRIORI-overlap-replaces-APRIORI+DXE-dup{3,14,15}"),
]
QUAD = (10, 12, 18, 19)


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
    """Target rels from '--- a/<rel>' header lines (lane14 basis)."""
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
    print("CANON-NUMBERING (lane12/13/14 basis) 1 windows-acpi 2 mu-sister-sync 3 fv-trim-fix 4 moorea-fixed-acpi "
          "5 memmap-msa 6 memmap-fwregions 7 memmap-reserved 8 memmap-reserved2 9 gic.fuzz0 10 memmap-modem "
          "11 memmap-heap-fix 12 heap2.fuzz0 13 el3-cnt-enable 14 xhci-input 15 dwc3-host 16 D1 17 D2 18 D3 19 D4 20 D5 21 gpu-v2")
    print(f"SILENT15(lane13 quoted)={SILENT15}")
    print(f"REQUIRED6(lane13 quoted)={REQUIRED6} never skipped; triples drawn ONLY from silent-15 (stated scope)")
    if sorted(SILENT15 + REQUIRED6) != list(range(1, 22)):
        fails.append(f"lane13 sets do not partition 1..21: {SILENT15}+{REQUIRED6}")
    for trip, _lbl in TRIPLES:
        if not set(trip) <= set(SILENT15):
            fails.append(f"triple {trip} not subset of silent15")
    if not set(QUAD) <= set(SILENT15):
        fails.append(f"quad {QUAD} not subset of silent15")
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

    # Task 1 target-group table re-derived (lane14 header basis)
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
    kept = []  # first all-0 triple for reverse
    probe_results = []  # (label_id, skip_tuple, skip_label, kind, ff, finals|None)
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

        def finals_report(pid, skip_tuple, finals):
            mm_ok = finals[L.MM_REL] == baseline_finals[L.MM_REL]
            dsc_ok = finals[L.DSC_REL] == baseline_finals[L.DSC_REL]
            same11 = sum(1 for r in TARGET_RELS if finals[r] == baseline_finals[r])
            diff_rels = sorted(r for r in TARGET_RELS if finals[r] != baseline_finals[r])
            print(f"FINALS {pid} skip={skip_tuple} MM={'MATCH' if mm_ok else 'DIFFER'} pin={fmt_pin(finals[L.MM_REL])} "
                  f"DSC={'MATCH' if dsc_ok else 'DIFFER'} pin={fmt_pin(finals[L.DSC_REL])} "
                  f"identical11={same11}/11 differing-rels={diff_rels}")
            return mm_ok, dsc_ok, same11, diff_rels

        probes = [(f"triple{k:02d}", trip, lbl) for k, (trip, lbl) in enumerate(TRIPLES)]
        probes.append(("quad00", QUAD, "full-MM-silent-group"))
        for pid, skip_tuple, lbl in probes:
            skip_tags = {FORWARD_SEQ[s - 1] for s in skip_tuple}
            order = [t for t in FORWARD_SEQ if t not in skip_tags]
            shared_note = {s: step_targets[s] for s in skip_tuple}
            print(f"{pid.upper()} label={lbl} skip={skip_tuple} targets-per-step={shared_note} orderlen={len(order)}")
            pdir = SCRATCH / pid
            work = pdir / "work"
            work.mkdir(parents=True, exist_ok=True)
            stage(work)
            kind, ff, applied = replay_order(work, order, pid)
            finals = None
            if ff is None:
                finals = {rel: pin_of(work / rel) for rel in TARGET_RELS}
                print(f"PROBE-ROW {pid} label={lbl} skip={skip_tuple} outcome=all0 applied={len(order)}/{len(order)}")
                finals_report(pid, skip_tuple, finals)
                if pid.startswith("triple") and not kept:
                    kept.append((pid, work, list(order)))
            else:
                print(f"PROBE-ROW {pid} label={lbl} skip={skip_tuple} outcome={kind} failpos={ff[0]} failtag={ff[1]} "
                      f"canon={ff[2]} rc={ff[4]} line={ff[3]!r} applied-before={applied}")
                shutil.rmtree(pdir, ignore_errors=True)
            probe_results.append((pid, skip_tuple, lbl, kind, ff, finals))
        print(f"PROBE-TABLE-ROWS {len(probe_results)} (expect 9 = 8 triples + 1 quad)")

        # --- Task 3 summary: 11/11-identical probes ---
        ident11 = []
        for pid, skip_tuple, lbl, kind, ff, finals in probe_results:
            if kind == "all-0":
                same11 = sum(1 for r in TARGET_RELS if finals[r] == baseline_finals[r])
                if same11 == 11:
                    ident11.append((pid, skip_tuple, lbl))
        print(f"IDENTICAL11 count={len(ident11)} {ident11} basis=vs-baseline-finals all-11 (lane13 basis)")
        all0_probes = [(pid, st) for pid, st, _l, k, _f, _fin in probe_results if k == "all-0"]
        print(f"PROBE-ALL0 count={len(all0_probes)}/{len(probe_results)} {all0_probes}")

        # --- Task 5: reverse spot-check ---
        if kept:
            selected = [kept[0]]
            print(f"REVERSE-SELECT {kept[0][0]} basis=exact-reverse-of-applied canonical-minus-triple order (18 steps)")
        else:
            selected = [("baseline", baseline_work, list(FORWARD_SEQ))]
            print("REVERSE-SELECT baseline (no all-0 triple)")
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
            ff_probes = [(pid, st, ff) for pid, st, _l, k, ff, _fin in probe_results if k != "all-0"]
            if ff_probes:
                pid0, st0, ff0 = ff_probes[0]
                fails.append(f"SEED expectation-flip: asserted {pid0} skip={st0} first-fail all-0 (actual {ff0})")
                print(f"SEED-FLIP asserted {pid0} all-0 -> FAIL required")
            else:
                dsc_diff = [(pid, st) for pid, st, _l, k, _f, fin in probe_results
                            if k == "all-0" and fin[L.DSC_REL] != baseline_finals[L.DSC_REL]]
                if dsc_diff:
                    pid0, st0 = dsc_diff[0]
                    fails.append(f"SEED expectation-flip: asserted {pid0} skip={st0} DSC MATCH baseline (actual DIFFER)")
                    print(f"SEED-FLIP asserted {pid0} DSC MATCH -> FAIL required")
                else:
                    not11 = [(pid, st) for pid, st, _l, k, _f, fin in probe_results if k == "all-0"
                             and sum(1 for r in TARGET_RELS if fin[r] == baseline_finals[r]) != 11]
                    if not11:
                        pid0, st0 = not11[0]
                        fails.append(f"SEED expectation-flip: asserted {pid0} skip={st0} finals 11/11 identical (actual differ)")
                        print(f"SEED-FLIP asserted {pid0} 11/11 -> FAIL required")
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
    print("checks: baseline 21 rc0 + POST_SHA finals MM/DSC headline, header target-group table, "
          "8 triples + quad full-MM-group silent-only stop-at-first-fail 2s/step no-force, "
          "all-0 finals MM/DSC + 11/11 identity, reverse INF guard 11/11, seed-flip in --seed mode, "
          "sources+patches re-hash, scratch clean, wall<=300s")
    print(f"PROBE-SUMMARY all0={len(all0_probes)} probes={len(probe_results)} identical11={ident11}")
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
