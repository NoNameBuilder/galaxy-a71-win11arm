#!/usr/bin/env python3
"""PEPWIN harness (stdlib): PEP0/AGR0/PRTC DSL tokens + vendor INF census + seed FAIL."""
import pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DSL = ROOT / "acpi/merged8/a71-merged8.dsl"
AUDIT = ROOT / "acpi/PEPWIN-AUDIT.md"
VENDOR = ROOT / "vendor/drivers"
SCRATCH = ROOT / "tmp/phase-pepwin"
PEP_WD = "qcpep.wd7150.inf"
PEP_WP = "qcpep.wp7150.inf"
PEP_EXT = "qcpepextension7150.inf"

def slice_between(text, start_pat, end_pat):
    m = re.search(start_pat, text)
    if not m: return ""
    rest = text[m.start():]
    e = re.search(end_pat, rest[len(m.group(0)):])
    return rest[:len(m.group(0)) + e.start()] if e else rest

def dsl_checks(text):
    f = []
    if 'Name (PSUB, "SEC07150")' not in text: f.append("psub-sec07150")
    # PEP0 device block
    dev = slice_between(text, r"Device \(PEP0\)", r"Device \(ABD\)")
    for tok in ['Name (_HID, "QCOM1419")', 'Name (_CID, "PNP0D80")',
                r"Method (_SUB, 0, NotSerialized) { Return (\_SB.PSUB) }",
                "Method (GEPT, 0, NotSerialized)", "Name (ROST, Zero)"]:
        if tok not in dev: f.append(f"pep-dev-missing: {tok}")
    irqs = re.findall(r"\{\s*(\d+)\s*\}", dev)
    if irqs != ["538", "540", "539", "541", "37", "421", "64", "65"]:
        f.append(f"pep-crs-irq: {irqs}")
    if dev.count("ExclusiveAndWake") != 4: f.append(f"pep-crs-wake: {dev.count('ExclusiveAndWake')}")
    methods = re.findall(r"Method \(([A-Za-z0-9_]+),", dev)
    if methods != ["_SUB", "_CRS", "GEPT"]: f.append(f"pep-dev-methods: {methods}")
    for tok in ["_OSC", "_DSM", "_STA", "_UID"]:
        if tok in dev: f.append(f"pep-dev-unexpected: {tok}")
    # PEP0 scope augmentation
    scope = slice_between(text, r"Scope \(\\_SB\.PEP0\)", r"Scope \(\\_SB\.CPU0\)")
    smethods = re.findall(r"Method \(([A-Za-z0-9_]+),", scope)
    expect = ["NPUR", "INTR", "STND", "CTPM", "PGDS", "PPPM", "PPRR", "FPMD",
              "DPRF", "DMRF", "MPRF", "MMRF", "THTZ"]
    if smethods != expect: f.append(f"pep-scope-methods: {smethods}")
    for tok in [r"Name (_DEP, Package (One) { \_SB.PMIC })",
                "Method (NPUR, 1, NotSerialized)",
                r"\_SB.AGR0._PUR [One] = Arg0",
                r"Notify (\_SB.AGR0, 0x80)"]:
        if tok not in scope: f.append(f"pep-scope-missing: {tok}")
    for tok in ["_OSC", "_DSM"]:
        if tok in scope: f.append(f"pep-scope-unexpected: {tok}")
    if text.count("NPUR") != 1: f.append(f"npur-count: {text.count('NPUR')}")
    if text.count(r"\_SB.AGR0._PUR [One] = Arg0") != 1: f.append("npur-write-count")
    # second PEP0 scope: episode field
    if not re.search(r"Scope \(\\_SB\.PEP0\)\s*\{\s*\n\s*Field \(\\_SB\.ABD\.ROP1, BufferAcc, NoLock, Preserve\)", text):
        f.append("pep-fld0-scope")
    for tok in ["I2cSerialBusV2 (0x0001,", "AttribRawBytes (0x15)", "FLD0,   168"]:
        if tok not in text: f.append(f"pep-fld0-missing: {tok}")
    # AGR0
    agr = slice_between(text, r"Device \(AGR0\)", r"Device \(BTNS\)")
    for tok in ['Name (_HID, "ACPI000C")', "Name (_PUR, Package (0x02) { One, Zero })",
                r"Method (_OST, 3, NotSerialized) { \_SB.PEP0.ROST = Arg2 }"]:
        if tok not in agr: f.append(f"agr-missing: {tok}")
    for tok in ["_SUB", "_CRS", "_UID", "_CID", "_STA", "ACPI0006"]:
        if tok in agr: f.append(f"agr-unexpected: {tok}")
    if text.count(r"\_SB.PEP0.ROST = Arg2") != 1: f.append("rost-write-count")
    # PRTC (bounded)
    prtc = slice_between(text, r"Device \(PRTC\)", r"Device \(GIO0\)")
    for tok in ['Name (_HID, "ACPI000E"', r"\_SB.PMAP", "Return (0x0B)", "Return (0x04)",
                r"Field (\_SB.ABD.ROP1, BufferAcc, NoLock, Preserve)", "I2cSerialBusV2 (0x0002,",
                "AttribRawBytes (0x18)", "FLD0,   192", "Method (_GRT, 0", "Method (_SRT, 1"]:
        if tok not in prtc: f.append(f"prtc-missing: {tok}")
    for tok in ["_CRS", "_UID", "_CID", "_SUB", "PNP0B00"]:
        if tok in prtc: f.append(f"prtc-unexpected: {tok}")
    return f

def decode(p):
    b = p.read_bytes()
    for enc in ("utf-16", "utf-8"):
        try:
            t = b.decode(enc)
            if "Provider" in t or "Models" in t or "[" in t: return t
        except Exception: pass
    return b.decode("utf-16", errors="ignore")

def pep_inf_checks(by_name):
    f = []
    for name in (PEP_WD, PEP_WP):
        t = by_name.get(name, "")
        if not t: f.append(f"pepinf-missing-file: {name}"); continue
        if t.count(r"ACPI\QCOM1419") != 1: f.append(f"pepinf-plain-count-{name}: {t.count(chr(92)+'QCOM1419')}")
        if not re.search(r"Class\s*=\s*System", t): f.append(f"pepinf-class-{name}")
        if "AddService = qcpep" not in t: f.append(f"pepinf-addservice-{name}")
        if r"ServiceBinary  = %13%\qcpep7150.sys" not in t: f.append(f"pepinf-servicebinary-{name}")
        if "qcpep7150.sys" not in t: f.append(f"pepinf-sys-{name}")
        if "SUBSYS" in t.upper(): f.append(f"pepinf-subsys-unexpected-{name}")
        if r"VEN_QCOM&DEV_1419" in t: f.append(f"pepinf-ven-unexpected-{name}")
    t = by_name.get(PEP_EXT, "")
    if not t: f.append("pepinf-missing-file: ext")
    else:
        if t.count(r"ACPI\VEN_QCOM&DEV_1419") != 1: f.append(f"pepinf-ext-ven-count: {t.count('DEV_1419')}")
        if not re.search(r"Class\s*=\s*Extension", t): f.append("pepinf-ext-class")
        if "VID_QCOM&PID_1419&SID_0001" not in t: f.append("pepinf-ext-componentids")
        if "SUBSYS" in t.upper(): f.append("pepinf-ext-subsys-unexpected")
        if "AddService" in t or "ServiceBinary" in t or "qcpep7150.sys" in t:
            f.append("pepinf-ext-service-unexpected")
    return f

def vendor_checks(infs, texts):
    f = []
    if len(infs) != 110: f.append(f"vendor-inf-count: {len(infs)} != 110")
    for name in (PEP_WD, PEP_WP, PEP_EXT):
        hits = [str(p) for p in infs if p.name == name]
        if len(hits) != 1: f.append(f"pep-path-count {name}: {hits}")
        elif "PowerManagement" not in hits[0]: f.append(f"pep-path-dir {name}: {hits[0]}")
    upper = {p: t.upper() for p, t in texts.items()}
    for tok in ["PLATEXT", "PEPSUBSYS", "PLATFORM EXTENSION", "PLATFORMEXTENSION",
                "PNP0D80", "ACPI000E", "ACPI000C", "PRTC", "PNP0B00",
                "VEN_QCOM&DEV_1419&SUBSYS"]:
        hits = [p.name for p, t in upper.items() if tok in t]
        if hits: f.append(f"vendor-token {tok}: {hits[:3]}")
    if any(re.search(r"\bRTC\b", t) for t in upper.values()): f.append("vendor-rtc-word-present")
    if any(re.search(r"CLASS\s*=\s*RTC", t) for t in upper.values()): f.append("vendor-class-rtc-present")
    if any(re.search(r"1419[^\n]*SUBSYS|SUBSYS[^\n]*1419", t) for t in texts.values()):
        f.append("vendor-1419-subsys-present")
    return f

def audit_checks():
    if not AUDIT.exists(): return ["audit-missing"]
    t = AUDIT.read_text(errors="ignore")
    return [f"audit-token: {tok}" for tok in
            [r"ACPI\QCOM1419", r"ACPI\VEN_QCOM&DEV_1419", "qcpep7150.sys",
             r"%13%\qcpep7150.sys", "VID_QCOM&PID_1419&SID_0001", "SEC07150",
             "NPUR", "_PUR", "_OST", "ROST", "ExclusiveAndWake", "ACPI000E",
             "QCOM9999", "bound-plain", "UNKNOWN", "platext", "pepsubsys",
             "NEGATIVE"] if tok not in t]

def run_seed(text, by_name):
    seed = SCRATCH / "seed"
    seed.mkdir(parents=True, exist_ok=True)
    mutated_dsl = text.replace("QCOM1419", "QCOM9999")
    (seed / "a71-merged8-seed.dsl").write_text(mutated_dsl)
    mutated_inf = by_name.get(PEP_WD, "").replace("QCOM1419", "QCOM9999")
    (seed / "qcpep.wd7150-seed.inf").write_text(mutated_inf)
    f_dsl = dsl_checks(mutated_dsl)
    f_inf = pep_inf_checks({**by_name, PEP_WD: mutated_inf})
    return f_dsl + f_inf

def cleanup():
    if SCRATCH.exists(): shutil.rmtree(SCRATCH)

def main():
    seed_only = "--seed-only" in sys.argv
    keep = "--keep-scratch" in sys.argv
    text = DSL.read_text(errors="ignore")
    infs = [p for p in VENDOR.rglob("*") if p.is_file() and p.suffix.lower() == ".inf"]
    texts = {p: decode(p) for p in infs}
    by_name = {}
    for p, t in texts.items(): by_name.setdefault(p.name, t)
    try:
        if seed_only:
            sf = run_seed(text, by_name)
            print(f"SEED FAIL (expected) {len(sf)} failures:")
            for x in sf: print("  FAIL", x)
            disc = [x for x in sf if x.startswith(("pep-dev-", "pepinf-plain"))]
            print(f"SEED discriminators pep-hid/pepinf: {len(disc)}")
            return 1 if disc else 0
        failures = dsl_checks(text) + vendor_checks(infs, texts) + pep_inf_checks(by_name) + audit_checks()
        sf = run_seed(text, by_name)
        disc = [x for x in sf if x.startswith(("pep-dev-", "pepinf-plain"))]
        if not disc: failures.append("seed-not-discriminating")
        print(f"PEPWIN vendor INFs={len(infs)} seed-failures={len(sf)} seed-discriminators={len(disc)}")
        for x in sf: print("  SEED-FAIL", x)
        if failures:
            print(f"FAIL {len(failures)}:")
            for x in failures: print("  FAIL", x)
            return 1
        print(r"PASS pepwin: PEP0 bound-plain ACPI\QCOM1419x2 + ext VEN_QCOM&DEV_1419, no SEC gap/no patch; AGR0 NPUR->_PUR/Notify->_OST->ROST; PRTC vendor-0/UNKNOWN; seed QCOM9999 FAIL discriminates")
        return 0
    finally:
        if not keep: cleanup()

if __name__ == "__main__":
    sys.exit(main())
