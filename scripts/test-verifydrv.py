#!/usr/bin/env python3
"""VERIFYDRV harness (stdlib only): post-integration drivers checks.

Asserts vendor/drivers INF count == 110 on disk (109 staged +
fingertips556a trio INF) and decoded
&SUBSYS_SEC07150 lines == 20, runs scripts/validate.py via
subprocess and asserts the `PASS  drivers-present` + `110 INFs`
tokens (rc 1 allowed only for iso-present FAIL).

Seed (--seed-only): tmp copy of one SEC INF flipped
SEC07150->SEC07151; the original count assert must FAIL (rc 1,
expected). Normal mode runs the same flip as an internal sub-check
(flipped count drops to 0) and PASSes overall. Own scratch under
tmp/phase-verifydrv/ is removed on exit.
"""
import pathlib
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DEST = ROOT / "vendor" / "drivers"
SCRATCH = ROOT / "tmp" / "phase-verifydrv" / "test-verifydrv"
SEED_INF = "Extensions/Bluetooth/qcbtfmuart_ext7150.inf"
# ponytail: on-disk counts (110 = 109 staged + fingertip trio INF)
EXPECTED_INF_COUNT = 110
EXPECTED_SEC_LINES = 20


def decode_inf(raw):
    if raw[:2] in (b"\xff\xfe", b"\xfe\xff"):
        return raw.decode("utf-16"), raw[:2]
    return raw.decode("utf-8", "surrogateescape"), b""


def encode_inf(text, bom):
    if bom == b"\xff\xfe":
        return bom + text.encode("utf-16-le")
    if bom == b"\xfe\xff":
        return bom + text.encode("utf-16-be")
    return text.encode("utf-8", "surrogateescape")


def sec_lines_of(path):
    text, _ = decode_inf(pathlib.Path(path).read_bytes())
    return sum(1 for ln in text.splitlines() if "&SUBSYS_SEC07150" in ln)


def check_counts():
    assert DEST.is_dir(), f"vendor/drivers missing: {DEST}"
    infs = [p for p in DEST.rglob("*") if p.is_file() and p.suffix.lower() == ".inf"]
    assert len(infs) == EXPECTED_INF_COUNT, f"INF count {len(infs)} != {EXPECTED_INF_COUNT}"
    lower = len(list(DEST.rglob("*.inf")))
    assert lower == EXPECTED_INF_COUNT, f"lowercase *.inf count {lower} != {EXPECTED_INF_COUNT}"
    total = sum(sec_lines_of(p) for p in infs)
    assert total == EXPECTED_SEC_LINES, f"SEC07150 lines {total} != {EXPECTED_SEC_LINES}"
    return len(infs), total


def check_validate():
    proc = subprocess.run([sys.executable, str(ROOT / "scripts" / "validate.py")],
                          cwd=ROOT, capture_output=True, text=True)
    out = proc.stdout + proc.stderr
    print(out.rstrip())
    assert "PASS  drivers-present" in out, "validate.py drivers-present PASS token missing"
    assert "FAIL  drivers-present" not in out, "validate.py drivers-present FAIL present"
    assert f"{EXPECTED_INF_COUNT} INFs" in out, "validate.py INF count token mismatch"
    assert "FAIL  iso-present" in out, "validate.py iso-present FAIL token missing"
    if proc.returncode == 1:
        assert "FAILURES: iso-present" in out, f"expected FAILURES: iso-present only, got:\n{out}"
    else:
        assert proc.returncode == 0, f"validate.py rc={proc.returncode}"
    return proc.returncode


def make_seed_copy():
    text, bom = decode_inf((DEST / SEED_INF).read_bytes())
    flipped = text.replace("SEC07150", "SEC07151")
    assert flipped != text, "seed flip changed nothing (no SEC07150 in seed INF)"
    if SCRATCH.exists():
        shutil.rmtree(SCRATCH)
    SCRATCH.mkdir(parents=True)
    dst = SCRATCH / pathlib.Path(SEED_INF).name
    dst.write_bytes(encode_inf(flipped, bom))
    return dst


def cleanup():
    if SCRATCH.exists():
        shutil.rmtree(SCRATCH)


def seed_only():
    try:
        dst = make_seed_copy()
        got = sec_lines_of(dst)
        print(f"seed copy: {SEED_INF} flipped SEC07150->SEC07151, &SUBSYS_SEC07150 lines={got}")
        assert got == 1, f"SEC count {got} != 1 after seed flip"
        print("SEED-ONLY RESULT: PASS (unexpected)")
        return 0
    except AssertionError as e:
        print(f"SEED-ONLY RESULT: FAIL (expected: {e})")
        return 1
    finally:
        cleanup()


def main():
    if "--seed-only" in sys.argv[1:]:
        return seed_only()
    try:
        n_inf, n_sec = check_counts()
        print(f"vendor/drivers: {n_inf} INFs, {n_sec} &SUBSYS_SEC07150 lines")
        rc = check_validate()
        print(f"validate.py rc={rc} (1 expected: iso-present only)")
        dst = make_seed_copy()
        assert sec_lines_of(dst) == 0, "seed flip did not drop SEC count to 0"
        print(f"seed sub-check ok: flipped copy of {SEED_INF} has 0 SEC07150 lines")
        print("RESULT: PASS")
        return 0
    finally:
        cleanup()


if __name__ == "__main__":
    sys.exit(main())
