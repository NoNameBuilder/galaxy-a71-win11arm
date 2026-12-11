#!/usr/bin/env python3
"""Python harness for acpi/moorea-fixed/ Moorea common tables (stdlib only).

Checks, with machine-readable PASS/FAIL lines (exit 1 on any FAIL):
 1. Each *.asl copied to a tmp dir compiles under iasl with 0 errors/0 warnings.
 2. Header checksum (byte 9) makes the whole table sum to 0 mod 256, for both the
    shipped *.aml and the freshly compiled output. FACS is exempt: it has no
    checksum field (bytes 8-11 are Hardware Signature + reserved); verified by
    iasl round-trip decompile instead.
 3. No IORT Device Name reference points at a device path absent from the A71 DSDT
    namespace parsed from acpi/a71.dsl (scope-aware Device() walk).
    NOTE: refs are taken from the shipped IORT.aml (decompiled round-trip), not from
    recompiling IORT.asl: iasl 20251212 template compilation truncates named-component
    Device Name fields (verified, see MOOREA-AUDIT.md), so the shipped AML is a
    byte patch of pristine and is the table that matters. IORT.asl is still compiled
    here (check 1) and its compiled SMMU bases are checked (check 4).
 4. Every SMMU Base Address in shipped (and compiled) IORT is a DTS `reg` base
    parsed from the SM7150 DTS files.

Usage: python3 scripts/test-moorea-fixed.py [--moorea DIR] [--dsl FILE] [--dts FILE...]
"""
import argparse, re, shutil, struct, subprocess, sys, tempfile
from pathlib import Path

fails = 0

def emit(ok, tag, msg):
    global fails
    print(("PASS " if ok else "FAIL ") + f"{tag} {msg}")
    if not ok:
        fails += 1

def dsdT_namespace(dsl: Path):
    """Scope-aware Device() paths: brace-depth stack over comment/string-stripped text."""
    text = dsl.read_text(errors="ignore")
    text = re.sub(r"//[^\n]*", "", text)
    text = re.sub(r'"(?:\\.|[^"\\])*"', '""', text)
    paths, stack, pending = set(), [], None  # stack: (name, depth_after_open)
    depth = 0
    i = 0
    for m in re.finditer(r"Scope\s*\(\s*\\_SB\s*\)|Device\s*\(\s*([A-Za-z0-9_]+)\s*\)|[{}]", text):
        tok = m.group(0)
        if tok.startswith("Scope"):
            pending = "_SB"
        elif m.group(1):
            pending = m.group(1)
        elif tok == "{":
            depth += 1
            if pending:
                stack.append((pending, depth))
                if pending != "_SB":
                    paths.add("\\_SB." + ".".join(n for n, _ in stack if n != "_SB"))
                else:
                    paths.add("\\_SB")
                pending = None
        elif tok == "}":
            depth -= 1
            while stack and stack[-1][1] > depth:
                stack.pop()
    return paths

def dts_bases(files):
    bases = set()
    for f in files:
        for m in re.finditer(r"reg\s*=\s*<0\s+(0x[0-9A-Fa-f]+)", Path(f).read_text(errors="ignore")):
            bases.add(int(m.group(1), 16))
        for m in re.finditer(r"reg\s*=\s*<(0x[0-9A-Fa-f]+)\s+(0x[0-9A-Fa-f]+)\s+(0x[0-9A-Fa-f]+)\s+(0x[0-9A-Fa-f]+)>", Path(f).read_text(errors="ignore")):
            bases.add((int(m.group(1), 16) << 32) | int(m.group(2), 16))
    return bases

def iort_smmu_bases(aml: Path):
    b = aml.read_bytes()
    if b[:4] != b"IORT":
        return []
    count, off = struct.unpack_from("<II", b, 36)
    out, p = [], off
    for _ in range(count):
        ln = struct.unpack_from("<H", b, p + 1)[0]
        if b[p] == 3:
            out.append(struct.unpack_from("<Q", b, p + 16)[0])
        p += ln
    return out

def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--moorea", default=None, help="fixed Moorea dir (default: <root>/acpi/moorea-fixed)")
    ap.add_argument("--dsl", default=None, help="A71 DSDT DSL (default: <root>/acpi/a71.dsl)")
    ap.add_argument("--dts", nargs="*", default=None, help="DTS files (default: known SM7150 paths)")
    ap.add_argument("--iasl", default=None)
    a = ap.parse_args(argv)
    root = Path(__file__).resolve().parent.parent
    moorea = Path(a.moorea) if a.moorea else root / "acpi/moorea-fixed"
    dsl = Path(a.dsl) if a.dsl else root / "acpi/a71.dsl"
    iasl = a.iasl or shutil.which("iasl")
    if not iasl:
        emit(False, "iasl", "iasl not found on PATH")
        print("SUMMARY fail=1 / RESULT FAIL"); return 1
    if a.dts:
        dts_files = a.dts
    else:
        cands = [Path("/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi"),
                 Path("/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71.dts"),
                 Path("/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r07.dts")]
        dts_files = [str(p) for p in cands if p.exists()]
    asls = sorted(moorea.glob("*.asl"))
    emit(bool(asls), "sources", f"{len(asls)} *.asl in {moorea}")
    ns = dsdT_namespace(dsl)
    emit(len(ns) > 10, "namespace", f"parsed {len(ns)} DSDT device paths from {dsl.name}")
    bases = dts_bases(dts_files)
    emit(bool(bases), "dts", f"parsed {len(bases)} reg bases from {len(dts_files)} DTS files")

    tmp_root = root / "tmp"
    tmp_root.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="moorea-harness-", dir=str(tmp_root)) as td:
        td = Path(td)
        for src in asls:
            work = td / src.stem
            work.mkdir()
            copied = work / src.name
            shutil.copy(src, copied)
            r = subprocess.run([iasl, "-z", "-p", str(work / src.stem), str(copied)], capture_output=True, text=True)
            out = r.stdout + r.stderr
            m = re.search(r"Compilation successful\. (\d+) Errors, (\d+) Warnings, (\d+) Remarks", out)
            ok = r.returncode == 0 and m and m.group(1) == "0" and m.group(2) == "0"
            emit(bool(ok), "iasl-compile", f"{src.name} errors/warnings/remarks={m.groups() if m else 'compile-failed'}")
            aml = work / (src.stem + ".aml")
            if not aml.exists():
                emit(False, "iasl-output", f"{src.name} produced no AML")
                continue
            sig = aml.read_bytes()[:4].decode(errors="replace")
            if sig == "FACS":
                emit(True, "checksum", "FACS exempt (no checksum field; byte9 is reserved/HardwareSig)")
            else:
                emit(sum(aml.read_bytes()) % 256 == 0, "checksum-compiled", f"{src.name} sum%256==0")
            if sig == "IORT":
                sb = iort_smmu_bases(aml)
                emit(all(x in bases for x in sb), "smmu-compiled", f"IORT(asl) SMMU bases {[hex(x) for x in sb]} subset of DTS")

        # shipped AML checks
        for aml in sorted(moorea.glob("*.aml")):
            data = aml.read_bytes()
            sig = data[:4].decode(errors="replace")
            if sig == "FACS":
                emit(True, "checksum", "FACS shipped exempt (no checksum field)")
            else:
                emit(sum(data) % 256 == 0, "checksum-shipped", f"{aml.name} sum%256==0")
            # round-trip decompile must succeed
            r = subprocess.run([iasl, "-d", "-p", str(td / (aml.stem + "-rt")), str(aml)], capture_output=True, text=True)
            emit(r.returncode == 0 and (td / (aml.stem + "-rt.dsl")).exists(), "roundtrip", f"{aml.name} decompiles")

        # IORT refs + SMMU bases from shipped AML
        iort = moorea / "IORT.aml"
        if iort.exists():
            sb = iort_smmu_bases(iort)
            emit(all(x in bases for x in sb), "smmu-shipped", f"IORT SMMU bases {[hex(x) for x in sb]} subset of DTS bases")
            dump = (td / "IORT-rt.dsl")
            refs = sorted(set(re.findall(r'Device Name\s*:\s*"([^"]+)"', dump.read_text(errors="ignore")))) if dump.exists() else []
            emit(bool(refs), "iort-refs", f"shipped IORT device refs: {refs}")
            for ref in refs:
                emit(ref in ns, "iort-ref", f"{ref} {'present' if ref in ns else 'ABSENT'} in A71 DSDT")

    print(f"SUMMARY {'FAIL' if fails else 'PASS'} fails={fails} / RESULT {'FAIL' if fails else 'PASS'}")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())
