#!/usr/bin/env python3
"""BUGLESSLANE19 harness (stdlib only): full-reverse and block-reverse
APPLICATION-order probes on pristine copies (distinct from lane18, where
application order stayed canonical-relative and only the set grew in
reverse).

Basis quoted: canonical numbering lane12-18 (full list quoted in
test-buglesslane18.py): 1 windows-acpi 2 mu-sister-sync 3 fv-trim-fix
4 moorea-fixed-acpi 5 memmap-msa 6 memmap-fwregions 7 memmap-reserved
8 memmap-reserved2 9 gic.fuzz0 10 memmap-modem 11 memmap-heap-fix
12 heap2.fuzz0 13 el3-cnt-enable 14 xhci-input 15 dwc3-host
16 sec-heap-lookup-fix(D1) 17 silicbug1-d2(D2) 18 silicbug1-d3(D3)
19 silicbug1-d4(D4) 20 silicbug1-d5(D5) 21 merged10-gpu0-crs-v2.
Lane17/18 tokens: forward trajectory counts 1,1,1,2,3,3,3,4,5,7,7,7,7,9,10,11;
reverse-set trajectory counts 1,2,2,3,3,3,4,4,5,6,6,7,7,8,10,11 (both all0,
canonical-relative application). Lane13 required-fail chains context:
s1->s4 s5->s6 s6->s7 s7->s11 s8->s18 s11->s12. Replay dicts/order imported
live from scripts/test-buglesslane10.py (lane6 verbatim there).
(1) Baseline canonical forward 21 fuzz0 on scratch copies
(tmp/phase-buglesslane19/ only), finals11 vs lane6 POST_SHA (MM/DSC
headline). (2) Full-reverse application 21->1 stop-at-first-failure.
(3) Block A: 15->1 then 16->21 canonical. Block B: 1->15 canonical then
21->16 reversed. Block C: FD18cont-only reversed (21->16) after canonical
1-15 — sequence IDENTICAL to B (asserted in code); run once under B,
stated honestly, not re-run under C. (4) Successor probes: D canonical
with last two swapped in application order (...,19,21,20); E canonical
with step21 applied at position 16 (immediately after step15, before D1).
All probes: FRESH pristine copies, forward patch only (NO -R), NO force,
timeout 2s/step, stop-at-first-failure, FAILED hunk first line verbatim,
succeeded-before-fail list recorded. (5) Finals sanity: any all-0 probe
finals11 MATCH count vs baseline finals + differing rels list.
--seed flips an expectation on an actual first-fail (else finals) ->
FAIL rc1. Wall <=300s asserted. patches/ + references read-only, no new
patch files. nice -n 10 patch. Default removes scratch; PASS rc0 absent.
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
SCRATCH = ROOT / "tmp/phase-buglesslane19"
PATCHDIR = ROOT / "patches"
LANE10_SCRIPT = ROOT / "scripts/test-buglesslane10.py"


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


def run_patch(tree, patch_path, tag, timeout=2, label="APPLY"):
    cmd = ["nice", "-n", "10", "patch", "--batch", "--fuzz=0",
           "-p1", "-d", str(tree), "-i", str(pathlib.Path(patch_path).resolve())]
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
    print("CANON-NUMBERING (lane12-18 basis, full) 1 windows-acpi 2 mu-sister-sync 3 fv-trim-fix 4 moorea-fixed-acpi "
          "5 memmap-msa 6 memmap-fwregions 7 memmap-reserved 8 memmap-reserved2 9 gic.fuzz0 10 memmap-modem "
          "11 memmap-heap-fix 12 heap2.fuzz0 13 el3-cnt-enable 14 xhci-input 15 dwc3-host 16 D1 17 D2 18 D3 19 D4 20 D5 21 gpu-v2")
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

    def stage(work):
        for rel in TARGET_RELS:
            src = L.src_path(rel)
            if src.is_file():
                dst = work / rel
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(src, dst)

    def replay_order(work, order, label, timeout=2):
        succeeded = []
        for pos, tag in enumerate(order, 1):
            rc, out = run_patch(work, patch_paths[tag], f"{label}/pos{pos}/{tag}", timeout=timeout)
            if rc == 0:
                succeeded.append((pos, canon_no[tag], tag))
                continue
            ff = (pos, tag, canon_no[tag], failed_line(out), rc)
            print(f"{label.upper()}-FIRSTFAIL pos={pos} canon-step={canon_no[tag]} tag={tag} rc={rc} line={ff[3]!r}")
            return ("timeout" if rc == "TIMEOUT" else "first-fail"), ff, succeeded
        return "all-0", None, succeeded

    # Probe application sequences (by canonical step numbers)
    def seq(step_nos):
        return [FORWARD_SEQ[i - 1] for i in step_nos]

    seq_fullrev = seq(list(range(21, 0, -1)))
    seq_blockA = seq(list(range(15, 0, -1)) + list(range(16, 22)))
    seq_blockB = seq(list(range(1, 16)) + list(range(21, 15, -1)))
    seq_blockC = seq(list(range(1, 16)) + list(range(21, 15, -1)))  # FD18cont reversed after 1-15
    seq_swapD = seq(list(range(1, 20)) + [21, 20])
    seq_posE = seq(list(range(1, 16)) + [21] + list(range(16, 21)))
    blockBC_identical = seq_blockB == seq_blockC
    print(f"BLOCKBC-SEQUENCE-IDENTICAL B==C: {blockBC_identical} (C = 1-15 canonical + 21->16; same sequence as B by definition)")
    probes = [
        ("fullrev", seq_fullrev, "application 21->1"),
        ("blockA", seq_blockA, "15->1 then 16->21 canonical"),
        ("blockBC", seq_blockB, "1->15 canonical then 21->16 reversed (= blockC sequence, run once)"),
        ("swaplast2120", seq_swapD, "canonical 1..19 then application 21,20 (last two swapped)"),
        ("s21pos16", seq_posE, "canonical 1..15 then step21 at position16, then 16..20 canonical"),
    ]

    shutil.rmtree(SCRATCH, ignore_errors=True)
    baseline_work = SCRATCH / "baseline/work"
    baseline_work.mkdir(parents=True, exist_ok=True)
    stage(baseline_work)
    probe_results = []  # (pid, basis, kind, ff, succeeded, finals|None, match_count|None)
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
            print(f"BASELINE-FINAL {rel} {fmt_pin12(got)} expect={fmt_pin12(want)} full={fmt_pin(got)} {'MATCH' if ok else 'DRIFT'}")
        print(f"BASELINE-FINAL-MATCH {match}/{len(TARGET_RELS)}")
        print(f"BASELINE-HEADLINE-MM {fmt_pin(baseline_finals[L.MM_REL])} "
              f"{'MATCH' if baseline_finals[L.MM_REL] == POST_SHA[L.MM_REL] else 'DRIFT'}")
        print(f"BASELINE-HEADLINE-DSC {fmt_pin(baseline_finals[L.DSC_REL])} "
              f"{'MATCH' if baseline_finals[L.DSC_REL] == POST_SHA[L.DSC_REL] else 'DRIFT'}")
        if match != len(TARGET_RELS):
            fails.append(f"baseline finals {match}/{len(TARGET_RELS)} != all")

        # --- Tasks 2-4: application-order probes ---
        for pid, order, basis in probes:
            print(f"{pid.upper()} basis={basis} application-canon={[canon_no[t] for t in order]}")
            pdir = SCRATCH / pid
            work = pdir / "work"
            work.mkdir(parents=True, exist_ok=True)
            stage(work)
            kind, ff, succeeded = replay_order(work, order, pid)
            finals, mcount = None, None
            if ff is None:
                finals = {rel: pin_of(work / rel) for rel in TARGET_RELS}
                mcount = sum(1 for r in TARGET_RELS if finals[r] == baseline_finals[r])
                diff_rels = sorted(r for r in TARGET_RELS if finals[r] != baseline_finals[r])
                print(f"PROBE-ROW {pid} outcome=all0 applied=21/21 finalsMATCH={mcount}/11 differing-rels={diff_rels}")
                if mcount < 11:
                    for rel in TARGET_RELS:
                        got, base = finals[rel], baseline_finals[rel]
                        print(f"PROBE-FINAL {pid} {rel} baseline={fmt_pin12(base)} probe={fmt_pin12(got)} "
                              f"{'MATCH' if got == base else 'DIFFER'}")
            else:
                print(f"PROBE-ROW {pid} outcome={kind} failpos={ff[0]} failtag={ff[1]} canon={ff[2]} rc={ff[4]} "
                      f"line={ff[3]!r} succeeded-before={len(succeeded)} succeeded-list={succeeded}")
            if pid == "fullrev":
                print(f"FULLREV-SUCCEEDED-BEFORE-FAIL count={len(succeeded)} list={succeeded}")
            probe_results.append((pid, basis, kind, ff, succeeded, finals, mcount))
            shutil.rmtree(pdir, ignore_errors=True)
        print(f"PROBE-TABLE-ROWS {len(probe_results)} (expect 5 run = fullrev, blockA, blockBC-once-for-B-and-C, swaplast, s21pos16)")

        # --- seed expectation-flip ---
        if seed:
            ff_probes = [(pid, ff) for pid, _b, kind, ff, _s, _fin, _mc in probe_results if kind != "all-0"]
            if ff_probes:
                pid0, ff0 = ff_probes[0]
                fails.append(f"SEED expectation-flip: asserted {pid0} first-fail all-0 (actual {ff0})")
                print(f"SEED-FLIP asserted {pid0} all-0 -> FAIL required")
            else:
                partial = [(pid, mc) for pid, _b, kind, _ff, _s, _fin, mc in probe_results if kind == "all-0" and mc != 11]
                if partial:
                    pid0, mc0 = partial[0]
                    fails.append(f"SEED expectation-flip: asserted {pid0} finals 11/11 (actual {mc0}/11)")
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
    print("checks: baseline 21 rc0 + POST_SHA finals11 MM/DSC headline, full-reverse + blockA + blockBC(run-once=B=C identical) "
          "+ swaplast2120 + s21pos16 application probes stop-at-first-fail 2s/step no-force forward-only, "
          "all0 finals11 MATCH counts, seed-flip in --seed mode, sources+patches re-hash, scratch clean, wall<=300s")
    print(f"PROBE-SUMMARY {[(p, k, (ff[1], ff[3]) if ff else mc) for p, _b, k, ff, _s, _fin, mc in probe_results]}")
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
