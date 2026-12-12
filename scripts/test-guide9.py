#!/usr/bin/env python3
"""GUIDE9 harness (stdlib only).

Asserts BISECT-PROTOCOL.md memmaprev outcome-B + seclog outcome-A1
tokens (memmaprev
image sha256 prefix 731d8033 + full sha/size, 82 descriptors,
R08+R09+R11 omitted, exact heimdall memmaprev flash cmd, outcome
classes (B1)/(B2) with cause phrases, heap-fix deviation wording,
asset-not-fix gate, Stage 1.5 unchanged gate) against source audits
and the live out/ artifact (sha256 + size).

Usage: python3 scripts/test-guide9.py [--seed] [--doc PATH]
Exit: 0 PASS, 1 FAIL, 2 BLOCKED.
--seed: strip outcome (B1) in a tmp/phase-guide9/ copy
(all "(B1)" -> "(Z1)"), verify copy -> FAIL rc1 expected,
production doc untouched, seed copy removed.
"""
import hashlib
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-guide9"

MEMMAPREV_SHA = "731d8033f04e418cb1a4f73328b027abd5a79d0d06ec2c8b8823d28077fe01d4"
MEMMAPREV_FD_SHA = "266fd7480b6fa9230ed2dc47a2c5edb9e2ca768d11c7acf3cb6e5d32af9f3702"
MEMMAPREV_SIZE = 1564672
MEMMAPREV_CMD = "heimdall flash --BOOT out/Mu-a71-boot-memmaprev.img"
SECLOG_SHA = "75bfa64ccfa38ca780d7d000f40a3a114162e1b4cef5cac44bc36ddb5dd979e3"
SECLOG_FD_SHA = "79db00735d6b34d4ea35e752cf710f84db3410450dafec3e0a48c00d495818ed"
SECLOG_SIZE = 1542144
SECLOG_CMD = "heimdall flash --BOOT out/Mu-a71-boot-seclog.img"

DOC_TOKENS = [
    (MEMMAPREV_SHA, "memmaprev image full sha256"),
    ("731d8033", "memmaprev sha256 prefix 731d8033"),
    ("1564672 B", "memmaprev size 1564672"),
    ("out/Mu-a71-boot-memmaprev.img", "memmaprev image path"),
    ("82 descriptors", "memmaprev 82 descriptors"),
    ("R08+R09+R11 omitted", "R08+R09+R11 omitted note"),
    (MEMMAPREV_CMD, "exact heimdall memmaprev cmd"),
    ("from the project root", "memmaprev flash from project root"),
    ("(B1)", "outcome class B1"),
    ("(B2)", "outcome class B2"),
    ("(B1) memmaprev passes DxeCore lines", "B1 passes-DxeCore definition"),
    ("(B2) memmaprev same hang text", "B2 same-hang definition"),
    ("memmap delta R08/R09/R11 joint cause", "B1 joint-cause phrase"),
    ("joint cause confirmed", "B1 joint-cause-confirmed phrase"),
    ("single-revert splits spec", "B1 single-revert next-step phrase"),
    ("cause in R12/R14 or later-stack", "B2 R12/R14-or-later cause"),
    ("acpi/HANGSYNTH2-AUDIT.md", "B2 HANGSYNTH2 pointer"),
    ("DT-10", "B2 DT-10 tree pointer"),
    ("FD12-MM-R12OFF", "B2 R12OFF backup token"),
    ("heap-fix/heap2 literal", "heap deviation literal-impossible token"),
    ("pristine descriptor", "heap deviation pristine-descriptor token"),
    ("0x97700000", "pristine DXE Heap descriptor addr"),
    ("LocateMemoryRegionByName", "pristine descriptor SEC lookup"),
    ("comment-only", "heap2 comment-only token"),
    ("MEMMAPFD-AUDIT.md", "MEMMAPFD source pointer"),
    ("FULLREV", "FULLREV leaf token"),
    ("asset only", "memmaprev asset-only line"),
    ("not a fix", "memmaprev not-a-fix line"),
    ("flash gated on FD2 outcome-B photo", "memmaprev FD2-B gate"),
    ("all visible lines", "memmaprev photo-all-lines step"),
    ("Stage 3 outcome-B branch", "Stage 3 outcome-B branch heading"),
    ("Stage 1.5", "Stage 1.5 heading unchanged"),
    ("only if FD2 class A", "Stage 1.5 outcome-A-only gate unchanged"),
    ("outcome-A only", "Stage 1.5 outcome-A-only branch note"),
    (SECLOG_SHA, "seclog image full sha256"),
    ("75bfa64c", "seclog sha256 prefix 75bfa64c"),
    ("1542144 B", "seclog size 1542144"),
    ("out/Mu-a71-boot-seclog.img", "seclog image path"),
    (SECLOG_FD_SHA, "seclog embedded FD sha256"),
    ("step 1b seclog-restore after", "seclog step 1b position"),
    (SECLOG_CMD, "exact heimdall seclog cmd"),
    ("glyph inner 0 vs canon 43", "seclog glyph inner 0 vs canon 43"),
    ("(A1a)", "outcome class A1a"),
    ("(A1b)", "outcome class A1b"),
    ("(A1a) seclog passes DxeCore", "A1a passes-DxeCore definition"),
    ("(A1b) seclog same hang text", "A1b same-hang definition"),
    ("R01 FB-routing was the hang", "A1a R01 FB-routing cause"),
    ("cause beyond R01", "A1b beyond-R01 cause"),
    ("acpi/HANGSYNTH3-AUDIT.md", "A1b HANGSYNTH3 pointer"),
    ("SECLOGFD-AUDIT.md", "SECLOGFD source pointer"),
    ("only if FD2 class A1", "seclog FD2-class-A1 gate"),
    ("/proc/last_kmsg", "seclog sec_log readout path"),
]

SOURCE_TOKENS = [
    ("MEMMAPFD-AUDIT.md", MEMMAPREV_SHA, "MEMMAPFD image sha"),
    ("MEMMAPFD-AUDIT.md", "1564672", "MEMMAPFD image size"),
    ("MEMMAPFD-AUDIT.md", MEMMAPREV_FD_SHA, "MEMMAPFD FD sha"),
    ("MEMMAPFD-AUDIT.md", "Descriptor count — 82", "MEMMAPFD 82 count"),
    ("MEMMAPFD-AUDIT.md", "pristine heap restore", "MEMMAPFD FULLREV wording"),
    ("acpi/HANGSYNTH2-AUDIT.md", "FD12-MM-FULLREV", "HANGSYNTH2 FULLREV leaf"),
    ("acpi/HANGSYNTH2-AUDIT.md", "FD12-MM-R12OFF", "HANGSYNTH2 R12OFF backup"),
    ("SECLOGFD-AUDIT.md", SECLOG_SHA, "SECLOGFD image sha"),
    ("SECLOGFD-AUDIT.md", "1542144", "SECLOGFD image size"),
    ("SECLOGFD-AUDIT.md", SECLOG_FD_SHA, "SECLOGFD FD sha"),
    ("SECLOGFD-AUDIT.md", "step **1b**", "SECLOGFD step 1b token"),
    ("SECLOGFD-AUDIT.md", "!= GCD not reached", "SECLOGFD photo warning"),
    ("acpi/HANGSYNTH3-AUDIT.md", "TREE-LEAVES: 14", "HANGSYNTH3 tree token"),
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
    fp = ROOT / "out/Mu-a71-boot-memmaprev.img"
    if not fp.exists():
        check(False, f"{prefix}live artifact present out/Mu-a71-boot-memmaprev.img")
        return
    data = fp.read_bytes()
    check(len(data) == MEMMAPREV_SIZE, f"{prefix}live size == {MEMMAPREV_SIZE}")
    check(hashlib.sha256(data).hexdigest() == MEMMAPREV_SHA, f"{prefix}live sha")
    fp2 = ROOT / "out/Mu-a71-boot-seclog.img"
    if not fp2.exists():
        check(False, f"{prefix}live artifact present out/Mu-a71-boot-seclog.img")
        return
    data2 = fp2.read_bytes()
    check(len(data2) == SECLOG_SIZE, f"{prefix}live seclog size == {SECLOG_SIZE}")
    check(hashlib.sha256(data2).hexdigest() == SECLOG_SHA, f"{prefix}live seclog sha")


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
        token = "(B1)"
        if token not in text:
            print(f"FAIL seed token {token} not in doc")
            return 1
        before = hashlib.sha256(text.encode()).hexdigest()
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "doc-seed.md"
        seeded = text.replace(token, "(Z1)")
        seed_path.write_text(seeded)
        print(f"SEED stripped outcome {token} -> (Z1) (all occurrences) "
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
