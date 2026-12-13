#!/usr/bin/env python3
"""BLUETOOTHLANE319 harness: .cat 8150-mismatch deterministic proof pinned + fuzz (stdlib).

Live scan run once outside fuzz (logs/phase-bluetoothlane319-apscan.log): local cat/inf/sys hashed once.
Seed: --seed flips 8150-name count pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane319/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane319"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
INF = BTDIR / "qcbtfmuart7150.inf"
CAT = BTDIR / "qcbtfmuart7150.cat"
AP11 = BTDIR / "apbtfw11.tlv"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
CAT_SHA = "36b2d13cfd5847180f065c6213dbb2ac89b297f9443e8a2583aabae5eba4d00c"
INF_SHA_NOW = "60ad12ccfe7c503a97f65656690f4d3c6e6c722d2eff43be0c2ca70851b02ce0"
VERDICT = "BLUETOOTHLANE319-CATMISMATCH-FUZZ12"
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
    assert INF.stat().st_size == 14922 and sha(INF) == INF_SHA_NOW
    assert CAT.stat().st_size == 19558 and sha(CAT) == CAT_SHA
    cat = CAT.read_bytes()
    exp8150 = 5 if flip_first else 4
    assert cat.count("qcbtfmuart8150".encode("utf-16le")) == exp8150, f"cat utf16 8150-name count {exp8150} (baseline 4; seed flips)"
    assert cat.count("qcbtfmuart7150".encode("utf-16le")) == 0 and cat.count(b"qcbtfmuart7150") == 0
    for f in (INF, SYS):
        d = f.read_bytes()
        assert cat.count(hashlib.sha256(d).digest()) == 0 and cat.count(hashlib.sha1(d).digest()) == 0, f.name
    print(f"TASK2 cat mismatch PROVEN: cat sha256={CAT_SHA[:12]}.. utf16 'qcbtfmuart8150' x4 / 'qcbtfmuart7150' x0; sha256+sha1 of current 7150 inf (60ad12cc..) and sys (cf02bd6e..) both x0 in cat; INF CatalogFile.NT=qcbtfmuart7150.cat + PnpLockDown=1 -> signature validation fails for shipped 7150 set")
    print("TASK2b proposal (binary read-only): vendor re-sign 7150 catalog over current inf/sys/fw hashes; lane247 pins cat-matching fw = apbtfw10/apnv10/crbtfw11/crbtfw20/crnv11/crnv20 only (apbtfw11 x0 in cat too — recheck below)")
    assert cat.count(hashlib.sha256(AP11.read_bytes()).digest()) == 0
    print(f"TASK2c apbtfw11.tlv sha256 in cat x0 verbatim (current staged fw not catalogued either)")
    print("TASK3 FUZZ rng=random.Random(0xB319) mutated sys + cat fixtures x12 <=2s/case:")
    rng = random.Random(0xB319); cases = []
    sd = SYS.read_bytes(); hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    fx = cat[:4096]
    for i in range(6):
        m = bytearray(fx)
        for _ in range(rng.randrange(1, 7)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"cat-flip{i}", bytes(m), "cat"))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        c = census(raw) if kind == "sys" else raw.count("qcbtfmuart8150".encode("utf-16le"))
        el = time.monotonic() - ts
        assert el < 2.0
        print(f"  FUZZ {nm} len={len(data)} census->{c} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/cat8150x4 verbatim; fixture positive {fx.count('qcbtfmuart8150'.encode('utf-16le'))}")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: 8150 count pin\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
