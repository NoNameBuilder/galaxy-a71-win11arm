#!/usr/bin/env python3
"""DATAMSCDB1 harness: DBFileName config source in qcwlan7150.sys (stdlib only)."""
import hashlib, pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "DATAMSCDB1-AUDIT.md"
TMP = ROOT / "tmp" / "phase-datamscdb1"
SYS = "vendor/drivers/Drivers/WLAN/qcwlan7150.sys"
SYS_SHA = "d0633f09a647274126d325a5b3d71d1ec248baa9f20fcf23c78f248a43cc3c16"
PAK, PUK = b"DBFileName", "DBFileName".encode("utf-16le")
PAM, PUM = b"data.msc", "data.msc".encode("utf-16le")
# hit offset -> exact interior runs (offset, text); UTF16: prefix = UTF-16LE run
RUNS = {
 0x1df948: [(0x1df8b8, "bdwlctl.bin"), (0x1df8c8, "UTF16:BoardDataFileName"),
            (0x1df8f0, "UTF16:BoardDataFilePath"), (0x1df918, "UTF16:LoadDppBDF"),
            (0x1df930, "UTF16:MacLocation"), (0x1df948, "UTF16:DBFileName"),
            (0x1df960, "data.msc"), (0x1df970, "UTF16:D3TimingOpEnable"),
            (0x1df998, "UTF16:RxFullOffloadEnable"), (0x1df9c0, "UTF16:enableDMAv3"),
            (0x1df9d8, "UTF16:NumOfMapRegisters")],
 0x1f66e1: [(0x1f6628, "%s: boarddata_Path+Name %s"), (0x1f6648, "macaddress.txt"),
            (0x1f6658, "%s: Not get MacLocationPath From RegPath "),
            (0x1f6688, "%s: MacLocationPathName %s"), (0x1f66a8, "%s: alloc fail"),
            (0x1f66b8, "%s: Wstring to Mstring fail"),
            (0x1f66d8, "%s: scn->DBFileName add default PATH %s"),
            (0x1f6708, "%s: scn->DBFileName path+nameFromRegKey %s"),
            (0x1f6738, "get_macaddress_from_DPP "),
            (0x1f6760, "wait too long time: %llu us for pending frames : %d, loop= %d.")],
 0x1f6711: [(0x1f6658, "%s: Not get MacLocationPath From RegPath "),
            (0x1f6688, "%s: MacLocationPathName %s"), (0x1f66a8, "%s: alloc fail"),
            (0x1f66b8, "%s: Wstring to Mstring fail"),
            (0x1f66d8, "%s: scn->DBFileName add default PATH %s"),
            (0x1f6708, "%s: scn->DBFileName path+nameFromRegKey %s"),
            (0x1f6738, "get_macaddress_from_DPP "),
            (0x1f6760, "wait too long time: %llu us for pending frames : %d, loop= %d."),
            (0x1f67a0, "ol_ath_suspend")],
}
# data.msc in-window flags per hit: (ascii, utf16)
INWIN = {0x1df948: (True, False), 0x1f66e1: (False, False), 0x1f6711: (False, False)}
KEYS = [(0x1df8c8, "BoardDataFileName"), (0x1df8f0, "BoardDataFilePath"),
        (0x1df948, "DBFileName"), (0x1df970, "D3TimingOpEnable"),
        (0x1df998, "RxFullOffloadEnable")]

def offsets(b, pat):
    lb, lp, out, i = b.lower(), pat.lower(), [], 0
    while (j := lb.find(lp, i)) >= 0:
        out.append(j); i = j + 1
    return out

def interior_runs(b, off):
    s, e, out = off - 192, off + 192, []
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
    assert offsets(sb, PAK) == [0x1f66e1, 0x1f6711], "DBFileName ascii offsets"
    assert offsets(sb, PUK) == [0x1df948], "DBFileName utf16 offsets"
    total = 0
    for off, exp in RUNS.items():
        got = interior_runs(sb, off)
        assert got == exp, f"runs @0x{off:x}: {got!r}"
        total += len(got)
        w = sb[off - 192:off + 192].lower()
        flags = (PAM in w, PUM in w)
        assert flags == INWIN[off], f"data.msc in-window @0x{off:x}: {flags!r}"
    assert total == 30 and total <= 30, f"run total {total}"
    got_keys = [(a, t[6:]) for off in RUNS for a, t in interior_runs(sb, off)
                if t.startswith("UTF16:") and t[6:].endswith(("Enable", "Path", "File", "Name"))]
    uniq = sorted(set(got_keys))
    assert uniq == KEYS and len(uniq) <= 15, f"config keys: {uniq!r}"
    print("live OK: sys 2604808 sha MATCH; DBFileName ascii x2 [0x1f66e1,0x1f6711] "
          "utf16 x1 [0x1df948]; 30 interior runs exact; data.msc in-window "
          "Y(ascii-only)/N/N/N; 5 suffixed UTF16 config keys exact")

AUDIT_TOKENS = ["DATAMSCDB-SOURCE-NAMED", SYS_SHA, "2604808",
 "0x1df948", "0x1f66e1", "0x1f6711", "0x1df8c8", "0x1df8f0", "0x1df970", "0x1df998",
 "BoardDataFileName", "BoardDataFilePath", "DBFileName", "D3TimingOpEnable",
 "RxFullOffloadEnable", "enableDMAv3", "NumOfMapRegisters", "LoadDppBDF",
 "MacLocation", "bdwlctl.bin", "data.msc", "%sData.msc",
 "%s: scn->DBFileName add default PATH %s",
 "%s: scn->DBFileName path+nameFromRegKey %s",
 "%s: boarddata_Path+Name %s", "macaddress.txt",
 "%s: Not get MacLocationPath From RegPath", "%s: MacLocationPathName %s",
 "%s: Wstring to Mstring fail", "get_macaddress_from_DPP",
 "wait too long time: %llu us for pending frames : %d, loop= %d.",
 "ol_ath_suspend", "vendor/drivers/Drivers/WLAN/qcwlan7150.sys"]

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
            (TMP / "DATAMSCDB1-AUDIT-seed.md").write_text(
                AUDIT.read_text(errors="replace").replace(
                    "DATAMSCDB-SOURCE-NAMED", "DATAMSCDB-ZZZZZZZ-SOURCE-NAMED"))
            check_audit(TMP / "DATAMSCDB1-AUDIT-seed.md")  # must FAIL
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
