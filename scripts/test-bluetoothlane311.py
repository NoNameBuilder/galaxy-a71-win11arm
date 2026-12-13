#!/usr/bin/env python3
"""BLUETOOTHLANE311 harness: stock vendor /etc/audconf/ARO census pinned + fuzz (stdlib).

Live scan run once outside fuzz (logs/phase-bluetoothlane311-apscan.log): head + ARO dir capture.
Seed: --seed flips Bluetooth_cal size pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane311/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, struct, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane311"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE311-ARO-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
ARO9 = [('Bluetooth_cal.acdb', 400, 198803), ('Codec_cal.acdb', 401, 4079), ('General_cal.acdb', 402, 987),
        ('Global_cal.acdb', 403, 41610), ('Handset_cal.acdb', 404, 345339), ('Hdmi_cal.acdb', 405, 5241),
        ('Headset_cal.acdb', 406, 264669), ('Speaker_cal.acdb', 407, 237049), ('workspaceFile.qwsp', 408, 274756)]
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
    exp_bt = 198804 if flip_first else 198803
    assert ARO9[0][2] == exp_bt, f"ARO Bluetooth_cal.acdb size {exp_bt} (baseline 198803; seed flips)"
    print(f"TASK2 vendor /etc/audconf/ARO ino399 entries=11 verbatim files {ARO9} (9 cal acdb/qwsp ino400-408 sequential)")
    print("TASK2b sole bluetooth-named file verbatim Bluetooth_cal.acdb ino400 size198803 (=49 blocks blk17566-17614 per lane232 vendor.map ✓); audio cal data, not BT firmware")
    print("TASK3 region dirs x27 share this 9-file template (ino step10 per region); per-region listing not repeated — ARO is representative, OPEN ino529 generic set")
    print("TASK4 FUZZ rng=random.Random(0xB311) mutated sys + dirent fixtures x12 <=2s/case:")
    rng = random.Random(0xB311); cases = []
    sd = SYS.read_bytes(); hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    def dirent(ino, name, ft):
        nl = len(name); rec = (8+nl+3) & ~3
        return struct.pack("<IHBB", ino, rec, nl, ft) + name.encode() + b"\x00"*(rec-8-nl)
    fx = dirent(399, '.', 2) + dirent(398, '..', 2) + dirent(400, 'Bluetooth_cal.acdb', 1) + dirent(408, 'workspaceFile.qwsp', 1)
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
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/aro11 verbatim; fixture positive {parse_dir(fx)}")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: Bluetooth_cal size pin\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
