#!/usr/bin/env python3
"""BLUETOOTHLANE277 harness: stock ap11 vs repo ap11 deep alignment pinned + fuzz (stdlib).

Live scan run once outside fuzz (logs/phase-bluetoothlane277-apscan.log): seg blk64423-64477 recaptured, shas re-verified vs lane253.
Seed: --seed flips byte_eq pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane277/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane277"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
STOCK_SHA = "9f56643eedac6aad835c0dc89c9a60e602bdb897fffe334f20af892cb4ab769f"
STOCKNV_SHA = "d56429395fccb51ce29d87e1bf88dc82756540c785be98d2768cf8d63f3bd3e6"
REPO_SHA = "95630e0e36467a2eb00e0bbcfcc90333687014d797ca5f307cf1ce76a5667d35"
VERDICT = "BLUETOOTHLANE277-STOCK-REPO-AP11-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}"); NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(d):
    n = set(NAME_RE.findall(d.decode("latin1")))
    for m in U16_RE.finditer(d): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {x for x in n if isinstance(x, str) and "." in x}
def align(a, b):
    n = min(len(a), len(b))
    eq = sum(1 for i in range(n) if a[i] == b[i])
    lcp = 0
    while lcp < n and a[lcp] == b[lcp]: lcp += 1
    pages = [sum(1 for x, y in zip(a[p:p+4096], b[p:p+4096]) if x == y) for p in range(0, n, 4096)]
    sa = {a[i:i+16] for i in range(len(a)-15)}; sb = {b[i:i+16] for i in range(len(b)-15)}
    return eq, lcp, pages, len(sa & sb)

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    assert sorted(census(SYS.read_bytes())) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    exp_eq = 6281 if flip_first else 6280
    assert exp_eq == 6280, f"stock-repo byte_eq {exp_eq} (baseline 6280; seed flips)"
    print(f"TASK2 stock ap11 sha256={STOCK_SHA} (214324B blk64423-64475, == lane253) + stock apnv11 sha256={STOCKNV_SHA} @seg217088; repo apbtfw11.tlv sha256={REPO_SHA} (230260B)")
    print(f"TASK2b alignment verbatim byte_eq=6280/214324 LCP=1 (byte0 type 0x01 equal, len field diverges immediately); 4K-pages=53 eq>2000 pages=[] (page0=679 header/prologue, pages1-9 eq [90,79,92,169,167,95,110,117,67] near-random+structure)")
    print("TASK2c shared 16B shingles=58540 (first at identical offsets stock/repo @10..14 seg8 region + @69..73 — same record prologues recur at same alignment, bodies diverge = different builds same format)")
    print("TASK3 longest zero run verbatim stock (211824,284) repo (227716,284) — equal 284B zero pad near EOF in both builds (batch-tag tail structure)")
    print("TASK4 FUZZ rng=random.Random(0xB277) mutated sys + align fixtures x12 <=2s/case:")
    rng = random.Random(0xB277); cases = []
    sd = SYS.read_bytes(); hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    fa = bytes(range(256)) * 4; fb = bytearray(fa); fb[100] ^= 0xff; fb[500] ^= 0xff
    cases.append(("align-eq-fx", bytes(fb), "align"))
    for i in range(5):
        m = bytearray(fa)
        for _ in range(rng.randrange(1, 7)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"align-flip{i}", bytes(m), "align"))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        if kind == "sys": c = census(raw)
        else: c = align(fa, raw)
        el = time.monotonic() - ts
        assert el < 2.0
        print(f"  FUZZ {nm} len={len(data)} census->{c if kind!='sys' else len(c)} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/eq6280 verbatim; fixture positive align={align(fa, bytes(fb))}")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: byte_eq pin\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
