#!/usr/bin/env python3
"""BUGLESSLANE181 harness (stdlib only): canonical 21-step re-verification.

Basis quoted: replay dicts/order imported live from scripts/test-buglesslane10.py
(lane6 verbatim there). Numbering: 1 windows-acpi 2 mu-sister-sync 3 fv-trim-fix
4 moorea-fixed-acpi 5 memmap-msa 6 memmap-fwregions 7 memmap-reserved
8 memmap-reserved2 9 gic.fuzz0 (a71pkg-gic-timer-fix.patch.fuzz0.patch)
10 memmap-modem 11 memmap-heap-fix 12 heap2.fuzz0
(memmap-heap2-fix.patch.fuzz0.patch) 13 el3-cnt-enable 14 xhci-input
15 dwc3-host 16 D1 17 D2 18 D3 19 D4 20 D5 21 gpu-v2. Expected finals tokens:
11/11 vs lane6 POST_SHA (MM sha12 prefix 0fec3c1dσ-style headline, DSC c81bb8cb).
(1) Baseline canonical21 forward fuzz0 on scratch copies (tmp/phase-buglesslane181/
only, pristine files copied from /home/signalss/a71/uefi + acpi/, never edited),
finals11 full pins verbatim + headline MM/DSC vs POST_SHA; then exact-reverse
-R 21..1 on baseline tree, return vs SOURCE_PINS 11/11 with lane8 INF guard.
(2) .fuzz0 regens: fresh pristine-staged trees, canonical predecessors applied,
regen step applied fuzz0 rc0, target pin == baseline prefix pin at that step
(captured after step9/step12 in baseline), then remaining steps to 21 and
finals11 identical to stacked baseline finals. Raw-pristine-alone regen probe
logged info-only (no predecessors; heap2 contexts are created by predecessors).
(3) FD18cont order-free spot: steps1-15 canonical then 6 distinct permuted
16-21 orders, all0 and finals tuple (lane20 method sha256(concat sha12s in
TARGET_RELS order)[:12]) single == baseline tuple, finals MATCH 11/11 each.
REQUIRED-FAIL LOO chains s1->s4, s5->s6, s6->s7, s7->s11, s8->s18(D3), s11->s12:
omit predecessor only, canonical 1..successor (stop first failure, 2s/step),
assert first-fail is exactly successor rc1.
(4) Fuzz: stdlib random.Random(0xB181), 12 cases cycling lane10 mutate classes
(whitespace/token/dsc-delete/truncate) on scratch copies before replay,
case replay wall bounded <=2s (per-step timeout = remaining case budget),
stop-at-first-fail, rc in {0,1} or timeout classified. Unmutated baseline
finals printed verbatim as reference before fuzz; all-0 fuzz finals match-count
vs baseline printed (mutated lines may legitimately persist). --seed flips
expectation on first known-fail fuzz case -> FAIL rc1. Wall <=300s asserted.
patches/ + references read-only, nice -n 10 patch. Default removes scratch;
PASS rc0, scratch absent.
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
SCRATCH = ROOT / "tmp/phase-buglesslane181"
PATCHDIR = ROOT / "patches"
LANE10_SCRIPT = ROOT / "scripts/test-buglesslane10.py"
EMPTY_PIN = (0, "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855")
CHAINS = [(1, 4), (5, 6), (6, 7), (7, 11), (8, 18), (11, 12)]
FD_PERMS = [
    [21, 20, 19, 18, 17, 16],
    [18, 16, 21, 17, 20, 19],
    [20, 21, 16, 18, 19, 17],
    [19, 17, 16, 21, 18, 20],
    [21, 16, 19, 20, 17, 18],
    [17, 18, 19, 20, 21, 16],
]
NCASES = 12
CASE_BUDGET_S = 2.0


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
    print("CANON 1 windows-acpi 2 mu-sister-sync 3 fv-trim-fix 4 moorea-fixed-acpi 5 memmap-msa "
          "6 memmap-fwregions 7 memmap-reserved 8 memmap-reserved2 9 gic.fuzz0 10 memmap-modem "
          "11 memmap-heap-fix 12 heap2.fuzz0 13 el3-cnt-enable 14 xhci-input 15 dwc3-host "
          "16 D1 17 D2 18 D3 19 D4 20 D5 21 gpu-v2")
    if seed:
        print("SEED-ARMED expectation-flip: first known-fail fuzz case asserted all-0 -> FAIL expected")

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
        work.mkdir(parents=True, exist_ok=True)
        for rel in TARGET_RELS:
            src = L.src_path(rel)
            if src.is_file():
                dst = work / rel
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(src, dst)

    def finals_of(work):
        return {rel: pin_of(work / rel) for rel in TARGET_RELS}

    def tuple_id(finals):
        joined = "".join((finals[r][1][:12] if finals[r] else "ABSENT") for r in TARGET_RELS)
        return hashlib.sha256(joined.encode()).hexdigest()[:12]

    def replay_steps(work, step_nos, label, timeout=2, verbose=False):
        """Stop-at-first-failure. Returns (ff|None, succeeded_step_nos, rcs). ff=(pos,canon,tag,rc,line)."""
        succeeded, rcs = [], []
        for pos, sno in enumerate(step_nos, 1):
            tag = FORWARD_SEQ[sno - 1]
            rc, out = run_patch(work, patch_paths[tag], f"{label}/pos{pos}/s{sno}/{tag}", timeout=timeout, verbose=verbose)
            rcs.append(rc)
            if rc == 0:
                succeeded.append(sno)
                continue
            return (pos, sno, tag, rc, failed_line(out)), succeeded, rcs
        return None, succeeded, rcs

    shutil.rmtree(SCRATCH, ignore_errors=True)
    baseline_work = SCRATCH / "baseline/work"
    classifications = []
    try:
        # --- Task 1: baseline forward 21 fuzz0 ---
        stage(baseline_work)
        pristine = finals_of(baseline_work)
        for rel in TARGET_RELS:
            if pristine[rel] != SOURCE_PINS[rel]:
                fails.append(f"baseline pristine mismatch {rel}: {pristine[rel]} != {SOURCE_PINS[rel]}")
        rcs, prefix_pins = [], {}
        for sno, tag in enumerate(FORWARD_SEQ, 1):
            rc, out = run_patch(baseline_work, patch_paths[tag], f"base/{sno}/{tag}", timeout=2)
            rcs.append(rc)
            print(f"BASELINE step={sno} tag={tag} patch={PATCHES[tag][0]} rc={rc}")
            if rc != 0:
                print(f"BASELINE-FAILURE step={sno} tag={tag} firstline={failed_line(out)!r}")
                break
            if sno in (9, 12):
                prefix_pins[sno] = finals_of(baseline_work)
        print(f"BASELINE-RCS {rcs}")
        if rcs != [0] * 21:
            fails.append(f"baseline rcs {rcs} != all0 x21")
        baseline_finals = finals_of(baseline_work)
        match = 0
        for rel in TARGET_RELS:
            got, want = baseline_finals[rel], POST_SHA[rel]
            ok = got == want
            match += ok
            print(f"BASELINE-FINAL {rel} {fmt_pin(got)} expect={fmt_pin(want)} full-sha12={got[1][:12] if got else 'ABSENT'} "
                  f"{'MATCH' if ok else 'DRIFT'}")
        print(f"BASELINE-FINAL-MATCH {match}/11")
        print(f"BASELINE-HEADLINE-MM {fmt_pin(baseline_finals[L.MM_REL])} prefix12={baseline_finals[L.MM_REL][1][:12]} "
              f"{'MATCH' if baseline_finals[L.MM_REL] == POST_SHA[L.MM_REL] else 'DRIFT'}")
        print(f"BASELINE-HEADLINE-DSC {fmt_pin(baseline_finals[L.DSC_REL])} prefix12={baseline_finals[L.DSC_REL][1][:12]} "
              f"{'MATCH' if baseline_finals[L.DSC_REL] == POST_SHA[L.DSC_REL] else 'DRIFT'}")
        if match != 11:
            fails.append(f"baseline finals {match}/11 != 11/11")
        for sno, rel in ((9, L.DSC_REL), (12, L.MM_REL)):
            pin = prefix_pins.get(sno, {}).get(rel)
            print(f"BASELINE-PREFIX after-step{sno} {rel} {fmt_pin(pin)}")
        baseline_tuple = tuple_id(baseline_finals)
        print(f"BASELINE-TUPLE {baseline_tuple} method=sha256(concat sha12s TARGET_RELS)[:12]")

        # --- Task 1b: exact-reverse 21..1 ---
        rev_rcs = []
        for sno in range(21, 0, -1):
            tag = FORWARD_SEQ[sno - 1]
            rc, out = run_patch(baseline_work, patch_paths[tag], f"rev/s{sno}/{tag}", timeout=2, reverse=True, label="REVERSE")
            rev_rcs.append(rc)
            print(f"REV step={sno} tag={tag} rc={rc}" + (f" first={failed_line(out)!r}" if rc != 0 else ""))
            if rc == "TIMEOUT":
                break
        inf_path = baseline_work / L.INF_REL
        leftover = pin_of(inf_path)
        print(f"REV-INF after-reverse {fmt_pin(leftover)} pristine={fmt_pin(SOURCE_PINS[L.INF_REL])}")
        if leftover == EMPTY_PIN and SOURCE_PINS[L.INF_REL] is None:
            inf_path.unlink()
            print("REV-INF-RM removed 0B leftover (lane8 guard)")
        rev_finals = finals_of(baseline_work)
        same = sum(1 for r in TARGET_RELS if rev_finals[r] == SOURCE_PINS[r])
        for rel in TARGET_RELS:
            print(f"REV-RETURN {rel} pristine={fmt_pin(SOURCE_PINS[rel])} after={fmt_pin(rev_finals[rel])} "
                  f"identical={'YES' if rev_finals[rel] == SOURCE_PINS[rel] else 'NO'}")
        rej = sorted(str(p.relative_to(baseline_work)) for p in baseline_work.rglob("*.rej"))
        print(f"REVERSE-RESULT rcs={rev_rcs} return={same}/11 rej={rej}")
        if rev_rcs != [0] * 21:
            fails.append(f"reverse rcs {rev_rcs} != all0 x21")
        if same != 11:
            fails.append(f"reverse return {same}/11 != 11/11")
        if rej:
            fails.append(f"reverse rej: {rej}")
        shutil.rmtree(SCRATCH / "baseline", ignore_errors=True)

        # --- Task 2: .fuzz0 regens from pristine-staged stacked prefix ---
        regen_rows = []
        for sno, rel in ((9, L.DSC_REL), (12, L.MM_REL)):
            tag = FORWARD_SEQ[sno - 1]
            rid = f"regen{sno}-{tag}"
            rdir = SCRATCH / rid
            work = rdir / "work"
            stage(work)
            ff1, succ1, _ = replay_steps(work, list(range(1, sno)), rid + "-pre", timeout=2)
            pre_pin = pin_of(work / rel)
            ff2, succ2, rcs2 = (None, [], [])
            post_pin, fin, mcount, tid = None, None, None, None
            if ff1 is None:
                rc, out = run_patch(work, patch_paths[tag], f"{rid}/s{sno}/{tag}", timeout=2)
                print(f"REGEN {rid} step={sno} tag={tag} patch={PATCHES[tag][0]} pre={fmt_pin(pre_pin)} rc={rc}"
                      + (f" first={failed_line(out)!r}" if rc != 0 else ""))
                post_pin = pin_of(work / rel)
                want_prefix = prefix_pins.get(sno, {}).get(rel)
                print(f"REGEN-PREFIX {rid} target={rel} post={fmt_pin(post_pin)} baseline-prefix={fmt_pin(want_prefix)} "
                      f"{'MATCH' if post_pin == want_prefix else 'DRIFT'}")
                if rc != 0:
                    ff2 = (1, sno, tag, rc, failed_line(out))
                else:
                    ff3, succ3, _ = replay_steps(work, list(range(sno + 1, 22)), rid + "-post", timeout=2)
                    ff2 = ff3
                    if ff3 is None:
                        fin = finals_of(work)
                        mcount = sum(1 for r in TARGET_RELS if fin[r] == baseline_finals[r])
                        tid = tuple_id(fin)
            else:
                print(f"REGEN {rid} predecessors ff={ff1}")
            print(f"REGEN-ROW {rid} step={sno} tag={tag} predff={ff1} regenff={ff2} postmatch="
                  f"{post_pin == prefix_pins.get(sno, {}).get(rel)} finalsMATCH={mcount}/11 tuple={tid} basetuple={baseline_tuple}")
            ok = (ff1 is None and ff2 is None and post_pin == prefix_pins.get(sno, {}).get(rel)
                  and mcount == 11 and tid == baseline_tuple)
            if not ok:
                fails.append(f"regen s{sno} {tag} failed ok={ok} predff={ff1} regenff={ff2} finalsMATCH={mcount} tuple={tid}")
            regen_rows.append((sno, tag, ok, post_pin, mcount, tid))
            shutil.rmtree(rdir, ignore_errors=True)
            # raw-pristine-alone info probe (no predecessors)
            raw = SCRATCH / (rid + "-raw/work")
            stage(raw)
            rc_raw, out_raw = run_patch(raw, patch_paths[tag], f"{rid}-raw/s{sno}/{tag}", timeout=2, verbose=False)
            print(f"REGEN-RAWALONE {rid} basis=info-only raw-pristine-no-predecessors rc={rc_raw} "
                  f"targetpin={fmt_pin(pin_of(raw / rel))} line={failed_line(out_raw)!r}")
            shutil.rmtree(SCRATCH / (rid + "-raw"), ignore_errors=True)
        print(f"REGEN-SUMMARY {[(s, t, ok) for s, t, ok, _p, _m, _tid in regen_rows]}")

        # --- Task 3a: FD18cont steps16-21 order-free spot (>=5 distinct) ---
        perm_rows = []
        seen_tuples = []
        for idx, perm in enumerate(FD_PERMS, 1):
            pid = f"fdperm{idx}"
            pdir = SCRATCH / pid
            work = pdir / "work"
            stage(work)
            ff1, _s1, _ = replay_steps(work, list(range(1, 16)), pid + "-pre15", timeout=2)
            ff2, fin, mcount, tid = None, None, None, None
            if ff1 is None:
                ff2, _s2, _ = replay_steps(work, perm, pid + "-fd", timeout=2)
                if ff2 is None:
                    fin = finals_of(work)
                    mcount = sum(1 for r in TARGET_RELS if fin[r] == baseline_finals[r])
                    tid = tuple_id(fin)
                    seen_tuples.append(tid)
            print(f"FD-PERM-ROW {pid} order={perm} pre15ff={ff1} fdff={ff2} finalsMATCH={mcount}/11 tuple={tid} basetuple={baseline_tuple}")
            perm_rows.append((pid, list(perm), ff1, ff2, mcount, tid))
            if not (ff1 is None and ff2 is None and mcount == 11 and tid == baseline_tuple):
                fails.append(f"fdperm{idx} order={perm} failed preff={ff1} fdff={ff2} finalsMATCH={mcount} tuple={tid}")
            shutil.rmtree(pdir, ignore_errors=True)
        distinct_orders = {tuple(p) for p in FD_PERMS}
        print(f"FD-PERM-SUMMARY orders={len(FD_PERMS)} distinct-orders={len(distinct_orders)} distinct-tuples={len(set(seen_tuples))} tuples={seen_tuples}")
        if len(distinct_orders) < 5:
            fails.append(f"fd perm distinct orders {len(distinct_orders)} < 5")
        if len(set(seen_tuples)) != 1:
            fails.append(f"fd perm distinct tuples {len(set(seen_tuples))} != 1")

        # --- Task 3b: REQUIRED-FAIL LOO chains ---
        loo_rows = []
        for pred, succ in CHAINS:
            lid = f"loo{pred}to{succ}"
            ldir = SCRATCH / lid
            work = ldir / "work"
            stage(work)
            steps = [i for i in range(1, succ + 1) if i != pred]
            ff, succeeded, _rcs = replay_steps(work, steps, lid, timeout=2)
            tag_succ = FORWARD_SEQ[succ - 1]
            ok = ff is not None and ff[1] == succ and ff[2] == tag_succ and ff[3] == 1
            print(f"LOO-ROW omit=s{pred} succ=s{succ}({tag_succ}) steps={steps} succeeded={succeeded} "
                  f"ffpos={ff[0] if ff else None} ffcanon={ff[1] if ff else None} fftag={ff[2] if ff else None} "
                  f"rc={ff[3] if ff else None} line={(ff[4] if ff else None)!r} {'REQUIRED-FAIL-OK' if ok else 'CHAIN-MISS'}")
            loo_rows.append((pred, succ, ff, ok))
            if not ok:
                fails.append(f"LOO chain s{pred}->s{succ} expected first-fail at s{succ} rc1, got ff={ff}")
            shutil.rmtree(ldir, ignore_errors=True)
        print(f"LOO-SUMMARY {[(a, b, ok, (ff[1], ff[2], ff[4]) if ff else None) for a, b, ff, ok in loo_rows]}")

        # --- Task 4: seeded fuzz Random(0xB181), <=2s/case ---
        print("FUZZ-BASELINE-FINALS-VERBATIM (unmutated, full pins):")
        for rel in TARGET_RELS:
            print(f"FUZZ-BASELINE-FINAL {rel} {fmt_pin(baseline_finals[rel])}")
        rng = random.Random(0xB181)
        classes = ["whitespace", "token", "dsc-delete", "truncate"]
        fuzz_rows = []
        for ci in range(NCASES):
            caseid = f"case{ci:02d}"
            cls = classes[ci % 4]
            cdir = SCRATCH / caseid
            work = cdir / "work"
            stage(work)
            specd = L.mutate(rng, cls, work)
            mut_file = specd["file"]
            print(f"FUZZ-CASE {caseid} class={cls} file={mut_file} line1={specd.get('line1')} detail={specd.get('detail')!r} "
                  f"line={specd.get('line')!r} mutpin={fmt_pin(pin_of(work / mut_file))}")
            case_t0 = time.time()
            ff, succeeded, case_rcs = None, [], []
            for pos, tag in enumerate(FORWARD_SEQ, 1):
                remaining = CASE_BUDGET_S - (time.time() - case_t0)
                if remaining <= 0:
                    ff = (pos, pos, tag, "TIMEOUT-BUDGET", f"case budget {CASE_BUDGET_S}s exhausted")
                    break
                rc, out = run_patch(work, patch_paths[tag], f"{caseid}/s{pos}/{tag}",
                                    timeout=max(0.05, min(2.0, remaining)), verbose=False)
                case_rcs.append(rc)
                if rc == 0:
                    succeeded.append(pos)
                    continue
                ff = (pos, pos, tag, rc, failed_line(out))
                break
            wall = time.time() - case_t0
            if ff is None:
                kind = "all-0"
                fin = finals_of(work)
                mcount = sum(1 for r in TARGET_RELS if fin[r] == baseline_finals[r])
                mtuple = tuple_id(fin)
            elif ff[3] == "TIMEOUT-BUDGET" or ff[3] == "TIMEOUT":
                kind = f"timeout-step{ff[1]}"
                mcount = mtuple = None
            else:
                kind = f"first-fail-step{ff[1]}"
                mcount = mtuple = None
            print(f"FUZZ-RESULT {caseid} class={cls} kind={kind} wall={wall:.3f}s cap={CASE_BUDGET_S}s rcs={case_rcs} "
                  f"ff={ff} finalsMATCHvsBaseline={mcount}/11 tuple={mtuple}")
            if wall > CASE_BUDGET_S:
                fails.append(f"{caseid}: wall {wall:.3f}s > {CASE_BUDGET_S}s/case")
            for rc in case_rcs:
                if rc not in (0, 1, "TIMEOUT"):
                    fails.append(f"{caseid}: rc={rc} not in {{0,1,TIMEOUT}}")
            fuzz_rows.append((caseid, cls, kind, ff, wall, mcount))
            classifications.append((caseid, cls, kind, ff))
            shutil.rmtree(cdir, ignore_errors=True)
        cnt = collections.Counter(k.split("-step")[0] for _c, _cl, k, _f in classifications)
        print(f"FUZZ-SUMMARY cases={NCASES} seed=0xB181 classify={dict(cnt)} "
              f"rows={[(c, cl, k) for c, cl, k, _f, _w, _m in fuzz_rows]}")

        # --- seed expectation-flip ---
        if seed:
            ff_cases = [(c, k, f) for (c, _cl, k, f) in classifications if k.startswith("first-fail") or k.startswith("timeout")]
            if ff_cases:
                c0, k0, f0 = ff_cases[0]
                fails.append(f"SEED expectation-flip: asserted {c0} known-fail {k0} ff={f0} all-0 (actual fail)")
                print(f"SEED-FLIP asserted {c0} {k0} == all-0 -> FAIL required")
            else:
                fails.append("SEED expectation-flip: asserted baseline MM final==wrong-token (actual POST_SHA)")
                print("SEED-FLIP fallback -> FAIL required")
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
        print(f"SCRATCH-CLEANED present={SCRATCH.exists()}")

    if SCRATCH.exists():
        fails.append("scratch still present after cleanup")
    L.sources_intact(fails, "post-cleanup")
    for tag, (fname, pin, size, _f, _h) in PATCHES.items():
        if pin_of(PATCHDIR / fname) != (size, pin):
            fails.append(f"patches/ file changed by harness: {fname}")
    elapsed = time.time() - t0
    print(f"WALL total={elapsed:.1f}s cap=300s")
    if elapsed > 300:
        fails.append(f"wall {elapsed:.1f}s > 300s")
    print("checks: baseline21 fuzz0 finals11 POST_SHA MM0fec3c1d/DSCc81bb8cb prefixes, exact-reverse21 return11/11 INF-guard, "
          "regen s9/s12 stacked-prefix postpin==baseline-prefix + finals11 identical, FD16-21 6 distinct perms all0 single tuple, "
          "LOO s1->s4 s5->s6 s6->s7 s7->s11 s8->s18 s11->s12 first-fail==successor rc1, "
          "fuzz12 Random(0xB181) mutate-classes <=2s/case stop-first-fail baseline-finals-verbatim, seed-flip, "
          "sources+patches rehash, scratch clean, wall<=300s")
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
