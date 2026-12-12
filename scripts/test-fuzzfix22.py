#!/usr/bin/env python3
"""FUZZFIX22 harness: live spots for fixed pack-bootimg.py in scratch.

Valid pack embedded==FD; oversize refuse; self-overwrite refuse (direct +
hardlink). --seed flips one expected-FD byte -> FAIL rc1 by design.
Harness removes tmp/phase-fuzzfix22 and asserts absent before exit.
"""
import hashlib, os, random, shutil, struct, subprocess, sys, zlib
from pathlib import Path

ROOT = Path("/home/signalss/galaxy-a71-win11arm")
PACKER = ROOT / "scripts/pack-bootimg.py"
SCRATCH = ROOT / "tmp/phase-fuzzfix22"
MU_REAL = Path("/home/signalss/a71/uefi")
NEW_SHA = "a024c9fa1476e9c0047d72d6c3f6793104a37944252caa460a0733c5cdbabe91"
OLD_SHA = "d57095fd35e75989a452451f036aea68aa5b577926cf1091f9fd08020533845a"
SEED = "--seed" in sys.argv
fails = []

def sha_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""): h.update(c)
    return h.hexdigest()

def check(name, cond, detail=""):
    print(f"{name}={'PASS' if cond else 'FAIL'} {detail}", flush=True)
    if not cond: fails.append(name)

def run_pack(argv, cwd=ROOT):
    r = subprocess.run(["nice", "-n", "10", sys.executable, str(PACKER)] + argv,
                       cwd=str(cwd), capture_output=True, text=True, errors="replace", timeout=30)
    return r

def make_tiny_mu(dest, fd_size):
    shim = bytearray((MU_REAL / "BootShim/BootShim.bin").read_bytes())
    struct.pack_into("<QQ", shim, 8, 0x9FC00000, fd_size)
    (dest / "Resources/Configs").mkdir(parents=True, exist_ok=True)
    (dest / "Resources/DTBs").mkdir(parents=True, exist_ok=True)
    (dest / "Resources/Scripts").mkdir(parents=True, exist_ok=True)
    (dest / "BootShim").mkdir(parents=True, exist_ok=True)
    toml = (MU_REAL / "Resources/Configs/a71.toml").read_text().replace(
        "size = 0x300000", f"size = {fd_size:#x}")
    (dest / "Resources/Configs/a71.toml").write_text(toml)
    (dest / "BootShim/BootShim.bin").write_bytes(bytes(shim))
    (dest / "Resources/DTBs/a71.dtb").write_bytes((MU_REAL / "Resources/DTBs/a71.dtb").read_bytes()[:64])
    (dest / "Resources/ramdisk").write_bytes((MU_REAL / "Resources/ramdisk").read_bytes())
    (dest / "Resources/Scripts/mkbootimg.py").write_bytes((MU_REAL / "Resources/Scripts/mkbootimg.py").read_bytes())
    return bytes(shim)

def validate_embedded(img, fd_expected, shim):
    d = Path(img).read_bytes()
    if d[:8] != b"ANDROID!": return False, "magic"
    ksize, kaddr, rsize, raddr = struct.unpack_from("<IIII", d, 8)
    pgs, hver = struct.unpack_from("<II", d, 36)
    total = 2048 + ((ksize + 2047) // 2048) * 2048 + ((rsize + 2047) // 2048) * 2048
    if (kaddr, raddr, pgs, hver) != (0x10008000, 0x11000000, 2048, 1): return False, "fields"
    if len(d) != total: return False, f"total {len(d)}!={total}"
    o = zlib.decompressobj(31)
    plain = o.decompress(d[2048:2048 + ksize])
    if not o.eof: return False, "gzip-eof"
    if plain[:len(shim)] != shim: return False, "shim"
    if plain[len(shim):] != fd_expected: return False, "embedded!=FD"
    if o.unused_data != Path(MU_REAL / "Resources/DTBs/a71.dtb").read_bytes()[:64]: return False, "dtb"
    return True, f"ksize={ksize} total={total}"

try:
    if SCRATCH.exists(): shutil.rmtree(SCRATCH)
    SCRATCH.mkdir(parents=True)
    # audit/log/sha tokens (static evidence)
    a1 = (ROOT / "FUZZ22-AUDIT.md").read_text()
    a2 = (ROOT / "FUZZFIX22-AUDIT.md").read_text()
    check("AUDIT_TOKENS", OLD_SHA in a1 and NEW_SHA in a2 and "total_cases=183" in a1
          and "violations_total=20" in a1 and "VERDICT VIOLATIONS-FOUND" in a1
          and "VERDICT FIXED" in a2 and "violations_total=0" in a2 and "VERDICT NONE-FOUND" in a2)
    pre = (ROOT / "logs/phase-fuzzfix22-run-pre.log").read_text()
    post = (ROOT / "logs/phase-fuzzfix22-run-post.log").read_text()
    base = (ROOT / "logs/phase-fuzzfix22-baseline-post.log").read_text()
    check("LOG_TOKENS", "violations_total=20" in pre and "violations_total=0" in post
          and "img_size=1564672" in base and "5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15" in base)
    check("PACKER_SHA", sha_file(PACKER) == NEW_SHA, sha_file(PACKER))
    check("SENTINEL_OUT", sha_file(ROOT / "out/Mu-a71-boot12-fd12.img") ==
          "5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15"
          and sha_file(ROOT / "out/SILICIUM_UEFI-windows8.fd") ==
          "eb07c96378856d172b328c18327e4616b4c59ca19b0aa9b6ce6ef7c51a3987e4")

    mu = SCRATCH / "mu"; shim = make_tiny_mu(mu, 4096)
    fd_bytes = bytes((i * 37 + 11) & 0xFF for i in range(4096))
    fd = SCRATCH / "in.fd"; fd.write_bytes(fd_bytes)
    out = SCRATCH / "out.img"; work = SCRATCH / "work"
    r = run_pack(["--fd", str(fd), "--mu-src", str(mu), "--work-dir", str(work), "--out", str(out)])
    exp = bytearray(fd_bytes)
    if SEED:
        exp[0] ^= 0xFF
        print("SEED_FLIP_TOKEN=FLIPPED", flush=True)
    ok, det = (False, "pack-rc") if r.returncode != 0 else validate_embedded(out, bytes(exp), shim)
    check("VALID_PACK_EMBEDDED_EQ_FD", ok and r.returncode == 0 and "Traceback" not in r.stderr,
          f"rc={r.returncode} {det}")

    # oversize refuse: FD 4097 vs toml 4096
    big = SCRATCH / "big.fd"; big.write_bytes(fd_bytes + b"X")
    out2 = SCRATCH / "out2.img"
    r2 = run_pack(["--fd", str(big), "--mu-src", str(mu), "--work-dir", str(SCRATCH / "work2"), "--out", str(out2)])
    check("OVERSIZE_REFUSE", r2.returncode == 1 and "Traceback" not in r2.stderr
          and "FD size" in r2.stderr and not out2.exists(), f"rc={r2.returncode}")

    # self-overwrite refuse: direct + hardlink, FD unchanged
    before = sha_file(fd)
    r3 = run_pack(["--fd", str(fd), "--mu-src", str(mu), "--work-dir", str(SCRATCH / "work3"), "--out", str(fd)])
    hard = SCRATCH / "hard.fd"; os.link(fd, hard)
    r4 = run_pack(["--fd", str(fd), "--mu-src", str(mu), "--work-dir", str(SCRATCH / "work4"), "--out", str(hard)])
    check("SELF_OVERWRITE_REFUSE", r3.returncode == 1 and r4.returncode == 1
          and "same file as input" in r3.stderr and "same file as input" in r4.stderr
          and "Traceback" not in r3.stderr + r4.stderr and sha_file(fd) == before
          and sha_file(hard) == before, f"rc_direct={r3.returncode} rc_hardlink={r4.returncode}")
finally:
    shutil.rmtree(SCRATCH, ignore_errors=True)
check("SCRATCH_ABSENT", not SCRATCH.exists(), str(SCRATCH))

if fails or SEED:
    print(f"RESULT FAIL {fails} seed={int(SEED)}", flush=True)
    sys.exit(1)
print("RESULT PASS", flush=True)
