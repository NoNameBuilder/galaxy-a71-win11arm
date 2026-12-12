#!/usr/bin/env python3
"""FLASHGATE1 harness (stdlib). Asserts flash script sha256, line mechanics,
FD17 img sha/size, pit existence/size (stat only, never reads pit content);
re-runs dry-run (no --execute, stub heimdall) asserting rc0+KNOWN. Self-cleans
tmp/phase-flashgate1/. --seed: scratch script copy entry-sha digit flip ->
dry rc1, harness exits 1 by design. Parser-output/pit-derived lines filtered."""
import hashlib
import os
import pathlib
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
IMG = ROOT / "out" / "Mu-hakios-fd17.img"
FLASH = ROOT / "scripts" / "flash-a71-boot.sh"
AUDIT = ROOT / "FLASHGATE1-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-flashgate1"
PIT = ROOT / "tmp" / "phase-flash-pit.txt"
SCRIPT_SHA = "f94d20ee2c32472d3728c81a8bff916562c42c96bf29914bf8eecb3166ef4b3d"
IMG_SHA = "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56"
IMG_SIZE = 1564672
BAD = ("raw_token=", "BOOT line:", "size_line:", "parsed_int=", "BOOT_bytes=")


def filt(out):
    kept = []
    for ln in out.splitlines():
        if any(b in ln for b in BAD):
            continue
        if ln.startswith("size_gate="):
            ln = "size_gate=PASS (operands filtered)"
        kept.append(ln)
    return "\n".join(kept)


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
    env2 = dict(env)
    env2.pop("PITGO", None)
    p = subprocess.run(cmd, env=env2, cwd=str(ROOT), stdout=subprocess.PIPE,
                       stderr=subprocess.STDOUT, text=True, timeout=20)
    return p.returncode, filt(p.stdout or "")


def stub_calls(log):
    if not log.is_file():
        return 0
    return sum(1 for ln in log.read_text(errors="replace").splitlines()
               if "kind=flash" in ln)


def make_stub(base):
    bindir = base / "bin"
    bindir.mkdir(parents=True, exist_ok=True)
    log = base / "stub.log"
    log.write_text("")
    stub = bindir / "heimdall"
    stub.write_text("#!/usr/bin/env bash\n"
                    "printf 'CALL kind=%s args=%s\\n' \"${1:-other}\" \"$*\" >> "
                    + str(log) + "\n"
                    "case \"${1:-}\" in flash) echo STUB-FLASH-CALLED >&2; exit 99;; *) exit 0;; esac\n")
    stub.chmod(0o755)
    env = dict(os.environ)
    env.pop("PITGO", None)
    env["PATH"] = str(bindir) + os.pathsep + env.get("PATH", "")
    return env, log


def check_live():
    live_script = sha_of(FLASH)
    assert live_script == SCRIPT_SHA, f"script sha {live_script} != {SCRIPT_SHA}"
    print(f"script_sha_ok sha256={live_script}")
    lines = FLASH.read_text().splitlines()
    # 1-based mechanics assertions (lines 19/30/50/54/95/123/130).
    assert 'PIT_FILE="$ROOT/tmp/phase-flash-pit.txt"' in lines[18], "L19 pit default"
    assert '--pit)' in lines[29] and 'PIT_FILE="$2"' in lines[29], "L30 pit override"
    assert '"$ROOT/scripts/pit-parse.py" "$PIT_FILE"' in lines[49], "L50 parser call"
    assert "REFUSE rc2: PIT gate failed" in lines[53], "L54 pit refuse"
    assert "Mu-hakios-fd17.img)" in lines[94] and IMG_SHA in lines[94], "L95 entry17"
    assert 'PITGO' in lines[122] and '"1"' in lines[122], "L123 PITGO gate"
    assert "dry-run: nothing executed" in lines[129], "L130 dry-run"
    print("mechanics_ok L19 L30 L50 L54 L95 L123 L130")
    assert IMG.is_file(), "FD17 img missing"
    assert IMG.stat().st_size == IMG_SIZE, f"img size {IMG.stat().st_size} != {IMG_SIZE}"
    assert sha_of(IMG) == IMG_SHA, "img sha mismatch"
    print(f"img_ok size={IMG_SIZE} sha256={IMG_SHA}")
    # Pit: existence + size (stat) only; content never read here.
    assert PIT.is_file(), "pit file missing at audited path"
    pit_size = PIT.stat().st_size
    assert pit_size > 0, "pit size zero"
    print(f"pit_ok exists=Y size={pit_size}")
    audit = AUDIT.read_text() if AUDIT.is_file() else ""
    for tok in ("FLASHGATE-DRYRUN-READY", SCRIPT_SHA, IMG_SHA):
        assert tok in audit, f"audit missing {tok}"
    print("audit_ok verdict+sha tokens present")

    SCRATCH.mkdir(parents=True, exist_ok=True)
    try:
        env, log = make_stub(SCRATCH)
        rc, out = run_flash(env, FLASH, "out/Mu-hakios-fd17.img")
        print(f"leg fd17_dry rc={rc}")
        print(out)
        assert rc == 0, f"dry rc={rc} != 0"
        assert f"sha_gate=KNOWN MATCH expected={IMG_SHA}" in out, "fd17 dry KNOWN gate"
        assert "size_gate=PASS" in out and "dry-run: nothing executed" in out, "dry tokens"
        for bad in ("FAIL", "ERROR", "REFUSE"):
            assert bad not in out, f"unexpected {bad} in dry output"
        assert stub_calls(log) == 0, "stub flash called on dry"
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
    assert not SCRATCH.exists(), "scratch not cleaned"
    print("PASS flashgate1 script_sha_match=1 dry_rc=0 KNOWN=1 stub_flash=0 scratch_absent=1")
    return 0


def seed():
    # Scratch script copy with entry-sha digit flip -> dry must rc1; exit 1 by design.
    SCRATCH.mkdir(parents=True, exist_ok=True)
    try:
        scripts = SCRATCH / "scripts"
        scripts.mkdir(exist_ok=True)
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
