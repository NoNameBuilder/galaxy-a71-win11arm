#!/usr/bin/env python3
"""WIFI4SYS1 harness: live strings census re-extract + audit token asserts.
stdlib only. --seed flips a count token in a tmp audit copy -> must FAIL rc1.
Scratch only tmp/phase-wifi4sys1/, removed on exit in all modes."""
import hashlib, pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "WIFI4SYS1-AUDIT.md"
SCRATCH = ROOT / "tmp/phase-wifi4sys1"

# relpath -> (size, sha256, {token: count}, {token: [offsets]})
BINS = {
    "vendor/drivers/Drivers/WLAN/qcwlan7150.sys": (2604808, "d0633f09a647274126d325a5b3d71d1ec248baa9f20fcf23c78f248a43cc3c16",
        {"bdwlan": 3, "bdwlan30": 1, "regdb": 0, "wlanmdsp": 0, ".mbn": 0, ".bin": 13, "fallback": 1, "default": 62, "generic": 1, "wlanpathmapping": 0},
        {"bdwlan": [0x1cdf18, 0x1cdf38, 0x1f7908]}),
    "vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.sys": (784600, "ec282849a4fced122f8ec006db1871e88d2ce9b9ac763602a65be2efcd358ceb",
        {"bdwlan": 0, "bdwlan30": 0, "regdb": 0, "wlanmdsp": 0, ".mbn": 4, ".bin": 0, "fallback": 0, "default": 0, "generic": 0, "wlanpathmapping": 1},
        {"wlanpathmapping": [0x36cd0]}),
    "vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsysti7150.sys": (783752, "6ba87dd59ee8dc8738870b150633c9dbb41b8822c055d944a463a6d14d302047",
        {"bdwlan": 0, "bdwlan30": 0, "regdb": 0, "wlanmdsp": 0, ".mbn": 4, ".bin": 0, "fallback": 0, "default": 1, "generic": 0, "wlanpathmapping": 1},
        {"wlanpathmapping": [0x36b50]}),
    "vendor/drivers/Drivers/SOC/HexagonLoader/qcpil7150.sys": (180496, "5d760a69765b459e544e9744bfc1fb173ba9a72e3eb147b543636a6408b50826",
        {"bdwlan": 0, "bdwlan30": 0, "regdb": 0, "wlanmdsp": 0, ".mbn": 0, ".bin": 0, "fallback": 0, "default": 0, "generic": 0, "wlanpathmapping": 0},
        {}),
    "vendor/drivers/Drivers/SOC/HexagonLoader/QcSkExt7150.exe": (151800, "6a0a2d71d19da0a5d9c8ce76b97ec792bc2980bc18ff5945e31b6a54a24d1b81",
        {"bdwlan": 0, "bdwlan30": 0, "regdb": 0, "wlanmdsp": 0, ".mbn": 0, ".bin": 0, "fallback": 0, "default": 0, "generic": 0, "wlanpathmapping": 0},
        {}),
    "vendor/drivers/Drivers/SOC/Transports/QcTftpKmdf.sys": (251608, "6f908cd04f7337ff7f869ab0a006214bbf21e82232ba55279e8572473dd6ad32",
        {"bdwlan": 0, "bdwlan30": 0, "regdb": 0, "wlanmdsp": 0, ".mbn": 0, ".bin": 0, "fallback": 0, "default": 2, "generic": 1, "wlanpathmapping": 0},
        {}),
}
INF_COUNTS = {  # relpath -> {token: substring count in UTF-16LE-decoded INF}
    "vendor/drivers/Drivers/WLAN/qcwlan7150.inf": {"bdwlan30": 0, "regdb": 0, "bdwlan.bin": 2, "wlanmdsp": 3},
    "vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf": {"bdwlan30": 0, "regdb": 0, "bdwlan.bin": 0, "wlanmdsp": 1},
    "vendor/drivers/Extensions/HexagonLoader/qcpilEXT7150.inf": {"bdwlan30": 0, "regdb": 0, "bdwlan.bin": 0, "wlanmdsp": 0},
}
AUDIT_TOKENS = [
    "Mixed per-file table", "HARDCODED-ONLY", "NO-TOKEN",
    "d0633f09a647274126d325a5b3d71d1ec248baa9f20fcf23c78f248a43cc3c16",
    "ec282849a4fced122f8ec006db1871e88d2ce9b9ac763602a65be2efcd358ceb",
    "5d760a69765b459e544e9744bfc1fb173ba9a72e3eb147b543636a6408b50826",
    "bdwlan count=3", "no dpp bdf, try OS folder", "WIFI4SYS-HARDFAIL-EVIDENCE",
]

def extract(data):
    out = []
    for m in re.finditer(rb"[\x20-\x7e]{4,}", data):
        out.append((m.start(), m.group().decode()))
    for m in re.finditer(rb"(?:[\x20-\x7e]\x00){4,}", data):
        try:
            out.append((m.start(), m.group().decode("utf-16-le")))
        except Exception:
            pass
    return sorted(out)

def check(audit_path):
    fails = []
    for rel, (size, sha, counts, offsets) in BINS.items():
        p = ROOT / rel
        if not p.is_file():
            fails.append(f"MISSING {rel}"); continue
        data = p.read_bytes()
        if len(data) != size:
            fails.append(f"SIZE {rel} {len(data)}!={size}")
        if hashlib.sha256(data).hexdigest() != sha:
            fails.append(f"SHA {rel} drift")
        strs = extract(data)
        for tok, want in counts.items():
            got = sum(1 for _, s in strs if tok in s.lower())
            if got != want:
                fails.append(f"COUNT {rel} {tok}={got}!={want}")
        for tok, want_offs in offsets.items():
            got_offs = [o for o, s in strs if tok in s.lower()]
            if got_offs != want_offs:
                fails.append(f"OFFSET {rel} {tok} {[hex(x) for x in got_offs]}!={[hex(x) for x in want_offs]}")
    for rel, counts in INF_COUNTS.items():
        t = (ROOT / rel).read_bytes().decode("utf-16-le").lower()
        for tok, want in counts.items():
            if t.count(tok) != want:
                fails.append(f"INF {rel} {tok}={t.count(tok)}!={want}")
    wlandir = ROOT / "vendor/drivers/Drivers/WLAN"
    for name in ("bdwlan30.bin", "regdb.bin"):
        if (wlandir / name).exists():
            fails.append(f"UNEXPECTED-PRESENT {name}")
    if not (wlandir / "bdwlan.bin").is_file() or not (wlandir / "WLANMDSP.MBN").is_file():
        fails.append("STAGED-FW missing")
    atxt = audit_path.read_text(errors="replace")
    for tok in AUDIT_TOKENS:
        if tok not in atxt:
            fails.append(f"AUDIT-TOKEN missing {tok!r} in {audit_path.name}")
    return fails

def main():
    seed = "--seed" in sys.argv
    target = AUDIT
    try:
        if seed:
            SCRATCH.mkdir(parents=True, exist_ok=True)
            target = SCRATCH / "WIFI4SYS1-AUDIT-seed.md"
            txt = AUDIT.read_text()
            assert "bdwlan count=3" in txt
            target.write_text(txt.replace("bdwlan count=3", "bdwlan count=9", 1))  # flip count token
        fails = check(target)
        if fails:
            print("FAIL " + ("seed" if seed else "harness"))
            for f in fails:
                print(" -", f)
            return 1
        print("PASS " + ("seed-unexpected" if seed else "harness"))
        return 1 if seed else 0
    finally:
        if SCRATCH.exists():
            shutil.rmtree(SCRATCH, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
