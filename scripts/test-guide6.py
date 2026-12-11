#!/usr/bin/env python3
"""GUIDE6 harness (stdlib only).

Asserts BISECT-PROTOCOL.md pristine-control branch tokens (pristine
image sha256 prefix d6fb941a + full sha/size, pristine FD sha,
exact heimdall pristine flash cmd, Stage 1.5 heading/gate, outcome
classes (A1)/(A2) with their cause phrases, BOOT-overwrite safety
line, unchanged Stage 2 gate) against source audits and the live
out/ artifact (sha256 + size).

Usage: python3 scripts/test-guide6.py [--seed] [--doc PATH]
Exit: 0 PASS, 1 FAIL, 2 BLOCKED.
--seed: strip outcome (A1) in a tmp/phase-guide6/ copy
(all "(A1)" -> "(Z1)"), verify copy -> FAIL rc1 expected,
production doc untouched, seed copy removed.
"""
import hashlib
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-guide6"

PRISTINE_SHA = "d6fb941a83ac7f2c514bee1e0ecab78f6ae880239723d9f3ad11494720923be7"
PRISTINE_FD_SHA = "ad1800f0a052f72f994a5410308a1f13b42e3b608007ad4b4750f5b367ad8b5e"
PRISTINE_SIZE = 1488896
PRISTINE_CMD = "heimdall flash --BOOT out/Mu-a71-boot-pristine.img"

DOC_TOKENS = [
    (PRISTINE_SHA, "pristine image full sha256"),
    ("d6fb941a", "pristine sha256 prefix d6fb941a"),
    ("1488896 B", "pristine size 1488896"),
    (PRISTINE_FD_SHA, "pristine FD sha256"),
    ("3145728 B", "pristine FD size 3145728"),
    ("71 descriptors", "pristine FD 71 descriptors"),
    (PRISTINE_CMD, "exact heimdall pristine cmd"),
    ("(A1)", "outcome class A1"),
    ("(A2)", "outcome class A2"),
    ("(A1) Pristine passes DxeCore lines", "A1 passes-DxeCore definition"),
    ("(A2) Pristine same hang text", "A2 same-hang definition"),
    ("cause in FD2-era stack", "A1 cause FD2-era stack"),
    ("windows-acpi", "A1 windows-acpi suspect"),
    ("R01", "A1 R01 seclog-drop suspect"),
    ("outside-stack", "A2 outside-stack cause"),
    ("pristine hakios itself hangs", "A2 pristine-hangs phrase"),
    ("new prime evidence", "A2 prime-evidence phrase"),
    ("FD10-modelled-dead audits apply to pristine too", "A2 modelled-dead pointer"),
    ("acpi/GAP529-AUDIT.md", "A2 GAP529 pointer"),
    ("Stage 1.5", "Stage 1.5 heading/gate"),
    ("only if FD2 class A", "Stage 1.5 FD2-class-A gate"),
    ("from the project root", "pristine flash from project root"),
    ("overwrites BOOT same as others", "pristine BOOT-overwrite safety line"),
    ("recovery path unchanged", "pristine recovery-path safety line"),
    ("Stage 2 gate unchanged", "Stage 2 gate unchanged note"),
    ("only if FD2 passes", "Stage 2 boot11-only-if-FD2-passes gate"),
    ("DxeMain: MemoryBaseAddress=0x... MemoryLength=0x...", "MemoryBaseAddress line"),
    ("PRISTINEBUILD-AUDIT.md", "PRISTINEBUILD source pointer"),
    ("acpi/ROWSTRIAGE-AUDIT.md", "ROWSTRIAGE pointer"),
]

SOURCE_TOKENS = [
    ("PRISTINEBUILD-AUDIT.md", PRISTINE_SHA, "PRISTINEBUILD image sha"),
    ("PRISTINEBUILD-AUDIT.md", "1488896", "PRISTINEBUILD image size"),
    ("PRISTINEBUILD-AUDIT.md", PRISTINE_FD_SHA, "PRISTINEBUILD FD sha"),
    ("PRISTINEBUILD-AUDIT.md", "3145728", "PRISTINEBUILD FD size"),
    ("FLASHREADY-AUDIT.md", "heimdall flash --BOOT out/Mu-a71-boot-bisect.img",
     "FLASHREADY exact flash cmd pattern"),
    ("FLASHREADY-AUDIT.md", "project root", "FLASHREADY project-root pattern"),
    ("acpi/ROWSTRIAGE-AUDIT.md", "Updated suspect order — outcome A",
     "ROWSTRIAGE outcome-A order"),
    ("acpi/ROWSTRIAGE-AUDIT.md", "**R01**", "ROWSTRIAGE R01-first token"),
    ("acpi/GAP529-AUDIT.md", "paraphrase", "GAP529 residuals token"),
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
    fp = ROOT / "out/Mu-a71-boot-pristine.img"
    if not fp.exists():
        check(False, f"{prefix}live artifact present out/Mu-a71-boot-pristine.img")
        return
    data = fp.read_bytes()
    check(len(data) == PRISTINE_SIZE, f"{prefix}live size == {PRISTINE_SIZE}")
    check(hashlib.sha256(data).hexdigest() == PRISTINE_SHA, f"{prefix}live sha")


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
        token = "(A1)"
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
