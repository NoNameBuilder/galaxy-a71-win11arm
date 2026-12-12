#!/usr/bin/env python3
"""WLANBININF1 harness: INF mention census, 12 driver .bin names (stdlib only)."""
import os, shutil, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "WLANBININF1-AUDIT.md")
TMP = os.path.join(ROOT, "tmp", "phase-wlanbininf1")

DIRS = ["vendor/drivers/Drivers/WLAN",
        "vendor/drivers/Drivers/Subsystems/CombinedSubsystem",
        "vendor/drivers/Extensions/HexagonLoader",
        "vendor/drivers/Drivers/SOC/HexagonLoader"]
DIR_COUNTS = {DIRS[0]: 6, DIRS[1]: 4, DIRS[2]: 2, DIRS[3]: 4}
INFS = ["vendor/drivers/Drivers/WLAN/qcwlan7150.inf",
        "vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf",
        "vendor/drivers/Extensions/HexagonLoader/qcpilEXT7150.inf",
        "vendor/drivers/Drivers/SOC/HexagonLoader/qcpil7150.inf"]
INF_SIZES = {INFS[0]: 28484, INFS[1]: 41340, INFS[2]: 4360, INFS[3]: 12706}
NAMES = ["bdwlctl.bin", "codeswap.bin", "otp.bin", "otp_AR9888v1.bin",
         "otp_AR9888v2.bin", "otp_AR6320.bin", "utf_4100016c.bin",
         "utf.bin", "qca61x4.bin", "fakeBoardData_AR6320.bin",
         "qwlan30.bin", "bdwlan30.bin"]
STEM = "wlfw_cal"
# Live actuals (all zero). Per-INF order follows INFS above.
EXPECTED_PER_INF = {n: [0, 0, 0, 0] for n in NAMES}
EXPECTED_STEM_PER_INF = [0, 0, 0, 0]
HIT_LINE_CAP = 20

def check_live():
    # Scope census: dir file counts 6+4+2+4=16, exactly 4 *.inf (CI suffix).
    found_infs = []
    for d in DIRS:
        count = 0
        for dp, dns, fns in os.walk(os.path.join(ROOT, d)):
            dns.sort()
            for fn in sorted(fns):
                count += 1
                if fn.lower().endswith(".inf"):
                    found_infs.append(os.path.relpath(
                        os.path.join(dp, fn), ROOT).replace(os.sep, "/"))
        assert count == DIR_COUNTS[d], f"{d} count {count} != {DIR_COUNTS[d]}"
    assert sorted(found_infs) == sorted(INFS), f"INF set mismatch: {sorted(found_infs)}"

    per_inf = {n: [] for n in NAMES}
    stem_per_inf, hit_lines, bin_lines = [], [], []
    for rel in INFS:
        path = os.path.join(ROOT, rel)
        assert os.path.getsize(path) == INF_SIZES[rel], f"{rel} size"
        raw = open(path, "rb").read()
        assert raw[:2] == b"\xff\xfe", f"{rel} BOM FF FE expected"
        lines = raw.decode("utf-16").splitlines()
        low_text = "\n".join(lines).lower()
        for n in NAMES:
            per_inf[n].append(low_text.count(n.lower()))
            for i, ln in enumerate(lines, 1):
                if n.lower() in ln.lower():
                    hit_lines.append((rel, i, ln))
        stem_per_inf.append(low_text.count(STEM))
        for i, ln in enumerate(lines, 1):
            if ".bin" in ln.lower():
                sec = "?"
                for j in range(i - 2, -1, -1):
                    if lines[j].strip().startswith("["):
                        sec = f"{lines[j].strip()} @{j + 1}"
                        break
                bin_lines.append((rel, i, ln, sec))
    assert per_inf == EXPECTED_PER_INF, f"per-name per-INF actuals mismatch: {per_inf}"
    assert stem_per_inf == EXPECTED_STEM_PER_INF, f"wlfw_cal actuals mismatch: {stem_per_inf}"
    assert len(hit_lines) <= HIT_LINE_CAP, f"hit lines {len(hit_lines)} > cap 20"
    assert hit_lines == [], f"expected 0 hit lines, got {hit_lines}"
    # Positive control: only .bin lines in scope are the 2 bdwlan.bin lines.
    assert bin_lines == [
        ("vendor/drivers/Drivers/WLAN/qcwlan7150.inf", 125, "bdwlan.bin = 1,", "[SourceDisksFiles] @119"),
        ("vendor/drivers/Drivers/WLAN/qcwlan7150.inf", 151, "bdwlan.bin", "[bdwlanFiles] @148"),
    ], f".bin control lines mismatch: {bin_lines}"
    print("live OK: scopes 6+4+2+4=16 files, 4 INF (utf-16 BOM each); "
          "12 names INF-ABSENT x0 (0/0/0/0 per INF), wlfw_cal stem x0, "
          "hit lines 0/20; control bdwlan.bin :125/:151 only .bin lines")

AUDIT_TOKENS = ["WLANBININF-MENTIONS-NAMED", "INF-ABSENT", "FORMAT-ONLY",
  "6+4+2+4 = 16", "0/20 cap used",
  "vendor/drivers/Drivers/WLAN/", "vendor/drivers/Drivers/Subsystems/CombinedSubsystem/",
  "vendor/drivers/Extensions/HexagonLoader/", "vendor/drivers/Drivers/SOC/HexagonLoader/",
  "vendor/drivers/Drivers/WLAN/qcwlan7150.inf", "vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf",
  "vendor/drivers/Extensions/HexagonLoader/qcpilEXT7150.inf", "vendor/drivers/Drivers/SOC/HexagonLoader/qcpil7150.inf",
  'decode("utf-16")', "28484", "41340", "4360", "12706",
  "`bdwlctl.bin`", "`codeswap.bin`", "`otp.bin`", "`otp_AR9888v1.bin`",
  "`otp_AR9888v2.bin`", "`otp_AR6320.bin`", "`utf_4100016c.bin`", "`utf.bin`",
  "`qca61x4.bin`", "`fakeBoardData_AR6320.bin`", "`qwlan30.bin`", "`bdwlan30.bin`",
  "`%swlfw_cal_%02d.bin`", "`wlfw_cal`",
  "0x1df8b8", "0x1df8bf", "0x1f74d0", "0x1f74d8", "0x1f7630", "0x1f7633",
  "0x1f7638", "0x1f7644", "0x1f7650", "0x1f765c", "0x1f7668", "0x1f7672",
  "0x1f7710", "0x1f771c", "0x1f7728", "0x1f772b", "0x1f788d", "0x1f7894",
  "0x1f78bd", "0x1f78d1", "0x1f78f5", "0x1f78fc", "0x1f7925", "0x1f792d",
  "0x1cdc80", "0x1cdc9e",
  "bdwlan.bin = 1,", "[SourceDisksFiles]", "[bdwlanFiles]", "@119", "@148"]

def check_audit(path):
    with open(path, errors="replace") as fh:
        t = fh.read()
    for tok in AUDIT_TOKENS:
        assert tok in t, f"audit token missing: {tok!r}"
    assert t.count("INF-ABSENT ×0") >= 12, "per-name INF-ABSENT x0 rows"

def main():
    seed = "--seed" in sys.argv
    try:
        check_live()
        if seed:
            os.makedirs(TMP, exist_ok=True)
            with open(AUDIT, errors="replace") as fh:
                flipped = fh.read().replace(
                    "WLANBININF-MENTIONS-NAMED", "WLANBININF-ZZZZZZZ-MENTIONS-NAMED")
            with open(os.path.join(TMP, "WLANBININF1-AUDIT-seed.md"), "w") as fh:
                fh.write(flipped)
            check_audit(os.path.join(TMP, "WLANBININF1-AUDIT-seed.md"))  # must FAIL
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
