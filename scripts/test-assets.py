#!/usr/bin/env python3
"""Live sha256/size asserts for 6 boot imgs in out/ vs ASSETS-AUDIT records.

Stdlib only. Normal: PASS rc0. Per file: LIVE (present, sha+size assert)
or ABSENT (missing file -> ASSETS-AUDIT.md `ABSENT-NOTE: <name>` token assert).
--seed: write tmp table with flipped sha prefix, verify it -> FAIL rc1 expected.
Scratch only tmp/phase-assets/ (seed table, self-cleaned).
"""
import argparse, hashlib, shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "ASSETS-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-assets"

# name: (size, sha256) recorded in audits (see ASSETS-AUDIT.md)
EXPECTED = {
    "Mu-a71-boot-bisect.img": (1517568, "c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82"),
    "Mu-a71-boot-pristine.img": (1488896, "d6fb941a83ac7f2c514bee1e0ecab78f6ae880239723d9f3ad11494720923be7"),
    "Mu-a71-boot12.img": (1564672, "81fbd008fac58be1043b2341cadedaba874f5ffa4cd1ff581fcb6a274982e3e5"),
    "Mu-a71-boot-seclog.img": (1542144, "75bfa64ccfa38ca780d7d000f40a3a114162e1b4cef5cac44bc36ddb5dd979e3"),
    "Mu-a71-boot-memmaprev.img": (1564672, "731d8033f04e418cb1a4f73328b027abd5a79d0d06ec2c8b8823d28077fe01d4"),
    "Mu-a71-boot10.img": (1533952, "ccc3478ce91fc487e284852c04f9644d55fd15ec1e891eeef306ece3a2abc032"),
}
PROVEN_FIT = 1533952  # boot10 size, flashed rc0 (see ASSETS-AUDIT size sanity)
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

def verify(table, audit_text):
    for name, (size, sha) in table.items():
        p = ROOT / "out" / name
        if p.is_file():
            live_sha, live_size = sha256_file(p), p.stat().st_size
            print(f"STATE {name}: LIVE size={live_size} sha256={live_sha} "
                  f"oversize_vs_boot10={live_size > PROVEN_FIT}")
            check(f"{name} sha256", live_sha == sha, f"live={live_sha} exp={sha}")
            check(f"{name} size", live_size == size, f"live={live_size} exp={size}")
        else:
            token = f"ABSENT-NOTE: {name}"
            print(f"STATE {name}: ABSENT (audit-note token assert instead)")
            check(f"{name} absent-audit-note", token in audit_text, f"missing {token!r} in ASSETS-AUDIT.md")
    check("audit margin-unknown warning present",
          "margin uncomputable" in audit_text and "This audit does not invent a margin" in audit_text)

def flipped(sha):
    return ("1" if sha[0] == "0" else "0") + sha[1:]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true")
    args = ap.parse_args()
    audit_text = AUDIT.read_text(errors="replace") if AUDIT.is_file() else ""
    check("ASSETS-AUDIT.md present", AUDIT.is_file())
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        table_path = SCRATCH / "seed-table.txt"
        seeded = {n: (s, flipped(h)) for n, (s, h) in EXPECTED.items()}
        table_path.write_text("".join(f"{n}\t{s}\t{h}\n" for n, (s, h) in seeded.items()))
        print(f"SEED table={table_path} flipped sha prefixes (first char)")
        try:
            verify(seeded, audit_text)  # must FAIL on sha asserts
        finally:
            table_path.unlink(missing_ok=True)
            try:
                SCRATCH.rmdir()
            except OSError:
                pass
        print(f"RESULT {'PASS' if not FAILS else 'FAIL'} {CHECKS - len(FAILS)}/{CHECKS} seed rc1 expected={bool(FAILS)}")
        return 1 if FAILS else 0
    verify(EXPECTED, audit_text)
    print(f"RESULT {'PASS' if not FAILS else 'FAIL'} {CHECKS - len(FAILS)}/{CHECKS}")
    return 0 if not FAILS else 1

if __name__ == "__main__":
    sys.exit(main())
