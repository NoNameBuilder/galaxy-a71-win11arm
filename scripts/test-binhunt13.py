#!/usr/bin/env python3
"""BINHUNT13 harness: scoped wifi name hunt, 13 .bin names (stdlib os.walk only)."""
import os, shutil, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "BINHUNT13_1-AUDIT.md")
TMP = os.path.join(ROOT, "tmp", "phase-binhunt13")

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

NAMES = ["bdwlctl.bin", "codeswap.bin", "otp.bin", "otp_AR9888v1.bin",
         "otp_AR9888v2.bin", "otp_AR6320.bin", "utf_4100016c.bin",
         "utf.bin", "qca61x4.bin", "fakeBoardData_AR6320.bin",
         "qwlan30.bin", "bdwlan30.bin"]
FORMAT_NAME = "%swlfw_cal_%02d.bin"
# Live actuals from the walk (all zero in the 4 scopes / 16 files).
EXPECTED_FOUND = {n: [] for n in NAMES}

def check_live():
    low2name = {n.lower(): n for n in NAMES}
    found = {n: [] for n in NAMES}
    stem_otp, stem_wlfw, rels, sizes = [], [], [], {}
    for d in DIRS:
        count = 0
        for dp, dns, fns in os.walk(os.path.join(ROOT, d)):
            dns.sort()
            for fn in sorted(fns):
                count += 1
                fp = os.path.join(dp, fn)
                rel = os.path.relpath(fp, ROOT).replace(os.sep, "/")
                rels.append(rel)
                sizes[rel] = os.path.getsize(fp)
                low = fn.lower()
                if low in low2name:
                    found[low2name[low]].append((rel, sizes[rel]))
                if low.startswith("otp"):
                    stem_otp.append(rel)
                if low.startswith("wlfw"):
                    stem_wlfw.append(rel)
        assert count == DIR_COUNTS[d], f"{d} count {count} != {DIR_COUNTS[d]}"
    assert len(rels) == 16, f"scope total {len(rels)} != 16"
    assert sorted(rels) == sorted(FILES), f"scope 16 relpaths {sorted(rels)}"
    for n in NAMES:
        assert len(found[n]) <= 3, f"{n} rows >3 cap"
    assert found == EXPECTED_FOUND, f"per-name ZERO actuals mismatch: {found}"
    assert stem_otp == [], f"otp-prefix x0 expected, got {stem_otp}"
    assert stem_wlfw == [], f"wlfw-prefix x0 expected, got {stem_wlfw}"
    assert sizes["vendor/drivers/Drivers/WLAN/bdwlan.bin"] == 26328, "bdwlan.bin context"
    print("live OK: scopes 6+4+2+4=16 files; 12 literal names ZERO x0 each "
          "(bdwlctl/codeswap/otp*/utf*/qca61x4/fakeBoardData/qwlan30/bdwlan30); "
          "stem otp x0 wlfw x0; bdwlan.bin 26328 context")

AUDIT_TOKENS = ["BINHUNT13-RESULTS-NAMED", "NOT-ON-DISK", "FORMAT-ONLY",
 "NO-LITERAL", "ZERO x0", "6+4+2+4 = 16", "**16**", "26328",
 "vendor/drivers/Drivers/WLAN/", "vendor/drivers/Drivers/Subsystems/CombinedSubsystem/",
 "vendor/drivers/Extensions/HexagonLoader/", "vendor/drivers/Drivers/SOC/HexagonLoader/",
 "`bdwlctl.bin`", "`codeswap.bin`", "`otp.bin`", "`otp_AR9888v1.bin`",
 "`otp_AR9888v2.bin`", "`otp_AR6320.bin`", "`utf_4100016c.bin`", "`utf.bin`",
 "`qca61x4.bin`", "`fakeBoardData_AR6320.bin`", "`qwlan30.bin`", "`bdwlan30.bin`",
 "`%swlfw_cal_%02d.bin`",
 "0x1df8b8", "0x1df8bf", "0x1f74d0", "0x1f74d8", "0x1f7630", "0x1f7633",
 "0x1f7638", "0x1f7644", "0x1f7650", "0x1f765c", "0x1f7668", "0x1f7672",
 "0x1f7710", "0x1f771c", "0x1f7728", "0x1f772b", "0x1f788d", "0x1f7894",
 "0x1f78bd", "0x1f78d1", "0x1f78f5", "0x1f78fc", "0x1f7925", "0x1f792d",
 "0x1cdc80", "0x1cdc9e", "0x1f7870", "0x1f78a0", "0x1f78d8", "0x1f7908",
 "`otp`", "`wlfw`"]

def check_audit(path):
    with open(path, errors="replace") as fh:
        t = fh.read()
    for tok in AUDIT_TOKENS:
        assert tok in t, f"audit token missing: {tok!r}"
    assert FORMAT_NAME not in [n for n in NAMES], "format name must stay NO-LITERAL"

def main():
    seed = "--seed" in sys.argv
    try:
        check_live()
        if seed:
            os.makedirs(TMP, exist_ok=True)
            with open(AUDIT, errors="replace") as fh:
                flipped = fh.read().replace(
                    "BINHUNT13-RESULTS-NAMED", "BINHUNT13-ZZZZZZZ-RESULTS-NAMED")
            with open(os.path.join(TMP, "BINHUNT13_1-AUDIT-seed.md"), "w") as fh:
                fh.write(flipped)
            check_audit(os.path.join(TMP, "BINHUNT13_1-AUDIT-seed.md"))  # must FAIL
            print("FAIL unexpected: seed passed"); return 1
        assert not os.path.exists(TMP), "scratch absent pre-PASS"
        check_audit(AUDIT)
        print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
