#!/usr/bin/env python3
"""BUGLESSLANE20 harness (stdlib only): exhaustive permutation scan of the
FD18cont 6-step subsequence (720 perms) from the post-step15 snapshot S15.

Basis quoted: FD18cont canonical positions 16-21 (lane16/18/19 basis):
16 sec-heap-lookup-fix(D1) 17 silicbug1-d2(D2) 18 silicbug1-d3(D3)
19 silicbug1-d4(D4) 20 silicbug1-d5(D5) 21 merged10-gpu0-crs-v2 (tag names
from FORWARD_SEQ[15:21] imported live from scripts/test-buglesslane10.py,
lane6 verbatim there; canonical numbering lane12-19: 1 windows-acpi
2 mu-sister-sync 3 fv-trim-fix 4 moorea-fixed-acpi 5 memmap-msa
6 memmap-fwregions 7 memmap-reserved 8 memmap-reserved2 9 gic.fuzz0
10 memmap-modem 11 memmap-heap-fix 12 heap2.fuzz0 13 el3-cnt-enable
14 xhci-input 15 dwc3-host 16 D1 17 D2 18 D3 19 D4 20 D5 21 gpu-v2).
Lane19 tokens: blockB/C (1-15 canonical then 21->16 reversed application)
all0 21/21 finals11/11; swap probes all0. Lane9 S15 tokens: MM post-step15
13937B 8e35e293d3a50e4746f997a801fe40dfc182a407b9c83714081d65d84ef68121,
DSC post-step15 6006B c81bb8cb17b09c27bef11a920eeb1b2a0a1a52fc72aa1cc6157a9122d1c659b9.
(1) Baseline steps1-15 replay -> snapshot S15 (copy tree preserved in
scratch tmp/phase-buglesslane20/, 11-file pins captured; MM/DSC vs lane9
S15 tokens); then canonical 16-21 continued on baseline tree, finals11
vs lane6 POST_SHA. (2) Exhaustive: itertools.permutations([16,17,18,19,20,21])
= 720 perms; per perm FRESH copy of S15 snapshot, apply 6 steps in perm
order stop-at-first-failure, timeout 2s/step, no force, forward patch only;
compact 1-line row per perm in log (720 rows) + aggregates. (3) Aggregates:
all0 count/720; first-fail histogram by step name (= per-step X-fails-first
counts); ordered-pair 6x6 presence table: for ordered pair (X,Y), count of
all0 perms where X applied AFTER Y (evidence only). (4) Finals: all0 perms
distinct final-11 tuples by method sha256(concat sha12s in TARGET_RELS
order)[:12]; count + canonical-order tuple == baseline finals?; if >1,
differing files canonical-vs-first-differing-perm. (5) Reverse spot:
canonical perm + first 2 other all0 perms (if exist): exact-reverse -R in
reverse-application order on post-state, return-to-S15 count vs S15 pins.
--seed flips expectation on first failing perm (else distinct-tuple) ->
FAIL rc1. Wall <=600s asserted (state actual). patches/ + references
read-only, no new patch files. nice -n 10 patch. Default removes scratch;
PASS rc0, scratch absent.
"""
import collections
import hashlib
import importlib.util
import itertools
import pathlib
import shutil
import subprocess
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parent.parent
UEFI = pathlib.Path("/home/signalss/a71/uefi")
SCRATCH = ROOT / "tmp/phase-buglesslane20"
PATCHDIR = ROOT / "patches"
LANE10_SCRIPT = ROOT / "scripts/test-buglesslane10.py"
FD_STEPS = [16, 17, 18, 19, 20, 21]
S15_MM_TOKEN = (13937, "8e35e293d3a50e4746f997a801fe40dfc182a407b9c83714081d65d84ef68121")
S15_DSC_TOKEN = (6006, "c81bb8cb17b09c27bef11a920eeb1b2a0a1a52fc72aa1cc6157a9122d1c659b9")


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


def fmt_pin12(pin):
    return "ABSENT" if pin is None else f"size={pin[0]} sha12={pin[1][:12]}"


def failed_line(out):
    for line in out.splitlines():
        if "FAILED" in line:
            return line.strip()
    ls = [l for l in out.splitlines() if l.strip()]
    return ls[0].strip() if ls else "<no output>"


def run_patch(tree, patch_path, tag, timeout=2, reverse=False, label="APPLY", verbose=True):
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
    if rc != 0 and verbose:
        print(f"{label} {tag} rc={rc} fuzz=0 timeout={timeout}s")
        for line in out.splitlines()[:10]:
            print(f"  | {line}")
    return rc, out


def main(argv):
    t0 = time.time()
    seed = "--seed" in argv
    fails = []
    print(f"SCRATCH {SCRATCH}")
    print("CANON-NUMBERING (lane12-19 basis) 1 windows-acpi 2 mu-sister-sync 3 fv-trim-fix 4 moorea-fixed-acpi "
          "5 memmap-msa 6 memmap-fwregions 7 memmap-reserved 8 memmap-reserved2 9 gic.fuzz0 10 memmap-modem "
          "11 memmap-heap-fix 12 heap2.fuzz0 13 el3-cnt-enable 14 xhci-input 15 dwc3-host 16 D1 17 D2 18 D3 19 D4 20 D5 21 gpu-v2")
    if seed:
        print("SEED-ARMED expectation-flip -> FAIL expected")

    L = load_basis()
    PATCHES, SOURCE_PINS, POST_SHA = L.PATCHES, L.SOURCE_PINS, L.POST_SHA
    FORWARD_SEQ, TARGET_RELS = L.FORWARD_SEQ, L.TARGET_RELS
    canon_no = {tag: i + 1 for i, tag in enumerate(FORWARD_SEQ)}
    fd_tags = {FORWARD_SEQ[i - 1]: i for i in FD_STEPS}
    print(f"FD18CONT canonical={[(i, FORWARD_SEQ[i - 1]) for i in FD_STEPS]}")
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

    def replay_order(work, order, label, timeout=2, verbose=True):
        succeeded = []
        for pos, tag in enumerate(order, 1):
            rc, out = run_patch(work, patch_paths[tag], f"{label}/pos{pos}/{tag}", timeout=timeout, verbose=verbose)
            if rc == 0:
                succeeded.append(tag)
                continue
            ff = (pos, tag, canon_no[tag], failed_line(out), rc)
            return ("timeout" if rc == "TIMEOUT" else "first-fail"), ff, succeeded
        return "all-0", None, succeeded

    shutil.rmtree(SCRATCH, ignore_errors=True)
    baseline_work = SCRATCH / "baseline/work"
    baseline_work.mkdir(parents=True, exist_ok=True)
    stage(baseline_work)
    snapshot_work = SCRATCH / "s15snapshot/work"
    all0_records = []  # (idx, perm_step_nos, tuple_id, finals)
    kept = {}  # idx -> (work, order_tags) for reverse spot-check
    try:
        # --- Task 1: steps1-15 -> S15 snapshot -> canonical 16-21 ---
        rcs15 = []
        for i, tag in enumerate(FORWARD_SEQ[:15], 1):
            rc, out = run_patch(baseline_work, patch_paths[tag], f"base15/{i}/{tag}", timeout=10)
            rcs15.append(rc)
            print(f"BASE15 step={i} tag={tag} patch={PATCHES[tag][0]} rc={rc}")
        print(f"BASE15-RCS {rcs15}")
        if rcs15 != [0] * 15:
            fails.append(f"base15 rcs {rcs15} != all 0 x15")
        snapshot_work.parent.mkdir(parents=True, exist_ok=True)
        shutil.copytree(baseline_work, snapshot_work)
        s15_pins = {rel: pin_of(snapshot_work / rel) for rel in TARGET_RELS}
        for rel in TARGET_RELS:
            print(f"S15-FINAL {rel} {fmt_pin12(s15_pins[rel])} full={fmt_pin(s15_pins[rel])}")
        print(f"S15-HEADLINE-MM {fmt_pin(s15_pins[L.MM_REL])} token={'MATCH' if s15_pins[L.MM_REL] == S15_MM_TOKEN else 'DRIFT'}")
        print(f"S15-HEADLINE-DSC {fmt_pin(s15_pins[L.DSC_REL])} token={'MATCH' if s15_pins[L.DSC_REL] == S15_DSC_TOKEN else 'DRIFT'}")
        if s15_pins[L.MM_REL] != S15_MM_TOKEN:
            fails.append(f"S15 MM drift vs lane9 token: {fmt_pin(s15_pins[L.MM_REL])}")
        if s15_pins[L.DSC_REL] != S15_DSC_TOKEN:
            fails.append(f"S15 DSC drift vs lane9 token: {fmt_pin(s15_pins[L.DSC_REL])}")
        rcs16 = []
        for j, tag in enumerate(FORWARD_SEQ[15:], 16):
            rc, out = run_patch(baseline_work, patch_paths[tag], f"base16/{j}/{tag}", timeout=10)
            rcs16.append(rc)
            print(f"BASE16 step={j} tag={tag} patch={PATCHES[tag][0]} rc={rc}")
        print(f"BASELINE-RCS-16-21 {rcs16}")
        if rcs16 != [0] * 6:
            fails.append(f"canonical16-21 rcs {rcs16} != all 0 x6")
        baseline_finals = {rel: pin_of(baseline_work / rel) for rel in TARGET_RELS}
        match = 0
        for rel in TARGET_RELS:
            got, want = baseline_finals[rel], POST_SHA[rel]
            ok = got == want
            match += ok
            print(f"BASELINE-FINAL {rel} {fmt_pin12(got)} expect={fmt_pin12(want)} full={fmt_pin(got)} {'MATCH' if ok else 'DRIFT'}")
        print(f"BASELINE-FINAL-MATCH {match}/{len(TARGET_RELS)}")
        print(f"BASELINE-HEADLINE-MM {fmt_pin(baseline_finals[L.MM_REL])} "
              f"{'MATCH' if baseline_finals[L.MM_REL] == POST_SHA[L.MM_REL] else 'DRIFT'}")
        print(f"BASELINE-HEADLINE-DSC {fmt_pin(baseline_finals[L.DSC_REL])} "
              f"{'MATCH' if baseline_finals[L.DSC_REL] == POST_SHA[L.DSC_REL] else 'DRIFT'}")
        if match != len(TARGET_RELS):
            fails.append(f"baseline finals {match}/{len(TARGET_RELS)} != all")

        def tuple_id(finals):
            joined = "".join((finals[r][1][:12] if finals[r] else "ABSENT") for r in TARGET_RELS)
            return hashlib.sha256(joined.encode()).hexdigest()[:12]

        canonical_tuple = tuple_id(baseline_finals)
        print(f"TUPLE-METHOD sha256(concat sha12s in TARGET_RELS order)[:12] canonical-tuple={canonical_tuple}")

        # --- Task 2: exhaustive 720 permutations from S15 ---
        perms = list(itertools.permutations(FD_STEPS))
        print(f"PERM-SCAN method=itertools.permutations(FD_STEPS) scanned={len(perms)} (cap600s; full exhaustive, no trim)")
        hist = collections.Counter()
        first_fail_perm = None
        for idx, perm in enumerate(perms):
            order = [FORWARD_SEQ[s - 1] for s in perm]
            pdir = SCRATCH / f"perm{idx:03d}"
            work = pdir / "work"
            shutil.copytree(snapshot_work, work)
            kind, ff, succeeded = replay_order(work, order, f"perm{idx:03d}", timeout=2, verbose=False)
            finals, tid = None, None
            if ff is None:
                finals = {rel: pin_of(work / rel) for rel in TARGET_RELS}
                tid = tuple_id(finals)
                all0_records.append((idx, perm, tid, finals))
                print(f"PERM-ROW idx={idx} perm={perm} outcome=all0 tuple={tid} finalsMATCH={sum(1 for r in TARGET_RELS if finals[r] == baseline_finals[r])}/11")
                is_canon = list(perm) == FD_STEPS
                if is_canon or (len(kept) < 3 and idx not in kept):
                    kept[idx] = (work, list(order), perm)
                if not (is_canon or idx in kept):
                    shutil.rmtree(pdir, ignore_errors=True)
            else:
                hist[ff[1]] += 1
                if first_fail_perm is None:
                    first_fail_perm = (idx, perm, ff)
                print(f"PERM-ROW idx={idx} perm={perm} outcome={kind} failpos={ff[0]} failtag={ff[1]} canon={ff[2]} "
                      f"rc={ff[4]} line={ff[3]!r} succeeded-before={len(succeeded)}")
                shutil.rmtree(pdir, ignore_errors=True)
        n_all0 = len(all0_records)
        print(f"PERM-AGGREGATE scanned={len(perms)} all0={n_all0} first-fail={len(perms) - n_all0}")

        # --- Task 3: histogram (= fails-first per step) + pair table ---
        for i in FD_STEPS:
            tag = FORWARD_SEQ[i - 1]
            print(f"HISTOGRAM step={i} tag={tag} fails-first={hist.get(tag, 0)}")
        print("PAIR-TABLE counts = #all0 perms where row-step X applied AFTER col-step Y (evidence only):")
        all0_orders = [perm for _idx, perm, _tid, _fin in all0_records]
        for x in FD_STEPS:
            row = {}
            for y in FD_STEPS:
                if y == x:
                    row[y] = "NA"
                else:
                    row[y] = sum(1 for p in all0_orders if p.index(x) > p.index(y))
            print(f"PAIR-TABLE X-after-Y step={x} tag={FORWARD_SEQ[x - 1]} counts={row}")
        zero_pairs = [(x, y) for x in FD_STEPS for y in FD_STEPS if y != x
                      and sum(1 for p in all0_orders if p.index(x) > p.index(y)) == 0]
        print(f"PAIR-ZERO (X never after Y in all0 perms): {zero_pairs}")

        # --- Task 4: distinct final tuples among all0 perms ---
        distinct = {}
        for idx, perm, tid, finals in all0_records:
            distinct.setdefault(tid, (idx, perm, finals))
        canon_rec = next((r for r in all0_records if list(r[1]) == FD_STEPS), None)
        canon_tuple_match = (canon_rec is not None and canon_rec[3] == baseline_finals)
        print(f"FINALS-DISTINCT tuples={len(distinct)} canonical-tuple={canonical_tuple} "
              f"canonical-perm-present={canon_rec is not None} canonical==baseline11={canon_tuple_match}")
        for tid, (idx, perm, _fin) in sorted(distinct.items()):
            cnt = sum(1 for r in all0_records if r[2] == tid)
            print(f"FINALS-TUPLE {tid} perms={cnt} first-idx={idx} first-perm={perm}")
        first_differing = None
        if canon_rec is not None and len(distinct) > 1:
            for idx, perm, tid, finals in all0_records:
                if tid != canon_rec[2]:
                    diff_rels = sorted(r for r in TARGET_RELS if finals[r] != canon_rec[3][r])
                    first_differing = (idx, perm, tid, diff_rels)
                    break
            print(f"FINALS-FIRST-DIFFERING {first_differing}")

        # --- Task 5: reverse spot-check (canonical + up to 2 other all0) ---
        selected = []
        if 0 in kept:
            selected.append((0, kept[0]))
        for idx in sorted(kept):
            if idx != 0 and len(selected) < 3:
                selected.append((idx, kept[idx]))
        print(f"REVERSE-SELECT idxs={[s[0] for s in selected]} perms={[s[1][2] for s in selected]} "
              f"basis=exact-reverse -R in reverse-application order; return vs S15 pins")
        for idx, (work, order, perm) in selected:
            rev_rcs = []
            for i, tag in enumerate(reversed(order), 1):
                rc, out = run_patch(work, patch_paths[tag], f"rev/perm{idx:03d}/{i}/{tag}",
                                    timeout=2, reverse=True, label="REVERSE", verbose=False)
                rev_rcs.append(rc)
                if rc != 0:
                    print(f"REV perm{idx:03d} step={i} tag={tag} rc={rc} first={failed_line(out)!r}")
                    break
            same = sum(1 for r in TARGET_RELS if pin_of(work / r) == s15_pins[r])
            rej = sorted(str(p.relative_to(work)) for p in work.rglob("*.rej"))
            print(f"REV-RESULT perm{idx:03d} perm={perm} rcs={rev_rcs} return-to-S15={same}/11 rej={rej}")
            if rev_rcs != [0] * 6:
                fails.append(f"reverse perm{idx} rcs != all0 x6: {rev_rcs}")
            if same != 11:
                fails.append(f"reverse perm{idx} return-to-S15 {same}/11 != 11/11")
            if rej:
                fails.append(f"reverse perm{idx} rej: {rej}")

        # --- seed expectation-flip ---
        if seed:
            if first_fail_perm is not None:
                idx0, perm0, ff0 = first_fail_perm
                fails.append(f"SEED expectation-flip: asserted perm{idx0} {perm0} first-fail all-0 (actual {ff0})")
                print(f"SEED-FLIP asserted perm{idx0} all-0 -> FAIL required")
            elif len(distinct) > 1:
                fails.append(f"SEED expectation-flip: asserted distinct finals tuples==1 (actual {len(distinct)})")
                print("SEED-FLIP asserted distinct==1 -> FAIL required")
            else:
                fails.append("SEED expectation-flip: asserted S15 MM == final MM token 13947B (actual 13937B post15)")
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
    print(f"WALL total={elapsed:.1f}s cap=600s")
    if elapsed > 600:
        fails.append(f"wall {elapsed:.1f}s > 600s")
    print("checks: base15 snapshot S15 pins + lane9 MM/DSC tokens, canonical16-21 finals11 POST_SHA, "
          "720 itertools perms fresh S15 copies stop-at-first-fail 2s/step no-force, histogram + 6x6 pair presence "
          "evidence, distinct-tuple finals method, reverse spot return-to-S15, seed-flip, sources+patches re-hash, "
          "scratch clean, wall<=600s")
    print(f"PERM-SUMMARY scanned={len(perms)} all0={len(all0_records)} hist={dict(hist)} distinct={len(distinct)}")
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
