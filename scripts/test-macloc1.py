#!/usr/bin/env python3
"""MACLOC1 harness: MacLocation token census in qcwlan7150.sys (stdlib only)."""
import hashlib, pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "MACLOC1-AUDIT.md"
TMP = ROOT / "tmp" / "phase-macloc1"
SYS = "vendor/drivers/Drivers/WLAN/qcwlan7150.sys"
SYS_SHA = "d0633f09a647274126d325a5b3d71d1ec248baa9f20fcf23c78f248a43cc3c16"
HITS_ASCII = [0x1f6615, 0x1f6664, 0x1f668c]
HITS_UTF16 = [0x1df930]
# hit offset -> exact interior runs (offset, text); UTF16: prefix = UTF-16LE run
RUNS = {
 0x1df930: [(0x1df8b8, "bdwlctl.bin"), (0x1df8c8, "UTF16:BoardDataFileName"),
            (0x1df8f0, "UTF16:BoardDataFilePath"), (0x1df918, "UTF16:LoadDppBDF"),
            (0x1df930, "UTF16:MacLocation"), (0x1df948, "UTF16:DBFileName"),
            (0x1df960, "data.msc"), (0x1df970, "UTF16:D3TimingOpEnable")],
 0x1f6615: [(0x1f65c0, "%s: len=%d pMpRegParameters->BoardDataFileName %s"),
            (0x1f65f8, "%s: len=%d pMpRegParameters->MacLocation %s"),
            (0x1f6628, "%s: boarddata_Path+Name %s"), (0x1f6648, "macaddress.txt"),
            (0x1f6658, "%s: Not get MacLocationPath From RegPath ")],
 0x1f6664: [(0x1f65f8, "%s: len=%d pMpRegParameters->MacLocation %s"),
            (0x1f6628, "%s: boarddata_Path+Name %s"), (0x1f6648, "macaddress.txt"),
            (0x1f6658, "%s: Not get MacLocationPath From RegPath "),
            (0x1f6688, "%s: MacLocationPathName %s"), (0x1f66a8, "%s: alloc fail"),
            (0x1f66b8, "%s: Wstring to Mstring fail")],
 0x1f668c: [(0x1f6628, "%s: boarddata_Path+Name %s"), (0x1f6648, "macaddress.txt"),
            (0x1f6658, "%s: Not get MacLocationPath From RegPath "),
            (0x1f6688, "%s: MacLocationPathName %s"), (0x1f66a8, "%s: alloc fail"),
            (0x1f66b8, "%s: Wstring to Mstring fail"),
            (0x1f66d8, "%s: scn->DBFileName add default PATH %s")],
}
# per-hit adjacency over full +-128B slice: token -> (ascii CI offsets, utf16le CI offsets)
ADJ_TOKENS = [b"data.msc", b"DBFileName", b"BoardDataFilePath"]
ADJ = {
 0x1df930: {b"data.msc": ([0x1df960], []), b"DBFileName": ([], [0x1df948]),
            b"BoardDataFilePath": ([], [0x1df8f0])},
 0x1f6615: {b"data.msc": ([], []), b"DBFileName": ([], []),
            b"BoardDataFilePath": ([0x1f65a5], [])},
 0x1f6664: {b"data.msc": ([], []), b"DBFileName": ([], []),
            b"BoardDataFilePath": ([], [])},
 0x1f668c: {b"data.msc": ([], []), b"DBFileName": ([0x1f66e1], []),
            b"BoardDataFilePath": ([], [])},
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
    assert offsets(sb, b"MacLocation") == HITS_ASCII, "MacLocation ascii offsets"
    assert offsets(sb, "MacLocation".encode("utf-16le")) == HITS_UTF16, "MacLocation utf16 offsets"
    assert len(HITS_ASCII) + len(HITS_UTF16) == 4 and len(HITS_ASCII) + len(HITS_UTF16) <= 6, "hit cap"
    distinct = set()
    for off, exp in RUNS.items():
        got = interior_runs(sb, off)
        assert got == exp, f"runs @0x{off:x}: {got!r}"
        distinct.update(got)
        for tok in ADJ_TOKENS:
            got_adj = (slice_offsets(sb, off, tok),
                       slice_offsets(sb, off, tok.decode().encode("utf-16le")))
            assert got_adj == ADJ[off][tok], f"adjacency @0x{off:x} {tok!r}: {got_adj!r}"
    assert len(distinct) == 17 and len(distinct) <= 25, f"deduped run total {len(distinct)}"
    print("live OK: sys 2604808 sha MATCH; MacLocation ascii x3 [0x1f6615,0x1f6664,0x1f668c] "
          "utf16 x1 [0x1df930]; per-hit runs 8+5+7+7, deduped 17 exact; adjacency exact per hit")

AUDIT_TOKENS = ["MACLOC-HITS-NAMED", SYS_SHA, "2604808",
 "0x1f6615", "0x1f6664", "0x1f668c", "0x1df930",
 "0x1df8b8", "0x1df8c8", "0x1df8f0", "0x1df918", "0x1df948", "0x1df960", "0x1df970",
 "0x1f65c0", "0x1f65f8", "0x1f6628", "0x1f6648", "0x1f6658", "0x1f6688", "0x1f66a8",
 "0x1f66b8", "0x1f66d8", "0x1f65a5", "0x1f66e1", "0x1f6588",
 "bdwlctl.bin", "UTF16:`BoardDataFileName`", "UTF16:`BoardDataFilePath`",
 "UTF16:`LoadDppBDF`", "UTF16:`MacLocation`", "UTF16:`DBFileName`", "data.msc",
 "UTF16:`D3TimingOpEnable`",
 "%s: len=%d pMpRegParameters->BoardDataFileName %s",
 "%s: len=%d pMpRegParameters->MacLocation %s",
 "%s: len=%d pMpRegParameters->BoardDataFilePath %s",
 "%s: boarddata_Path+Name %s", "macaddress.txt",
 "%s: Not get MacLocationPath From RegPath ", "%s: MacLocationPathName %s",
 "%s: alloc fail", "%s: Wstring to Mstring fail",
 "%s: scn->DBFileName add default PATH %s",
 "pMpRegParameters", "MacLocationPath", "MacLocationPathName",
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
            (TMP / "MACLOC1-AUDIT-seed.md").write_text(
                AUDIT.read_text(errors="replace").replace(
                    "MACLOC-HITS-NAMED", "MACLOC-ZZZZZZZ-HITS-NAMED"))
            check_audit(TMP / "MACLOC1-AUDIT-seed.md")  # must FAIL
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
