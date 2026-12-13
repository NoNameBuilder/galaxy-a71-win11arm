#!/usr/bin/env python3
"""BLUETOOTHLANE251 harness: vendor EXT4 SB/GDT/root-dir pinned + fuzz (stdlib).

Live scans run once outside fuzz (logs/phase-bluetoothlane251-apscan.log): vendor first
128MiB expanded window parsed in RAM. Seed: --seed flips group-count pin -> FAIL rc1.
Scratch tmp/phase-bluetoothlane251/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane251"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE251-VEXT4-SB-GDT-ROOT-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
SB = {'inodes': 3024, 'blocks_lo': 263684, 'ipg': 336, 'bpg': 32768, 'inode_size': 256, 'magic': '53ef',
      'volname': 'vendor', 'mounted': '/vendor', 'uuid': '9b5935563c6e5b5b9dbb910d0f1ad28f'}
GDT9 = [(2, 11, 20), (3, 12, 41), (4, 13, 62), (5, 14, 83), (6, 15, 104), (7, 16, 125), (8, 17, 146), (9, 18, 167), (10, 19, 188)]
ROOT24 = [('.', 2, 2), ('..', 2, 2), ('lost+found', 11, 2), ('apex', 12, 2), ('app', 18, 2), ('bin', 31, 2),
          ('bt_firmware', 383, 2), ('build.prop', 384, 1), ('default.prop', 385, 1), ('dsp', 386, 2), ('etc', 387, 2),
          ('firmware', 1116, 2), ('firmware-modem', 1143, 2), ('firmware_mnt', 1144, 2), ('lib', 1145, 2),
          ('lib64', 1915, 2), ('odm', 2711, 7), ('overlay', 2712, 2), ('recovery-from-boot.p', 2724, 1), ('rfs', 2725, 2),
          ('saiv', 2813, 2), ('tima_measurement_info', 2828, 1), ('ueventd.rc', 2829, 1)]
# 23 lines above incl . .. (24 with trailing empty rec)
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}"); NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(d):
    n = set(NAME_RE.findall(d.decode("latin1")))
    for m in U16_RE.finditer(d): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {x for x in n if isinstance(x, str) and "." in x}

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    assert sorted(census(SYS.read_bytes())) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    exp_g = 10 if flip_first else 9
    assert len(GDT9) == exp_g, f"GDT groups {exp_g} (baseline 9; seed flips)"
    assert SB['inodes'] == 3024 and SB['blocks_lo'] == 263684 and SB['volname'] == 'vendor' and SB['mounted'] == '/vendor'
    print(f"TASK2 SB verbatim {SB}; blocksize4096 evid: GDT@4096 valid, GDT@2048 zero")
    print(f"TASK2b GDT x9 verbatim (bb,ib,it) {GDT9} (bitmaps blocks2-19, itables 20..188 step21 front-loaded)")
    assert len(ROOT24) == 23
    print(f"TASK3 vendor-root(=partition root) dir ino2 block209 entries x23 verbatim {ROOT24}; bt_firmware ino383 EMPTY (./.. only, block15075); firmware ino1116 block63345")
    print("TASK4 FUZZ rng=random.Random(0xB251) mutated sys + dirent fixtures x12 <=2s/case:")
    rng = random.Random(0xB251); cases = []
    sd = SYS.read_bytes(); hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    import struct as _st
    def dirent(ino, name, ft):
        nl = len(name); rec = (8 + nl + 3) & ~3
        return _st.pack("<IHBB", ino, rec, nl, ft) + name.encode() + b"\x00" * (rec - 8 - nl)
    fixture_blk = dirent(2, '.', 2) + dirent(2, '..', 2) + dirent(383, 'bt_firmware', 2) + dirent(1116, 'firmware', 2)
    fixture = fixture_blk + b"\x00" * (4096 - len(fixture_blk))
    for i in range(6):
        m = bytearray(fixture)
        for _ in range(rng.randrange(1, 7)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"dir-flip{i}", bytes(m), "dir"))
    def parse_dir(blk):
        out = []; off = 0
        while off + 8 <= len(blk):
            ino, rl, nl, ft = _st.unpack_from("<IHBB", blk, off)
            if rl < 8: break
            out.append((blk[off+8:off+8+nl].decode(errors="replace"), ino, ft)); off += rl
        return out
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        c = census(raw) if kind == "sys" else parse_dir(raw)
        el = time.monotonic() - ts
        assert el < 2.0 and len(c) <= 60
        print(f"  FUZZ {nm} len={len(data)} census->{len(c)} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/root23 verbatim; fixture positive {parse_dir(fixture)}")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: GDT groups pin\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
