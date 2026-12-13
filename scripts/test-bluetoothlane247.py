#!/usr/bin/env python3
"""BLUETOOTHLANE247 harness: vendor file digests vs .cat member hashes pinned + fuzz (stdlib).

Live explore run once outside fuzz (logs/phase-bluetoothlane247-live.log); harness searches
.cat live. Seed: --seed flips matched-count pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane247/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane247"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS, CAT = BTDIR / "qcbtfmuart7150.sys", BTDIR / "qcbtfmuart7150.cat"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
CAT_SHA, CAT_SIZE = "36b2d13cfd5847180f065c6213dbb2ac89b297f9443e8a2583aabae5eba4d00c", 19558
VERDICT = "BLUETOOTHLANE247-CATHASH-6MATCH-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
MATCH6 = {'apbtfw10.tlv': ([425, 661], [3286]), 'apnv10.bin': ([2221, 2453], [4368]),
          'crbtfw11.tlv': ([6159, 6395], [7556]), 'crbtfw20.tlv': ([6433, 6669], [4194]),
          'crnv11.bin': ([1781, 2013], [2676]), 'crnv20.bin': ([2847, 3079], [1610])}  # sha256 offs, sha1 offs
ABSENT7 = ['apbtfw11.tlv', 'apnv11.bin', 'crbtfw21.tlv', 'crnv21.bin', 'qcbtfmuart7150.inf', 'qcbtfmuart7150.sys', 'qcbtfmuart7150.cat']
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}"); NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(d):
    n = set(NAME_RE.findall(d.decode("latin1")))
    for m in U16_RE.finditer(d): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {x for x in n if isinstance(x, str) and "." in x}
def find_all(buf, needle):
    out = []; i = 0
    while True:
        i = buf.find(needle, i)
        if i < 0: break
        out.append(i); i += 1
    return out

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    assert sorted(census(SYS.read_bytes())) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    cat = CAT.read_bytes(); assert len(cat) == CAT_SIZE and sha(CAT) == CAT_SHA
    exp_match = 7 if flip_first else 6
    matched = []
    for nm, (o256, o1) in MATCH6.items():
        d = (BTDIR / nm).read_bytes()
        assert find_all(cat, hashlib.sha256(d).digest()) == o256, f"{nm} sha256 offs"
        assert find_all(cat, hashlib.sha1(d).digest()) == o1, f"{nm} sha1 offs"
        matched.append(nm)
    assert len(matched) == exp_match, f"CAT-matched files {exp_match} (baseline 6; seed flips)"
    print(f"TASK2 CAT-matched x6 verbatim offsets {MATCH6} (sha256 x2 + sha1 x1 each)")
    for nm in ABSENT7:
        d = (BTDIR / nm).read_bytes()
        assert find_all(cat, hashlib.sha256(d).digest()) == [] and find_all(cat, hashlib.sha1(d).digest()) == [], f"{nm} absent"
    print(f"TASK2b absent x7 verbatim {ABSENT7} (all .1-series firmware + 7150 inf/sys/cat; catalog is 8150 DEV_0571)")
    print("TASK3 repo .0-series firmware byte-identical to catalogued 8150 members; .1-series (ap11/apnv11/cr21/crnv21) content differs from catalog hashes -> 7150 re-spin not re-catalogued in shipped .cat")
    print("TASK4 FUZZ rng=random.Random(0xB247) mutated sys + cat fixtures x12 <=2s/case:")
    rng = random.Random(0xB247); cases = []
    sd = SYS.read_bytes(); hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    for i in range(6):
        m = bytearray(cat)
        for _ in range(rng.randrange(1, 7)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"cat-flip{i}", bytes(m), "cat"))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        if kind == "sys": c = census(raw)
        else: c = find_all(raw, hashlib.sha256((BTDIR / 'apbtfw10.tlv').read_bytes()).digest())
        el = time.monotonic() - ts
        assert el < 2.0 and len(c) <= 40
        print(f"  FUZZ {nm} len={len(data)} census->{len(c)} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/cat-offsets verbatim")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: matched-count pin\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
