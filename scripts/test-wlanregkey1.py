#!/usr/bin/env python3
"""WLANREGKEY1 harness: registry key paths in qcwlan7150.sys (stdlib only)."""
import hashlib, pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "WLANREGKEY1-AUDIT.md"
TMP = ROOT / "tmp" / "phase-wlanregkey1"
SYS = "vendor/drivers/Drivers/WLAN/qcwlan7150.sys"
SYS_SHA = "d0633f09a647274126d325a5b3d71d1ec248baa9f20fcf23c78f248a43cc3c16"
HITS = [0x1f66e1, 0x1f6711]
API = [b"RtlQueryRegistry", b"ZwOpenKey", b"RegQuery", b"RtlReadRegistry"]
# hit offset -> exact interior runs (offset, text); UTF16: prefix = UTF-16LE run
RUNS = {
 0x1f66e1: [(0x1f65f8, "%s: len=%d pMpRegParameters->MacLocation %s"),
            (0x1f6628, "%s: boarddata_Path+Name %s"), (0x1f6648, "macaddress.txt"),
            (0x1f6658, "%s: Not get MacLocationPath From RegPath "),
            (0x1f6688, "%s: MacLocationPathName %s"), (0x1f66a8, "%s: alloc fail"),
            (0x1f66b8, "%s: Wstring to Mstring fail"),
            (0x1f66d8, "%s: scn->DBFileName add default PATH %s"),
            (0x1f6708, "%s: scn->DBFileName path+nameFromRegKey %s"),
            (0x1f6738, "get_macaddress_from_DPP "),
            (0x1f6760, "wait too long time: %llu us for pending frames : %d, loop= %d."),
            (0x1f67a0, "ol_ath_suspend"),
            (0x1f67b0, "%s: return without suspend adapter in rejuvenate")],
 0x1f6711: [(0x1f6628, "%s: boarddata_Path+Name %s"), (0x1f6648, "macaddress.txt"),
            (0x1f6658, "%s: Not get MacLocationPath From RegPath "),
            (0x1f6688, "%s: MacLocationPathName %s"), (0x1f66a8, "%s: alloc fail"),
            (0x1f66b8, "%s: Wstring to Mstring fail"),
            (0x1f66d8, "%s: scn->DBFileName add default PATH %s"),
            (0x1f6708, "%s: scn->DBFileName path+nameFromRegKey %s"),
            (0x1f6738, "get_macaddress_from_DPP "),
            (0x1f6760, "wait too long time: %llu us for pending frames : %d, loop= %d."),
            (0x1f67a0, "ol_ath_suspend"),
            (0x1f67b0, "%s: return without suspend adapter in rejuvenate"),
            (0x1f67e8, "non-WoW")],
}
# per-hit path-class counts over full slice: (Parameters, CurrentControlSet,
# Services, backslash) with ASCII-CI + UTF16-CI summed for the name tokens
PATHCLASS = {0x1f66e1: (1, 0, 0, 0), 0x1f6711: (0, 0, 0, 0)}

def offsets(b, pat):
    lb, lp, out, i = b.lower(), pat.lower(), [], 0
    while (j := lb.find(lp, i)) >= 0:
        out.append(j); i = j + 1
    return out

def interior_runs(b, off):
    s, e, out = off - 256, off + 256, []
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
    assert offsets(sb, b"DBFileName") == HITS, "DBFileName ascii offsets"
    assert offsets(sb, "DBFileName".encode("utf-16le")) == [0x1df948], "DBFileName utf16 offsets"
    total = 0
    for off, exp in RUNS.items():
        got = interior_runs(sb, off)
        assert got == exp, f"runs @0x{off:x}: {got!r}"
        total += len(got)
        w = sb[off - 256:off + 256]
        counts = tuple(w.lower().count(t.lower()) + w.lower().count(t.decode().lower().encode("utf-16le"))
                       for t in (b"Parameters", b"CurrentControlSet", b"Services"))
        flags = counts + (w.count(b"\\"),)
        assert flags == PATHCLASS[off], f"path-class @0x{off:x}: {flags!r}"
    assert total == 26 and total <= 30, f"run total {total}"
    for tok in API:
        assert offsets(sb, tok) == [], f"Reg-API census {tok!r}"
    print("live OK: sys 2604808 sha MATCH; DBFileName ascii x2 [0x1f66e1,0x1f6711] "
          "utf16 x1 [0x1df948]; 26 interior runs exact; path-class x1/x0/x0/backslash0 "
          "hit1, all-x0 hit2; Reg-API x0 all four")

AUDIT_TOKENS = ["WLANREGKEY-NO-PATH-STRINGS", SYS_SHA, "2604808",
 "0x1f66e1", "0x1f6711", "0x1df948", "0x1f65f8", "0x1f6628", "0x1f6648",
 "0x1f6658", "0x1f6688", "0x1f66a8", "0x1f66b8", "0x1f66d8", "0x1f6708",
 "0x1f6738", "0x1f6760", "0x1f67a0", "0x1f67b0", "0x1f67e8", "0x1f6609",
 "0x1f6679", "0x1f6729", "%s: len=%d pMpRegParameters->MacLocation %s",
 "%s: boarddata_Path+Name %s", "macaddress.txt",
 "%s: Not get MacLocationPath From RegPath", "%s: MacLocationPathName %s",
 "%s: alloc fail", "%s: Wstring to Mstring fail",
 "%s: scn->DBFileName add default PATH %s",
 "%s: scn->DBFileName path+nameFromRegKey %s", "get_macaddress_from_DPP",
 "wait too long time: %llu us for pending frames : %d, loop= %d.",
 "ol_ath_suspend", "%s: return without suspend adapter in rejuvenate",
 "non-WoW", "pMpRegParameters", "Parameters", "CurrentControlSet",
 "Services", "RegPath", "RegKey", "RtlQueryRegistry", "ZwOpenKey",
 "RegQuery", "RtlReadRegistry", "vendor/drivers/Drivers/WLAN/qcwlan7150.sys"]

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
            (TMP / "WLANREGKEY1-AUDIT-seed.md").write_text(
                AUDIT.read_text(errors="replace").replace(
                    "WLANREGKEY-NO-PATH-STRINGS", "WLANREGKEY-ZZZZZZZ-NO-PATH-STRINGS"))
            check_audit(TMP / "WLANREGKEY1-AUDIT-seed.md")  # must FAIL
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
