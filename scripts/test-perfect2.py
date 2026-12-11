#!/usr/bin/env python3
"""perfect2 consolidation harness (stdlib; external patch/iasl/checker).

Candidate: acpi/perfect2/a71-perfect2.dsl = acpi/a71-perfect.dsl with
patches/a71-dsl-cls-fix.patch then patches/a71-dsl-gpu0-crs.patch applied
(source perfect never edited; reconstruction in tmp/phase-perfect2/harness).
If the CLS patch is absent at run time, NEGATIVE mode: perfect2 must equal
perfect+gpu0-crs only and the validator must still FAIL cls-format.

Checks: both patch orders apply clean and byte-match perfect2; combined
diff vs perfect = exactly the patches (-1/+26); iasl 0 errors, warnings
reported (<= base); check-acpi.py v3 on perfect2 exit 0, cls-format PASS,
no FAIL irq-trigger; GPU0/_CLS-len3/MMU1 each once; _CRS MDSS window +
0x73 and SEC07150 exact strings present; seed (len4 revert) FAILs cls.
Exit 0=PASS, 1=FAIL. Log: logs/phase-perfect2-harness.log.
"""
import difflib
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORK = ROOT / "tmp" / "phase-perfect2" / "harness"
PERFECT = ROOT / "acpi" / "a71-perfect.dsl"
PERFECT2 = ROOT / "acpi" / "perfect2" / "a71-perfect2.dsl"
PATCH_CLS = ROOT / "patches" / "a71-dsl-cls-fix.patch"
PATCH_CRS = ROOT / "patches" / "a71-dsl-gpu0-crs.patch"
CHECKER = ROOT / "scripts" / "check-acpi.py"
OLD = "Name (_CLS, Package (0x04) { 0x01, 0x03, 0x00, 0x00 })"
NEW = "Name (_CLS, Package (0x03) { 0x01, 0x03, 0x00 })"
CRS_MEM = "Memory32Fixed (ReadWrite, 0x0AE00000, 0x00151000)"
CRS_IRQ = "Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 0x73 }"
results = []


def emit(ok, label, detail=""):
    results.append(bool(ok))
    print(f"{'PASS' if ok else 'FAIL'} {label} {detail}".rstrip())


def info(text):
    print(f"INFO {text}")


def blank_comments(text):
    def rep(m):
        return "".join("\n" if c == "\n" else " " for c in m.group(0))
    text = re.sub(r"/\*.*?\*/", rep, text, flags=re.S)
    out = []
    for line in text.splitlines():
        in_str, cut, i = False, len(line), 0
        while i < len(line) - 1:
            c = line[i]
            if c == '"':
                in_str = not in_str
            elif not in_str and line[i:i + 2] == "//":
                cut = i
                break
            i += 1
        out.append(line[:cut] + " " * (len(line) - cut))
    return "\n".join(out) + ("\n" if text.endswith("\n") else "")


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


def apply_order(base_text, patches, root_dir):
    dest_dir = root_dir / "acpi"
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / "a71-perfect.dsl"
    dest.write_text(base_text)
    out_all, ok = "", True
    for p in patches:
        rc, out = run(["patch", "-p1", "--batch", "-d", str(root_dir),
                       "-i", str(p.resolve())], timeout=120)
        out_all += f"rc={rc} patch={p.name}\n{out}"
        ok = ok and rc == 0
    rej = bool(list(root_dir.rglob("*.rej")) or list(root_dir.rglob("*.orig")))
    return (dest.read_text(errors="replace") if ok and not rej else None), out_all, rej


def main():
    full = PATCH_CLS.exists()
    info(f"mode={'FULL cls+crs' if full else 'NEGATIVE crs-only (cls patch absent)'}")
    for p in (PERFECT, PERFECT2, PATCH_CRS, CHECKER):
        if not p.exists():
            emit(False, "input", f"missing {p}")
    if not all(results) or not all(shutil.which(t) for t in ("iasl", "patch")):
        print(f"SUMMARY pass={results.count(True)} fail={results.count(False)}")
        print("RESULT FAIL")
        return 1

    base_text = PERFECT.read_text(errors="replace")
    p2_text = PERFECT2.read_text(errors="replace")
    clean = blank_comments(p2_text)
    emit(base_text.count(OLD) == 1, "source-perfect-still-len4", "base untouched")
    emit(p2_text.count(NEW) == (1 if full else 0) and p2_text.count(OLD) == (0 if full else 1),
         "perfect2-cls-form", "len3 in FULL, len4 kept in NEGATIVE")

    # Reconstruct perfect2 from perfect by patching, both orders.
    WORK.mkdir(parents=True, exist_ok=True)
    orders = ([PATCH_CLS, PATCH_CRS], [PATCH_CRS, PATCH_CLS]) if full else \
        (([PATCH_CRS],),)
    texts = []
    for idx, order in enumerate(orders):
        got, out, rej = apply_order(base_text, list(order), WORK / f"order{idx}")
        info(f"order{idx} patches={[p.name for p in order]} rej={rej}\n{out.rstrip()}")
        emit(got is not None and not rej, f"patch-order{idx}-clean", "rc=0 both, no .rej/.orig")
        emit(got == p2_text, f"patch-order{idx}-byte-match-perfect2", "reconstructed==candidate")
        texts.append(got)
    emit(len(texts) < 2 or texts[0] == texts[1], "orders-identical", "")

    # Combined diff vs perfect = exactly the patches' changes.
    diff = list(difflib.unified_diff(base_text.splitlines(), p2_text.splitlines(),
                                     lineterm=""))
    added = [l[1:] for l in diff if l.startswith("+") and not l.startswith("+++")]
    removed = [l[1:] for l in diff if l.startswith("-") and not l.startswith("---")]
    exp_add = 26 if full else 25
    exp_rem = 1 if full else 0
    info(f"diff-vs-perfect added={len(added)} removed={len(removed)} exp_add={exp_add} exp_rem={exp_rem}")
    emit(len(added) == exp_add and len(removed) == exp_rem, "diff-stat-exact", "")
    emit(all(l in p2_text for l in added)
         and (not full or [l.strip() for l in removed] == [OLD]),
         "diff-only-patch-lines", "no surprise lines")

    # Structure / exact strings on perfect2.
    for name, pat, cnt in (
            ("gpu0-once", r"Device\s*\(\s*GPU0\s*\)", 1),
            ("mmu1-once", r"Device\s*\(\s*MMU1\s*\)", 1),
            ("cls-def-once", r"Name\s*\(\s*_CLS\b", 1),
            ("dod-once", r"Name\s*\(\s*_DOD\b", 1)):
        emit(len(re.findall(pat, clean)) == cnt, name, f"count={len(re.findall(pat, clean))}")
    emit(p2_text.count(CRS_MEM) == 1, "crs-mdss-window-exact", CRS_MEM)
    emit(p2_text.count(CRS_IRQ) == 1, "crs-irq115-exact-LevelActiveHigh", CRS_IRQ)
    emit(p2_text.count('Name (PSUB, "SEC07150")') == 1, "sec07150-present", 'Name (PSUB, "SEC07150")')

    # iasl: perfect2 vs base.
    iasl = shutil.which("iasl")
    p2_path = WORK / "perfect2.dsl"
    p2_path.write_text(p2_text)
    base_path = WORK / "perfect.dsl"
    base_path.write_text(base_text)
    _, o_base = run([iasl, "-p", str(WORK / "base"), str(base_path)])
    rc2, o2 = run([iasl, "-p", str(WORK / "p2"), str(p2_path)])
    eb, wb, rb = iasl_counts(o_base)
    e2, w2, r2 = iasl_counts(o2)
    info(f"iasl perfect errors={eb} warnings={wb} remarks={rb}; "
         f"perfect2 errors={e2} warnings={w2} remarks={r2} rc={rc2} (2106 perfect2={'2106' in o2})")
    emit(e2 == 0 and rc2 == 0, "iasl-perfect2-0-errors", f"errors={e2} warnings={w2} remarks={r2}")
    emit(w2 <= wb, "iasl-warnings-not-increased", f"perfect2={w2} base={wb}")

    # Validator v3: perfect (before) vs perfect2 (after).
    rc_b, out_b = run([sys.executable, str(CHECKER), str(PERFECT)])
    rc_p, out_p = run([sys.executable, str(CHECKER), str(PERFECT2)])
    info(f"checker perfect exit={rc_b} summary={summary(out_b)}")
    info(f"checker perfect2 exit={rc_p} summary={summary(out_p)}")
    for tag, out in (("perfect", out_b), ("perfect2", out_p)):
        m = re.search(r"^(?:PASS|FAIL) cls-format .*", out, re.M)
        info(f"cls-format {tag}: {m.group(0) if m else 'ABSENT'}")
        g = re.search(r"^(?:PASS|FAIL|WARN) irq-trigger _SB\.GPU0.*", out, re.M)
        info(f"irq-trigger GPU0 {tag}: {g.group(0) if g else 'ABSENT'}")
    emit(rc_b == 1 and re.search(r"^FAIL cls-format _SB\.GPU0 .*elements=4", out_b, re.M),
         "before-perfect-exit1-cls-FAIL", "")
    emit(not re.search(r"^FAIL irq-trigger", out_p, re.M), "perfect2-irq-trigger-no-FAIL", "")
    if full:
        emit(rc_p == 0, "after-perfect2-exit0", f"exit={rc_p}")
        emit(re.search(r"^PASS cls-format _SB\.GPU0 .*declared=0x03 elements=3", out_p, re.M),
             "after-cls-PASS", "")
    else:
        emit(rc_p == 1 and re.search(r"^FAIL cls-format _SB\.GPU0 .*elements=4", out_p, re.M),
             "negative-perfect2-still-cls-FAIL-exit1", "")
    shutil.rmtree(WORK, ignore_errors=True)

    # Seed: len4 revert in tmp copy must FAIL cls-format (FULL mode).
    if full:
        seed = WORK.parent / "seed-len4.dsl"
        WORK.mkdir(parents=True, exist_ok=True)
        emit(p2_text.count(NEW) == 1, "seed-precondition-one-new", "")
        seed.write_text(p2_text.replace(NEW, OLD))
        rc_s, out_s = run([sys.executable, str(CHECKER), str(seed)])
        info(f"checker seed exit={rc_s} summary={summary(out_s)}")
        emit(re.search(r"^FAIL cls-format _SB\.GPU0 .*elements=4", out_s, re.M) is not None,
             "seed-cls-FAIL", "len4 revert detected")
        emit(rc_s == 1, "seed-exit1", f"exit={rc_s}")
        seed.unlink(missing_ok=True)
        shutil.rmtree(WORK, ignore_errors=True)
        try:
            WORK.parent.rmdir()
        except OSError:
            pass

    print(f"SUMMARY pass={results.count(True)} fail={results.count(False)}")
    bad = not all(results)
    print("RESULT " + ("FAIL" if bad else "PASS"))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
