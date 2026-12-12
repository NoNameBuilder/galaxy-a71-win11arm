#!/usr/bin/env python3
"""BUGLESSLANE12 harness (stdlib only): adjacent-swap order-sensitivity map
for the canonical 21-step patch replay.

Basis quoted: replay dicts/order imported live from
scripts/test-buglesslane10.py (lane6 verbatim there), canonical numbering
as in scripts/test-buglesslane11.py: 1 windows-acpi 2 mu-sister-sync
3 fv-trim-fix 4 moorea-fixed-acpi 5 memmap-msa 6 memmap-fwregions
7 memmap-reserved 8 memmap-reserved2 9 gic.fuzz0 10 memmap-modem
11 memmap-heap-fix 12 heap2.fuzz0 13 el3-cnt-enable 14 xhci-input
15 dwc3-host 16 sec-heap-lookup-fix(D1) 17 silicbug1-d2(D2) 18 silicbug1-d3(D3)
19 silicbug1-d4(D4) 20 silicbug1-d5(D5) 21 merged10-gpu0-crs-v2.
(1) Baseline canonical 21 fuzz0 on scratch copies (tmp/phase-buglesslane12/
only), finals vs lane6 POST_SHA (MM/DSC headline). (2) Adjacent swaps:
for each i=1..20 swap canonical steps i,i+1, fresh copies, swapped-order
replay stop-at-first-failure, timeout 2s/step, no force; 20-row table.
(3) Constraint map evidence-only: swap all-0 = order-free; swap fails =
order-required, subclassified by failing tag (earlier-moved = step i+1
applied at position i, later-moved = step i applied at position i+1,
downstream = any later position). Cross-check rows for lane11 histogram
steps s7/s11/s18. (4) Minimal-move probes: D3 moved to immediately after
canonical steps 8, 13, 15; D1 moved to after step 13 (before xhci-input).
(5) Reverse spot-check: first 2 all-0 swaps (exact reverse of swapped
order) else baseline order, patch -R fuzz0, pristine return 11/11 with
lane8 INF zero-byte guard. --seed asserts first order-required swap all-0
-> FAIL rc1. Wall <=300s asserted. patches/ + reference trees read-only.
nice -n 10 patch. Default run removes scratch; PASS rc0, scratch absent.
"""
import collections
import importlib.util
import pathlib
import shutil
import subprocess
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parent.parent
UEFI = pathlib.Path("/home/signalss/a71/uefi")
SCRATCH = ROOT / "tmp/phase-buglesslane12"
PATCHDIR = ROOT / "patches"
LANE10_SCRIPT = ROOT / "scripts/test-buglesslane10.py"
EMPTY_PIN = (0, "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855")


def load_basis():
    spec = importlib.util.spec_from_file_location("lane10basis", LANE10_SCRIPT)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def pin_of(p):
    p = pathlib.Path(p)
    return (p.stat().st_size, L_sha(p)) if p.is_file() else None


def L_sha(p):
    import hashlib
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()


def fmt_pin(pin):
    return "ABSENT" if pin is None else f"size={pin[0]} sha={pin[1]}"


def failed_line(out):
    for line in out.splitlines():
        if "FAILED" in line:
            return line.strip()
    ls = [l for l in out.splitlines() if l.strip()]
    return ls[0].strip() if ls else "<no output>"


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
    print("CANON-NUMBERING 1 windows-acpi 2 mu-sister-sync 3 fv-trim-fix 4 moorea-fixed-acpi 5 memmap-msa "
          "6 memmap-fwregions 7 memmap-reserved 8 memmap-reserved2 9 gic.fuzz0 10 memmap-modem 11 memmap-heap-fix "
          "12 heap2.fuzz0 13 el3-cnt-enable 14 xhci-input 15 dwc3-host 16 D1(sec-heap) 17 D2 18 D3 19 D4 20 D5 21 gpu-v2")
    if seed:
        print("SEED-ARMED expectation-flip: first order-required swap asserted all-0 -> FAIL expected")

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
        """Stop-at-first-failure. Returns (kind, firstfail|None, applied_count)."""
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
    kept_swaps = []  # (swapid, work, swapped_order)
    swap_results = []  # (i, tag_i, tag_j, kind, ff)
    try:
        # --- Task 1: baseline canonical 21 ---
        rcs = []
        for i, tag in enumerate(FORWARD_SEQ, 1):
            rc, out = run_patch(baseline_work, patch_paths[tag], f"base/{i}/{tag}", timeout=10)
            rcs.append(rc)
            print(f"BASELINE step={i} tag={tag} patch={PATCHES[tag][0]} rc={rc}")
        print(f"BASELINE-RCS {rcs}")
        if rcs != [0] * 21:
            fails.append(f"baseline rcs {rcs} != all 0 x21")
        match = 0
        for rel in TARGET_RELS:
            got = pin_of(baseline_work / rel)
            ok = got == POST_SHA[rel]
            match += ok
            print(f"BASELINE-FINAL {rel} {fmt_pin(got)} expect={fmt_pin(POST_SHA[rel])} {'MATCH' if ok else 'DRIFT'}")
        print(f"BASELINE-FINAL-MATCH {match}/{len(TARGET_RELS)}")
        print(f"BASELINE-HEADLINE-MM {fmt_pin(pin_of(baseline_work / L.MM_REL))} "
              f"{'MATCH' if pin_of(baseline_work / L.MM_REL) == POST_SHA[L.MM_REL] else 'DRIFT'}")
        print(f"BASELINE-HEADLINE-DSC {fmt_pin(pin_of(baseline_work / L.DSC_REL))} "
              f"{'MATCH' if pin_of(baseline_work / L.DSC_REL) == POST_SHA[L.DSC_REL] else 'DRIFT'}")
        if match != len(TARGET_RELS):
            fails.append(f"baseline finals {match}/{len(TARGET_RELS)} != all")

        # --- Task 2: adjacent swaps i,i+1 for i=1..20 ---
        for i in range(1, 21):
            a, b = FORWARD_SEQ[i - 1], FORWARD_SEQ[i]
            order = list(FORWARD_SEQ)
            order[i - 1], order[i] = b, a
            sid = f"swap{i:02d}"
            print(f"{sid.upper()} pair=({i}:{a},{i + 1}:{b}) swapped-order-canon={[canon_no[t] for t in order]}")
            sdir = SCRATCH / sid
            work = sdir / "work"
            work.mkdir(parents=True, exist_ok=True)
            stage(work)
            kind, ff, applied = replay_order(work, order, sid)
            swap_results.append((i, a, b, kind, ff))
            if ff is None:
                print(f"SWAP-ROW i={i} pair=({i}:{a},{i + 1}:{b}) outcome=all0 applied=21/21")
                if len(kept_swaps) < 2:
                    kept_swaps.append((sid, work, list(order)))
            else:
                print(f"SWAP-ROW i={i} pair=({i}:{a},{i + 1}:{b}) outcome={kind} "
                      f"failpos={ff[0]} failtag={ff[1]} canon={ff[2]} rc={ff[4]} line={ff[3]!r} applied-before={applied}")
                shutil.rmtree(sdir, ignore_errors=True)
        print(f"SWAP-TABLE-ROWS {len(swap_results)} (expect 20)")

        # --- Task 3: constraint map (evidence only) + lane11 cross-check ---
        order_free, req_later_moved, req_earlier_moved, req_downstream, other_fail = [], [], [], [], []
        for i, a, b, kind, ff in swap_results:
            if kind == "all-0":
                order_free.append((i, a, b))
            elif ff is not None and ff[1] == b and ff[0] == i:
                req_earlier_moved.append((i, a, b, ff))
            elif ff is not None and ff[1] == a and ff[0] == i + 1:
                req_later_moved.append((i, a, b, ff))
            elif ff is not None and ff[0] > i + 1:
                req_downstream.append((i, a, b, ff))
            else:
                other_fail.append((i, a, b, ff))
        print(f"CONSTRAINT-COUNTS order-free(all0)={len(order_free)} order-required={20 - len(order_free)} "
              f"[fail@earlier-moved(step{i}+1 first)={len(req_earlier_moved)} "
              f"fail@later-moved(step{i} second)={len(req_later_moved)} fail@downstream={len(req_downstream)} other={len(other_fail)}]")
        print(f"CONSTRAINT-ORDER-FREE {[(i, a, b) for i, a, b in order_free]}")
        print(f"CONSTRAINT-REQUIRED-EARLIER-MOVED {[(i, a, b, ff[1], ff[3]) for i, a, b, ff in req_earlier_moved]}")
        print(f"CONSTRAINT-REQUIRED-LATER-MOVED {[(i, a, b, ff[1], ff[3]) for i, a, b, ff in req_later_moved]}")
        print(f"CONSTRAINT-REQUIRED-DOWNSTREAM {[(i, a, b, ff[0], ff[1], ff[3]) for i, a, b, ff in req_downstream]}")
        if other_fail:
            print(f"CONSTRAINT-OTHER {other_fail}")
        print("CROSSCHECK lane11 histogram steps s7(memmap-reserved) s11(memmap-heap-fix) s18(D3): adjacent swaps involving them:")
        watch = {7, 11, 18}
        for i, a, b, kind, ff in swap_results:
            if i in watch or (i + 1) in watch:
                outcome = "all0" if kind == "all-0" else f"{kind} pos={ff[0]} tag={ff[1]} line={ff[3]!r}"
                print(f"CROSSCHECK swap{i:02d} pair=({i}:{a},{i + 1}:{b}) outcome={outcome}")
        print("CONSTRAINT-NOTE evidence-only from these 20 swaps + 4 probes; no new canonical claim")

        # --- Task 4: minimal-move probes ---
        def move_after(order_tags, move_tag, after_canon_no):
            lst = list(order_tags)
            lst.remove(move_tag)
            anchor = FORWARD_SEQ[after_canon_no - 1]
            lst.insert(lst.index(anchor) + 1, move_tag)
            return lst

        probes = [
            ("probe-d3-after8", move_after(FORWARD_SEQ, "D3", 8), "move D3(s18) to immediately after step8 memmap-reserved2"),
            ("probe-d3-after13", move_after(FORWARD_SEQ, "D3", 13), "move D3(s18) to immediately after step13 el3-cnt-enable"),
            ("probe-d3-after15", move_after(FORWARD_SEQ, "D3", 15), "move D3(s18) to immediately after step15 dwc3-host"),
            ("probe-d1-after13", move_after(FORWARD_SEQ, "D1", 13), "move D1(s16 sec-heap) to after step13 el3, before xhci-input s14"),
        ]
        probe_results = []
        for pid, order, basis in probes:
            print(f"{pid.upper()} basis={basis} order-canon={[canon_no[t] for t in order]}")
            pdir = SCRATCH / pid
            work = pdir / "work"
            work.mkdir(parents=True, exist_ok=True)
            stage(work)
            kind, ff, applied = replay_order(work, order, pid)
            probe_results.append((pid, kind, ff))
            if ff is None:
                print(f"PROBE-ROW {pid} outcome=all0 applied=21/21 basis={basis!r}")
            else:
                print(f"PROBE-ROW {pid} outcome={kind} failpos={ff[0]} failtag={ff[1]} canon={ff[2]} rc={ff[4]} line={ff[3]!r} applied-before={applied}")
            shutil.rmtree(pdir, ignore_errors=True)
        print(f"PROBE-SUMMARY {[(p, k) for p, k, _f in probe_results]}")

        # --- Task 5: reverse spot-check ---
        selected = list(kept_swaps[:2])
        if len(selected) < 2:
            print(f"REVERSE-FILL baseline order used (all0 swaps kept={len(kept_swaps)})")
            selected.append(("baseline", baseline_work, list(FORWARD_SEQ)))
        print(f"REVERSE-SELECT {[s[0] for s in selected]}")
        seen_baseline = False
        for label, work, order in selected:
            if order == FORWARD_SEQ:
                if seen_baseline:
                    print(f"REV-SKIP {label} baseline already reversed once (tree pristine)")
                    continue
                seen_baseline = True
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
            print(f"REV-RESULT {label} rcs={rev_rcs} return={same}/11 rej={rej}")
            if rev_rcs != [0] * 21:
                fails.append(f"reverse {label} rcs != all0: {rev_rcs}")
            if same != 11:
                fails.append(f"reverse {label} return {same}/11 != 11/11")
            if rej:
                fails.append(f"reverse {label} rej: {rej}")

        # --- seed expectation-flip ---
        if seed:
            req = [(i, a, b, ff) for i, a, b, k, ff in swap_results if k != "all-0"]
            if req:
                i0, a0, b0, ff0 = req[0]
                fails.append(f"SEED expectation-flip: asserted swap{i0:02d} ({a0},{b0}) order-required all-0 (actual {ff0})")
                print(f"SEED-FLIP asserted swap{i0:02d} all-0 -> FAIL required")
            else:
                fails.append(f"SEED expectation-flip: asserted baseline MM final==post15 token {fmt_pin(L.POST_SHA[L.MM_REL])}==13937B (actual differs)")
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
    hist = collections.Counter(k for _i, _a, _b, k, _f in swap_results)
    print("checks: baseline 21 rc0 + POST_SHA finals MM/DSC headline, 20 adjacent swaps stop-at-first-fail "
          "2s/step timeout no-force, constraint map evidence-only + lane11 s7/s11/s18 cross-check, "
          "4 minimal-move probes, reverse spot-check INF guard 11/11, seed-flip in --seed mode, "
          "sources+patches re-hash, scratch clean, wall<=300s")
    print(f"SWAP-SUMMARY {dict(hist)} order-free-count={sum(1 for _i,_a,_b,k,_f in swap_results if k=='all-0')}")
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
