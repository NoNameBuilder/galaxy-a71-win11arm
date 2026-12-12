#!/usr/bin/env python3
"""BDWLCTL1 harness: bdwlctl census in sys + staged filename hunt (stdlib only)."""
import hashlib, pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "BDWLCTL1-AUDIT.md"
TMP = ROOT / "tmp" / "phase-bdwlctl1"
SYS = "vendor/drivers/Drivers/WLAN/qcwlan7150.sys"
SYS_SHA = "d0633f09a647274126d325a5b3d71d1ec248baa9f20fcf23c78f248a43cc3c16"
HIT = 0x1df8b8
RUNS = [(0x1df870, "UTF16:FWFileName"),
        (0x1df888, "UTF16:BoardDataCtlFileName"),
        (0x1df8b8, "bdwlctl.bin"),
        (0x1df8c8, "UTF16:BoardDataFileName"),
        (0x1df8f0, "UTF16:BoardDataFilePath")]
DIRS = ["vendor/drivers/Drivers/WLAN",
        "vendor/drivers/Drivers/Subsystems/CombinedSubsystem",
        "vendor/drivers/Extensions/HexagonLoader",
        "vendor/drivers/Drivers/SOC/HexagonLoader"]
DIR_COUNTS = {DIRS[0]: 6, DIRS[1]: 4, DIRS[2]: 2, DIRS[3]: 4}
FILES = [
 "vendor/drivers/Drivers/WLAN/Data.msc",
 "vendor/drivers/Drivers/WLAN/WLANMDSP.MBN",
 "vendor/drivers/Drivers/WLAN/bdwlan.bin",
 "vendor/drivers/Drivers/WLAN/qcwlan7150.cat",
 "vendor/drivers/Drivers/WLAN/qcwlan7150.inf",
 "vendor/drivers/Drivers/WLAN/qcwlan7150.sys",
 "vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.cat",
 "vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf",
 "vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.sys",
 "vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsysti7150.sys",
 "vendor/drivers/Extensions/HexagonLoader/qcpilEXT7150.inf",
 "vendor/drivers/Extensions/HexagonLoader/qcpilext7150.cat",
 "vendor/drivers/Drivers/SOC/HexagonLoader/QcSkExt7150.exe",
 "vendor/drivers/Drivers/SOC/HexagonLoader/qcpil7150.cat",
 "vendor/drivers/Drivers/SOC/HexagonLoader/qcpil7150.inf",
 "vendor/drivers/Drivers/SOC/HexagonLoader/qcpil7150.sys"]

def offsets(b, pat):
    lb, lp, out, i = b.lower(), pat.lower(), [], 0
    while (j := lb.find(lp, i)) >= 0:
        out.append(j); i = j + 1
    return out

def interior_runs(b, off):
    s, e, out = off - 96, off + 96, []
    for m in re.finditer(rb"[\x20-\x7e]{4,}", b[s:e]):
        a, c = s + m.start(), s + m.end()
        if a > s and c < e:
            out.append((a, m.group().decode("ascii")))
    for m in re.finditer(rb"(?:[\x20-\x7e]\x00){4,}", b[s:e]):
        a, c = s + m.start(), s + m.end()
        if a > s and c < e:
            out.append((a, "UTF16:" + m.group().decode("utf-16le")))
    return sorted(out)

def check_live():
    sb = (ROOT / SYS).read_bytes()
    assert len(sb) == 2604808 and hashlib.sha256(sb).hexdigest() == SYS_SHA, "sys size/sha MATCH"
    assert offsets(sb, b"bdwlctl") == [HIT], "bdwlctl ascii offsets"
    assert offsets(sb, "bdwlctl".encode("utf-16le")) == [], "bdwlctl utf16 offsets"
    assert offsets(sb, b"bdwlctl.bin") == [HIT], "bdwlctl.bin ascii offsets"
    assert offsets(sb, "bdwlctl.bin".encode("utf-16le")) == [], "bdwlctl.bin utf16 offsets"
    assert sb[HIT:HIT + 11] == b"bdwlctl.bin", "exact case"
    got = interior_runs(sb, HIT)
    assert got == RUNS and len(RUNS) == 5 <= 4 + 1, f"runs {got!r}"
    assert HIT - 96 == 0x1df858 and HIT + 96 == 0x1df918, "window bounds"
    assert sb[0x1df858:0x1df858 + 20] == "NaNMaxReqs".encode("utf-16le"), "edge run"
    files = []
    for d in DIRS:
        got_d = sorted(p for p in (ROOT / d).rglob("*") if p.is_file())
        assert len(got_d) == DIR_COUNTS[d], f"{d} count {len(got_d)}"
        files += got_d
    rels = sorted(str(p.relative_to(ROOT)) for p in files)
    assert rels == sorted(FILES) and len(rels) == 16, f"scope 16 {rels}"
    names = [pathlib.PurePosixPath(r).name.lower() for r in rels]
    assert [n for n in names if n == "bdwlctl.bin"] == [], "bdwlctl.bin CI x0"
    assert [n for n in names if "bdwlctl" in n] == [], "stem bdwlctl x0"
    assert [n for n in names if "ctl" in n and n.endswith(".bin")] == [], "*ctl*.bin x0"
    bw = ROOT / "vendor/drivers/Drivers/WLAN/bdwlan.bin"
    assert bw.stat().st_size == 26328, "bdwlan.bin context size"
    print("live OK: sys 2604808 sha MATCH; bdwlctl ascii x1 [0x1df8b8] utf16 x0; "
          "bdwlctl.bin same; +-96B runs x5 exact; scopes 6+4+2+4=16 files; "
          "bdwlctl.bin CI x0 stem x0 *ctl*.bin x0; bdwlan.bin 26328")

AUDIT_TOKENS = ["BDWLCTL1-FOUND", "BDWLCTL-NOT-ON-DISK", SYS_SHA, "2604808",
 "0x1df8b8", "0x1df858", "0x1df918", "0x1df870", "0x1df888", "0x1df8c8", "0x1df8f0",
 "UTF16:`FWFileName`", "UTF16:`BoardDataCtlFileName`", "`bdwlctl.bin`",
 "UTF16:`BoardDataFileName`", "UTF16:`BoardDataFilePath`", "UTF16:`NaNMaxReqs`",
 "vendor/drivers/Drivers/WLAN/", "vendor/drivers/Drivers/Subsystems/CombinedSubsystem/",
 "vendor/drivers/Extensions/HexagonLoader/", "vendor/drivers/Drivers/SOC/HexagonLoader/",
 "vendor/drivers/Drivers/WLAN/qcwlan7150.sys",
 "vendor/drivers/Drivers/WLAN/bdwlan.bin", "26328",
 "*ctl*.bin", "ZERO x0", "**16**", "72 B / 0x48"]

def check_audit(path):
    t = path.read_text(errors="replace")
    for tok in AUDIT_TOKENS:
        assert tok in t, f"audit token missing: {tok!r}"

def main():
    seed = "--seed" in sys.argv
    try:
        check_live()
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "BDWLCTL1-AUDIT-seed.md").write_text(
                AUDIT.read_text(errors="replace").replace(
                    "BDWLCTL1-FOUND", "BDWLCTL1-ZZZZZZZ-FOUND"))
            check_audit(TMP / "BDWLCTL1-AUDIT-seed.md")  # must FAIL
            print("FAIL unexpected: seed passed"); return 1
        assert not TMP.exists(), "scratch absent pre-PASS"
        check_audit(AUDIT)
        print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
