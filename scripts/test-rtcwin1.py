#!/usr/bin/env python3
"""RTCWIN1 harness: audit tokens + live project INF rescan.
Live: every *.inf under project (excl .git/tmp) rescanned for
ACPI000E; hit files must equal audit ACPI000E_INF_HIT_COUNT and
scanned count must equal INF_SCANNED_COUNT.
Seed: flip ACPI000E_INF_HIT_COUNT 0->999 in a tmp copy -> FAIL rc1."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "RTCWIN1-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-rtcwin1")
TOKENS = ['INBOX-FALLBACK-PROVEN', 'SM7150_SPECIFIC_DRIVER_COUNT 0',
 'ACPI000E_INF_HIT_COUNT 0', 'PRTC_INF_HIT_COUNT 0',
 'REALTIMECLOCK_INF_HIT_COUNT 0', 'INF_SCANNED_COUNT 112',
 'VENDOR_INF_COUNT 112', 'PROJECT_NONVENDOR_INF_COUNT 0',
 'WEBSEARCH_QUERY_COUNT 14', 'ACPI000E', 'PRTC', 'RealTimeClock',
 'acpitime.sys', 'AcpiTime_Inst', '*ACPI000E', 'NTamd64', 'NTARM64',
 'B336F62D-4135-4A55-AE4E-4971BBF0885D', 'surfacetimealarmacpifilter.inf',
 'ACPI\\VEN_ACPI&DEV_000E&SUBSYS_MSHW0214',
 '10.0.26100.10032', '10.0.29716.1001',
 'treexy.com/products/driver-fusion/database/extensions/microsoft/surface-acpi-wake-alarm',
 'batcmd.com/windows/11/services/acpitime/',
 'hardware-requirements-for-soc-based-platforms',
 'UNKNOWN', 'RtcAlarmSupport', 'DRIVGAP1-AUDIT.md',
 'acpi/PRTC2-AUDIT.md', 'acpi/RTCUEFI-AUDIT.md', 'acpi/DEVSWEEP-AUDIT.md',
 'vendor/drivers/', 'dwc3-host/', 'logs/phase-rtcwin1-census.log']
REGEX_TOKENS = [
    r"VERDICT INBOX-FALLBACK-PROVEN(?![-\w])",
    r"SM7150_SPECIFIC_DRIVER_COUNT %d(?!\d)" % 0,
    r"ACPI000E_INF_HIT_COUNT %d(?!\d)" % 0,
    r"PRTC_INF_HIT_COUNT %d(?!\d)" % 0,
    r"REALTIMECLOCK_INF_HIT_COUNT %d(?!\d)" % 0,
    r"INF_SCANNED_COUNT %d(?!\d)" % 112,
    r"VENDOR_INF_COUNT %d(?!\d)" % 112,
    r"PROJECT_NONVENDOR_INF_COUNT %d(?!\d)" % 0,
    r"WEBSEARCH_QUERY_COUNT %d(?!\d)" % 14,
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
    infs = []
    for dp, dn, fn in os.walk(ROOT):
        dn[:] = [d for d in dn if d not in (".git", "tmp")]
        for f in fn:
            if f.lower().endswith(".inf"):
                infs.append(os.path.join(dp, f))
    if len(infs) != 112:
        fails.append(f"project INF scanned count {len(infs)} != 112")
    hits = []
    for p in infs:
        if "acpi000e" in decode(p).lower():
            hits.append(os.path.relpath(p, ROOT))
    if hits:
        fails.append(f"ACPI000E INF hit files {hits} != audit count 0")
    return fails
def main():
    if "--seed" in sys.argv:
        os.makedirs(SCRATCH, exist_ok=True)
        seed = os.path.join(SCRATCH, "seed-audit.md")
        text = open(AUDIT, encoding="utf-8").read()
        text = text.replace("ACPI000E_INF_HIT_COUNT 0",
                            "ACPI000E_INF_HIT_COUNT 999")
        open(seed, "w", encoding="utf-8").write(text)
        fails = check(seed)
        try:
            os.remove(seed)
        except FileNotFoundError:
            pass
        try:
            os.rmdir(SCRATCH)
        except OSError:
            pass
        if fails:
            print(f"SEED_EXPECTED_FAIL fails={fails}")
            return 1
        print("SEED_UNEXPECTED_PASS")
        return 0
    fails = check(AUDIT) + live_fails()
    if fails:
        print(f"FAIL fails={fails}")
        return 1
    print("PASS VERDICT INBOX-FALLBACK-PROVEN INF_SCANNED_COUNT 112 ACPI000E_INF_HIT_COUNT 0")
    return 0
if __name__ == "__main__":
    sys.exit(main())
