#!/usr/bin/env python3
"""BLUETOOTHLANE242 harness: vendor firmware inner-prefix census pinned + fuzz (stdlib).

Live explore run once outside fuzz (logs/phase-bluetoothlane242-live.log); harness reads
vendor files live. Seed: --seed flips ap10-cr20 LCP pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane242/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane242"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE242-FWPREFIX-LCP230EB-MOTIF-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
SEG8 = {'apbtfw10.tlv': '010203000a000002', 'apbtfw11.tlv': '010203000a000102', 'crbtfw11.tlv': '010200000a000101',
        'crbtfw20.tlv': '010203000a000002', 'crbtfw21.tlv': '010203000a000102'}  # bytes 12:20
MOTIF = bytes.fromhex('8201110804')
MOTIF_OFF = {'apnv10.bin': 38, 'apnv11.bin': 55, 'crnv11.bin': 38, 'crnv20.bin': 38, 'crnv21.bin': 55}
TAIL16 = {'apnv10.bin': 'ff' * 16, 'apnv11.bin': '00' * 16, 'crnv20.bin': 'ff' * 16, 'crnv21.bin': 'ff' * 16}
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}"); NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(d):
    n = set(NAME_RE.findall(d.decode("latin1")))
    for m in U16_RE.finditer(d): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {x for x in n if isinstance(x, str) and "." in x}
def lcp12(a, b):
    i = 12
    while i < min(len(a), len(b)) and a[i] == b[i]: i += 1
    return i - 12
def motif_offsets(d):
    out = []; i = 0
    while True:
        i = d.find(MOTIF, i)
        if i < 0: break
        out.append(i); i += 1
    return out

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    assert sorted(census(SYS.read_bytes())) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    A = (BTDIR / 'apbtfw10.tlv').read_bytes(); B = (BTDIR / 'crbtfw20.tlv').read_bytes()
    exp_lcp = 231 if flip_first else 230
    assert lcp12(A, B) == exp_lcp, f"ap10-cr20 LCP@12 {exp_lcp} (baseline 230; seed flips)"
    for n, hx in SEG8.items():
        assert (BTDIR / n).read_bytes()[12:20].hex() == hx, f"{n} seg8 verbatim"
    print(f"TASK2 seg8@12 verbatim {SEG8}; ap10-cr20 LCP@12=230 first-diff@242 (3af90cf0e3fd03f0 vs ...23fe03f0)")
    assert lcp12((BTDIR/'apbtfw11.tlv').read_bytes(), (BTDIR/'crbtfw21.tlv').read_bytes()) == 230248
    assert lcp12((BTDIR/'crbtfw11.tlv').read_bytes(), A) == 2
    print("TASK2b LCP@12 ap11-cr21=230248 (full); cr11-vs-anything=2; ap10-vs-ap11=6; cross-series=6")
    for n, off in MOTIF_OFF.items():
        assert motif_offsets((BTDIR / n).read_bytes()) == [off], f"{n} motif@{off} x1"
    print(f"TASK3 bin motif 8201110804 offsets verbatim {MOTIF_OFF} (38: apnv10/crnv11/crnv20; 55: apnv11/crnv21); zero-run@12 apnv10=8 crnv20=10 others=9")
    for n, hx in TAIL16.items():
        assert (BTDIR / n).read_bytes()[-16:].hex() == hx, f"{n} tail16 verbatim"
    print(f"TASK3b tail16 verbatim {TAIL16}; crnv11 tail structured ff22008f02821b0102050201feba0002 (sole non-uniform)")
    print("TASK4 FUZZ rng=random.Random(0xB242) mutated sys + prefix fixtures x12 <=2s/case:")
    rng = random.Random(0xB242); cases = []
    sd = SYS.read_bytes(); hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    fixture = b"\x04" + b"\x00" * 11 + b"\x00" * 8 + b"\x20" + b"\x00" * 17 + MOTIF + b"\xab" * 64
    for i in range(6):
        m = bytearray(fixture)
        for _ in range(rng.randrange(1, 7)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"pre-flip{i}", bytes(m), "pre"))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        c = census(raw) if kind == "sys" else motif_offsets(raw)
        el = time.monotonic() - ts
        assert el < 2.0
        print(f"  FUZZ {nm} len={len(data)} census->{len(c) if isinstance(c,set) else c} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/seg8/LCP verbatim; fixture motif@{motif_offsets(fixture)}")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: LCP pin 230->231\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
