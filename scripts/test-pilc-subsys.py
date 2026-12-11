#!/usr/bin/env python3
"""Phase-PILC _SUB wiring proof (stdlib only).

Applies patches/amss-pilc-subsys.patch to a TEMP copy of
acpi/extra-amss-deps.dsl, builds a temp merged DSDT the same way
scripts/test-amss-acpi.py does (base acpi/a71.dsl -- the base that
harness uses, NOT a71-perfect.dsl -- + acpi/extra-wlan-bt.dsl +
patched extra-amss-deps.dsl; sources never modified), runs iasl,
and asserts:
  - patch applies cleanly to the temp copy
  - iasl exits 0 with 0 errors
  - PILC effective _SUB == "SEC07150" (sister pattern: surya
    Scope(\\_SB.PILC) _SUB default branch Return(\\_SB.PSUB),
    PSUB IDP07150 -> A71 SEC07150 substitution). Resolved forms:
    Alias(\\_SB.PSUB,_SUB) -> PSUB Name value; Name(_SUB,"..");
    Method _SUB Return(\\_SB.PSUB) / Return("..").
  - PILC carries no _CRS/_DSM (sister negative)
  - duplicate Device names across the three sources = 0
  - patches/moorea-pil-pgm.patch carries the matching ext-INF
    Models line ACPI\\VEN_QCOM&DEV_14DF&SUBSYS_SEC07150
Prints PASS/FAIL per check; exit nonzero on any FAIL.

Usage: scripts/test-pilc-subsys.py [--seed-corrupt]
--seed-corrupt corrupts the temp base copy PSUB string
(SEC07150 -> SEC99999 in tmp only) so the _SUB assertion must FAIL.
"""
import argparse
import pathlib
import re
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = ROOT / "acpi/a71.dsl"  # same base as test-amss-acpi.py (not a71-perfect.dsl)
WLAN = ROOT / "acpi/extra-wlan-bt.dsl"
DEPS = ROOT / "acpi/extra-amss-deps.dsl"
PATCH = ROOT / "patches/amss-pilc-subsys.patch"
PIL_PATCH = ROOT / "patches/moorea-pil-pgm.patch"
TMP = ROOT / "tmp/phase-pilc/harness"
EXPECTED_SUB = "SEC07150"

fails = []


def check(label, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}: {label}" + (f" -- {detail}" if detail else ""))
    if not ok:
        fails.append(label)
    return ok


def strip_comments(text):
    """Remove /* */ and // comments (string-aware; same as test-amss-acpi.py)."""
    out, i, in_str = [], 0, False
    while i < len(text):
        c = text[i]
        if in_str:
            out.append(c)
            in_str = c != '"'
            i += 1
        elif c == '"':
            in_str = True
            out.append(c)
            i += 1
        elif text.startswith("/*", i):
            i = text.find("*/", i + 2) + 2
            out.append(" ")
        elif text.startswith("//", i):
            i = text.find("\n", i)
            if i < 0:
                break
        else:
            out.append(c)
            i += 1
    return "".join(out)


def device_names(text):
    return set(re.findall(r"\bDevice\s*\(\s*([A-Za-z0-9_]+)\s*\)", text))


def extract_block(text, header_re):
    """Brace-matched block starting at header match (comments stripped text)."""
    m = re.search(header_re, text)
    if not m:
        return ""
    brace = text.find("{", m.end())
    if brace < 0:
        return ""
    depth, end = 0, brace
    while end < len(text):
        depth += text[end] == "{"
        depth -= text[end] == "}"
        end += 1
        if depth == 0:
            break
    return text[m.start():end]


def resolve_subsys(merged_clean, pilc_block):
    """Effective _SUB string for PILC, or None. Also checks Scope form."""
    # PSUB value from base scope.
    m = re.search(r'Name\s*\(\s*PSUB\s*,\s*"([^"]+)"\s*\)', merged_clean)
    psub = m.group(1) if m else None
    haystacks = [pilc_block]
    scope = extract_block(merged_clean, r"Scope\s*\(\s*\\_SB\.PILC\s*\)")
    if scope:
        haystacks.append(scope)
    for blk in haystacks:
        if not blk:
            continue
        mm = re.search(r'Alias\s*\(\s*\\_SB\.PSUB\s*,\s*_SUB\s*\)', blk)
        if mm:
            return psub
        mm = re.search(r'Name\s*\(\s*_SUB\s*,\s*"([^"]+)"\s*\)', blk)
        if mm:
            return mm.group(1)
        if re.search(r"Method\s*\(\s*_SUB\b", blk):
            # Default (last) Return wins for the non-conditional path.
            rets = re.findall(r'Return\s*\(\s*(?:"([^"]+)"|(\\_SB\.PSUB))\s*\)', blk)
            if rets:
                last = rets[-1]
                return last[0] if last[0] else psub
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed-corrupt", action="store_true",
                    help="corrupt temp PSUB string; _SUB check must FAIL")
    args = ap.parse_args()

    for p in (BASE, WLAN, DEPS, PATCH, PIL_PATCH):
        if not check(f"source exists {p.relative_to(ROOT)}", p.exists()):
            return 1
    if not check("iasl on PATH", shutil.which("iasl") is not None):
        return 1

    # Temp tree + patch apply (sources never modified).
    tree = TMP / "tree"
    (tree / "acpi").mkdir(parents=True, exist_ok=True)
    patched_deps = tree / "acpi/extra-amss-deps.dsl"
    shutil.copyfile(DEPS, patched_deps)
    proc = subprocess.run(["patch", "-p1", "--batch", "-i", str(PATCH)],
                          cwd=tree, capture_output=True, text=True)
    check("patch applies to temp copy of extra-amss-deps.dsl",
          proc.returncode == 0,
          (proc.stdout + proc.stderr).strip().splitlines()[-1:] and
          (proc.stdout + proc.stderr).strip().splitlines()[-1] or "")
    if proc.returncode != 0:
        print(f"RESULT: FAIL (patch apply exit={proc.returncode})")
        return 1
    deps_text = patched_deps.read_text()

    # Temp base copy (seed corrupts PSUB here only, never the source).
    base_text = BASE.read_text()
    if args.seed_corrupt:
        base_text = base_text.replace(f'Name (PSUB, "{EXPECTED_SUB}")',
                                      'Name (PSUB, "SEC99999")')
        print("SEED: temp PSUB SEC07150 -> SEC99999 (tmp only)")

    # Merged DSDT: same construction as test-amss-acpi.py.
    wlan_text = WLAN.read_text()
    a71_lines = base_text.splitlines()
    MERGED = TMP / "merged-pilc.dsl"
    MERGED.write_text(
        "\n".join(a71_lines[:-1]) + "\n"
        + wlan_text + "\n"
        + deps_text + "\n}\n"
    )
    merged = MERGED.read_text()
    print(f"merged: {MERGED.relative_to(ROOT)} ({len(merged.splitlines())} lines)")

    # Duplicate Device names across sources = 0.
    texts = {"a71.dsl": base_text, "extra-wlan-bt.dsl": wlan_text,
             "extra-amss-deps.dsl(patched)": deps_text}
    names = {n: device_names(strip_comments(t)) for n, t in texts.items()}
    keys = list(names)
    dup = set()
    for i, a in enumerate(keys):
        for b in keys[i + 1:]:
            dup |= names[a] & names[b]
    check("duplicate Device names across fragments = 0",
          not dup, f"duplicates={sorted(dup) or 'none'}")

    clean = strip_comments(merged)
    pilc = extract_block(clean, r"Device\s*\(\s*PILC\s*\)")
    check("PILC device present in merged DSDT", bool(pilc))
    check("PILC _HID QCOM14DF", '"QCOM14DF"' in pilc)

    eff = resolve_subsys(clean, pilc)
    check(f"PILC effective _SUB == {EXPECTED_SUB!r} "
          "(sister default Return(PSUB), SEC07150 substitution)",
          eff == EXPECTED_SUB, f"resolved={eff!r}")

    check("PILC has no _CRS (sister negative)", "_CRS" not in pilc)
    check("PILC has no _DSM (sister negative)", "_DSM" not in pilc)
    check("PILC has no _DEP (sister negative)", "_DEP" not in pilc)

    pil_patch_text = PIL_PATCH.read_text()
    check("moorea-pil-pgm.patch carries PIL ext-INF SEC07150 Models line",
          "DEV_14DF&SUBSYS_SEC07150" in pil_patch_text)

    # iasl compile.
    proc = subprocess.run(["iasl", "-p", str(TMP / "DSDT"), str(MERGED)],
                          capture_output=True, text=True)
    out = proc.stdout + proc.stderr
    print("--- iasl output ---")
    print(out.rstrip())
    m = re.search(r"(\d+)\s+Errors?", out)
    errors = int(m.group(1)) if m else -1
    aml = TMP / "DSDT.aml"
    size = aml.stat().st_size if aml.exists() else 0
    check("iasl 0 errors", proc.returncode == 0 and errors == 0 and size > 0,
          f"exit={proc.returncode} errors={errors} AML={size} bytes")
    for kind in ("Warnings", "Remarks"):
        mm = re.search(r"(\d+)\s+" + kind, out)
        if mm:
            print(f"INFO: iasl {kind} = {mm.group(1)}")

    print(f"RESULT: {'FAIL' if fails else 'PASS'} ({len(fails)} failing checks)")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
