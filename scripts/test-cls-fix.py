#!/usr/bin/env python3
"""GPU0 _CLS len-4 fix harness (stdlib; uses external `patch`+`iasl`).

Proposed patch only: patches/a71-dsl-cls-fix.patch changes GPU0 _CLS in
acpi/a71-perfect.dsl from Package(0x04){0x01,0x03,0x00,0x00} (line 714)
to Package(0x03){0x01,0x03,0x00} (acpi/GPU-AUDIT.md measured form).
Source a71-perfect.dsl is never modified; patch applied to TEMP copies
under tmp/phase-cls/harness (removed on exit).

Checks:
  1. _CLS inventory: exactly one Name(_CLS,...) definition in each of
     a71-perfect.dsl, a71.dsl, acpi/merged/a71-merged.dsl, and each is
     GPU0's (inside Device(GPU0) or Scope(\\_SB.GPU0)). Extra-gpu.dsl's
     Scope _CLS is the identical len-3 value (dedupe evidence).
  2. Patch applies cleanly (patch -p1), single-line change only.
  3. iasl on patched copy: 0 errors, warnings <= base, remark 2106 gone.
  4. scripts/check-acpi.py (v3): unpatched perfect = FAIL cls-format,
     exit 1, pass=28 fail=1 warn=14 (measured in harness); patched =
     PASS cls-format, exit 0, summary pass+1/fail-1/warn same; only
     (status,check) delta vs unpatched is cls-format FAIL->PASS
     (no v3 regressions in other sections); _CLS count unchanged (1).
  5. Combined (if patches/a71-dsl-gpu0-crs.patch present): apply CLS
     first, then GPU0-CRS; temp iasl 0 errors + checker cls PASS/exit 0.
     If absent, INFO pending (not a failure).
  6. Seed: revert patched len to 4 in temp copy -> FAIL cls-format, exit 1.
Exit 0 = PASS, 1 = FAIL. Log: logs/phase-cls-test.log.
"""
import re
import shutil
import subprocess
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORK = ROOT / "tmp" / "phase-cls" / "harness"
PERFECT = ROOT / "acpi" / "a71-perfect.dsl"
A71 = ROOT / "acpi" / "a71.dsl"
MERGED = ROOT / "acpi" / "merged" / "a71-merged.dsl"
EXTRA_GPU = ROOT / "acpi" / "extra-gpu.dsl"
PATCH_CLS = ROOT / "patches" / "a71-dsl-cls-fix.patch"
PATCH_AC = ROOT / "patches" / "a71-dsl-gpu0-crs.patch"
CHECKER = ROOT / "scripts" / "check-acpi.py"
OLD = "Name (_CLS, Package (0x04) { 0x01, 0x03, 0x00, 0x00 })"
NEW = "Name (_CLS, Package (0x03) { 0x01, 0x03, 0x00 })"

results = []


def emit(ok, label, detail=""):
    results.append(bool(ok))
    print(f"{'PASS' if ok else 'FAIL'} {label} {detail}".rstrip())


def info(text):
    print(f"INFO {text}")


def blank_comments(text):
    """Blank // comments (and /* */), preserving lengths/newlines."""
    def rep(m):
        return "".join("\n" if c == "\n" else " " for c in m.group(0))
    text = re.sub(r"/\*.*?\*/", rep, text, flags=re.S)
    out = []
    for line in text.splitlines():
        in_str, cut = False, len(line)
        i = 0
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


def brace_end(text, open_idx):
    depth = 0
    for j in range(open_idx, len(text)):
        if text[j] == "{":
            depth += 1
        elif text[j] == "}":
            depth -= 1
            if depth == 0:
                return j + 1
    return len(text)


def span_of(text, pattern):
    m = re.search(pattern, text)
    if not m:
        return None
    oi = text.find("{", m.end())
    return (m.start(), brace_end(text, oi)) if oi >= 0 else None


def cls_defs(text):
    clean = blank_comments(text)
    return [(m.start(), clean.count("\n", 0, m.start()) + 1)
            for m in re.finditer(r"Name\s*\(\s*_CLS\b", clean)]


def run(cmd, timeout=300):
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
    return r.returncode, (r.stdout or "") + (r.stderr or "")


def iasl_counts(out):
    m = re.search(r"(\d+) Errors?, (\d+) Warnings?, (\d+) Remarks?", out)
    if m:
        return tuple(int(x) for x in m.groups())
    return (len(re.findall(r"^Error", out, re.M)),
            len(re.findall(r"^Warning", out, re.M)),
            len(re.findall(r"^Remark", out, re.M)))


def apply_patches(base_text, patches, root_dir):
    """Copy base to <root>/acpi/a71-perfect.dsl; patch -p1 each in order.
    Returns (text_or_None, combined_output, rej_bool)."""
    dest_dir = root_dir / "acpi"
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / "a71-perfect.dsl"
    dest.write_text(base_text)
    out_all, ok = "", True
    for p in patches:
        rc, out = run(["patch", "-p1", "--batch", "-d", str(root_dir),
                       "-i", str(p.resolve())], timeout=120)
        out_all += out
        if rc != 0:
            ok = False
    rej = any(root_dir.rglob("*.rej")) or any(root_dir.rglob("*.orig"))
    if not ok or rej:
        return None, out_all, rej
    return dest.read_text(errors="replace"), out_all, rej


def run_checker(dsl):
    return run([sys.executable, str(CHECKER), str(dsl)])


def summary(out):
    m = re.search(r"^SUMMARY pass=(\d+) fail=(\d+) warn=(\d+)", out, re.M)
    return tuple(int(x) for x in m.groups()) if m else None


def verdict_counter(out):
    return Counter((m.group(1), m.group(2)) for m in
                   re.finditer(r"^(PASS|FAIL|WARN) (\S+)", out, re.M))


def main():
    for p in (PERFECT, A71, MERGED, EXTRA_GPU, PATCH_CLS, CHECKER):
        if not p.exists():
            emit(False, "input", f"missing {p}")
    if not all(results):
        print(f"SUMMARY pass={results.count(True)} fail={results.count(False)}")
        print("RESULT FAIL")
        return 1
    for tool in ("iasl", "patch"):
        if not shutil.which(tool):
            emit(False, "tool", f"{tool} not found")
    if not all(results):
        print("RESULT FAIL")
        return 1

    base_text = PERFECT.read_text(errors="replace")
    try:
        # --- 1. inventory: one _CLS definition per file, GPU0's only ---
        expect = {
            PERFECT: (OLD, 714),
            A71: (OLD, 410),
            MERGED: (NEW, 1738),
        }
        for path, (line_txt, line_no) in expect.items():
            text = path.read_text(errors="replace")
            defs = cls_defs(text)
            emit(len(defs) == 1, f"inv-{path.name}-one-def",
                 f"defs={len(defs)} raw__CLS_tokens={text.count('_CLS')}")
            if len(defs) != 1:
                continue
            off, ln = defs[0]
            line = text.splitlines()[ln - 1].strip()
            emit(ln == line_no and line == line_txt, f"inv-{path.name}-line-count",
                 f"line={ln} {line!r}")
            if path == MERGED:
                sp = span_of(blank_comments(text), r"Scope\s*\(\s*\\_SB\.GPU0\s*\)")
                emit(sp is not None and sp[0] <= off < sp[1],
                     "inv-merged-inside-scope-gpu0",
                     "Scope(\\_SB.GPU0) span contains the sole definition")
            else:
                sp = span_of(blank_comments(text), r"Device\s*\(\s*GPU0\s*\)")
                emit(sp is not None and sp[0] <= off < sp[1],
                     f"inv-{path.name}-inside-device-gpu0",
                     "Device(GPU0) span contains the sole definition")
        # extra-gpu dedupe evidence: identical len-3 Scope value.
        eg = EXTRA_GPU.read_text(errors="replace")
        eg_defs = cls_defs(eg)
        sp = span_of(blank_comments(eg), r"Scope\s*\(\s*\\_SB\.GPU0\s*\)")
        eg_line = eg.splitlines()[eg_defs[0][1] - 1].strip() if eg_defs else ""
        emit(len(eg_defs) == 1 and sp is not None and sp[0] <= eg_defs[0][0] < sp[1]
             and eg_line == NEW, "inv-extra-gpu-identical-len3-scope",
             f"extra-gpu.dsl:{eg_defs[0][1] if eg_defs else '?'} {eg_line!r}")

        # --- 2. patch shape + apply to temp copy ---
        patch_text = PATCH_CLS.read_text(errors="replace")
        minus = [l for l in patch_text.splitlines() if l.startswith("-") and not l.startswith("---")]
        plus = [l for l in patch_text.splitlines() if l.startswith("+") and not l.startswith("+++")]
        emit(len(minus) == 1 and len(plus) == 1 and minus[0][1:].strip() == OLD
             and plus[0][1:].strip() == NEW, "patch-single-line",
             f"minus={len(minus)} plus={len(plus)}")
        WORK.mkdir(parents=True, exist_ok=True)
        patched_text, pout, rej = apply_patches(base_text, [PATCH_CLS], WORK / "cls-root")
        emit(patched_text is not None and not rej, "patch-applies-clean",
             (pout.strip().splitlines() or ["?"])[-1])
        if patched_text is None:
            print(f"SUMMARY pass={results.count(True)} fail={results.count(False)}")
            print("RESULT FAIL")
            return 1
        emit(patched_text.replace(NEW, OLD) == base_text and patched_text.count(NEW) == 1,
             "patched-only-cls-line-differs", "revert-new==base byte-exact")
        emit(len(cls_defs(patched_text)) == len(cls_defs(base_text)) == 1,
             "cls-count-unchanged", f"base=1 patched={len(cls_defs(patched_text))}")
        patched_path = WORK / "patched.dsl"
        patched_path.write_text(patched_text)
        base_copy = WORK / "base.dsl"
        base_copy.write_text(base_text)

        # --- 3. iasl base vs patched ---
        iasl = shutil.which("iasl")
        _, o_base = run([iasl, "-p", str(WORK / "base"), str(base_copy)])
        rc_pat, o_pat = run([iasl, "-p", str(WORK / "patched"), str(patched_path)])
        e_b, w_b, r_b = iasl_counts(o_base)
        e_p, w_p, r_p = iasl_counts(o_pat)
        info(f"iasl base errors={e_b} warnings={w_b} remarks={r_b} "
             f"(2106={'2106' in o_base})")
        info(f"iasl patched errors={e_p} warnings={w_p} remarks={r_p} "
             f"(2106={'2106' in o_pat}) rc={rc_pat}")
        emit(e_p == 0 and rc_pat == 0, "iasl-patched-0-errors", f"errors={e_p}")
        emit(w_p <= w_b, "iasl-no-new-warnings", f"patched={w_p} base={w_b}")
        emit("2106" not in o_pat and "2106" in o_base, "iasl-remark-2106-gone",
             f"remarks {r_b}->{r_p}")

        # --- 4. validator v3: unpatched vs patched ---
        rc_b, out_b = run_checker(PERFECT)
        rc_p, out_p = run_checker(patched_path)
        s_b, s_p = summary(out_b), summary(out_p)
        info(f"checker unpatched exit={rc_b} summary={s_b}")
        info(f"checker patched   exit={rc_p} summary={s_p}")
        for tag, out in (("unpatched", out_b), ("patched", out_p)):
            m = re.search(r"^(?:PASS|FAIL) cls-format .*", out, re.M)
            info(f"cls-format {tag}: {m.group(0) if m else 'ABSENT'}")
        emit(rc_b == 1 and re.search(r"^FAIL cls-format _SB\.GPU0 .*elements=4", out_b, re.M)
             is not None, "base-cls-fail-exit1", "known defect #5 baseline")
        emit(s_b == (28, 1, 14), "base-summary-28-1-14", f"got={s_b}")
        emit(re.search(r"^PASS cls-format _SB\.GPU0 .*declared=0x03 elements=3 "
                       r"ints=True \{0x01, 0x03, 0x00\}", out_p, re.M) is not None,
             "patched-cls-pass", "_SB.GPU0 Package(0x03) 3 ints")
        emit(rc_p == 0, "patched-exit0", f"exit={rc_p} (was 1 solely on cls)")
        emit(s_p is not None and s_b is not None and s_p[0] == s_b[0] + 1
             and s_p[1] == s_b[1] - 1 and s_p[2] == s_b[2],
             "summary-pass-plus1-fail-minus1-warn-same", f"base={s_b} patched={s_p}")
        delta = verdict_counter(out_p) - verdict_counter(out_b)
        delta_rev = verdict_counter(out_b) - verdict_counter(out_p)
        emit(delta == Counter({("PASS", "cls-format"): 1})
             and delta_rev == Counter({("FAIL", "cls-format"): 1}),
             "no-other-verdict-changes", f"added={dict(delta)} removed={dict(delta_rev)}")
        emit(not re.search(r"^FAIL ", out_p, re.M), "patched-no-fail-lines",
             "zero FAIL lines in patched run")

        # --- 5. combined with AC GPU0-CRS patch (cls first) ---
        if PATCH_AC.exists():
            def hunks(p):
                return re.findall(r"^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@",
                                  p.read_text(errors="replace"), re.M)
            info(f"hunk ranges cls={hunks(PATCH_CLS)} gpu0crs={hunks(PATCH_AC)} "
                 "(cls changed line 714 only; AC inserts after MON0 close)")
            comb_text, cout, crej = apply_patches(
                base_text, [PATCH_CLS, PATCH_AC], WORK / "combined-root")
            emit(comb_text is not None and not crej, "combined-patches-apply-cls-first",
                 (cout.strip().splitlines() or ["?"])[-1])
            if comb_text is not None:
                comb_path = WORK / "combined-root" / "acpi" / "a71-perfect.dsl"
                rc_c, o_c = run([iasl, "-p", str(WORK / "combined"), str(comb_path)])
                e_c, w_c, r_c = iasl_counts(o_c)
                info(f"iasl combined errors={e_c} warnings={w_c} remarks={r_c} rc={rc_c}")
                emit(e_c == 0 and rc_c == 0, "combined-iasl-0-errors", f"errors={e_c}")
                rc_cv, out_cv = run_checker(comb_path)
                s_cv = summary(out_cv)
                info(f"checker combined exit={rc_cv} summary={s_cv}")
                emit(re.search(r"^PASS cls-format _SB\.GPU0 .*elements=3", out_cv, re.M)
                     is not None, "combined-cls-pass", "_CLS still len-3 PASS")
                emit(rc_cv == 0, "combined-exit0", f"exit={rc_cv}")
                emit(NEW in comb_text and "Method (_CRS" in comb_text
                     and len(cls_defs(comb_text)) == 1,
                     "combined-cls-and-crs-present", "_DOD/_CRS from AC kept, _CLS once")
        else:
            info("combined PENDING: patches/a71-dsl-gpu0-crs.patch absent at run time")

        # --- 6. seed: revert len to 4 -> FAIL exit 1 ---
        emit(patched_text.count(NEW) == 1, "seed-precondition-one-new", "")
        seed_path = WORK / "seed-len4.dsl"
        seed_path.write_text(patched_text.replace(NEW, OLD))
        rc_s, out_s = run_checker(seed_path)
        info(f"checker seed-len4 exit={rc_s} summary={summary(out_s)}")
        emit(re.search(r"^FAIL cls-format _SB\.GPU0 .*elements=4", out_s, re.M) is not None,
             "seed-cls-fail", "len-4 reverted copy detected")
        emit(rc_s == 1, "seed-exit1", f"exit={rc_s}")
    finally:
        shutil.rmtree(WORK, ignore_errors=True)
        try:
            (ROOT / "tmp" / "phase-cls").rmdir()
        except OSError:
            pass

    print(f"SUMMARY pass={results.count(True)} fail={results.count(False)}")
    bad = not all(results)
    print("RESULT " + ("FAIL" if bad else "PASS"))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
