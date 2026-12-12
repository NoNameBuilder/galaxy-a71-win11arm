#!/usr/bin/env python3
"""R09SPEC harness (stdlib only, host-only reads; seed writes tmp copy).

Asserts: live fd-build line 207 token + audit verbatim quote, step207
token, descriptor arithmetic (71+2+3+11 == 89-2 == 87), the bold
87-expect token, tmp -n 2 vs canonical -n 4, MEMMAPFD semantic
fallback token verbatim in both MEMMAPFD-AUDIT.md and R09SPEC-AUDIT.md,
Heap 2/1, WLAN present, MAKEFLAGS=-j2 / timeout 1500 / nice -n 10,
UNKNOWN-STOP U1/U2 tokens, patch existence, live sentinel pin.
--seed: flip bold 87-expect token to 97 in tmp audit copy; must FAIL
rc1, production audit untouched (sha before/after), seed copy removed.
Exit: 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import hashlib
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-r09spec"
AUDIT = ROOT / "R09SPEC-AUDIT.md"
MEMMAPFD = ROOT / "MEMMAPFD-AUDIT.md"
SCRIPT = ROOT / "scripts" / "fd-build-windows11.sh"
LIVE = pathlib.Path("/home/signalss/a71/uefi")
MEMMAP_C = "Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c"
SENTINEL_SHA = "3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99"
STEP207_LINE = 'apply_patch memmap-fwregions "$PATCH_FW" "$MEMMAP_C_REL" fatal'
SEMANTIC_TOKEN = ("heap-fix + heap2 steps neutralized in the tmp script copy "
                  "with explanatory comments")
EXPECT_TOKEN = "**87 expect**"
SEED_TOKEN = "**97 expect**"

PRISTINE = 71
PARTITION = PRISTINE + 2 + 3 + 11    # 206 net +2, 208-reanchored net +3, 209 net +11
BRIEF = 89 - 2                       # canonical 89 minus R09 delta 2


def verify(text):
    fails = []

    def chk(cond, msg):
        if not cond:
            fails.append(msg)

    # --- arithmetic recompute ---
    chk(PARTITION == 87, f"partition recompute {PARTITION} != 87")
    chk(BRIEF == 87, f"brief recompute {BRIEF} != 87")
    chk(PRISTINE + 2 == 73 and 73 + 3 == 76 and 76 + 11 == 87,
        "count chain 71->73->76->87 broken")

    # --- live script lines (verbatim anchors) ---
    lines = SCRIPT.read_text(errors="ignore").splitlines()
    def line(n):
        return lines[n - 1] if len(lines) >= n else ""
    chk(STEP207_LINE in line(207), f"line 207 token missing (got {line(207).strip()!r})")
    chk('apply_patch memmap-msa "$PATCH_MSA"' in line(206), "line 206 msa token missing")
    chk('apply_patch memmap-reserved "$PATCH_RES"' in line(208), "line 208 reserved token missing")
    chk('apply_patch memmap-heap-fix "$PATCH_HEAP"' in line(221), "line 221 heap-fix token missing")
    chk('{"DXE Heap", 0x9A917000' in line(222), "line 222 heap grep token missing")
    chk("-n 4" in line(304), "canonical line 304 -n 4 missing")

    # --- audit tokens ---
    chk(STEP207_LINE in text, "audit missing verbatim step207 line")
    chk("step207" in text, "audit missing token step207")
    chk(EXPECT_TOKEN in text, "audit missing bold 87-expect token")
    chk("-n 2" in text, "audit missing tmp -n 2 token")
    chk("Heap 2/1" in text, "audit missing Heap 2/1 token")
    chk("WLAN MSA` **present** (1" in text, "audit missing WLAN present (1) token")
    chk("0x9A897000+0x012F9000" in text, "audit missing shifted tail token")
    chk("0x97700000+0x03000000" in text, "audit missing R08 head token")
    chk("MAKEFLAGS=-j2" in text, "audit missing MAKEFLAGS=-j2 token")
    chk("timeout 1500" in text, "audit missing timeout 1500 token")
    chk("nice -n 10" in text, "audit missing nice -n 10 token")
    chk("UNKNOWN-STOP U1" in text, "audit missing UNKNOWN-STOP U1 token")
    chk("UNKNOWN-STOP U2" in text, "audit missing UNKNOWN-STOP U2 token")
    chk("semantic kept" in text, "audit missing MEMMAPFD semantic-kept token")
    chk("NOT a fix" in text, "audit missing NOT a fix token")

    # --- semantic fallback token verbatim in MEMMAPFD too ---
    chk(SEMANTIC_TOKEN in text, "audit missing MEMMAPFD semantic fallback token")
    if MEMMAPFD.exists():
        norm = re.sub(r"\s+", " ", MEMMAPFD.read_text(errors="ignore"))
        chk(SEMANTIC_TOKEN in norm, "MEMMAPFD missing semantic fallback token (verbatim source)")
    else:
        fails.append("MEMMAPFD-AUDIT.md missing")

    # --- patch files exist ---
    for p in ("a71pkg-memmap-msa.patch", "a71pkg-memmap-fwregions.patch",
              "a71pkg-memmap-reserved.patch", "a71pkg-memmap-reserved2.patch",
              "memmap-heap-fix.patch", "memmap-heap2-fix.patch"):
        chk((ROOT / "patches" / p).exists(), f"patch missing {p}")

    # --- live sentinel pin (tree untouched) ---
    live = LIVE / MEMMAP_C
    chk(live.exists(), f"live sentinel missing {live}")
    if live.exists():
        sha = hashlib.sha256(live.read_bytes()).hexdigest()
        chk(sha == SENTINEL_SHA, f"live MemoryMapLib.c sha {sha[:12]} != pin")
    return fails


def main():
    if not AUDIT.exists() or not SCRIPT.exists():
        print("RESULT BLOCKED (audit/script missing)")
        return 2
    text = AUDIT.read_text(errors="ignore")
    if "--seed" in sys.argv:
        before = hashlib.sha256(AUDIT.read_bytes()).hexdigest()
        seed_text = text.replace(EXPECT_TOKEN, SEED_TOKEN, 1)
        flipped = seed_text != text and SEED_TOKEN in seed_text and EXPECT_TOKEN not in seed_text
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "audit-seed.md"
        seed_path.write_text(seed_text)
        try:
            fails = verify(seed_text) if flipped else ["seed flips did not apply / token not unique"]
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
    print(f"PASS: step207 verbatim, counts brief={BRIEF} partition={PARTITION}, "
          f"Heap 2/1, WLAN present, -n 2 tmp / -n 4 canonical, semantic token ok, "
          f"UNKNOWN-STOP U1/U2 present")
    return 0


if __name__ == "__main__":
    sys.exit(main())
