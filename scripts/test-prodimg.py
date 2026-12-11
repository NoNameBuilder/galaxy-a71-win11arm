#!/usr/bin/env python3
"""Harness for PRODIMG restore lane. Stdlib only.

Asserts restored production-image scripts exist, compile, carry expected
tokens, and match embedded sha256 (git HEAD blobs, see PRODIMG-AUDIT.md).
Smoke-runs make-gpt.py into tmp scratch and validates GPT signature.
Usage: test-prodimg.py [--seed-only]
--seed-only: flip one byte in a tmp copy of wim-stage.py; PASS when the
embedded-sha check detects the flip (inner FAIL expected).
Scratch: tmp/phase-prodimg/test-prodimg/ (recreated on demand).
"""
import hashlib
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-prodimg" / "test-prodimg"
SEED_ONLY = "--seed-only" in sys.argv[1:]

EXPECTED = {
    "scripts/wim-stage.py": (
        "1d4825c7c6347450959b9ccfbbcdfcd20c23efb70012b1b7aa51d2bd23a83042",
        ["wimlib-imagex", "DriverStore", "FileRepository", "cmd_apply",
         "cmd_inject", "cmd_update", "--out-wim"]),
    "scripts/stage-drivers.py": (
        "5eddbd192f2779af28d8a199ac0136557c2dc3c82079bc687fd57b6438c26568",
        ["EXPECTED_COMMIT", "3a2f39bc612f648c1e12c6dfa38821229b0e95c7",
         "driver-manifest.json", "moorea-a71-subsys.patch", "--verify"]),
    "scripts/make-gpt.py": (
        "850f801515e7f407f50ba236b7e5037df3dada76dca438a690d3bfd03e2f14ec",
        ["C12A7328-F81F-11D2-BA4B-00A0C93EC93B",
         "EBD0A0A2-B9E5-4433-87C0-68B6B6B644A7", "EFI PART",
         "--size-mib", "--esp-mib"]),
    "scripts/test-wim-stage.py": (
        "f8478cf0311af51304838a60a360873382512d829172aeb467f34ea4a4a6fa0a",
        ["WSTAGE", "phase-wimstage", "--seed-only",
         "seed-hash-assert-fails-as-expected"]),
    "scripts/test-production-image.py": (
        "93be83187c354b3d158100e6f55017cb22883f8adf5336fbbdbc2c087a60e7d2",
        ["phase-prodimg", "make-production-image.py",
         "SILICIUM_UEFI-windows3.fd", "fakedev.inf", "build-good"]),
}
AUDIT_TOKENS = [
    "1d4825c7c6347450959b9ccfbbcdfcd20c23efb70012b1b7aa51d2bd23a83042",
    "5eddbd192f2779af28d8a199ac0136557c2dc3c82079bc687fd57b6438c26568",
    "850f801515e7f407f50ba236b7e5037df3dada76dca438a690d3bfd03e2f14ec",
    "ntfs-3g", "483dc51", "skip-worktree",
    "83eb8a8eeb602b85e55a66f8b2e36f99534103f6aa11ff2776ac2f445a3b929c",
    "998dc226e56d7404e3309f12d06295427d88d0507b03fd4a531ef252853d1745",
    "34bc06957806650fa2349156227eb70e60164f104dd71533087932315c74862d",
]

fails = []


def check(name, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {detail}".rstrip())
    if not ok:
        fails.append(name)


def verify_bytes(data, want_sha, tokens):
    bad = []
    if hashlib.sha256(data).hexdigest() != want_sha:
        bad.append("sha256-mismatch")
    try:
        text = data.decode("utf-8")
        compile(text, "<restored>", "exec")
    except Exception as e:
        bad.append(f"compile:{e}")
        text = ""
    for t in tokens:
        if t not in text:
            bad.append(f"token-missing:{t}")
    return bad


def seed_only():
    SCRATCH.mkdir(parents=True, exist_ok=True)
    src = ROOT / "scripts/wim-stage.py"
    want_sha, tokens = EXPECTED["scripts/wim-stage.py"]
    data = bytearray(src.read_bytes())
    i = data.find(b"DriverStore")
    assert i >= 0
    data[i] ^= 0x01  # flip one bit in a token inside the tmp copy
    bad = verify_bytes(bytes(data), want_sha, tokens)
    check("seed-token-flip-detected", len(bad) > 0, f"bad={bad}")
    check("seed-original-untouched",
          hashlib.sha256(src.read_bytes()).hexdigest() == want_sha)
    print("ALL PASS" if not fails else f"FAILURES: {fails}")
    return 1 if fails else 0


def main():
    if SEED_ONLY:
        return seed_only()
    for rel, (want_sha, tokens) in EXPECTED.items():
        p = ROOT / rel
        check(f"exists-{rel}", p.is_file())
        if not p.is_file():
            continue
        data = p.read_bytes()
        got = hashlib.sha256(data).hexdigest()
        check(f"sha256-{rel}", got == want_sha, got)
        bad = verify_bytes(data, want_sha, tokens)
        check(f"compile+tokens-{rel}", not bad, f"bad={bad}" if bad else f"{len(tokens)} tokens")
    # Smoke: make-gpt builds a 64 MiB GPT image in scratch, signature check.
    SCRATCH.mkdir(parents=True, exist_ok=True)
    img = SCRATCH / "smoke-gpt.img"
    r = subprocess.run([sys.executable, str(ROOT / "scripts/make-gpt.py"),
                        str(img), "--size-mib", "64", "--esp-mib", "16"],
                       capture_output=True, text=True)
    ok = r.returncode == 0 and img.is_file() and img.stat().st_size == 64 * 1024 * 1024
    sig = b""
    if ok:
        with open(img, "rb") as f:
            f.seek(512)
            sig = f.read(8)
    check("smoke-make-gpt", ok and sig == b"EFI PART", f"rc={r.returncode} sig={sig!r}")
    img.unlink(missing_ok=True)
    for rel in ("scripts/wim-stage.py", "scripts/stage-drivers.py"):
        r = subprocess.run([sys.executable, str(ROOT / rel), "--help"],
                           capture_output=True, text=True)
        check(f"help-{rel}", r.returncode == 0, f"rc={r.returncode}")
    audit = ROOT / "PRODIMG-AUDIT.md"
    check("exists-PRODIMG-AUDIT.md", audit.is_file())
    if audit.is_file():
        text = audit.read_text(encoding="utf-8", errors="replace")
        missing = [t for t in AUDIT_TOKENS if t not in text]
        check("audit-provenance-tokens", not missing, f"missing={missing}")
    print("ALL PASS" if not fails else f"FAILURES: {fails}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
