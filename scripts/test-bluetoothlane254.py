#!/usr/bin/env python3
"""BLUETOOTHLANE254 harness: repo BT10 version/build strings pinned + fuzz (stdlib).

Live explore run once outside fuzz (logs/phase-bluetoothlane254-live.log); harness re-parses repo files live.
Seed: --seed flips crbtfw20 version-string pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane254/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane254"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE254-BTFM-VERSIONS-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
TLV5 = {'apbtfw10.tlv': [(412, 'Rome Patch... rom_version(0x%04x), build_version(0x%04x)'), (55312, 'Dec  3 2016'), (55328, '09:54:37'), (55344, 'BTFM.CHE.2.0.0-00082-QCACHROMZ-1')],
        'apbtfw11.tlv': [(228000, 'Sep 15 2021'), (228016, '09:16:24'), (228032, 'BTFM.CHE.2.1.5-00287-QCACHROMZ-1')],
        'crbtfw11.tlv': [(388, 'Rome Patch... rom_version(0x%04x), build_version(0x%04x)'), (28852, 'Jun  6 2016'), (28864, '16:57:49'), (28873, 'BTFM.CHE.1.1.0-00027-QCACHROM-1')],
        'crbtfw20.tlv': [(412, 'Rome Patch... rom_version(0x%04x), build_version(0x%04x)'), (55440, 'Dec 21 2016'), (55456, '07:09:26'), (55475, 'BTFM.CHE.2.0.0-00076.1-QCACHROM-16')],
        'crbtfw21.tlv': [(228000, 'Sep 15 2021'), (228016, '09:16:24'), (228032, 'BTFM.CHE.2.1.5-00287-QCACHROMZ-1')]}
BINS5 = ['apnv10.bin', 'apnv11.bin', 'crnv11.bin', 'crnv20.bin', 'crnv21.bin']
PAT = re.compile(rb"BTFM\.[\x20-\x7e]{4,60}|Rome Patch[\x20-\x7e]{0,60}|(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec) +\d+ +\d{4}|[0-9]{2}:[0-9]{2}:[0-9]{2}")
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}"); NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(d):
    n = set(NAME_RE.findall(d.decode("latin1")))
    for m in U16_RE.finditer(d): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {x for x in n if isinstance(x, str) and "." in x}
def hits(d): return [(m.start(), m.group().decode()) for m in PAT.finditer(d)]

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    assert sorted(census(SYS.read_bytes())) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    cr20ver = 'BTFM.CHE.2.0.0-00076.2-QCACHROM-16' if flip_first else 'BTFM.CHE.2.0.0-00076.1-QCACHROM-16'
    assert TLV5['crbtfw20.tlv'][-1][1] == cr20ver, f"crbtfw20 version {cr20ver} (baseline ...00076.1...; seed flips)"
    for nm, exp in TLV5.items():
        got = hits((BTDIR / nm).read_bytes())
        assert got == exp, f"{nm} {got} != {exp}"
    print(f"TASK2 TLVx5 version blocks verbatim {TLV5}")
    for nm in BINS5:
        assert hits((BTDIR / nm).read_bytes()) == [], f"{nm} unexpected version hits"
    print("TASK2b BINsx5 (apnv10/11, crnv11/20/21) version-string hits=[] verbatim (repo NVMs carry no BTFM string; cf stock apnv11 BTFM.CHE.2.1.4 lane253)")
    assert (BTDIR / 'apbtfw11.tlv').read_bytes() == (BTDIR / 'crbtfw21.tlv').read_bytes()
    rome = [nm for nm in TLV5 if any(s.startswith('Rome') for _, s in TLV5[nm])]
    assert rome == ['apbtfw10.tlv', 'crbtfw11.tlv', 'crbtfw20.tlv']
    print("TASK3 Rome Patch fmt x3 verbatim (ap10@412, cr11@388, cr20@412); x0 in ap11/cr21 (2.1.5 drops Rome string); ap11==cr21 byte-identical")
    print("TASK4 FUZZ rng=random.Random(0xB254) mutated sys + BT fixtures x12 <=2s/case:")
    rng = random.Random(0xB254); cases = []
    sd = SYS.read_bytes(); hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    fx = (BTDIR / 'crbtfw20.tlv').read_bytes()[:8192]
    for i in range(6):
        m = bytearray(fx)
        for _ in range(rng.randrange(1, 7)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"bt-flip{i}", bytes(m), "bt"))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        c = census(raw) if kind == "sys" else hits(raw)
        el = time.monotonic() - ts
        assert el < 2.0
        print(f"  FUZZ {nm} len={len(data)} census->{len(c)} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/TLV5 verbatim")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: cr20 version pin\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
