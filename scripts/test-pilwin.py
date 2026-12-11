#!/usr/bin/env python3
"""Stdlib harness for PILWIN lane (acpi/PILWIN-AUDIT.md).

Live vendor+merged8 grep: core 8 PIL devices (HID+_SUB), adjacent
6 (incl. SCM0/QSM no-_SUB), QWLN no-HID, VENUS/MODEM/SLPI/GFXSUC/MBA
negatives, PSUB SEC07150; vendor 110-INF census (path-token 9 /
HWID-token-only 5 / Class-token 0), SEC counts in pil stack INFs,
plain-HID bound lines, ext SEC DEV lines, pil-pgm/pil-ext winner
values, .mdt negatives (INFs + 3 .sys), %13% image paths, patch
SEC counts (pil-pgm 3, pil-ext 7), NEGATIVE patch verdict.
Seed: flip QCOM14DF->QCOM9999 in tmp copy of qcpil7150.inf under
tmp/phase-pilwin/test-pilwin-seed/; bound check must FAIL.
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
AUDIT = ROOT / "acpi/PILWIN-AUDIT.md"
SCRATCH = ROOT / "tmp/phase-pilwin/test-pilwin-seed"
TOKENS = ["pil", "qcpil", "remoteproc", "adsp", "cdsp", "modem", "venus"]
CORE = {  # name: (hid, sub_expected)
    "PILC": ("QCOM14DF", True), "AMSS": ("QCOM141E", True),
    "ADSP": ("QCOM141D", True), "CDSP": ("QCOM1423", True),
    "PDSR": ("QCOM14DC", True), "TFTP": ("QCOM148B", True),
    "SSDD": ("QCOM1422", True), "RFS0": ("QCOM1417", True),
}
ADJ = {
    "SCM0": ("QCOM140B", False), "QSM": ("QCOM1420", False),
    "ARPC": ("QCOM1460", True), "ARPD": ("QCOM148A", True),
    "IPA": ("QCOM1470", True), "GPS": ("QCOM1472", True),
}
PATH_TOKEN = {
    "Drivers/Audio/RPC/ADSPRPC/qcadsprpc7150.inf",
    "Drivers/Audio/RPC/ADSPRPCD/qcadsprpcd7150.inf",
    "Drivers/Cellular/ModemBridge/qcmbrg7150.inf",
    "Drivers/SOC/HexagonLoader/qcpil7150.inf",
    "Extensions/HexagonLoader/qcpilEXT7150.inf",
    "Extensions/Subsystems/Audio/qcsubsys_ext_adsp7150.inf",
    "Extensions/Subsystems/Compute/qcsubsys_ext_cdsp7150.inf",
    "Extensions/Subsystems/Modem/qcsubsys_ext_mpss7150.inf",
    "Extensions/Subsystems/ModemConfig/mcfg_subsys_ext7150.inf",
}
HWID_ONLY = {
    "Drivers/Audio/ADCM/qcadcm7150.inf",
    "Drivers/Audio/Slimbus/qcslimbus7150.inf",
    "Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf",
    "Drivers/USBFn/Interfaces/ufnserialcomposite.inf",
    "Extensions/Audio/ACDB/qcacsp7150.inf",
}
SEC_EXPECT = {
    "Drivers/SOC/HexagonLoader/qcpil7150.inf": 0,
    "Extensions/HexagonLoader/qcpilEXT7150.inf": 1,
    "Extensions/Subsystems/Modem/qcsubsys_ext_mpss7150.inf": 3,
    "Extensions/Subsystems/Audio/qcsubsys_ext_adsp7150.inf": 3,
    "Extensions/Subsystems/Compute/qcsubsys_ext_cdsp7150.inf": 3,
    "Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf": 2,
    "Drivers/Subsystems/ProtectionDomainServiceRegistry/qcpdsr.inf": 0,
    "Drivers/SOC/Transports/QcTftpKmdf.inf": 0,
    "Drivers/Cellular/RemoteFS/Normal/qcremotefs7150.inf": 0,
    "Extensions/Subsystems/ModemConfig/mcfg_subsys_ext7150.inf": 0,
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


def bound_plain_ok(text):
    return "ACPI\\QCOM14DF" in text


def seed_segment():
    """Flip HID in tmp copy; return True iff bound check correctly FAILS."""
    src = VENDOR / "Drivers/SOC/HexagonLoader/qcpil7150.inf"
    text = read_inf(src)
    if SCRATCH.exists():
        shutil.rmtree(SCRATCH)
    SCRATCH.mkdir(parents=True)
    try:
        flipped = text.replace("QCOM14DF", "QCOM9999")
        dst = SCRATCH / "qcpil7150.inf"
        dst.write_text(flipped, encoding="utf-8")
        ok_live = bound_plain_ok(text)
        ok_flip = bound_plain_ok(dst.read_text(encoding="utf-8"))
        print(f"seed: live_bound={ok_live} flipped_bound={ok_flip} "
              f"copy={dst.relative_to(ROOT)}")
        return ok_live and not ok_flip
    finally:
        if SCRATCH.exists():
            shutil.rmtree(SCRATCH)
        parent = SCRATCH.parent
        if parent.exists() and not any(parent.iterdir()):
            parent.rmdir()


def patch_sec_count(rel):
    p = ROOT / "patches" / rel
    if not p.is_file():
        return -1
    return sum(1 for ln in p.read_text(errors="ignore").splitlines()
               if ln.startswith("+") and not ln.startswith("+++")
               and "SUBSYS_SEC07150" in ln)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed-only", action="store_true")
    args = ap.parse_args()

    if args.seed_only:
        ok = seed_segment()
        if ok:
            print("SEED-ONLY RESULT: FAIL (expected: flipped QCOM9999 "
                  "must fail bound check)")
            return 1
        print("SEED-ONLY RESULT: PASS (unexpected: flipped copy still bound)")
        return 0

    # --- merged8 inventory ---
    check(DSL.is_file(), f"merged8 DSL exists: {DSL.relative_to(ROOT)}")
    lines, devs = parse_dsl()
    check('Name (PSUB, "SEC07150")' in "\n".join(lines), "PSUB SEC07150 present")
    for group, label in ((CORE, "core"), (ADJ, "adjacent")):
        for name, (hid, sub) in sorted(group.items()):
            got = devs.get(name)
            check(got == (hid, sub),
                  f"{label} \\_SB.{name} HID={hid} _SUB={sub} (got {got})")
    check(devs.get("QWLN", (None,))[0] is None, "QWLN no _HID (got %r)" % (devs.get("QWLN"),))
    for neg in ("VENUS", "MODEM", "SLPI", "GFXSUC", "MBA"):
        check(neg not in devs, f"negative: no Device({neg}) in merged8")

    # --- vendor census ---
    check(VENDOR.is_dir(), f"vendor/drivers exists: {VENDOR.relative_to(ROOT)}")
    infs = sorted(VENDOR.rglob("*.inf")) if VENDOR.is_dir() else []
    check(len(infs) == 110, f"vendor INF total == 110 (got {len(infs)})")
    texts = {str(p.relative_to(VENDOR)): read_inf(p) for p in infs}
    path_tok, hwid_only, class_tok = set(), set(), set()
    for rel, txt in texts.items():
        low = rel.lower()
        if any(t in low for t in TOKENS):
            path_tok.add(rel)
            continue
        hit = False
        for ln in txt.splitlines():
            s = ln.strip()
            if re.match(r"%[^%]+%\s*=", s) and "," in s:
                hw = s.split(",", 1)[-1].lower()
                if any(t in hw for t in TOKENS):
                    hit = True
                    break
        if hit:
            hwid_only.add(rel)
        for ln in txt.splitlines():
            if re.match(r"\s*Class\s*=", ln, re.I):
                if any(t in ln.lower() for t in TOKENS):
                    class_tok.add(rel)
                break
    check(path_tok == PATH_TOKEN, f"path-token set == 9 expected (got {sorted(path_tok)})")
    check(hwid_only == HWID_ONLY, f"HWID-token-only set == 5 expected (got {sorted(hwid_only)})")
    check(class_tok == set(), f"Class-token set empty (got {sorted(class_tok)})")

    for rel, n in sorted(SEC_EXPECT.items()):
        txt = texts.get(rel, "")
        c = sum(1 for ln in txt.splitlines() if "SEC07150" in ln)
        check(c == n, f"SEC07150 count == {n}: {rel} (got {c})")

    plain = {
        "Drivers/SOC/HexagonLoader/qcpil7150.inf": "ACPI\\QCOM14DF",
        "Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf": "ACPI\\QCOM141E",
        "Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf ": "ACPI\\QCOM141D",
        "Drivers/Subsystems/ProtectionDomainServiceRegistry/qcpdsr.inf": "ACPI\\QCOM14DC",
        "Drivers/SOC/Transports/QcTftpKmdf.inf": "ACPI\\QCOM148B",
        "Drivers/Cellular/RemoteFS/Normal/qcremotefs7150.inf": "ACPI\\QCOM1417",
    }
    # (141D/1423/1422 plain lines all live in qcsubsys7150.inf)
    qsub = texts.get("Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf", "")
    for needle in ("ACPI\\QCOM141D", "ACPI\\QCOM1423", "ACPI\\QCOM1422"):
        check(needle in qsub, f"plain bound line in qcsubsys7150.inf: {needle}")
    for rel0, needle in list(plain.items()):
        rel = rel0.strip()
        check(needle in texts.get(rel, ""), f"plain bound {needle} in {rel}")

    ext_sec = [
        ("Extensions/HexagonLoader/qcpilEXT7150.inf", "DEV_14DF&SUBSYS_SEC07150"),
        ("Extensions/Subsystems/Modem/qcsubsys_ext_mpss7150.inf", "DEV_141E&SUBSYS_SEC07150"),
        ("Extensions/Subsystems/Modem/qcsubsys_ext_mpss7150.inf", "DEV_14DF&SUBSYS_SEC07150"),
        ("Extensions/Subsystems/Modem/qcsubsys_ext_mpss7150.inf", "DEV_14DC&SUBSYS_SEC07150"),
        ("Extensions/Subsystems/Audio/qcsubsys_ext_adsp7150.inf", "DEV_141D&SUBSYS_SEC07150"),
        ("Extensions/Subsystems/Compute/qcsubsys_ext_cdsp7150.inf", "DEV_1423&SUBSYS_SEC07150"),
    ]
    for rel, needle in ext_sec:
        check(needle in texts.get(rel, ""), f"ext SEC line {needle} in {rel}")

    # pil patches applied in vendor copy (winner values)
    check("HKR, PGCM, BaseAddress, %REG_DWORD%, 0x8D000000" in
          texts.get("Drivers/SOC/HexagonLoader/qcpil7150.inf", ""), "vendor PGCM winner base")
    check("SubsystemLoad\\MODEM, MemoryAddress, %REG_DWORD%, 0x8D000000" in
          texts.get("Extensions/Subsystems/Modem/qcsubsys_ext_mpss7150.inf", ""), "vendor MODEM winner addr")
    check("SubsystemLoad\\ADSP, MemoryReservation, %REG_DWORD%, 0x2800000" in
          texts.get("Extensions/Subsystems/Audio/qcsubsys_ext_adsp7150.inf", ""), "vendor ADSP winner reservation")
    check(patch_sec_count("moorea-pil-pgm.patch") == 3, "pil-pgm patch SEC added == 3")
    check(patch_sec_count("moorea-pil-ext-subsys.patch") == 7, "pil-ext patch SEC added == 7")

    # firmware path: %13% .mbn, no .mdt anywhere in INFs / bounded .sys
    check(all(".mdt" not in t.lower() for t in texts.values()), ".mdt absent in all 110 vendor INFs")
    for rel, needle in [
        ("Extensions/Subsystems/Modem/qcsubsys_ext_mpss7150.inf", "%13%\\qcmpss7150.mbn"),
        ("Extensions/Subsystems/Audio/qcsubsys_ext_adsp7150.inf", "%13%\\qcadsp7150.mbn"),
        ("Extensions/Subsystems/Compute/qcsubsys_ext_cdsp7150.inf", "%13%\\qccdsp7150.mbn"),
    ]:
        check(needle in texts.get(rel, ""), f"firmware %13% image {needle} in {rel}")
    for rel in ("Drivers/SOC/HexagonLoader/qcpil7150.sys",
                "Drivers/SOC/Transports/QcTftpKmdf.sys",
                "Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.sys"):
        p = VENDOR / rel
        check(p.is_file() and b".mdt" not in p.read_bytes(), f".mdt absent in {rel} (bounded bytes)")

    # audit + patch verdict tokens
    check(AUDIT.is_file(), "audit exists: acpi/PILWIN-AUDIT.md")
    if AUDIT.is_file():
        at = AUDIT.read_text(errors="ignore")
        for hid in ("QCOM14DF", "QCOM141E", "QCOM141D", "QCOM1423",
                    "QCOM14DC", "QCOM148B", "QCOM1422", "QCOM1417"):
            check(hid in at, f"audit mentions core HID {hid}")
        check("Patch verdict: NEGATIVE" in at, "audit patch verdict NEGATIVE token")
    check(not (ROOT / "patches/pilwin-subsys-fix.patch").exists(),
          "no patches/pilwin-subsys-fix.patch (NEGATIVE)")

    # seed segment (in-harness: flipped copy must fail, live must pass)
    check(seed_segment(), "seed: flipped QCOM9999 tmp INF copy FAILS bound check")

    print(f"RESULT: {'PASS' if not FAILS else 'FAIL'} "
          f"({len(FAILS)} failures, infs={len(infs)})")
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
