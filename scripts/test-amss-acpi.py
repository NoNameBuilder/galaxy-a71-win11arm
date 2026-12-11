#!/usr/bin/env python3
"""Phase-AMSS merge-compile proof (stdlib only).

Builds a TEMP merged DSDT in tmp/phase-amss/ from acpi/a71.dsl +
acpi/extra-wlan-bt.dsl + acpi/extra-amss-deps.dsl (sources never
modified), runs iasl, and asserts:
  - iasl exits 0 with 0 errors
  - zero duplicate Device names across the three source files
  - every _DEP target exists in the merged namespace
  - SEC07150 (PSUB) present in the merged DSDT
Prints PASS/FAIL per check; exit nonzero on any FAIL.
Raw iasl output is written to logs/phase-amss-iasl.log.
Usage: scripts/test-amss-acpi.py
"""
import pathlib
import re
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
A71 = ROOT / "acpi/a71.dsl"
WLAN = ROOT / "acpi/extra-wlan-bt.dsl"
DEPS = ROOT / "acpi/extra-amss-deps.dsl"
TMP = ROOT / "tmp/phase-amss"
MERGED = TMP / "merged-amss.dsl"
IASL_LOG = ROOT / "logs/phase-amss-iasl.log"

fails = []


def check(label, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}: {label}" + (f" -- {detail}" if detail else ""))
    if not ok:
        fails.append(label)
    return ok


def device_names(text):
    return set(re.findall(r"\bDevice\s*\(\s*([A-Za-z0-9_]+)\s*\)", text))


def strip_comments(text):
    """Remove /* */ and // comments (string-aware, good enough for ASL here)."""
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


def dep_targets(text):
    """All \\_SB... paths occurring inside _DEP packages (comments stripped)."""
    text = strip_comments(text)
    targets = []
    for m in re.finditer(r"_DEP\b", text):
        brace = text.find("{", m.end())
        if brace < 0:
            continue
        depth, end = 0, brace
        while end < len(text):
            depth += text[end] == "{"
            depth -= text[end] == "}"
            end += 1
            if depth == 0:
                break
        targets += re.findall(r"\\_SB(?:\.[A-Za-z0-9_]+)+", text[brace:end])
    return targets


def main():
    for p in (A71, WLAN, DEPS):
        if not check(f"source exists {p.relative_to(ROOT)}", p.exists()):
            return 1
    if not check("iasl on PATH", shutil.which("iasl") is not None):
        return 1

    texts = {p.name: p.read_text() for p in (A71, WLAN, DEPS)}
    a71_lines = texts[A71.name].splitlines()
    # a71.dsl ends with _SB-scope '}' then DefinitionBlock '}';
    # drop the last '}', append both fragments, close DefinitionBlock.
    TMP.mkdir(parents=True, exist_ok=True)
    IASL_LOG.parent.mkdir(parents=True, exist_ok=True)
    MERGED.write_text(
        "\n".join(a71_lines[:-1]) + "\n"
        + texts[WLAN.name] + "\n"
        + texts[DEPS.name] + "\n}\n"
    )
    merged = MERGED.read_text()
    print(f"merged: {MERGED.relative_to(ROOT)} ({len(merged.splitlines())} lines)")

    # Duplicate Device names across fragments.
    names = {n: device_names(strip_comments(t)) for n, t in texts.items()}
    keys = list(names)
    dup = set()
    for i, a in enumerate(keys):
        for b in keys[i + 1:]:
            dup |= names[a] & names[b]
    check("duplicate Device names across fragments = 0",
          not dup, f"duplicates={sorted(dup) or 'none'}")

    # Every _DEP target exists in merged namespace (device or
    # power-resource basename, e.g. \_SB.AMSS.QWLN.WRST -> WRST).
    clean = strip_comments(merged)
    namespace = device_names(clean) | set(
        re.findall(r"\bPowerResource\s*\(\s*([A-Za-z0-9_]+)\s*,", clean))
    targets = dep_targets(merged)
    missing = sorted({t for t in targets if t.rsplit(".", 1)[-1] not in namespace})
    check(f"every _DEP target exists ({len(targets)} targets)",
          not missing, f"missing={missing or 'none'}")

    check("SEC07150 present in merged DSDT", "SEC07150" in merged)

    # iasl compile.
    proc = subprocess.run(["iasl", "-p", str(TMP / "DSDT"), str(MERGED)],
                          capture_output=True, text=True)
    out = proc.stdout + proc.stderr
    IASL_LOG.write_text(out)
    print("--- iasl output (also logs/phase-amss-iasl.log) ---")
    print(out.rstrip())
    m = re.search(r"(\d+)\s+Errors?", out)
    errors = int(m.group(1)) if m else -1
    aml = TMP / "DSDT.aml"
    size = aml.stat().st_size if aml.exists() else 0
    check("iasl 0 errors", proc.returncode == 0 and errors == 0,
          f"exit={proc.returncode} errors={errors} AML={size} bytes")
    for kind in ("Warnings", "Remarks"):
        mm = re.search(r"(\d+)\s+" + kind, out)
        if mm:
            print(f"INFO: iasl {kind} = {mm.group(1)} (see log)")

    print(f"RESULT: {'FAIL' if fails else 'PASS'} ({len(fails)} failing checks)")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
