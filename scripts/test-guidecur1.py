#!/usr/bin/env python3
"""GUIDECUR1 harness (host-only, stdlib, tokens live vs disk).

Checks TEST-GUIDE.md GUIDECUR1 section against live disk: each candidate
img sha-prefix/full sha matches sha256sum actual, flash-a71-boot.sh
known-sha for boot15 present in guide, PIT-STOP wording, boot16 pending,
WinPE tools present. --seed flips boot15 sha token in tmp copy -> FAIL rc1.
Scratch tmp/phase-guidecur1/ self-cleans every exit. Exit 0 PASS, 1 FAIL.
"""
import argparse
import hashlib
import pathlib
import re
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
GUIDE = ROOT / "TEST-GUIDE.md"
SCRATCH = ROOT / "tmp" / "phase-guidecur1"

CANDIDATES = [
    "out/Mu-a71-boot-bisect.img",
    "out/Mu-a71-boot12-fd12.img",
    "out/Mu-a71-boot13-fd13.img",
    "out/Mu-a71-boot14-fd14.img",
    "out/Mu-a71-boot15-fd15.img",
    "out/Mu-a71-boot16-fd16.img",
]
WINPE = ["scripts/deploy-winpe-pe.py", "scripts/push-winpe-contents.py",
         "scripts/rehearse-winpe-deploy.py", "scripts/make-production-image.py"]

fails = []
checks = 0


def check(name, ok, detail=""):
    global checks
    checks += 1
    print(f"{'PASS' if ok else 'FAIL'} {name}" + (f" :: {detail}" if detail and not ok else ""))
    if not ok:
        fails.append(name)
    return ok


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def verify(text, label, live):
    for rel, digest, size in live["cands"]:
        check(f"{label}: {rel} full sha in guide", digest in text, digest)
        check(f"{label}: {rel} sha-prefix8 in guide", digest[:8] in text)
        check(f"{label}: {rel} size in guide", str(size) in text)
    check(f"{label}: boot15 flash-table sha in guide", live["boot15_flash_sha"] in text)
    check(f"{label}: boot15 flash-table sha == live img", live["boot15_flash_sha"] == live["boot15_live"])
    check(f"{label}: capture-pit live sha in guide", live["capture_sha"] in text)
    for tok in ["PIT-STOP", "BOOT_bytes unknown", "NOT-IN-DOWNLOAD",
                "flash-a71-boot.sh", "capture-pit.sh", "rehearse-flash.py",
                "PITGO=1", "--execute", "dry-run", "67108864",
                "Heimdall cannot send `.lz4` files directly",
                "superseded", "FD2 bisect first"]:
        check(f"{label}: token {tok!r}", tok in text)
    boot16 = ROOT / "out/Mu-a71-boot16-fd16.img"
    if boot16.is_file():
        check(f"{label}: boot16 present live sha in guide", sha(boot16) in text)
    else:
        check(f"{label}: boot16 pending line (absent live)", "boot16 pending" in text)
    for rel in WINPE:
        check(f"{label}: winpe tool present {rel}", (ROOT / rel).is_file())
        check(f"{label}: winpe tool named in guide {rel}", pathlib.PurePath(rel).name in text)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--seed", action="store_true")
    args = ap.parse_args()
    if not GUIDE.is_file():
        print(f"BLOCKED: guide missing {GUIDE}", file=sys.stderr)
        return 1
    if ROOT.resolve() not in SCRATCH.resolve().parents:
        print("BLOCKED: scratch escapes project", file=sys.stderr)
        return 1
    live = {"cands": []}
    for rel in CANDIDATES:
        p = ROOT / rel
        live["cands"].append((rel, sha(p), p.stat().st_size) if p.is_file() else (rel, "", 0))
    live["boot15_live"] = dict((r, d) for r, d, _ in live["cands"])["out/Mu-a71-boot15-fd15.img"]
    flash = (ROOT / "scripts/flash-a71-boot.sh").read_text(errors="replace")
    m = re.search(r"Mu-a71-boot15-fd15\.img\)\s+EXPECTED=\"([0-9a-f]{64})\"", flash)
    live["boot15_flash_sha"] = m.group(1) if m else ""
    live["capture_sha"] = sha(ROOT / "scripts/capture-pit.sh")
    prod_before = GUIDE.read_bytes()
    try:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        if args.seed:
            flipped = ("0" if live["boot15_live"][0] != "0" else "1") + live["boot15_live"][1:]
            seeded = prod_before.decode(errors="replace").replace(live["boot15_live"], flipped)
            copy = SCRATCH / "TEST-GUIDE-seed.md"
            copy.write_text(seeded)
            check("seed: flip applied in tmp copy", flipped in seeded and live["boot15_live"] not in seeded)
            verify(copy.read_text(errors="replace"), "seed", live)
            check("seed: production guide untouched", GUIDE.read_bytes() == prod_before)
            print(f"RESULT {'FAIL' if fails else 'PASS'} (seed): {len(fails)} failure(s), {checks} checks - expected" if fails else f"RESULT PASS (seed): {checks} checks - UNEXPECTED")
            return 1 if fails else 0
        text = prod_before.decode(errors="replace")
        verify(text, "guide", live)
        check("guide: production guide untouched by verify", GUIDE.read_bytes() == prod_before)
        print(f"RESULT {'PASS' if not fails else 'FAIL'}: {len(fails)} failure(s), {checks} checks")
        return 0 if not fails else 1
    finally:
        if SCRATCH.is_dir():
            shutil.rmtree(SCRATCH, ignore_errors=True)
        print(f"cleaned {SCRATCH} exists={SCRATCH.exists()}")


if __name__ == "__main__":
    sys.exit(main())
