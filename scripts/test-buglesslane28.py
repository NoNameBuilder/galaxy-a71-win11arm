#!/usr/bin/env python3
"""BUGLESSLANE28 harness (stdlib only): insertion ladder for s10/s12 at
application positions 4/6/8 (s10) and 4/8/11 (s12), after pos2/pos3
failures in lane27 (+ canonical FD18cont16-21 if all0-15).

Basis quoted: steps1-15 names lane19-27 (from test-buglesslane27.py):
1 windows-acpi 2 mu-sister-sync 3 fv-trim-fix 4 moorea-fixed-acpi
5 memmap-msa 6 memmap-fwregions 7 memmap-reserved 8 memmap-reserved2
9 gic.fuzz0 10 memmap-modem 11 memmap-heap-fix 12 heap2.fuzz0
13 el3-cnt-enable 14 xhci-input 15 dwc3-host; 16 D1 17 D2 18 D3 19 D4
20 D5 21 gpu-v2. Lane27 tokens: pos2 s10 fail@44 pos2, s12 fail@108 pos2;
pos3 s10 fail@44 pos3, s12 fail@108 pos3. Lane26 tokens: front1 s10
fail@44 pos1, s12 fail@108 pos1. Chain s11->s12 (lane13). Replay
dicts/order imported live from scripts/test-buglesslane10.py (lane6
verbatim there).
(1) Baseline canonical21 fuzz0 on scratch copies (tmp/phase-buglesslane28/
only), finals11 vs lane6 POST_SHA (MM/DSC headline). (2) Ladder probes
(6): s10 at application positions 4,6,8 (insert index3,5,7); s12 at
positions 4,8,11 (insert index3,7,10). Method stated per probe in log:
canonical1-15 minus s, s inserted at that index (so application
position = index+1; e.g. s12 pos11 index10 => s12 is 11th applied,
immediately BEFORE s11, NOT after canonical s11 slot — plain seq15
printed per row). Fresh pristine copies, stop-at-first-failure timeout
2s/step no force; if 15 complete apply FD canonical16-21 same tree:
outcomes failAt / all0-15only / all0-21, FAILED line verbatim.
(3) all0-21 finals11 MATCH vs baseline per probe + distinct tuples
(lane20 method: sha256(concat sha12s in TARGET_RELS order)[:12]).
(4) Ladder summary grid per step in log: positions front1/pos2/pos3
quoted (lane26/27 actual tokens hard-quoted, basis stated) + this
round positions actual; first all0 position per step across the full
ladder (front1..this round) stated plainly or NONE. (5) Reverse spot
(lane22 method): first all0-21 probe exact-reverse -R of its 21-step
application sequence, return vs SOURCE_PINS 11/11 lane8 INF guard;
else canonical baseline tree exact-reverse with basis stated.
--seed flips expectation on first failing probe -> FAIL rc1. Wall
<=300s asserted. patches/ + references read-only, no new patch files.
nice -n 10 patch. Default removes scratch; PASS rc0, scratch absent.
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
SCRATCH = ROOT / "tmp/phase-buglesslane28"
PATCHDIR = ROOT / "patches"
LANE10_SCRIPT = ROOT / "scripts/test-buglesslane10.py"
EMPTY_PIN = (0, "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855")
LADDER = [(10, 4), (10, 6), (10, 8), (12, 4), (12, 8), (12, 11)]
# Quoted prior ladder outcomes: (step, insertpos) -> (outcome, fail_line)
PRIOR = {
    (10, 1): ("failAt", "Hunk #1 FAILED at 44."),
    (10, 2): ("failAt", "Hunk #1 FAILED at 44."),
    (10, 3): ("failAt", "Hunk #1 FAILED at 44."),
    (12, 1): ("failAt", "Hunk #1 FAILED at 108."),
    (12, 2): ("failAt", "Hunk #1 FAILED at 108."),
    (12, 3): ("failAt", "Hunk #1 FAILED at 108."),
}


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
    print("CANON-NUMBERING (lane19-27 basis) 1 windows-acpi 2 mu-sister-sync 3 fv-trim-fix 4 moorea-fixed-acpi "
          "5 memmap-msa 6 memmap-fwregions 7 memmap-reserved 8 memmap-reserved2 9 gic.fuzz0 10 memmap-modem "
          "11 memmap-heap-fix 12 heap2.fuzz0 13 el3-cnt-enable 14 xhci-input 15 dwc3-host 16 D1 17 D2 18 D3 19 D4 20 D5 21 gpu-v2")
    print(f"LADDER (step,insertpos)={LADDER} method=remove+insert index=pos-1 in canonical-minus-s list")
    if seed:
        print("SEED-ARMED expectation-flip -> FAIL expected")

    L = load_basis()
    PATCHES, SOURCE_PINS, POST_SHA = L.PATCHES, L.SOURCE_PINS, L.POST_SHA
    FORWARD_SEQ, TARGET_RELS = L.FORWARD_SEQ, L.TARGET_RELS
    canon_no = {tag: i + 1 for i, tag in enumerate(FORWARD_SEQ)}
    print(f"STEPS1-15 {[(i, FORWARD_SEQ[i - 1]) for i in range(1, 16)]}")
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

    def replay_order(work, order, label, timeout=2, verbose=False):
        succeeded = []
        for pos, tag in enumerate(order, 1):
            rc, out = run_patch(work, patch_paths[tag], f"{label}/pos{pos}/{tag}", timeout=timeout, verbose=verbose)
            if rc == 0:
                succeeded.append(tag)
                continue
            ff = (pos, tag, canon_no[tag], failed_line(out), rc)
            return ("timeout" if rc == "TIMEOUT" else "first-fail"), ff, succeeded
        return "all-0", None, succeeded

    def tuple_id(finals):
        joined = "".join((finals[r][1][:12] if finals[r] else "ABSENT") for r in TARGET_RELS)
        return hashlib.sha256(joined.encode()).hexdigest()[:12]

    def seq(step_nos):
        return [FORWARD_SEQ[i - 1] for i in step_nos]

    def inserted(s, pos):
        lst = [x for x in range(1, 16) if x != s]
        lst.insert(pos - 1, s)
        return lst

    shutil.rmtree(SCRATCH, ignore_errors=True)
    baseline_work = SCRATCH / "baseline/work"
    baseline_work.mkdir(parents=True, exist_ok=True)
    stage(baseline_work)
    probe_results = []  # (pid, step, insertpos, seq15, outcome, ff|None, fd_ff|None, finals|None, mcount|None, tid|None)
    kept_first_all021 = None
    try:
        # --- Task 1: baseline canonical21 ---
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

        # --- Task 2: ladder probes (6) ---
        for s, pos in LADDER:
            pid = f"s{s:02d}-pos{pos:02d}"
            s15 = inserted(s, pos)
            basis = (f"s{s} removed from canonical1-15, inserted at application position{pos} "
                     f"(index{pos - 1} in minus-s list); seq15 plain below")
            if s == 12 and pos == 11:
                basis += "; note pos11 = s12 11th applied, immediately BEFORE s11 (seq shows ...10,12,11...), NOT after s11 slot"
            order15 = seq(s15)
            print(f"{pid.upper()} basis={basis} seq15={s15}")
            pdir = SCRATCH / pid
            work = pdir / "work"
            work.mkdir(parents=True, exist_ok=True)
            stage(work)
            _kind, ff, succeeded = replay_order(work, order15, pid, timeout=2, verbose=False)
            outcome, fd_ff, finals, mcount, tid = None, None, None, None, None
            if ff is not None:
                outcome = "failAt"
                print(f"PROBE-ROW {pid} step={s} insertpos={pos} outcome=failAt failpos={ff[0]} failtag={ff[1]} canon={ff[2]} "
                      f"rc={ff[4]} line={ff[3]!r} succeeded-before={len(succeeded)} seq15={s15}")
            else:
                _k2, fd_ff, succ2 = replay_order(work, FORWARD_SEQ[15:], pid + "fd", timeout=2, verbose=False)
                if fd_ff is not None:
                    outcome = "all0-15only"
                    print(f"PROBE-ROW {pid} step={s} insertpos={pos} outcome=all0-15only FD-failpos={fd_ff[0]} fdtag={fd_ff[1]} "
                          f"canon={fd_ff[2]} rc={fd_ff[4]} line={fd_ff[3]!r} fd-succeeded-before={len(succ2)} seq15={s15}")
                else:
                    outcome = "all0-21"
                    finals = {rel: pin_of(work / rel) for rel in TARGET_RELS}
                    mcount = sum(1 for r in TARGET_RELS if finals[r] == baseline_finals[r])
                    tid = tuple_id(finals)
                    print(f"PROBE-ROW {pid} step={s} insertpos={pos} outcome=all0-21 applied=21/21 finalsMATCH={mcount}/11 tuple={tid} seq15={s15}")
                    if kept_first_all021 is None:
                        kept_first_all021 = (pid, work, list(order15) + list(FORWARD_SEQ[15:]))
            if not (outcome == "all0-21" and kept_first_all021 is not None and kept_first_all021[1] == work):
                shutil.rmtree(pdir, ignore_errors=True)
            probe_results.append((pid, s, pos, list(s15), outcome,
                                  ff if outcome == "failAt" else None,
                                  fd_ff if outcome == "all0-15only" else None, finals, mcount, tid))
        print(f"PROBE-TABLE-ROWS {len(probe_results)} (expect 6)")

        # --- Task 3: finals tuples ---
        all021 = [r for r in probe_results if r[4] == "all0-21"]
        tuples = collections.Counter(r[9] for r in all021)
        print(f"FINALS-TUPLES all0-21-count={len(all021)} distinct={len(tuples)} {dict(tuples)} "
              f"method=sha256(concat sha12s TARGET_RELS order)[:12] (lane20 basis)"
              + (" statement: x0, no all0-21 probe" if not all021 else ""))
        for pid, s, ins, _s15, _outc, _ff, _fdff, _fin, mcount, tid in all021:
            print(f"FINALS-ROW {pid} step={s} insertpos={ins} finalsMATCH={mcount}/11 tuple={tid}")

        # --- Task 4: ladder summary grid (quoted prior + this round actual) ---
        actual = {(r[1], r[2]): (r[4], (r[5] or r[6])[3] if (r[5] or r[6]) else None) for r in probe_results}
        for s in (10, 12):
            positions = [1, 2, 3] + sorted(p for (ss, p) in actual if ss == s)
            grid = {}
            for p in positions:
                if (s, p) in PRIOR:
                    grid[p] = f"failAt {PRIOR[(s, p)][1]} (quoted lane26 front1/lane27 pos2,pos3)"
                else:
                    oc, line = actual[(s, p)]
                    grid[p] = f"{oc} {line}" if oc != "all0-21" else "all0-21"
            first_all0 = next((p for p in positions if grid[p].startswith("all0-21")), None)
            print(f"LADDER-GRID s{s} {grid} first-all0-position={first_all0 if first_all0 is not None else 'NONE'} "
                  f"(full ladder front1,pos2,pos3 quoted + this round)")

        # --- Task 5: reverse spot-check (lane22 method) ---
        if kept_first_all021 is not None:
            label, work, order = kept_first_all021
            print(f"REVERSE-SELECT {label} basis=first all0-21 probe, exact-reverse -R of its 21-step application sequence (lane22 method)")
        else:
            label, work, order = "baseline", baseline_work, list(FORWARD_SEQ)
            print("REVERSE-SELECT baseline basis=no all0-21 probe (SKIP probe-reverse stated); canonical tree exact-reverse21")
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
            ff_probes = [(r[0], r[1], r[2], r[4], r[5] or r[6]) for r in probe_results if r[4] != "all0-21"]
            if ff_probes:
                pid0, s0, ins0, outc0, ff0 = ff_probes[0]
                fails.append(f"SEED expectation-flip: asserted {pid0} s{s0}pos{ins0} {outc0} all0-21 (actual ff={ff0})")
                print(f"SEED-FLIP asserted {pid0} all0-21 -> FAIL required")
            else:
                fails.append("SEED expectation-flip: asserted baseline MM final==13937B S15-token (actual 13947B final)")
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
    print("checks: baseline21 finals11 POST_SHA, ladder s10 pos4/6/8 + s12 pos4/8/11 (s12pos11 before-s11 seq stated) + FD canonical "
          "after all0-15 stop-first-fail 2s/step no-force, all0-21 finals MATCH + distinct tuples lane20 method, ladder grid quoted+actual "
          "first-all0/NONE, reverse spot INF guard lane22 method, seed-flip, sources+patches re-hash, scratch clean, wall<=300s")
    print(f"PROBE-SUMMARY {[(p, s, ins, o) for p, s, ins, _sq, o, _f, _fd, _fin, _m, _t in probe_results]}")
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
