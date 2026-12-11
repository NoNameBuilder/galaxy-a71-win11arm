#!/usr/bin/env python3
"""PMICRTC harness (stdlib): PMAP DSL slice + QcPmicApps7150/qcabd INF tokens + seed FAIL."""
import pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DSL = ROOT / "acpi/merged8/a71-merged8.dsl"
AUDIT = ROOT / "acpi/PMICRTC-AUDIT.md"
VENDOR = ROOT / "vendor/drivers"
SCRATCH = ROOT / "tmp/phase-pmicrtc"
PMAP_INF = "QcPmicApps7150.inf"
ABD_INF = "qcabd.inf"

def slice_between(text, start_pat, end_pat):
    m = re.search(start_pat, text)
    if not m: return ""
    rest = text[m.start():]
    e = re.search(end_pat, rest[len(m.group(0)):])
    return rest[:len(m.group(0)) + e.start()] if e else rest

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

def dsl_checks(text):
    f = []
    if 'Name (PSUB, "SEC07150")' not in text: f.append("psub-sec07150-missing")
    pmap = slice_between(text, r"Device \(PMAP\)", r"Device \(PRTC\)")
    for tok in ["Device (PMAP)", 'Name (_HID, "QCOM142F")',
                r"Alias (\_SB.PSUB, _SUB)",
                r"Name (_DEP, Package (0x03) { \_SB.PMIC, \_SB.ABD, \_SB.SCM0 })",
                "Method (_STA, 0, NotSerialized) { Return (0x0B) }",
                "Method (GEPT, 0, NotSerialized)", "Return (0x02)",
                "Method (_CRS, 0, NotSerialized)",
                "Name (RBUF, Buffer (0x02)", "0x79, 0x00", "Return (RBUF)"]:
        if tok not in pmap: f.append(f"pmap-missing: {tok}")
    for tok in ["I2cSerialBus", "GenericSerialBus", "OperationRegion", "Field",
                "SSBI", "SerialBus", "RTC", "Alarm", "SEC07150", "QCOM1427"]:
        if tok in pmap: f.append(f"pmap-unexpected: {tok}")
    if text.count("QCOM142F") != 1: f.append(f"dsl-qcom142f-count: {text.count('QCOM142F')}")
    if text.count("ACPI000E") != 1: f.append(f"dsl-acpi000e-count: {text.count('ACPI000E')}")
    prtc = slice_between(text, r"Device \(PRTC\)", r"Device \(GIO0\)")
    for tok in ['Name (_HID, "ACPI000E" /* Time and Alarm Device */)',
                r"Name (_DEP, Package (0x01)", r"\_SB.PMAP",
                "Method (_STA, 0, NotSerialized)", "Return (0x0B)",
                "Method (_GCP, 0, NotSerialized)", "Return (0x04)",
                r"Field (\_SB.ABD.ROP1, BufferAcc, NoLock, Preserve)",
                "I2cSerialBusV2 (0x0002, ControllerInitiated, 0x00000000,",
                'AddressingMode7Bit, "\\\\_SB.ABD"',
                "ResourceConsumer, , Exclusive,",
                "AccessAs (BufferAcc, AttribRawBytes (0x18))",
                "FLD0,   192",
                "Method (_GRT, 0, NotSerialized)",
                "CreateField (BUFF, 0x10, 0x80, TME1)",
                "CreateField (BUFF, 0x90, 0x20, ACT1)",
                "CreateField (BUFF, 0xB0, 0x20, ACW1)",
                "BUFF = FLD0", "Return (TME1)",
                "Method (_SRT, 1, NotSerialized)",
                "ACT1 = Zero", "TME1 = Arg0", "ACW1 = Zero",
                "BUFF = FLD0 = BUFF"]:
        if tok not in prtc: f.append(f"prtc-missing: {tok}")
    abd = slice_between(text, r"Device \(ABD\)", r"Device \(SPMI\)")
    for tok in ['Name (_HID, "QCOM1427")', r"Alias (\_SB.PSUB, _SUB)",
                "OperationRegion (ROP1, GenericSerialBus, Zero, 0x0100)",
                "Method (_REG, 2, NotSerialized)", "If ((Arg0 == 0x09))"]:
        if tok not in abd: f.append(f"abd-missing: {tok}")
    # PEP0 second ABD field: distinct slave 0x0001, whole-DSL x1 counts
    for pat in [r"I2cSerialBusV2 \(0x0002", r"I2cSerialBusV2 \(0x0001",
                r"FLD0,   192", r"FLD0,   168",
                r"AttribRawBytes \(0x18\)", r"AttribRawBytes \(0x15\)"]:
        n = len(re.findall(pat, text))
        if n != 1: f.append(f"dsl-count {pat}: {n} != 1")
    if not re.search(r"I2cSerialBusV2 \(0x0001, ControllerInitiated, 0x00000000,\s+AddressingMode7Bit, \"\\\\_SB\.ABD\"", text):
        f.append("pep0-abd-field-0x0001-missing")
    return f

def inf_checks(text):
    f = []
    if class_of(text).lower() != "system": f.append("pmap-class")
    if "{4d36e97d-e325-11ce-bfc1-08002be10318}" not in text: f.append("pmap-classguid")
    if text.count(r"%DeviceDesc% = PMIC_Inst, ACPI\QCOM142F") != 1: f.append("pmap-plain-count")
    if text.count(r"%DeviceDesc% = PMIC_Inst, ACPI\VEN_QCOM&DEV_142F") != 1: f.append("pmap-ven-count")
    if "SEC07150" in text: f.append("pmap-sec07150-present")
    for tok in ["[Qualcomm.NTARM64.10.0...16299]", "[PMIC_Inst.NT.HW]",
                "Addreg = PMICAPPACL, Pmic_HW_Reg_Base", "[Pmic_HW_Reg_Base]",
                'HKR, WledFault,              "MaxIrqRetries",         %REG_DWORD%, 5',
                'HKR, FlashCurrentPrediction, "bFCPEnabled",           %REG_DWORD%, 0',
                "[PMIC_Inst.NT.Services]",
                "AddService = qcpmicapps, %SPSVCINST_ASSOCSERVICE%, PMIC_Service_Inst",
                r"ServiceBinary = %13%\qcpmicapps7150.sys",
                'PMICApps.SvcDesc = "Qualcomm(R) Power Management PMIC Apps Device"',
                'DeviceDesc       = "Qualcomm(R) Power Management"']:
        if tok not in text: f.append(f"pmap-inf-missing: {tok}")
    if not re.search(r'HKR, RtcAlarm,\s+"RtcAlarmSupport",\s+%REG_DWORD%, 0', text):
        f.append("pmap-rtcalarm-zero")
    if text.count('"RtcAlarmSupport"') != 1: f.append("pmap-rtcalarmsupport-count")
    if text.count("RtcAlarm") != 2: f.append(f"pmap-rtcalarm-count: {text.count('RtcAlarm')}")
    up = text.upper()
    for tok in ["ACPI000E", "PRTC", "ROP1", "GENERICSERIALBUS", "SSBI", "_GRT", "_SRT"]:
        if tok in up: f.append(f"pmap-inf-unexpected: {tok}")
    return f

def abd_inf_checks(text):
    f = []
    if text.count(r"ACPI\QCOM1427") != 1: f.append("abd-plain-count")
    if class_of(text).lower() != "system": f.append("abd-class")
    if "AddService = qcABD" not in text: f.append("abd-addservice")
    if r"ServiceBinary = %13%\qcabd.sys" not in text: f.append("abd-servicebinary")
    return f

def vendor_checks(texts):
    f = []
    binders = [p.name for p, t in texts.items() if r"ACPI\QCOM142F" in t]
    if binders != [PMAP_INF]: f.append(f"vendor-qcom142f-binders: {binders}")
    rtc = [p.name for p, t in texts.items() if "RtcAlarmSupport" in t]
    if rtc != [PMAP_INF]: f.append(f"vendor-rtcalarmsupport-files: {rtc}")
    return f

def audit_checks():
    if not AUDIT.exists(): return ["audit-missing"]
    t = AUDIT.read_text(errors="ignore")
    toks = ["QCOM142F", "bound-plain", "SEC07150", "RtcAlarmSupport",
            'HKR, RtcAlarm,               "RtcAlarmSupport",       %REG_DWORD%, 0',
            "[Pmic_HW_Reg_Base]", "[PMIC_Inst.NT.HW]", "qcpmicapps7150.sys",
            "qcpmicapps", r"ACPI\QCOM142F", r"ACPI\VEN_QCOM&DEV_142F",
            "Buffer (0x02)", "0x79, 0x00", "I2cSerialBusV2 (0x0002",
            "FLD0,   192", "AttribRawBytes (0x18)", "I2cSerialBusV2 (0x0001",
            "FLD0,   168", "AttribRawBytes (0x15)", "ACT1 = Zero", "ACW1 = Zero",
            "QCOM1427", "qcABD", "qcabd.sys", "Inference", "UNKNOWN",
            "Alarm dead confirmed", "%REG_DWORD%, 1", "tmp/phase-pmicrtc/",
            "Boot impact", r"\_SB.PMAP"]
    return [f"audit-token: {tok}" for tok in toks if tok not in t]

def run_seed(text):
    seed = SCRATCH / "seed"
    seed.mkdir(parents=True, exist_ok=True)
    mutated, n = re.subn(r'("RtcAlarmSupport",\s+%REG_DWORD%, )0\b', r"\g<1>1", text, count=1)
    if n != 1: return ["seed-substitution-failed"]
    (seed / "QcPmicApps7150-seed.inf").write_bytes(mutated.encode("utf-16"))
    return inf_checks(mutated)

def cleanup():
    if SCRATCH.exists(): shutil.rmtree(SCRATCH)

def main():
    seed_only = "--seed-only" in sys.argv
    keep = "--keep-scratch" in sys.argv
    text = DSL.read_text(errors="ignore")
    infs = [p for p in VENDOR.rglob("*") if p.is_file() and p.suffix.lower() == ".inf"]
    texts = {p: decode(p) for p in infs}
    pmap_text = texts.get(next((p for p in texts if p.name == PMAP_INF), None), "")
    abd_text = texts.get(next((p for p in texts if p.name == ABD_INF), None), "")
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
        failures = dsl_checks(text) + inf_checks(pmap_text) + abd_inf_checks(abd_text) \
            + vendor_checks(texts) + audit_checks()
        sf = run_seed(pmap_text)
        disc = [x for x in sf if x.startswith("pmap-rtcalarm-zero")]
        if not disc: failures.append("seed-not-discriminating")
        print(f"PMICRTC vendor INFs={len(infs)} seed-failures={len(sf)} seed-discriminators={len(disc)}")
        for x in sf: print("  SEED-FAIL", x)
        if failures:
            print(f"FAIL {len(failures)}:")
            for x in failures: print("  FAIL", x)
            return 1
        print(r"PASS pmicrtc: PMAP bound-plain QCOM142F SEC07150-absent-in-INF; RtcAlarmSupport=0 in [Pmic_HW_Reg_Base] via PMIC_Inst.NT.HW; ABD 0x0002/FLD0-192 PRTC-only vs PEP0 0x0001/168 no conflict; seed 0->1 FAIL discriminates")
        return 0
    finally:
        if not keep: cleanup()

if __name__ == "__main__":
    sys.exit(main())
