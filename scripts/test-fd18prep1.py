#!/usr/bin/env python3
"""FD18PREP1 harness (stdlib). Live-asserts FD18 img sha/size, 18-entry table
(entry18 present once, entry17 intact, script sha == FD18BUILD1 G12 after-sha,
minus-entry18 reconstructs FLASHGATE1 f94d token), dry-runs FD18 rc0 KNOWN
(existing PIT, stub heimdall, no --execute), flipped rc1, oversize rc1, FD17
regression rc0. Self-cleans tmp/phase-fd18prep1/. --seed: scratch script-copy
entry18-sha digit flip -> dry rc1, harness exits 1 by design. PIT parse lines
filtered from output."""
import hashlib
import os
import pathlib
import re
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
IMG = ROOT / "out" / "Mu-hakios-fd18.img"
IMG17 = ROOT / "out" / "Mu-hakios-fd17.img"
FLASH = ROOT / "scripts" / "flash-a71-boot.sh"
AUDIT = ROOT / "FD18PREP1-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-fd18prep1"
PIT = ROOT / "tmp" / "phase-flash-pit.txt"
IMG_SHA = "981321046441cc57396c9d7c8743e624c9aba139efef1b8a871b74a6b46e4a41"
IMG_SIZE = 1564672
IMG17_SHA = "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56"
SCRIPT_SHA_LIVE = "8e6a5595dc05259012c43935556a3070d67f08ac9800846de77c1c1ef1434a8a"
FLASHGATE_SHA = "f94d20ee2c32472d3728c81a8bff916562c42c96bf29914bf8eecb3166ef4b3d"
ADDED_LINE = 'Mu-hakios-fd18.img)        EXPECTED="981321046441cc57396c9d7c8743e624c9aba139efef1b8a871b74a6b46e4a41" ;;'
LINE17 = 'Mu-hakios-fd17.img)        EXPECTED="f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56" ;;'
BAD = ("raw_token=", "BOOT line:", "BOOT size_line:", "size_line:")


def filt(out):
    return "\n".join(ln for ln in out.splitlines() if not any(b in ln for b in BAD))


def sha_of(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()


def run_flash(env, script, img_arg, pit=None):
    cmd = ["nice", "-n", "10", "bash", str(script), img_arg]
    if pit:
        cmd += ["--pit", str(pit)]
    p = subprocess.run(cmd, env=env, cwd=str(ROOT), stdout=subprocess.PIPE,
                       stderr=subprocess.STDOUT, text=True, timeout=40)
    return p.returncode, filt(p.stdout or "")


def stub_calls(log):
    if not log.is_file():
        return 0
    return sum(1 for ln in log.read_text(errors="replace").splitlines() if "kind=flash" in ln)


def make_stub(base):
    bindir = base / "bin"
    bindir.mkdir(parents=True, exist_ok=True)
    log = base / "stub.log"
    log.write_text("")
    stub = bindir / "heimdall"
    stub.write_text("#!/usr/bin/env bash\n"
                    "printf 'CALL kind=%s args=%s\\n' \"${1:-other}\" \"$*\" >> " + str(log) + "\n"
                    "case \"${1:-}\" in flash) echo STUB-FLASH-CALLED >&2; exit 99;; *) exit 0;; esac\n")
    stub.chmod(0o755)
    env = dict(os.environ)
    env["PATH"] = str(bindir) + os.pathsep + env.get("PATH", "")
    return env, log


def check_live():
    assert IMG.is_file(), "FD18 img missing"
    assert IMG.stat().st_size == IMG_SIZE, f"img size {IMG.stat().st_size} != {IMG_SIZE}"
    live = sha_of(IMG)
    assert live == IMG_SHA, f"img sha {live} != {IMG_SHA}"
    print(f"img_ok size={IMG_SIZE} sha256={live}")
    audit = AUDIT.read_text() if AUDIT.is_file() else ""
    for tok in (IMG_SHA, ADDED_LINE, "FD18PREP-READY", "entries=18", "16/0/255", SCRIPT_SHA_LIVE, FLASHGATE_SHA):
        assert tok in audit, f"audit missing {tok}"
    text = FLASH.read_text()
    pat = re.compile(r'^\s*([A-Za-z0-9_.-]+\.img)\)\s*EXPECTED="([0-9a-f]{64})"\s*;;\s*$', re.M)
    entries = dict(pat.findall(text))
    assert len(entries) == 18, f"entries={len(entries)} != 18"
    assert entries.get("Mu-hakios-fd18.img") == IMG_SHA, "FD18 entry missing/mismatch"
    assert entries.get("Mu-hakios-fd17.img") == IMG17_SHA, "FD17 entry changed"
    assert ADDED_LINE in text and LINE17 in text, "entry line verbatim absent"
    assert text.count("Mu-hakios-fd18.img)") == 1, "entry18 duplicated"
    live_script = sha_of(FLASH)
    assert live_script == SCRIPT_SHA_LIVE, f"script sha {live_script} != {SCRIPT_SHA_LIVE}"
    minus = text.replace("  " + ADDED_LINE + "\n", "", 1)
    assert hashlib.sha256(minus.encode()).hexdigest() == FLASHGATE_SHA, "minus-entry18 != FLASHGATE1 f94d token"
    print("table_ok entries=18 fd18_sha_token=present fd17_intact=1 script_sha=g12_after minus18=f94d")
    assert PIT.is_file(), "existing PIT missing"

    SCRATCH.mkdir(parents=True, exist_ok=True)
    try:
        env, log = make_stub(SCRATCH)
        rc, out = run_flash(env, FLASH, "out/Mu-hakios-fd18.img")
        print(f"leg fd18_dry rc={rc}")
        print(out)
        assert rc == 0 and f"sha_gate=KNOWN MATCH expected={IMG_SHA}" in out, "fd18 dry sha gate"
        assert "size_gate=PASS" in out and "dry-run: nothing executed" in out, "fd18 dry size/dry token"
        assert stub_calls(log) == 0, "stub flash called on fd18 dry"

        flipped = SCRATCH / "Mu-hakios-fd18.img"
        data = bytearray(IMG.read_bytes()); data[0] ^= 0xFF
        flipped.write_bytes(bytes(data))
        rc, out = run_flash(env, FLASH, str(flipped))
        print(f"leg flipped rc={rc}")
        print(out)
        assert rc == 1 and "sha mismatch" in out and stub_calls(log) == 0, "flipped must rc1"

        bigdir = SCRATCH / "oversize"; bigdir.mkdir(exist_ok=True)
        big = bigdir / "Mu-hakios-fd18.img"
        with open(big, "wb") as f:
            f.seek(100 * 1024 * 1024 - 1); f.write(b"\0")
        rc, out = run_flash(env, FLASH, str(big))
        print(f"leg oversize rc={rc}")
        print(out)
        assert rc == 1 and "oversize" in out and stub_calls(log) == 0, "oversize must rc1"

        rc, out = run_flash(env, FLASH, "out/Mu-hakios-fd17.img")
        print(f"leg fd17_regression rc={rc}")
        print(out)
        assert rc == 0 and f"sha_gate=KNOWN MATCH expected={IMG17_SHA}" in out, "fd17 regression"
        assert stub_calls(log) == 0, "stub flash called on fd17 dry"
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
    assert not SCRATCH.exists(), "scratch not cleaned"
    print("PASS fd18prep1 entries=18 dry_rc=0 flipped_rc=1 oversize_rc=1 fd17_rc=0 stub_flash=0 scratch_absent=1")
    return 0


def seed():
    # Scratch script copy with entry18-sha digit flip -> dry must rc1; exit 1 by design.
    SCRATCH.mkdir(parents=True, exist_ok=True)
    try:
        scripts = SCRATCH / "scripts"; scripts.mkdir(exist_ok=True)
        link = scripts / "pit-parse.py"
        if not link.exists():
            link.symlink_to(ROOT / "scripts" / "pit-parse.py")
        env, log = make_stub(SCRATCH)
        flipped_sha = ("0" if IMG_SHA[0] != "0" else "1") + IMG_SHA[1:]
        copy = scripts / "flash-a71-boot.sh"
        copy.write_text(FLASH.read_text().replace(IMG_SHA, flipped_sha))
        assert flipped_sha in copy.read_text() and IMG_SHA not in copy.read_text()
        rc, out = run_flash(env, copy, str(IMG), pit=PIT)
        print(f"seed_dry rc={rc} stub_flash={stub_calls(log)}")
        print(out)
        assert rc == 1 and "sha mismatch" in out, "seed dry must rc1 sha mismatch"
        assert stub_calls(log) == 0, "seed stub flash called"
        print("SEED dry_rc=1 as expected (harness seed exits 1 by design)")
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
    assert not SCRATCH.exists(), "seed scratch not cleaned"
    print("seed scratch removed; production script/img untouched")
    return 1


def main():
    if "--seed" in sys.argv:
        return seed()
    return check_live()


if __name__ == "__main__":
    sys.exit(main())
