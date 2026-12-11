#!/usr/bin/env python3
"""INBOX12 harness (stdlib): merged8 token asserts live + vendor 0-token scan + seed FAIL."""
import pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DSL = ROOT / "acpi/merged8/a71-merged8.dsl"
AUDIT = ROOT / "acpi/INBOX12-AUDIT.md"
VENDOR = ROOT / "vendor/drivers"
SCRATCH = ROOT / "tmp/phase-inbox12"

def slice_between(text, start_pat, end_pat):
    m = re.search(start_pat, text)
    if not m: return ""
    rest = text[m.start():]
    e = re.search(end_pat, rest[len(m.group(0)):])
    return rest[:len(m.group(0)) + e.start()] if e else rest

def dsl_checks(text):
    f = []
    # CPU x8
    cpus = re.findall(r'Device \(CPU(\d)\) \{ Name \(_HID, "([^"]+)"\) Name \(_UID, ([^)]+)\)', text)
    if len(cpus) != 8: f.append(f"cpu-count: {len(cpus)} != 8")
    if any(h != "ACPI0007" for _, h, _ in cpus): f.append(f"cpu-hid: {[h for _,h,_ in cpus]}")
    uids = [u.strip() for _, _, u in cpus]
    if uids != ["Zero", "One", "0x02", "0x03", "0x04", "0x05", "0x06", "0x07"]: f.append(f"cpu-uid: {uids}")
    cpu = slice_between(text, r"Device \(CPU0\)", r"MERGED3: acpi/extra-wlan-bt\.dsl")
    if cpu.count("Return (0x0F)") != 8: f.append(f"cpu-sta-0x0F: {cpu.count('Return (0x0F)')}")
    if "ACPI0007" not in cpu: f.append("cpu-hid-absent")
    # PRTC
    prtc = slice_between(text, r"Device \(PRTC\)", r"Device \(GIO0\)")
    for tok in ['Name (_HID, "ACPI000E"', r"\_SB.PMAP", "Return (0x0B)", "Return (0x04)",
                r"Field (\_SB.ABD.ROP1, BufferAcc, NoLock, Preserve)", "I2cSerialBusV2 (0x0002,",
                "AddressingMode7Bit", "AttribRawBytes (0x18)", "FLD0,   192",
                "Method (_GRT, 0", "Method (_SRT, 1",
                "CreateField (BUFF, 0x10, 0x80, TME1)", "CreateField (BUFF, 0x90, 0x20, ACT1)",
                "CreateField (BUFF, 0xB0, 0x20, ACW1)", "BUFF = FLD0", "BUFF = FLD0 = BUFF"]:
        if tok not in prtc: f.append(f"prtc-missing: {tok}")
    for tok in ["_CRS", "_UID", "_CID", "_SUB", "PNP0B00"]:
        if tok in prtc: f.append(f"prtc-unexpected: {tok}")
    if 'Name (_DEP, Package (0x01)' not in prtc: f.append("prtc-dep")
    # AGR0
    agr = slice_between(text, r"Device \(AGR0\)", r"Device \(BTNS\)")
    for tok in ['Name (_HID, "ACPI000C")', "Name (_PUR, Package (0x02) { One, Zero })",
                "Method (_OST, 3, NotSerialized) { \\_SB.PEP0.ROST = Arg2 }"]:
        if tok not in agr: f.append(f"agr-missing: {tok}")
    for tok in ["_SUB", "_CRS", "_UID", "_CID", "ACPI0006"]:
        if tok in agr: f.append(f"agr-unexpected: {tok}")
    if r"\_SB.AGR0._PUR [One] = Arg0" not in text: f.append("pep0-npur-write")
    if r"Notify (\_SB.AGR0, 0x80)" not in text: f.append("pep0-npur-notify")
    # BTNS
    btn = slice_between(text, r"Device \(BTNS\)", r"Device \(CPU0\)")
    for tok in ['Name (_HID, "ACPI0011")', r"Alias (\_SB.PSUB, _SUB)", "Name (_UID, Zero)",
                "fa6bd625-9ce8-470d-a2c7-b3ca36c4282e", r"\_SB.PM01"]:
        if tok not in btn: f.append(f"btns-missing: {tok}")
    if btn.count("GpioInt (") != 3: f.append(f"btns-gpioint-count: {btn.count('GpioInt (')}")
    pins = re.findall(r"\{ (0x0000|0x0002|0x0001) \}", btn)
    if pins != ["0x0000", "0x0002", "0x0001"]: f.append(f"btns-pins: {pins}")
    for tok in ["_AEI", "PNP0C0C"]:
        if tok in btn: f.append(f"btns-unexpected: {tok}")
    # SDC2 main
    sdc = slice_between(text, r"Device \(SDC2\)", r"Device \(UCS0\)")
    for tok in ['Name (_HID, "QCOM2466")', "Name (_UID, One)", "Name (_CCA, Zero)",
                r"Alias (\_SB.PSUB, _SUB)", "Memory32Fixed (ReadWrite, 0x08804000, 0x00001000)",
                "{ 236 }", "{ 254 }", "{ 88 }", r"\_SB.GIO0"]:
        if tok not in sdc: f.append(f"sdc2-missing: {tok}")
    if "_CID" in sdc: f.append("sdc2-main-unexpected-CID")
    if not re.search(r"Scope \(\\_SB\.SDC2\)\s*\{\s*\n\s*Name \(_CID, \"PNP0D40\"\)\s*\n\s*\}", text):
        f.append("sdc2-cid-scope-verbatim")
    if text.count('Name (_CID, "PNP0D40")') != 1: f.append(f"sdc2-cid-count: {text.count(chr(34)+'PNP0D40'+chr(34))}")
    if "Method (_PRS, 0, Serialized)" not in text or "Method (_SRS, 1, Serialized)" not in text:
        f.append("sdc2-prs-srs-stub")
    # external trio presence in DSL (contrast only)
    for tok in ["STFT556A", "TAS256X", "QCOM24A5"]:
        if tok not in text: f.append(f"external-dsl-absent: {tok}")
    return f

def decode(p):
    b = p.read_bytes()
    for enc in ("utf-16", "utf-8"):
        try:
            t = b.decode(enc)
            if "Provider" in t or "Models" in t or "[" in t: return t
        except Exception: pass
    return b.decode("utf-16", errors="ignore")

def vendor_checks():
    f, infs = [], [p for p in VENDOR.rglob("*") if p.is_file() and p.suffix.lower() == ".inf"]
    if len(infs) != 110: f.append(f"vendor-inf-count: {len(infs)} != 110")
    texts = {p: decode(p).upper() for p in infs}
    for tok in ["ACPI0007", "ACPI000E", "ACPI000C", "ACPI0011", "ACPI0006",
                "PNP0D40", "QCOM2466", "PRTC", "AGR0", "BTNS"]:
        hits = [p.name for p, t in texts.items() if tok in t]
        if hits: f.append(f"vendor-token {tok}: {hits[:3]}")
    if any(re.search(r"Class\s*=\s*Processor", t, re.I) for t in texts.values()):
        f.append("vendor-class-processor-present")
    if not any("QCOM1430" in t for t in texts.values()): f.append("vendor-qcom1430-absent")
    if not any("STFT556A" in t for t in texts.values()): f.append("vendor-stft556a-absent")
    for tok in ["TAS256X", "QCOM24A5"]:
        if any(tok in t for t in texts.values()): f.append(f"vendor-external-present: {tok}")
    return f, len(infs)

def audit_checks():
    if not AUDIT.exists(): return ["audit-missing"]
    t = AUDIT.read_text(errors="ignore")
    return [f"audit-token: {tok}" for tok in
            ["ACPI0007", "ACBPI0007", "ACPI000E", "ACPI000C", "ACPI0011", "PNP0D40", "QCOM2466",
             "HidInterrupt.sys", "sdhc.inx", "inbox-expected", "needs-external-driver", "unknown"]
            if tok not in t]

def run_seed(text):
    seed = SCRATCH / "seed"
    seed.mkdir(parents=True, exist_ok=True)
    mutated = text.replace("ACPI0007", "ACBPI0007").replace("PNP0D40", "PNP0D41")
    (seed / "a71-merged8-seed.dsl").write_text(mutated)
    return dsl_checks(mutated)

def cleanup():
    if SCRATCH.exists(): shutil.rmtree(SCRATCH)

def main():
    seed_only = "--seed-only" in sys.argv
    keep = "--keep-scratch" in sys.argv
    text = DSL.read_text(errors="ignore")
    try:
        if seed_only:
            sf = run_seed(text)
            print(f"SEED FAIL (expected) {len(sf)} failures:")
            for x in sf: print("  FAIL", x)
            disc = [x for x in sf if x.startswith(("cpu-", "sdc2-cid"))]
            print(f"SEED discriminators cpu/cid: {len(disc)}")
            return 1 if disc else 0
        failures, ninf = vendor_checks()
        failures = dsl_checks(text) + failures + audit_checks()
        sf = run_seed(text)
        disc = [x for x in sf if x.startswith(("cpu-", "sdc2-cid"))]
        if not disc: failures.append("seed-not-discriminating")
        print(f"INBOX12 vendor INFs={ninf} seed-failures={len(sf)} seed-discriminators={len(disc)}")
        for x in sf: print("  SEED-FAIL", x)
        if failures:
            print(f"FAIL {len(failures)}:")
            for x in failures: print("  FAIL", x)
            return 1
        print("PASS inbox12: CPU-ACPI0007x8(inferred) PRTC-unknown AGR0-unknown BTNS-HidInterrupt SDC2-PNP0D40; vendor 0-tokens; seed ACBPI0007/PNP0D41 FAIL discriminates")
        return 0
    finally:
        if not keep: cleanup()

if __name__ == "__main__":
    sys.exit(main())
