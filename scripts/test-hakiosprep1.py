#!/usr/bin/env python3
"""HAKIOSPREP1 harness (stdlib). Live: img sha/size/embedded FD, shell vs
flash-plan table agreement (orig entry, 16), stub dry-run rc0 stub_flash=0
plus flipped rc1 / oversize rc1 / junk-PIT rc2 legs. Self-cleans scratch.
--seed: flipped-byte scratch copy of Mu-hakios-orig.img must FAIL rc1.
Never --execute, never real heimdall (stub first in PATH)."""
import hashlib
import importlib.util
import os
import pathlib
import re
import shutil
import struct
import subprocess
import sys
import zlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
IMG = ROOT / "out" / "Mu-hakios-orig.img"
AUDIT = ROOT / "HAKIOSPREP1-AUDIT.md"
FLASH = ROOT / "scripts" / "flash-a71-boot.sh"
PLAN = ROOT / "scripts" / "flash-plan.py"
SCRATCH = ROOT / "tmp" / "phase-hakiosprep1"
IMG_SHA = "82aad9fb61a666f9bed2690724eaacd032bdd5ae4c9c18706e9c2db8dfb07188"
IMG_SIZE = 1488896
FD_SHA = "b908c66581218b2f500acc383b9b5a4d24cb557e60a9db745a8bd97f1ceec721"
DTB_SHA = "451e5946f841fab9ad8b65b16e328e03560c64001c4d5600bcac3d016a023c14"
ADDED_LINE = 'Mu-hakios-orig.img)        EXPECTED="82aad9fb61a666f9bed2690724eaacd032bdd5ae4c9c18706e9c2db8dfb07188" ;;'
PIT_TEXT = ("Heimdall v2.2.2\nPIT information:\n----------------------------------------\n"
            "Entry count: 1\n----------------------------------------\nEntry #0\n"
            "Binary Type: 0 (AP)\nDevice Type: 2 (STORAGE)\nIdentifier: 0\n"
            "Attributes: 5 (RWX)\nUpdate Attributes: 1 (FOTAUpdate)\n"
            "Name: BOOT\nBlock Size: 512\nBlock Count: 16384\n")


def sha_bytes(b):
    return hashlib.sha256(b).hexdigest()


def check_img(path):
    data = path.read_bytes()
    assert len(data) == IMG_SIZE, f"img size {len(data)} != {IMG_SIZE}"
    assert sha_bytes(data) == IMG_SHA, f"img sha {sha_bytes(data)} != {IMG_SHA}"
    assert data[:8] == b"ANDROID!", "bad magic"
    ks, _ka, _rs, _ra, _ss, _sa, _ta, ps, hv = struct.unpack_from("<9I", data, 8)
    assert hv == 1 and ps == 2048 and ks == 1483259, f"header v{hv} page={ps} ksize={ks}"
    d = zlib.decompressobj(31)
    plain = d.decompress(data[ps:ps + ks])
    assert len(plain) == 464 + 3145728, f"plain {len(plain)}"
    assert sha_bytes(plain[:464]) == "3346506092b16984854fcb17d74b91ce76384a5507597e07ae0cef2803ce4bfd", "shim sha"
    assert sha_bytes(plain[464:]) == FD_SHA, "embedded FD sha"
    assert sha_bytes(d.unused_data) == DTB_SHA, "DTB tail sha"


def tables():
    pat = re.compile(r'^\s*([A-Za-z0-9_.-]+\.img)\)\s*EXPECTED="([0-9a-f]{64})"\s*;;\s*$', re.M)
    shell = dict(pat.findall(FLASH.read_text()))
    spec = importlib.util.spec_from_file_location("flash_plan_hakiosprep1", PLAN)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    plan = mod.parse_table()
    return shell, plan


def run_flash(env, img_arg, pit):
    cmd = ["bash", str(FLASH), img_arg, "--pit", str(pit)]
    if shutil.which("nice"):
        cmd = ["nice", "-n", "10"] + cmd
    p = subprocess.run(cmd, env=env, cwd=str(ROOT), stdout=subprocess.PIPE,
                       stderr=subprocess.STDOUT, text=True, timeout=55)
    return p.returncode, p.stdout or ""


def stub_flash_calls(log):
    if not log.is_file():
        return 0
    return sum(1 for ln in log.read_text(errors="replace").splitlines() if "kind=flash" in ln)


def check_live():
    check_img(IMG)
    for tok in (IMG_SHA, ADDED_LINE, "HAKIOSPREP1-PASS", "pit-parse.py", "flash-plan.py"):
        assert tok in AUDIT.read_text(), f"audit missing {tok}"
    shell, plan = tables()
    assert shell == plan, f"table mismatch shell={len(shell)} plan={len(plan)}"
    assert len(shell) == 16 and shell.get("Mu-hakios-orig.img") == IMG_SHA, f"count/entry {len(shell)} {shell.get('Mu-hakios-orig.img')}"
    assert ADDED_LINE in FLASH.read_text(), "added line verbatim absent in flash script"

    SCRATCH.mkdir(parents=True, exist_ok=True)
    try:
        bindir = SCRATCH / "bin"
        bindir.mkdir(exist_ok=True)
        log = SCRATCH / "stub.log"
        log.write_text("")
        stub = bindir / "heimdall"
        stub.write_text("#!/usr/bin/env bash\n"
                        "printf 'CALL kind=%s args=%s\\n' \"${1:-other}\" \"$*\" >> " + str(log) + "\n"
                        "case \"${1:-}\" in flash) echo STUB-FLASH-CALLED >&2; exit 99;; *) exit 0;; esac\n")
        stub.chmod(0o755)
        pit = SCRATCH / "pit.txt"
        pit.write_text(PIT_TEXT)
        env = dict(os.environ)
        env["PATH"] = str(bindir) + os.pathsep + env.get("PATH", "")

        rc, out = run_flash(env, "out/Mu-hakios-orig.img", pit)
        print(f"leg orig rc={rc} known={'KNOWN MATCH' in out} dry={'dry-run: nothing executed' in out} stub_flash={stub_flash_calls(log)}")
        print(out.rstrip())
        assert rc == 0 and "KNOWN MATCH" in out and "heimdall flash --BOOT out/Mu-hakios-orig.img" in out
        assert "dry-run: nothing executed" in out and stub_flash_calls(log) == 0

        flipped = SCRATCH / "Mu-hakios-orig-flipped.img"
        data = bytearray(IMG.read_bytes()); data[0] ^= 0xFF
        flipped.write_bytes(bytes(data))
        rc, out = run_flash(env, str(flipped), pit)
        print(f"leg flipped rc={rc} token={'unknown sha' in out}")
        assert rc == 1 and "unknown sha" in out and stub_flash_calls(log) == 0

        big = SCRATCH / "Mu-hakios-orig.img"
        with open(big, "wb") as f:
            f.seek(100 * 1024 * 1024 - 1); f.write(b"\0")
        rc, out = run_flash(env, str(big), pit)
        print(f"leg oversize rc={rc} token={'oversize' in out}")
        assert rc == 1 and "oversize" in out and stub_flash_calls(log) == 0

        junk = SCRATCH / "junk-pit.txt"
        junk.write_text("ERROR: Protocol initialisation failed!\n" + "." * 300)
        rc, out = run_flash(env, "out/Mu-hakios-orig.img", junk)
        print(f"leg junkpit rc={rc} token={'BOOT-SIZE-NOT-FOUND' in out}")
        assert rc == 2 and "BOOT-SIZE-NOT-FOUND" in out and stub_flash_calls(log) == 0
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
    assert not SCRATCH.exists(), "scratch not cleaned"
    print(f"PASS hakiosprep1 img={IMG_SIZE} sha={IMG_SHA} entries=16 stub_flash=0 scratch_absent=1")
    return 0


def main():
    if "--seed" in sys.argv:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed = SCRATCH / "Mu-hakios-orig.img"
        data = bytearray(IMG.read_bytes()); data[4096] ^= 0xFF
        seed.write_bytes(bytes(data))
        try:
            check_img(seed)
        except AssertionError as e:
            print(f"SEED FAIL (expected): {e}")
            shutil.rmtree(SCRATCH, ignore_errors=True)
            print("seed removed; production img untouched")
            return 1
        shutil.rmtree(SCRATCH, ignore_errors=True)
        print("SEED UNEXPECTED PASS")
        return 1
    return check_live()


if __name__ == "__main__":
    sys.exit(main())
