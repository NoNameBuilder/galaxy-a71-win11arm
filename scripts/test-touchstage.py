#!/usr/bin/env python3
"""TOUCHSTAGE harness (stdlib only).

Modes:
  clone   - scratch tree tmp/phase-touchstage/a52sxq present: decoded
            INF tokens, trio inventory (sizes/sha256 @da4c28f), PE
            Machine=0xAA64 via struct, no source/project files,
            stage-drivers parse_hwids invisibility, merged8 TSC1
            binding (HID/I2C8 0x0049/GpioInt9/GpioIo8/no _CID).
  static  - post-cleanup: same tokens from embedded INF excerpt +
            audit + merged8 DSL + both staging scripts + touchfix patch.
  --seed  - flip STFT556A -> STFT9999 in a tmp INF copy under
            tmp/phase-touchstage/; binding check must FAIL (exit 1).
"""
import hashlib
import pathlib
import re
import struct
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-touchstage"
CLONE = SCRATCH / "a52sxq"
TOUCHDIR = CLONE / "Drivers" / "Touch"
INF = TOUCHDIR / "FingerTipS556A.inf"
AUDIT = ROOT / "acpi/TOUCHSTAGE-AUDIT.md"
DSL = ROOT / "acpi/merged8/a71-merged8.dsl"
STAGE_DRIVERS = ROOT / "scripts/stage-drivers.py"
WIM_STAGE = ROOT / "scripts/wim-stage.py"
PATCH = ROOT / "patches/stage-drivers-touchfix.patch"

EXPECTED_HEAD = "da4c28f26ea886c66691537d0c432cd2377d2309"
TRIO = {
    "FingerTipS556A.inf": (4968, "72d703f62efd1178a65ee84e11c1684207e205abf90801d40862a9597b77a8b5"),
    "FingerTipS556A.sys": (36400, "6cabb7809953165dc712f2ac283d0b570ddc88430582c60136286b06661985f7"),
    "fingertips556a.cat": (11887, "2ac2e523bf2ac94af8b4c3bae66f8c0d509bf59aa6998a3c590e0687b1355052"),
}
STAGING_REL = "fingertips556a/FingerTipS556A.inf"
STAGING_DIR = "vendor/drivers/fingertips556a/"

# Embedded INF excerpt (verbatim key lines, FingerTipS556A.inf @da4c28f, UTF-16LE decoded)
INF_EXCERPT = "\n".join([
    "Class       = HIDClass",
    "ClassGuid   = {745A17A0-74D3-11D0-B6FE-00A0C90F57DA}",
    "DriverVer = 06/03/2025,13.26.59.980",
    "CatalogFile = FingerTipS556A.cat",
    "PnpLockdown = 1",
    "FingerTipS556A.sys = 1",
    "%DeviceDesc% = FingerTipS556A, ACPI\\STFT556A",
    "Include   = MsHidKmdf.inf",
    "Needs     = MsHidKmdf.NT",
    'HKR,, "LowerFilters", 0x00010008, "FingerTipS556A"',
    "ServiceBinary = %13%\\FingerTipS556A.sys",
    "KmdfLibraryVersion = 1.15",
])

HWID_RE = re.compile(
    r"\b([A-Za-z][A-Za-z0-9_]*)\\((?:VEN_QCOM&DEV_|QCOM)([0-9A-Fa-f]{4})"
    r"(?:&[A-Za-z0-9_]+)*)")

failures = []


def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + (f" {detail}" if detail else ""))
    if not ok:
        failures.append(name)


def decode_inf(raw):
    if raw[:2] == b"\xff\xfe":
        return raw.decode("utf-16")
    return raw.decode("utf-8", errors="ignore")


def inf_tokens_ok(text):
    return ("Class       = HIDClass" in text
            and "ACPI\\STFT556A" in text
            and "CatalogFile = FingerTipS556A.cat" in text
            and "ServiceBinary = %13%\\FingerTipS556A.sys" in text
            and "KmdfLibraryVersion = 1.15" in text
            and "PnpLockdown = 1" in text
            and "MsHidKmdf.inf" in text
            and "LowerFilters" in text
            and "FingerTipS556A.sys = 1" in text
            and "SUBSYS" not in text
            and "SignMode" not in text
            and "CoInstaller" not in text
            and "AddCoinstaller" not in text)


def binding_ok(inf_text, hid):
    m = re.search(r"ACPI\\([A-Za-z0-9]+)", inf_text)
    return bool(m) and m.group(1) == hid == "STFT556A"


def tsc1_block(text):
    m = re.search(r"Device \(TSC1\)\s*\{(.*?)\n        \}\n", text, re.S)
    return m.group(1) if m else ""


def tsc1_hid(text):
    m = re.search(r'Name\s*\(\s*_HID\s*,\s*"([^"]+)"\s*\)', tsc1_block(text))
    return m.group(1) if m else None


def parse_hwids_stage(text):
    hwids, codes = set(), set()
    for line in text.splitlines():
        if "=" not in line:
            continue
        for m in HWID_RE.finditer(line):
            hwids.add(m.group(0))
            codes.add(m.group(3).upper())
    return sorted(hwids), sorted(codes)


def pe_machine(path):
    b = path.read_bytes()
    if b[:2] != b"MZ":
        return None
    off = struct.unpack_from("<I", b, 0x3C)[0]
    if b[off:off + 4] != b"PE\x00\x00":
        return None
    return struct.unpack_from("<H", b, off + 4)[0]


def dsl_checks(text, label):
    blk = tsc1_block(text)
    check(f"{label} TSC1 block found", bool(blk))
    check(f"{label} TSC1 _HID == STFT556A", tsc1_hid(text) == "STFT556A")
    check(f"{label} TSC1 no _CID", "_CID" not in blk)
    check(f"{label} TSC1 I2C 0x0049 on I2C8",
          bool(re.search(r"I2cSerialBusV2 \(0x0049,.*?\\\\_SB\.I2C8", blk, re.S)))
    check(f"{label} TSC1 GpioInt9 exclusive",
          bool(re.search(r"GpioInt \(Level, ActiveLow, Exclusive, PullUp.*?\{[^}]*0x0009", blk, re.S)))
    check(f"{label} TSC1 GpioIo reset8",
          bool(re.search(r"GpioIo \(Exclusive, PullDown.*?\{[^}]*0x0008", blk, re.S)))


def static_checks():
    check("audit exists", AUDIT.is_file())
    audit = AUDIT.read_text(errors="ignore") if AUDIT.is_file() else ""
    for tok in ("ACPI\\STFT556A", "FingerTipS556A.cat", "fingertips556a.cat",
                "FingerTipS556A.sys", STAGING_DIR, STAGING_REL,
                "0xAA64", "HIDClass", "KmdfLibraryVersion = 1.15",
                "stage-drivers-touchfix.patch", "EXTRA proven",
                EXPECTED_HEAD, "prebuilt"):
        check(f"audit token {tok!r}", tok in audit)
    check("embedded INF excerpt tokens ok", inf_tokens_ok(INF_EXCERPT))
    check("embedded excerpt DriverVer present",
          "DriverVer = 06/03/2025,13.26.59.980" in INF_EXCERPT)
    dsl = DSL.read_text(errors="ignore")
    dsl_checks(dsl, "merged8")
    check("static binding excerpt HID == merged8 HID",
          binding_ok(INF_EXCERPT, tsc1_hid(dsl) or ""))
    # staging scripts
    ws = WIM_STAGE.read_text(errors="ignore")
    check("wim-stage inject: suffix.lower()==.inf package test",
          'p.suffix.lower() == ".inf"' in ws)
    check("wim-stage inject: no SUBSYS/HID parsing",
          "SUBSYS" not in ws and "parse_hwids" not in ws)
    sd = STAGE_DRIVERS.read_text(errors="ignore")
    check("stage-drivers live: tas allowlist present (touchfix base)",
          'rel == "tas256X_win/tas256X_win.inf"' in sd
          or STAGING_REL in sd)
    check("stage-drivers live: HWID_RE QCOM-only (touch invisible)",
          "VEN_QCOM&DEV_" in sd and 'startswith("QCOM")' in sd)
    # touchfix patch (deliverable; stays valid after integrator applies it)
    check("touchfix patch exists", PATCH.is_file())
    if PATCH.is_file():
        p = PATCH.read_text(errors="ignore")
        check("touchfix: exact touch path added", STAGING_REL in p)
        check("touchfix: tas path retained in condition",
              "tas256X_win/tas256X_win.inf" in p)
        check("touchfix: targets scripts/stage-drivers.py",
              "b/scripts/stage-drivers.py" in p)
    hwids, codes = parse_hwids_stage(INF_EXCERPT)
    check("stage-drivers parse_hwids(touch INF excerpt) == empty (EXTRA explained)",
          hwids == [] and codes == [])


def clone_checks():
    if not INF.is_file():
        print("SKIP clone checks (no scratch clone; static mode)")
        return
    text = decode_inf(INF.read_bytes())
    check("clone INF tokens ok", inf_tokens_ok(text))
    check("clone INF UTF-16LE+BOM", INF.read_bytes()[:2] == b"\xff\xfe")
    names = sorted(p.name for p in TOUCHDIR.iterdir() if p.is_file())
    check("clone Touch dir exactly trio",
          names == sorted(TRIO), str(names))
    for name, (size, sha) in TRIO.items():
        p = TOUCHDIR / name
        ok = p.is_file() and p.stat().st_size == size \
            and hashlib.sha256(p.read_bytes()).hexdigest() == sha
        check(f"clone trio {name} size+sha256 @{EXPECTED_HEAD[:7]}", ok)
    check("clone sys PE Machine == 0xAA64 (ARM64)", pe_machine(TOUCHDIR / "FingerTipS556A.sys") == 0xAA64)
    allf = [p for p in CLONE.rglob("*") if p.is_file() and ".git" not in p.parts]
    check("clone repo: zero .vcxproj/.sln/.c/.h/.cpp (prebuilt, no source)",
          all(p.suffix.lower() not in {".vcxproj", ".sln", ".c", ".h", ".cpp"} for p in allf))
    hid = tsc1_hid(DSL.read_text(errors="ignore"))
    check("clone binding: INF ACPI\\STFT556A == merged8 _HID",
          binding_ok(text, hid or ""))
    hwids, codes = parse_hwids_stage(text)
    check("clone stage-drivers parse_hwids(touch INF) == empty (invisible, kept)",
          hwids == [] and codes == [])


def main():
    seed = "--seed" in sys.argv
    print(f"mode={'clone' if INF.is_file() else 'static'} seed={seed}")
    if seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        base = decode_inf(INF.read_bytes()) if INF.is_file() else INF_EXCERPT
        seeded = base.replace("STFT556A", "STFT9999")
        check("seed flip applied (STFT556A->STFT9999 in tmp INF)", seeded != base)
        tmp = SCRATCH / "seed-FingerTipS556A.inf"
        tmp.write_text(seeded, encoding="utf-8")
        hid = tsc1_hid(DSL.read_text(errors="ignore"))
        check("seeded binding must pass-check (expect FAIL)",
              binding_ok(tmp.read_text(errors="ignore"), hid or ""))
        tmp.unlink(missing_ok=True)
    else:
        static_checks()
        clone_checks()
        base = decode_inf(INF.read_bytes()) if INF.is_file() else INF_EXCERPT
        flipped = base.replace("STFT556A", "STFT9999")
        if flipped != base:
            check("seed detector (in-memory HID flip fails binding)",
                  not binding_ok(flipped, "STFT556A"))
    print("failures:", len(failures))
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
