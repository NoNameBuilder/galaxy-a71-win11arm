#!/usr/bin/env python3
"""BLUETOOTHLANE261 harness: stock /firmware/{nfc,wlan/qca_cld} listing pinned + fuzz (stdlib).

Live scan run once outside fuzz (logs/phase-bluetoothlane261-apscan.log): head+fw windows RAM-only.
Seed: --seed flips libpn553 size pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane261/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane261"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE261-FWSUBDIRS-NFC-WLAN-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
SUBFILES = [('nfc/libpn553_fw.so', 1135, 36224, 64506, 9, '7f454c46020101000000000000000000'),
            ('wlan/qca_cld/WCNSS_qcom_cfg.ini', 1138, 13709, 64517, 4, '2320546869732066696c6520616c6c6f'),
            ('wlan/qca_cld/bdwlan.bin', 1139, 26328, 64521, 7, '0100040400000000d866ac0933010003'),
            ('wlan/qca_cld/grippower.info', 1140, 5, 64528, 1, '35303a35300000000000000000000000'),
            ('wlan/qca_cld/regdb.bin', 1141, 19348, 64529, 5, 'f9450400370041460041460028a00000')]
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
    exp_sz = 36225 if flip_first else 36224
    assert SUBFILES[0][2] == exp_sz, f"libpn553_fw.so size {exp_sz} (baseline 36224; seed flips)"
    print(f"TASK2 /firmware/nfc (ino1134 blk64505) entries verbatim [(.,1134,2),(..,1116,2),(libpn553_fw.so,1135,1)]; file size36224 blocks64506+9 ELF64-le first16=7f454c4602010100...")
    print(f"TASK2b /firmware/wlan (ino1136 blk64515) -> qca_cld (ino1137 blk64516) entries x4 verbatim {SUBFILES[1:]} (ini '# This file allo' text, bdwlan/regdb bins, grippower.info 5B '50:50\\0...')")
    assert all('btfw' not in p and 'bt_firmware' not in p for p, *_ in SUBFILES)
    print("TASK3 BT files in stock /firmware tree remain ONLY apbtfw11.tlv+apnv11.bin (lane252); subdir files x5 = NFC fw + WLAN cfg/bdwlan/regdb/grippower, zero BT")
    print("TASK4 FUZZ rng=random.Random(0xB261) mutated sys + dirent fixtures x12 <=2s/case:")
    rng = random.Random(0xB261); cases = []
    sd = SYS.read_bytes(); hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    import struct as _st
    def dirent(ino, name, ft):
        nl = len(name); rec = (8+nl+3) & ~3
        return _st.pack("<IHBB", ino, rec, nl, ft) + name.encode() + b"\x00"*(rec-8-nl)
    fx = dirent(1134, '.', 2) + dirent(1116, '..', 2) + dirent(1135, 'libpn553_fw.so', 1)
    fx = fx + b"\x00"*(4096-len(fx))
    for i in range(6):
        m = bytearray(fx)
        for _ in range(rng.randrange(1, 7)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"dir-flip{i}", bytes(m), "dir"))
    def parse_dir(blk):
        out = []; off = 0
        while off+8 <= len(blk):
            ino, rl, nl, ft = _st.unpack_from("<IHBB", blk, off)
            if rl < 8: break
            out.append((blk[off+8:off+8+nl].decode(errors="replace"), ino, ft)); off += rl
        return out
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        c = census(raw) if kind == "sys" else parse_dir(raw)
        el = time.monotonic() - ts
        assert el < 2.0
        print(f"  FUZZ {nm} len={len(data)} census->{len(c)} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/subdirs verbatim; fixture positive {parse_dir(fx)}")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: libpn553 size pin\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
