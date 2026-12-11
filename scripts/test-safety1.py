#!/usr/bin/env python3
"""Harness for SAFETY1-AUDIT.md (host-only, stdlib, text reads only).

Default: recomputes the token census from the 5 source docs
(`heimdall|fastboot|flash|Odin` case-insensitive substring OR standalone
`\\bdd\\b`), asserts measured post-GUIDE26/GUIDE27 census total /
per-file counts / verdict counts (SAFE 188 / AMBIGUOUS 2 / CONTRADICTION 0)
in SHAFIX30-AUDIT.md (superseding census; SAFETY1-AUDIT.md prohibition
tokens still asserted there), `--BOOT`-only heimdall-flash flags, zero

`.lz4` heimdall flash images, the ±3-line `≤ BOOT` gate rule (remaining
ungated flash lines == AMBIG below), and absence of the TEST-GUIDE dd
ESP shorthand (expanded form present). No device commands executed.

--seed: copies SHAFIX30-AUDIT.md into tmp/phase-shafix30/ scratch, flips
the census-count token in the copy; census-token asserts FAIL -> exit 1
(expected); production audits + sources untouched. Seed scratch
self-cleans on every exit.

Exit: 0 PASS, 1 FAIL, 2 BLOCKED (audit/source missing).
"""
import argparse
import hashlib
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "SAFETY1-AUDIT.md"
CENSUS_AUDIT = ROOT / "SHAFIX30-AUDIT.md"
SOURCES = ["TEST-GUIDE.md", "PHONE-READY.md", "BISECT-PROTOCOL.md",
           "STOCK-READY.md", "PHOTO-INTAKE.md"]
SCRATCH = ROOT / "tmp" / "phase-shafix30"
TOKEN = re.compile(r"heimdall|fastboot|flash|Odin", re.I)
DD = re.compile(r"\bdd\b")
FLASH_CMD = re.compile(r"heimdall flash\s+(--[A-Za-z]+)\s+(\S+)")

# Measured post-GUIDE26/GUIDE27(+GUIDE28 PHONE-READY) census.
EXPECTED_TOTAL = 190
EXPECTED_PER_FILE = {
    "TEST-GUIDE.md": 81, "PHONE-READY.md": 14, "BISECT-PROTOCOL.md": 80,
    "STOCK-READY.md": 5, "PHOTO-INTAKE.md": 10,
}
EXPECTED_SAFE, EXPECTED_AMB = 188, 2

# Remaining AMBIGUOUS lines: flash lines lacking a `≤ BOOT` gate within
# ±3 lines (measured in TEST-GUIDE + BISECT-PROTOCOL + PHONE-READY:
# none; STOCK-READY:10 and :36 remain ungated).
AMBIG = {
    ("STOCK-READY.md", 10), ("STOCK-READY.md", 36),
}

PROHIBITION_TOKENS = [
    "Never run `fastboot flash`",
    "must **never** be `fastboot flash`ed over the phone",
    "Whole-image `dd` of `out/a71-winpe.img` to any device block is **prohibited**",
    "only the exact `pe` partition slice",
    "Whole-image `dd` and `fastboot flash out/a71-winpe.img` remain prohibited.",
    "Gate: image size must be ≤ BOOT size else STOP — do not flash.",
    "Heimdall cannot send `.lz4` files directly — UNSUPPORTED direct",
    "do not reflash boot10/boot11 just to recreate Stage 0",
    "Every flash below is `heimdall flash --BOOT ...`",
]

FAILS = []
CHECKS = 0


def check(name, ok, detail=""):
    global CHECKS
    CHECKS += 1
    print(f"{'PASS' if ok else 'FAIL'} {name}"
          + (f" :: {detail}" if detail and not ok else ""))
    if not ok:
        FAILS.append(name)
    return ok


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest() if p.is_file() else None


def census():
    per_file, hits = {}, []
    for f in SOURCES:
        lines = (ROOT / f).read_text(errors="replace").splitlines()
        fh = [(f, i) for i, l in enumerate(lines, 1)
              if TOKEN.search(l) or DD.search(l)]
        per_file[f] = len(fh)
        hits.extend(fh)
    return per_file, hits


def ungated_flash_lines():
    """Flash lines (`heimdall flash --BOOT`) with no `≤ BOOT` within ±3."""
    out = []
    for f in SOURCES:
        lines = (ROOT / f).read_text(errors="replace").splitlines()
        for idx, l in enumerate(lines):
            if "heimdall flash --BOOT" in l:
                window = lines[max(0, idx - 3): idx + 4]
                if not any("≤ BOOT" in w for w in window):
                    out.append((f, idx + 1))
    return sorted(out)


def census_tokens(total, per_file, safe, amb):
    toks = [
        f"Census total: {total} lines",
        f"SAFE-CONSISTENT: {safe}",
        f"AMBIGUOUS: {amb}",
        "CONTRADICTION: 0",
        f"**NONE.** Coverage: all {total} censused lines",
    ]
    toks += [f"{f}: {n} token lines" for f, n in per_file.items()]
    toks += [f"{f}:{n}" for f, n in sorted(AMBIG)]
    return toks


def safety_tokens():
    toks = [
        "CONTRADICTION: 0",
        "`--BOOT` spelling variants: none",
        "executable device/flash commands: 0",
        "dd if=out/a71-winpe.img of=<host_pe_slice> bs=512 skip=1638434 count=1638332",
        "dd if=/workspace/pe.fat of=/dev/block/by-name/pe bs=512 count=1638332",
    ]
    return toks + PROHIBITION_TOKENS


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--seed", action="store_true",
                    help="flip census-count token in tmp audit copy; must FAIL rc1")
    args = ap.parse_args()

    audits = [AUDIT, CENSUS_AUDIT]
    if any(not p.is_file() for p in audits) or any(not (ROOT / f).is_file() for f in SOURCES):
        missing = [p.name for p in audits if not p.is_file()] + \
                  [f for f in SOURCES if not (ROOT / f).is_file()]
        print(f"BLOCKED: missing={missing}", file=sys.stderr)
        return 2
    if ROOT.resolve() not in SCRATCH.resolve().parents:
        print(f"BLOCKED: scratch escapes project: {SCRATCH}", file=sys.stderr)
        return 2

    per_file, hits = census()
    total = len(hits)
    amb = sum(1 for h in hits if h in AMBIG)
    safe = total - amb
    toks = census_tokens(total, per_file, safe, amb)
    stoks = safety_tokens()
    audits_before = {p: sha(p) for p in audits}
    sources_before = {f: sha(ROOT / f) for f in SOURCES}

    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        try:
            text = CENSUS_AUDIT.read_text(errors="replace")
            needle = f"Census total: {total} lines"
            flipped = text.replace(needle, "Census total: 999 lines")
            copy = SCRATCH / "SHAFIX30-AUDIT-seed.md"
            copy.write_text(flipped)
            print(f"seed copy: {copy} ({needle} -> Census total: 999 lines)")
            check("seed: census-count token flipped in tmp copy",
                  flipped != text and "Census total: 999 lines" in flipped
                  and needle not in flipped)
            fails = [t for t in toks if t not in flipped]
            check("seed: audit token asserts FAIL on flipped copy (expected)",
                  len(fails) > 0, f"missing={fails}")
            print(f"seed missing tokens (expected): {fails}")
            check("seed: production audits untouched",
                  all(sha(p) == audits_before[p] for p in audits))
            check("seed: sources untouched",
                  all(sha(ROOT / f) == sources_before[f] for f in SOURCES))
            print(f"RESULT {'FAIL' if fails else 'PASS'} (seed): "
                  f"{len(fails)} token failure(s), {CHECKS} checks"
                  + (" - expected" if fails else " - UNEXPECTED"))
            return 1 if fails else 0
        finally:
            if SCRATCH.is_dir():
                shutil.rmtree(SCRATCH, ignore_errors=True)
            print(f"cleaned {SCRATCH} exists={SCRATCH.exists()}")

    a = AUDIT.read_text(errors="replace")
    ca = CENSUS_AUDIT.read_text(errors="replace")
    check("SAFETY1-AUDIT.md present", AUDIT.is_file())
    check("SHAFIX30-AUDIT.md present (superseding census)", CENSUS_AUDIT.is_file())
    check("census: phone-ready 52 lines",
          len((ROOT / "PHONE-READY.md").read_text(errors="replace").splitlines()) == 52)
    check("census total 190", total == EXPECTED_TOTAL, f"total={total}")
    check("census per-file 81/14/80/5/10", per_file == EXPECTED_PER_FILE,
          f"per_file={per_file}")
    for t in toks:
        check(f"SHAFIX30 census token {t!r}", t in ca)
    for t in stoks:
        check(f"SAFETY1 token {t!r}", t in a)
    check("verdict counts sum to census total", safe + amb == total,
          f"safe={safe} amb={amb} total={total}")
    check("expected verdict split 188/2/0", (safe, amb) == (EXPECTED_SAFE, EXPECTED_AMB),
          f"safe={safe} amb={amb}")
    check("contradictions 0 asserted", "CONTRADICTION: 0" in a and "CONTRADICTION: 0" in ca)

    # ±3 gate rule: remaining ungated flash lines == AMBIG (STOCK only).
    ungated = ungated_flash_lines()
    check("±3 ≤BOOT gate: ungated flash lines == STOCK-READY.md:10,36",
          ungated == sorted(AMBIG), f"ungated={ungated}")

    # Source-level checks: flags and .lz4 images in heimdall flash commands.
    flags, imgs, bad = [], [], []
    for f in SOURCES:
        for i, l in enumerate((ROOT / f).read_text(errors="replace").splitlines(), 1):
            for flag, img in FLASH_CMD.findall(l):
                flags.append(flag)
                imgs.append(img)
                if img.rstrip("`.,;)").endswith(".lz4"):
                    bad.append(f"{f}:{i}:{img}")
    check("heimdall flash flags all exactly --BOOT",
          bool(flags) and set(flags) == {"--BOOT"}, f"flags={sorted(set(flags))}")
    check(f"heimdall flash commands count 15 (got {len(flags)})", len(flags) == 15)
    check("no .lz4 image in any heimdall flash command", not bad, f"bad={bad}")

    # Prohibition quotes must also exist in the sources themselves.
    tg = (ROOT / "TEST-GUIDE.md").read_text(errors="replace")
    st = (ROOT / "STOCK-READY.md").read_text(errors="replace")
    check("source prohibition: whole-image dd",
          "Whole-image `dd` of `out/a71-winpe.img` to any" in tg)
    check("source prohibition: size gate",
          "Gate: image size must be ≤ BOOT size else STOP — do not flash." in tg)
    check("source prohibition: lz4 unsupported",
          "Heimdall cannot send `.lz4` files directly — UNSUPPORTED direct" in st)
    # dd ESP shorthand (SAFETY1 A-11) expanded by GUIDE26: shorthand absent.
    check("dd shorthand absent (A-11 expanded)",
          "`dd ... bs=512 skip=34 count=1638400`" not in tg)
    check("dd ESP expanded form present",
          "dd if=out/a71-winpe.img of=<host_esp_slice> bs=512 skip=34 count=1638400" in tg)
    check("sources untouched during harness",
          all(sha(ROOT / f) == sources_before[f] for f in SOURCES))
    check("audits untouched during harness",
          all(sha(p) == audits_before[p] for p in audits))
    print(f"RESULT {'PASS' if not FAILS else 'FAIL'}: "
          f"{len(FAILS)} failure(s), {CHECKS} checks")
    return 0 if not FAILS else 1


if __name__ == "__main__":
    sys.exit(main())
