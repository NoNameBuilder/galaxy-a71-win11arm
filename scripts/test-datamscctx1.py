#!/usr/bin/env python3
"""DATAMSCCTX1 harness: Data.msc hit contexts in qcwlan7150.sys/.inf (stdlib only)."""
import hashlib, pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "DATAMSCCTX1-AUDIT.md"
TMP = ROOT / "tmp" / "phase-datamscctx1"
SYS = "vendor/drivers/Drivers/WLAN/qcwlan7150.sys"
INF = "vendor/drivers/Drivers/WLAN/qcwlan7150.inf"
SYS_SHA = "d0633f09a647274126d325a5b3d71d1ec248baa9f20fcf23c78f248a43cc3c16"
INF_SHA = "2749edfca75f481fd2851aaf9249c0cf703fb02efe4d1fc2e16b0040fdc591fe"
PA, PU = b"data.msc", "data.msc".encode("utf-16le")
# hit offset -> exact interior runs (offset, text); UTF16: prefix = UTF-16LE run
RUNS = {
 0x1df960: [(0x1df8f0, "UTF16:BoardDataFilePath"), (0x1df918, "UTF16:LoadDppBDF"),
            (0x1df930, "UTF16:MacLocation"), (0x1df948, "UTF16:DBFileName"),
            (0x1df960, "data.msc"), (0x1df970, "UTF16:D3TimingOpEnable"),
            (0x1df998, "UTF16:RxFullOffloadEnable"), (0x1df9c0, "UTF16:enableDMAv3")],
 0x206414: [(0x2063a8, "diag_fw_handler"), (0x2063b8, "%s: Get NULL point message from FW"),
            (0x2063e0, "%s: Diag not Initialized or freed!"),
            (0x206410, "%s: Data.msc Version %d doesn't match with Firmware version %d")],
 0x20607c: [(0x206010, "dbglog_read_database"),
            (0x206030, "%s: ZwCreateFile failed Status = 0x%X, trying to read default db file"),
            (0x206078, "UTF16:%sData.msc"), (0x206090, "%s: DB file : %ls "),
            (0x2060a8, "%s: read default db file failed Status = 0x%X")],
}

def offsets(b, pat):
    lb, lp, out, i = b.lower(), pat.lower(), [], 0
    while (j := lb.find(lp, i)) >= 0:
        out.append(j); i = j + 1
    return out

def interior_runs(b, off):
    s, e, out = off - 128, off + 128, []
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
    ib = (ROOT / INF).read_bytes()
    assert len(sb) == 2604808 and hashlib.sha256(sb).hexdigest() == SYS_SHA, "sys size/sha"
    assert len(ib) == 28484 and hashlib.sha256(ib).hexdigest() == INF_SHA, "inf size/sha"
    assert offsets(sb, PA) == [0x1df960, 0x206414], "sys ascii offsets"
    assert offsets(sb, PU) == [0x20607c], "sys utf16 offsets"
    assert ib.lower().count(PA) == 0 and ib.lower().count(PU) == 2, "inf counts ascii0 utf16x2"
    total = 0
    for off, exp in RUNS.items():
        got = interior_runs(sb, off)
        assert got == exp, f"runs @0x{off:x}: {got!r}"
        total += len(got)
    assert total == 17 and total <= 25, f"run total {total}"
    lines = ib.decode("utf-16").splitlines()
    assert lines[46].startswith("CopyFiles") and "QcWlan.CopyFiles, bdwlanFiles," in lines[46], f"L47 {lines[46]!r}"
    assert lines[115] == "1 = %DiskId1%,,", f"L116 {lines[115]!r}"
    assert lines[118] == "[SourceDisksFiles]", f"L119 {lines[118]!r}"
    assert lines[123] == "data.msc   = 1,", f"L124 {lines[123]!r}"
    assert lines[136] == "bdwlanFiles      = 13", f"L137 {lines[136]!r}"
    assert lines[147] == "[bdwlanFiles]", f"L148 {lines[147]!r}"
    assert lines[149] == "data.msc", f"L150 {lines[149]!r}"
    assert lines[150] == "bdwlan.bin", f"L151 {lines[150]!r}"
    print("live OK: sys 2604808 sha MATCH, inf 28484 sha MATCH; sys hits "
          "0x1df960,0x206414,0x20607c no drift; 17 interior runs exact; "
          "INF L47/L116/L119/L124/L137/L148/L150/L151 exact")

AUDIT_TOKENS = ["DATAMSCCTX-CONTEXTS-NAMED", SYS_SHA, INF_SHA,
 "0x1df960", "0x206414", "0x20607c", "BoardDataFilePath", "DBFileName",
 "D3TimingOpEnable", "Data.msc Version", "doesn't match with Firmware version %d",
 "ZwCreateFile failed", "trying to read default db file", "%sData.msc",
 "%s: DB file : %ls", "dbglog_read_database",
 "vendor/drivers/Drivers/WLAN/qcwlan7150.inf:124", "data.msc   = 1,",
 "vendor/drivers/Drivers/WLAN/qcwlan7150.inf:150",
 "vendor/drivers/Drivers/WLAN/qcwlan7150.inf:137", "bdwlanFiles      = 13",
 "[SourceDisksFiles]", "[bdwlanFiles]", "QcWlan.CopyFiles, bdwlanFiles,"]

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
            (TMP / "DATAMSCCTX1-AUDIT-seed.md").write_text(
                AUDIT.read_text(errors="replace").replace(
                    "DATAMSCCTX-CONTEXTS-NAMED", "DATAMSCCTX-ZZZZZZZ-CONTEXTS-NAMED"))
            check_audit(TMP / "DATAMSCCTX1-AUDIT-seed.md")  # must FAIL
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
