#!/usr/bin/env python3
"""BLUETOOTHLANE343 harness: staged CHE.2.1.5 vs stock CHE.2.1.4 prefix pinned + fuzz (stdlib).

Live evidence: staged files (local) + lane253 pass-log token (on disk). No AP re-stream this lane.
Seed: --seed flips stock-prefix pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane343/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane343"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE343-STOCKCHE-FUZZ12"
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
    stock_tok = "BTFM.CHE.2.1.5.c7-00" if flip_first else "BTFM.CHE.2.1.4.c7-00"
    l253 = (ROOT / "logs" / "phase-bluetoothlane253-pass.log").read_text(errors="replace")
    assert stock_tok in l253, f"stock prefix {stock_tok} (baseline CHE.2.1.4.c7-00 lane253; seed flips)"
    assert b"BTFM.CHE.2.1.5-00287-QCACHROMZ-1" in (BTDIR / "apbtfw11.tlv").read_bytes()
    assert (BTDIR / "apbtfw11.tlv").stat().st_size == 230260 and (BTDIR / "crbtfw21.tlv").stat().st_size == 230260
    print("TASK2 stock-vs-staged pinned: stock prefix 'BTFM.CHE.2.1.4.c7-00' verbatim lane253 log (20-char window only, full string unclaimed, AP not re-streamed); staged ap11/cr21 full 'BTFM.CHE.2.1.5-00287-QCACHROMZ-1' 230260B both; same CHE family, staged one minor ahead, bodies differ (lane253 eq6278/214320)")
    print("TASK3 FUZZ rng=random.Random(0xB343) mutated sys + fw fixtures x12 <=2s/case:")
    rng = random.Random(0xB343); cases = []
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
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/stockCHE214 verbatim; fixture positive {fx.count(b'BTFM.CHE')}")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: stock CHE pin\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
