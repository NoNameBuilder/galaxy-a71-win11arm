#!/usr/bin/env python3
"""BUGLESSLANE21 harness (stdlib only): seeded permutation SAMPLE of
steps1-15 (30 perms, identity control = perm00), FD18cont canonical
applied after any perm completing its first 15.

Basis quoted: steps1-15 names lane19/20 (from test-buglesslane20.py):
1 windows-acpi 2 mu-sister-sync 3 fv-trim-fix 4 moorea-fixed-acpi
5 memmap-msa 6 memmap-fwregions 7 memmap-reserved 8 memmap-reserved2
9 gic.fuzz0 10 memmap-modem 11 memmap-heap-fix 12 heap2.fuzz0
13 el3-cnt-enable 14 xhci-input 15 dwc3-host; 16 D1 17 D2 18 D3 19 D4
20 D5 21 gpu-v2. Replay dicts/order imported live from
scripts/test-buglesslane10.py (lane6 verbatim there). Lane20 tokens: S15
MM 13937B 8e35e293d3a50e4746f997a801fe40dfc182a407b9c83714081d65d84ef68121,
DSC 6006B c81bb8cb17b09c27bef11a920eeb1b2a0a1a52fc72aa1cc6157a9122d1c659b9;
FD18cont exhaustive720 from S15 all0, distinct tuples x1.
(1) Baseline canonical21 on scratch copies (tmp/phase-buglesslane21/
only); S15 snapshot copytree after step15 (preserved in scratch during
run), MM/DSC pins vs lane20 S15 tokens; canonical16-21 finals11 vs
lane6 POST_SHA. (2) Sample method: Random(0xB21); perm00 = identity
control (stated, not sampled); perm01..29 = rng.sample([1..15],15)
sequential draws = 30 perms total. Per perm FRESH pristine staged
copies, apply its 15 in perm order stop-at-first-failure (timeout
2s/step, no force, forward only); if 15 complete, apply FD18cont
canonical16-21 on same tree. Outcomes: failAt (fail within perm-15,
status step + FAILED line verbatim) / all0-15only (15 complete, FD
phase then first-failed, FD step+line verbatim) / all0-21 (all 21 ok).
(3) all0-21 finals11 MATCH vs baseline finals + distinct tuple count
(method lane20: sha256(concat sha12s in TARGET_RELS order)[:12]).
(4) Histogram first-fail by canonical step name over 30; application-
position-of-first-fail distribution for positions1..15 (FD-phase fails
counted in name histogram, position noted separately); identity row
verbatim. (5) Reverse spot: first all0-21 SAMPLED perm (idx>=1) if any,
exact-reverse -R of its 21-step application sequence, return vs
SOURCE_PINS pristine 11/11 lane8 INF guard; else canonical baseline
tree reversed with basis stated. --seed flips expectation on first
failing sampled perm -> FAIL rc1. Wall <=600s asserted. patches/ +
references read-only, no new patch files. nice -n 10 patch. Default
removes scratch; PASS rc0, scratch absent.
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
SCRATCH = ROOT / "tmp/phase-buglesslane21"
PATCHDIR = ROOT / "patches"
LANE10_SCRIPT = ROOT / "scripts/test-buglesslane10.py"
EMPTY_PIN = (0, "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855")
S15_MM_TOKEN = (13937, "8e35e293d3a50e4746f997a801fe40dfc182a407b9c83714081d65d84ef68121")
S15_DSC_TOKEN = (6006, "c81bb8cb17b09c27bef11a920eeb1b2a0a1a52fc72aa1cc6157a9122d1c659b9")
NPERM = 30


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
    print("CANON-NUMBERING (lane19/20 basis) 1 windows-acpi 2 mu-sister-sync 3 fv-trim-fix 4 moorea-fixed-acpi "
          "5 memmap-msa 6 memmap-fwregions 7 memmap-reserved 8 memmap-reserved2 9 gic.fuzz0 10 memmap-modem "
          "11 memmap-heap-fix 12 heap2.fuzz0 13 el3-cnt-enable 14 xhci-input 15 dwc3-host 16 D1 17 D2 18 D3 19 D4 20 D5 21 gpu-v2")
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

    shutil.rmtree(SCRATCH, ignore_errors=True)
    baseline_work = SCRATCH / "baseline/work"
    baseline_work.mkdir(parents=True, exist_ok=True)
    stage(baseline_work)
    snapshot_work = SCRATCH / "s15snapshot/work"
    perm_results = []  # (idx, perm15, outcome, ff|None, fd_ff|None, finals|None, mcount|None, tid|None)
    kept_sampled = None  # (label, work, full_order)
    try:
        # --- Task 1: baseline + S15 snapshot ---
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
            print(f"S15-FINAL {rel} {fmt_pin12(s15_pins[rel])}")
        print(f"S15-HEADLINE-MM {fmt_pin(s15_pins[L.MM_REL])} lane20token={'MATCH' if s15_pins[L.MM_REL] == S15_MM_TOKEN else 'DRIFT'}")
        print(f"S15-HEADLINE-DSC {fmt_pin(s15_pins[L.DSC_REL])} lane20token={'MATCH' if s15_pins[L.DSC_REL] == S15_DSC_TOKEN else 'DRIFT'}")
        if s15_pins[L.MM_REL] != S15_MM_TOKEN:
            fails.append(f"S15 MM drift vs lane20 token: {fmt_pin(s15_pins[L.MM_REL])}")
        if s15_pins[L.DSC_REL] != S15_DSC_TOKEN:
            fails.append(f"S15 DSC drift vs lane20 token: {fmt_pin(s15_pins[L.DSC_REL])}")
        rcs16 = []
        for j, tag in enumerate(FORWARD_SEQ[15:], 16):
            rc, out = run_patch(baseline_work, patch_paths[tag], f"base16/{j}/{tag}", timeout=10)
            rcs16.append(rc)
            print(f"BASE16 step={j} tag={tag} patch={PATCHES[tag][0]} rc={rc}")
        print(f"BASELINE-RCS-16-21 {rcs16} BASELINE-RCS-ALL {rcs15 + rcs16}")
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

        # --- Task 2: seeded sample of steps1-15 ---
        rng = random.Random(0xB21)
        identity = list(range(1, 16))
        perms = [identity] + [rng.sample(identity, 15) for _ in range(NPERM - 1)]
        print(f"SAMPLE-METHOD Random(0xB21): perm00=identity control (stated, not sampled); "
              f"perm01..29=rng.sample sequential draws; total={len(perms)}")
        hist_name = collections.Counter()
        hist_pos = collections.Counter()
        fd_fail_pos = []
        for idx, perm in enumerate(perms):
            pid = f"perm{idx:02d}"
            order15 = [FORWARD_SEQ[s - 1] for s in perm]
            print(f"{pid.upper()} perm15={perm}")
            pdir = SCRATCH / pid
            work = pdir / "work"
            work.mkdir(parents=True, exist_ok=True)
            stage(work)
            kind, ff, succeeded = replay_order(work, order15, pid, timeout=2, verbose=False)
            outcome, fd_ff, finals, mcount, tid = None, None, None, None, None
            if ff is not None:
                outcome = "failAt"
                hist_name[ff[1]] += 1
                hist_pos[ff[0]] += 1
                print(f"PERM-ROW idx={idx} perm={perm} outcome=failAt failpos={ff[0]} failtag={ff[1]} canon={ff[2]} "
                      f"rc={ff[4]} line={ff[3]!r} succeeded-before={len(succeeded)}")
            else:
                kind2, fd_ff, succ2 = replay_order(work, FORWARD_SEQ[15:], pid + "fd", timeout=2, verbose=False)
                if fd_ff is not None:
                    outcome = "all0-15only"
                    hist_name[fd_ff[1]] += 1
                    fd_fail_pos.append((idx, fd_ff))
                    print(f"PERM-ROW idx={idx} perm={perm} outcome=all0-15only FD-failpos={fd_ff[0]} fdtag={fd_ff[1]} "
                          f"canon={fd_ff[2]} rc={fd_ff[4]} line={fd_ff[3]!r} fd-succeeded-before={len(succ2)}")
                else:
                    outcome = "all0-21"
                    finals = {rel: pin_of(work / rel) for rel in TARGET_RELS}
                    mcount = sum(1 for r in TARGET_RELS if finals[r] == baseline_finals[r])
                    tid = tuple_id(finals)
                    print(f"PERM-ROW idx={idx} perm={perm} outcome=all0-21 applied=21/21 finalsMATCH={mcount}/11 tuple={tid}")
                    if idx >= 1 and kept_sampled is None:
                        kept_sampled = (pid, work, list(order15) + list(FORWARD_SEQ[15:]))
                    else:
                        shutil.rmtree(pdir, ignore_errors=True)
            if outcome != "all0-21":
                if not (outcome == "all0-21" and kept_sampled is not None and kept_sampled[1] == work):
                    shutil.rmtree(pdir, ignore_errors=True)
            perm_results.append((idx, list(perm), outcome, ff, fd_ff if outcome == "all0-15only" else None, finals, mcount, tid))
            if idx == 0:
                line0 = [l for l in [f"PERM-ROW idx=0 perm={perm} outcome={outcome}"] ]
                print(f"IDENTITY-ROW perm00 identity outcome={outcome} ff={ff} fd_ff={fd_ff} finalsMATCH={mcount} tuple={tid} perm={perm}")
        print(f"PERM-TABLE-ROWS {len(perm_results)} (expect 30)")

        # --- Task 3: finals tuples for all0-21 ---
        all021 = [r for r in perm_results if r[2] == "all0-21"]
        tuples = collections.Counter(r[7] for r in all021)
        print(f"FINALS-TUPLES all0-21-count={len(all021)} distinct-tuples={len(tuples)} {dict(tuples)} "
              f"method=sha256(concat sha12s TARGET_RELS order)[:12] (lane20 basis)")
        for idx, perm, outcome, ff, fd_ff, finals, mcount, tid in all021:
            print(f"FINALS-ROW idx={idx} tuple={tid} finalsMATCH={mcount}/11 perm={perm}")

        # --- Task 4: histograms ---
        for tag in FORWARD_SEQ:
            if hist_name.get(tag, 0):
                print(f"HISTOGRAM-NAME canon={canon_no[tag]} tag={tag} fails-first={hist_name[tag]}")
        print(f"HISTOGRAM-NAME-ALL {dict(hist_name)}")
        print(f"HISTOGRAM-POSITION1-15 {[(p, hist_pos.get(p, 0)) for p in range(1, 16)]}")
        print(f"FD-FAIL-POSITIONS {fd_fail_pos}")
        idres = perm_results[0]
        print(f"IDENTITY-OUTCOME idx=0 outcome={idres[2]} perm={idres[1]} ff={idres[3]} fd_ff={idres[4]} finalsMATCH={idres[6]}")

        # --- Task 5: reverse spot-check ---
        if kept_sampled is not None:
            label, work, order = kept_sampled
            print(f"REVERSE-SELECT {label} basis=first all0-21 sampled perm (idx>=1), exact-reverse -R of its 21-step application sequence")
        else:
            label, work, order = "baseline", baseline_work, list(FORWARD_SEQ)
            print("REVERSE-SELECT baseline basis=no all0-21 sampled perm (idx>=1); canonical tree reversed (SKIP sampled-reverse with this basis)")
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
            sampled_fails = [(r[0], r[1], r[3] or r[4], r[2]) for r in perm_results if r[0] >= 1 and r[2] != "all0-21"]
            if sampled_fails:
                idx0, perm0, ff0, outc0 = sampled_fails[0]
                fails.append(f"SEED expectation-flip: asserted perm{idx0:02d} {outc0} all0-21 (actual ff={ff0} perm={perm0})")
                print(f"SEED-FLIP asserted perm{idx0:02d} all0-21 -> FAIL required")
            else:
                fails.append("SEED expectation-flip: asserted identity finalsMATCH==10 (actual 11)")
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
    outs = collections.Counter(r[2] for r in perm_results)
    print("checks: baseline21 + S15 snapshot lane20 MM/DSC tokens finals11 POST_SHA, Random(0xB21) 30 perms "
          "(perm00 identity control) fresh pristine stop-at-first-fail 2s/step no-force + FD canonical after 15-all0, "
          "all0-21 finals MATCH + distinct tuples lane20 method, name+position histograms, reverse spot INF guard, "
          "seed-flip, sources+patches re-hash, scratch clean, wall<=600s")
    print(f"PERM-SUMMARY outcomes={dict(outs)} hist-name={dict(hist_name)} hist-pos={dict(sorted(hist_pos.items()))} fd-fails={len(fd_fail_pos)}")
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
