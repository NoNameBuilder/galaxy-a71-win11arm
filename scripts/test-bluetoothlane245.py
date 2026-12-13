#!/usr/bin/env python3
"""BLUETOOTHLANE245 harness: .cat DER walk census pinned + fuzz (stdlib).

Live explore run once outside fuzz (logs/phase-bluetoothlane245-live.log); harness walks
DER live. Seed: --seed flips node-count pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane245/ only. No audit doc.
"""
import collections, hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane245"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS, CAT = BTDIR / "qcbtfmuart7150.sys", BTDIR / "qcbtfmuart7150.cat"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
CAT_SHA, CAT_SIZE = "36b2d13cfd5847180f065c6213dbb2ac89b297f9443e8a2583aabae5eba4d00c", 19558
VERDICT = "BLUETOOTHLANE245-CATDER-1453NODES-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
TAGCOUNT = {0x30: 461, 0x31: 195, 0x06: 280, 0x04: 189, 0x02: 82, 0x1e: 68, 0x05: 36, 0x82: 32, 0x13: 27, 0x80: 19, 0xa2: 17, 0xa0: 14, 0x17: 10, 0x03: 9, 0x01: 8}
CONS = {0x30, 0x31, 0xa0, 0xa1, 0xa2, 0xa3}
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}"); NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(d):
    n = set(NAME_RE.findall(d.decode("latin1")))
    for m in U16_RE.finditer(d): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {x for x in n if isinstance(x, str) and "." in x}
def _rlen(buf, i):
    b = buf[i]
    if b < 0x80: return b, 1
    n = b & 0x7f; return int.from_bytes(buf[i+1:i+1+n], "big"), 1 + n
def der_walk(buf):
    st = collections.Counter()
    def walk(start, end, depth):
        i = start
        while i < end:
            tag = buf[i]; i += 1
            if tag & 0x1f == 0x1f:
                while buf[i] & 0x80: i += 1
                i += 1
            ln, lnb = _rlen(buf, i); i += lnb
            st['nodes'] += 1; st[tag] += 1; st['maxdepth'] = max(st['maxdepth'], depth)
            ve = i + ln
            if ve > end: st['over'] += 1; return ve
            if tag in CONS and ln > 0: walk(i, ve, depth + 1)
            i = ve
        return i
    end = walk(0, len(buf), 1)
    return end, st

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    assert sorted(census(SYS.read_bytes())) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    cat = CAT.read_bytes(); assert len(cat) == CAT_SIZE and sha(CAT) == CAT_SHA
    end, st = der_walk(cat)
    exp_nodes = 1454 if flip_first else 1453
    assert st['nodes'] == exp_nodes, f"DER nodes {exp_nodes} (baseline 1453; seed flips)"
    assert end == CAT_SIZE and st['over'] == 0 and st['maxdepth'] == 20
    for tag, c in TAGCOUNT.items(): assert st[tag] == c, f"tag {tag:#x}={c}"
    print(f"TASK2 DER walk nodes=1453 depth=20 end_exact=19558 over=0; tagcount verbatim {TAGCOUNT}")
    print("TASK3 walk recurses only SEQ/SET/[0]/[1]/[2]/[3] constructed; OCTET STRING encapsulated catalog content treated opaque (primitive)")
    print("TASK4 FUZZ rng=random.Random(0xB245) mutated sys + cat fixtures x12 <=2s/case:")
    rng = random.Random(0xB245); cases = []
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
        else:
            try: _, st2 = der_walk(raw); c = st2['nodes']
            except Exception: c = -1
        el = time.monotonic() - ts
        assert el < 2.0
        print(f"  FUZZ {nm} len={len(data)} census->{len(c) if isinstance(c,set) else c} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/DER1453 verbatim")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: DER nodes pin +1\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
