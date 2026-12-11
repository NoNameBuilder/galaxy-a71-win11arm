#!/usr/bin/env python3
"""PMICTIME harness (stdlib): vendor INF time/alarm census + qcpmicapps7150.sys strings/PE + merged8 ABD scopes + seed FAIL."""
import pathlib, re, shutil, struct, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DSL = ROOT / "acpi/merged8/a71-merged8.dsl"
AUDIT = ROOT / "acpi/PMICTIME-AUDIT.md"
VENDOR = ROOT / "vendor/drivers"
SCRATCH = ROOT / "tmp/phase-pmictime"
PMAP_INF = "QcPmicApps7150.inf"
SYS = VENDOR / "Drivers/SOC/PMIC/Apps/QcPmicApps7150.sys"

EXPECTED = {  # token -> (files, occurrences), case-insensitive, live census
    "RtcAlarm": (1, 2), "TimeSync": (0, 0), "RealTime": (1, 29),
    "RTC": (4, 12), "Alarm": (1, 2), "TimeDate": (0, 0), "Daylight": (0, 0),
}
PMAP_BLOCK = [
    "[Pmic_HW_Reg_Base]",
    'HKR, RtcAlarm,               "RtcAlarmSupport",       %REG_DWORD%, 0',
    'HKR, WledFault,              "MaxIrqRetries",         %REG_DWORD%, 5',
    'HKR, WledFault,              "RetryFreq",             %REG_DWORD%, 500',
    'HKR, IbbLabFault,            "MaxIrqRetries",         %REG_DWORD%, 5',
    'HKR, IbbLabFault,            "RetryFreq",             %REG_DWORD%, 500',
    'HKR, FlashCurrentPrediction, "bFCPEnabled",           %REG_DWORD%, 0',
    'HKR, FlashCurrentPrediction, "VoltTolerance",         %REG_DWORD%, 50',
    'HKR, FlashCurrentPrediction, "TraceResistance",       %REG_DWORD%, 50',
    'HKR, FlashCurrentPrediction, "BobEfficiency",         %REG_DWORD%, 90',
    'HKR, FlashCurrentPrediction, "MaxBattCurrent",        %REG_DWORD%, 4500',
    'HKR, FlashCurrentPrediction, "MaxLedVoltage",         %REG_DWORD%, 3500',
    'HKR, FlashCurrentPrediction, "MinBobVoltage",         %REG_DWORD%, 3300',
    'HKR, FlashCurrentPrediction, "DefaultSysResistance",  %REG_DWORD%, 20',
    'HKR, FlashCurrentPrediction, "ChgrMitigationMaxTemp", %REG_DWORD%, 80',
    'HKR, FlashCurrentPrediction, "DbgBoardFlashCurrent",  %REG_DWORD%, 2000',
]

def decode(p):
    b = p.read_bytes()
    for enc in ("utf-16", "utf-8"):
        try:
            t = b.decode(enc)
            if "Provider" in t or "Class" in t or "[" in t: return t
        except Exception: pass
    return b.decode("utf-16", errors="ignore")

def class_of(t):
    for ln in t.splitlines():
        m = re.match(r"\s*Class\s*=\s*([^\s;]+)", ln)
        if m: return m.group(1)
    return ""

def census_checks(texts):
    f = []
    if len(texts) != 110: f.append(f"vendor-inf-count: {len(texts)} != 110")
    for tok, (efiles, eocc) in EXPECTED.items():
        hits = [(p, sum(ln.lower().count(tok.lower()) for ln in t.splitlines()))
                for p, t in texts.items() if tok.lower() in t.lower()]
        occ = sum(c for _, c in hits)
        if (len(hits), occ) != (efiles, eocc):
            f.append(f"census {tok}: files={len(hits)} occ={occ} != {efiles}/{eocc}")
    rtc_files = sorted(p.name for p, t in texts.items() if "rtc" in t.lower())
    if rtc_files != ["QcPmicApps7150.inf", "qcadcm7150.inf", "qcaudminiport_Extension7150.inf", "qcuart7150.inf"]:
        f.append(f"census-rtc-files: {rtc_files}")
    rt_files = [p.name for p, t in texts.items() if "realtime" in t.lower()]
    if rt_files != ["qcaudminiport_Base7150.inf"]: f.append(f"census-realtime-files: {rt_files}")
    return f

def pmap_inf_checks(text):
    f = []
    if class_of(text).lower() != "system": f.append("pmap-class")
    if text.count(r"%DeviceDesc% = PMIC_Inst, ACPI\QCOM142F") != 1: f.append("pmap-plain-count")
    if "SEC07150" in text: f.append("pmap-sec07150-present")
    for tok in ["[PMIC_Inst.NT.HW]", "Addreg = PMICAPPACL, Pmic_HW_Reg_Base",
                "[PMIC_Inst.NT.Services]",
                "AddService = qcpmicapps, %SPSVCINST_ASSOCSERVICE%, PMIC_Service_Inst",
                r"ServiceBinary = %13%\qcpmicapps7150.sys"]:
        if tok not in text: f.append(f"pmap-inf-missing: {tok}")
    for tok in PMAP_BLOCK:
        if text.count(tok) != 1: f.append(f"pmap-block-count: {tok}")
    if not re.search(r'HKR, RtcAlarm,\s+"RtcAlarmSupport",\s+%REG_DWORD%, 0\b', text):
        f.append("pmap-rtcalarm-zero")
    # every *_support/Time key: support exactly the RtcAlarmSupport line; Time zero lines
    sup = [ln for ln in text.splitlines() if "support" in ln.lower()]
    if len(sup) != 1 or "RtcAlarmSupport" not in sup[0]: f.append(f"pmap-support-lines: {sup}")
    tim = [ln for ln in text.splitlines() if "time" in ln.lower()]
    if tim: f.append(f"pmap-time-lines-present: {tim}")
    if text.count('"RtcAlarmSupport"') != 1: f.append("pmap-rtcalarmsupport-count")
    if text.count("RtcAlarm") != 2: f.append(f"pmap-rtcalarm-count: {text.count('RtcAlarm')}")
    return f

def sys_checks():
    f = []
    if not SYS.exists(): return ["sys-missing"]
    b = SYS.read_bytes()
    if b[:2] != b"MZ": f.append("sys-magic")
    e = struct.unpack_from("<I", b, 0x3C)[0]
    if e != 0xE8: f.append(f"sys-e_lfanew: 0x{e:x}")
    if b[e:e+4] != b"PE\x00\x00": f.append("sys-pe-sig")
    machine, nsec, _, _, _, optsize, chars = struct.unpack_from("<HHIIIHH", b, e + 4)
    if machine != 0xAA64: f.append(f"sys-machine: 0x{machine:04x}")
    if nsec != 8: f.append(f"sys-nsec: {nsec}")
    if struct.unpack_from("<H", b, e + 24)[0] != 0x20B: f.append("sys-optmagic")
    asc = [m.group().decode() for m in re.finditer(rb"[\x20-\x7e]{4,}", b)]
    wide, i = [], 0
    while i < len(b) - 1:
        if 32 <= b[i] <= 126 and b[i+1] == 0:
            chars2, j = [], i
            while j < len(b) - 1 and 32 <= b[j] <= 126 and b[j+1] == 0:
                chars2.append(chr(b[j])); j += 2
            if len(chars2) >= 4: wide.append("".join(chars2))
            i = j
        else: i += 1
    for tok in ["RtcAlarm", "RTCInfo", "RtcAlarmSupport"]:
        if tok not in wide: f.append(f"sys-wide-missing: {tok}")
    if [s for s in wide if "time" in s.lower()]: f.append("sys-wide-time-present")
    if [s for s in asc if "rtc" in s.lower()]: f.append("sys-ascii-rtc-present")
    if [s for s in asc if "alarm" in s.lower()]: f.append("sys-ascii-alarm-present")
    atime = [s for s in asc if "time" in s.lower()]
    if len(atime) != 16: f.append(f"sys-ascii-time-count: {len(atime)}")
    if any("stamp" not in s.lower() for s in atime): f.append("sys-ascii-time-noncert")
    return f

def slice_between(text, start_pat, end_pat):
    m = re.search(start_pat, text)
    if not m: return ""
    rest = text[m.start():]
    e = re.search(end_pat, rest[len(m.group(0)):])
    return rest[:len(m.group(0)) + e.start()] if e else rest

def dsl_checks(text):
    f = []
    lines = text.splitlines()
    if len(re.findall(r"Field \(\\_SB\.ABD\.ROP1", text)) != 2:
        f.append("dsl-abd-field-count")
    for pat, n in [(r"I2cSerialBusV2 \(0x0002", 1), (r"I2cSerialBusV2 \(0x0001", 1),
                   (r"FLD0,\s+192", 1), (r"FLD0,\s+168", 1),
                   (r"AttribRawBytes \(0x18\)", 1), (r"AttribRawBytes \(0x15\)", 1)]:
        c = len(re.findall(pat, text))
        if c != n: f.append(f"dsl-count {pat}: {c} != {n}")
    decls = re.findall(r"^\s*(FLD\d+),\s+(\d+)", text, re.M)
    if decls != [("FLD0", "192"), ("FLD0", "168")]: f.append(f"dsl-fld-decls: {decls}")
    # slave 0x02 only in PRTC (212-269); outside: PEP0 decl at 2427 + comments only
    prtc = slice_between(text, r"Device \(PRTC\)", r"Device \(GIO0\)")
    if "I2cSerialBusV2 (0x0002" not in prtc: f.append("dsl-prtc-0x0002-missing")
    outside = [ln.strip() for i, ln in enumerate(lines, 1)
               if "FLD0" in ln and not (212 <= i <= 269)]
    code = [ln for ln in outside if not ln.startswith("//")]
    if code != ["FLD0,   168"]: f.append(f"dsl-fld0-outside-code: {code}")
    pep0 = slice_between(text, r"Scope \(\\_SB\.PEP0\)\s*\{\s*Field \(\\_SB\.ABD\.ROP1", r"MERGED3")
    for tok in [r"Field (\_SB.ABD.ROP1, BufferAcc, NoLock, Preserve)",
                "I2cSerialBusV2 (0x0001, ControllerInitiated, 0x00000000,",
                "FLD0,   168"]:
        if tok not in pep0: f.append(f"dsl-pep0-missing: {tok}")
    if "0x0002" in pep0: f.append("dsl-pep0-slave-0x0002-present")
    return f

def audit_checks():
    if not AUDIT.exists(): return ["audit-missing"]
    t = AUDIT.read_text(errors="ignore")
    toks = ["RtcAlarmSupport", 'HKR, RtcAlarm,               "RtcAlarmSupport",       %REG_DWORD%, 0',
            "[Pmic_HW_Reg_Base]", "[PMIC_Inst.NT.HW]", "qcpmicapps7150.sys",
            "FlashCurrentPrediction", "DbgBoardFlashCurrent", "TimeSync", "TimeDate",
            "Daylight", "KSCATEGORY_REALTIME", "PortCls", "UartClass", "PortConnection",
            "0xaa64", "0xe8", "RtcAlarm", "RTCInfo", "Time-Stamp",
            r"Field (\_SB.ABD.ROP1", "FLD0,   192", "FLD0,   168",
            "I2cSerialBusV2 (0x0002", "Scope (\\_SB.PEP0)",
            "ACT1", "ACW1", "EFI_UNSUPPORTED", "timebroker", "w32time",
            "tmp/phase-pmictime/", "%REG_DWORD%, 1", "UNKNOWN"]
    return [f"audit-token: {tok}" for tok in toks if tok not in t]

def run_seed(text):
    seed = SCRATCH / "seed"
    seed.mkdir(parents=True, exist_ok=True)
    mutated, n = re.subn(r'("RtcAlarmSupport",\s+%REG_DWORD%, )0\b', r"\g<1>1", text, count=1)
    if n != 1: return ["seed-substitution-failed"]
    (seed / "QcPmicApps7150-seed.inf").write_bytes(mutated.encode("utf-16"))
    return pmap_inf_checks(mutated)

def cleanup():
    if SCRATCH.exists(): shutil.rmtree(SCRATCH)

def main():
    seed_only = "--seed-only" in sys.argv
    keep = "--keep-scratch" in sys.argv
    infs = [p for p in VENDOR.rglob("*") if p.is_file() and p.suffix.lower() == ".inf"]
    texts = {p: decode(p) for p in infs}
    pmap_text = texts.get(next((p for p in texts if p.name == PMAP_INF), None), "")
    try:
        if not pmap_text:
            print("FAIL pmap-inf-missing"); return 1
        if seed_only:
            sf = run_seed(pmap_text)
            print(f"SEED FAIL (expected) {len(sf)} failures:")
            for x in sf: print("  FAIL", x)
            disc = [x for x in sf if x.startswith("pmap-rtcalarm-zero")]
            print(f"SEED discriminators rtcalarm-zero: {len(disc)}")
            return 1 if disc else 0
        failures = census_checks(texts) + pmap_inf_checks(pmap_text) + sys_checks() \
            + dsl_checks(DSL.read_text(errors="ignore")) + audit_checks()
        sf = run_seed(pmap_text)
        disc = [x for x in sf if x.startswith("pmap-rtcalarm-zero")]
        if not disc: failures.append("seed-not-discriminating")
        print(f"PMICTIME vendor INFs={len(infs)} seed-failures={len(sf)} seed-discriminators={len(disc)}")
        for x in sf: print("  SEED-FAIL", x)
        if failures:
            print(f"FAIL {len(failures)}:")
            for x in failures: print("  FAIL", x)
            return 1
        print("PASS pmictime: sole INF time/alarm token RtcAlarmSupport=0 (110-INF census); sys wide RtcAlarm/RTCInfo/RtcAlarmSupport, PE 0xaa64, no time-read token; ABD slave 0x02 PRTC-only, PEP0 0x0001 other scope; seed 0->1 FAIL discriminates")
        return 0
    finally:
        if not keep: cleanup()

if __name__ == "__main__":
    sys.exit(main())
