#!/usr/bin/env python3
"""Compile-proof harness for acpi/a71-perfect.dsl (stdlib only).

Copies the DSL to tmp/, runs iasl, decompiles the AML, asserts
0 errors / 0 warnings, checks SEC07150 present and no duplicate
device names. Prints PASS/FAIL lines; exits nonzero on failure.
Justified remaining remarks are listed, not failed.
"""
import pathlib, re, shutil, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DSL = ROOT / "acpi/a71-perfect.dsl"
TMP = ROOT / "tmp/phase-acpi-perfect-harness"
REMARK_OK = {"2120", "2173", "2089", "2106"}  # sister-style Name-in-method etc.

fails = []

def check(name, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'} {name} {detail}".rstrip())
    if not ok:
        fails.append(name)

def main():
    check("dsl exists", DSL.is_file(), str(DSL))
    if fails:
        return 1
    text = DSL.read_text()
    check("SEC07150 present", '"SEC07150"' in text)
    names = re.findall(r"Device\s*\(\s*([A-Za-z0-9_]+)\s*\)", text)
    dups = sorted({n for n in names if names.count(n) > 1})
    check("device-name duplicates = 0", not dups, str(dups) if dups else f"({len(names)} devices)")

    TMP.mkdir(parents=True, exist_ok=True)
    work = TMP / "a71-perfect.dsl"
    shutil.copyfile(DSL, work)
    r = subprocess.run(["iasl", "-p", str(TMP / "a71-perfect"), str(work)],
                       capture_output=True, text=True)
    log = r.stdout + r.stderr
    errs = re.findall(r"^Error\s+\d+", log, re.M)
    warns = re.findall(r"^Warning\s+(\d+)", log, re.M)
    check("iasl 0 errors", not errs, f"({len(errs)})" if errs else "")
    check("iasl 0 warnings", not warns, f"({warns})" if warns else "")
    for line in log.splitlines():
        m = re.match(r"Remark\s+(\d+)", line)
        if m and m.group(1) not in REMARK_OK:
            check(f"remark {m.group(1)} justified", False, line.strip()[:120])
    aml = TMP / "a71-perfect.aml"
    check("aml produced", aml.is_file())

    dec = TMP / "decomp"
    dec.mkdir(exist_ok=True)
    shutil.copyfile(aml, dec / "a71-perfect.aml")
    r2 = subprocess.run(["iasl", "-d", "a71-perfect.aml"], cwd=dec,
                        capture_output=True, text=True)
    dsl2 = dec / "a71-perfect.dsl"
    check("decompile ok", r2.returncode == 0 and dsl2.is_file())
    if dsl2.is_file():
        dt = dsl2.read_text(errors="replace")
        names2 = re.findall(r"Device\s*\(\s*([A-Za-z0-9_]+)\s*\)", dt)
        dups2 = sorted({n for n in names2 if names2.count(n) > 1})
        check("aml device-name duplicates = 0", not dups2,
              str(dups2) if dups2 else f"({len(names2)} devices)")
        check("SEC07150 in aml", "SEC07150" in dt)

    print(f"RESULT {'FAIL' if fails else 'PASS'} ({len(fails)} failures)")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())
