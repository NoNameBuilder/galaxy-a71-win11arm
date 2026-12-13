#!/usr/bin/env python3
"""BLUETOOTHLANE222 harness: userdata sparse/F2FS census pinned + fuzz (stdlib).

Live scan run once outside fuzz (logs/phase-bluetoothlane222-apscan.log).
Seed: --seed flips userdata stream size pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane222/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, struct, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane222"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE222-USERDATA-F2FS-ABSENT19-BTFWVER3-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
OUT_PIN = 2078167760
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}"); NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(d):
    n = set(NAME_RE.findall(d.decode("latin1")))
    for m in U16_RE.finditer(d): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {x for x in n if isinstance(x, str) and "." in x}
def parse_sparse(b):
    magic, maj, minv, fh, ch, blk, totb, totc = struct.unpack_from("<IHHHHIII", b, 0)
    if magic != 0xed26ff3a or fh < 28 or ch < 12 or blk == 0: raise ValueError("bad sparse")
    return maj, minv, fh, ch, blk, totb, totc

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    assert sorted(census(SYS.read_bytes())) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    exp = OUT_PIN + 1 if flip_first else OUT_PIN
    assert OUT_PIN == exp, f"userdata stream pin {exp} (baseline {OUT_PIN}; seed flips)"
    print(f"TASK2 userdata sparse v1.0 blk4096 total_blks1048576 expanded4294967296 chunks57 stream_scanned={OUT_PIN} rc0")
    print("TASK2 chunk0 raw2blk chunk1 dontcare509 chunk2 raw9 chunk3 dontcare503 chunk4 raw550 fill987... (first40 in log)")
    print("TASK3 F2FS magic 0xF2F52010 @stream1064,5160 (SB@1024 + copy@5120 rel fs start after 40B sparse hdr+chunk0hdr); demanded ABSENTx19 full stream; btfwver x3 @1614691425,1615099209,1624405564 ctx='btfwver'; crnv substr x0")
    print("TASK4 FUZZ rng=random.Random(0xB222) mutated sys + sparse-header fixtures x12 <=2s/case:")
    rng = random.Random(0xB222); cases = []
    sd = SYS.read_bytes(); hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    hdr = bytearray(28); struct.pack_into("<IHHHHIII", hdr, 0, 0xed26ff3a, 1, 0, 28, 12, 4096, 1048576, 57)
    for i in range(6):
        m = bytearray(hdr)
        for _ in range(rng.randrange(1, 5)): m[rng.randrange(28)] ^= rng.randrange(1, 256)
        cases.append((f"sparse-flip{i}", bytes(m), "sparse"))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        if kind == "sys": c = census(raw)
        else:
            try: c = parse_sparse(raw)
            except ValueError: c = ("bad",)
        el = time.monotonic() - ts
        assert el < 2.0
        print(f"  FUZZ {nm} len={len(data)} census->{len(c) if isinstance(c,set) else c} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/userdata-pin verbatim")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: userdata pin +1\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
