#!/usr/bin/env python3
"""Add A71 SUBSYS (SEC07150) lines to Moorea BSP INFs (storage/USB/UART/
I2C/display/WLAN/BT categories only). Usage:
    patch-moorea-infs.py <moorea-tree> <patched-out-tree> <patch-file>
Duplicates each IDP07150/IDPA7150 Models line with SUBSYS_SEC07150.
Plain-HID INFs (UART QCOM1418, I2C QCOM1411, USBHost QCOM1426, USBFn
QCOM1497, UCSI/TypeC) need no edit: they bind by HID alone. INFs are
UTF-16LE; encoding and CRLF are preserved. Idempotent.
"""
import difflib
import pathlib
import re
import shutil
import sys

NEW = "SEC07150"
TARGETS = [
    "Drivers/Bluetooth/BTFMUART/qcbtfmuart7150.inf",
    "Extensions/Bluetooth/qcbtfmuart_ext7150.inf",
    "Drivers/WLAN/qcwlan7150.inf",
    "Drivers/Graphics/DXKM/qcdx7150.inf",
]
# Plain-HID in-scope INFs: copied verbatim (no SUBSYS edit needed).
COPY_ONLY = [
    "Drivers/USBHost/QcXhciFilter7150.inf",
    "Drivers/USBFn/SuperSpeedFilter/QcUsbFnSsFilter7150.inf",
    "Drivers/USB/TypeCPortManager/qcusbctcpm7150.inf",
    "Drivers/USB/UCSI/qcusbcucsi7150.inf",
    "Drivers/SOC/UART/qcuart7150.inf",
    "Drivers/SOC/I2C/qci2c7150.inf",
    "Drivers/SOC/GPIO/qcgpio7150.inf",
]


def decode(raw):
    return raw.decode("utf-16") if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else raw.decode("utf-8", "surrogateescape")


def patch(text):
    out, added, seen = [], 0, set()
    for line in text.split("\r\n" if "\r\n" in text else "\n"):
        out.append(line)
        m = re.search(r"&SUBSYS_(IDP07150|IDPA7150)\b", line)
        if m and f"&SUBSYS_{NEW}" not in line:
            probe = line.replace(f"&SUBSYS_{m.group(1)}", f"&SUBSYS_{NEW}")
            key = re.sub(r"&SUBSYS_\w+", "", probe).strip()
            if key not in seen:  # IDP07150+IDPA7150 share an install section: emit once
                seen.add(key)
                out.append(probe)
                added += 1
    sep = "\r\n" if "\r\n" in text else "\n"
    return sep.join(out), added


def main():
    src, dst, patchfile = map(pathlib.Path, sys.argv[1:4])
    diffs = []
    for rel in TARGETS:
        p = src / rel
        if not p.exists():
            print(f"MISS {rel}")
            continue
        raw = p.read_bytes()
        text = decode(raw)
        if f"SUBSYS_{NEW}" in text:
            print(f"SKIP already-patched {rel}")
            q = dst / rel
            q.parent.mkdir(parents=True, exist_ok=True)
            q.write_bytes(raw)
            continue
        newtext, n = patch(text)
        q = dst / rel
        q.parent.mkdir(parents=True, exist_ok=True)
        if raw[:2] in (b"\xff\xfe", b"\xfe\xff"):
            q.write_bytes(b"\xff\xfe" + newtext.encode("utf-16-le"))
        else:
            q.write_bytes(newtext.encode("utf-8", "surrogateescape"))
        print(f"PATCHED {rel}: +{n} SUBSYS_{NEW} line(s)")
        d = difflib.unified_diff(
            text.splitlines(keepends=True), newtext.splitlines(keepends=True),
            fromfile=f"a/{rel}", tofile=f"b/{rel}")
        diffs.append("".join(d))
    for rel in COPY_ONLY:
        p = src / rel
        if not p.exists():
            print(f"MISS {rel}")
            continue
        q = dst / rel
        q.parent.mkdir(parents=True, exist_ok=True)
        q.write_bytes(p.read_bytes())
        print(f"COPIED (plain-HID, no edit) {rel}")
    patchfile.parent.mkdir(parents=True, exist_ok=True)
    patchfile.write_text("".join(diffs), encoding="utf-8")
    print(f"patch written: {patchfile} ({patchfile.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
