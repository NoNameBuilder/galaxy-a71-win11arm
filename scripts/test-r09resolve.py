#!/usr/bin/env python3
"""R09RESOLVE harness (stdlib only, host-only reads; seed writes tmp copy).

Recomputes occurrence counts for U1/U2 candidate + recommended literals
from (a) scripts/fd-build-windows11.sh, (b) memmap patch files,
(c) MEMMAPFD-AUDIT.md + logs/phase-memmapfd-scriptdiff.log (+ r11 diff
for U2-B), asserts counts as found, checks recommended lines verbatim
in R09RESOLVE-AUDIT.md, script lines 221-222/228-232, heap2 added-lines
comment-only, GO/coordinator tokens.
--seed: flip count token C1a patchesTot=2 -> 99 in tmp audit copy; must
FAIL rc1, production audit untouched (sha before/after), seed removed.
Exit: 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import hashlib
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-r09resolve"
AUDIT = ROOT / "R09RESOLVE-AUDIT.md"
SCRIPT = ROOT / "scripts" / "fd-build-windows11.sh"
MEMMAPFD = ROOT / "MEMMAPFD-AUDIT.md"
MEMDIFF = ROOT / "logs" / "phase-memmapfd-scriptdiff.log"
R11DIFF = ROOT / "logs" / "phase-r11fd2-scriptdiff.log"

PATCHES = ["a71pkg-memmap-msa.patch", "a71pkg-memmap-fwregions.patch",
           "a71pkg-memmap-reserved.patch", "a71pkg-memmap-reserved2.patch",
           "a71pkg-memmap-modem.patch", "memmap-heap-fix.patch",
           "memmap-heap2-fix.patch"]

HEAD_SUB = '{"DXE Heap", 0x97700000, 0x03000000'
HEAD_FULL = HEAD_SUB + ', AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},'
CANON222 = ("grep -q '{\"DXE Heap\", 0x9A917000' \"$UEFI/$MEMMAP_C_REL\" || "
            "fail \"memmap-heap-fix: exact DXE Heap descriptor missing in MemoryMapLib.c\"")
CANON_SUB = '{"DXE Heap", 0x9A917000'
MEMFD_SUBST = ("grep -q '{\"DXE Heap\", 0x97700000, 0x04500000' "
               "\"$UEFI/$MEMMAP_C_REL\" || fail \"memmapfd: pristine DXE Heap "
               "descriptor missing in MemoryMapLib.c\"")
PRISTINE_SUB = '{"DXE Heap", 0x97700000, 0x04500000'
PLACEHOLDER = ("grep -q '{\"DXE Heap\", 0x97700000, 0x03000000' "
               "\"$UEFI/$MEMMAP_C_REL\" || fail \"...\"")
MEMFD_UPPER_ABS = ("if grep -q '\"DXE Heap Upper\"' \"$UEFI/$MEMMAP_C_REL\"; then "
                   "fail \"memmapfd: DXE Heap Upper descriptor present "
                   "(FULLREV violated)\"; fi")
UPPER_SHIFT_SUB = '{"DXE Heap Upper", 0x9A897000, 0x012F9000'
UPPER_SHIFT_FULL = UPPER_SHIFT_SUB + ', AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},'

REC_HEAD = ("grep -q '{\"DXE Heap\", 0x97700000, 0x03000000' "
            "\"$UEFI/$MEMMAP_C_REL\" || fail \"memmap-heap-fix: exact DXE Heap "
            "descriptor missing in MemoryMapLib.c\"")
REC_ABS = [
    "if grep -q '\"PIL CDSP Heap Tail\"' \"$UEFI/$MEMMAP_C_REL\"; then fail \"r09only: PIL CDSP Heap Tail descriptor present in MemoryMapLib.c\"; fi",
    "if grep -q '\"PIL ADSP\"' \"$UEFI/$MEMMAP_C_REL\"; then fail \"r09only: PIL ADSP descriptor present in MemoryMapLib.c\"; fi",
    "if grep -q '\"PIL NPU\"' \"$UEFI/$MEMMAP_C_REL\"; then fail \"r09only: PIL NPU descriptor present in MemoryMapLib.c\"; fi",
]
REC_COMMENTED221 = ('# apply_patch memmap-heap-fix "$PATCH_HEAP" "$MEMMAP_C_REL" fatal'
                    '  # NEUTRALIZED (V-R09only: literal rc1, head semantic kept)')

S228 = 'if [ -f "$PATCH_HEAP2" ]; then'
S229 = 'apply_patch memmap-heap2-fix "$PATCH_HEAP2" "$MEMMAP_C_REL" fatal'
S231 = ('echo "WARN heap2-gate: memmap-heap2-fix.patch absent, '
        'FD11_ALLOW_NO_HEAP2=1 dry testing only (backward-compat override, '
        'never a real build)"')
U2A1 = '# MEMMAPFD heap2 (R19, comment-only): hunk anchors on heap-fix comment + {"DXE Heap", 0x9A917000...} (probe rc1);'
U2A2 = '# zero descriptor bytes, neutralized with heap-fix above (semantic effect nil).'
U2A3 = 'if false; then'
U2B1 = 'echo "R11FD2 neutralize memmap-heap2-fix (comment-only, rc1 anchor 0x9A917000, zero descriptor bytes)"'
U2B2 = '# apply_patch memmap-heap2-fix "$PATCH_HEAP2" "$MEMMAP_C_REL" fatal  # R11FD2 neutralized'

# label -> (literal, script, patchesTot, MEM, memDiff, r11Diff or None)
CASES = {
    "C1": (PLACEHOLDER, 0, 0, 0, 0, 0),
    "C1a": (HEAD_SUB, 0, 2, 0, 0, 0),
    "C1b": (HEAD_FULL, 0, 2, 0, 0, 0),
    "C2": (CANON222, 1, 0, 0, 1, 1),
    "C2a": (CANON_SUB, 1, 2, 1, 2, 1),
    "C3": (MEMFD_SUBST, 0, 0, 0, 1, 0),
    "C3a": (PRISTINE_SUB, 0, 1, 1, 2, 0),
    "C4a": ('"PIL CDSP Heap Tail"', 0, 1, 0, 0, 0),
    "C4b": ('"PIL ADSP"', 0, 2, 0, 0, 0),
    "C4c": ('"PIL NPU"', 0, 2, 0, 0, 0),
    "C4d": (MEMFD_UPPER_ABS, 0, 0, 0, 1, 0),
    "C5": (UPPER_SHIFT_SUB, 0, 0, 0, 0, 0),
    "C5a": (UPPER_SHIFT_FULL, 0, 0, 0, 0, 0),
    "C5b": ('"DXE Heap Upper"', 1, 9, 1, 3, 3),
    "REC-head": (REC_HEAD, 0, 0, 0, 0, 0),
    "S228": (S228, 1, 0, 0, 1, 1),
    "S229": (S229, 1, 0, 0, 1, 2),
    "S231": (S231, 1, 0, 0, 1, 1),
    "U2-A1": (U2A1, 0, 0, 0, 1, 0),
    "U2-A2": (U2A2, 0, 0, 0, 1, 0),
    "U2-A3": (U2A3, 0, 0, 0, 1, 0),
    "U2-B1": (U2B1, 0, 0, 0, 0, 1),
    "U2-B2": (U2B2, 0, 0, 0, 0, 1),
}
# audit machine-token rows: label -> expected token substring
TOKENS = ["C1a", "C4a", "C4b", "C5", "C2", "C3", "C4d", "S228", "U2-A3", "U2-B1"]
SEED_OLD = "C1a script=0 patchesTot=2"
SEED_NEW = "C1a script=0 patchesTot=99"


def verify(text):
    fails = []

    def chk(cond, msg):
        if not cond:
            fails.append(msg)

    files = {}
    for name, path in [("script", SCRIPT), ("MEM", MEMMAPFD),
                       ("memDiff", MEMDIFF), ("r11Diff", R11DIFF)]:
        if not path.exists():
            fails.append(f"missing source {path}")
            return fails
        files[name] = path.read_text(errors="ignore")
    patches = {}
    for p in PATCHES:
        pp = ROOT / "patches" / p
        chk(pp.exists(), f"patch missing {p}")
        patches[p] = pp.read_text(errors="ignore") if pp.exists() else ""

    # --- recompute counts, assert as found ---
    for label, (lit, es, ep, em, ed, er) in CASES.items():
        got = (files["script"].count(lit),
               sum(t.count(lit) for t in patches.values()),
               files["MEM"].count(lit),
               files["memDiff"].count(lit),
               files["r11Diff"].count(lit))
        exp = (es, ep, em, ed, er)
        chk(got == exp, f"{label} counts recomputed {got} != expected {exp}")
    for lit in REC_ABS + [REC_HEAD, REC_COMMENTED221]:
        chk(files["script"].count(lit) == 0
            and sum(t.count(lit) for t in patches.values()) == 0
            and files["MEM"].count(lit) == 0
            and files["memDiff"].count(lit) == 0,
            f"recommended whole line unexpectedly present: {lit[:60]!r}")

    # --- C1a patch breakdown ---
    chk(patches["a71pkg-memmap-msa.patch"].count(HEAD_SUB) == 1, "C1a msa != 1")
    chk(patches["a71pkg-memmap-fwregions.patch"].count(HEAD_SUB) == 1, "C1a fwregions != 1")

    # --- audit machine tokens match recompute ---
    for label in TOKENS:
        lit, es, ep, em, ed, er = CASES[label]
        tok = f"{label} script={es} patchesTot={ep} MEM={em} memDiff={ed}"
        if label == "U2-B1":
            tok += f" r11DiffLog={er}"
        chk(tok in text, f"audit missing count token {tok!r}")

    # --- recommended lines verbatim in audit ---
    for lit in [REC_COMMENTED221, REC_HEAD] + REC_ABS + [U2A1, U2A2, U2A3]:
        chk(lit in text, f"audit missing recommended line {lit[:60]!r}")

    # --- live script lines 221-222, 228-232 ---
    lines = files["script"].splitlines()

    def line(n):
        return lines[n - 1] if len(lines) >= n else ""
    chk(S229.replace("apply_patch memmap-heap2-fix", "apply_patch memmap-heap-fix")
        in line(221) or "memmap-heap-fix" in line(221), "line 221 heap-fix token missing")
    chk(CANON222 in line(222), "line 222 canonical grep missing")
    chk(line(228).strip() == S228, f"line 228 mismatch {line(228)!r}")
    chk(line(229).strip() == S229, f"line 229 mismatch {line(229)!r}")
    chk(line(231).strip() == S231, f"line 231 mismatch {line(231)!r}")
    for lit in (S228, S229, S231):
        chk(lit in text, f"audit missing canonical script line {lit[:50]!r}")

    # --- heap2 patch: added lines comment-only ---
    added = [l for l in patches["memmap-heap2-fix.patch"].splitlines()
             if l.startswith("+") and not l.startswith("+++")]
    chk(len(added) == 6 and all(l.startswith("+  //") for l in added),
        f"heap2 added lines not 6 comment-only: {added!r}")

    # --- decision tree / GO / approval tokens ---
    for tok in ["GO criteria count = 11", "G0", "G10", "U1b",
                "1 conditional", "Coordinator approval is still required",
                "does not approve", "line 208 literal",
                "0x97700000, 0x03000000", "if false; then",
                "MAKEFLAGS=-j2", "timeout 1500", "nice -n 10", "NOT a fix"]:
        chk(tok in text, f"audit missing token {tok!r}")
    return fails


def main():
    if not AUDIT.exists() or not SCRIPT.exists():
        print("RESULT BLOCKED (audit/script missing)")
        return 2
    text = AUDIT.read_text(errors="ignore")
    if "--seed" in sys.argv:
        before = hashlib.sha256(AUDIT.read_bytes()).hexdigest()
        seed_text = text.replace(SEED_OLD, SEED_NEW, 1)
        flipped = seed_text != text and SEED_NEW in seed_text
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "audit-seed.md"
        seed_path.write_text(seed_text)
        try:
            fails = verify(seed_text) if flipped else ["seed flips did not apply"]
            after = hashlib.sha256(AUDIT.read_bytes()).hexdigest()
            if after != before:
                fails.append("production audit changed during seed")
            if fails:
                print(f"SEED FAIL as required ({len(fails)} failures):")
                for f in fails:
                    print(f"  FAIL {f}")
                return 1
            print("SEED UNEXPECTEDLY PASSED")
            return 2
        finally:
            seed_path.unlink(missing_ok=True)
    fails = verify(text)
    if fails:
        print(f"FAIL ({len(fails)} failures):")
        for f in fails:
            print(f"  FAIL {f}")
        return 1
    print("PASS: U1/U2 counts recomputed as found, recommended literals "
          "verbatim, heap2 comment-only, GO=11 + coordinator gate present")
    return 0


if __name__ == "__main__":
    sys.exit(main())
