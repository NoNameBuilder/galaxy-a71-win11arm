#!/usr/bin/env python3
"""SPLITSPEC harness (stdlib only, host-only read-only).

Asserts fd-build step-number tokens (206/207/208 mapping live from
script), descriptor arithmetic recompute (pristine 71, deltas +2/+2/+3,
R12 +11, canonical 89, FULLREV 82, brief 87/87/86, partition 88/87/86),
variant table tokens, discriminating patterns, R08-first citation,
live sentinel pin. --seed: flip expected count token in tmp audit copy
(87 brief -> 97 brief); must FAIL rc1, production audit untouched.
Exit: 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import hashlib
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-splitspec"
AUDIT = ROOT / "SPLITSPEC-AUDIT.md"
SCRIPT = ROOT / "scripts" / "fd-build-windows11.sh"
LIVE = pathlib.Path("/home/signalss/a71/uefi")
MEMMAP_C = "Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c"
SENTINEL_SHA = "3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99"

PRISTINE = 71
DELTA = {"R08": 2, "R09": 2, "R11": 3}
R12 = 11
CANON = PRISTINE + sum(DELTA.values()) + R12  # 89
FULLREV = CANON - sum(DELTA.values())  # 82
BRIEF = {r: CANON - d for r, d in DELTA.items()}  # 87/87/86
# Partition-exact: V-R08only +1 (head split subsumed by R09, interaction -1)
PARTITION = {"R08": BRIEF["R08"] + 1, "R09": BRIEF["R09"], "R11": BRIEF["R11"]}

# variant -> (omit step, patch file, count cell, wlan token, heap token)
VARIANTS = {
    "V-R08only": ("206", "a71pkg-memmap-msa.patch", "87 brief / 88 partition", "WLAN MSA` **absent**", "Heap 2/0"),
    "V-R09only": ("207", "a71pkg-memmap-fwregions.patch", "87 brief / 87 partition", "WLAN MSA` **present**", "Heap 2/1"),
    "V-R11only": ("208", "a71pkg-memmap-reserved.patch", "86 brief / 86 partition", "WLAN MSA` **present**", "Heap 2/0"),
}
STEP_LINE = {
    206: 'apply_patch memmap-msa "$PATCH_MSA"',
    207: 'apply_patch memmap-fwregions "$PATCH_FW"',
    208: 'apply_patch memmap-reserved "$PATCH_RES"',
    209: 'apply_patch memmap-reserved2 "$PATCH_RES2"',
    221: 'apply_patch memmap-heap-fix "$PATCH_HEAP"',
}


def verify(text):
    fails = []

    def chk(cond, msg):
        if not cond:
            fails.append(msg)

    # --- arithmetic recompute ---
    chk(CANON == 89, f"canonical recompute {CANON} != 89")
    chk(FULLREV == 82, f"FULLREV recompute {FULLREV} != 82")
    chk(BRIEF == {"R08": 87, "R09": 87, "R11": 86}, f"brief counts {BRIEF}")
    chk(PARTITION == {"R08": 88, "R09": 87, "R11": 86}, f"partition counts {PARTITION}")
    chk(PRISTINE + DELTA["R08"] + DELTA["R09"] == 75, "R08+R09 -> 75")
    chk(75 + DELTA["R11"] == 78 and 78 + R12 == 89, "R11/R12 chain -> 89")

    # --- fd-build step-number tokens, live from script lines ---
    lines = SCRIPT.read_text(errors="ignore").splitlines()
    for n, tok in STEP_LINE.items():
        got = lines[n - 1] if len(lines) >= n else ""
        chk(tok in got, f"fd-build line {n} token {tok!r} missing (got {got.strip()!r})")
        chk(f"| {n} " in text or f"step {n}" in text or f"omit {n}" in text.lower()
            or f"{n} memmap" in text or str(n) in text,
            f"audit missing step token {n}")
    # audit mapping rows: row id + patch file + step on same line
    for row, patch, step in (("R08", "a71pkg-memmap-msa.patch", "206"),
                             ("R09", "a71pkg-memmap-fwregions.patch", "207"),
                             ("R11", "a71pkg-memmap-reserved.patch", "208")):
        hit = [l for l in text.splitlines()
               if l.startswith(f"| {row} |") and patch in l and step in l]
        chk(bool(hit), f"audit step-map row {row} (206/207/208) missing patch/step")

    # --- variant table rows ---
    for name, (step, patch, count_cell, wlan_tok, heap_tok) in VARIANTS.items():
        row = next((l for l in text.splitlines() if l.startswith(f"| {name} |")), "")
        chk(bool(row), f"audit variant row {name} missing")
        if row:
            chk(f"omit {step}" in row, f"{name} row missing 'omit {step}'")
            chk(count_cell in row, f"{name} row missing count cell {count_cell!r} (row={row[:160]!r})")
            chk(wlan_tok in text, f"audit missing WLAN token {wlan_tok!r} for {name}")
            chk(wlan_tok.split("**")[1] in row, f"{name} row missing WLAN cell for {wlan_tok!r}")
            chk(heap_tok in row, f"{name} row missing Heap token {heap_tok!r}")
        chk(patch in text, f"audit missing patch token {patch}")
        # per-variant section heading exists
        chk(f"### {name}" in text, f"audit missing section ### {name}")
    # recomputed count cells must match embedded expectations exactly
    chk(VARIANTS["V-R08only"][2] == f"{BRIEF['R08']} brief / {PARTITION['R08']} partition", "V-R08only count cell != recompute")
    chk(VARIANTS["V-R09only"][2] == f"{BRIEF['R09']} brief / {PARTITION['R09']} partition", "V-R09only count cell != recompute")
    chk(VARIANTS["V-R11only"][2] == f"{BRIEF['R11']} brief / {PARTITION['R11']} partition", "V-R11only count cell != recompute")

    # --- discriminating power + order recommendation ---
    for tok in ("PASS", "FAIL,FAIL,FAIL", "joint cause", "exonerated",
                "first revert: R08", "PRE-DxeCore — RED FLAG", "ROWSTRIAGE-AUDIT.md",
                "R08TRACE-AUDIT.md", "Heap 2/0 all", "NOT run", "sentinel",
                "SPLITSPEC", "82-desc", "NOT a fix"):
        chk(tok in text, f"audit missing token {tok!r}")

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
        seed_text = text.replace("87 brief / 88 partition", "97 brief / 88 partition", 1)
        flipped = seed_text != text and "97 brief / 88 partition" in seed_text
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "audit-seed.md"
        seed_path.write_text(seed_text)
        try:
            fails = verify(seed_text) if flipped else ["seed count flip did not apply"]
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
    print(f"PASS: steps 206/207/208 mapped, canon={CANON} FULLREV={FULLREV} "
          f"brief={BRIEF} partition={PARTITION}, Heap/WLAN/order tokens ok")
    return 0


if __name__ == "__main__":
    sys.exit(main())
