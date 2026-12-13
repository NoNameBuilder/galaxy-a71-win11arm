#!/usr/bin/env python3
"""Stdlib harness for WLANWIN lane (acpi/WLANWIN-AUDIT.md).

Live vendor+merged8 grep: merged8 WLAN/BT scopes (UAR4 QCOM1418,
BTH0 QCOM1471, AMSS QCOM141E all _SUB=SEC07150; QWLN no-HID),
BLTH/ATH/QCA63(9) negatives, BTNS ACPI0011 false-positive; vendor
110-INF census (tokens wlan/ath/wifi/bt/bluetooth/qca639 in path /
Class / HardwareID -> 4 INFs), SEC counts (bt base 1, bt ext 1,
wlan 2, addvsc 0, uart 0, subsys 2), plain vs VEN-SEC bind lines,
service lines, WLAN MSA carve evidence (memmap-msa patch, R08TRACE,
qcpilEXT WCNSS reservation 0x180000, QWLN _CRS same range),
moorea-a71-subsys patch SEC lines already in vendor copy (4 for
1471/142B), NEGATIVE patch verdict (no wlanwin-subsys-fix.patch).
Seed: flip 1471->9999 in tmp copy of qcbtfmuart7150.inf under
tmp/phase-wlanwin/test-wlanwin-seed/; SEC bound check must FAIL.
--seed-only exits 1 with SEED-ONLY RESULT: FAIL (expected...) when
the flipped copy correctly fails. Own scratch removed on exit.
"""
import argparse
import pathlib
import re
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DSL = ROOT / "acpi/merged8/a71-merged8.dsl"
VENDOR = ROOT / "vendor/drivers"
AUDIT = ROOT / "acpi/WLANWIN-AUDIT.md"
INV = ROOT / "INVENTORY.md"
SCRATCH = ROOT / "tmp/phase-wlanwin/test-wlanwin-seed"
TOKENS = ["wlan", "ath", "wifi", "bt", "bluetooth", "qca639"]
CORE = {  # name: (hid, sub_expected)
    "UAR4": ("QCOM1418", True), "BTH0": ("QCOM1471", True),
    "AMSS": ("QCOM141E", True),
}
PATH_TOKEN = {
    "Drivers/Bluetooth/AddVSCRegistry/qcbtaddvscregistry7150.inf",
    "Drivers/Bluetooth/BTFMUART/qcbtfmuart7150.inf",
    "Drivers/WLAN/qcwlan7150.inf",
    "Extensions/Bluetooth/qcbtfmuart_ext7150.inf",
}
SEC_EXPECT = {
    "Drivers/Bluetooth/BTFMUART/qcbtfmuart7150.inf": 1,
    "Extensions/Bluetooth/qcbtfmuart_ext7150.inf": 1,
    "Drivers/WLAN/qcwlan7150.inf": 2,
    "Drivers/Bluetooth/AddVSCRegistry/qcbtaddvscregistry7150.inf": 0,
    "Drivers/SOC/UART/qcuart7150.inf": 0,
    "Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf": 2,
}
FAILS = []


def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg)
    if not cond:
        FAILS.append(msg)
    return cond


def decode(raw):
    if raw[:2] == b"\xff\xfe" or raw.count(b"\x00") > len(raw) * 0.2:
        return raw.decode("utf-16le", errors="ignore")
    return raw.decode("utf-8", errors="ignore")


def read_inf(p):
    return decode(p.read_bytes())


def parse_dsl():
    lines = DSL.read_text(errors="ignore").splitlines()
    devs = {}
    for i, l in enumerate(lines):
        m = re.search(r"Device\s*\(\s*([A-Za-z0-9_]+)\s*\)", l)
        if not m:
            continue
        name, hid, sub = m.group(1), None, False
        for j in range(i + 1, min(i + 25, len(lines))):
            if re.search(r"Device\s*\(", lines[j]):
                break
            if hid is None:
                mh = re.search(r'_HID,\s*"([^"]+)"', lines[j])
                if mh:
                    hid = mh.group(1)
            if "Alias (\\_SB.PSUB, _SUB)" in lines[j]:
                sub = True
        devs.setdefault(name, (hid, sub))
    return lines, devs


def hwids_of_models(txt):
    hw = []
    for ln in txt.splitlines():
        s = ln.split(";", 1)[0].strip()
        if "=" in s and s.startswith("%"):
            lhs, rhs = s.split("=", 1)
            if lhs.strip().startswith("%"):
                hw += [t.strip() for t in rhs.split(",")[1:] if "\\" in t]
    return hw


def bt_sec_bound_ok(text):
    return "DEV_1471&SUBSYS_SEC07150" in text


def seed_segment():
    """Flip HID token in tmp copy; return True iff bound check correctly FAILS."""
    src = VENDOR / "Drivers/Bluetooth/BTFMUART/qcbtfmuart7150.inf"
    text = read_inf(src)
    if SCRATCH.exists():
        shutil.rmtree(SCRATCH)
    SCRATCH.mkdir(parents=True)
    try:
        flipped = text.replace("1471", "9999")
        dst = SCRATCH / "qcbtfmuart7150.inf"
        dst.write_text(flipped, encoding="utf-8")
        ok_live = bt_sec_bound_ok(text)
        ok_flip = bt_sec_bound_ok(dst.read_text(encoding="utf-8"))
        print(f"seed: live_sec_bound={ok_live} flipped_sec_bound={ok_flip} "
              f"copy={dst.relative_to(ROOT)}")
        return ok_live and not ok_flip
    finally:
        if SCRATCH.exists():
            shutil.rmtree(SCRATCH)
        parent = SCRATCH.parent
        if parent.exists() and not any(parent.iterdir()):
            parent.rmdir()


def patch_added_sec(rel, needle):
    p = ROOT / "patches" / rel
    if not p.is_file():
        return -1
    return sum(1 for ln in p.read_text(errors="ignore").splitlines()
               if ln.startswith("+") and not ln.startswith("+++")
               and "SUBSYS_SEC07150" in ln and needle in ln)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed-only", action="store_true")
    args = ap.parse_args()

    if args.seed_only:
        ok = seed_segment()
        if ok:
            print("SEED-ONLY RESULT: FAIL (expected: flipped 9999 "
                  "must fail SEC bound check)")
            return 1
        print("SEED-ONLY RESULT: PASS (unexpected: flipped copy still bound)")
        return 0

    # --- merged8 inventory ---
    check(DSL.is_file(), f"merged8 DSL exists: {DSL.relative_to(ROOT)}")
    lines, devs = parse_dsl()
    check('Name (PSUB, "SEC07150")' in "\n".join(lines), "PSUB SEC07150 present")
    for name, (hid, sub) in sorted(CORE.items()):
        got = devs.get(name)
        check(got == (hid, sub),
              f"core \\_SB.{name} HID={hid} _SUB={sub} (got {got})")
    check(devs.get("QWLN", (None,))[0] is None,
          "QWLN no _HID (got %r)" % (devs.get("QWLN"),))
    check(devs.get("BTNS") == ("ACPI0011", True),
          f"BTNS is ACPI0011 generic, not BT radio (got {devs.get('BTNS')})")
    dsl_txt = "\n".join(lines)
    for neg in ("BLTH", "ATH", "QCA63", "QCA639"):
        check(neg not in dsl_txt, f"negative token {neg} absent in merged8 DSL")
    check(not re.search(r'Name\s*\(\s*_HID\s*,\s*"QCOM142B"', dsl_txt),
          "no Name(_HID,QCOM142B) in merged8 (WLAN child is driver-created)")
    check("Memory32Fixed (ReadWrite, 0x9A700000, 0x00180000)" in dsl_txt,
          "QWLN _CRS carries 0x9A700000+0x180000 Memory32Fixed")

    # --- INVENTORY wifi/bt rows ---
    inv = INV.read_text(errors="ignore") if INV.is_file() else ""
    check("QCA CLD3" in inv and "QCOM&DEV_142B" in inv, "INVENTORY WiFi row present")
    check("apbtfw11.tlv" in inv and "DEV_1471" in inv, "INVENTORY BT row present")

    # --- vendor census ---
    check(VENDOR.is_dir(), f"vendor/drivers exists: {VENDOR.relative_to(ROOT)}")
    infs = sorted(VENDOR.rglob("*.inf")) if VENDOR.is_dir() else []
    check(len(infs) == 110, f"vendor INF total == 110 (got {len(infs)})")
    texts = {str(p.relative_to(VENDOR)): read_inf(p) for p in infs}
    path_tok, hwid_only, class_only = set(), set(), set()
    for rel, txt in texts.items():
        cls = ""
        for ln in txt.splitlines():
            m = re.match(r"\s*Class\s*=\s*([^\s;]+)", ln)
            if m:
                cls = m.group(1)
                break
        hw = hwids_of_models(txt)
        if any(t in rel.lower() for t in TOKENS):
            path_tok.add(rel)
        elif any(t in h.lower() for t in TOKENS for h in hw):
            hwid_only.add(rel)
        elif any(t in cls.lower() for t in TOKENS):
            class_only.add(rel)
    check(path_tok == PATH_TOKEN, f"path-token set == 4 expected (got {sorted(path_tok)})")
    check(hwid_only == set(), f"HWID-token-only set empty (got {sorted(hwid_only)})")
    check(class_only == set(), f"Class-token-only set empty (got {sorted(class_only)})")

    for rel, n in sorted(SEC_EXPECT.items()):
        txt = texts.get(rel, "")
        c = sum(1 for ln in txt.splitlines() if "SEC07150" in ln)
        check(c == n, f"SEC07150 count == {n}: {rel} (got {c})")

    bt = texts.get("Drivers/Bluetooth/BTFMUART/qcbtfmuart7150.inf", "")
    btx = texts.get("Extensions/Bluetooth/qcbtfmuart_ext7150.inf", "")
    wlan = texts.get("Drivers/WLAN/qcwlan7150.inf", "")
    addvsc = texts.get("Drivers/Bluetooth/AddVSCRegistry/qcbtaddvscregistry7150.inf", "")
    uart = texts.get("Drivers/SOC/UART/qcuart7150.inf", "")
    qsub = texts.get("Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf", "")
    check("ACPI\\VEN_QCOM&DEV_1471&SUBSYS_SEC07150" in bt, "BT base SEC1471 line present")
    check("ACPI\\QCOM1471" not in bt, "BT base has no plain ACPI\\QCOM1471 line")
    check("ACPI\\VEN_QCOM&DEV_1471&SUBSYS_SEC07150" in btx, "BT ext SEC1471 line present")
    check("ACPI\\QCOM1471" not in btx, "BT ext has no plain ACPI\\QCOM1471 line")
    check(any(ln.strip().endswith("QCMS\\VEN_QCOM&DEV_142B") for ln in wlan.splitlines()),
          "WLAN plain QCMS\\VEN_QCOM&DEV_142B line present")
    check(wlan.count("QCMS\\VEN_QCOM&DEV_142B&SUBSYS_SEC07150") == 2,
          "WLAN SEC142B lines == 2 (both ndi sections)")
    check("ACPI\\QCOM1418" in uart, "UAR4/UARD plain ACPI\\QCOM1418 in qcuart7150.inf")
    check("ACPI\\QCOM141E" in qsub, "AMSS plain ACPI\\QCOM141E in qcsubsys7150.inf")
    check('"QCOM142B"' in qsub and "Desktop\\0" in qsub,
          "qcsubsys creates QCOM142B child (_HID registry, Desktop\\0)")
    check("QCA_SHB\\UART_H4_CHE" in addvsc and "SystemBusQc\\SMD_BT" in addvsc,
          "AddVSC HWIDs QCA_SHB\\UART_H4_CHE + SystemBusQc\\SMD_BT")

    # services
    check("AddService = qcbtuart, 0x00000002, BTUART_Service" in bt
          and "ServiceBinary = %13%\\qcbtfmuart7150.sys" in bt, "BT service qcbtuart (sys Services\qcbtuart\parameters lane317)")
    check(bt.count("AddService") == 1 and "AddService" not in btx, "BT ext has no service")
    check("AddService = qcwlan, 2, QcWlan.Service, QcWlan.EventLog" in wlan
          and "ServiceBinary  = %13%\\qcwlan7150.sys" in wlan, "WLAN service qcwlan")
    check("AddService = qcuart, 0x00000002, UART_Service_Install" in uart
          and "ServiceBinary = %13%\\qcuart7150.sys" in uart, "UART service qcuart")
    check("[Bt1.NT.Services]" in addvsc and "BthMini.NT.Services" in addvsc,
          "AddVSC service via bth.inf BthMini.NT.Services")

    # --- WLAN MSA carve evidence (local only) ---
    msa_patch = (ROOT / "patches/a71pkg-memmap-msa.patch").read_text(errors="ignore")
    check('"WLAN MSA", 0x9A700000, 0x00180000' in msa_patch
          and "wlan_msa_mem 0x9A700000+0x180000" in msa_patch,
          "memmap-msa patch WLAN MSA descriptor + wlan_msa_mem comment")
    r08 = (ROOT / "acpi/R08TRACE-AUDIT.md").read_text(errors="ignore")
    check("WLAN MSA" in r08 and "0x9A700000+0x180000" in r08 and "Reserv" in r08,
          "R08TRACE WLAN MSA Reserv carve tokens")
    pil_ext = texts.get("Extensions/HexagonLoader/qcpilEXT7150.inf", "")
    check("SubsystemLoad\\WCNSS, MemoryReservation, %REG_DWORD%, 0x00180000" in pil_ext,
          "qcpilEXT WCNSS MemoryReservation 0x00180000 (size == carve)")
    check("%13%\\WLANMDSP.MBN" in wlan, "WLAN INF local firmware %13%\\WLANMDSP.MBN")
    check("WlanPathMapping" in qsub and "wlanmdsp.mbn" in qsub,
          "qcsubsys WlanPathMapping remote wlanmdsp.mbn")

    # --- patch verdict: SEC lines already applied in vendor copy ---
    check(patch_added_sec("moorea-a71-subsys.patch", "1471") == 2,
          "moorea-a71-subsys patch adds BT SEC1471 x2 (base+ext)")
    check(patch_added_sec("moorea-a71-subsys.patch", "142B") == 2,
          "moorea-a71-subsys patch adds WLAN SEC142B x2")
    check(AUDIT.is_file(), "audit exists: acpi/WLANWIN-AUDIT.md")
    if AUDIT.is_file():
        at = AUDIT.read_text(errors="ignore")
        for hid in ("QCOM1418", "QCOM1471", "QCOM141E", "QCOM142B"):
            check(hid in at, f"audit mentions HID {hid}")
        check("Patch verdict: NEGATIVE" in at, "audit patch verdict NEGATIVE token")
        check("inference" in at.lower(), "audit marks MSA purpose inference")
    check(not (ROOT / "patches/wlanwin-subsys-fix.patch").exists(),
          "no patches/wlanwin-subsys-fix.patch (NEGATIVE)")

    # seed segment (in-harness: flipped copy must fail, live must pass)
    check(seed_segment(), "seed: flipped 9999 tmp INF copy FAILS SEC bound check")

    print(f"RESULT: {'PASS' if not FAILS else 'FAIL'} "
          f"({len(FAILS)} failures, infs={len(infs)})")
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
