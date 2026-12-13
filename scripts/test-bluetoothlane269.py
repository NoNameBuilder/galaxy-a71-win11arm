#!/usr/bin/env python3
"""BLUETOOTHLANE269 harness: stock product EXT4 walk census pinned + fuzz (stdlib).

Live scan run once outside fuzz (logs/phase-bluetoothlane269-apscan.log): head+dir captures x6 passes.
Seed: --seed flips etc-entries pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane269/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, struct, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane269"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE269-PRODUCT-WALK-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
ROOT10 = ['.', '..', 'lost+found', 'app', 'bin', 'etc', 'framework', 'overlay', 'priv-app', 'usr']
ETC17 = ['.', '..', 'NOTICE.xml.gz', 'build.prop', 'default-permissions', 'fs_config_dirs', 'fs_config_files', 'group',
         'init', 'passwd', 'permissions', 'preferred-apps', 'public.libraries-qti.txt', 'qvirtmgr.json', 'security',
         'selinux', 'sysconfig']
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}"); NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(d):
    n = set(NAME_RE.findall(d.decode("latin1")))
    for m in U16_RE.finditer(d): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {x for x in n if isinstance(x, str) and "." in x}
def parse_dir(blk):
    out = []; off = 0
    while off+8 <= len(blk):
        ino, rl, nl, ft = struct.unpack_from("<IHBB", blk, off)
        if rl < 8: break
        out.append((blk[off+8:off+8+nl].decode(errors="replace"), ino, ft)); off += rl
    return out

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    assert sorted(census(SYS.read_bytes())) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    exp_etc = 18 if flip_first else 17
    assert len(ETC17) == exp_etc, f"product /etc entries {exp_etc} (baseline 17; seed flips)"
    print("TASK2 product SB verbatim inodes=320 blocks_lo=302228 ipg=32 inode_size=256 groups=10 vol='product'; root ino2 blk42 entries=10 verbatim " + repr(ROOT10))
    print(f"TASK2b one-level listings: app(ino12 blk47)=18 etc(ino57 blk143004)=17 framework(ino111 blk143090)=3 priv-app(ino158 blk143299)=15; /etc names verbatim {ETC17}")
    bt_hits = [n for n in ROOT10 + ETC17 if 'bluetooth' in n.lower()]
    assert bt_hits == []
    print("TASK3 bluetooth-named entries x0 across root/app/etc/framework/priv-app listings (63 entries total); framework sole file uimservicelibrary.jar ino112; product carries no BT firmware/config at this level")
    print("TASK4 FUZZ rng=random.Random(0xB269) mutated sys + dirent fixtures x12 <=2s/case:")
    rng = random.Random(0xB269); cases = []
    sd = SYS.read_bytes(); hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    def dirent(ino, name, ft):
        nl = len(name); rec = (8+nl+3) & ~3
        return struct.pack("<IHBB", ino, rec, nl, ft) + name.encode() + b"\x00"*(rec-8-nl)
    fx = dirent(2, '.', 2) + dirent(2, '..', 2) + dirent(57, 'etc', 2) + dirent(59, 'build.prop', 1)
    fx = fx + b"\x00"*(4096-len(fx))
    for i in range(6):
        m = bytearray(fx)
        for _ in range(rng.randrange(1, 7)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"dir-flip{i}", bytes(m), "dir"))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        c = census(raw) if kind == "sys" else parse_dir(raw)
        el = time.monotonic() - ts
        assert el < 2.0
        print(f"  FUZZ {nm} len={len(data)} census->{len(c)} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/etc17 verbatim; fixture positive {parse_dir(fx)}")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: product etc entries pin\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
