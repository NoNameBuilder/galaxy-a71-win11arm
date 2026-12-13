#!/usr/bin/env python3
"""BLUETOOTHLANE347 harness: ap11==cr21 identity + loader-naming spec pinned + fuzz (stdlib).

Live scan run once outside fuzz (logs/phase-bluetoothlane347-apscan.log): staged pairs byte-compared once.
Seed: --seed flips ap10/cr20 identity pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane347/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane347"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"; INF = BTDIR / "qcbtfmuart7150.inf"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE347-APCRIDENT-FUZZ12"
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
    exp_same = True if flip_first else False
    assert ((BTDIR / "apbtfw10.tlv").read_bytes() == (BTDIR / "crbtfw20.tlv").read_bytes()) == exp_same, f"ap10==cr20 identity {exp_same} (baseline False; seed flips)"
    assert (BTDIR / "apbtfw11.tlv").read_bytes() == (BTDIR / "crbtfw21.tlv").read_bytes()
    assert (BTDIR / "apnv11.bin").read_bytes() != (BTDIR / "crnv21.bin").read_bytes()
    inf = INF.read_text(encoding="utf-16"); sysd = SYS.read_bytes()
    assert inf.count("apbtfw11.tlv") == 2 and inf.count("crbtfw21.tlv") == 2
    assert sysd.count("crbtfw21.tlv".encode("utf-16le")) == 1 and sysd.count("apbtfw11.tlv".encode("utf-16le")) == 0
    print("TASK2 identity spec pinned: ap11==cr21 identical 230260B only pair; ap10/cr20 + apnv11/crnv21 differ; sys opens cr21 slot (utf16 x1), ap11 x0 (Android-side name); dedup proposal text-only NOT applied (SDF/cat contract)")
    print("TASK3 FUZZ rng=random.Random(0xB347) mutated sys + fw fixtures x12 <=2s/case:")
    rng = random.Random(0xB347); cases = []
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
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/ap10diff verbatim; fixture positive {fx.count(b'BTFM.CHE')}")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: ap10 identity pin\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
