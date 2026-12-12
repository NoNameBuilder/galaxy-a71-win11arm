#!/usr/bin/env python3
"""FD17PREP1 harness (stdlib). Recomputes FD17 img sha/size, asserts 17-entry
table + FD17 sha token, dry-runs FD17 rc0 KNOWN (existing PIT, stub heimdall,
no --execute), flipped rc1, oversize rc1, orig regression rc0. Self-cleans
scratch tmp/phase-fd17prep1/. --seed: scratch script-copy entry-sha digit flip
-> dry rc1, harness exits 1 by design. PIT parse lines filtered from output."""
import hashlib
import os
import pathlib
import re
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
IMG = ROOT / "out" / "Mu-hakios-fd17.img"
ORIG = ROOT / "out" / "Mu-hakios-orig.img"
FLASH = ROOT / "scripts" / "flash-a71-boot.sh"
AUDIT = ROOT / "FD17PREP1-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-fd17prep1"
PIT = ROOT / "tmp" / "phase-flash-pit.txt"
IMG_SHA = "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56"
IMG_SIZE = 1564672
ORIG_SHA = "82aad9fb61a666f9bed2690724eaacd032bdd5ae4c9c18706e9c2db8dfb07188"
ADDED_LINE = 'Mu-hakios-fd17.img)        EXPECTED="f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56" ;;'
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
    assert IMG.is_file(), "FD17 img missing"
    assert IMG.stat().st_size == IMG_SIZE, f"img size {IMG.stat().st_size} != {IMG_SIZE}"
    live = sha_of(IMG)
    assert live == IMG_SHA, f"img sha {live} != {IMG_SHA}"
    print(f"img_ok size={IMG_SIZE} sha256={live}")
    audit = AUDIT.read_text() if AUDIT.is_file() else ""
    for tok in (IMG_SHA, ADDED_LINE, "FD17PREP-READY", "entries=17"):
        assert tok in audit, f"audit missing {tok}"
    text = FLASH.read_text()
    pat = re.compile(r'^\s*([A-Za-z0-9_.-]+\.img)\)\s*EXPECTED="([0-9a-f]{64})"\s*;;\s*$', re.M)
    entries = dict(pat.findall(text))
    assert len(entries) == 17, f"entries={len(entries)} != 17"
    assert entries.get("Mu-hakios-fd17.img") == IMG_SHA, "FD17 entry missing/mismatch"
    assert ADDED_LINE in text, "added line verbatim absent"
    print("table_ok entries=17 fd17_sha_token=present")
    assert PIT.is_file(), "existing PIT missing"

    SCRATCH.mkdir(parents=True, exist_ok=True)
    try:
        env, log = make_stub(SCRATCH)
        rc, out = run_flash(env, FLASH, "out/Mu-hakios-fd17.img")
        print(f"leg fd17_dry rc={rc}")
        print(out)
        assert rc == 0 and f"sha_gate=KNOWN MATCH expected={IMG_SHA}" in out, "fd17 dry sha gate"
        assert "size_gate=PASS" in out and "dry-run: nothing executed" in out, "fd17 dry size/dry token"
        assert stub_calls(log) == 0, "stub flash called on fd17 dry"

        flipped = SCRATCH / "Mu-hakios-fd17.img"
        data = bytearray(IMG.read_bytes()); data[0] ^= 0xFF
        flipped.write_bytes(bytes(data))
        rc, out = run_flash(env, FLASH, str(flipped))
        print(f"leg flipped rc={rc}")
        print(out)
        assert rc == 1 and "sha mismatch" in out and stub_calls(log) == 0, "flipped must rc1"

        bigdir = SCRATCH / "oversize"; bigdir.mkdir(exist_ok=True)
        big = bigdir / "Mu-hakios-fd17.img"
        with open(big, "wb") as f:
            f.seek(100 * 1024 * 1024 - 1); f.write(b"\0")
        rc, out = run_flash(env, FLASH, str(big))
        print(f"leg oversize rc={rc}")
        print(out)
        assert rc == 1 and "oversize" in out and stub_calls(log) == 0, "oversize must rc1"

        rc, out = run_flash(env, FLASH, "out/Mu-hakios-orig.img")
        print(f"leg orig_regression rc={rc}")
        print(out)
        assert rc == 0 and f"sha_gate=KNOWN MATCH expected={ORIG_SHA}" in out, "orig regression"
        assert stub_calls(log) == 0, "stub flash called on orig dry"
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
    assert not SCRATCH.exists(), "scratch not cleaned"
    print("PASS fd17prep1 entries=17 dry_rc=0 stub_flash=0 scratch_absent=1")
    return 0


def seed():
    # Scratch script copy with entry-sha digit flip -> dry must rc1; exit 1 by design.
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
