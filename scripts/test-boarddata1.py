#!/usr/bin/env python3
"""BOARDDATA1 harness: BoardDataFilePath/Name census in qcwlan7150.sys (stdlib only)."""
import hashlib, pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "BOARDDATA1-AUDIT.md"
TMP = ROOT / "tmp" / "phase-boarddata1"
SYS = "vendor/drivers/Drivers/WLAN/qcwlan7150.sys"
SYS_SHA = "d0633f09a647274126d325a5b3d71d1ec248baa9f20fcf23c78f248a43cc3c16"
PATH_ASCII = [0x1f65a5]
PATH_UTF16 = [0x1df8f0]
NAME_ASCII = [0x1f65dd, 0x1f7838]
NAME_UTF16 = [0x1df8c8]
# hit offset -> exact interior runs (offset, text); UTF16: prefix = UTF-16LE run
RUNS = {
 0x1df8c8: [(0x1df858, "UTF16:NaNMaxReqs"), (0x1df870, "UTF16:FWFileName"),
            (0x1df888, "UTF16:BoardDataCtlFileName"), (0x1df8b8, "bdwlctl.bin"),
            (0x1df8c8, "UTF16:BoardDataFileName"), (0x1df8f0, "UTF16:BoardDataFilePath"),
            (0x1df918, "UTF16:LoadDppBDF"), (0x1df930, "UTF16:MacLocation")],
 0x1df8f0: [(0x1df888, "UTF16:BoardDataCtlFileName"), (0x1df8b8, "bdwlctl.bin"),
            (0x1df8c8, "UTF16:BoardDataFileName"), (0x1df8f0, "UTF16:BoardDataFilePath"),
            (0x1df918, "UTF16:LoadDppBDF"), (0x1df930, "UTF16:MacLocation"),
            (0x1df948, "UTF16:DBFileName"), (0x1df960, "data.msc")],
 0x1f65a5: [(0x1f6528, "%s: scn->FWFileName add default PATH %s"),
            (0x1f6558, "%s: scn->FWFileName path+nameFromRegKey %s"),
            (0x1f6588, "%s: len=%d pMpRegParameters->BoardDataFilePath %s"),
            (0x1f65c0, "%s: len=%d pMpRegParameters->BoardDataFileName %s"),
            (0x1f65f8, "%s: len=%d pMpRegParameters->MacLocation %s")],
 0x1f65dd: [(0x1f6588, "%s: len=%d pMpRegParameters->BoardDataFilePath %s"),
            (0x1f65c0, "%s: len=%d pMpRegParameters->BoardDataFileName %s"),
            (0x1f65f8, "%s: len=%d pMpRegParameters->MacLocation %s"),
            (0x1f6628, "%s: boarddata_Path+Name %s"), (0x1f6648, "macaddress.txt")],
 0x1f7838: [(0x1f77d8, "%s: Cached board data file found! Buffer = %p, Len = %d"),
            (0x1f7818, "%s: no Board data file defined"),
            (0x1f7838, "BoarddataFileName registry exist failed,  get from DPP"),
            (0x1f7870, r"\SystemRoot\System32\drivers\qca61x4.bin")],
}
# per-hit adjacency over full +-128B slice: token -> (ascii CI offsets, utf16le CI offsets)
ADJ_TOKENS = [b"MacLocation", b"DBFileName", b"BoardDataFilePath", b"BoardDataFileName"]
ADJ = {
 0x1df8c8: {b"MacLocation": ([], [0x1df930]), b"DBFileName": ([], []),
            b"BoardDataFilePath": ([], [0x1df8f0]), b"BoardDataFileName": ([], [0x1df8c8])},
 0x1df8f0: {b"MacLocation": ([], [0x1df930]), b"DBFileName": ([], [0x1df948]),
            b"BoardDataFilePath": ([], [0x1df8f0]), b"BoardDataFileName": ([], [0x1df8c8])},
 0x1f65a5: {b"MacLocation": ([0x1f6615], []), b"DBFileName": ([], []),
            b"BoardDataFilePath": ([0x1f65a5], []), b"BoardDataFileName": ([0x1f65dd], [])},
 0x1f65dd: {b"MacLocation": ([0x1f6615], []), b"DBFileName": ([], []),
            b"BoardDataFilePath": ([0x1f65a5], []), b"BoardDataFileName": ([0x1f65dd], [])},
 0x1f7838: {b"MacLocation": ([], []), b"DBFileName": ([], []),
            b"BoardDataFilePath": ([], []), b"BoardDataFileName": ([0x1f7838], [])},
}

def offsets(b, pat):
    lb, lp, out, i = b.lower(), pat.lower(), [], 0
    while (j := lb.find(lp, i)) >= 0:
        out.append(j); i = j + 1
    return out

def slice_offsets(b, off, pat):
    return [off - 128 + j for j in offsets(b[off - 128:off + 128], pat)]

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
    assert len(sb) == 2604808 and hashlib.sha256(sb).hexdigest() == SYS_SHA, "sys size/sha"
    assert offsets(sb, b"BoardDataFilePath") == PATH_ASCII, "BoardDataFilePath ascii offsets"
    assert offsets(sb, "BoardDataFilePath".encode("utf-16le")) == PATH_UTF16, "BoardDataFilePath utf16 offsets"
    assert offsets(sb, b"BoardDataFileName") == NAME_ASCII, "BoardDataFileName ascii offsets"
    assert offsets(sb, "BoardDataFileName".encode("utf-16le")) == NAME_UTF16, "BoardDataFileName utf16 offsets"
    assert len(PATH_ASCII) <= 6 and len(NAME_ASCII) <= 6, "hit cap per token"
    assert sb[0x1f7838:0x1f7838 + 17] == b"BoarddataFileName", "exact case @0x1f7838"
    distinct = set()
    for off, exp in RUNS.items():
        got = interior_runs(sb, off)
        assert got == exp, f"runs @0x{off:x}: {got!r}"
        distinct.update(got)
        for tok in ADJ_TOKENS:
            got_adj = (slice_offsets(sb, off, tok),
                       slice_offsets(sb, off, tok.decode().encode("utf-16le")))
            assert got_adj == ADJ[off][tok], f"adjacency @0x{off:x} {tok!r}: {got_adj!r}"
    assert len(distinct) == 21 and len(distinct) <= 25, f"deduped run total {len(distinct)}"
    print("live OK: sys 2604808 sha MATCH; BoardDataFilePath ascii x1 [0x1f65a5] utf16 x1 [0x1df8f0]; "
          "BoardDataFileName ascii x2 [0x1f65dd,0x1f7838] utf16 x1 [0x1df8c8]; "
          "per-hit runs 8+8+5+5+4, deduped 21 exact; adjacency exact per hit")

AUDIT_TOKENS = ["BOARDDATA-NAMES-NAMED", SYS_SHA, "2604808",
 "0x1f65a5", "0x1df8f0", "0x1f65dd", "0x1f7838", "0x1df8c8",
 "0x1df858", "0x1df870", "0x1df888", "0x1df8b8", "0x1df8f0", "0x1df918", "0x1df930", "0x1df948", "0x1df960",
 "0x1f6528", "0x1f6558", "0x1f6588", "0x1f65c0", "0x1f65f8", "0x1f6628", "0x1f6648",
 "0x1f77d8", "0x1f7818", "0x1f7870", "0x1f6615", "0x1f66e1",
 "UTF16:`NaNMaxReqs`", "UTF16:`FWFileName`", "UTF16:`BoardDataCtlFileName`", "bdwlctl.bin",
 "UTF16:`BoardDataFileName`", "UTF16:`BoardDataFilePath`", "UTF16:`LoadDppBDF`",
 "UTF16:`MacLocation`", "UTF16:`DBFileName`", "data.msc",
 "%s: scn->FWFileName add default PATH %s", "%s: scn->FWFileName path+nameFromRegKey %s",
 "%s: len=%d pMpRegParameters->BoardDataFilePath %s",
 "%s: len=%d pMpRegParameters->BoardDataFileName %s",
 "%s: len=%d pMpRegParameters->MacLocation %s",
 "%s: boarddata_Path+Name %s", "macaddress.txt",
 "%s: Cached board data file found! Buffer = %p, Len = %d",
 "%s: no Board data file defined",
 "BoarddataFileName registry exist failed,  get from DPP",
 r"\SystemRoot\System32\drivers\qca61x4.bin",
 "BoarddataFileName", "pMpRegParameters", "scn->FWFileName", "boarddata_Path+Name",
 "vendor/drivers/Drivers/WLAN/qcwlan7150.sys"]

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
            (TMP / "BOARDDATA1-AUDIT-seed.md").write_text(
                AUDIT.read_text(errors="replace").replace(
                    "BOARDDATA-NAMES-NAMED", "BOARDDATA-ZZZZZZZ-NAMES-NAMED"))
            check_audit(TMP / "BOARDDATA1-AUDIT-seed.md")  # must FAIL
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
