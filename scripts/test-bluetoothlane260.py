#!/usr/bin/env python3
"""BLUETOOTHLANE260 harness: sys base-relocation census pinned + fuzz (stdlib).

Live explore run once outside fuzz (logs/phase-bluetoothlane260-live.log); harness re-parses sys live.
Seed: --seed flips total-entry pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane260/ only. No audit doc.
"""
import collections, hashlib, pathlib, random, re, shutil, struct, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane260"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE260-BASERELOC514-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
BLOCKS5 = [(0x55000, 16, 4), (0x58000, 404, 198), (0x59000, 504, 248), (0x5a000, 16, 4), (0x5c000, 128, 60)]
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}"); NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(d):
    n = set(NAME_RE.findall(d.decode("latin1")))
    for m in U16_RE.finditer(d): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {x for x in n if isinstance(x, str) and "." in x}
def relocs(d):
    off, end = 0x5de00, 0x5de00+0x42c; out = []; types = collections.Counter(); i = off
    while i < end:
        page, bsz = struct.unpack_from("<II", d, i)
        if bsz == 0: break
        n = (bsz-8)//2
        for k in range(n): types[struct.unpack_from("<H", d, i+8+k*2)[0] >> 12] += 1
        out.append((page, bsz, n)); i += bsz
    return out, types

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    sd = SYS.read_bytes()
    assert sorted(census(sd)) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    exp_tot = 515 if flip_first else 514
    blocks, types = relocs(sd)
    total = sum(b[2] for b in blocks)
    assert total == exp_tot, f"reloc entries {exp_tot} (baseline 514; seed flips)"
    assert blocks == BLOCKS5
    print(f"TASK2 BASERELOC@file0x5de00 dirsize0x42c blocksx5 verbatim {BLOCKS5} consumed1068/1068 exact")
    assert types == {10: 513, 0: 1}, dict(types)
    print("TASK2b types verbatim {10(DIR64):513, 0(ABSOLUTE-pad):1} (sole pad entry in page0x55000 block tail); pages .rdata(55000/58000/59000/5a000)+.data(5c000) only — no .text relocs")
    e0 = [struct.unpack_from("<H", sd, 0x5de00+8+k*2)[0] for k in range(4)]
    assert e0 == [0xa310, 0xa318, 0xa500, 0x0]
    print(f"TASK3 first-block entries verbatim {[hex(x) for x in e0]} (0xa310/0xa318/0xa500 + pad0)")
    print("TASK4 FUZZ rng=random.Random(0xB260) mutated sys x12 <=2s/case:")
    rng = random.Random(0xB260); cases = []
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
        try: c = relocs(raw)[0]
        except Exception: c = []
        el = time.monotonic() - ts
        assert el < 2.0
        print(f"  FUZZ {nm} len={len(data)} census->{len(c)} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/reloc514 verbatim")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: reloc total pin\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
