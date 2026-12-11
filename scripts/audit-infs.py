#!/usr/bin/env python3
"""Audit Moorea BSP INFs for A71 SUBSYS (SEC07150) coverage.
Usage: audit-infs.py <tree>   (tree = stock or patched Moorea checkout)
Lists each in-scope INF, its device IDs, and old/new SUBSYS variants."""
import pathlib
import re
import sys

NEW = "SEC07150"
# In-scope categories per phase-2 plan. Plain-HID INFs listed for contrast.
TARGETS = [
    "Drivers/Bluetooth/BTFMUART/qcbtfmuart7150.inf",
    "Extensions/Bluetooth/qcbtfmuart_ext7150.inf",
    "Drivers/WLAN/qcwlan7150.inf",
    "Drivers/Graphics/DXKM/qcdx7150.inf",
    "Drivers/USBHost/QcXhciFilter7150.inf",
    "Drivers/USBFn/SuperSpeedFilter/QcUsbFnSsFilter7150.inf",
    "Drivers/USB/TypeCPortManager/qcusbctcpm7150.inf",
    "Drivers/USB/UCSI/qcusbcucsi7150.inf",
    "Drivers/SOC/UART/qcuart7150.inf",
    "Drivers/SOC/I2C/qci2c7150.inf",
    "Drivers/SOC/GPIO/qcgpio7150.inf",
]
STORAGE_NOTE = "storage: no UFS/SDHCI INF ships in Moorea BSP (in-box Windows drivers bind QCOM24A5/QCOM2466 on sisters)"


def decode(raw):
    return raw.decode("utf-16", "ignore") if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else raw.decode("utf-8", "ignore")


def main():
    root = pathlib.Path(sys.argv[1])
    ok = True
    for rel in TARGETS:
        p = root / rel
        if not p.exists():
            print(f"MISS  {rel}")
            ok = False
            continue
        text = decode(p.read_bytes())
        subs = sorted(set(re.findall(r"&SUBSYS_(\w+)", text)))
        hids = sorted(set(re.findall(r"(?:ACPI|QCMS|URS)\\(?:VEN_QCOM&DEV_|QCOM)(\w+)", text)))
        new = NEW if NEW in subs else "-"
        verdict = "OK plain-HID" if not subs else ("OK has SEC07150" if NEW in subs else "NEEDS PATCH")
        if verdict == "NEEDS PATCH":
            ok = False
        print(f"{verdict:16s} {rel}\n{'':16s} DEV={','.join(hids) or '?'} SUBSYS={','.join(subs) or '(none)'} new={new}")
    print(STORAGE_NOTE)
    print("AUDIT:", "PASS" if ok else "FAIL")
    raise SystemExit(0 if ok else 1)


if __name__ == "__main__":
    main()
