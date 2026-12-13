#!/usr/bin/env python3
"""BLUETOOTHLANE339 harness: cherokee BTFM.CHE strings in staged fw pinned + fuzz (stdlib).

Live scan run once outside fuzz (logs/phase-bluetoothlane339-apscan.log): staged fw strings parsed once.
Seed: --seed flips CHE-count pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane339/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane339"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE339-CHEFWS-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
CHE5 = {"apbtfw10.tlv": "BTFM.CHE.2.0.0-00082-QCACHROMZ-1", "apbtfw11.tlv": "BTFM.CHE.2.1.5-00287-QCACHROMZ-1",
        "crbtfw11.tlv": "BTFM.CHE.1.1.0-00027-QCACHROM-1", "crbtfw20.tlv": "BTFM.CHE.2.0.0-00076.1-QCACHROM-16",
        "crbtfw21.tlv": "BTFM.CHE.2.1.5-00287-QCACHROMZ-1"}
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
    exp_n = 6 if flip_first else 5
    n_che = 0
    for name, build in CHE5.items():
        assert build.encode() in (BTDIR / name).read_bytes(), name
        n_che += 1
    assert n_che == exp_n, f"BTFM.CHE builds {exp_n} (baseline 5 verbatim; seed flips)"
    for name in ("apnv10.bin", "apnv11.bin", "crnv11.bin", "crnv20.bin", "crnv21.bin"):
        assert b"BTFM.CHE" not in (BTDIR / name).read_bytes(), name
    print("TASK2 cherokee evidence pinned: BTFM.CHE builds verbatim in ap10/ap11/cr11/cr20/cr21 TLVs (x5), NVM bins x0; CHE tag + stock soc=cherokee (lane238/326) + stock CHE.2.1.4 (lane253) ground lane329 cherokee slot pair crbtfw21/crnv21 in fw-internal evidence")
    print("TASK3 FUZZ rng=random.Random(0xB339) mutated sys + fw fixtures x12 <=2s/case:")
    rng = random.Random(0xB339); cases = []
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
        c = census(raw) if kind == "sys" else raw.count(b"BTFM.CHE")
        el = time.monotonic() - ts
        assert el < 2.0
        print(f"  FUZZ {nm} len={len(data)} census->{c} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/che5 verbatim; fixture positive {fx.count(b'BTFM.CHE')}")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: CHE count pin\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
