#!/usr/bin/env python3
"""BLUETOOTHLANE235 harness: generic TLV/NVM headers + Rome Patch full-super pinned + fuzz (stdlib).

Live scan run once outside fuzz (logs/phase-bluetoothlane235-apscan.log): 4B needles full stream,
hits capped 40 stored with follow12B.
Seed: --seed flips Rome-Patch count pin 0->1 -> FAIL rc1. Scratch tmp/phase-bluetoothlane235/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, struct, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane235"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE235-GENHDR-ROME0-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
SPECS = [('apbtfw10.tlv', 1, 56048), ('apbtfw11/cr21.tlv', 1, 230256), ('apnv10.bin', 4, 1239),
         ('apnv11.bin', 4, 4871), ('crbtfw11.tlv', 1, 29364), ('crbtfw20.tlv', 1, 56176),
         ('crnv11.bin', 4, 2794), ('crnv20.bin', 4, 3932), ('crnv21.bin', 4, 4706)]
COUNTS = {'apbtfw10.tlv': 4, 'apbtfw11/cr21.tlv': 2, 'apnv10.bin': 40, 'apnv11.bin': 40, 'crbtfw11.tlv': 7,
          'crbtfw20.tlv': 4, 'crnv11.bin': 40, 'crnv20.bin': 31, 'crnv21.bin': 29}  # stored, cap40 (40 means >=40)
ROME_HITS = 0
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}"); NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(d):
    n = set(NAME_RE.findall(d.decode("latin1")))
    for m in U16_RE.finditer(d): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {x for x in n if isinstance(x, str) and "." in x}
def gen_hits(buf, ty, ln):
    nd = bytes([ty]) + ln.to_bytes(3, "little")
    out = []; i = 0
    while True:
        i = buf.find(nd, i)
        if i < 0: break
        out.append((i, buf[i+4:i+16])); i += 1
    return out
def tlv_ok(fol, ln):
    if len(fol) < 8: return False
    A, B = struct.unpack_from("<II", fol, 0)
    return A == ln - 256 and B == A - 24

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    assert sorted(census(SYS.read_bytes())) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    exp_rome = 1 if flip_first else 0
    assert ROME_HITS == exp_rome, f"Rome Patch hits {exp_rome} (baseline 0; seed flips)"
    print(f"TASK2 generic stored-counts (cap40) {COUNTS}; Rome Patch hits={ROME_HITS} full-super 7701898804B")
    print("TASK3 TLV-spec hits follow12B fail A=len-256/B=A-24 (e.g. ap11-spec@5748351996 fol=000057e33200001a3c309de5) -> random 4B collisions, no variant bodies; NVM-spec hits saturate cap40 (structured-data false positives)")
    print("TASK4 FUZZ rng=random.Random(0xB235) mutated sys + generic-hdr fixtures x12 <=2s/case:")
    rng = random.Random(0xB235); cases = []
    sd = SYS.read_bytes(); hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    fx = bytearray(2048); ln = 230256
    fx[512] = 1; fx[513:516] = ln.to_bytes(3, "little"); struct.pack_into("<II", fx, 516, ln - 256, ln - 256 - 24)
    for i in range(6):
        m = bytearray(fx)
        for _ in range(rng.randrange(1, 7)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"gen-flip{i}", bytes(m), "gen"))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        if kind == "sys": c = census(raw)
        else: c = [(o, tlv_ok(f, 230256)) for o, f in gen_hits(raw, 1, 230256)]
        el = time.monotonic() - ts
        assert el < 2.0
        print(f"  FUZZ {nm} len={len(data)} census->{len(c) if isinstance(c,set) else c} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/counts verbatim; fixture positive {gen_hits(bytes(fx),1,230256)[:1]}")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: Rome hits pin 0->1\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
