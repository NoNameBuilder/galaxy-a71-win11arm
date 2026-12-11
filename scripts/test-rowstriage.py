#!/usr/bin/env python3
"""ROWSTRIAGE harness (stdlib only, host-only read-only).

Asserts HAKIOSDIFF 12-row tokens, ROWSTRIAGE timing table vs embedded
expected table, patch-body + live-snapshot evidence tokens, red-flag set.
--seed: flip | R08 | -> | R88 | in a tmp copy of the audit; must FAIL rc1.
"""
import hashlib
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
UEFI = pathlib.Path("/home/signalss/a71/uefi")
SCRATCH = ROOT / "tmp" / "phase-rowstriage"
AUDIT = ROOT / "acpi" / "ROWSTRIAGE-AUDIT.md"
HAKIOS = ROOT / "HAKIOSDIFF-AUDIT.md"

ROWS = ["R02", "R05", "R06", "R07", "R08", "R10", "R13", "R15", "R16", "R17", "R19", "R20"]

# Embedded expected timing table: row -> exact Timing-class cell in audit.
EXPECTED_CLASS = {
    "R02": "post-DxeCore Woods/Windows (BDS boot-order)",
    "R05": "AP-dispatch (DEPEX round)",
    "R06": "AP-dispatch (via AcpiTableDxe install)",
    "R07": "AP-dispatch (via AcpiTableDxe install)",
    "R08": "**PRE-DxeCore — RED FLAG**",
    "R10": "PRE-DxeCore (would-be, no-op)",
    "R13": "AP-dispatch",
    "R15": "AP-dispatch (APRIORI, after DisplayDxe)",
    "R16": "AP-dispatch (would-be, no-op)",
    "R17": "post-DxeCore Woods/Windows (BDS on-demand app, inert)",
    "R19": "PRE-DxeCore (would-be, no-op)",
    "R20": "AP-dispatch (AP53/AP54 in FD11)",
}
EXPECTED_FD = {
    "R02": "FD2", "R05": "FD2", "R06": "FD2", "R07": "FD2", "R08": "FD3",
    "R10": "FD3+", "R13": "FD6 tmp / FD7+", "R15": "FD9", "R16": "FD10+",
    "R17": "FD9+", "R19": "FD11 slot", "R20": "FD11",
}
# Key token that must appear on the audit row line (evidence token).
ROW_TOKEN = {
    "R02": "DeviceBootManagerLib|DXE_DRIVER",
    "R05": "MODULE_TYPE = DXE_DRIVER",
    "R06": "ASL|Moorea/CSRT.aml",
    "R07": "DSDT.aml",
    "R08": "0x03000000",
    "R10": "zero descriptor bytes",
    "R13": "PcdArmArchTimerVirtIntrNum",
    "R15": "BB137A47-96F3-4A7B-BFA3-BDBFF9678076",
    "R16": "zero INF lines added",
    "R17": "462CAA21-7614-4503-836E-8AB6F4662331",
    "R19": "FD11_ALLOW_NO_HEAP2=1",
    "R20": "BEB12BEE-F6E1-11E1-9FB8-6C626DE4AEB1",
}
# Token that must appear on the HAKIOSDIFF row line for the row.
HAKIOS_TOKEN = {
    "R02": "DeviceBootManagerLib", "R05": "a71pkg-windows-acpi",
    "R06": "a71pkg-moorea-fixed-acpi", "R07": "merged DSDT copy",
    "R08": "a71pkg-memmap-msa", "R10": "a71pkg-memmap-modem",
    "R13": "a71pkg-gic-timer-fix", "R15": "a71pkg-fv-trim",
    "R16": "a71pkg-fv-trim-fix", "R17": "a71pkg-xhci-input",
    "R19": "memmap-heap2-fix", "R20": "a71pkg-dwc3-host",
}


def read(p):
    return p.read_text(errors="ignore")


def added_lines(text):
    return [l[1:] for l in text.splitlines()
            if l.startswith("+") and not l.startswith("+++")]


def parse_table(text):
    rows = {}
    order = []
    for line in text.splitlines():
        if not line.startswith("| "):
            continue
        flat = line.replace("\\|", "\x00")  # escaped pipe inside a cell (R13)
        cells = [c.strip().replace("\x00", "|")
                 for c in flat.strip().strip("|").split("|")]
        if len(cells) >= 6 and cells[0] in ROWS + ["R88"]:
            rows[cells[0]] = {"identity": cells[1], "fd": cells[2],
                              "class": cells[3], "evidence": cells[4],
                              "early": cells[5], "line": line}
            order.append(cells[0])
    return rows, order


def verify(audit_text):
    fails = []

    def chk(cond, msg):
        if not cond:
            fails.append(msg)

    hakios = read(HAKIOS)
    table, order = parse_table(audit_text)
    chk(order == ROWS, f"audit table order {order} != {ROWS}")
    chk(set(table) == set(ROWS), f"audit rows {sorted(table)} != {ROWS}")
    for r in ROWS:
        row = table.get(r)
        if row is None:
            continue
        chk(row["class"] == EXPECTED_CLASS[r],
            f"{r} class {row['class']!r} != {EXPECTED_CLASS[r]!r}")
        chk(row["fd"] == EXPECTED_FD[r], f"{r} first-FD {row['fd']!r}")
        chk(ROW_TOKEN[r] in row["line"], f"{r} audit row missing token {ROW_TOKEN[r]!r}")
        chk(len(row["evidence"]) > 20, f"{r} evidence cell too short")
        hline = next((l for l in hakios.splitlines() if l.startswith(f"| {r} |")), "")
        chk(bool(hline), f"{r} missing in HAKIOSDIFF-AUDIT.md")
        chk(HAKIOS_TOKEN[r] in hline, f"{r} HAKIOSDIFF line missing {HAKIOS_TOKEN[r]!r}")

    # Red-flag re-derivation: PRE class, nonzero effect (not no-op), row != R01.
    pre_effect = {r for r, v in table.items()
                  if "PRE-DxeCore" in v["class"] and "no-op" not in v["class"]}
    chk(pre_effect == {"R08"}, f"PRE+effect set {sorted(pre_effect)} != ['R08']")
    le_fd2_pre = {r for r in pre_effect if EXPECTED_FD.get(r) == "FD2"}
    chk(le_fd2_pre == set(), f"<=FD2 PRE-capable rows {sorted(le_fd2_pre)} != []")
    chk("only R01 early-capable" in audit_text or "Only R01" in audit_text
        or "only R01" in audit_text, "audit missing R01 claim statement")
    for tok in ["R01TRACE-AUDIT.md` absent", "R0911TRACE-AUDIT.md` present"]:
        chk(tok in audit_text, f"audit missing snapshot token {tok!r}")

    # Patch-body tokens.
    def patch(name):
        return read(ROOT / "patches" / name)

    w = patch("a71pkg-windows-acpi.patch")
    for tok in ["DeviceBootManagerLib|a71Pkg/Library/DeviceBootManagerLib/DeviceBootManagerLib.inf",
                "INF MdeModulePkg/Universal/Acpi/AcpiTableDxe/AcpiTableDxe.inf",
                "INF MdeModulePkg/Universal/Acpi/AcpiPlatformDxe/AcpiPlatformDxe.inf",
                "MODULE_TYPE                    = USER_DEFINED",
                "ASL|DSDT.aml"]:
        chk(tok in w, f"windows-acpi patch missing {tok!r}")
    m = patch("a71pkg-moorea-fixed-acpi.patch")
    chk("-  ASL|Moorea/CSRT.aml" in m and "-  ASL|Moorea/MCFG.aml" in m,
        "moorea-fixed patch missing CSRT/MCFG removals")
    chk('{"DXE Heap", 0x97700000, 0x03000000' in patch("a71pkg-memmap-msa.patch"),
        "memmap-msa patch missing shrunk DXE Heap descriptor")
    for name in ["a71pkg-memmap-modem.patch", "memmap-heap2-fix.patch"]:
        adds = added_lines(patch(name))
        chk(adds and all(a.strip().startswith("//") for a in adds),
            f"{name} added lines not comment-only: {adds!r}")
    g = patch("a71pkg-gic-timer-fix.patch")
    for tok in ["PcdArmArchTimerVirtIntrNum|19", "PcdArmArchTimerHypIntrNum|16"]:
        chk(tok in g, f"gic-timer patch missing {tok!r}")
    fv = patch("a71pkg-fv-trim.patch")
    chk(fv.count("INF QcomPkg/Drivers/DisplayReEnablerDxe/DisplayReEnablerDxe.inf") == 2,
        "fv-trim patch DisplayReEnabler INF count != 2")
    fvf = patch("a71pkg-fv-trim-fix.patch")
    chk(all("INF " not in a for a in added_lines(fvf)),
        "fv-trim-fix patch adds an INF line (must be zero)")
    xh = patch("a71pkg-xhci-input.patch")
    for tok in ["INF MdeModulePkg/Application/UiApp/UiApp.inf",
                "UEFI_APPLICATION", "NOT added to APRIORI.inc"]:
        chk(tok in xh, f"xhci-input patch missing {tok!r}")
    dw = patch("a71pkg-dwc3-host.patch")
    chk(dw.count("XhciPciEmulationDxe.inf") >= 2 and dw.count("XhciDxe.inf") >= 2,
        "dwc3-host patch missing Xhci pair INF lines")
    chk("BEB12BEE-F6E1-11E1-9FB8-6C626DE4AEB1" in dw, "dwc3 patch missing GUID")

    # Live snapshot tokens (/home/signalss/a71/uefi, read-only).
    def live(rel, tok):
        p = UEFI / rel
        chk(p.exists(), f"live file missing {rel}")
        if p.exists():
            chk(tok in read(p), f"live {rel} missing token {tok!r}")

    live("Platforms/Samsung/a71Pkg/Library/DeviceBootManagerLib/DeviceBootManagerLib.inf",
         "LIBRARY_CLASS                  = DeviceBootManagerLib|DXE_DRIVER")
    live("Platforms/Samsung/a71Pkg/Library/DeviceBootManagerLib/DeviceBootManagerLib.c",
         "PlatformBootManagerBeforeConsole")
    live("Mu_Basecore/MdeModulePkg/Universal/Acpi/AcpiTableDxe/AcpiTableDxe.inf",
         "MODULE_TYPE                    = DXE_DRIVER")
    live("Mu_Basecore/MdeModulePkg/Universal/Acpi/AcpiPlatformDxe/AcpiPlatformDxe.inf",
         "MODULE_TYPE                    = DXE_DRIVER")
    live("Silicon/Qualcomm/QcomPkg/Drivers/DisplayReEnablerDxe/DisplayReEnablerDxe.inf",
         "FILE_GUID                      = BB137A47-96F3-4A7B-BFA3-BDBFF9678076")
    live("Mu_Basecore/MdeModulePkg/Application/UiApp/UiApp.inf",
         "MODULE_TYPE                    = UEFI_APPLICATION")
    live("Platforms/Samsung/a71Pkg/Library/SecLogSerialPortLib/SecLogSerialPortLib.inf",
         "LIBRARY_CLASS                  = SerialPortLib")
    live("Silicon/Silicium/SiliciumPkg/Sec/Sec.c",
         'LocateMemoryRegionByName ("DXE Heap", &UefiMemoryRegion);')
    live("Mu_Basecore/ArmPkg/Drivers/TimerDxe/TimerDxe.c",
         "PcdGet32 (PcdArmArchTimerVirtIntrNum)")
    return fails


def main():
    audit_text = read(AUDIT)
    if "--seed" in sys.argv:
        before = hashlib.sha256(AUDIT.read_bytes()).hexdigest()
        seed_text = audit_text.replace("| R08 |", "| R88 |", 1)
        chk = seed_text != audit_text and "| R88 |" in seed_text
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "audit-seed.md"
        seed_path.write_text(seed_text)
        try:
            fails = verify(seed_text) if chk else ["seed flip did not apply"]
            after = hashlib.sha256(AUDIT.read_bytes()).hexdigest()
            if after != before:
                fails.append("production audit changed during seed")
            if fails:
                print(f"SEED FAIL as required ({len(fails)} failures):")
                for f in fails:
                    print(f"  FAIL {f}")
                return 1
            print("SEED UNEXPECTEDLY PASSED")
            return 2
        finally:
            seed_path.unlink(missing_ok=True)
    fails = verify(audit_text)
    if fails:
        print(f"FAIL ({len(fails)} failures):")
        for f in fails:
            print(f"  FAIL {f}")
        return 1
    print(f"PASS: {len(ROWS)} rows classed, PRE+effect={{R08}} (FD3), "
          f"<=FD2 PRE-capable=[] (R01 only), patch+live tokens ok")
    return 0


if __name__ == "__main__":
    sys.exit(main())
