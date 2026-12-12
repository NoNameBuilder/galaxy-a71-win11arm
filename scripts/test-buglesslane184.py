#!/usr/bin/env python3
"""BUGLESSLANE184 harness (stdlib only): 20 random topological orders (8 edges),
single-violation negatives, baseline, seeded fuzz.

Basis quoted: lane183 FINAL precedence 8 edges on canonical21:
s1->s4, s5->s6, s6->s7, s2->s9, s6->s10, s7->s11, s11->s12, s8->s18.
Replay dicts/order imported live from scripts/test-buglesslane10.py (lane6
verbatim there). Numbering: 1 windows-acpi 2 mu-sister-sync 3 fv-trim-fix
4 moorea-fixed-acpi 5 memmap-msa 6 memmap-fwregions 7 memmap-reserved
8 memmap-reserved2 9 gic.fuzz0 10 memmap-modem 11 memmap-heap-fix 12 heap2.fuzz0
13 el3-cnt-enable 14 xhci-input 15 dwc3-host 16 D1 17 D2 18 D3 19 D4 20 D5 21 gpu-v2.
Scratch copies only (tmp/phase-buglesslane184/), fuzz0 stop-at-first-fail 2s/step.
(1) Orders: Kahn topological generation, Python random.Random(0xB184) stream #1:
indegrees from the 8 edges, avail initially sorted ascending, each iteration
rng.shuffle(avail) then pop(0), freed successors appended (edge-list order
[(1,4),(5,6),(6,7),(2,9),(6,10),(7,11),(11,12),(8,18)]); generate until 20
DISTINCT permutations (dedup loop), each logged verbatim (canon numbers).
Verify permutation + all 8 edges pred<succ. Apply each on fresh pristine
scratch copy: PASS = all21 rc0 + finals11 MATCH baseline + tupleEQ baseline
(lane20 tuple method), else FAIL first-fail (orderpos, canon step, tag, rc,
exact line) recorded.
(2) Single-violation negatives: for each of the 8 edges, canonical order with
predecessor/successor POSITIONS swapped (only that pair inverted; all other
relative order canonical — verified edge-by-edge in harness). Expect FAIL.
Measured first-fail expectation per edge from lane182/183 probes: successor
itself for 7 edges; EXCEPTION s2->s9: successor s9 applies rc0 first, then
predecessor s2 fails 'Hunk #1 FAILED at 43.' (lane182 s9@pos2 downstream s2) —
asserted as measured, reported plainly, not forced to successor.
(3) Missing precedence: if any topological order FAILs, harness prints
MISSING-CANDIDATE (ff step/pos/line + canonical-earlier steps not yet applied
before ff as candidate set, not pinpointed) and appends a failure (RESULT
FAIL) — never hidden or reclassified.
(4) Baseline after: canonical forward+reverse fuzz0 rc0, finals11 full pins
verbatim vs POST_SHA (MM 0fec3c1d/DSC c81bb8cb), reverse return 11/11 INF guard.
(5) Fuzz: SEPARATE fresh random.Random(0xB184) instance (stream #2, independent
of order-generation consumption), 12 cases cycling lane10 mutate classes on
scratch copies, replay wall <=2s/case, baseline finals verbatim reference.
--seed flips first known-fail fuzz case -> FAIL rc1. Wall <=300s asserted.
patches/ + references read-only, nice -n 10 patch. Default removes scratch.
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
SCRATCH = ROOT / "tmp/phase-buglesslane184"
PATCHDIR = ROOT / "patches"
LANE10_SCRIPT = ROOT / "scripts/test-buglesslane10.py"
EMPTY_PIN = (0, "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855")
EDGES = [(1, 4), (5, 6), (6, 7), (2, 9), (6, 10), (7, 11), (11, 12), (8, 18)]
NCASES = 12
CASE_BUDGET_S = 2.0
# edge -> (expected ff canon, expected ff tag, line substring)
VIOL_EXPECT = {
    (1, 4): (4, "moorea-fixed-acpi", "can't find file to patch at input line 3"),
    (5, 6): (6, "memmap-fwregions", "Hunk #1 FAILED at 45."),
    (6, 7): (7, "memmap-reserved", "Hunk #1 FAILED at 63."),
    (2, 9): (2, "mu-sister-sync", "Hunk #1 FAILED at 43."),  # predecessor fails, successor applied rc0 first
    (6, 10): (10, "memmap-modem", "Hunk #1 FAILED at 44."),
    (7, 11): (11, "memmap-heap-fix", "Hunk #1 FAILED at 94."),
    (11, 12): (12, "memmap-heap2-fix-regen", "Hunk #1 FAILED at 108."),
    (8, 18): (18, "D3", "Hunk #1 FAILED at 45."),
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
    print(f"EDGES-8 {EDGES}")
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

    def replay_nos(work, step_nos, label, timeout=2):
        rcs = []
        for pos, sno in enumerate(step_nos, 1):
            tag = FORWARD_SEQ[sno - 1]
            rc, out = run_patch(work, patch_paths[tag], f"{label}/pos{pos}/s{sno}/{tag}", timeout=timeout, verbose=False)
            rcs.append(rc)
            if rc == 0:
                continue
            return (pos, sno, tag, rc, failed_line(out)), pos - 1, rcs
        return None, len(step_nos), rcs

    def run_order(step_nos, label):
        pdir = SCRATCH / label.replace(" ", "_").replace("/", "_")
        work = pdir / "work"
        stage(work)
        ff, succ, _rcs = replay_nos(work, step_nos, label, timeout=2)
        shutil.rmtree(pdir, ignore_errors=True)
        return ff, succ, work

    shutil.rmtree(SCRATCH, ignore_errors=True)
    classifications = []
    baseline_finals = baseline_tuple = None
    try:
        # --- reference baseline ---
        ref_work = SCRATCH / "refbase/work"
        stage(ref_work)
        ff, _n, rcs = replay_nos(ref_work, list(range(1, 22)), "refbase", timeout=2)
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

        # --- Task 1: 20 distinct random topological orders, Random(0xB184) stream#1 ---
        rng_order = random.Random(0xB184)
        orders, seen = [], set()
        attempts = 0
        while len(orders) < 20:
            attempts += 1
            o = gen_topo(rng_order)
            if tuple(o) not in seen:
                seen.add(tuple(o))
                orders.append(o)
        print(f"ORDER-GEN attempts={attempts} distinct={len(seen)} method=Kahn-shuffle-avail Random(0xB184) EDGES={EDGES}")
        topo_rows = []
        for idx, o in enumerate(orders, 1):
            pos = {s: i + 1 for i, s in enumerate(o)}
            edgeok = all(pos[a] < pos[b] for a, b in EDGES)
            permok = sorted(o) == list(range(1, 22))
            print(f"ORDER-GEN order{idx:02d} {o} topoEdgesOK={edgeok} permOK={permok}")
            if not (edgeok and permok):
                fails.append(f"order{idx}: generation topo/perm check failed {o}")
            label = f"topo{idx:02d}"
            pdir = SCRATCH / label
            work = pdir / "work"
            stage(work)
            ff, succ, _rcs = replay_nos(work, o, label, timeout=2)
            if ff is None:
                fin = finals_of(work)
                tid = tuple_id(fin)
                mcount = sum(1 for r in TARGET_RELS if fin[r] == baseline_finals[r])
                ok = (mcount == 11 and tid == baseline_tuple)
                print(f"TOPO-ROW order{idx:02d} PASS all21 finalsMATCH={mcount}/11 tuple={tid} order={o}")
                if not ok:
                    fails.append(f"topo order{idx}: all0 but finals {mcount}/11 tuple={tid} != baseline")
            else:
                ok = False
                not_yet = [s for s in range(1, ff[1]) if pos[s] > ff[0]]
                print(f"TOPO-ROW order{idx:02d} FAIL failorderpos={ff[0]} failcanon=s{ff[1]} failtag={ff[2]} rc={ff[3]} "
                      f"line={ff[4]!r} order={o}")
                print(f"MISSING-CANDIDATE order{idx:02d} first-fail s{ff[1]}({ff[2]})@orderpos{ff[0]} line={ff[4]!r}; "
                      f"canonical-earlier steps NOT yet applied before ff (candidate missing-predecessor set, any/all, not pinpointed): {not_yet}")
                fails.append(f"topo order{idx} FAILED ff={ff} missing-candidates={not_yet} (missing precedence, reported not hidden)")
            topo_rows.append((idx, list(o), ff, ok))
            shutil.rmtree(pdir, ignore_errors=True)
        npass = sum(1 for _i, _o, _f, ok in topo_rows if ok)
        print(f"TOPO-SUMMARY pass={npass}/20 fail={20 - npass}/20 distinct-orders={len(seen)}")
        if npass != 20:
            fails.append(f"topo pass {npass}/20 != 20/20")

        # --- Task 2: single-violation negatives (swap pred/succ positions in canonical) ---
        viol_rows = []
        for a, b in EDGES:
            o = list(range(1, 22))
            o[a - 1], o[b - 1] = o[b - 1], o[a - 1]
            pos = {s: i + 1 for i, s in enumerate(o)}
            inverted = [(x, y) for x, y in EDGES if pos[x] > pos[y]]
            only_target = inverted == [(a, b)]
            label = f"viol{a}to{b}"
            pdir = SCRATCH / label
            work = pdir / "work"
            stage(work)
            ff, succ, _rcs = replay_nos(work, o, label, timeout=2)
            exp_canon, exp_tag, exp_line = VIOL_EXPECT[(a, b)]
            is_succ_ff = ff is not None and ff[1] == b
            ok = ff is not None and ff[1] == exp_canon and ff[2] == exp_tag and ff[3] == 1 and exp_line in ff[4] and only_target
            note = ("first-fail=succecessor" if is_succ_ff else
                    "EXCEPTION first-fail=predecessor (successor applied rc0 earlier in order, then predecessor fails; lane182 evidence)")
            print(f"VIOL-ROW s{a}->s{b} swapcanonpos order={o} onlyTargetInverted={only_target} inverted={inverted} "
                  f"outcome={'FAIL' if ff else 'all0'} ff={ff} expectCanon=s{exp_canon} {note} ok={ok}")
            if not ok:
                fails.append(f"violation s{a}->s{b}: expected FAIL s{exp_canon} {exp_tag} line~{exp_line!r} onlyTarget, got ff={ff} inverted={inverted}")
            viol_rows.append((a, b, ff, ok))
            shutil.rmtree(pdir, ignore_errors=True)
        nviol_ok = sum(1 for _a, _b, _f, ok in viol_rows if ok)
        print(f"VIOL-SUMMARY ok={nviol_ok}/8 rows={[(a, b, (f[1], f[2], f[4]) if f else None) for a, b, f, _ok in viol_rows]}")
        print("VIOL-NOTE 7/8 first-fail exactly at successor; s2->s9 first-fail at predecessor s2@43 (s9 itself rc0) — plain exception, still violation-detected")

        # --- Task 4: baseline forward+reverse after ---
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

        # --- Task 5: fuzz, separate Random(0xB184) stream #2 ---
        print("FUZZ-BASELINE-FINALS-VERBATIM (unmutated, full pins):")
        for rel in TARGET_RELS:
            print(f"FUZZ-BASELINE-FINAL {rel} {fmt_pin(baseline_finals[rel])}")
        rng = random.Random(0xB184)  # separate fresh stream from order generation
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
        print(f"FUZZ-SUMMARY cases={NCASES} seed=0xB184(separate-stream) classify={dict(cnt)} "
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
    print("checks: 20 distinct Kahn Random(0xB184) topo orders (8 edges verified per order) all21 finals11 tupleEQ "
          "or MISSING-CANDIDATE plain + FAIL, 8 single-violation swap-pos negatives (7 ff=successor, s2->s9 ff=predecessor s2@43 "
          "exception plain), baseline-after forward+reverse rc0 finals11 POST_SHA MM0fec3c1d/DSCc81bb8cb, "
          "fuzz12 Random(0xB184) separate-stream <=2s/case, seed-flip, sources+patches rehash, scratch clean, wall<=300s")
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
