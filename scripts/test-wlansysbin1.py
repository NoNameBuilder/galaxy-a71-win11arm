#!/usr/bin/env python3
"""WLANSYSBIN1 harness: qcwlan7150.sys .bin census + filename extraction (stdlib only)."""
import hashlib, pathlib, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "WLANSYSBIN1-AUDIT.md"
WIFI18 = ROOT / "WIFI18STAGE1-AUDIT.md"
TMP = ROOT / "tmp" / "phase-wlansysbin1"
SYS = "vendor/drivers/Drivers/WLAN/qcwlan7150.sys"
SYS_SHA = "d0633f09a647274126d325a5b3d71d1ec248baa9f20fcf23c78f248a43cc3c16"

# (name_start, dot_offset, filename, full_run_or_None)
ASCII_EXPECTED = [
    (0x1df8b8, 0x1df8bf, "bdwlctl.bin", None),
    (0x1f74d0, 0x1f74d8, "codeswap.bin", None),
    (0x1f7630, 0x1f7633, "otp.bin", None),
    (0x1f7638, 0x1f7644, "otp_AR9888v1.bin", None),
    (0x1f7650, 0x1f765c, "otp_AR9888v2.bin", None),
    (0x1f7668, 0x1f7672, "otp_AR6320.bin", None),
    (0x1f7710, 0x1f771c, "utf_4100016c.bin", None),
    (0x1f7728, 0x1f772b, "utf.bin", None),
    (0x1f788d, 0x1f7894, "qca61x4.bin", "\\SystemRoot\\System32\\drivers\\qca61x4.bin"),
    (0x1f78bd, 0x1f78d1, "fakeBoardData_AR6320.bin", "\\SystemRoot\\System32\\drivers\\fakeBoardData_AR6320.bin"),
    (0x1f78f5, 0x1f78fc, "qwlan30.bin", "\\SystemRoot\\System32\\DRIVERS\\qwlan30.bin"),
    (0x1f7925, 0x1f792d, "bdwlan30.bin", "\\SystemRoot\\System32\\DRIVERS\\bdwlan30.bin"),
]
UTF16_EXPECTED = [(0x1cdc80, 0x1cdc9e, "%swlfw_cal_%02d.bin", None)]
ALLOWED = set(b"ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789_.-%")

def offsets(b, pat):
    lb, lp, out, i = b.lower(), pat.lower(), [], 0
    while (j := lb.find(lp, i)) >= 0:
        out.append(j); i = j + 1
    return out

def ascii_names(b, dots):
    out = []
    for dot in dots:
        s = dot
        while s > 0 and dot - s < 32 and b[s - 1] in ALLOWED:
            s -= 1
        name = b[s:dot].decode("ascii") + b[dot:dot + 4].decode("ascii")
        a = dot
        while a > 0 and 32 <= b[a - 1] <= 126:
            a -= 1
        c = dot + 4
        while c < len(b) and 32 <= b[c] <= 126:
            c += 1
        full = b[a:c].decode("ascii")
        out.append((s, dot, name, None if full == name else full))
    return out

def utf16_names(b, dots):
    out = []
    for dot in dots:
        s, chars = dot, []
        while s >= 2 and dot - s < 32 and b[s - 1] == 0 and 32 <= b[s - 2] <= 126:
            chars.append(chr(b[s - 2])); s -= 2
        name = "".join(reversed(chars)) + ".bin"
        a = dot
        while a >= 2 and b[a - 1] == 0 and 32 <= b[a - 2] <= 126:
            a -= 2
        c = dot + 8
        while c + 1 < len(b) and b[c + 1] == 0 and 32 <= b[c] <= 126:
            c += 2
        full = "".join(chr(b[i]) for i in range(a, c, 2))
        out.append((s, dot, name, None if full == name else full))
    return out

def check_live():
    sb = (ROOT / SYS).read_bytes()
    assert len(sb) == 2604808 and hashlib.sha256(sb).hexdigest() == SYS_SHA, "sys size/sha MATCH"
    adots = offsets(sb, b".bin")
    udots = offsets(sb, ".bin".encode("utf-16le"))
    assert adots == [d for _, d, _, _ in ASCII_EXPECTED], f"ascii dots {adots}"
    assert udots == [0x1cdc9e], f"utf16 dots {udots}"
    assert all(sb[d:d + 4] == b".bin" for d in adots), "ascii exact .bin case"
    assert all(sb[d:d + 8] == ".bin".encode("utf-16le") for d in udots), "utf16 exact .bin case"
    agot = ascii_names(sb, adots)
    assert agot == ASCII_EXPECTED, f"ascii names {agot!r}"
    ugot = utf16_names(sb, udots)
    assert ugot == UTF16_EXPECTED, f"utf16 names {ugot!r}"
    names = [n for _, _, n, _ in agot + ugot]
    assert len(names) == 13 and len(set(names)) == 13, "13 hits 13 distinct"
    # reverse rows: patterns in sys, no literal hits for WIFI18 rows 1/2/4/5 names
    assert sb[0x1cdf38:0x1cdf38 + 24].decode("utf-16le") == "%sbdwlan.b%s", "pattern bdwlan.b"
    assert sb[0x1cdf18:0x1cdf18 + 26].decode("utf-16le") == "%sbdwlanu.b%s", "pattern bdwlanu.b"
    for rev in ("WLANMDSP.MBN", "bdwlan.bin", "regdb.bin", "Data.msc"):
        assert rev.lower() not in [n.lower() for n in names], f"reverse {rev} not literal .bin hit"
    # reconcile vs WIFI18 quotes (text only, no disk walk)
    w18 = WIFI18.read_text(errors="replace").lower()
    assert "bdwlan30.bin" in w18 and "not-on-disk" in w18, "wifi18 bdwlan30 NOT-ON-DISK"
    for n in names:
        if n != "bdwlan30.bin":
            assert n.lower() not in w18, f"wifi18 unmatched {n}"
    for rev in ("wlanmdsp.mbn", "bdwlan.bin", "regdb.bin", "data.msc"):
        assert rev in w18, f"wifi18 reverse token {rev}"
    print("live OK: sys 2604808 sha MATCH; .bin ascii x12 utf16 x1; 13 distinct names exact; "
          "wifi18 matched x1 bdwlan30.bin NOT-ON-DISK, unmatched x12; reverse patterns exact")

AUDIT_TOKENS = ["WLANSYSBIN-NAMES-NAMED", SYS_SHA, "2604808",
  "`bdwlctl.bin`", "`codeswap.bin`", "`otp.bin`", "`otp_AR9888v1.bin`",
  "`otp_AR9888v2.bin`", "`otp_AR6320.bin`", "`utf_4100016c.bin`", "`utf.bin`",
  "`qca61x4.bin`", "`fakeBoardData_AR6320.bin`", "`qwlan30.bin`", "`bdwlan30.bin`",
  "`%swlfw_cal_%02d.bin`", "`WLANMDSP.MBN`", "`bdwlan.bin`", "`regdb.bin`", "`Data.msc`",
  "0x1df8b8", "0x1df8bf", "0x1f74d0", "0x1f74d8", "0x1f7630", "0x1f7633",
  "0x1f7638", "0x1f7644", "0x1f7650", "0x1f765c", "0x1f7668", "0x1f7672",
  "0x1f7710", "0x1f771c", "0x1f7728", "0x1f772b", "0x1f788d", "0x1f7894",
  "0x1f78bd", "0x1f78d1", "0x1f78f5", "0x1f78fc", "0x1f7925", "0x1f792d",
  "0x1cdc80", "0x1cdc9e", "0x1cdf38", "0x1cdf18", "0x1f7908", "0x1f7870",
  "0x1f78a0", "0x1f78d8",
  "\\SystemRoot\\System32\\drivers\\qca61x4.bin",
  "\\SystemRoot\\System32\\drivers\\fakeBoardData_AR6320.bin",
  "\\SystemRoot\\System32\\DRIVERS\\qwlan30.bin",
  "\\SystemRoot\\System32\\DRIVERS\\bdwlan30.bin",
  "%sbdwlan.b%s", "%sbdwlanu.b%s",
  "ASCII x12", "UTF-16LE x1", "pooled distinct = 13", "UNMATCHED vs WIFI18",
  "Matched: 1", "FOUND via WIFI18 among distinct names: x0"]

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
            (TMP / "WLANSYSBIN1-AUDIT-seed.md").write_text(
                AUDIT.read_text(errors="replace").replace(
                    "WLANSYSBIN-NAMES-NAMED", "WLANSYSBIN-ZZZZZZZ-NAMES-NAMED"))
            check_audit(TMP / "WLANSYSBIN1-AUDIT-seed.md")  # must FAIL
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
