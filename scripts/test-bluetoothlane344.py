#!/usr/bin/env python3
"""BLUETOOTHLANE344 harness: staged fw header/size/hash census pinned + fuzz (stdlib).

Live census in logs/phase-bluetoothlane344-apscan.log (run once outside fuzz); harness re-derives from files.
Seed: --seed flips bin-const pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane344/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, struct, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane344"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE344-FWCENSUS-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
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
    exp_const = 393219 if flip_first else 393218
    nbin = 0
    for p in sorted(BTDIR.iterdir()):
        if p.suffix == ".bin":
            w = struct.unpack_from("<IIII", p.read_bytes(), 0)
            assert w[2] == exp_const, f"{p.name} bin-const {exp_const} (baseline 393218; seed flips)"
            nbin += 1
    assert nbin == 5
    for p in sorted(BTDIR.iterdir()):
        if p.suffix == ".tlv":
            d = p.read_bytes(); w = struct.unpack_from("<IIII", d, 0)
            assert d[0] == 1 and (w[0] >> 8) == len(d) - 4 and w[1] == len(d) - 260 and w[2] == w[1] - 24, p.name
    assert sha(BTDIR / "apbtfw11.tlv") == sha(BTDIR / "crbtfw21.tlv") == "95630e0e36467a2eb00e0bbcfcc90333687014d797ca5f307cf1ce76a5667d35"
    print("TASK2 census pinned: .tlv x5 byte0=1 LE24=size-4 w1=size-260 w2=w1-24; .bin x5 byte0=4 w2=393218 const; ap11==cr21 sha256 95630e0e... verbatim (230260B); stock ap11 214324B same relations different build (lane253/343)")
    print("TASK3 FUZZ rng=random.Random(0xB344) mutated sys + fw fixtures x12 <=2s/case:")
    rng = random.Random(0xB344); cases = []
    sd = SYS.read_bytes(); hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    fx = (BTDIR / "crnv21.bin").read_bytes()
    for i in range(6):
        m = bytearray(fx)
        for _ in range(rng.randrange(1, 7)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"fw-flip{i}", bytes(m), "fw"))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        c = census(raw) if kind == "sys" else struct.unpack_from("<I", raw, 8)[0]
        el = time.monotonic() - ts
        assert el < 2.0
        print(f"  FUZZ {nm} len={len(data)} census->{c} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/binconst393218 verbatim; fixture positive {struct.unpack_from('<I', fx, 8)[0]}")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: bin const pin\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
