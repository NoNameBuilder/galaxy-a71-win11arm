#!/usr/bin/env python3
"""FWFILENAME1 harness: FWFileName census in qcwlan7150.sys (stdlib only)."""
import hashlib, pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "FWFILENAME1-AUDIT.md"
TMP = ROOT / "tmp" / "phase-fwfilename1"
SYS = "vendor/drivers/Drivers/WLAN/qcwlan7150.sys"
SYS_SHA = "d0633f09a647274126d325a5b3d71d1ec248baa9f20fcf23c78f248a43cc3c16"
FW_ASCII = [0x1f6531, 0x1f6561]
FW_UTF16 = [0x1df870]
FIRST_FW = 0x1df870
BDWLAN_ASCII = [0x1f7925]
BDWLAN_UTF16 = [0x1cdf1c, 0x1cdf3c]
WLAN_ASCII = []
WLAN_UTF16 = []
# hit offset -> exact interior runs (offset, text); UTF16: prefix = UTF-16LE run
RUNS = {
 0x1df870: [(0x1df7f8, "UTF16:txThrottlingWindowsLevel4"),
            (0x1df830, "UTF16:bugcheckInMemLeak"),
            (0x1df858, "UTF16:NaNMaxReqs"),
            (0x1df870, "UTF16:FWFileName"),
            (0x1df888, "UTF16:BoardDataCtlFileName"),
            (0x1df8b8, "bdwlctl.bin"),
            (0x1df8c8, "UTF16:BoardDataFileName")],
 0x1f6531: [(0x1f64c0, "hif_open failed!"),
            (0x1f64d8, "UTF16:IoGetDriverDirectory"),
            (0x1f6508, "\\SystemRoot\\System32\\drivers\\"),
            (0x1f6528, "%s: scn->FWFileName add default PATH %s"),
            (0x1f6558, "%s: scn->FWFileName path+nameFromRegKey %s")],
 0x1f6561: [(0x1f64e2, "UTF16:DriverDirectory"),
            (0x1f6508, "\\SystemRoot\\System32\\drivers\\"),
            (0x1f6528, "%s: scn->FWFileName add default PATH %s"),
            (0x1f6558, "%s: scn->FWFileName path+nameFromRegKey %s"),
            (0x1f6588, "%s: len=%d pMpRegParameters->BoardDataFilePath %s")],
}
# per-hit adjacency over full +-128B slice: token -> (ascii CI offsets, utf16le CI offsets)
ADJ_TOKENS = [b"bdwlan", b"wlanmdsp", b".bin"]
ADJ = {
 0x1df870: {b"bdwlan": ([], []), b"wlanmdsp": ([], []), b".bin": ([0x1df8bf], [])},
 0x1f6531: {b"bdwlan": ([], []), b"wlanmdsp": ([], []), b".bin": ([], [])},
 0x1f6561: {b"bdwlan": ([], []), b"wlanmdsp": ([], []), b".bin": ([], [])},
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
    assert offsets(sb, b"FWFileName") == FW_ASCII, "FWFileName ascii offsets"
    assert offsets(sb, "FWFileName".encode("utf-16le")) == FW_UTF16, "FWFileName utf16 offsets"
    assert len(FW_ASCII) + len(FW_UTF16) == 3 and len(FW_ASCII) + len(FW_UTF16) <= 6, "hit cap"
    assert min(FW_ASCII + FW_UTF16) == FIRST_FW, "first FW pooled hit"
    for x in FW_ASCII:
        assert sb[x:x+10] == b"FWFileName", f"exact case ascii @{x:#x}"
    assert sb[FIRST_FW:FIRST_FW+20] == "FWFileName".encode("utf-16le"), "exact case utf16"
    # whole-file firmware-name census + nearest distances to first FW hit
    assert offsets(sb, b"bdwlan") == BDWLAN_ASCII, "bdwlan ascii offsets"
    assert offsets(sb, "bdwlan".encode("utf-16le")) == BDWLAN_UTF16, "bdwlan utf16 offsets"
    assert offsets(sb, b"wlanmdsp") == WLAN_ASCII, "wlanmdsp ascii offsets"
    assert offsets(sb, "wlanmdsp".encode("utf-16le")) == WLAN_UTF16, "wlanmdsp utf16 offsets"
    pooled = sorted(BDWLAN_ASCII + BDWLAN_UTF16)
    nearest = min(pooled, key=lambda x: abs(x - FIRST_FW))
    assert nearest == 0x1cdf3c and abs(nearest - FIRST_FW) == 71988, "bdwlan pooled nearest"
    nearest_a = min(BDWLAN_ASCII, key=lambda x: abs(x - FIRST_FW))
    assert nearest_a == 0x1f7925 and abs(nearest_a - FIRST_FW) == 98485, "bdwlan ascii nearest"
    # bdwlan containing runs
    run_a = rb"\SystemRoot\System32\DRIVERS\bdwlan30.bin"
    assert sb[0x1f7908:0x1f7908 + len(run_a)] == run_a and 0x1f7925 - 0x1f7908 == 29, "bdwlan ascii run"
    assert sb[0x1cdf18:0x1cdf18 + 26].decode("utf-16le") == "%sbdwlanu.b%s", "bdwlan utf16 run1"
    assert sb[0x1cdf38:0x1cdf38 + 24].decode("utf-16le") == "%sbdwlan.b%s", "bdwlan utf16 run2"
    distinct = set()
    for off, exp in RUNS.items():
        got = interior_runs(sb, off)
        assert got == exp, f"runs @0x{off:x}: {got!r}"
        distinct.update(got)
        for tok in ADJ_TOKENS:
            got_adj = (slice_offsets(sb, off, tok),
                       slice_offsets(sb, off, tok.decode().encode("utf-16le")))
            assert got_adj == ADJ[off][tok], f"adjacency @0x{off:x} {tok!r}: {got_adj!r}"
    assert len(distinct) == 14 and len(distinct) <= 25, f"deduped run total {len(distinct)}"
    print("live OK: sys 2604808 sha MATCH; FWFileName ascii x2 [0x1f6531,0x1f6561] "
          "utf16 x1 [0x1df870]; bdwlan pooled x3 nearest 0x1cdf3c dist 71988; "
          "wlanmdsp x0; per-hit runs 7+5+5, deduped 14 exact; adjacency exact per hit")

AUDIT_TOKENS = ["FWFILENAME-HITS-NAMED", SYS_SHA, "2604808",
 "0x1f6531", "0x1f6561", "0x1df870",
 "0x1df7f8", "0x1df830", "0x1df858", "0x1df888", "0x1df8b8", "0x1df8c8",
 "0x1f64c0", "0x1f64d8", "0x1f64e2", "0x1f6508", "0x1f6528", "0x1f6558", "0x1f6588", "0x1f65c0",
 "0x1f7925", "0x1cdf1c", "0x1cdf3c", "0x1f7908", "0x1cdf18", "0x1cdf38", "0x1df8f0",
 "71988", "0x11934", "98485", "0x180b5", "0x48",
 "UTF16:`txThrottlingWindowsLevel4`", "UTF16:`bugcheckInMemLeak`",
 "UTF16:`NaNMaxReqs`", "UTF16:`FWFileName`", "UTF16:`BoardDataCtlFileName`",
 "bdwlctl.bin", "UTF16:`BoardDataFileName`", "UTF16:`BoardDataFilePath`",
 "UTF16:`IoGetDriverDirectory`", "UTF16:`DriverDirectory`",
 "hif_open failed!", "\\SystemRoot\\System32\\drivers\\",
 "%s: scn->FWFileName add default PATH %s",
 "%s: scn->FWFileName path+nameFromRegKey %s",
 "%s: len=%d pMpRegParameters->BoardDataFilePath %s",
 r"\SystemRoot\System32\DRIVERS\bdwlan30.bin",
 "UTF16:`%sbdwlanu.b%s`", "UTF16:`%sbdwlan.b%s`",
 "bdwlan", "wlanmdsp", ".bin", "scn->FWFileName",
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
            (TMP / "FWFILENAME1-AUDIT-seed.md").write_text(
                AUDIT.read_text(errors="replace").replace(
                    "FWFILENAME-HITS-NAMED", "FWFILENAME-ZZZZZZZ-HITS-NAMED"))
            check_audit(TMP / "FWFILENAME1-AUDIT-seed.md")  # must FAIL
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
