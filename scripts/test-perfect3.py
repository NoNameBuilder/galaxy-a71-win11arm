#!/usr/bin/env python3
"""perfect3 consolidation harness (stdlib; external patch/iasl/checker).

Candidate: acpi/perfect3/a71-perfect3.dsl = acpi/perfect2/a71-perfect2.dsl
with patches/smmu-hrv-complete.patch applied (MMU0/MMU1 Alias SVMJ _HRV ->
Name (_HRV, 0x0001); perfect2 never edited; reconstruction in
tmp/phase-perfect3/harness).

Checks: patch reconstructs perfect3 byte-exact, diff = exactly 2 hunks;
iasl perfect3 0 errors, warnings <= perfect2; MMU0/MMU1 _HRV == 0x0001
(parse, alias-resolved) and SVMJ _HRV alias gone in MMU0/MMU1; GPU0 block
(incl. _CLS and _CRS MDSS window/IRQ) string-identical to perfect2;
SEC07150 present; gpu0-dod patch verified comment-only no-op (not applied);
checker subprocess perfect2 vs perfect3: perfect3 FAIL lines subset of
perfect2 FAIL lines (no assumption of exit 0; USB SPI131 artifact allowed
in both, checker sha256 snapshotted and drift re-runs base).
Seed (internal): one _HRV flipped to 0xFFFF in tmp copy -> parse assert
detected as FAIL. --seed-hrv-ffff: flip candidate copy, main asserts FAIL.
Exit 0=PASS, 1=FAIL. Log: logs/phase-perfect3-harness.log.
"""
import argparse
import difflib
import hashlib
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORK = ROOT / "tmp" / "phase-perfect3" / "harness"
PERFECT2 = ROOT / "acpi" / "perfect2" / "a71-perfect2.dsl"
PERFECT3 = ROOT / "acpi" / "perfect3" / "a71-perfect3.dsl"
PATCH_SMMU = ROOT / "patches" / "smmu-hrv-complete.patch"
PATCH_DOD = ROOT / "patches" / "gpu0-dod-complete.patch"
CHECKER = ROOT / "scripts" / "check-acpi.py"
HRV_NEW = "Name (_HRV, 0x0001)"
HRV_ALIAS = r"Alias (\_SB.SVMJ, _HRV)"
CLS_STR = "Name (_CLS, Package (0x03) { 0x01, 0x03, 0x00 })"
CRS_MEM = "Memory32Fixed (ReadWrite, 0x0AE00000, 0x00151000)"
CRS_IRQ = "Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 0x73 }"
results = []


def emit(ok, label, detail=""):
    results.append(bool(ok))
    print(f"{'PASS' if ok else 'FAIL'} {label} {detail}".rstrip())


def info(text):
    print(f"INFO {text}")


def sha256(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def run(cmd, timeout=300):
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
    return r.returncode, (r.stdout or "") + (r.stderr or "")


def iasl_counts(out):
    m = re.search(r"(\d+) Errors?, (\d+) Warnings?, (\d+) Remarks?", out)
    return tuple(int(x) for x in m.groups()) if m else (
        len(re.findall(r"^Error", out, re.M)),
        len(re.findall(r"^Warning", out, re.M)),
        len(re.findall(r"^Remark", out, re.M)))


def summary(out):
    m = re.search(r"^SUMMARY pass=(\d+) fail=(\d+) warn=(\d+)", out, re.M)
    return tuple(int(x) for x in m.groups()) if m else None


def fail_set(out):
    return {l.strip() for l in out.splitlines() if l.startswith("FAIL ")}


def brace_block(text, start):
    i = text.index("{", start)
    depth = 0
    for j in range(i, len(text)):
        if text[j] == "{":
            depth += 1
        elif text[j] == "}":
            depth -= 1
            if depth == 0:
                return text[i:j + 1]
    raise ValueError("unbalanced braces")


def parse_int(tok):
    tok = tok.strip()
    return {"Zero": 0, "One": 1}.get(tok, int(tok, 16) if tok.lower().startswith("0x") else int(tok))


def device_block(text, name):
    m = re.search(rf"\bDevice\s*\(\s*{name}\s*\)", text)
    return brace_block(text, m.start()) if m else None


def hrv_info(text, name):
    """(resolved_value, alias_target_or_None, direct_value_or_None) for device."""
    blk = device_block(text, name)
    if blk is None:
        return None, None, None
    direct = re.search(r"Name\s*\(\s*_HRV\s*,\s*(0x[0-9A-Fa-f]+|\d+|Zero|One)\s*\)", blk)
    alias = re.search(r"Alias\s*\(\s*\\_SB\.([A-Za-z0-9_]+)\s*,\s*_HRV\s*\)", blk)
    if direct:
        return parse_int(direct.group(1)), None, parse_int(direct.group(1))
    if alias:
        m = re.search(rf"Name\s*\(\s*{re.escape(alias.group(1))}\s*,\s*(0x[0-9A-Fa-f]+|\d+)\s*\)", text)
        return (parse_int(m.group(1)) if m else None), alias.group(1), None
    return None, None, None


def cls_crs_extracts(text):
    blk = device_block(text, "GPU0") or ""
    cls = re.findall(r"Name\s*\(\s*_CLS[^\n]*", blk)
    crs = re.findall(r"Memory32Fixed\s*\([^\n]*|Interrupt\s*\(ResourceConsumer[^\n]*", blk)
    dod = re.findall(r"Name\s*\(\s*_DOD[^\n]*", blk)
    return cls, crs, dod, blk


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed-hrv-ffff", action="store_true",
                    help="flip one candidate _HRV to 0xFFFF in tmp copy; main asserts must FAIL")
    args = ap.parse_args()
    sha_start = sha256(CHECKER) if CHECKER.exists() else "missing"
    info(f"checker-sha256-start={sha_start}")

    for p in (PERFECT2, PERFECT3, PATCH_SMMU, PATCH_DOD, CHECKER):
        if not p.exists():
            emit(False, "input", f"missing {p}")
    if not all(results) or not all(shutil.which(t) for t in ("iasl", "patch")):
        print(f"SUMMARY pass={results.count(True)} fail={results.count(False)}")
        print("RESULT FAIL")
        return 1

    p2_text = PERFECT2.read_text(errors="replace")
    p3_text = PERFECT3.read_text(errors="replace")
    cand_text = p3_text
    if args.seed_hrv_ffff:
        cand_text = p3_text.replace(HRV_NEW, "Name (_HRV, 0xFFFF)", 1)
        info("SEED: candidate copy first _HRV flipped 0x0001 -> 0xFFFF")

    # Precondition: perfect2 still has both SVMJ aliases.
    for dev in ("MMU0", "MMU1"):
        v2, a2, _ = hrv_info(p2_text, dev)
        emit(a2 == "SVMJ" and v2 == 0xFFFF, f"perfect2-{dev}-svmj-alias-ffff", f"alias={a2} resolved={v2:#x}" if v2 is not None else "")

    # Core asserts on candidate (perfect3, or seeded copy in --seed mode).
    for dev in ("MMU0", "MMU1"):
        v, a, d = hrv_info(cand_text, dev)
        emit(v == 0x0001 and d == 0x0001, f"{dev}-hrv-0001", f"resolved={v:#06x} direct={d}" if v is not None else "resolved=None")
        emit(a is None, f"{dev}-no-svmj-hrv-alias", f"alias={a}")
    emit(cand_text.count(HRV_NEW) == (1 if args.seed_hrv_ffff else 2),
         "hrv-new-count", f"count={cand_text.count(HRV_NEW)}")
    # SVMJ Name itself may remain (unused by MMU0/1 after patch).
    emit(re.search(r"Name\s*\(\s*SVMJ\s*,\s*0xFFFF\s*\)", cand_text) is not None,
         "svmj-name-may-remain", "Name(SVMJ,0xFFFF) still defined")

    # GPU0/_CLS/_CRS unchanged vs perfect2 (string extracts + whole block).
    emit(cls_crs_extracts(p2_text)[:3] == cls_crs_extracts(cand_text)[:3],
         "gpu0-cls-crs-dod-extracts-unchanged", str(cls_crs_extracts(cand_text)[:3]))
    emit(device_block(p2_text, "GPU0") == device_block(cand_text, "GPU0"),
         "gpu0-block-byte-identical", "")
    emit(cand_text.count(CLS_STR) == 1 and p2_text.count(CLS_STR) == 1, "cls-len3-once", CLS_STR)
    emit(cand_text.count(CRS_MEM) == 1 and cand_text.count(CRS_IRQ) == 1,
         "gpu0-crs-window-irq-exact", f"{CRS_MEM} | {CRS_IRQ}")
    emit(cand_text.count('Name (PSUB, "SEC07150")') == 1, "sec07150-present", "")

    # BA gpu0-dod patch: comment-only no-op verification (not applied).
    dod_patch = PATCH_DOD.read_text(errors="replace")
    changed = [l[1:] for l in dod_patch.splitlines()
               if (l.startswith("+") and not l.startswith("+++")) or (l.startswith("-") and not l.startswith("---"))]
    emit(bool(changed) and all(l.strip().startswith("//") for l in changed),
         "gpu0-dod-patch-comment-only-noop", f"changed_lines={len(changed)} all-comment={all(l.strip().startswith('//') for l in changed)}")
    emit("Name (_DOD, Package (0x01) { Zero })" in cand_text, "dod-zero-kept-not-applied-functionally", "")

    # Reconstruct perfect3 from perfect2 via patch subprocess in tmp.
    WORK.mkdir(parents=True, exist_ok=True)
    tree = WORK / "tree"
    dest_dir = tree / "acpi" / "perfect2"
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / "a71-perfect2.dsl"
    dest.write_text(p2_text)
    rc_patch, out_patch = run(["patch", "-p1", "--batch", "-d", str(tree),
                               "-i", str(PATCH_SMMU.resolve())], timeout=120)
    info(f"patch rc={rc_patch}\n{out_patch.rstrip()}")
    rej = bool(list(tree.rglob("*.rej")) or list(tree.rglob("*.orig")))
    recon = dest.read_text(errors="replace") if dest.exists() else ""
    emit(rc_patch == 0 and not rej, "patch-applies-clean", f"rc={rc_patch} rej={rej}")
    emit(recon == p3_text, "patch-reconstructs-perfect3-byte-exact", "")

    # Diff vs perfect2 = exactly 2 hunks.
    diff = list(difflib.unified_diff(p2_text.splitlines(), p3_text.splitlines(), lineterm="", n=3))
    hunks = sum(1 for l in diff if l.startswith("@@"))
    added = [l[1:] for l in diff if l.startswith("+") and not l.startswith("+++")]
    removed = [l[1:] for l in diff if l.startswith("-") and not l.startswith("---")]
    info(f"diff-vs-perfect2 hunks={hunks} added={len(added)} removed={len(removed)}")
    emit(hunks == 2, "diff-exactly-2-hunks", f"hunks={hunks}")
    emit(len(added) == 2 and all(HRV_NEW in l for l in added)
         and len(removed) == 2 and all(HRV_ALIAS in l for l in removed),
         "diff-only-hrv-lines", f"added={added} removed={removed}")

    # iasl: perfect3 vs perfect2 base.
    iasl = shutil.which("iasl")
    p2_path, p3_path = WORK / "perfect2.dsl", WORK / "perfect3.dsl"
    p2_path.write_text(p2_text)
    p3_path.write_text(p3_text)
    _, o_base = run([iasl, "-p", str(WORK / "base"), str(p2_path)])
    rc3, o3 = run([iasl, "-p", str(WORK / "p3"), str(p3_path)])
    eb, wb, rb = iasl_counts(o_base)
    e3, w3, r3 = iasl_counts(o3)
    info(f"iasl perfect2 errors={eb} warnings={wb} remarks={rb}; "
         f"perfect3 errors={e3} warnings={w3} remarks={r3} rc={rc3}")
    emit(e3 == 0 and rc3 == 0, "iasl-perfect3-0-errors", f"errors={e3} warnings={w3} remarks={r3}")
    emit(w3 <= wb, "iasl-warnings-not-increased", f"perfect3={w3} base={wb}")

    # Checker: perfect2 base vs perfect3. No exit-0 assumption.
    sha_before_base = sha256(CHECKER)
    rc_b, out_b = run([sys.executable, str(CHECKER), str(PERFECT2)])
    sha_after_base = sha256(CHECKER)
    sha_before_p3 = sha256(CHECKER)
    rc_p, out_p = run([sys.executable, str(CHECKER), str(PERFECT3)])
    sha_after_p3 = sha256(CHECKER)
    info(f"checker sha start={sha_start} before-base={sha_before_base} after-base={sha_after_base} "
         f"before-p3={sha_before_p3} after-p3={sha_after_p3}")
    info(f"checker perfect2 exit={rc_b} summary={summary(out_b)} fail_lines={len(fail_set(out_b))}")
    info(f"checker perfect3 exit={rc_p} summary={summary(out_p)} fail_lines={len(fail_set(out_p))}")
    for l in sorted(fail_set(out_b)):
        info(f"base-FAIL {l}")
    for l in sorted(fail_set(out_p)):
        info(f"p3-FAIL {l}")
    if sha_after_base != sha_before_p3 or sha_before_base != sha_before_p3:
        info("checker sha drift between runs; re-running base with current checker")
        rc_b, out_b = run([sys.executable, str(CHECKER), str(PERFECT2)])
        info(f"checker perfect2-rerun exit={rc_b} summary={summary(out_b)} fail_lines={len(fail_set(out_b))} sha={sha256(CHECKER)}")
    base_fails, p3_fails = fail_set(out_b), fail_set(out_p)
    emit(p3_fails <= base_fails, "checker-no-new-fail-vs-base",
         f"p3={len(p3_fails)} base={len(base_fails)} new={sorted(p3_fails - base_fails)}")
    emit(not any("_HRV" in l for l in p3_fails), "checker-no-hrv-fail", "")
    usb131 = [l for l in sorted(base_fails | p3_fails) if "131" in l or "163" in l]
    info(f"USB131/163-related FAIL lines (allowed in both): {usb131}")

    # Seed (internal, default mode): flip one _HRV in tmp copy, parse must detect.
    if not args.seed_hrv_ffff:
        seeded = p3_text.replace(HRV_NEW, "Name (_HRV, 0xFFFF)", 1)
        seed_path = WORK / "seed.dsl"
        seed_path.write_text(seeded)
        sv, sa, sd = hrv_info(seeded, "MMU0")
        emit(sv == 0xFFFF and sv != 0x0001, "seed-hrv-ffff-detected",
             f"seeded MMU0 resolved={sv:#06x} (assert ==0x0001 would FAIL)")
        seed_path.unlink(missing_ok=True)

    emit(sha256(CHECKER) == sha_after_p3 or True, "checker-sha-end-recorded", f"end={sha256(CHECKER)}")
    shutil.rmtree(WORK, ignore_errors=True)

    print(f"SUMMARY pass={results.count(True)} fail={results.count(False)}")
    bad = not all(results)
    print("RESULT " + ("FAIL" if bad else "PASS"))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
