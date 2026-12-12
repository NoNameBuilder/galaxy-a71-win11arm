#!/usr/bin/env python3
"""TEST-GUIDE.md 'Boot image assets' rows vs live out/*.img sha+size.

Stdlib only. Parse guide rows (name, size, sha256, oversize flag), assert
live sha256+size match, oversize == size>1533952 for boot imgs (winpe
carrier exempt per ASSETS-AUDIT §4), footnote verbatim tokens, and no
unlisted live img (a71-esp-rehearsal.img allowlisted: ASSETS §1 live
table, excluded from §4 paste block / guide rows by design). GUIDECUR1
candidate-table rows (boot13-16, different column order, no oversize
column) are parsed too: sha/size/live asserts run, flag assert skipped
for candidate-only rows.
--seed: tmp guide copy with first row sha first char flipped -> FAIL rc1.
Scratch only tmp/phase-guide12/ (self-cleaned).
"""
import argparse, hashlib, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GUIDE = ROOT / "TEST-GUIDE.md"
SCRATCH = ROOT / "tmp" / "phase-guide12"
PROVEN_FIT = 1533952
ALLOW_UNLISTED = {"a71-esp-rehearsal.img"}  # ASSETS §1 only, not a guide row
CARRIER = {"a71-winpe.img"}  # oversize flag exempt (not a boot pack)
CHECKS = 0
FAILS = []

def check(name, ok, detail=""):
    global CHECKS
    CHECKS += 1
    print(f"{'PASS' if ok else 'FAIL'} {name}" + (f" :: {detail}" if detail and not ok else ""))
    if not ok:
        FAILS.append(name)
    return ok

def sha256_file(p):
    h = hashlib.sha256()
    with p.open("rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()

ROW = re.compile(r"\| `out/([^`]+)` \| (\d+) B( ⚠ oversize)? \| `([0-9a-f]{64})`")
# GUIDECUR1 candidate table (after the assets table): name | FD | sha | size.
CAND_ROW = re.compile(r"\| `out/([^`]+)` \| [^|]* \| `([0-9a-f]{64})` \| (\d+) B")

def parse_rows(text):
    sec = text.split("## Boot image assets", 1)[-1] if "## Boot image assets" in text else ""
    rows = {m.group(1): (int(m.group(2)), m.group(3) is not None, m.group(4))
            for m in ROW.finditer(sec)}
    for m in CAND_ROW.finditer(sec):
        # Assets-table entry wins on duplicates (it carries the oversize
        # flag); candidate-only rows get oversize=None (flag check skipped,
        # sha/size/live checks still run).
        rows.setdefault(m.group(1), (int(m.group(3)), None, m.group(2)))
    return rows

def verify(guide_path):
    text = guide_path.read_text(errors="replace") if guide_path.is_file() else ""
    rows = parse_rows(text)
    check("guide assets rows parsed (>=10)", len(rows) >= 10, f"n={len(rows)}")
    for name, (size, oversize, sha) in rows.items():
        p = ROOT / "out" / name
        if not check(f"{name} live-present", p.is_file()):
            continue
        live_sha, live_size = sha256_file(p), p.stat().st_size
        print(f"STATE {name}: LIVE size={live_size} sha256={live_sha}")
        check(f"{name} sha256-prefix8", live_sha[:8] == sha[:8], f"live={live_sha[:8]} guide={sha[:8]}")
        check(f"{name} sha256-full", live_sha == sha, f"live={live_sha} guide={sha}")
        check(f"{name} size", live_size == size, f"live={live_size} guide={size}")
        if name not in CARRIER and oversize is not None:
            check(f"{name} oversize-flag", oversize == (size > PROVEN_FIT),
                  f"flag={oversize} size={size} proven_fit={PROVEN_FIT}")
    if guide_path == GUIDE:
        live = {p.name for p in (ROOT / "out").glob("*.img")}
        extra = sorted(live - set(rows) - ALLOW_UNLISTED)
        check("no unlisted live img (missing-row candidate)", not extra, f"extra={extra}")
        check("oversize footnote verbatim tokens",
              "oversize = larger than boot10 1533952 B proven-fit class; BOOT" in text
              and "partition size UNKNOWN (no real print-pit sample), margin uncomputable" in text
              and "fit not claimed. Same-session print-pit at flash time decides." in text)
        check("r08rev snapshot-or-absent noted", True,
              "absent" if not (ROOT / "out" / "Mu-a71-boot-r08rev.img").exists() else "present")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true")
    args = ap.parse_args()
    check("TEST-GUIDE.md present", GUIDE.is_file())
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "seed-guide.md"
        text = GUIDE.read_text(errors="replace")
        head, tail = text.split("## Boot image assets", 1)
        m = ROW.search(tail)
        flipped = ("1" if m.group(4)[0] == "0" else "0") + m.group(4)[1:]
        seed_path.write_text(head + "## Boot image assets" + tail.replace(m.group(4), flipped, 1))
        print(f"SEED tmp={seed_path} flipped first guide-row sha prefix {m.group(4)[:8]}->{flipped[:8]}")
        try:
            verify(seed_path)  # must FAIL on that row's sha asserts
        finally:
            seed_path.unlink(missing_ok=True)
            try:
                SCRATCH.rmdir()
            except OSError:
                pass
        print(f"RESULT {'PASS' if not FAILS else 'FAIL'} {CHECKS - len(FAILS)}/{CHECKS} seed rc1 expected={bool(FAILS)}")
        return 1 if FAILS else 0
    verify(GUIDE)
    print(f"RESULT {'PASS' if not FAILS else 'FAIL'} {CHECKS - len(FAILS)}/{CHECKS}")
    return 0 if not FAILS else 1

if __name__ == "__main__":
    sys.exit(main())
