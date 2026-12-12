#!/usr/bin/env python3
"""BISECTPROTO harness (stdlib only).

Asserts BISECT-PROTOCOL.md tokens (bisect/boot11/boot10 shas+sizes,
exact heimdall flash cmds, outcome classes (A)/(B)/(C)/(D),
MemoryBaseAddress/MemoryProfileInit/:529/Gcd2791 lines, stage
headings, safety/AP/detect tokens) against the source audits/reports
and live out/ artifacts (sha256 + size).

Usage: python3 scripts/test-bisectproto.py [--seed] [--doc PATH]
Exit: 0 PASS, 1 FAIL, 2 BLOCKED.
--seed: strip outcome (B) in a tmp/phase-bisectproto/ copy
(all "(B)" -> "(Z)"), verify copy -> FAIL rc1 expected,
production doc untouched, seed copy removed.
"""
import hashlib
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-bisectproto"

BISECT_SHA = "c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82"
BOOT11_SHA = "592331d97f6d4a1786841ba22e7d51cbd58614f8b2250d2ad0594d2db8e94c17"
BOOT10_SHA = "ccc3478ce91fc487e284852c04f9644d55fd15ec1e891eeef306ece3a2abc032"
AP_NAME = ("AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_"
           "REV00_user_low_ship_MULTI_CERT.tar.md5.zip")
# GUIDE45 fold: BISECT-PROTOCOL.md:67 live is the meta name; AP_NAME
# above kept only for SOURCE_TOKENS vs TEST-GUIDE.md GUIDE2 (:540,
# still non-meta live).
AP_META = ("AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_"
           "REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip")

# (token, label) — checked against raw text or whitespace-normalized text
DOC_TOKENS = [
    (BISECT_SHA, "bisect sha"),
    (BOOT11_SHA, "boot11 sha"),
    (BOOT10_SHA, "boot10 sha"),
    ("1517568 B", "bisect size 1517568"),
    ("1564672 B", "boot11 size 1564672"),
    ("1533952 B", "boot10 size 1533952"),
    ("heimdall flash --BOOT out/Mu-a71-boot-bisect.img", "heimdall bisect cmd"),
    ("heimdall flash --BOOT out/Mu-a71-boot11.img", "heimdall boot11 cmd"),
    ("adb reboot download", "adb reboot download"),
    ("(A)", "outcome class A"),
    ("(B)", "outcome class B"),
    ("(C)", "outcome class C"),
    ("(D)", "outcome class D"),
    ("DxeMain: MemoryBaseAddress=0x... MemoryLength=0x...", "MemoryBaseAddress line"),
    ("MemoryProfileInit MemoryProfileContext - 0x...", "MemoryProfileInit line"),
    ("ASSERT [DxeCore] MemoryProtectionSupport.c(529): (*Length & 0xFFF) == 0",
     "candidate :529 text"),
    ("ASSERT [DxeCore] Gcd.c(2791): Length >= MinimalMemorySizeNeeded",
     "candidate Gcd.c(2791) text"),
    ("MinimalMemorySizeNeeded", "MinimalMemorySizeNeeded token"),
    ("Stage 0", "Stage 0 heading"),
    ("Stage 1", "Stage 1 heading"),
    ("Stage 2", "Stage 2 heading"),
    ("Stage 3", "Stage 3 heading"),
    ("VolDn+Power", "VolDn+Power power-off"),
    ("10 s", "10 s hold"),
    ("heimdall detect", "heimdall detect gate"),
    (AP_META, "stock AP filename (GUIDE45 meta)"),
    ("only if FD2 passes", "FD2-first gate"),
    ("not a fix", "boot11 not-a-fix"),
    ("no scrollback", "FB no scrollback"),
    ("stock AP present (`AP-PRESENT: YES`)", "stock AP present warning (GUIDE45)"),
    ("present locally now (5853721210 B)", "stock AP present locally size (GUIDE45)"),
]

# (relpath, token, label) cross-source token checks
SOURCE_TOKENS = [
    ("BISECTREADY-AUDIT.md", BISECT_SHA, "BISECTREADY bisect sha"),
    ("BISECTREADY-AUDIT.md", "1517568", "BISECTREADY bisect size"),
    ("BOOT11-AUDIT.md", BOOT11_SHA, "BOOT11 boot11 sha"),
    ("BOOT11-AUDIT.md", "do not flash as a fix", "BOOT11 not-a-fix gate"),
    ("FDMEMMAP-AUDIT.md", "only if FD2 passes DxeCore", "FDMEMMAP boot11 gate"),
    ("FDMEMMAP-AUDIT.md", BISECT_SHA, "FDMEMMAP bisect sha"),
    ("acpi/DXESEQ-AUDIT.md", "MemoryProfileInit MemoryProfileContext",
     "DXESEQ MemoryProfileInit line"),
    ("acpi/DXESEQ-AUDIT.md", "MemoryBaseAddress=0x%Lx", "DXESEQ MemoryBaseAddress line"),
    ("acpi/DXESEQ-AUDIT.md", "MemoryProtectionSupport.c(529)", "DXESEQ :529 line"),
    ("acpi/ASSERTSCAN-AUDIT.md",
     "ASSERT [DxeCore] MemoryProtectionSupport.c(529): (*Length & 0xFFF) == 0",
     "ASSERTSCAN :529 text"),
    # ASSERTSCAN screen numbers are binary immediates: Gcd.c(2518),
    # not FD10-tree source :2791 (ASSERTSCAN §1/§3; GAP529 §5).
    # DOC_TOKENS above keeps 2791: BISECT-PROTOCOL.md (unchanged here)
    # still carries the source-numbered candidate text verbatim.
    ("acpi/ASSERTSCAN-AUDIT.md",
     "ASSERT [DxeCore] Gcd.c(2518): Length >= MinimalMemorySizeNeeded",
     "ASSERTSCAN Gcd2518 text"),
    ("acpi/HOBSRC-AUDIT.md", "Ranked hypotheses", "HOBSRC ranking heading"),
    ("TEST-GUIDE.md", "heimdall flash --BOOT out/Mu-a71-boot10.img",
     "TEST-GUIDE GUIDE2 boot10 flash cmd"),
    ("TEST-GUIDE.md", AP_NAME, "TEST-GUIDE AP filename"),
    ("FD10-REPORT.md", "adb reboot download", "FD10 adb reboot download"),
    ("FD10-REPORT.md", "heimdall flash --BOOT out/Mu-a71-boot10.img",
     "FD10 heimdall boot10 cmd"),
]

ARTIFACTS = [
    ("out/Mu-a71-boot-bisect.img", 1517568, BISECT_SHA),
    ("out/Mu-a71-boot11.img", 1564672, BOOT11_SHA),
    ("out/Mu-a71-boot10.img", 1533952, BOOT10_SHA),
]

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


def verify_doc(text, prefix=""):
    norm = re.sub(r"\s+", " ", text)
    for token, label in DOC_TOKENS:
        check(token in text or token in norm, f"{prefix}doc token: {label}")
    for rel, token, label in SOURCE_TOKENS:
        src = read_rel(rel)
        check(src is not None and token in src, f"{prefix}source: {label} ({rel})")
    for rel, size, sha in ARTIFACTS:
        fp = ROOT / rel
        if not fp.exists():
            check(False, f"{prefix}live artifact present {rel}")
            continue
        data = fp.read_bytes()
        check(len(data) == size, f"{prefix}live size {rel} == {size}")
        check(hashlib.sha256(data).hexdigest() == sha, f"{prefix}live sha {rel}")


def main():
    args = sys.argv[1:]
    seed = "--seed" in args
    doc_path = ROOT / "BISECT-PROTOCOL.md"
    if "--doc" in args:
        doc_path = pathlib.Path(args[args.index("--doc") + 1])
        if not doc_path.is_absolute():
            doc_path = (ROOT / doc_path).resolve()
    if not doc_path.exists():
        print(f"BLOCKED protocol doc absent: {doc_path}")
        return 2
    text = doc_path.read_text(errors="replace")

    if seed:
        token = "(B)"
        if token not in text:
            print(f"FAIL seed token {token} not in doc")
            return 1
        before = hashlib.sha256(text.encode()).hexdigest()
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "doc-seed.md"
        seeded = text.replace(token, "(Z)")
        seed_path.write_text(seeded)
        print(f"SEED stripped outcome {token} -> (Z) (all occurrences) "
              f"in {seed_path.relative_to(ROOT)}")
        verify_doc(seeded, prefix="seed:")
        prod = ROOT / "BISECT-PROTOCOL.md"
        now = hashlib.sha256(
            prod.read_text(errors="replace").encode()).hexdigest() if prod.exists() else None
        check(now == before, "seed: production doc untouched")
        try:
            seed_path.unlink()
            if not any(SCRATCH.iterdir()):
                SCRATCH.rmdir()
        except OSError:
            pass
        print(f"RESULT seed passes={passes} fails={len(fails)}")
        return 1 if fails else 0

    verify_doc(text)
    print(f"RESULT passes={passes} fails={len(fails)}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
