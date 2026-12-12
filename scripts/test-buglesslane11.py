#!/usr/bin/env python3
"""BUGLESSLANE11 harness (stdlib only): patch manifest v3 + step-order fuzz.

Basis quoted: scripts/test-buglesslane6.py LANE1 (8) / REGEN (2) / ALL_PINS
(69-file manifest v2) extracted live via ast.literal_eval; replay basis
PATCHES/SOURCE_PINS/POST_SHA/CANONICAL/FD18_CONT imported live from
scripts/test-buglesslane10.py (lane6 verbatim there). (1) Manifest v3:
sha256+size of EVERY patches/ file vs lane6 tokens (LANE1-8, regen-2,
r12rev-in-ALL_PINS, full ALL_PINS-69); NEW-SINCE-LANE6 = actual minus
ALL_PINS. (2) Baseline: canonical 15 + FD18-cont 6 fuzz0 replay on scratch
copies (tmp/phase-buglesslane11/ only), finals vs POST_SHA (MM/DSC
headline). (3) Order fuzz: random.Random(0xB11), 12 seeded permutations of
the 21 patch-steps (script steps 16-18 NO-PATCH-FILE excluded, stated),
fresh copies per permutation, stop-at-first-failure, timeout 2s/step, no
force. Classify all-0 vs first-fail (position + canonical step# + FAILED
hunk first line verbatim). (4) Adjacent-pair observations from task3 only
(evidence, no new canonical claim). (5) Reverse spot-check: 2 all-0
permutations if any else baseline order, patch -R fuzz0 in exact reverse
of applied order, pristine return 11/11 with lane8 INF zero-byte guard.
--seed flips expectation on perm00 (asserts all-0) -> FAIL rc1. Wall
<=300s asserted. patches/ + reference trees read-only. nice -n 10 patch.
Default run removes scratch; PASS rc0, scratch absent.
"""
import ast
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
SCRATCH = ROOT / "tmp/phase-buglesslane11"
PATCHDIR = ROOT / "patches"
LANE6_SCRIPT = ROOT / "scripts/test-buglesslane6.py"
LANE10_SCRIPT = ROOT / "scripts/test-buglesslane10.py"
NPERM = 12
NEW4_CANDIDATES = ["a71pkg-memmap-r12rev.patch", "a71pkg-r14-false.patch",
                   "el3-cnt-disable.patch", "check-acpi-dts-discovery.patch"]
EMPTY_PIN = (0, "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855")


def load_lane10():
    spec = importlib.util.spec_from_file_location("lane10basis", LANE10_SCRIPT)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def extract_lane6_dicts():
    tree = ast.parse(LANE6_SCRIPT.read_text(errors="replace"))
    out = {}
    for node in tree.body:
        if (isinstance(node, ast.Assign) and len(node.targets) == 1
                and isinstance(node.targets[0], ast.Name)
                and node.targets[0].id in ("LANE1", "REGEN", "ALL_PINS")):
            out[node.targets[0].id] = ast.literal_eval(node.value)
    return out


def sha(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()


def pin_of(p):
    return (p.stat().st_size, sha(p)) if p.is_file() else None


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
        for line in out.splitlines()[:12]:
            print(f"  | {line}")
    return rc, out


def main(argv):
    t0 = time.time()
    seed = "--seed" in argv
    fails = []
    print(f"SCRATCH {SCRATCH}")
    if seed:
        print("SEED-ARMED expectation-flip: perm00 asserted all-0 -> FAIL expected")

    L = load_lane10()
    PATCHES, SOURCE_PINS, POST_SHA = L.PATCHES, L.SOURCE_PINS, L.POST_SHA
    FORWARD_SEQ, TARGET_RELS = L.FORWARD_SEQ, L.TARGET_RELS
    canon_no = {tag: i + 1 for i, tag in enumerate(FORWARD_SEQ)}
    print(f"BASIS lane10 PATCHES={len(PATCHES)} FORWARD={len(FORWARD_SEQ)} targets={len(TARGET_RELS)}")
    print("SCRIPT-STEPS-NOTE steps16-18 NO-PATCH-FILE excluded from permutations (stated); permutation universe = 21 patch-steps only")

    # --- Task 1: manifest v3 over every patches/ file ---
    d6 = extract_lane6_dicts()
    lane1, regen, all_pins = d6.get("LANE1", {}), d6.get("REGEN", {}), d6.get("ALL_PINS", {})
    print(f"LANE6-EXTRACT LANE1={len(lane1)} REGEN={len(regen)} ALL_PINS={len(all_pins)}")
    if (len(lane1), len(regen), len(all_pins)) != (8, 2, 69):
        fails.append(f"lane6 extract counts {(len(lane1), len(regen), len(all_pins))} != (8,2,69)")
    actual_files = sorted(p for p in PATCHDIR.iterdir() if p.is_file())
    print(f"PATCHES-ACTUAL-COUNT {len(actual_files)}")
    manifest_match, manifest_drift, new_since = 0, [], []
    for p in actual_files:
        pin = pin_of(p)
        if p.name in all_pins:
            ok = pin == all_pins[p.name]
            manifest_match += ok
            if not ok:
                manifest_drift.append(p.name)
            print(f"MANIFEST {p.name} {fmt_pin(pin)} v2={'MATCH' if ok else 'DRIFT'} expect={fmt_pin(all_pins[p.name])}")
        else:
            new_since.append(p.name)
            print(f"MANIFEST {p.name} {fmt_pin(pin)} NEW-SINCE-LANE6 sha256first8={pin[1][:8]} size={pin[0]}")
    for name in sorted(set(all_pins) - {p.name for p in actual_files}):
        manifest_drift.append(name)
        print(f"MANIFEST-MISSING {name} in ALL_PINS but absent on disk")
    print(f"MANIFEST-V2-MATCH {manifest_match}/{len(all_pins)} drift={manifest_drift}")
    print(f"NEW-SINCE-LANE6-COUNT {len(new_since)} {new_since}")
    for name in NEW4_CANDIDATES:
        pin = pin_of(PATCHDIR / name)
        print(f"NEW4-CANDIDATE {name} {fmt_pin(pin)} sha256first8={pin[1][:8] if pin else None} "
              f"in-ALL_PINS={name in all_pins} v2pin={fmt_pin(all_pins.get(name))}")
    lane1_match = sum(1 for n, tok in lane1.items() if pin_of(PATCHDIR / n) == tok)
    print(f"LANE1-MATCH {lane1_match}/8")
    for n, tok in lane1.items():
        print(f"LANE1-TOKEN {n} {fmt_pin(pin_of(PATCHDIR / n))} {'MATCH' if pin_of(PATCHDIR / n) == tok else 'DRIFT'}")
    regen_match = sum(1 for n, tok in regen.items() if pin_of(PATCHDIR / n) == tok)
    print(f"REGEN-MATCH {regen_match}/2")
    for n, tok in regen.items():
        print(f"REGEN-TOKEN {n} {fmt_pin(pin_of(PATCHDIR / n))} {'MATCH' if pin_of(PATCHDIR / n) == tok else 'DRIFT'}")
    r12 = "a71pkg-memmap-r12rev.patch"
    print(f"R12REV-QUOTED in-ALL_PINS={r12 in all_pins} {'MATCH' if pin_of(PATCHDIR / r12) == all_pins.get(r12) else 'DRIFT'} "
          f"actual={fmt_pin(pin_of(PATCHDIR / r12))}")
    if manifest_drift:
        fails.append(f"manifest v2 drift: {manifest_drift}")
    if lane1_match != 8:
        fails.append(f"LANE1 tokens {lane1_match}/8 != 8/8")
    if regen_match != 2:
        fails.append(f"REGEN tokens {regen_match}/2 != 2/2")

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

    shutil.rmtree(SCRATCH, ignore_errors=True)
    baseline_work = SCRATCH / "baseline/work"
    baseline_work.mkdir(parents=True, exist_ok=True)
    stage(baseline_work)
    kept = []  # (label, work, applied_order_tags) for reverse spot-check
    perm_results = []  # (perm_id, order_tags, kind, firstfail(pos,tag,canonno,line,rc))
    try:
        # --- Task 2: baseline canonical 15 + FD18-cont 6 fuzz0 ---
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
        print(f"BASELINE-HEADLINE-MM {fmt_pin(pin_of(baseline_work / L.MM_REL))} expect={fmt_pin(POST_SHA[L.MM_REL])} "
              f"{'MATCH' if pin_of(baseline_work / L.MM_REL) == POST_SHA[L.MM_REL] else 'DRIFT'}")
        print(f"BASELINE-HEADLINE-DSC {fmt_pin(pin_of(baseline_work / L.DSC_REL))} expect={fmt_pin(POST_SHA[L.DSC_REL])} "
              f"{'MATCH' if pin_of(baseline_work / L.DSC_REL) == POST_SHA[L.DSC_REL] else 'DRIFT'}")
        if match != len(TARGET_RELS):
            fails.append(f"baseline finals {match}/{len(TARGET_RELS)} != all")

        # --- Task 3: order-sensitivity permutations, stop-at-first-failure ---
        rng = random.Random(0xB11)
        perms = [rng.sample(FORWARD_SEQ, len(FORWARD_SEQ)) for _ in range(NPERM)]
        print(f"PERM-SEED 0xB11 count={NPERM} universe=21 patch-steps (script steps16-18 excluded)")
        for pi, order in enumerate(perms):
            pid = f"perm{pi:02d}"
            print(f"{pid.upper()}-ORDER canon-nos={[canon_no[t] for t in order]} tags={order}")
            pdir = SCRATCH / pid
            work = pdir / "work"
            work.mkdir(parents=True, exist_ok=True)
            stage(work)
            firstfail, applied = None, []
            for pos, tag in enumerate(order, 1):
                rc, out = run_patch(work, patch_paths[tag], f"{pid}/pos{pos}/{tag}", timeout=2)
                if rc == 0:
                    applied.append(tag)
                else:
                    firstfail = (pos, tag, canon_no[tag], failed_line(out), rc)
                    print(f"{pid.upper()}-FIRSTFAIL pos={pos} canon-step={canon_no[tag]} tag={tag} rc={rc} line={firstfail[3]!r}")
                    break
            if firstfail is None:
                kind = "all-0"
                print(f"{pid.upper()}-RESULT all-0 applied={len(applied)}/21")
                if len(kept) < 2:
                    kept.append((pid, work, list(order)))
            else:
                kind = f"first-fail-canon{firstfail[2]}"
                print(f"{pid.upper()}-RESULT {kind} applied-before-fail={len(applied)} pos={firstfail[0]} tag={firstfail[1]} rc={firstfail[4]}")
                shutil.rmtree(pdir, ignore_errors=True)
            perm_results.append((pid, list(order), kind, firstfail))
        all0_perms = [pid for pid, _o, k, _f in perm_results if k == "all-0"]
        hist = collections.Counter(k for _p, _o, k, _f in perm_results if k != "all-0")
        print(f"PERM-CLASSIFY all-0={all0_perms} first-fail-histogram={dict(sorted(hist.items()))} total={NPERM}")
        for pid, order, kind, ff in perm_results:
            if ff is not None:
                print(f"FAIL-ROW {pid} kind={kind} pos={ff[0]} canon-step={ff[2]} tag={ff[1]} rc={ff[4]} line={ff[3]!r}")

        # --- Task 4: adjacent-pair observations (evidence only) ---
        pair_obs = collections.Counter()
        pair_failed_first = collections.Counter()
        for pid, order, kind, ff in perm_results:
            for a, b in zip(order, order[1:]):
                pair_obs[(a, b)] += 1
            if ff is not None:
                pos, tag = ff[0], ff[1]
                if pos >= 2:
                    pair_failed_first[(order[pos - 2], tag)] += 1
        never = [(pr, c) for pr, c in pair_obs.items() if pair_failed_first.get(pr, 0) == 0]
        always = [(pr, pair_obs[pr]) for pr in pair_failed_first if pair_failed_first[pr] == pair_obs[pr]]
        print(f"PAIR-STATS distinct-adjacent-observed={len(pair_obs)} never-failed-first={len(never)} "
              f"failed-first-pairs={len(pair_failed_first)} always-failed-first={len(always)}")
        for pr, c in sorted(pair_failed_first.items(), key=lambda kv: (-kv[1], kv[0]))[:12]:
            print(f"PAIR-FAILED-FIRST {pr[0]}->{pr[1]} count={c} obs={pair_obs[pr]}")
        for pr, c in sorted(never)[:6]:
            print(f"PAIR-NEVER-FAILED-FIRST {pr[0]}->{pr[1]} obs={c}")
        if always:
            for pr, c in sorted(always)[:6]:
                print(f"PAIR-ALWAYS-FAILED-FIRST {pr[0]}->{pr[1]} obs={c}")
        else:
            print("PAIR-ALWAYS-FAILED-FIRST none")
        print("PAIR-NOTE evidence-only observations from the 12 permutations above; no new canonical order claimed")

        # --- Task 5: reverse spot-check (2 all-0 perms, else baseline order) ---
        selected = list(kept[:2])
        if len(selected) < 2:
            need = 2 - len(selected)
            print(f"REVERSE-FILL baseline order added x{need} (all-0 perms kept={len(kept)})")
            for j in range(need):
                selected.append((f"baseline{j}", baseline_work, list(FORWARD_SEQ)))
        print(f"REVERSE-SELECT {[(s[0], 'baseline-order' if s[2] == FORWARD_SEQ else 'perm-order') for s in selected]}")
        seen_baseline = False
        for label, work, order in selected:
            if order == FORWARD_SEQ:
                if seen_baseline:
                    print(f"REV-SKIP {label} baseline order already reversed once in this run (tree already pristine)")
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
            if leftover == EMPTY_PIN:
                inf_path.unlink()
                print(f"REV-INF-RM {label} removed 0B leftover (lane8 guard: test -f && size==0)")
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
            pid0, _o0, kind0, ff0 = perm_results[0]
            if kind0 != "all-0":
                fails.append(f"SEED expectation-flip: asserted {pid0} {kind0} all-0 (actual first-fail {ff0})")
                print(f"SEED-FLIP asserted {pid0} all-0 -> FAIL required")
            else:
                fails.append(f"SEED expectation-flip: asserted LANE1-MATCH==7 (actual {lane1_match})")
                print("SEED-FLIP fallback asserted LANE1-MATCH==7 -> FAIL required")
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
        print(f"SCRATCH-CLEANED present={SCRATCH.exists()}")

    if SCRATCH.exists():
        fails.append("scratch still present after cleanup")
    bad = L.sources_intact(fails, "post-cleanup") if hasattr(L, "sources_intact") else []
    if not bad and not hasattr(L, "sources_intact"):
        for rel, want in SOURCE_PINS.items():
            if pin_of(L.src_path(rel)) != want:
                fails.append(f"source changed by harness: {rel}")
    for p in actual_files:
        if p.name in all_pins and pin_of(p) != all_pins[p.name]:
            fails.append(f"patches/ file changed by harness: {p.name}")
    elapsed = time.time() - t0
    print(f"WALL total={elapsed:.1f}s cap=300s")
    if elapsed > 300:
        fails.append(f"wall {elapsed:.1f}s > 300s")
    print("checks: manifest v3 every patches/ file vs lane6 ALL_PINS69/LANE1-8/REGEN-2/r12rev + NEW-SINCE-LANE6, "
          "baseline 21 rc0 + POST_SHA finals (MM/DSC headline), 12 seeded (0xB11) permutations stop-at-first-fail "
          "2s/step timeout no-force, adjacent-pair evidence observations, reverse spot-check with INF guard, "
          "seed-flip in --seed mode, sources+patches re-hash, scratch clean, wall<=300s")
    print(f"PERM-SUMMARY all0={[p for p, _o, k, _f in perm_results]}")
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
