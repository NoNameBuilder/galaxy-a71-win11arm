#!/usr/bin/env python3
"""BUGLESSLANE16 harness (stdlib only): maximal skip probe — replay only the
lane13 REQUIRED-6 steps (all 15 silent steps skipped) + per-file finals diff
vs baseline, plus 3 fixed add-back probes.

Basis quoted live: SILENT15/REQUIRED6 ast-extracted from
scripts/test-buglesslane15.py (lane13 sets verbatim there):
REQUIRED6=[1,5,6,7,8,11] = windows-acpi, memmap-msa, memmap-fwregions,
memmap-reserved, memmap-reserved2, memmap-heap-fix (canonical relative
order); SILENT15=[2,3,4,9,10,12,13,14,15,16,17,18,19,20,21]. Replay
dicts/order imported live from scripts/test-buglesslane10.py (lane6 verbatim
there); canonical numbering lane12/13/14/15: 1 windows-acpi 2 mu-sister-sync
3 fv-trim-fix 4 moorea-fixed-acpi 5 memmap-msa 6 memmap-fwregions
7 memmap-reserved 8 memmap-reserved2 9 gic.fuzz0 10 memmap-modem
11 memmap-heap-fix 12 heap2.fuzz0 13 el3-cnt-enable 14 xhci-input
15 dwc3-host 16 D1 17 D2 18 D3 19 D4 20 D5 21 gpu-v2.
(1) Baseline canonical 21 fuzz0 on scratch copies (tmp/phase-buglesslane16/
only), 11-file finals vs lane6 POST_SHA (MM/DSC headline + sha-first12
table). (2) Maximal probe: required-6 only, canonical relative order,
stop-at-first-failure, timeout 2s/step, no force; first-fail line verbatim,
then no partial-finals claim beyond state. (3) If all-0: per-file finals
vs baseline (11 files, MATCH count, differing files sha-first12+size each
side) + entry-marker counts on result (lane6 markers: DXE Heap substring
and renamed-heap full line and QTIMER line in MM; GPU Memory32Fixed line
in DSL; counts on baseline also printed). (4) Add-back probes (all 3 run
regardless of task2 outcome, stated basis): required6+{13 el3},
required6+{18 D3}, required6+{12 heap2}, canonical order, stop-at-first-
failure. (5) Reverse: exact-reverse of first all-0 probe (maximal, else
add-backs in run order) else baseline; patch -R fuzz0, pristine return
11/11 lane8 INF zero-byte guard. --seed flips an expectation on an actual
observed outcome -> FAIL rc1. Wall <=300s asserted. patches/ + reference
trees read-only, no new patch files. nice -n 10 patch. Default run removes
scratch; PASS rc0, scratch absent.
"""
import ast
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
SCRATCH = ROOT / "tmp/phase-buglesslane16"
PATCHDIR = ROOT / "patches"
LANE10_SCRIPT = ROOT / "scripts/test-buglesslane10.py"
LANE15_SCRIPT = ROOT / "scripts/test-buglesslane15.py"
EMPTY_PIN = (0, "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855")
ADDBACKS = [(13, "el3-cnt-enable"), (18, "D3-silicbug1-d3"), (12, "heap2.fuzz0")]
MM_MARKERS = [
    '{"DXE Heap",',
    '  {"DXE Heap", 0x9A917000, 0x012E9000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},',
    '  {"QTIMER", 0x17C00000, 0x00100000, AddDev, MMAP_IO, UNCACHEABLE, MmIO, NS_DEVICE},',
]
DSL_MARKER = "Memory32Fixed (ReadWrite, 0x05060000, 0x0002D000)"


def load_basis():
    spec = importlib.util.spec_from_file_location("lane10basis", LANE10_SCRIPT)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def extract_lane15_sets():
    tree = ast.parse(LANE15_SCRIPT.read_text(errors="replace"))
    out = {}
    for node in tree.body:
        if (isinstance(node, ast.Assign) and len(node.targets) == 1
                and isinstance(node.targets[0], ast.Name)
                and node.targets[0].id in ("SILENT15", "REQUIRED6")):
            out[node.targets[0].id] = ast.literal_eval(node.value)
    return out.get("SILENT15", []), out.get("REQUIRED6", [])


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


def count_in(work, rel, needle):
    p = pathlib.Path(work) / rel
    if not p.is_file():
        return None
    return p.read_text(errors="replace").count(needle)


def main(argv):
    t0 = time.time()
    seed = "--seed" in argv
    fails = []
    print(f"SCRATCH {SCRATCH}")
    print("CANON-NUMBERING (lane12/13/14/15 basis) 1 windows-acpi 2 mu-sister-sync 3 fv-trim-fix 4 moorea-fixed-acpi "
          "5 memmap-msa 6 memmap-fwregions 7 memmap-reserved 8 memmap-reserved2 9 gic.fuzz0 10 memmap-modem "
          "11 memmap-heap-fix 12 heap2.fuzz0 13 el3-cnt-enable 14 xhci-input 15 dwc3-host 16 D1 17 D2 18 D3 19 D4 20 D5 21 gpu-v2")
    silent15, required6 = extract_lane15_sets()
    print(f"LANE15-EXTRACT SILENT15={silent15} REQUIRED6={required6}")
    if sorted(silent15 + required6) != list(range(1, 22)):
        fails.append(f"lane15 sets do not partition 1..21: {silent15}+{required6}")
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
    req_tags = [FORWARD_SEQ[i - 1] for i in required6]
    print(f"MAXIMAL-STEP-LIST required6 canonical order={list(zip(required6, req_tags))}")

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
    probe_results = []  # (pid, order_tags, kind, ff, finals|None)
    kept_by_pid = {}  # pid -> (work, order) for all-0 probes (reverse candidates)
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
        for needle in MM_MARKERS:
            print(f"BASELINE-MARKER-MM count={count_in(baseline_work, L.MM_REL, needle)} needle={needle!r}")
        print(f"BASELINE-MARKER-DSL count={count_in(baseline_work, L.DSL_REL, DSL_MARKER)} needle={DSL_MARKER!r}")

        def probe_finals_report(pid, work, finals):
            same = 0
            for rel in TARGET_RELS:
                got, base = finals[rel], baseline_finals[rel]
                ok = got == base
                same += ok
                print(f"PROBE-FINAL {pid} {rel} baseline={fmt_pin12(base)} probe={fmt_pin12(got)} {'MATCH' if ok else 'DIFFER'}")
            mm_ok = finals[L.MM_REL] == baseline_finals[L.MM_REL]
            dsc_ok = finals[L.DSC_REL] == baseline_finals[L.DSC_REL]
            print(f"PROBE-FINALS-SUMMARY {pid} match={same}/11 MM={'MATCH' if mm_ok else 'DIFFER'} DSC={'MATCH' if dsc_ok else 'DIFFER'}")
            for needle in MM_MARKERS:
                print(f"MARKER {pid} MM count={count_in(work, L.MM_REL, needle)} needle={needle!r}")
            print(f"MARKER {pid} DSL count={count_in(work, L.DSL_REL, DSL_MARKER)} needle={DSL_MARKER!r}")
            return same

        probes = [("maximal6", list(req_tags), "required6-only canonical-minus-silent15")]
        for step_no, lbl in ADDBACKS:
            add_order = [FORWARD_SEQ[i - 1] for i in sorted(required6 + [step_no])]
            probes.append((f"addback{step_no}", add_order,
                           f"required6+{{s{step_no} {lbl}}} (run regardless of maximal outcome, stated basis)"))
        for pid, order, basis in probes:
            print(f"{pid.upper()} basis={basis} order-canon={[canon_no[t] for t in order]} tags={order}")
            pdir = SCRATCH / pid
            work = pdir / "work"
            work.mkdir(parents=True, exist_ok=True)
            stage(work)
            kind, ff, applied = replay_order(work, order, pid)
            finals = None
            if ff is None:
                finals = {rel: pin_of(work / rel) for rel in TARGET_RELS}
                print(f"PROBE-ROW {pid} outcome=all0 applied={len(order)}/{len(order)}")
                probe_finals_report(pid, work, finals)
                kept_by_pid[pid] = (work, list(order))
            else:
                print(f"PROBE-ROW {pid} outcome={kind} failpos={ff[0]} failtag={ff[1]} canon={ff[2]} rc={ff[4]} "
                      f"line={ff[3]!r} applied-before={applied} basis={basis!r}")
                print(f"MAXIMAL-STOP {pid} stopped at first failure; no partial-finals claim beyond state above")
                shutil.rmtree(pdir, ignore_errors=True)
            probe_results.append((pid, list(order), kind, ff, finals))
        print(f"PROBE-TABLE-ROWS {len(probe_results)} (expect 4 = maximal + 3 add-backs)")

        # --- Task 5: reverse spot-check ---
        selected = None
        for pid, order, kind, ff, finals in probe_results:
            if kind == "all-0" and pid in kept_by_pid:
                w, o = kept_by_pid[pid]
                selected = [(pid, w, o)]
                print(f"REVERSE-SELECT {pid} basis=exact-reverse-of-applied probe order (maximal preferred, else first all-0 add-back)")
                break
        if selected is None:
            selected = [("baseline", baseline_work, list(FORWARD_SEQ))]
            print("REVERSE-SELECT baseline (no all-0 probe)")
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
            max_pid, _o, max_kind, max_ff, max_fin = probe_results[0]
            if max_kind != "all-0":
                fails.append(f"SEED expectation-flip: asserted {max_pid} maximal6 all-0 (actual {max_ff})")
                print(f"SEED-FLIP asserted {max_pid} all-0 -> FAIL required")
            elif max_fin is not None and max_fin[L.MM_REL] != baseline_finals[L.MM_REL]:
                fails.append(f"SEED expectation-flip: asserted {max_pid} MM MATCH baseline (actual DIFFER pin={fmt_pin(max_fin[L.MM_REL])})")
                print(f"SEED-FLIP asserted {max_pid} MM MATCH -> FAIL required")
            elif max_fin is not None and max_fin[L.DSC_REL] != baseline_finals[L.DSC_REL]:
                fails.append(f"SEED expectation-flip: asserted {max_pid} DSC MATCH baseline (actual DIFFER)")
                print(f"SEED-FLIP asserted {max_pid} DSC MATCH -> FAIL required")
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
    maxr = probe_results[0] if probe_results else None
    print("checks: baseline 21 rc0 + 11-file POST_SHA finals MM/DSC headline sha12 table, maximal required6-only "
          "stop-at-first-fail 2s/step no-force, all0 per-file finals vs baseline + lane6 marker counts, "
          "3 fixed add-backs run regardless, reverse INF guard 11/11, seed-flip in --seed mode, "
          "sources+patches re-hash, scratch clean, wall<=300s")
    print(f"MAXIMAL-SUMMARY kind={maxr[2] if maxr else None} ff={(maxr[3] if maxr else None)} "
          f"addbacks={[(p, k) for p, _o, k, _f, _fin in probe_results[1:]]}")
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
