#!/usr/bin/env python3
"""FDMEMMAP harness (stdlib only).

Asserts FDMEMMAP-AUDIT.md tokens (FD shas, heap0 counts,
DisplayReEnabler FD10-absent, boot.img shas) against source
reports/audits and live out/ bytes (sha256 + raw heap counts).

Usage: python3 scripts/test-fdmemmap.py [--seed] [--audit PATH]
Exit: 0 PASS, 1 FAIL, 2 BLOCKED.
--seed: copy audit to tmp/phase-fdmemmap/audit-seed.md, flip
FD10-heap0=2 -> =1 in the copy, verify copy -> FAIL rc1,
production audit untouched, seed copy removed.
"""
import hashlib
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-fdmemmap"

# fd-name -> (artifact, sha256, heap0, upper, report-file)
FDS = {
    "FD2": ("out/SILICIUM_UEFI-windows2.fd",
            "0c30ac8a31ef3a4b5460fd7c67fec76bea1ac57c1745c0d3abbe377d40a0c82f", 2, 0, "FD2-REPORT.md"),
    "FD5": ("out/SILICIUM_UEFI-windows5.fd",
            "b2aba2929ca94249e3bf9488627ff0cfb4c0bc556eb9f579ee47b5f1e3f3a852", 1, 1, "FD5-REPORT.md"),
    "FD8": ("out/SILICIUM_UEFI-windows8.fd",
            "eb07c96378856d172b328c18327e4616b4c59ca19b0aa9b6ce6ef7c51a3987e4", 1, 1, "FD8-REPORT.md"),
    "FD9": ("out/SILICIUM_UEFI-windows9.fd",
            "4a52da9aa3e4d8cfcb19296153f43ed456759303e28e8299e9f4fe1646f794fc", 1, 1, "FD9-REPORT.md"),
    "FD10": ("out/SILICIUM_UEFI-windows10.fd",
             "11e997300a25db0125d674b1c28aaaa0837b322ad62689d631f56730d73ed1dd", 2, 0, "FD10-REPORT.md"),
    "FD11": ("out/SILICIUM_UEFI-windows11.fd",
             "5989059b2c50f770c6deff5f02b091fe588cfa177bc0598f67d9c99425250da1", 2, 0, "FD11IASL-AUDIT.md"),
}
BOOTIMGS = {
    "out/Mu-a71-boot-bisect.img": ("c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82", "BISECT-AUDIT.md"),
    "out/Mu-a71-boot9.img": ("4e8d31c83ecf82762b187b8b5994f28ac8a2de16e4f4fa0c457a0aa0d39c4143", None),
    "out/Mu-a71-boot10.img": ("ccc3478ce91fc487e284852c04f9644d55fd15ec1e891eeef306ece3a2abc032", "BOOT10-AUDIT.md"),
    "out/Mu-a71-boot11.img": ("592331d97f6d4a1786841ba22e7d51cbd58614f8b2250d2ad0594d2db8e94c17", "BOOT11-AUDIT.md"),
}

fails = []
passes = 0


def check(cond, label):
    global passes
    if cond:
        passes += 1
        print(f"PASS {label}")
    else:
        fails.append(label)
        print(f"FAIL {label}")


def read_rel(rel):
    p = ROOT / rel
    return p.read_text(errors="replace") if p.exists() else None


def verify_audit(audit_text, label_prefix=""):
    for name, (art, sha, heap0, upper, report) in FDS.items():
        p = f"{label_prefix}{name}"
        check(sha in audit_text, f"{p} audit embeds sha {sha[:12]}")
        check(f"{name}-heap0={heap0} upper={upper}" in audit_text,
              f"{p} audit heap token heap0={heap0} upper={upper}")
        rep = read_rel(report)
        check(rep is not None and sha in rep, f"{p} {report} embeds sha")
        fp = ROOT / art
        if not fp.exists():
            check(False, f"{p} live artifact present {art}")
            continue
        data = fp.read_bytes()
        check(hashlib.sha256(data).hexdigest() == sha, f"{p} live sha {art}")
        check(data.count(b"DXE Heap\x00") == heap0, f"{p} live heap0={heap0}")
        check(data.count(b"DXE Heap Upper") == upper, f"{p} live upper={upper}")
    for art, (sha, report) in BOOTIMGS.items():
        check(sha in audit_text, f"boot audit embeds sha {art} {sha[:12]}")
        fp = ROOT / art
        check(fp.exists() and hashlib.sha256(fp.read_bytes()).hexdigest() == sha,
              f"boot live sha {art}")
        if report:
            rep = read_rel(report)
            check(rep is not None and sha in rep, f"boot {report} embeds sha {art}")
    # DisplayReEnabler: present FD9, absent FD10
    check("DisplayReEnablerDxe absent" in audit_text, "audit FD10 DisplayReEnabler absent token")
    fd10fv = read_rel("acpi/FD10FV-AUDIT.md")
    check(fd10fv is not None and "GONE in FD10" in fd10fv, "FD10FV DisplayReEnabler GONE in FD10")
    fd9rep = read_rel("FD9-REPORT.md")
    check(fd9rep is not None and "DisplayReEnablerDxe" in fd9rep and "contains DisplayReEnablerDxe" in fd9rep,
          "FD9 report DisplayReEnabler present token")
    # Heap rename tokens
    check("0x9A917000+0x12E9000" in audit_text, "audit heap segment 0x9A917000+0x12E9000")
    check("0x97700000+0x4500000" in audit_text, "audit pristine heap 0x97700000+0x4500000")
    hang = read_rel("acpi/HANG-AUDIT.md")
    check(hang is not None and "DXE Heap Upper" in hang and "first divergence" in hang,
          "HANG fwregions first divergence token")
    gcd = read_rel("acpi/GCD-AUDIT.md")
    check(gcd is not None and "Minimal" in gcd and "0x1D2000" in gcd, "GCD Minimal token")
    check("memmap-fwregions" in audit_text and "First-risky" in audit_text, "audit first-risky fwregions verdict")


def main():
    args = sys.argv[1:]
    seed = "--seed" in args
    audit_path = ROOT / "FDMEMMAP-AUDIT.md"
    if "--audit" in args:
        audit_path = pathlib.Path(args[args.index("--audit") + 1])
        if not audit_path.is_absolute():
            audit_path = (ROOT / audit_path).resolve()
    if not audit_path.exists():
        print(f"BLOCKED audit absent: {audit_path}")
        return 2
    text = audit_path.read_text(errors="replace")

    if seed:
        token = "FD10-heap0=2"
        if token not in text:
            print(f"FAIL seed token {token} not in audit")
            return 1
        before = hashlib.sha256(text.encode()).hexdigest()
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "audit-seed.md"
        seeded = text.replace(token, "FD10-heap0=1", 1)
        seed_path.write_text(seeded)
        print(f"SEED flipped {token} -> FD10-heap0=1 in {seed_path.relative_to(ROOT)}")
        verify_audit(seeded, label_prefix="seed:")
        # production untouched?
        now = hashlib.sha256((ROOT / "FDMEMMAP-AUDIT.md").read_text(errors="replace").encode()).hexdigest()
        check(now == before, "seed: production audit untouched")
        try:
            seed_path.unlink()
            if not any(SCRATCH.iterdir()):
                SCRATCH.rmdir()
        except OSError:
            pass
        print(f"RESULT seed passes={passes} fails={len(fails)}")
        return 1 if fails else 0

    verify_audit(text)
    print(f"RESULT passes={passes} fails={len(fails)}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
