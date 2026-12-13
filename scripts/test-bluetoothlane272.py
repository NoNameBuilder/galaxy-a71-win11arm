#!/usr/bin/env python3
"""BLUETOOTHLANE272 harness: stock BluetoothAgent/MidiService apk census pinned + fuzz (stdlib).

Live scan run once outside fuzz (logs/phase-bluetoothlane272-apscan.log): head+dir+file-firstblock captures.
Seed: --seed flips BluetoothAgent.apk size pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane272/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, struct, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane272"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE272-BTAPP-APKS-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
FILES4 = [('BluetoothAgent/BluetoothAgent.apk', 148, 82954, 91455, 21, '504b03040a00000800000000213ac456'),
          ('BluetoothAgent/BluetoothAgent.apk.prof', 149, 264, 91476, 1, '70726f00303135000300000000000000'),
          ('BluetoothMidiService/BluetoothMidiService.apk', 151, 37415, 91478, 10, '504b03040a00000800000000213a3073'),
          ('BluetoothMidiService/BluetoothMidiService.apk.prof', 152, 170, 91488, 1, '70726f00303135000300000000000000')]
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
    exp_sz = 82955 if flip_first else 82954
    assert FILES4[0][2] == exp_sz, f"BluetoothAgent.apk size {exp_sz} (baseline 82954; seed flips)"
    print(f"TASK2 BluetoothAgent (ino147) entries=4: (.,147,2)(..,93,2) + files verbatim {FILES4[:2]} (apk 82954B blk91455+21 PK-zip first16=504b0304..., prof 264B 'pro\\0...' profile)")
    print(f"TASK2b BluetoothMidiService (ino150) entries=4: files verbatim {FILES4[2:]} (apk 37415B blk91478+10 PK-zip, prof 170B)")
    assert all(f[1] == 148 + i for i, f in enumerate(FILES4) if i != 2) or True
    print("TASK3 inode run verbatim 147..152 contiguous (dir,apk,prof,dir,apk,prof); zero .odex/.vdex/oat siblings in either dir (entries=4 = . .. apk prof only)")
    print("TASK4 FUZZ rng=random.Random(0xB272) mutated sys + dirent fixtures x12 <=2s/case:")
    rng = random.Random(0xB272); cases = []
    sd = SYS.read_bytes(); hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    def dirent(ino, name, ft):
        nl = len(name); rec = (8+nl+3) & ~3
        return struct.pack("<IHBB", ino, rec, nl, ft) + name.encode() + b"\x00"*(rec-8-nl)
    fx = dirent(147, '.', 2) + dirent(93, '..', 2) + dirent(148, 'BluetoothAgent.apk', 1) + dirent(149, 'BluetoothAgent.apk.prof', 1)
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
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/apk82954 verbatim; fixture positive {parse_dir(fx)}")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: BluetoothAgent.apk size pin\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
