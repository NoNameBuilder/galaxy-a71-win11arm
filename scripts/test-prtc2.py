#!/usr/bin/env python3
"""PRTC2 harness (stdlib): PRTC DSL tokens + ABD field + vendor 0-tokens + seed FAIL."""
import pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DSL = ROOT / "acpi/merged8/a71-merged8.dsl"
AUDIT = ROOT / "acpi/PRTC2-AUDIT.md"
VENDOR = ROOT / "vendor/drivers"
SCRATCH = ROOT / "tmp/phase-prtc2"
PMAP_INF = "QcPmicApps7150.inf"
ABD_INF = "qcabd.inf"

def slice_between(text, start_pat, end_pat):
    m = re.search(start_pat, text)
    if not m: return ""
    rest = text[m.start():]
    e = re.search(end_pat, rest[len(m.group(0)):])
    return rest[:len(m.group(0)) + e.start()] if e else rest

def dsl_checks(text):
    f = []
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
                "Method (_GRT, 0, NotSerialized)", "Name (BUFF, Buffer (0x1A){})",
                "CreateField (BUFF, 0x10, 0x80, TME1)",
                "CreateField (BUFF, 0x90, 0x20, ACT1)",
                "CreateField (BUFF, 0xB0, 0x20, ACW1)",
                "BUFF = FLD0", "Return (TME1)",
                "Method (_SRT, 1, NotSerialized)", "Name (BUFF, Buffer (0x32){})",
                "CreateByteField (BUFF, Zero, STAT)",
                "ACT1 = Zero", "TME1 = Arg0", "ACW1 = Zero",
                "BUFF = FLD0 = BUFF", "If ((STAT != Zero))",
                "Return (One)", "Return (Zero)"]:
        if tok not in prtc: f.append(f"prtc-missing: {tok}")
    for tok in ["_CRS", "_UID", "_CID", "_SUB", "PNP0B00", "RTCFLASH"]:
        if tok in prtc: f.append(f"prtc-unexpected: {tok}")
    if text.count("ACPI000E") != 1: f.append(f"hid-count: {text.count('ACPI000E')}")
    if text.count("Device (PRTC)") != 1: f.append("prtc-dev-count")
    if text.count("_GRT") != 3: f.append(f"grt-count: {text.count('_GRT')}")
    if text.count("_SRT") != 3: f.append(f"srt-count: {text.count('_SRT')}")
    if "PNP0B00" in text: f.append("dsl-pnp0b00-present")
    abd = slice_between(text, r"Device \(ABD\)", r"Device \(SPMI\)")
    for tok in ['Name (_HID, "QCOM1427")', "OperationRegion (ROP1, GenericSerialBus, Zero, 0x0100)",
                "Method (_REG, 2, NotSerialized)", "If ((Arg0 == 0x09))"]:
        if tok not in abd: f.append(f"abd-missing: {tok}")
    return f

def decode(p):
    b = p.read_bytes()
    for enc in ("utf-16", "utf-8"):
        try:
            t = b.decode(enc)
            if "Provider" in t or "Models" in t or "[" in t: return t
        except Exception: pass
    return b.decode("utf-16", errors="ignore")

def class_of(t):
    for ln in t.splitlines():
        m = re.match(r"\s*Class\s*=\s*([^\s;]+)", ln)
        if m: return m.group(1)
    return ""

def vendor_checks(infs, texts):
    f = []
    if len(infs) != 110: f.append(f"vendor-inf-count: {len(infs)} != 110")
    if any("RTC" in p.name.upper() for p in infs): f.append("vendor-rtc-filename-present")
    upper = {p: t.upper() for p, t in texts.items()}
    for tok in ["ACPI000E", "PRTC", "RTCFLASH", "_GRT", "_SRT", "PNP0B00"]:
        hits = [p.name for p, t in upper.items() if tok in t]
        if hits: f.append(f"vendor-token {tok}: {hits[:3]}")
    if any(re.search(r"\bRTC\b", t) for t in texts.values()): f.append("vendor-rtc-word-present")
    nsys = sum(1 for t in texts.values() if class_of(t).lower() == "system")
    if nsys != 57: f.append(f"vendor-class-system: {nsys} != 57")
    for p, t in texts.items():
        for ln in t.splitlines():
            if re.search(r"=\s*[A-Za-z0-9_.]+,\s*ACPI\\", ln) and re.search(r"\bRTC\b", ln, re.I):
                f.append(f"vendor-rtc-models: {p.name}: {ln.strip()[:80]}")
    pmap = next((t for p, t in texts.items() if p.name == PMAP_INF), "")
    if not pmap: f.append("pmap-inf-missing")
    else:
        if pmap.count(r"ACPI\QCOM142F") != 1: f.append("pmap-plain-count")
        if pmap.count(r"ACPI\VEN_QCOM&DEV_142F") != 1: f.append("pmap-ven-count")
        if class_of(pmap).lower() != "system": f.append("pmap-class")
        if not re.search(r'HKR, RtcAlarm,\s+"RtcAlarmSupport",\s+%REG_DWORD%, 0', pmap):
            f.append("pmap-rtcalarm-zero")
        if "ACPI000E" in pmap.upper() or "PRTC" in pmap.upper(): f.append("pmap-prtc-unexpected")
    abd = next((t for p, t in texts.items() if p.name == ABD_INF), "")
    if not abd: f.append("abd-inf-missing")
    else:
        if abd.count(r"ACPI\QCOM1427") != 1: f.append("abd-plain-count")
        if class_of(abd).lower() != "system": f.append("abd-class")
        if "AddService = qcABD" not in abd: f.append("abd-addservice")
        if r"ServiceBinary = %13%\qcabd.sys" not in abd: f.append("abd-servicebinary")
    return f

def audit_checks():
    if not AUDIT.exists(): return ["audit-missing"]
    t = AUDIT.read_text(errors="ignore")
    return [f"audit-token: {tok}" for tok in
            ["ACPI000E", "ACBPI000E", "_GRT", "_SRT", "FLD0,   192",
             r"I2cSerialBusV2 (0x0002", "AttribRawBytes (0x18)", "0x0B",
             "UNKNOWN", "cannot be proven", "no local file names an inbox RTC driver/class",
             "0/110", "RtcAlarmSupport", "QCOM142F", "QCOM1427", "qcabd.sys",
             "Class = System", "57/110", "Boot-critical", "XBL/SEC"] if tok not in t]

def run_seed(text):
    seed = SCRATCH / "seed"
    seed.mkdir(parents=True, exist_ok=True)
    mutated = text.replace("ACPI000E", "ACBPI000E")
    (seed / "a71-merged8-seed.dsl").write_text(mutated)
    return dsl_checks(mutated)

def cleanup():
    if SCRATCH.exists(): shutil.rmtree(SCRATCH)

def main():
    seed_only = "--seed-only" in sys.argv
    keep = "--keep-scratch" in sys.argv
    text = DSL.read_text(errors="ignore")
    infs = [p for p in VENDOR.rglob("*") if p.is_file() and p.suffix.lower() == ".inf"]
    texts = {p: decode(p) for p in infs}
    try:
        if seed_only:
            sf = run_seed(text)
            print(f"SEED FAIL (expected) {len(sf)} failures:")
            for x in sf: print("  FAIL", x)
            disc = [x for x in sf if x.startswith("prtc-missing:")]
            print(f"SEED discriminators prtc-hid: {len(disc)}")
            return 1 if disc else 0
        failures = dsl_checks(text) + vendor_checks(infs, texts) + audit_checks()
        sf = run_seed(text)
        disc = [x for x in sf if x.startswith("prtc-missing:")]
        if not disc: failures.append("seed-not-discriminating")
        print(f"PRTC2 vendor INFs={len(infs)} seed-failures={len(sf)} seed-discriminators={len(disc)}")
        for x in sf: print("  SEED-FAIL", x)
        if failures:
            print(f"FAIL {len(failures)}:")
            for x in failures: print("  FAIL", x)
            return 1
        print(r"PASS prtc2: PRTC ACPI000E _STA0x0B no _CID/_SUB/_UID/_CRS; ABD I2C FLD0-192 _GRT/_SRT; vendor 0/110 RTC-adjacent QcPmicApps RtcAlarmSupport only; seed ACBPI000E FAIL discriminates")
        return 0
    finally:
        if not keep: cleanup()

if __name__ == "__main__":
    sys.exit(main())
