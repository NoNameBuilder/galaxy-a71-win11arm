#!/usr/bin/env python3
"""TEST-GUIDE.md r11rev assets row vs live out/Mu-a71-boot-r11rev.img.

Stdlib only. Asserts r11rev row (name/size/sha, oversize flag, B1-split
label) in 'Boot image assets' and live img sha256+size match R11FD2 record.
--seed: tmp guide copy under tmp/phase-guide14/, r11rev sha prefix flipped
-> FAIL rc1. Scratch self-cleaned.
"""
import argparse, hashlib, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GUIDE = ROOT / "TEST-GUIDE.md"
IMG = ROOT / "out" / "Mu-a71-boot-r11rev.img"
SCRATCH = ROOT / "tmp" / "phase-guide14"
EXPECT_SHA = "cacbb7ada8c5fc520590552e9ce1ca9a6bf5fc97223b200af189038e110aab4b"
EXPECT_SIZE = 1564672
EXPECT_FD = "001cf95bd2ed1cbc4c4d69ad8ae94a3b0e1aa736720daad37a90a4346d25753e"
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

ROW = re.compile(r"\| `out/Mu-a71-boot-r11rev\.img` \| (\d+) B( ⚠ oversize)? \| `([0-9a-f]{64})` \| ([^|]+) \| ([^|]+) \|")

def verify(guide_path):
    text = guide_path.read_text(errors="replace") if guide_path.is_file() else ""
    sec = text.split("## Boot image assets", 1)[-1] if "## Boot image assets" in text else ""
    rows = list(ROW.finditer(sec))
    check("r11rev row present exactly once", len(rows) == 1, f"n={len(rows)}")
    if rows:
        m = rows[0]
        size, oversize, sha, fd_col, branch_col = int(m.group(1)), m.group(2) is not None, m.group(3), m.group(4).strip(), m.group(5).strip()
        check("r11rev name token", "Mu-a71-boot-r11rev.img" in m.group(0))
        check("r11rev size token", size == EXPECT_SIZE, f"guide={size} expect={EXPECT_SIZE}")
        check("r11rev oversize flag", oversize and size > 1533952, f"flag={oversize} size={size}")
        check("r11rev sha-prefix token", sha[:8] == EXPECT_SHA[:8], f"guide={sha[:8]} expect={EXPECT_SHA[:8]}")
        check("r11rev sha full (guide style)", sha == EXPECT_SHA, f"guide={sha} expect={EXPECT_SHA}")
        check("r11rev embedded FD token", EXPECT_FD in fd_col, fd_col)
        check("r11rev B1-split R11-only gated-on-photo label", "B1-split" in branch_col and "R11-only" in branch_col and "gated-on-photo" in branch_col, branch_col)
    check("live img present", IMG.is_file())
    if IMG.is_file():
        live_sha, live_size = sha256_file(IMG), IMG.stat().st_size
        print(f"STATE Mu-a71-boot-r11rev.img: LIVE size={live_size} sha256={live_sha}")
        check("live img size vs R11FD2", live_size == EXPECT_SIZE, f"live={live_size} expect={EXPECT_SIZE}")
        check("live img sha vs R11FD2", live_sha == EXPECT_SHA, f"live={live_sha} expect={EXPECT_SHA}")
        if rows:
            check("live img sha-prefix vs guide", live_sha[:8] == rows[0].group(3)[:8], f"live={live_sha[:8]} guide={rows[0].group(3)[:8]}")
            check("live img sha vs guide", live_sha == rows[0].group(3), f"live={live_sha} guide={rows[0].group(3)}")
    check("oversize footnote covers >1533952 class",
          "oversize = larger than boot10 1533952 B proven-fit class; BOOT" in text
          and "fit not claimed. Same-session print-pit at flash time decides." in text)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true")
    args = ap.parse_args()
    check("TEST-GUIDE.md present", GUIDE.is_file())
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "seed-TEST-GUIDE.md"
        text = GUIDE.read_text(errors="replace")
        flipped = ("0" if EXPECT_SHA[0] != "0" else "1") + EXPECT_SHA[1:]
        if EXPECT_SHA not in text:
            check("seed precondition guide r11rev sha present", False)
        else:
            seed_path.write_text(text.replace(EXPECT_SHA, flipped, 1))
            print(f"SEED tmp={seed_path} flipped r11rev sha prefix {EXPECT_SHA[:8]}->{flipped[:8]}")
        try:
            verify(seed_path)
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
