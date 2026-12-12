#!/usr/bin/env python3
"""BUGLESSLANE182 harness (stdlib only): single-step insertion frontier s1..s10.

Basis quoted: replay dicts/order imported live from scripts/test-buglesslane10.py
(lane6 verbatim there); lane181 headline (forward21/21 fuzz0, reverse21/21,
finals11/11 MM 0fec3c1d/DSC c81bb8cb, FD18cont order-free, LOO chains hold).
Numbering: 1 windows-acpi 2 mu-sister-sync 3 fv-trim-fix 4 moorea-fixed-acpi
5 memmap-msa 6 memmap-fwregions 7 memmap-reserved 8 memmap-reserved2
9 gic.fuzz0 10 memmap-modem 11 memmap-heap-fix 12 heap2.fuzz0 13 el3-cnt-enable
14 xhci-input 15 dwc3-host 16 D1 17 D2 18 D3 19 D4 20 D5 21 gpu-v2.
(1) Frontier: for each step s1..s10, move it to every insertion position
pos=2..home-1 in canonical21 order (rest relative order preserved), fresh
pristine scratch copy (tmp/phase-buglesslane182/ only), fuzz0 stop-at-first-fail
2s/step. Classify all0-21 finals-tuple-equal-baseline (lane20 tuple method)
vs first-FAIL (order pos, canon step, tag, rc, exact FAILED/can't-find line).
s11..s15 headline spot only: pos2 and pos home-1 (no exhaustive redo).
Reference baseline tuple computed from an initial canonical21 replay here.
(2) Minimal precedence derivation (plain, evidence-only): for full-frontier
steps outcomes must be monotonic (FAIL prefix then all0 suffix, or all-FAIL,
or all-all0 — asserted). If FAIL prefix ends at k and first all0 is at k+1
(<=home-1), critical predecessor is canonical step k (added before inserted
step between pos k and pos k+1) => s_k -> s_home. If all positions FAIL to
home-1, canonical home step adds s_{home-1} => s_{home-1} -> s_home.
All-all0 => no constraint from this frontier. Spot steps: home-1 FAIL =>
s_{home-1} -> s_home pinpointed; pos2 FAIL + home-1 all0 => bounded interval
only (not pinpointed); both all0 => none. Derived full list asserted.
(3) After probes: baseline canonical21 forward+reverse fuzz0 rc0, finals11
full pins verbatim vs POST_SHA, reverse return 11/11 lane8 INF guard.
(4) Fuzz: stdlib random.Random(0xB182), 12 cases cycling lane10 mutate classes
on scratch copies, replay wall <=2s/case (per-step timeout = remaining budget),
stop-at-first-fail; unmutated baseline finals verbatim as reference. --seed
flips first known-fail fuzz case expectation -> FAIL rc1. Wall <=300s.
patches/ + /home/signalss/a71/uefi read-only (copies only), nice -n 10 patch.
Default removes scratch; PASS rc0, scratch absent.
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
SCRATCH = ROOT / "tmp/phase-buglesslane182"
PATCHDIR = ROOT / "patches"
LANE10_SCRIPT = ROOT / "scripts/test-buglesslane10.py"
EMPTY_PIN = (0, "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855")
NCASES = 12
CASE_BUDGET_S = 2.0
EXPECTED_CONSTRAINTS = [(5, 6), (6, 7), (2, 9), (6, 10)]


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

    def replay_tags(work, order_tags, label, timeout=2):
        """Stop-at-first-failure. Returns (ff|None, succeeded_count, rcs).
        ff=(order_pos, canon_no, tag, rc, line)."""
        rcs = []
        for pos, tag in enumerate(order_tags, 1):
            rc, out = run_patch(work, patch_paths[tag], f"{label}/pos{pos}/{tag}", timeout=timeout, verbose=False)
            rcs.append(rc)
            if rc == 0:
                continue
            return (pos, canon_no[tag], tag, rc, failed_line(out)), pos - 1, rcs
        return None, len(order_tags), rcs

    shutil.rmtree(SCRATCH, ignore_errors=True)
    classifications = []
    baseline_finals = baseline_tuple = None
    try:
        # --- reference baseline (tuple basis for all0 classification) ---
        ref_work = SCRATCH / "refbase/work"
        stage(ref_work)
        ff, _n, rcs = replay_tags(ref_work, FORWARD_SEQ, "refbase", timeout=2)
        print(f"REFBASE ff={ff} rcs={rcs}")
        if ff is not None or rcs != [0] * 21:
            fails.append(f"reference baseline failed ff={ff} rcs={rcs}")
        baseline_finals = finals_of(ref_work)
        baseline_tuple = tuple_id(baseline_finals)
        m = sum(1 for r in TARGET_RELS if baseline_finals[r] == POST_SHA[r])
        print(f"REFBASE-FINALS-MATCH {m}/11 tuple={baseline_tuple}")
        if m != 11:
            fails.append(f"reference baseline finals {m}/11 != 11/11")
        shutil.rmtree(SCRATCH / "refbase", ignore_errors=True)

        # --- Task 1: full frontier s1..s10, positions 2..home-1 ---
        frontier_rows = []  # (home, tag, pos, outcome, ff, tid)
        per_step = {}
        for home in range(1, 11):
            tag = FORWARD_SEQ[home - 1]
            positions = list(range(2, home))
            rows = []
            for pos in positions:
                order = list(FORWARD_SEQ)
                order.pop(home - 1)
                order.insert(pos - 1, tag)
                pid = f"s{home}pos{pos}"
                pdir = SCRATCH / pid
                work = pdir / "work"
                stage(work)
                ff, succ, _rcs = replay_tags(work, order, pid, timeout=2)
                if ff is None:
                    fin = finals_of(work)
                    tid = tuple_id(fin)
                    eq = tid == baseline_tuple and all(fin[r] == baseline_finals[r] for r in TARGET_RELS)
                    outcome = "all0-tuplesEQ" if eq else "all0-tupleNE-base"
                    if not eq:
                        fails.append(f"{pid}: all0 but finals tuple != baseline tuple={tid} base={baseline_tuple}")
                    print(f"FRONTIER-ROW step=s{home} tag={tag} home={home} inspos={pos} outcome={outcome} applied=21/21 tuple={tid}")
                else:
                    outcome = "FAIL"
                    tid = None
                    print(f"FRONTIER-ROW step=s{home} tag={tag} home={home} inspos={pos} outcome=FAIL "
                          f"failorderpos={ff[0]} failcanon=s{ff[1]} failtag={ff[2]} rc={ff[3]} line={ff[4]!r} succeeded-before={succ}")
                    if ff[3] not in (0, 1):
                        fails.append(f"{pid}: ff rc={ff[3]} not 1 (timeout/other)")
                rows.append((home, tag, pos, outcome, ff, tid))
                frontier_rows.append(rows[-1])
                shutil.rmtree(pdir, ignore_errors=True)
            per_step[home] = rows
            nall0 = sum(1 for r in rows if r[3].startswith("all0"))
            nfail = sum(1 for r in rows if r[3] == "FAIL")
            failposs = [r[2] for r in rows if r[3] == "FAIL"]
            all0poss = [r[2] for r in rows if r[3].startswith("all0")]
            print(f"FRONTIER-STEP s{home} tag={tag} probes={len(rows)} all0={nall0} fail={nfail} "
                  f"failpos={failposs} all0pos={all0poss} positions={positions}")
            # monotonic assertion: FAIL prefix then all0 suffix (or all/none)
            seen_all0 = False
            for r in rows:
                if r[3].startswith("all0"):
                    seen_all0 = True
                elif seen_all0:
                    fails.append(f"s{home}: non-monotonic outcome at pos{r[2]} after all0")
        tot = len(frontier_rows)
        tall0 = sum(1 for r in frontier_rows if r[3].startswith("all0"))
        tfail = sum(1 for r in frontier_rows if r[3] == "FAIL")
        print(f"FRONTIER-TOTAL s1-s10 probes={tot} all0={tall0} fail={tfail} (expect 36/21/15)")
        if (tot, tall0, tfail) != (36, 21, 15):
            fails.append(f"frontier totals probes/all0/fail={tot}/{tall0}/{tfail} != 36/21/15")

        # --- Task 1b: s11..s15 headline spots pos2 + home-1 only ---
        spot_rows = []
        for home in range(11, 16):
            tag = FORWARD_SEQ[home - 1]
            for pos in (2, home - 1):
                order = list(FORWARD_SEQ)
                order.pop(home - 1)
                order.insert(pos - 1, tag)
                pid = f"spots{home}pos{pos}"
                pdir = SCRATCH / pid
                work = pdir / "work"
                stage(work)
                ff, succ, _rcs = replay_tags(work, order, pid, timeout=2)
                if ff is None:
                    fin = finals_of(work)
                    tid = tuple_id(fin)
                    eq = tid == baseline_tuple
                    outcome = "all0-tuplesEQ" if eq else "all0-tupleNE-base"
                    if not eq:
                        fails.append(f"{pid}: spot all0 tuple != baseline")
                    print(f"SPOT-ROW step=s{home} tag={tag} home={home} inspos={pos} outcome={outcome} applied=21/21 tuple={tid}")
                else:
                    outcome = "FAIL"
                    tid = None
                    print(f"SPOT-ROW step=s{home} tag={tag} home={home} inspos={pos} outcome=FAIL "
                          f"failorderpos={ff[0]} failcanon=s{ff[1]} failtag={ff[2]} rc={ff[3]} line={ff[4]!r}")
                spot_rows.append((home, tag, pos, outcome, ff, tid))
                shutil.rmtree(pdir, ignore_errors=True)
        stot = len(spot_rows)
        sall0 = sum(1 for r in spot_rows if r[3].startswith("all0"))
        sfail = stot - sall0
        print(f"SPOT-TOTAL s11-s15 probes={stot} all0={sall0} fail={sfail} (expect 10/7/3)")
        if (stot, sall0, sfail) != (10, 7, 3):
            fails.append(f"spot totals {stot}/{sall0}/{sfail} != 10/7/3")

        # --- Task 2: derive minimal precedence constraints ---
        constraints = []  # (pred_no, succ_no, basis_str)
        for home in range(1, 11):
            rows = per_step[home]
            if not rows:
                print(f"CONSTRAINT step=s{home} tag={FORWARD_SEQ[home-1]} probes=none (pos2..home-1 empty) -> no frontier constraint")
                continue
            failposs = [r[2] for r in rows if r[3] == "FAIL"]
            all0poss = [r[2] for r in rows if r[3].startswith("all0")]
            if not failposs:
                print(f"CONSTRAINT step=s{home} tag={FORWARD_SEQ[home-1]} all{len(all0poss)}pos all0 -> no predecessor constraint (from pos>=2)")
                continue
            if all0poss:
                t = min(all0poss)
                k = t - 1
                if k in failposs and k >= 1:
                    basis = (f"pos{k} FAIL, pos{t} all0; step s{k} is the added predecessor before s{home}")
                    constraints.append((k, home, basis))
                    print(f"CONSTRAINT s{k} -> s{home} ({FORWARD_SEQ[k-1]} -> {FORWARD_SEQ[home-1]}) basis={basis}")
                else:
                    print(f"CONSTRAINT step=s{home} non-threshold failpos={failposs} all0pos={all0poss} -> no pinpoint")
                    fails.append(f"s{home}: fail/all0 pattern not simple threshold failpos={failposs} all0pos={all0poss}")
            else:
                k = home - 1
                basis = f"all pos2..{home-1} FAIL; canonical adds s{k} before s{home}"
                constraints.append((k, home, basis))
                print(f"CONSTRAINT s{k} -> s{home} ({FORWARD_SEQ[k-1]} -> {FORWARD_SEQ[home-1]}) basis={basis}")
        derived = [(a, b) for a, b, _basis in constraints]
        print(f"CONSTRAINT-LIST full-frontier s1-s10: {derived}")
        print("CONSTRAINT-LIST-PLAIN " + "; ".join(
            f"s{a}({FORWARD_SEQ[a-1]}) before s{b}({FORWARD_SEQ[b-1]})" for a, b in derived))
        if derived != EXPECTED_CONSTRAINTS:
            fails.append(f"derived constraints {derived} != expected {EXPECTED_CONSTRAINTS}")
        # spot constraints (bounded / pinpointed only as stated)
        spot_by_step = {}
        for r in spot_rows:
            spot_by_step.setdefault(r[0], {})[r[2]] = r
        for home in range(11, 16):
            bypos = spot_by_step[home]
            p2, ph = bypos[2], bypos[home - 1]
            if ph[3] == "FAIL":
                print(f"SPOT-CONSTRAINT s{home-1} -> s{home} ({FORWARD_SEQ[home-2]} -> {FORWARD_SEQ[home-1]}) "
                      f"basis=spot pos{home-1} FAIL ff={ph[4]}, canonical adds s{home-1}")
            elif p2[3] == "FAIL" and ph[3].startswith("all0"):
                print(f"SPOT-CONSTRAINT-BOUNDED some predecessor in s2..s{home-2} -> s{home} ({FORWARD_SEQ[home-1]}) "
                      f"basis=spot pos2 FAIL ff={p2[4]}, pos{home-1} all0 (not pinpointed by spots; full frontier known prior lanes)")
            elif p2[3].startswith("all0") and ph[3].startswith("all0"):
                print(f"SPOT-CONSTRAINT s{home} none at spots (pos2+pos{home-1} all0)")

        # --- Task 3: baseline forward+reverse after probes ---
        base_work = SCRATCH / "basefinal/work"
        stage(base_work)
        rcs = []
        for sno, tag in enumerate(FORWARD_SEQ, 1):
            rc, out = run_patch(base_work, patch_paths[tag], f"basefinal/{sno}/{tag}", timeout=2)
            rcs.append(rc)
            print(f"BASELINE step={sno} tag={tag} patch={PATCHES[tag][0]} rc={rc}")
        print(f"BASELINE-RCS {rcs}")
        if rcs != [0] * 21:
            fails.append(f"baseline-after-probes rcs {rcs} != all0 x21")
        fin_final = finals_of(base_work)
        match = 0
        for rel in TARGET_RELS:
            got, want = fin_final[rel], POST_SHA[rel]
            ok = got == want
            match += ok
            print(f"BASELINE-FINAL {rel} {fmt_pin(got)} expect={fmt_pin(want)} {'MATCH' if ok else 'DRIFT'}")
        print(f"BASELINE-FINAL-MATCH {match}/11 tuple={tuple_id(fin_final)}")
        print(f"BASELINE-HEADLINE-MM {fmt_pin(fin_final[L.MM_REL])} {'MATCH' if fin_final[L.MM_REL] == POST_SHA[L.MM_REL] else 'DRIFT'}")
        print(f"BASELINE-HEADLINE-DSC {fmt_pin(fin_final[L.DSC_REL])} {'MATCH' if fin_final[L.DSC_REL] == POST_SHA[L.DSC_REL] else 'DRIFT'}")
        if match != 11:
            fails.append(f"baseline-after-probes finals {match}/11 != 11/11")
        baseline_finals = fin_final
        baseline_tuple = tuple_id(fin_final)
        rev_rcs = []
        for sno in range(21, 0, -1):
            tag = FORWARD_SEQ[sno - 1]
            rc, out = run_patch(base_work, patch_paths[tag], f"baserev/s{sno}/{tag}", timeout=2, reverse=True, label="REVERSE")
            rev_rcs.append(rc)
            print(f"REV step={sno} tag={tag} rc={rc}" + (f" first={failed_line(out)!r}" if rc != 0 else ""))
            if rc == "TIMEOUT":
                break
        inf_path = base_work / L.INF_REL
        leftover = pin_of(inf_path)
        print(f"REV-INF after-reverse {fmt_pin(leftover)} pristine={fmt_pin(SOURCE_PINS[L.INF_REL])}")
        if leftover == EMPTY_PIN and SOURCE_PINS[L.INF_REL] is None:
            inf_path.unlink()
            print("REV-INF-RM removed 0B leftover (lane8 guard)")
        rev_finals = finals_of(base_work)
        same = sum(1 for r in TARGET_RELS if rev_finals[r] == SOURCE_PINS[r])
        rej = sorted(str(p.relative_to(base_work)) for p in base_work.rglob("*.rej"))
        print(f"REVERSE-RESULT rcs={rev_rcs} return={same}/11 rej={rej}")
        if rev_rcs != [0] * 21:
            fails.append(f"baseline reverse rcs {rev_rcs} != all0 x21")
        if same != 11:
            fails.append(f"baseline reverse return {same}/11 != 11/11")
        if rej:
            fails.append(f"baseline reverse rej: {rej}")
        shutil.rmtree(SCRATCH / "basefinal", ignore_errors=True)

        # --- Task 4: seeded fuzz Random(0xB182), <=2s/case ---
        print("FUZZ-BASELINE-FINALS-VERBATIM (unmutated, full pins):")
        for rel in TARGET_RELS:
            print(f"FUZZ-BASELINE-FINAL {rel} {fmt_pin(baseline_finals[rel])}")
        rng = random.Random(0xB182)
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
            ff, case_rcs = None, []
            ffc = None
            for pos, tag in enumerate(FORWARD_SEQ, 1):
                remaining = CASE_BUDGET_S - (time.time() - case_t0)
                if remaining <= 0:
                    ffc = (pos, pos, tag, "TIMEOUT-BUDGET", f"case budget {CASE_BUDGET_S}s exhausted")
                    break
                rc, out = run_patch(work, patch_paths[tag], f"{caseid}/s{pos}/{tag}",
                                    timeout=max(0.05, min(2.0, remaining)), verbose=False)
                case_rcs.append(rc)
                if rc == 0:
                    continue
                ffc = (pos, pos, tag, rc, failed_line(out))
                break
            wall = time.time() - case_t0
            if ffc is None:
                kind = "all-0"
                fin = finals_of(work)
                mcount = sum(1 for r in TARGET_RELS if fin[r] == baseline_finals[r])
                mtuple = tuple_id(fin)
            elif ffc[3] in ("TIMEOUT-BUDGET", "TIMEOUT"):
                kind = f"timeout-step{ffc[1]}"
                mcount = mtuple = None
            else:
                kind = f"first-fail-step{ffc[1]}"
                mcount = mtuple = None
            print(f"FUZZ-RESULT {caseid} class={cls} kind={kind} wall={wall:.3f}s cap={CASE_BUDGET_S}s rcs={case_rcs} "
                  f"ff={ffc} finalsMATCHvsBaseline={mcount}/11 tuple={mtuple}")
            if wall > CASE_BUDGET_S:
                fails.append(f"{caseid}: wall {wall:.3f}s > {CASE_BUDGET_S}s/case")
            for rc in case_rcs:
                if rc not in (0, 1, "TIMEOUT"):
                    fails.append(f"{caseid}: rc={rc} not in {{0,1,TIMEOUT}}")
            fuzz_rows.append((caseid, cls, kind, ffc, wall, mcount))
            classifications.append((caseid, cls, kind, ffc))
            shutil.rmtree(cdir, ignore_errors=True)
        cnt = collections.Counter(k.split("-step")[0] for _c, _cl, k, _f in classifications)
        print(f"FUZZ-SUMMARY cases={NCASES} seed=0xB182 classify={dict(cnt)} "
              f"rows={[(c, cl, k) for c, cl, k, _f, _w, _m in fuzz_rows]}")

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
    print("checks: frontier s1-s10 pos2..home-1 (36 probes) all0-tupleEQ vs first-FAIL step+line exact, monotonic asserted, "
          "s11-s15 spots pos2+home-1 (10), derived constraints s5->s6 s6->s7 s2->s9 s6->s10 + spot bounds, "
          "baseline-after-probes forward+reverse rc0 finals11 verbatim POST_SHA MM0fec3c1d/DSCc81bb8cb, "
          "fuzz12 Random(0xB182) <=2s/case, seed-flip, sources+patches rehash, scratch clean, wall<=300s")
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
