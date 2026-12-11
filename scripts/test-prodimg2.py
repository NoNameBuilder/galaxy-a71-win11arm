#!/usr/bin/env python3
"""Harness for PRODIMG2 restore lane. Stdlib only.

Asserts the five scripts enumerated in PRODIMG-AUDIT.md (materialized this
lane from git HEAD blobs) exist at their exact paths, match the embedded
PRODIMG-AUDIT sha256 values, and py_compile cleanly (pyc written to scratch).
Usage: test-prodimg2.py [--seed-only]
--seed-only: flip one byte in a tmp copy of validate.py; PASS when the
embedded-sha check detects the flip (inner sha assert FAIL expected).
Scratch: tmp/phase-prodimg2/test-prodimg2/ (recreated on demand).
"""
import hashlib
import py_compile
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-prodimg2" / "test-prodimg2"
SEED_ONLY = "--seed-only" in sys.argv[1:]

EXPECTED = {
    "scripts/test-production-e2e.py":
        "83eb8a8eeb602b85e55a66f8b2e36f99534103f6aa11ff2776ac2f445a3b929c",
    "scripts/test-preinjected-wim.py":
        "998dc226e56d7404e3309f12d06295427d88d0507b03fd4a531ef252853d1745",
    "scripts/make-image-rehearsal.py":
        "0b2eb6d8cca0544f022a83973a912f1c5f48aa51836544df4f9208e5805a6d25",
    "scripts/test-image-rehearsal.py":
        "1d1a0190651ecb810fdf55cdfb9ba9d29bf4563d80fef2b9b3e41d4455ee476a",
    "scripts/validate.py":
        "34bc06957806650fa2349156227eb70e60164f104dd71533087932315c74862d",
}

fails = []


def check(name, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {detail}".rstrip())
    if not ok:
        fails.append(name)


def seed_only():
    SCRATCH.mkdir(parents=True, exist_ok=True)
    src = ROOT / "scripts/validate.py"
    want_sha = EXPECTED["scripts/validate.py"]
    data = bytearray(src.read_bytes())
    i = data.find(b"iso-present")
    assert i >= 0
    data[i] ^= 0x01  # flip one bit in a token inside the tmp copy
    copy = SCRATCH / "validate-seed-copy.py"
    copy.write_bytes(bytes(data))
    got = hashlib.sha256(copy.read_bytes()).hexdigest()
    check("seed-byte-flip-sha-mismatch-detected", got != want_sha, got)
    check("seed-original-untouched",
          hashlib.sha256(src.read_bytes()).hexdigest() == want_sha)
    print("ALL PASS" if not fails else f"FAILURES: {fails}")
    return 1 if fails else 0


def main():
    if SEED_ONLY:
        return seed_only()
    SCRATCH.mkdir(parents=True, exist_ok=True)
    for rel, want_sha in EXPECTED.items():
        p = ROOT / rel
        check(f"exists-{rel}", p.is_file())
        if not p.is_file():
            continue
        got = hashlib.sha256(p.read_bytes()).hexdigest()
        check(f"sha256-{rel}", got == want_sha, got)
        try:
            py_compile.compile(str(p), cfile=str(SCRATCH / (p.stem + ".pyc")),
                               doraise=True)
            check(f"py_compile-{rel}", True, "rc=0")
        except Exception as e:
            check(f"py_compile-{rel}", False, str(e))
    print("ALL PASS" if not fails else f"FAILURES: {fails}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
