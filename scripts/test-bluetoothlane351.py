#!/usr/bin/env python3
"""BLUETOOTHLANE351 harness: NVM header census v2 + tag-walk failure pinned + fuzz (stdlib).

Live census in logs/phase-bluetoothlane351-apscan.log (run once outside fuzz); harness re-derives headers.
Seed: --seed flips tag0 pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane351/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, struct, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane351"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE351-NVMHDR2-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
TAG0 = {'apnv10.bin': 0x2002, 'apnv11.bin': 0xE302, 'crnv11.bin': 0x2702, 'crnv20.bin': 0xA502, 'crnv21.bin': 0x2B02}
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}"); NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(d):
    n = set(NAME_RE.findall(d.decode("latin1")))
    for m in U16_RE.finditer(d): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {x for x in n if isinstance(x, str) and "." in x}
def walk(d):
    off = 4; recs = 0
    while off + 4 <= len(d):
        i, l = struct.unpack_from("<HH", d, off)
        if off + 4 + l > len(d): return recs, off, False
        recs += 1; off += 4 + l
    return recs, off, off == len(d)

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    assert sorted(census(SYS.read_bytes())) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    exp_t0 = 0xE303 if flip_first else 0xE302
    for name, t0 in TAG0.items():
        d = (BTDIR / name).read_bytes()
        tl, w1, r1, r2 = struct.unpack_from("<IIII", d, 0)
        assert ((tl >> 8) & 0xFFFFFF) == len(d) - 4 and r1 == 0x60002 and r2 == 0
        assert (w1 & 0xFFFF) == (exp_t0 if (flip_first and name == "apnv11.bin") else t0), name
        recs, off, clean = walk(d)
        assert not clean, f"{name} walk clean unexpectedly (baseline all FAIL)"
    print("TASK2 NVM census-v2 pinned: tag0 values verbatim x5, reserve1 0x60002 reserve2 0, type_len len=size-4; naive tag walk FAILS all x5 (ends 17/21/21/19/22) -- record format beyond first tag UNKNOWN, none forced")
    print("TASK3 FUZZ rng=random.Random(0xB351) mutated sys + fw fixtures x12 <=2s/case:")
    rng = random.Random(0xB351); cases = []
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
        c = census(raw) if kind == "sys" else walk(raw)[0]
        el = time.monotonic() - ts
        assert el < 2.0
        print(f"  FUZZ {nm} len={len(data)} census->{c} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/tag0xe302 verbatim; fixture positive {walk(fx)}")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: tag0 pin\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
