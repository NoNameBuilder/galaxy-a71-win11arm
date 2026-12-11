#!/usr/bin/env python3
"""Proof harness for acpi/UKE-UFS-AUDIT.md (UKE UFS SM7150 portability). Stdlib only.

Method (stated): LIVE mode scans the uke-woa clone (MuxYang/uke-woa-repository
@7051f4a, default tmp/phase-uke/uke-woa): decodes uke_ufs.inf Models/Class/
service/params, scans drivers/uke-ufs for PE binaries (struct-parses the PE
Machine field; ARM64 = 0xAA64), and greps source for the audit's grep terms
(SM7675 strings, hardcoded phys bases 0x1D8[47]000, Pad7 window literals,
UFS_QCOM_REG_UFS_CFG1=0x00D8). Every grep hit (basename:line) must be cited
in acpi/UKE-UFS-AUDIT.md (coverage assert). When the clone is cleaned,
RECORDED-FALLBACK mode uses embedded fixtures (INF Models lines + key
constants + recorded grep hits, all cited from the audit) and still asserts
the audit, perfect2 UFS0, and DT facts; mode is printed (LIVE vs
RECORDED-FALLBACK). --seed copies drivers/uke-ufs to a scratch tree under
tmp/phase-uke/, appends a fake hardcoded-base SM7675 line to the copy of
uke_ufs_hw.h, and re-runs: coverage + no-hardcoded-base must FAIL.
Exit 0 PASS / 1 FAIL.
"""
import argparse
import re
import shutil
import struct
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "acpi" / "UKE-UFS-AUDIT.md"
PERFECT2 = ROOT / "acpi" / "perfect2" / "a71-perfect2.dsl"
DT = Path("/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi")

# Recorded at audit time @7051f4a (drivers/uke-ufs); used only post-cleanup.
INF_MODELS_LINES = [
    "%UkeUfs.DeviceDesc% = UkeUfs_Inst, ACPI\\UKE0001",
    "%UkeUfs.DeviceDesc% = UkeUfs_Inst, ACPI\\QCOM24A5",
]
INF_FIXTURE = "\n".join([
    "Class       = SCSIAdapter",
    "ClassGuid   = {4D36E97B-E325-11CE-BFC1-08002BE10318}",
    "CatalogFile = uke_ufs.cat",
    "StartType      = 0 ; SERVICE_BOOT_START",
    "ServiceBinary  = %13%\\uke_ufs.sys",
    'HKR,, "HighSpeedGearMode", 0x00010001, 3',
    'HKR,, "HSSeries",          0x00010001, 2',
    'HKR,, "NumLanes",          0x00010001, 2',
    'HKR,, "ReadOnlyMode",      0x00010001, 1',
    'HKR, "Parameters",        "BusType",           0x00010001, 0x13',
] + INF_MODELS_LINES)
# (basename, lineno) for every grep hit @7051f4a; audit must cite each.
RECORDED_HITS = {
    ("README.md", 16), ("README.md", 35), ("README.md", 39), ("build.py", 2),
    ("uke_ufs_hw.h", 42), ("uke_ufs_hw.h", 45), ("uke_ufs_hw.h", 47),
    ("uke_ufs_hw.h", 50), ("uke_ufs_hw.h", 93), ("uke_ufs_hw.h", 94),
    ("uke_ufs_hwinit.c", 481), ("uke_ufs_hwinit.c", 684),
    ("uke_ufs_hwinit.c", 685), ("uke_ufs_storport.c", 26),
    ("uke_ufs.inf", 4), ("uke_ufs.inf", 78), ("uke_ufs.inf", 79),
    ("uke_ufs.inf", 80),
}
RECORDED_PHYS_HITS = []  # 0x1D8[47]000 hardcoded-base hits @7051f4a: none
GREP_TERMS = [
    ("sm7675", re.compile(r"SM7675")),
    ("phys-base", re.compile(r"0[xX]0*1d8[47]000", re.I)),
    ("pad7-window", re.compile(r"32455424|61949946")),
    ("cfg1-0xd8", re.compile(r"UFS_QCOM_REG_UFS_CFG1\s+0x00D8")),
]
counts = {"PASS": 0, "FAIL": 0, "WARN": 0}


def emit(status, check, msg):
    counts[status] += 1
    print(f"{status} {check} {msg}".rstrip())


def grep_hits(ufs_dir):
    """{(basename, lineno): [terms]} over text files under drivers/uke-ufs."""
    hits = {}
    for p in sorted(ufs_dir.rglob("*")):
        if not p.is_file() or p.suffix.lower() not in (".c", ".h", ".inf", ".md", ".py"):
            continue
        for i, line in enumerate(p.read_text(errors="ignore").splitlines(), 1):
            for label, pat in GREP_TERMS:
                if pat.search(line):
                    hits.setdefault((p.name, i), []).append(label)
    return hits


def pe_machine(path):
    """PE Machine u16 via struct parse (MZ header + e_lfanew), or None."""
    data = path.read_bytes()
    if len(data) < 0x40 or data[:2] != b"MZ":
        return None
    (e_lfanew,) = struct.unpack_from("<I", data, 0x3C)
    if e_lfanew + 6 > len(data) or data[e_lfanew:e_lfanew + 4] != b"PE\x00\x00":
        return None
    (machine,) = struct.unpack_from("<H", data, e_lfanew + 4)
    return machine


def ufs0_block(text):
    m = re.search(r"Device\s*\(\s*UFS0\s*\)", text)
    if not m:
        return ""
    brace = text.find("{", m.end())
    depth, i = 0, brace
    while 0 <= i < len(text):
        if text[i] == "{":
            depth += 1
        elif text[i] == "}":
            depth -= 1
            if depth == 0:
                return text[brace:i]
        i += 1
    return text[brace:]


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--uke", help="default <root>/tmp/phase-uke/uke-woa")
    ap.add_argument("--audit", help="default <root>/acpi/UKE-UFS-AUDIT.md")
    ap.add_argument("--seed", action="store_true",
                    help="append fake hardcoded-base SM7675 line to a scratch copy (must FAIL)")
    ap.add_argument("--keep-tmp", action="store_true")
    args = ap.parse_args(argv)
    audit_path = Path(args.audit) if args.audit else AUDIT
    uke = Path(args.uke) if args.uke else ROOT / "tmp" / "phase-uke" / "uke-woa"
    if not audit_path.exists():
        emit("FAIL", "input", f"audit not found: {audit_path}")
    if not PERFECT2.exists():
        emit("FAIL", "input", f"perfect2 DSL not found: {PERFECT2}")
    if counts["FAIL"]:
        print("RESULT FAIL"); return 1
    audit_text = audit_path.read_text(errors="ignore")

    scratch = None
    try:
        if args.seed:
            scratch_root = ROOT / "tmp" / "phase-uke"
            scratch_root.mkdir(parents=True, exist_ok=True)
            scratch = Path(tempfile.mkdtemp(prefix="seed-", dir=str(scratch_root)))
            dst = scratch / "drivers" / "uke-ufs"
            shutil.copytree(uke / "drivers" / "uke-ufs", dst)
            hw = dst / "src" / "uke_ufs_hw.h"
            with hw.open("a") as f:
                f.write("\n#define UKE_SEED_FAKE_BASE 0x1D84000 /* SEED SM7675 */\n")
            uke = scratch
            print("INFO SEED: fake hardcoded-base line appended to scratch copy of uke_ufs_hw.h")

        ufs_dir = uke / "drivers" / "uke-ufs"
        live = ufs_dir.is_dir()
        inf_path = ufs_dir / "uke_ufs.inf"
        if live:
            print(f"INFO corpus-mode LIVE (uke={uke})")
            inf_text = inf_path.read_text(errors="ignore") if inf_path.exists() else ""
            hits = grep_hits(ufs_dir)
            phys_hits = sorted(k for k, v in hits.items() if "phys-base" in v)
        else:
            emit("WARN", "corpus-fallback",
                 f"uke clone absent ({ufs_dir}); using recorded fixtures @7051f4a"
                 " — rerun clone for live proof")
            print("INFO corpus-mode RECORDED-FALLBACK (post-cleanup)")
            inf_text = INF_FIXTURE
            hits = {k: ["recorded"] for k in RECORDED_HITS}
            phys_hits = list(RECORDED_PHYS_HITS)

        # ---- INF: plain QCOM24A5 bind, class/service/params decode ----
        qcom_lines = [l.strip() for l in inf_text.splitlines()
                      if "QCOM24A5" in l and "UkeUfs_Inst" in l]
        plain_ok = (len(qcom_lines) == 1
                    and qcom_lines[0].rstrip().endswith("ACPI\\QCOM24A5")
                    and "QCOM24A5&" not in inf_text and "SUBSYS" not in inf_text)
        emit("PASS" if plain_ok else "FAIL", "inf-bind-plain",
             f"QCOM24A5 Models lines={qcom_lines} (exactly 1, plain ACPI\\QCOM24A5,"
             " no &REV/SUBSYS suffix)")
        decode_need = ["SCSIAdapter", "{4D36E97B-E325-11CE-BFC1-08002BE10318}",
                       "CatalogFile = uke_ufs.cat", "SERVICE_BOOT_START",
                       "%13%\\uke_ufs.sys", '"NumLanes",          0x00010001, 2',
                       '"ReadOnlyMode",      0x00010001, 1']
        missing = [s for s in decode_need if s not in inf_text]
        emit("PASS" if not missing else "FAIL", "inf-decode",
             f"INF Class/GUID/service/params present; missing={missing}")

        # ---- binary arch (PE Machine) or recorded absence ----
        if live:
            pes = sorted(p for p in ufs_dir.rglob("*")
                         if p.is_file() and p.suffix.lower() in (".sys", ".dll", ".exe"))
            cats = sorted(p for p in ufs_dir.rglob("*")
                          if p.is_file() and p.suffix.lower() == ".cat")
            if pes:
                bad = []
                for p in pes:
                    mach = pe_machine(p)
                    if mach != 0xAA64:
                        bad.append(f"{p.name}=0x{mach:04X}" if mach is not None
                                   else f"{p.name}=not-PE")
                emit("PASS" if not bad else "FAIL", "binary-arch",
                     f"PE binaries={len(pes)} cats={len(cats)} non-ARM64={bad} (want 0xAA64)")
            else:
                ok = "no .sys" in audit_text.lower()
                emit("PASS" if ok else "FAIL", "binary-arch",
                     f"no .sys/.dll/.exe in clone (PES=0 cats={len(cats)});"
                     " source-only claim in audit")
        else:
            ok = "no .sys" in audit_text.lower()
            emit("PASS" if ok else "FAIL", "binary-arch",
                 "RECORDED: 0 PE binaries in clone @7051f4a; source-only claim in audit")

        # ---- grep coverage: every hit cited basename:line in audit ----
        uncited = [f"{b}:{n}" for (b, n) in sorted(hits) if f"{b}:{n}" not in audit_text]
        emit("PASS" if not uncited else "FAIL", "grep-coverage",
             f"{len(hits)} grep hits (SM7675/phys/window/cfg1-0xd8), uncited={uncited}")
        emit("PASS" if not phys_hits else "FAIL", "no-hardcoded-base",
             f"hardcoded phys-base hits={phys_hits} (want 0; MMIO via _CRS)")
        if live and not args.seed:
            emit("PASS" if set(hits) == RECORDED_HITS else "FAIL", "grep-pin",
                 f"live hit set == recorded @7051f4a pin ({len(RECORDED_HITS)}); "
                 f"extra={sorted(set(hits) - RECORDED_HITS)} missing={sorted(RECORDED_HITS - set(hits))}")
        elif live and args.seed:
            emit("FAIL", "grep-pin",
                 "seed run: hit set intentionally differs from pin (fake base line)")

        # ---- perfect2 UFS0 + DT facts + verdict ----
        blk = ufs0_block(PERFECT2.read_text(errors="ignore"))
        p_ok = ('"QCOM24A5"' in blk and "0x01D84000" in blk and "0x00014000" in blk
                and re.search(r"\{\s*297\s*\}", blk) is not None)
        emit("PASS" if p_ok else "FAIL", "perfect2-ufs0",
             "perfect2 UFS0 _HID QCOM24A5, _CRS 0x01D84000 len 0x00014000, IRQ {297}")
        if DT.exists():
            dtext = DT.read_text(errors="ignore")
            dt_ok = ("0x01d84000 0 0x3000" in dtext and "lanes-per-direction = <1>" in dtext
                     and "GIC_SPI 265" in dtext and "0x01d87000 0 0xddc" in dtext)
            emit("PASS" if dt_ok else "FAIL", "dt-facts-live",
                 "sm7150.dtsi HC 0x1d84000/0x3000, PHY 0x1d87000/0xddc, SPI265, lanes=1")
        else:
            emit("WARN", "dt-facts", "sm7150.dtsi absent; DT facts below from recorded fixtures")
        dt_claims = ["0x01d84000", "0x3000", "lanes-per-direction", "GIC_SPI 265"]
        dt_missing = [s for s in dt_claims if s.lower() not in audit_text.lower()]
        emit("PASS" if not dt_missing else "FAIL", "dt-facts-audit",
             f"audit cites DT facts; missing={dt_missing}")
        emit("PASS" if "REBUILD-WITH-PORT" in audit_text else "FAIL", "verdict",
             "audit verdict REBUILD-WITH-PORT present")

        total = sum(counts.values())
        print(f"SUMMARY pass={counts['PASS']} fail={counts['FAIL']} warn={counts['WARN']} / {total} checks")
        result = "FAIL" if counts["FAIL"] else "PASS"
        print(f"RESULT {result}")
        return 1 if counts["FAIL"] else 0
    finally:
        if scratch is not None:
            if args.keep_tmp:
                print(f"INFO kept temp dir: {scratch}")
            else:
                shutil.rmtree(scratch, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main())
