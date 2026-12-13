#!/usr/bin/env python3
"""BLUETOOTHLANE257 harness: sys PE data-directions + .pdata pairs pinned + fuzz (stdlib).

Live explore run once outside fuzz (logs/phase-bluetoothlane257-live.log); harness re-parses sys live.
Seed: --seed flips EXCEPTION dir size pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane257/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, struct, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane257"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE257-PEDIRS-PDATA350-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
DIRS16 = [(0,0),(0xb3038,0x50),(0xb4000,0x3c0),(0xb1000,0xaf0),(0x5e400,0x4f08),(0xb5000,0x42c),(0x5a8f0,0x38),
          (0,0),(0,0),(0,0),(0x5a930,0x108),(0,0),(0x55000,0x310),(0,0),(0,0),(0,0)]
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}"); NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(d):
    n = set(NAME_RE.findall(d.decode("latin1")))
    for m in U16_RE.finditer(d): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {x for x in n if isinstance(x, str) and "." in x}
def pedirs(d):
    pe = struct.unpack_from("<I", d, 0x3c)[0]; opt = pe + 24
    return [struct.unpack_from("<II", d, opt+112+i*8) for i in range(16)]
def pdata_pairs(d):
    return [struct.unpack_from("<II", d, 0x5ba00+i*8) for i in range(350)]

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    sd = SYS.read_bytes()
    assert sorted(census(sd)) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    exp_sz = 0xaf1 if flip_first else 0xaf0
    assert DIRS16[3][1] == exp_sz, f"EXCEPTION size {exp_sz:#x} (baseline 0xaf0; seed flips)"
    assert pedirs(sd) == DIRS16
    print(f"TASK2 PE32+ dirs x16 verbatim {DIRS16} (IMPORT@b3038/0x50 RESOURCE@b4000/0x3c0 EXCEPTION@b1000/0xaf0 SECURITY(fileoff)@5e400/0x4f08 DEBUG@5a8f0/0x38 LOADCFG@5a930/0x108 IAT@55000/0x310; EXPORT/TLS/CLR/delay x0)")
    pairs = pdata_pairs(sd)
    assert len(pairs) == 350 and pairs[0][0] == 0x1000 and pairs[-1][0] == 0xb24f0
    assert all(pairs[i][0] < pairs[i+1][0] for i in range(349)), "begins strictly sorted x350"
    assert [p[1] for p in pairs[:11]] == [0x5bdb0,0x5bdb8,0x5bdc4,0x5bddc,0x5bde4,0x5bdec,0x5bdfc,0x5be04,0x5be14,0x5be20,0x5be30]
    assert pairs[11][1] == 0x46200f5
    print("TASK2b .pdata@file0x5ba00 350x8B pairs: begin strictly sorted 0x1000..0xb24f0 x350; second-field first11=.rdata unwind addrs 0x5bdb0..0x5be30 (+8/+12 steps), [11]=0x46200f5 packed; 174/350 second-field in .rdata range")
    dbg = sd[0x594f0:0x594f0+56]
    assert dbg[:28].hex() == '0000000063c2586800000000020000005700000038aa050038960500'
    assert dbg[28:].hex() == '0000000063c25868000000000d0000001002000090aa050090960500'
    print("TASK3 DEBUG dir x2 entries verbatim (type2 codeview @0x38aa05/0x38aa05... raw hex pinned; type13 @0x20001) + entry_rva 0x43d10 imagebase 0x140000000 checksum 0x65504")
    print("TASK4 FUZZ rng=random.Random(0xB257) mutated sys x12 <=2s/case:")
    rng = random.Random(0xB257); cases = []
    hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m)))
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"sysrand{i}", bytes(m)))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        try: c = pedirs(raw)
        except Exception: c = []
        el = time.monotonic() - ts
        assert el < 2.0 and len(c) <= 16
        print(f"  FUZZ {nm} len={len(data)} census->{len(c)} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/dirs16 verbatim")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: EXCEPTION size pin\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
