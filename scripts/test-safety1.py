#!/usr/bin/env python3
"""Harness for SAFETY1-AUDIT.md (host-only, stdlib, text reads only).

Default: recomputes the token census from the 5 source docs
(`heimdall|fastboot|flash|Odin` case-insensitive substring OR standalone
`\\bdd\\b`), asserts the audit's census total / per-file counts / verdict
counts (SAFE 155 / AMBIGUOUS 18 / CONTRADICTION 0), prohibition-quote
tokens, `--BOOT`-only heimdall-flash flags, and zero `.lz4` heimdall
flash images. Creates no scratch. Executes no device commands.

--seed: copies the audit into tmp/phase-safety1/ scratch, flips the
census-count token (`Census total: 173 lines` -> `...: 999 lines`) in
the copy; audit-token asserts FAIL -> exit 1 (expected); production
audit + sources untouched. Seed scratch self-cleans on every exit.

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
SOURCES = ["TEST-GUIDE.md", "PHONE-READY.md", "BISECT-PROTOCOL.md",
           "STOCK-READY.md", "PHOTO-INTAKE.md"]
SCRATCH = ROOT / "tmp" / "phase-safety1"
TOKEN = re.compile(r"heimdall|fastboot|flash|Odin", re.I)
DD = re.compile(r"\bdd\b")
FLASH_CMD = re.compile(r"heimdall flash\s+(--[A-Za-z]+)\s+(\S+)")

# AMBIGUOUS lines exactly as classified in SAFETY1-AUDIT.md.
AMBIG = {
    ("TEST-GUIDE.md", 458), ("TEST-GUIDE.md", 462),
    ("TEST-GUIDE.md", 465), ("TEST-GUIDE.md", 470),
    ("TEST-GUIDE.md", 473), ("TEST-GUIDE.md", 478),
    ("TEST-GUIDE.md", 284),
    ("PHONE-READY.md", 31),
    ("BISECT-PROTOCOL.md", 276), ("BISECT-PROTOCOL.md", 280),
    ("BISECT-PROTOCOL.md", 324), ("BISECT-PROTOCOL.md", 327),
    ("BISECT-PROTOCOL.md", 389), ("BISECT-PROTOCOL.md", 392),
    ("BISECT-PROTOCOL.md", 439), ("BISECT-PROTOCOL.md", 442),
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


def audit_tokens(total, per_file, safe, amb):
    toks = [
        f"Census total: {total} lines",
        f"SAFE-CONSISTENT: {safe}",
        f"AMBIGUOUS: {amb}",
        "CONTRADICTION: 0",
        "**NONE.** Coverage: all 173 censused lines",
        "`--BOOT` spelling variants: none",
        "executable device/flash commands: 0",
        "dd if=out/a71-winpe.img of=<host_pe_slice> bs=512 skip=1638434 count=1638332",
        "dd if=/workspace/pe.fat of=/dev/block/by-name/pe bs=512 count=1638332",
    ]
    toks += [f"{f}: {n} token lines" for f, n in per_file.items()]
    toks += PROHIBITION_TOKENS
    toks += [f"{f}:{n}" for f, n in sorted(AMBIG)]
    return toks


def audit_fails(text, toks):
    return [t for t in toks if t not in text]


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--seed", action="store_true",
                    help="flip census-count token in tmp audit copy; must FAIL rc1")
    args = ap.parse_args()

    if not AUDIT.is_file() or any(not (ROOT / f).is_file() for f in SOURCES):
        missing = [f for f in SOURCES if not (ROOT / f).is_file()]
        print(f"BLOCKED: audit={AUDIT.is_file()} missing={missing}", file=sys.stderr)
        return 2
    if ROOT.resolve() not in SCRATCH.resolve().parents:
        print(f"BLOCKED: scratch escapes project: {SCRATCH}", file=sys.stderr)
        return 2

    per_file, hits = census()
    total = len(hits)
    amb = sum(1 for h in hits if h in AMBIG)
    safe = total - amb
    toks = audit_tokens(total, per_file, safe, amb)
    audit_before = sha(AUDIT)
    sources_before = {f: sha(ROOT / f) for f in SOURCES}

    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        try:
            text = AUDIT.read_text(errors="replace")
            needle = f"Census total: {total} lines"
            flipped = text.replace(needle, "Census total: 999 lines")
            copy = SCRATCH / "SAFETY1-AUDIT-seed.md"
            copy.write_text(flipped)
            print(f"seed copy: {copy} ({needle} -> Census total: 999 lines)")
            check("seed: census-count token flipped in tmp copy",
                  flipped != text and "Census total: 999 lines" in flipped
                  and needle not in flipped)
            fails = audit_fails(flipped, toks)
            check("seed: audit token asserts FAIL on flipped copy (expected)",
                  len(fails) > 0, f"missing={fails}")
            print(f"seed missing tokens (expected): {fails}")
            check("seed: production audit untouched", sha(AUDIT) == audit_before)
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
    check("SAFETY1-AUDIT.md present", AUDIT.is_file())
    check("census: phone-ready 49 lines",
          len((ROOT / "PHONE-READY.md").read_text(errors="replace").splitlines()) == 49)
    for t in toks:
        check(f"audit token {t!r}", t in a)
    check("verdict counts sum to census total", safe + amb == total,
          f"safe={safe} amb={amb} total={total}")
    check("expected verdict split 155/18/0", (safe, amb) == (155, 18),
          f"safe={safe} amb={amb}")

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
    check("sources untouched during harness",
          all(sha(ROOT / f) == sources_before[f] for f in SOURCES))
    check("audit untouched during harness", sha(AUDIT) == audit_before)
    print(f"RESULT {'PASS' if not FAILS else 'FAIL'}: "
          f"{len(FAILS)} failure(s), {CHECKS} checks")
    return 0 if not FAILS else 1


if __name__ == "__main__":
    sys.exit(main())
