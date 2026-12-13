#!/usr/bin/env python3
"""BLUETOOTHLANE350 harness: PATCH header field table vs btqca.h pinned + fuzz (stdlib).

Live parse in logs/phase-bluetoothlane350-apscan.log (run once outside fuzz); harness re-derives.
Seed: --seed flips rom_build pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane350/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, struct, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane350"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE350-PATCHHDR-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
ROMB = {'apbtfw10.tlv': 0x0200, 'apbtfw11.tlv': 0x0201, 'crbtfw11.tlv': 0x0101, 'crbtfw20.tlv': 0x0200, 'crbtfw21.tlv': 0x0201}
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}"); NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(d):
    n = set(NAME_RE.findall(d.decode("latin1")))
    for m in U16_RE.finditer(d): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {x for x in n if isinstance(x, str) and "." in x}
def fields(d):
    tl, ts, dl = struct.unpack_from("<III", d, 0)
    r1, pid, romb, pv, r2 = struct.unpack_from("<HHHHH", d, 14)
    entry, = struct.unpack_from("<I", d, 24)
    return tl, ts, dl, d[12], d[13], r1, pid, romb, pv, r2, entry

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    assert sorted(census(SYS.read_bytes())) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    exp_romb = 0x0202 if flip_first else 0x0201
    for name, rb in ROMB.items():
        f = fields((BTDIR / name).read_bytes())
        assert (f[0] & 0xFF) == 1 and ((f[0] >> 8) & 0xFFFFFF) == (BTDIR / name).stat().st_size - 4
        assert f[3] == 1 and f[4] == 2 and f[6] == 0x000A and f[8] == 2 and f[9] == 0x8000, name
        assert f[7] == (exp_romb if (flip_first and name == "apbtfw11.tlv") else rb), name
    print("TASK2 patch-header pinned: fmtver1 sig2 prod0x000a patchver2 res2=0x8000 all x5; rom_build 0x0101/0x0200/0x0201 tracks BTFM.CHE x.y (lane339); total/data_len = struct fields 1-2 (lane344 relations)")
    print("TASK3 FUZZ rng=random.Random(0xB350) mutated sys + fw fixtures x12 <=2s/case:")
    rng = random.Random(0xB350); cases = []
    sd = SYS.read_bytes(); hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    fx = (BTDIR / "apbtfw11.tlv").read_bytes()
    for i in range(6):
        m = bytearray(fx)
        for _ in range(rng.randrange(1, 7)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"fw-flip{i}", bytes(m), "fw"))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        c = census(raw) if kind == "sys" else fields(raw)[7]
        el = time.monotonic() - ts
        assert el < 2.0
        print(f"  FUZZ {nm} len={len(data)} census->{c} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/romb0201 verbatim; fixture positive {fields(fx)[7]:#x}")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: rom_build pin\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
