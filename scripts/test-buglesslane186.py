#!/usr/bin/env python3
"""BUGLESSLANE186 harness (stdlib only): reverse topo validation (5 orders
fwd+exact-reverse), wrong-reverse probe, baseline, seeded fuzz.

Basis quoted: lane185 (8 precedences s1->s4 s5->s6 s6->s7 s2->s9 s6->s10 s7->s11
s11->s12 s8->s18; 10 full21 topo orders PASS tuple 2cb3c6320bcf; s15-prefix MM
13937B 8e35e293..., DSC c81bb8cb...). Replay dicts imported live from
scripts/test-buglesslane10.py (lane6 verbatim there, incl SOURCE_PINS pristine
preimage pins, INF_REL pristine None/absent).
Numbering: 1 windows-acpi 2 mu-sister-sync 3 fv-trim-fix 4 moorea-fixed-acpi
5 memmap-msa 6 memmap-fwregions 7 memmap-reserved 8 memmap-reserved2 9 gic.fuzz0
10 memmap-modem 11 memmap-heap-fix 12 heap2.fuzz0 13 el3-cnt-enable
14 xhci-input 15 dwc3-host 16 D1 17 D2 18 D3 19 D4 20 D5 21 gpu-v2.
Scratch copies only (tmp/phase-buglesslane186/), fuzz0 stop-at-first-fail 2s/step.
(1) Reverse topo: Kahn generation over ALL 21 respecting all 8 edges, Random(0xB186)
stream labelled `gen` (0xB186gen): indegrees from edges, avail initially sorted,
rng.shuffle(avail) pop(0) each iteration, freed successors appended edge-list
order; dedup until 5 DISTINCT permutations, logged verbatim; verify permutation
+ every edge pred<succ. Per order fresh: forward apply (expect all21 rc0 +
finals11 MATCH baseline + tupleEQ), then reverse-apply (-R fuzz0) in EXACT
reverse sequence of that order (expect all21 rc0), then pristine check: 11 pins
== SOURCE_PINS measured pristine (lane8 INF guard: 0B empty INF leftover after
reverse of s1 creation is removed, pre-guard pin logged). Per-order row + per-file
pristine shas logged; .rej scan after exact reverse.
(2) Wrong-reverse probe: probe order = generated order maximizing position-diff
count between its reverse sequence and canonical reverse [21..1] (tie lowest idx),
logged with all diffs. Fresh forward apply in probe order, then reverse in WRONG
order = canonical reverse instead of order-reverse. Classify only: FAIL first-fail
(pos,canon,tag,rc,line exact) recorded, or all0 + pristine-after-guard count
recorded with plain note reverse-order-insensitive for chosen set. Probe outcome
either way is classification, not a harness invariant failure (all0+pristine!=11
would fail). 
(3) Baseline after probes: canonical forward+reverse rc0, finals11 full pins
verbatim vs POST_SHA, reverse return 11/11 lane8 INF guard.
(4) Fuzz: SEPARATE fresh Random(0xB186) instance (independent of gen-stream
consumption), 12 cases cycling lane10 mutate classes, replay wall <=2s/case,
baseline finals verbatim reference. --seed flips first known-fail -> FAIL rc1.
Wall <=300s. patches/ + references read-only, nice -n 10 patch.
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
SCRATCH = ROOT / "tmp/phase-buglesslane186"
PATCHDIR = ROOT / "patches"
LANE10_SCRIPT = ROOT / "scripts/test-buglesslane10.py"
EMPTY_PIN = (0, "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855")
EDGES = [(1, 4), (5, 6), (6, 7), (2, 9), (6, 10), (7, 11), (11, 12), (8, 18)]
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


def gen_topo(rng):
    indeg = {i: 0 for i in range(1, 22)}
    adj = collections.defaultdict(list)
    for a, b in EDGES:
        adj[a].append(b)
        indeg[b] += 1
    avail = sorted(i for i, d in indeg.items() if d == 0)
    out = []
    while avail:
        rng.shuffle(avail)
        n = avail.pop(0)
        out.append(n)
        for b in adj[n]:
            indeg[b] -= 1
            if indeg[b] == 0:
                avail.append(b)
    return out


def main(argv):
    t0 = time.time()
    seed = "--seed" in argv
    fails = []
    print(f"SCRATCH {SCRATCH}")
    print(f"EDGES-8 {EDGES} (incl cross-boundary s8->s18)")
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

    def replay_nos(work, step_nos, label, timeout=2, capture_after=None, reverse=False):
        """Returns (ff|None, succeeded, rcs, captured_pins|None). ff=(pos,canon,tag,rc,line)."""
        rcs, captured = [], None
        for pos, sno in enumerate(step_nos, 1):
            tag = FORWARD_SEQ[sno - 1]
            rc, out = run_patch(work, patch_paths[tag], f"{label}/pos{pos}/s{sno}/{tag}", timeout=timeout, verbose=False, reverse=reverse)
            rcs.append(rc)
            if rc == 0:
                if capture_after is not None and sno == capture_after:
                    captured = finals_of(work)
                continue
            return (pos, sno, tag, rc, failed_line(out)), pos - 1, rcs, captured
        return None, len(step_nos), rcs, captured

    shutil.rmtree(SCRATCH, ignore_errors=True)
    classifications = []
    baseline_finals = baseline_tuple = None
    try:
        # --- reference canonical baseline (tuple/finals authority for EQ checks) ---
        ref_work = SCRATCH / "refbase/work"
        stage(ref_work)
        ff, _n, rcs, _cap = replay_nos(ref_work, list(range(1, 22)), "refbase", timeout=2)
        print(f"REFBASE ff={ff} rcs={rcs}")
        if ff is not None or rcs != [0] * 21:
            fails.append(f"reference baseline failed ff={ff} rcs={rcs}")
        baseline_finals = finals_of(ref_work)
        baseline_tuple = tuple_id(baseline_finals)
        m = sum(1 for r in TARGET_RELS if baseline_finals[r] == POST_SHA[r])
        print(f"REFBASE-FINALS-MATCH {m}/11 tuple={baseline_tuple} pristine-basis SOURCE_PINS={ {r: fmt_pin(SOURCE_PINS[r]) for r in TARGET_RELS} }")
        if m != 11:
            fails.append(f"reference baseline finals {m}/11 != 11/11")
        shutil.rmtree(SCRATCH / "refbase", ignore_errors=True)

        def pristine_check(work, label):
            """INF guard (lane8): log pre-guard pin, remove 0B INF leftover if pristine absent.
            Returns (same_count, fin_dict, pre_guard_inf_pin)."""
            inf_path = work / L.INF_REL
            pre = pin_of(inf_path)
            removed = False
            if pre == EMPTY_PIN and SOURCE_PINS[L.INF_REL] is None:
                inf_path.unlink()
                removed = True
            fin = finals_of(work)
            same = sum(1 for r in TARGET_RELS if fin[r] == SOURCE_PINS[r])
            print(f"PRISTINE {label} preGuardINF={fmt_pin(pre)} removed0B={removed} "
                  f"pristineSRC={fmt_pin(SOURCE_PINS[L.INF_REL])} same={same}/11")
            for rel in TARGET_RELS:
                ok = fin[rel] == SOURCE_PINS[rel]
                print(f"PRISTINE-FILE {label} {rel} {fmt_pin(fin[rel])} expectPristine={fmt_pin(SOURCE_PINS[rel])} {'MATCH' if ok else 'DIFF'}")
            return same, fin, pre

        # --- Task 1: 5 distinct topo orders Random(0xB186gen), fwd + EXACT reverse ---
        rng_gen = random.Random(0xB186)
        orders, seen = [], set()
        attempts = 0
        while len(orders) < 5:
            attempts += 1
            o = gen_topo(rng_gen)
            if tuple(o) not in seen:
                seen.add(tuple(o))
                orders.append(o)
        print(f"ORDER-GEN attempts={attempts} distinct={len(seen)} seed=0xB186gen method=Kahn-shuffle-avail EDGES={EDGES}")
        canon_rev = list(range(21, 0, -1))
        diffs = []
        for idx, o in enumerate(orders, 1):
            d = sum(1 for a, b in zip(reversed(o), canon_rev) if a != b)
            diffs.append(d)
            print(f"ORDER-GEN order{idx:02d} {o} reverseDiffVsCanonRev={d}/21")
        topo_rows = []
        for idx, o in enumerate(orders, 1):
            pos = {s: i + 1 for i, s in enumerate(o)}
            edgeok = all(pos[a] < pos[b] for a, b in EDGES)
            permok = sorted(o) == list(range(1, 22))
            print(f"ORDER-GEN order{idx:02d} {o} topoEdgesOK={edgeok} incl-s8-s18={pos[8] < pos[18]} permOK={permok}")
            if not (edgeok and permok):
                fails.append(f"order{idx}: generation topo/perm check failed {o}")
            label = f"topo{idx:02d}"
            pdir = SCRATCH / label
            work = pdir / "work"
            stage(work)
            ff, succ, _rcs, _cap = replay_nos(work, o, label + "-fwd", timeout=2)
            ok = False
            rev_ff = None
            pristine_same = None
            if ff is None:
                fin = finals_of(work)
                tid = tuple_id(fin)
                mcount = sum(1 for r in TARGET_RELS if fin[r] == baseline_finals[r])
                fwd_ok = (mcount == 11 and tid == baseline_tuple)
                print(f"TOPO-FWD order{idx:02d} {'PASS' if fwd_ok else 'FINALS-DRIFT'} all21 finalsMATCH={mcount}/11 tuple={tid} order={o}")
                if not fwd_ok:
                    fails.append(f"topo order{idx}: fwd all0 but finals {mcount}/11 tuple={tid} != baseline")
                rev_order = list(reversed(o))
                rev_ff, _rsucc, rev_rcs, _rcap = replay_nos(work, rev_order, label + "-revExact", timeout=2, reverse=True)
                if rev_ff is None and rev_rcs == [0] * 21:
                    pristine_same, _pfin, _pre = pristine_check(work, label + "-revExact")
                    rej = sorted(str(p.relative_to(work)) for p in work.rglob("*.rej"))
                    print(f"TOPO-REV order{idx:02d} PASS exactReverse all21 rc0 pristine={pristine_same}/11 rej={rej} revOrder={rev_order}")
                    if pristine_same != 11:
                        fails.append(f"topo order{idx}: exact reverse pristine {pristine_same}/11 != 11/11")
                    if rej:
                        fails.append(f"topo order{idx}: exact reverse rej {rej}")
                    ok = fwd_ok and pristine_same == 11 and not rej
                else:
                    print(f"TOPO-REV order{idx:02d} FAIL revOrder={rev_order} ff={rev_ff} rcs={rev_rcs}")
                    fails.append(f"topo order{idx}: exact reverse ff={rev_ff} rcs={rev_rcs}")
            else:
                not_yet = [s for s in range(1, ff[1]) if pos[s] > ff[0]]
                print(f"TOPO-FWD order{idx:02d} FAIL failorderpos={ff[0]} failcanon=s{ff[1]} failtag={ff[2]} rc={ff[3]} "
                      f"line={ff[4]!r} order={o}")
                print(f"MISSING-CANDIDATE order{idx:02d} first-fail s{ff[1]}({ff[2]})@orderpos{ff[0]} line={ff[4]!r}; "
                      f"canonical-earlier steps NOT yet applied before ff (candidate set, not pinpointed): {not_yet}")
                fails.append(f"topo order{idx} forward FAILED ff={ff} missing-candidates={not_yet} (reported not hidden)")
            print(f"TOPO-ROW order{idx:02d} {'PASS' if ok else 'FAIL'} fwdFF={ff} revExactFF={rev_ff} pristine={pristine_same}/11 order={o}")
            topo_rows.append((idx, list(o), ff, rev_ff, pristine_same, ok))
            shutil.rmtree(pdir, ignore_errors=True)
        npass = sum(1 for _i, _o, _f, _r, _p, ok in topo_rows if ok)
        print(f"TOPO-REV-SUMMARY pass={npass}/5 fail={5 - npass}/5 distinct-orders={len(seen)} diffsVsCanonRev={diffs}")
        if npass != 5:
            fails.append(f"topo fwd+exactrev pass {npass}/5 != 5/5")

        # --- Task 2: wrong-reverse probe (canonical reverse instead of order-reverse) ---
        probe_idx = max(range(5), key=lambda i: (diffs[i], -i))  # max diff, tie lowest idx
        probe_order = orders[probe_idx]
        probe_diff = diffs[probe_idx]
        print(f"WRONGREV-SELECT probe=order{probe_idx + 1:02d} diff={probe_diff}/21 order={probe_order} canonRev={canon_rev} "
              f"orderRev={list(reversed(probe_order))} rule=maxDiff-tie-lowestIdx allDiffs={diffs}")
        wdir = SCRATCH / "wrongrev"
        wwork = wdir / "work"
        stage(wwork)
        w_fwd_ff, _ws, _wr, _wc = replay_nos(wwork, probe_order, "wrongrev-fwd", timeout=2)
        if w_fwd_ff is not None:
            print(f"WRONGREV-ROW probe=order{probe_idx + 1:02d} FORWARD-FAIL ff={w_fwd_ff} (probe void, forward failure already counted above)")
            fails.append(f"wrongrev probe forward failed ff={w_fwd_ff}")
        else:
            w_fin = finals_of(wwork)
            w_tid = tuple_id(w_fin)
            w_m = sum(1 for r in TARGET_RELS if w_fin[r] == baseline_finals[r])
            print(f"WRONGREV-FWD probe=order{probe_idx + 1:02d} all21 finalsMATCH={w_m}/11 tuple={w_tid}")
            w_ff, _wsucc, w_rcs, _wcap = replay_nos(wwork, canon_rev, "wrongrev-canonRev", timeout=2, reverse=True)
            if w_ff is not None:
                print(f"WRONGREV-ROW probe=order{probe_idx + 1:02d} diff={probe_diff}/21 outcome=FAIL-FIRST-REVERSE "
                      f"failrevpos={w_ff[0]} failcanon=s{w_ff[1]} failtag={w_ff[2]} rc={w_ff[3]} line={w_ff[4]!r} "
                      f"succeededBefore={w_ff[0] - 1} classification=reverse-fails-under-canonical-reverse-order")
            else:
                w_same, _wfin, _wpre = pristine_check(wwork, "wrongrev-canonRev")
                w_rej = sorted(str(p.relative_to(wwork)) for p in wwork.rglob("*.rej"))
                print(f"WRONGREV-ROW probe=order{probe_idx + 1:02d} diff={probe_diff}/21 outcome=all0-rc0-all21 "
                      f"pristineAfterGuard={w_same}/11 rej={w_rej} "
                      f"classification=rc0-reverse-order-insensitive-for-chosen-set (canonical reverse also restores pristine)")
                if w_same != 11:
                    fails.append(f"wrongrev probe all0 but pristine {w_same}/11 != 11/11")
                if w_rej:
                    fails.append(f"wrongrev probe all0 but rej {w_rej}")
        shutil.rmtree(wdir, ignore_errors=True)

        # --- Task 4: baseline forward+reverse after probes ---
        base_work = SCRATCH / "basefinal/work"
        stage(base_work)
        rcs = []
        for sno, tag in enumerate(FORWARD_SEQ, 1):
            rc, out = run_patch(base_work, patch_paths[tag], f"basefinal/{sno}/{tag}", timeout=2)
            rcs.append(rc)
            print(f"BASELINE step={sno} tag={tag} patch={PATCHES[tag][0]} rc={rc}")
        print(f"BASELINE-RCS {rcs}")
        if rcs != [0] * 21:
            fails.append(f"baseline-after rcs {rcs} != all0 x21")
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
            fails.append(f"baseline-after finals {match}/11 != 11/11")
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

        # --- Task 4(fuzz): separate fresh Random(0xB186) stream ---
        print("FUZZ-BASELINE-FINALS-VERBATIM (unmutated, full pins):")
        for rel in TARGET_RELS:
            print(f"FUZZ-BASELINE-FINAL {rel} {fmt_pin(baseline_finals[rel])}")
        rng = random.Random(0xB186)  # separate fresh stream from gen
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
            ffc, case_rcs = None, []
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
        print(f"FUZZ-SUMMARY cases={NCASES} seed=0xB186(separate-stream) classify={dict(cnt)} "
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
    print("checks: 5 distinct Kahn Random(0xB186gen) topo orders all8 verified, fwd all21 finals11 tupleEQ then EXACT-reverse all21 rc0 pristine11 SOURCE_PINS per-file (INF guard logged) or MISSING/FAIL plain; "
          "wrong-reverse probe maxDiff order canonical-reverse classify FAIL-exact or all0-pristine plain; baseline-after fwd+rev rc0 finals11 POST_SHA; "
          "fuzz12 Random(0xB186) separate-stream <=2s/case; seed-flip; sources+patches rehash; scratch clean; wall<=300s")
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
