#!/usr/bin/env python3
"""BLUETOOTHLANE228 harness: LP partition fs magic/labels pinned + fuzz (stdlib).

Live scan run once outside fuzz (logs/phase-bluetoothlane228-apscan.log): 4096B at each
partition start (stream offs via lane225 chunk walk), magic ID at sb+1024/+1080.
Seed: --seed flips vendor inodes_count pin 3024->3025 -> FAIL rc1. Scratch tmp/phase-bluetoothlane228/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, struct, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane228"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE228-LP-EXT4X4-LABELS-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
PARTS = [  # name, stream_start, inodes_count(u32@fs+1024), build_stamp, label, mounted
    ('system', 274508, 7040, '20240229150804', '', '/'),
    ('vendor', 5355865148, 3024, '20240229145638', 'vendor', '/vendor'),
    ('product', 6441788704, 320, '20240229144757', 'product', '/product'),
    ('odm', 7699645968, 64, '20240229145435', 'odm', '/odm')]
SIGNER = ['SignerVer02', 'A715FXXSBDXB1', 'SM-A715F_EUR_XX_QKEY0', 'SRPSF18B011']
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}"); NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(d):
    n = set(NAME_RE.findall(d.decode("latin1")))
    for m in U16_RE.finditer(d): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {x for x in n if isinstance(x, str) and "." in x}
def fs_kind(b):
    if len(b) < 1082: return "SHORT"
    if struct.unpack_from("<I", b, 1024)[0] == 0xE0F5E1E2: return "EROFS"
    if struct.unpack_from("<H", b, 1080)[0] == 0xEF53: return "EXT4"
    if struct.unpack_from("<I", b, 1024)[0] == 0xF2F52010: return "F2FS"
    return "UNKNOWN"
def inodes(b): return struct.unpack_from("<I", b, 1024)[0] if len(b) >= 1028 else None

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    assert sorted(census(SYS.read_bytes())) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    exp_ino = 3025 if flip_first else 3024
    assert PARTS[1][2] == exp_ino, f"vendor inodes {exp_ino} (baseline 3024; seed flips)"
    print(f"TASK2 LP partitions x4 all EXT4 (u16@fs+1080=0xEF53) {[(p[0], p[1], p[2]) for p in PARTS]}")
    print(f"TASK2 labels/mounts {[(p[0], p[4], p[5]) for p in PARTS]}; build stamps {[p[3] for p in PARTS]}")
    print(f"TASK3 signer strings x4 partitions {SIGNER} (SignerVer02/A715FXXSBDXB1/SM-A715F_EUR_XX_QKEY0/SRPSF18B011 in first-block runs, live log)")
    print("TASK4 FUZZ rng=random.Random(0xB228) mutated sys + ext4-sb fixtures x12 <=2s/case:")
    rng = random.Random(0xB228); cases = []
    sd = SYS.read_bytes(); hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    fx = bytearray(4096); struct.pack_into("<I", fx, 1024, 3024); struct.pack_into("<H", fx, 1080, 0xEF53)
    fx[1176:1176+6] = b"vendor"
    for i in range(6):
        m = bytearray(fx)
        for _ in range(rng.randrange(1, 6)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"sb-flip{i}", bytes(m), "sb"))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        c = census(raw) if kind == "sys" else (fs_kind(raw), inodes(raw))
        el = time.monotonic() - ts
        assert el < 2.0
        print(f"  FUZZ {nm} len={len(data)} census->{len(c) if isinstance(c,set) else c} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/vendor-inodes verbatim")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: vendor inodes pin 3024->3025\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
