#!/usr/bin/env python3
"""VendorPop harness (stdlib only): vendor/drivers population checks.

Asserts: INF count == 110, &SUBSYS_SEC07150 lines == 20 (per-INF shape
for the 12 SEC INFs + PGCM-only qcpil7150.inf), the 13 expected patched
INF paths exist, and scripts/validate.py prints the drivers-present
PASS token (validate rc is 1 while iso-present FAILs on unset
WIN11ARM_ISO, so token lines are asserted, not rc).

Seed (--seed-only): flips SEC07150 -> SEC07151 in a tmp copy of one
SEC INF; the SEC-count assert must then FAIL (exit 1, expected).
Normal mode runs the same flip as an internal sub-check (flipped
count must drop) and still PASSes overall. Own scratch under
tmp/phase-vendorpop/ is removed on exit.
"""
import pathlib
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DEST = ROOT / "vendor" / "drivers"
SCRATCH = ROOT / "tmp" / "phase-vendorpop" / "test-vendorpop"

# ponytail: live counts at SHAFIX25: 110 INFs; SEC 20 = 17 original
# + audio 2 (qcacsp/qcaudminiport_Extension) + mcfg 1 (landed live).
EXPECTED_INF_COUNT = 110
EXPECTED_SEC_LINES = 20
EXPECTED_SEC_PER_INF = {
    "Drivers/Bluetooth/BTFMUART/qcbtfmuart7150.inf": 1,
    "Drivers/Graphics/DXKM/qcdx7150.inf": 1,
    "Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf": 2,
    "Drivers/WLAN/qcwlan7150.inf": 2,
    "Extensions/Audio/ACDB/qcacsp7150.inf": 1,
    "Extensions/Audio/AudMiniport/qcaudminiport_Extension7150.inf": 1,
    "Extensions/Bluetooth/qcbtfmuart_ext7150.inf": 1,
    "Extensions/HexagonLoader/qcpilEXT7150.inf": 1,
    "Extensions/Subsystems/Audio/qcsubsys_ext_adsp7150.inf": 3,
    "Extensions/Subsystems/Compute/qcsubsys_ext_cdsp7150.inf": 3,
    "Extensions/Subsystems/Modem/qcsubsys_ext_mpss7150.inf": 3,
    "Extensions/Subsystems/ModemConfig/mcfg_subsys_ext7150.inf": 1,
}
# 13 patched INFs (PILEXT dry-run: a71 4 + amss 1 + pil-pgm 2 + pil-ext 3,
# + audio 2 + mcfg 1 landed live)
# qcpil7150.inf is patched (PGCM resize) but carries 0 SEC lines.
EXPECTED_PATCHED = sorted(list(EXPECTED_SEC_PER_INF) + [
    "Drivers/SOC/HexagonLoader/qcpil7150.inf"])
SEED_INF = "Extensions/Bluetooth/qcbtfmuart_ext7150.inf"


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


def scan_infs(tree):
    return sorted(
        (p for p in tree.rglob("*") if p.is_file() and p.suffix.lower() == ".inf"),
        key=lambda p: p.relative_to(tree).as_posix())


def sec_lines_of(path):
    text, _ = decode_inf(path.read_bytes())
    return sum(1 for ln in text.splitlines() if "&SUBSYS_SEC07150" in ln)


def check_tree(dest):
    assert dest.is_dir(), f"vendor/drivers missing: {dest}"
    infs = scan_infs(dest)
    assert len(infs) == EXPECTED_INF_COUNT, \
        f"INF count {len(infs)} != {EXPECTED_INF_COUNT}"
    lower = len(list(dest.rglob("*.inf")))
    assert lower == EXPECTED_INF_COUNT, \
        f"lowercase *.inf count {lower} != {EXPECTED_INF_COUNT} (validate glob)"
    per_inf = {}
    total = 0
    for rel, want in EXPECTED_SEC_PER_INF.items():
        got = sec_lines_of(dest / rel)
        per_inf[rel] = got
        assert got == want, f"SEC lines {got} != {want} in {rel}"
        total += got
        assert "&SUBSYS_SEC07151" not in decode_inf((dest / rel).read_bytes())[0], \
            f"unexpected SEC07151 token in {rel}"
    assert total == EXPECTED_SEC_LINES, \
        f"SEC07150 lines {total} != {EXPECTED_SEC_LINES}"
    for rel in EXPECTED_PATCHED:
        assert (dest / rel).is_file(), f"expected patched INF missing: {rel}"
    qcpil = decode_inf((dest / "Drivers/SOC/HexagonLoader/qcpil7150.inf").read_bytes())[0]
    assert sec_lines_of(dest / "Drivers/SOC/HexagonLoader/qcpil7150.inf") == 0
    assert "0x8D000000" in qcpil and "0x8C00000" in qcpil, "PGCM winner tokens missing"
    return len(infs), total


def check_validate():
    proc = subprocess.run([sys.executable, str(ROOT / "scripts" / "validate.py")],
                          cwd=ROOT, capture_output=True, text=True)
    out = proc.stdout + proc.stderr
    print(out.rstrip())
    assert "PASS  drivers-present" in out, \
        "validate.py drivers-present PASS token missing"
    assert "FAIL  drivers-present" not in out, "validate.py drivers-present FAIL present"
    assert f"{EXPECTED_INF_COUNT} INFs" in out, "validate.py INF count token mismatch"
    # rc is expected 1 solely from iso-present (WIN11ARM_ISO unset); assert
    # token lines, not rc. If rc==1 the failures line must name only iso.
    if proc.returncode == 1:
        assert "FAILURES: iso-present" in out, \
            f"expected FAILURES: iso-present only, got rc=1 output:\n{out}"
    else:
        assert proc.returncode == 0, f"validate.py rc={proc.returncode}"
    return proc.returncode


def make_seed_copy():
    src = DEST / SEED_INF
    text, bom = decode_inf(src.read_bytes())
    flipped = text.replace("SEC07150", "SEC07151")
    assert flipped != text, "seed flip changed nothing (no SEC07150 in seed INF)"
    seed_dir = SCRATCH / "seed"
    if seed_dir.exists():
        shutil.rmtree(seed_dir)
    seed_dir.mkdir(parents=True)
    dst = seed_dir / pathlib.Path(SEED_INF).name
    dst.write_bytes(encode_inf(flipped, bom))
    return dst


def seed_only():
    try:
        dst = make_seed_copy()
        got = sec_lines_of(dst)
        print(f"seed copy: {SEED_INF} flipped SEC07150->SEC07151, "
              f"&SUBSYS_SEC07150 lines={got}")
        # Deliberate assert: flipped copy must still satisfy the original
        # count of 1. It cannot, so this FAILs (expected) proving the check.
        assert got == 1, f"SEC count {got} != 1 after seed flip"
        print("SEED-ONLY RESULT: PASS (unexpected)")
        return 0
    except AssertionError as e:
        print(f"SEED-ONLY RESULT: FAIL (expected: {e})")
        return 1
    finally:
        if SCRATCH.exists():
            shutil.rmtree(SCRATCH)
        try:
            SCRATCH.parent.rmdir()
        except OSError:
            pass


def main():
    if "--seed-only" in sys.argv[1:]:
        return seed_only()
    try:
        n_inf, n_sec = check_tree(DEST)
        print(f"vendor/drivers: {n_inf} INFs, {n_sec} &SUBSYS_SEC07150 lines, "
              f"{len(EXPECTED_PATCHED)} expected patched INFs present")
        rc = check_validate()
        print(f"validate.py rc={rc} (1 expected: iso-present only)")
        # Internal seed sub-check: flipped tmp copy must lose its SEC line.
        dst = make_seed_copy()
        assert sec_lines_of(dst) == 0, "seed flip did not drop SEC count to 0"
        print(f"seed sub-check ok: flipped copy of {SEED_INF} has 0 SEC07150 lines")
        print("RESULT: PASS")
        return 0
    finally:
        if SCRATCH.exists():
            shutil.rmtree(SCRATCH)
        # ponytail: tmp/phase-vendorpop parent kept for lane logs/manifest;
        # lane cleanup removes it wholesale at end.
        try:
            SCRATCH.parent.rmdir()
        except OSError:
            pass


if __name__ == "__main__":
    sys.exit(main())
