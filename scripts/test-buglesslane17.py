#!/usr/bin/env python3
"""BUGLESSLANE17 harness (stdlib only): cumulative add-back trajectory —
required-6 base + silent steps re-added one per stage in canonical order,
per-stage finals MATCH tracking vs the canonical-21 baseline.

Basis quoted: REQUIRED6=[1,5,6,7,8,11] (windows-acpi, memmap-msa,
memmap-fwregions, memmap-reserved, memmap-reserved2, memmap-heap-fix) and
SILENT15 canonical order=[2,3,4,9,10,12,13,14,15,16,17,18,19,20,21]
(lane16 basis; lane16 script ast-extracts the same sets from
scripts/test-buglesslane15.py, lane13 verbatim there — extracted live here
again and asserted equal). Replay dicts/order imported live from
scripts/test-buglesslane10.py (lane6 verbatim there); canonical numbering
lane12-16: 1 windows-acpi 2 mu-sister-sync 3 fv-trim-fix 4 moorea-fixed-acpi
5 memmap-msa 6 memmap-fwregions 7 memmap-reserved 8 memmap-reserved2
9 gic.fuzz0 10 memmap-modem 11 memmap-heap-fix 12 heap2.fuzz0 13 el3-cnt-enable
14 xhci-input 15 dwc3-host 16 D1 17 D2 18 D3 19 D4 20 D5 21 gpu-v2.
Lane16 tokens: maximal-6 all0 finals 1/11 MATCH (only a71.fdf),
MM 13148B sha256 52c9555d51747ed876d9118c0d37aaeafb62ec49630b93e4ee6e0a7332554845,
DSC 5556B sha256 5cd3379817f641a6b27d25d6fb4836b6cf6e36f322fb02c74af6c7e560d0f1c5.
(1) Baseline canonical 21 fuzz0 on scratch copies (tmp/phase-buglesslane17/
only), 11-file finals vs lane6 POST_SHA (sha12+size table). (2) Trajectory:
stage0 = required-6 only (verified vs lane16 tokens/MATCH count); stage k
(k=1..15) = required6 + silent[0..k-1] applied in canonical global order,
fresh copies per stage, stop-at-first-failure, timeout 2s/step, no force;
per stage outcome + MATCH count vs baseline-11 + MM/DSC sha12. Pre-stage
11-file pins captured per stage (stage8 pre-state kept for task5). (3)
First-MATCH per file: earliest stage 0-15 where file pin == baseline pin,
else NEVER (11-row table). (4) Stage15 sanity: full canonical set equals
baseline 11/11 (same replay as task1 on fresh copies — redundancy stated).
(5) Reverse: stage8 post-state exact-reverse of its applied steps, return
counted vs stage8 pre-state pins (lane8 INF zero-byte guard: pre-state INF
absent); if stage8 first-failed, SKIP stage8 reverse with that basis and
reverse baseline instead. --seed flips an expectation on an actual observed
outcome -> FAIL rc1. Wall <=300s asserted. patches/ + reference trees
read-only, no new patch files. nice -n 10 patch. Default run removes
scratch; PASS rc0, scratch absent.
"""
import ast
import hashlib
import importlib.util
import pathlib
import shutil
import subprocess
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parent.parent
UEFI = pathlib.Path("/home/signalss/a71/uefi")
SCRATCH = ROOT / "tmp/phase-buglesslane17"
PATCHDIR = ROOT / "patches"
LANE10_SCRIPT = ROOT / "scripts/test-buglesslane10.py"
LANE15_SCRIPT = ROOT / "scripts/test-buglesslane15.py"
EMPTY_PIN = (0, "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855")
EXPECTED_REQUIRED6 = [1, 5, 6, 7, 8, 11]  # lane16 quoted
EXPECTED_SILENT15 = [2, 3, 4, 9, 10, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21]  # lane16 quoted canonical order
LANE16_MM = (13148, "52c9555d51747ed876d9118c0d37aaeafb62ec49630b93e4ee6e0a7332554845")
LANE16_DSC = (5556, "5cd3379817f641a6b27d25d6fb4836b6cf6e36f322fb02c74af6c7e560d0f1c5")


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


def main(argv):
    t0 = time.time()
    seed = "--seed" in argv
    fails = []
    print(f"SCRATCH {SCRATCH}")
    print("CANON-NUMBERING (lane12-16 basis) 1 windows-acpi 2 mu-sister-sync 3 fv-trim-fix 4 moorea-fixed-acpi "
          "5 memmap-msa 6 memmap-fwregions 7 memmap-reserved 8 memmap-reserved2 9 gic.fuzz0 10 memmap-modem "
          "11 memmap-heap-fix 12 heap2.fuzz0 13 el3-cnt-enable 14 xhci-input 15 dwc3-host 16 D1 17 D2 18 D3 19 D4 20 D5 21 gpu-v2")
    silent15, required6 = extract_lane15_sets()
    print(f"LANE16-BASIS-QUOTED REQUIRED6={EXPECTED_REQUIRED6} SILENT15={EXPECTED_SILENT15}")
    print(f"LANE15-EXTRACT REQUIRED6={required6} SILENT15={silent15}")
    if required6 != EXPECTED_REQUIRED6 or silent15 != EXPECTED_SILENT15:
        fails.append(f"extracted sets deviate from lane16 quoted: req={required6} silent={silent15}")
    if sorted(silent15 + required6) != list(range(1, 22)):
        fails.append(f"sets do not partition 1..21: {silent15}+{required6}")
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

    def stage_order(step_nos):
        wanted = set(step_nos)
        return [t for t in FORWARD_SEQ if canon_no[t] in wanted]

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
    stage_results = []  # (k, added_step|None, kind, ff, finals|None, match_count|None)
    stage8 = {"work": None, "order": None, "pre": None, "kind": None}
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

        # --- Task 2: cumulative trajectory stages 0..15 ---
        for k in range(0, 16):
            added = silent15[k - 1] if k >= 1 else None
            step_nos = sorted(required6 + silent15[:k])
            order = stage_order(step_nos)
            sid = f"stage{k:02d}"
            print(f"{sid.upper()} added={'base-required6' if k == 0 else f's{k if False else added}'} "
                  f"step-set={step_nos} orderlen={len(order)}")
            sdir = SCRATCH / sid
            work = sdir / "work"
            work.mkdir(parents=True, exist_ok=True)
            stage(work)
            pre_pins = {rel: pin_of(work / rel) for rel in TARGET_RELS}
            kind, ff, applied = replay_order(work, order, sid)
            finals, mcount = None, None
            if ff is None:
                finals = {rel: pin_of(work / rel) for rel in TARGET_RELS}
                mcount = sum(1 for r in TARGET_RELS if finals[r] == baseline_finals[r])
                print(f"TRAJECTORY stage={k} added={added} outcome=all0 applied={len(order)}/{len(order)} "
                      f"MATCH={mcount}/11 MM={fmt_pin12(finals[L.MM_REL])} DSC={fmt_pin12(finals[L.DSC_REL])}")
            else:
                print(f"TRAJECTORY stage={k} added={added} outcome={kind} failpos={ff[0]} failtag={ff[1]} canon={ff[2]} "
                      f"rc={ff[4]} line={ff[3]!r} applied-before={applied} MATCH=NA MM/DSC=NA")
            stage_results.append((k, added, kind, ff, finals, mcount))
            if k == 0:
                if kind != "all-0":
                    fails.append(f"stage0 lane16-token check: outcome {kind} != all-0 {ff}")
                elif finals is not None:
                    ok_mm = finals[L.MM_REL] == LANE16_MM
                    ok_dsc = finals[L.DSC_REL] == LANE16_DSC
                    print(f"STAGE0-LANE16-CHECK MATCHcount={mcount} expect=1 MM={'MATCH' if ok_mm else 'DRIFT'} "
                          f"pin={fmt_pin(finals[L.MM_REL])} DSC={'MATCH' if ok_dsc else 'DRIFT'} pin={fmt_pin(finals[L.DSC_REL])}")
                    if mcount != 1 or not ok_mm or not ok_dsc:
                        fails.append(f"stage0 drift vs lane16: count={mcount} mm_ok={ok_mm} dsc_ok={ok_dsc}")
            if k == 8:
                stage8.update({"order": list(order), "pre": pre_pins, "kind": kind})
                if kind == "all-0":
                    stage8["work"] = work
                else:
                    shutil.rmtree(sdir, ignore_errors=True)
            elif k != 0 or kind != "all-0":
                shutil.rmtree(sdir, ignore_errors=True)
            else:
                shutil.rmtree(sdir, ignore_errors=True)
        print(f"TRAJECTORY-ROWS {len(stage_results)} (expect 16 = stage0..15)")

        # --- Task 3: first-MATCH stage per file ---
        for rel in TARGET_RELS:
            first = "NEVER"
            for k, _added, kind, _ff, finals, _mc in stage_results:
                if finals is not None and finals[rel] == baseline_finals[rel]:
                    first = k
                    break
            stem = pathlib.Path(rel).name
            print(f"FIRST-MATCH file={rel} stem={stem} baseline={fmt_pin12(baseline_finals[rel])} first-stage={first}")

        # --- Task 4: stage15 sanity (redundant replay of task1 order, stated) ---
        k15 = stage_results[15]
        same15 = (k15[4] == baseline_finals) if k15[4] is not None else False
        print(f"STAGE15-SANITY outcome={k15[2]} MATCH={k15[5]}/11 identical-to-baseline={same15} "
              f"basis=same canonical-21 replay as task1 on fresh copies (redundancy stated)")
        if not same15:
            fails.append(f"stage15 != baseline: kind={k15[2]} match={k15[5]} ff={k15[3]}")

        # --- Task 5: reverse stage8 (else baseline reverse) ---
        if stage8["kind"] == "all-0" and stage8["work"] is not None:
            label, work, order = "stage08", stage8["work"], stage8["order"]
            expect_pins = stage8["pre"]
            print(f"REVERSE-SELECT stage08 basis=exact-reverse of stage8 applied steps on stage8 post-state; "
                  f"return counted vs stage8 pre-state pins captured in task2 (pre-state = staged pristine copies)")
        else:
            label, work, order = "baseline", baseline_work, list(FORWARD_SEQ)
            expect_pins = SOURCE_PINS
            print(f"REVERSE-SKIP stage08 basis=stage8 outcome={stage8['kind']} (not all-0 post-state) -> baseline reverse instead")
        rev_rcs = []
        for i, tag in enumerate(reversed(order), 1):
            rc, out = run_patch(work, patch_paths[tag], f"rev/{label}/{i}/{tag}", timeout=2, reverse=True, label="REVERSE")
            rev_rcs.append(rc)
            print(f"REV {label} step={i} tag={tag} rc={rc}" + (f" first={failed_line(out)!r}" if rc != 0 else ""))
            if rc == "TIMEOUT":
                break
        inf_path = work / L.INF_REL
        leftover = pin_of(inf_path)
        print(f"REV-INF {label} after-reverse {fmt_pin(leftover)} expect-pre={fmt_pin(expect_pins[L.INF_REL])}")
        if leftover == EMPTY_PIN and expect_pins[L.INF_REL] is None:
            inf_path.unlink()
            print(f"REV-INF-RM {label} removed 0B leftover (lane8 guard)")
        same = 0
        for rel in TARGET_RELS:
            got = pin_of(work / rel)
            ok = got == expect_pins[rel]
            same += ok
            print(f"REV-RETURN {label} {rel} expect={fmt_pin(expect_pins[rel])} after={fmt_pin(got)} identical={'YES' if ok else 'NO'}")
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
            ff_stages = [(k, added, ff) for k, added, kind, ff, _fin, _mc in stage_results if kind != "all-0"]
            k0, _a0, kind0, _f0, fin0, mc0 = stage_results[0]
            if ff_stages:
                kk, aa, ff0 = ff_stages[0]
                fails.append(f"SEED expectation-flip: asserted stage{kk} added={aa} first-fail all-0 (actual {ff0})")
                print(f"SEED-FLIP asserted stage{kk} all-0 -> FAIL required")
            elif fin0 is not None and fin0[L.MM_REL] != baseline_finals[L.MM_REL]:
                fails.append(f"SEED expectation-flip: asserted stage0 MM MATCH baseline (actual DIFFER pin={fmt_pin(fin0[L.MM_REL])} count={mc0})")
                print("SEED-FLIP asserted stage0 MM MATCH -> FAIL required")
            else:
                fails.append("SEED expectation-flip: asserted stage0 MATCH==11 (actual see TRAJECTORY stage=0)")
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
    traj = [(k, mc) for k, _a, _kind, _ff, _fin, mc in stage_results]
    print("checks: baseline 21 rc0 + 11-file POST_SHA finals sha12 table, stage0 lane16 tokens MATCH=1 MM/DSC pins, "
          "16 cumulative stages canonical order stop-at-first-fail 2s/step no-force MATCH-count + MM/DSC sha12, "
          "first-MATCH per 11 files, stage15==baseline redundancy stated, stage8 reverse vs pre-state pins INF guard, "
          "seed-flip in --seed mode, sources+patches re-hash, scratch clean, wall<=300s")
    print(f"TRAJECTORY-SUMMARY match-counts={traj} first-fail-stages={[(k, ff[1], ff[3]) for k, _a, kind, ff, _f, _m in stage_results if kind != 'all-0']}")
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
