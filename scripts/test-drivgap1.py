#!/usr/bin/env python3
"""DRIVGAP1 harness: audit tokens + live vendor INF re-scan spot-checks.
Spot-checks: QCOM2466 (primary unbound) must have 0 INF files live;
STFT556A control must be found in fingertips INF live.
Seed: flip count token 112 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "DRIVGAP1-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-drivgap1")
SIZE_TOKEN = "112"
SIZE_FLIPPED = "113"
TOKENS = ['UNBOUND_SCOPE_COUNT 12', 'UNBOUND_HID_DISTINCT 5', 'INF-FOUND-MISSED_COUNT 0', 'NO-INF-ANYWHERE_COUNT 5', 'AMBIGUOUS_COUNT 0', 'INF_SCANNED_COUNT 112', 'VENDOR_DRIVERS_INF_COUNT 110', 'DWC3_HOST_INF_COUNT 2', 'SEC07150_LINES 20', 'SEC07150_FILES 12', 'NEEDS-EXTERNAL-PROVEN 0', '74+12+3+6=95', '95-89=6', '89-72=17', '12-5=7', '110+2=112', '112-110=2', 'ACPI0007', 'ACPI000E', 'ACPI000C', 'ACPI0011', 'QCOM2466', 'PNP0D40', 'STFT556A', 'TAS256X', 'QCOM24A5', 'DEV_2466', 'DEV_24A5', 'TAS256', 'ACPI\\PNP0D40', 'ACPI\\STFT556A', '%DeviceDesc% = FingerTipS556A, ACPI\\STFT556A', 'vendor/drivers/fingertips556a/FingerTipS556A.inf', 'INF-FOUND-MISSED', 'NO-INF-ANYWHERE', 'AMBIGUOUS', 'FOUND-KNOWN', 'inbox-expected', 'needs-external-driver 0', 'HidInterrupt.sys', 'sdhc.inx', 'sdhc.sys', 'QWLN', 'VENUS', 'MODEM', 'SLPI', 'GFXSUC', 'MBA', 'acpi/DEVSWEEP-AUDIT.md', 'acpi/INBOX12-AUDIT.md', 'acpi/PILWIN-AUDIT.md', 'acpi/merged8/a71-merged8.dsl', 'bound 74']
REGEX_TOKENS = [
    r"UNBOUND_SCOPE_COUNT %d(?!\d)" % 12,
    r"UNBOUND_HID_DISTINCT %d(?!\d)" % 5,
    r"INF_SCANNED_COUNT %d(?!\d)" % 112,
    r"VENDOR_DRIVERS_INF_COUNT %d(?!\d)" % 110,
    r"DWC3_HOST_INF_COUNT %d(?!\d)" % 2,
    r"SEC07150_LINES %d(?!\d)" % 20,
    r"SEC07150_FILES %d(?!\d)" % 12,
    r"INF-FOUND-MISSED_COUNT %d(?!\d)" % 0,
    r"NO-INF-ANYWHERE_COUNT %d(?!\d)" % 5,
    r"AMBIGUOUS_COUNT %d(?!\d)" % 0,
]
def check(path):
    text = open(path, encoding="utf-8", errors="replace").read()
    fails = [t for t in TOKENS if t not in text]
    for pat in REGEX_TOKENS:
        if not re.search(pat, text):
            fails.append(pat)
    return list(dict.fromkeys(fails))
def decode(p):
    b = open(p, "rb").read()
    for enc in ("utf-16", "utf-8-sig", "utf-8"):
        try:
            t = b.decode(enc)
            if "\x00" not in t:
                return t
            if t.count("\x00") < len(t) // 100:
                return t
        except Exception:
            pass
    return b.decode("latin-1", "replace")
def live_fails():
    fails = []
    vendor = os.path.join(ROOT, "vendor")
    infs = []
    for dp, dn, fn in os.walk(vendor):
        for f in fn:
            if f.lower().endswith(".inf"):
                infs.append(os.path.join(dp, f))
    if len(infs) != 112:
        fails.append(f"vendor INF count {len(infs)} != 112")
    qcom_files = []
    stft_files = []
    for p in infs:
        t = decode(p).lower()
        if "qcom2466" in t or "dev_2466" in t:
            qcom_files.append(os.path.relpath(p, ROOT))
        if "stft556a" in t:
            stft_files.append(os.path.relpath(p, ROOT))
    if qcom_files:
        fails.append(f"QCOM2466 unexpectedly in INFs (NO-INF-ANYWHERE live): {qcom_files}")
    want = "vendor/drivers/fingertips556a/FingerTipS556A.inf"
    if stft_files != [want]:
        fails.append(f"STFT556A control files {stft_files} != [{want}]")
    return fails
def main():
    if "--seed" in sys.argv:
        os.makedirs(SCRATCH, exist_ok=True)
        seed = os.path.join(SCRATCH, "seed-audit.md")
        text = open(AUDIT, encoding="utf-8").read().replace(SIZE_TOKEN, SIZE_FLIPPED)
        open(seed, "w", encoding="utf-8").write(text)
        fails = check(seed)
        try: os.remove(seed)
        except FileNotFoundError: pass
        if fails:
            print(f"SEED_EXPECTED_FAIL fails={fails}")
            return 1
        print("SEED_UNEXPECTED_PASS")
        return 0
    fails = check(AUDIT) + live_fails()
    if fails:
        print(f"FAIL fails={fails}")
        return 1
    print("PASS UNBOUND_SCOPE_COUNT 12 UNBOUND_HID_DISTINCT 5 INF-FOUND-MISSED_COUNT 0 NO-INF-ANYWHERE_COUNT 5 INF_SCANNED_COUNT 112")
    return 0
if __name__ == "__main__":
    sys.exit(main())
