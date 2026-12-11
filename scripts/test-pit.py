#!/usr/bin/env python3
"""Verify PIT dump parse + BOOT fit + WinPE pe math (host-only, stdlib).

Default mode:
  - Parses a live heimdall print-pit dump if one has real entries
    (tmp/phase-pit/pit.txt, else tmp/phase-flash-pit.txt). The current
    tmp/phase-flash-pit.txt is a failed-connection log with 0 entries,
    so live mode is NEGATIVE-absent: harness asserts the absence record
    in PIT-AUDIT.md (verdict + exact capture command), never invents
    device partition sizes.
  - Always parses EMBEDDED_FIXTURE (labelled FIXTURE, not device data)
    to prove the parser + margin/userdata math: fixture BOOT bytes
    >= 1533952, margin calc, fixture USERDATA >= pe-size math.
  - Asserts real out/ sizes: Mu-a71-boot10.img == Mu-a71-boot9.img ==
    1533952, boot8 in 1500000..1599999 bound, a71-winpe.img == 67108864.

--seed: writes a tmp copy of the fixture with BOOT Block Count shrunk
32768 -> 1000 (512000 B < 1533952), parses it from disk; the fit assert
must FAIL -> exit 1 (expected). Live dump + out/ files untouched.
Seed scratch (tmp/phase-pit/seed/) is removed by the harness itself.

Exit: 0 PASS, 1 FAIL, 2 BLOCKED (missing required out/ input).
"""
import argparse
import hashlib
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOOT10_SIZE = 1533952
PE_SIZE = 67108864          # out/a71-winpe.img, 64 MiB exactly
GUIDE_SHRINK = 4294967296   # TEST-GUIDE/WINPE-AUDIT 4GB shrink as 4 GiB
BLOCK = 512

# FIXTURE ONLY -- invented block counts in heimdall print-pit text shape.
# Proves parser/math; NOT device data, never quoted as the A71 PIT.
EMBEDDED_FIXTURE = """\
Heimdall v2.2.2
PIT information:
----------------------------------------
Entry count: 4
----------------------------------------
Entry #0
Binary Type: 0 (AP)
Device Type: 2 (STORAGE)
Identifier: 0
Attributes: 5 (RWX)
Update Attributes: 1 (FOTAUpdate)
Name: BOOT
Block Size: 512
Block Count: 32768
Entry #1
Binary Type: 0 (AP)
Device Type: 2 (STORAGE)
Identifier: 1
Attributes: 5 (RWX)
Update Attributes: 1 (FOTAUpdate)
Name: RECOVERY
Block Size: 512
Block Count: 32768
Entry #2
Binary Type: 0 (AP)
Device Type: 2 (STORAGE)
Identifier: 2
Attributes: 5 (RWX)
Update Attributes: 1 (FOTAUpdate)
Name: SYSTEM
Block Size: 512
Block Count: 8388608
Entry #3
Binary Type: 0 (AP)
Device Type: 2 (STORAGE)
Identifier: 3
Attributes: 5 (RWX)
Update Attributes: 1 (FOTAUpdate)
Name: USERDATA
Block Size: 512
Block Count: 209715200
"""

FAILS = []
CHECKS = 0


def check(name, ok, detail=""):
    global CHECKS
    CHECKS += 1
    print(f"{'PASS' if ok else 'FAIL'} {name}" + (f" :: {detail}" if detail and not ok else ""))
    if not ok:
        FAILS.append(name)
    return ok


def sha256_file(p: Path):
    h = hashlib.sha256()
    with p.open("rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()


def parse_pit(text):
    """Strict-ish heimdall print-pit parse: Entry #n blocks carrying a
    Name (or Partition Name) and a Block Count (or
    'Partition Block Size/Count: <bs> / <bc>'). Bytes = blocks * block_size
    (block_size defaults to 512 when no Block Size line is present)."""
    entries, cur = [], None
    for line in text.splitlines():
        m = re.match(r"\s*Entry\s+#(\d+)\s*$", line)
        if m:
            cur = {"entry": int(m.group(1)), "name": None, "blocks": None,
                   "block_size": BLOCK, "raw": [line]}
            entries.append(cur)
            continue
        if cur is None:
            continue
        cur["raw"].append(line)
        m = re.match(r"\s*Partition Block Size/Count\s*:\s*(\d+)\s*/\s*(\d+)", line)
        if m:
            cur["block_size"], cur["blocks"] = int(m.group(1)), int(m.group(2))
            continue
        m = re.match(r"\s*(?:Partition\s+)?Name\s*:\s*(\S+)\s*$", line)
        if m:
            cur["name"] = m.group(1)
            continue
        m = re.match(r"\s*Block Size\s*:\s*(\d+)\s*$", line)
        if m:
            cur["block_size"] = int(m.group(1))
            continue
        m = re.match(r"\s*Block Count\s*:\s*(\d+)\s*$", line)
        if m:
            cur["blocks"] = int(m.group(1))
            continue
    valid = [e for e in entries if e["name"] is not None and e["blocks"] is not None]
    for e in valid:
        e["bytes"] = e["blocks"] * e["block_size"]
    return valid


def find(entries, wanted):
    for e in entries:
        if e["name"].upper() == wanted:
            return e
    return None


def fit_math(label, entries, boot_size, expect_fit):
    boot = find(entries, "BOOT")
    user = find(entries, "USERDATA")
    check(f"{label}: BOOT entry present (name as in dump)", boot is not None)
    check(f"{label}: USERDATA entry present (name as in dump)", user is not None)
    if boot is None or user is None:
        return
    print(f"{label} table (name/blocks/block_size/bytes):")
    for e in entries:
        print(f"  {e['name']}: blocks={e['blocks']} block_size={e['block_size']} bytes={e['bytes']}")
    margin = boot["bytes"] - boot_size
    pct = (margin / boot["bytes"] * 100) if boot["bytes"] else 0.0
    print(f"{label} BOOT bytes={boot['bytes']} image={boot_size} margin={margin} margin%={pct:.4f}")
    check(f"{label}: BOOT bytes >= boot image size ({boot_size})",
          boot["bytes"] >= boot_size, f"{boot['bytes']} < {boot_size}")
    if expect_fit:
        check(f"{label}: BOOT margin >= 0", margin >= 0, str(margin))
    print(f"{label} USERDATA bytes={user['bytes']} pe={PE_SIZE} "
          f"userdata-pe={user['bytes'] - PE_SIZE} ({(user['bytes'] - PE_SIZE) // 1048576} MiB left) "
          f"userdata-guide4GiB={user['bytes'] - GUIDE_SHRINK}")
    check(f"{label}: USERDATA bytes >= pe size ({PE_SIZE})",
          user["bytes"] >= PE_SIZE, str(user["bytes"]))
    check(f"{label}: USERDATA bytes >= guide 4GiB shrink ({GUIDE_SHRINK})",
          user["bytes"] >= GUIDE_SHRINK, str(user["bytes"]))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--seed", action="store_true",
                    help="shrink BOOT blocks in a tmp fixture copy; fit assert must FAIL (exit 1)")
    args = ap.parse_args()

    boot10 = ROOT / "out" / "Mu-a71-boot10.img"
    boot9 = ROOT / "out" / "Mu-a71-boot9.img"
    boot8 = ROOT / "out" / "Mu-a71-boot.img"
    winpe = ROOT / "out" / "a71-winpe.img"
    audit = ROOT / "PIT-AUDIT.md"
    live_dump = ROOT / "tmp" / "phase-flash-pit.txt"
    if not (boot10.is_file() and boot9.is_file()):
        print(f"MISSING: {boot10} / {boot9}", file=sys.stderr)
        return 2
    boot_size = boot10.stat().st_size
    print(f"boot10 size={boot_size} boot9 size={boot9.stat().st_size} "
          f"boot8 size={boot8.stat().st_size if boot8.is_file() else None} "
          f"winpe size={winpe.stat().st_size if winpe.is_file() else None}")
    check("Mu-a71-boot10.img size == 1533952", boot_size == BOOT10_SIZE, str(boot_size))
    check("Mu-a71-boot9.img size == 1533952", boot9.stat().st_size == BOOT10_SIZE,
          str(boot9.stat().st_size))
    if boot8.is_file():
        check("Mu-a71-boot.img (boot8) in 1500000..1599999 bound",
              1500000 <= boot8.stat().st_size <= 1599999, str(boot8.stat().st_size))
    if winpe.is_file():
        check("a71-winpe.img size == 67108864 (64 MiB)", winpe.stat().st_size == PE_SIZE,
              str(winpe.stat().st_size))
    check("1533952 == 2996 blocks x 512", BOOT10_SIZE == 2996 * BLOCK)

    if args.seed:
        return run_seed(boot_size, live_dump)

    # --- live dump: real entries -> LIVE asserts; 0 entries -> NEGATIVE ---
    candidates = [ROOT / "tmp" / "phase-pit" / "pit.txt",
                  ROOT / "tmp" / "phase-pit" / "pit-snapshot.txt",
                  live_dump]
    dump_path = next((p for p in candidates if p.is_file()), None)
    live_entries = parse_pit(dump_path.read_text()) if dump_path else []
    if live_entries:
        print(f"LIVE dump: {dump_path} entries={len(live_entries)}")
        fit_math("LIVE", live_entries, boot_size, expect_fit=True)
    else:
        print(f"NEGATIVE-absent: dump={dump_path} parsed entries=0 "
              f"(exists={dump_path is not None})")
        if dump_path and live_dump.is_file():
            raw = live_dump.read_text()
            check("live dump has 0 PIT entries (NEGATIVE-absent)",
                  len(parse_pit(raw)) == 0)
            check("live dump records failed connection (ERROR line)",
                  "ERROR: Protocol initialisation failed!" in raw)
        check("PIT-AUDIT.md present for absence-record asserts", audit.is_file())
        if audit.is_file():
            a = audit.read_text()
            check("audit records NEGATIVE-absent verdict", "NEGATIVE-absent" in a)
            check("audit records exact capture command",
                  "heimdall print-pit > tmp/phase-flash-pit.txt" in a)
            check("audit records detect-first guard", "heimdall detect" in a)
            check("audit states BOOT requirement (blocks x 512 >= 1533952)",
                  "1533952" in a and "2996" in a)

    # --- fixture: parser + math proof only, labelled FIXTURE everywhere ---
    fixture = parse_pit(EMBEDDED_FIXTURE)
    check("FIXTURE: embedded copy parses 4 entries", len(fixture) == 4, str(len(fixture)))
    fit_math("FIXTURE", fixture, boot_size, expect_fit=True)

    print(f"RESULT {'PASS' if not FAILS else 'FAIL'}: {len(FAILS)} failure(s), {CHECKS} checks")
    return 0 if not FAILS else 1


def run_seed(boot_size, live_dump):
    scratch = (ROOT / "tmp" / "phase-pit").resolve()
    if ROOT.resolve() not in scratch.parents:
        print(f"BLOCKED: seed dir escapes project: {scratch}", file=sys.stderr)
        return 2
    seed_dir = scratch / "seed"
    before = sha256_file(live_dump) if live_dump.is_file() else None
    seed_dir.mkdir(parents=True, exist_ok=True)
    seed_file = seed_dir / "pit-seed.txt"
    shrunk = EMBEDDED_FIXTURE.replace("Name: BOOT\nBlock Size: 512\nBlock Count: 32768",
                                      "Name: BOOT\nBlock Size: 512\nBlock Count: 1000")
    check("seed: BOOT shrink applied to tmp copy", shrunk != EMBEDDED_FIXTURE)
    seed_file.write_text(shrunk)
    print(f"seed: BOOT Block Count 32768 -> 1000 in {seed_file} "
          f"(fixture bytes 512000 < {boot_size})")
    try:
        entries = parse_pit(seed_file.read_text())
        fit_math("SEED", entries, boot_size, expect_fit=False)
    finally:
        shutil.rmtree(seed_dir, ignore_errors=True)
        print(f"seed: removed {seed_dir}")
    after = sha256_file(live_dump) if live_dump.is_file() else None
    check("seed: live dump untouched", after == before, f"before={before} after={after}")
    detected = any("BOOT bytes >=" in f for f in FAILS)
    if detected:
        print("RESULT FAIL (seed, expected): shrunk BOOT fit assert fired; live dump untouched")
    else:
        print("RESULT FAIL (seed): BOOT shrink was NOT detected")
    return 1


if __name__ == "__main__":
    sys.exit(main())
