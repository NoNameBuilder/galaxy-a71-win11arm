#!/usr/bin/env python3
"""MCFG lane harness (stdlib only): merged8 AMSS + vendor mcfg INF + patch.

Default mode asserts live vendor/drivers state (SEC07150=0 residual in the
staged snapshot) plus patches/mcfg-subsys-fix.patch shape. --seed-only flips
NON_QSIP->NON_SEED in a tmp copy of the mcfg INF and must FAIL (exit 1).
Scratch: tmp/phase-mcfg/ only, removed on exit.
"""
import pathlib
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-mcfg"
DSL = ROOT / "acpi" / "merged8" / "a71-merged8.dsl"
AUDIT = ROOT / "acpi" / "MCFG-AUDIT.md"
PATCH = ROOT / "patches" / "mcfg-subsys-fix.patch"
VENDOR = ROOT / "vendor" / "drivers"
MCFG_REL = "Extensions/Subsystems/ModemConfig/mcfg_subsys_ext7150.inf"
MCFG = VENDOR / MCFG_REL

MODELS = [
    r"%AMSS.DeviceDesc% = SUBSYS_Device_AMSS_NON_QSIP_Ext, ACPI\VEN_QCOM&DEV_141E&SUBSYS_IDP07150",
    r"%AMSS.DeviceDesc% = SUBSYS_Device_AMSS_NON_QSIP_Ext, ACPI\VEN_QCOM&DEV_141E&SUBSYS_QRD07150",
]
SEC_LINE = r"%AMSS.DeviceDesc% = SUBSYS_Device_AMSS_NON_QSIP_Ext, ACPI\VEN_QCOM&DEV_141E&SUBSYS_SEC07150"


def decode(path):
    b = pathlib.Path(path).read_bytes()
    return b.decode("utf-16") if b"\x00" in b[:500] else b.decode("utf-8", errors="ignore")


def section_lines(text, name):
    out, on = [], False
    for line in text.splitlines():
        if line.strip() == f"[{name}]":
            on = True
            continue
        if on and line.startswith("["):
            break
        if on and line.strip():
            out.append(line)
    return out


def check_mcfg_text(text, fails, tag):
    def chk(cond, label):
        if not cond:
            fails.append(f"{tag}: {label}")

    for line in MODELS:
        chk(line in text, f"verbatim Models missing: {line[:60]}...")
    chk(text.count("SEC07150") == 0, "vendor snapshot SEC07150 must be 0 (residual)")
    chk(text.count("NON_QSIP") == 4, "NON_QSIP count must be 4 (2 Models + 2 section heads)")
    chk("Class       = Extension" in text, "Class=Extension")
    chk("ExcludeFromSelect = *" in text, "ControlFlags ExcludeFromSelect=*")
    chk("CopyFiles = QDBFiles, MCFG_Files" in text, "CopyFiles QDBFiles+MCFG_Files")
    chk("MCFG_Files = 13, \\MCFG" in text, "DestinationDirs MCFG_Files=13,\\MCFG")
    chk(text.count("SubsystemLoad") == 0, "no SubsystemLoad keys (not a PIL load INF)")
    chk(text.count("ImagePath") == 0, "no ImagePath keys (not a PIL load INF)")
    chk(r"modem_pr\mcfg\configs" in text, "TFTP remote modem_pr\\mcfg\\configs present")
    sdf = [l for l in section_lines(text, "SourceDisksFiles") if l.startswith("mcfg_")]
    chk(len(sdf) == 231, f"SourceDisksFiles mcfg_* entries ==231 (got {len(sdf)})")
    chk(len(section_lines(text, "SourceDisksFiles")) == 241,
        "SourceDisksFiles total entries ==241 (231 mcfg_* + 9 mbn_* + qdsp6m.qdb)")
    mf = section_lines(text, "MCFG_Files")
    chk(len(mf) == 240, f"[MCFG_Files] entries ==240 (got {len(mf)})")


def main(argv):
    seed_only = "--seed-only" in argv
    fails = []
    try:
        if not seed_only:
            # merged8: AMSS scope + SEC _SUB, MODEM/MCFG/QMI token negatives
            dsl = DSL.read_text(errors="ignore")
            for tok, label in [
                ('Name (PSUB, "SEC07150")', "PSUB SEC07150"),
                ("Device (AMSS)", "AMSS Device scope"),
                ('Name (_HID, "QCOM141E")', "AMSS _HID QCOM141E"),
                (r"Alias (\_SB.PSUB, _SUB)", "AMSS _SUB alias"),
            ]:
                if tok not in dsl:
                    fails.append(f"merged8: missing {label}")
            for tok in ("MODEM", "MCFG", "QMI"):
                if tok in dsl:
                    fails.append(f"merged8: token {tok} must be absent (0 hits)")

            # vendor mcfg INF (live) + on-disk MCFG payload dir
            check_mcfg_text(decode(MCFG), fails, "vendor mcfg")
            mcfg_dir = MCFG.parent / "MCFG"
            nfiles = len(list(mcfg_dir.iterdir())) if mcfg_dir.is_dir() else -1
            if nfiles != 240:
                fails.append(f"vendor MCFG dir files ==240 (got {nfiles})")

            # vendor-wide: NON_QSIP lives in exactly one INF (this one)
            hits = sorted(
                str(p.relative_to(VENDOR))
                for p in VENDOR.rglob("*.inf")
                if "NON_QSIP" in decode(p)
            )
            if hits != [MCFG_REL]:
                fails.append(f"vendor NON_QSIP INF set must be {[MCFG_REL]} (got {hits})")

            # primary-bind fallback + sibling ext SEC precedent (same DEV_141E)
            base = decode(VENDOR / "Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf")
            if r"ACPI\QCOM141E" not in base:
                fails.append("qcsubsys: plain ACPI\\QCOM141E fallback missing")
            if "DEV_141E&SUBSYS_SEC07150" not in base:
                fails.append("qcsubsys: DEV_141E&SUBSYS_SEC07150 missing")
            ext = decode(VENDOR / "Extensions/Subsystems/Modem/qcsubsys_ext_mpss7150.inf")
            if "DEV_141E&SUBSYS_SEC07150" not in ext:
                fails.append("ext_mpss: DEV_141E&SUBSYS_SEC07150 missing")

            # patch: exactly one added SEC line, one target file, no removals
            if not PATCH.exists():
                fails.append("patches/mcfg-subsys-fix.patch missing (POSITIVE verdict)")
            else:
                ptxt = PATCH.read_bytes().decode("utf-8", errors="ignore")
                if f"a/{MCFG_REL}" not in ptxt or f"b/{MCFG_REL}" not in ptxt:
                    fails.append("patch: target must be BSP path " + MCFG_REL)
                added = [l.strip() for l in ptxt.splitlines() if l.startswith("+") and not l.startswith("+++")]
                removed = [l for l in ptxt.splitlines() if l.startswith("-") and not l.startswith("---")]
                if added != ["+" + SEC_LINE]:
                    fails.append(f"patch: added lines must be exactly [SEC line] (got {added})")
                if removed:
                    fails.append(f"patch: no removed lines expected (got {removed})")

            # audit verdict tokens
            if not AUDIT.exists():
                fails.append("acpi/MCFG-AUDIT.md missing")
            else:
                atxt = AUDIT.read_text(errors="ignore")
                for tok in ("NON_QSIP", "SEC07150=0", "mcfg-subsys-fix.patch", "QCOM141E"):
                    if tok not in atxt:
                        fails.append(f"audit: missing token {tok}")

            for f in fails:
                print(f"FAIL {f}")
            if fails:
                print(f"RESULT: FAIL ({len(fails)} asserts)")
                return 1
            print("RESULT: PASS")
            return 0

        # seed-only: flip token in tmp copy, check must FAIL
        seed_dir = SCRATCH / "test-mcfg-seed"
        seed_dir.mkdir(parents=True, exist_ok=True)
        flipped = decode(MCFG).replace("NON_QSIP", "NON_SEED")
        (seed_dir / "mcfg_subsys_ext7150.inf").write_text(flipped, encoding="utf-8")
        sfails = []
        check_mcfg_text(flipped, sfails, "seed")
        if sfails:
            print(f"SEED-ONLY RESULT: FAIL (expected, flipped NON_QSIP->NON_SEED; {len(sfails)} asserts)")
            return 1
        print("SEED-ONLY RESULT: UNEXPECTED PASS (seed did not flip check)")
        return 0
    finally:
        # scratch cleanup (tmp/phase-mcfg only)
        seed_dir = SCRATCH / "test-mcfg-seed"
        if seed_dir.exists():
            shutil.rmtree(seed_dir, ignore_errors=True)
        if SCRATCH.exists() and not any(SCRATCH.iterdir()):
            SCRATCH.rmdir()


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
