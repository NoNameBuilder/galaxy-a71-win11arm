#!/usr/bin/env python3
"""FD12SPEC harness (stdlib only, host-only reads; seed writes tmp copy).

Asserts: live script sha == f047066b pin, script tokens (rsync 159,
heap-fix 221-222, canonical -n 4 line 304, merged8 default 99), audit
tokens (MAKEFLAGS=-j2, -n 2, 3145728, timeout 1500, nice -n 10,
989855744, 89 expect, boot12 collision + distinct pack name, flash
gate), live MemoryMapLib.c sentinel pin.
--seed: flip size token 3145728 -> 3145729 in tmp audit copy under
tmp/phase-fd12spec/; must FAIL rc1, production audit untouched
(sha before/after), seed copy + scratch dir removed.
Exit: 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import hashlib
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-fd12spec"
AUDIT = ROOT / "FD12SPEC-AUDIT.md"
SCRIPT = ROOT / "scripts" / "fd-build-windows11.sh"
LIVE = pathlib.Path("/home/signalss/a71/uefi")
MEMMAP_C = "Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c"
SCRIPT_SHA = "f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e"
SENTINEL_SHA = "3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99"
BOOT12_SHA = "81fbd008fac58be1043b2341cadedaba874f5ffa4cd1ff581fcb6a274982e3e5"
HEAPFIX_LINE = 'apply_patch memmap-heap-fix "$PATCH_HEAP" "$MEMMAP_C_REL" fatal'
RSYNC_TOKEN = 'rsync -a --exclude Build --exclude .git --exclude __pycache__ "$SRC/" "$UEFI/"'
SIZE_TOKEN = "3145728"
SEED_SIZE_TOKEN = "3145729"


def verify(text):
    fails = []

    def chk(cond, msg):
        if not cond:
            fails.append(msg)

    # --- live script (verbatim anchors + sha pin) ---
    stext = SCRIPT.read_text(errors="ignore")
    lines = stext.splitlines()

    def line(n):
        return lines[n - 1] if len(lines) >= n else ""

    sha = hashlib.sha256(SCRIPT.read_bytes()).hexdigest()
    chk(sha == SCRIPT_SHA, f"script sha {sha[:12]} != f047066b pin")
    chk(RSYNC_TOKEN in line(159), f"line 159 rsync token missing (got {line(159).strip()!r})")
    chk('patch --batch -p1 -d "$UEFI"' in line(166), "line 166 patch-d token missing")
    chk(HEAPFIX_LINE in line(221), "line 221 heap-fix token missing")
    chk('{"DXE Heap", 0x9A917000' in line(222), "line 222 heap grep token missing")
    chk("-n 4" in line(304), "canonical line 304 -n 4 missing")
    chk("acpi/merged8/a71-merged8.dsl" in line(99), "line 99 merged8 default missing")

    # --- audit tokens ---
    for tok in (
        "f047066b",
        "MAKEFLAGS=-j2",
        "-n 2",
        "-n 4",
        SIZE_TOKEN,
        "timeout 1500",
        "nice -n 10",
        "989855744",
        RSYNC_TOKEN,
        HEAPFIX_LINE,
        "env -u MERGED8_DSDT",
        "FD11_ALLOW_NO_HEAP2",
        "== **89**",
        "0xc070",
        "DXE Heap 2/Upper 0",
        "WLAN MSA` == 1",
        "0x9A917000+0x012E9000",
        "Mu-a71-boot12.img",
        "Mu-a71-boot12-fd12.img",
        BOOT12_SHA,
        "Collision warning",
        "pit-parse",
        "NOT part of the build",
        "989855744",
    ):
        chk(tok in text, f"audit missing token {tok!r}")

    # --- live sentinel pin (tree untouched) ---
    live = LIVE / MEMMAP_C
    chk(live.exists(), f"live sentinel missing {live}")
    if live.exists():
        lsha = hashlib.sha256(live.read_bytes()).hexdigest()
        chk(lsha == SENTINEL_SHA, f"live MemoryMapLib.c sha {lsha[:12]} != pin")
    return fails


def main():
    if not AUDIT.exists() or not SCRIPT.exists():
        print("RESULT BLOCKED (audit/script missing)")
        return 2
    text = AUDIT.read_text(errors="ignore")
    if "--seed" in sys.argv:
        before = hashlib.sha256(AUDIT.read_bytes()).hexdigest()
        seed_text = text.replace(SIZE_TOKEN, SEED_SIZE_TOKEN)
        flipped = seed_text != text and SIZE_TOKEN not in seed_text
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "audit-seed.md"
        seed_path.write_text(seed_text)
        try:
            fails = verify(seed_text) if flipped else ["seed flip did not apply"]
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
            try:
                SCRATCH.rmdir()
            except OSError:
                pass
    fails = verify(text)
    if fails:
        print(f"FAIL ({len(fails)} failures):")
        for f in fails:
            print(f"  FAIL {f}")
        return 1
    print("PASS: script sha f047066b, rsync/copy + heap-fix tokens, -n 4 canonical "
          "/ -n 2 tmp, MAKEFLAGS=-j2, size 3145728, disk min 989855744, "
          "89 expect, boot12 collision + distinct name, flash gate")
    return 0


if __name__ == "__main__":
    sys.exit(main())
