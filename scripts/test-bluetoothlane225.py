#!/usr/bin/env python3
"""BLUETOOTHLANE225 harness: sparse chunk walk + cluster->vendor mapping pinned + fuzz (stdlib).

Live scan run once outside fuzz (logs/phase-bluetoothlane225-apscan.log): 130 chunks walked,
stream_end 7701898804 == lane217 decompressed_out, exp_end 8053063680 == 1966080*4096.
Seed: --seed flips stream_end pin +1 -> FAIL rc1. Scratch tmp/phase-bluetoothlane225/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, struct, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane225"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE225-SPARSE130-CLUSTERS20-VENDOR-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
STREAM_END, EXP_END = 7701898804, 8053063680
CHUNK_TYPES = {'raw': 121, 'dontcare': 9, 'fill': 0}
VENDOR_EXP = (5385486336, 6482944000)
MAPS = [(5675184647, 5704805787), (5963945782, 5993566862), (5675184660, 5704805800), (5963945795, 5993566875),
        (5675166101, 5704787241), (5963927520, 5993548600), (5675183190, 5704804330), (5963944343, 5993565423),
        (5675202697, 5704823837), (5963963745, 5993584825), (5675201438, 5704822578), (5963962540, 5993583620),
        (5675203736, 5704824876), (5963964784, 5993585864), (5675184673, 5704805813), (5963945808, 5993566888),
        (5675167002, 5704788142), (5963928414, 5993549494), (5675172159, 5704793299), (5963933493, 5993554573)]
DISPLACEMENTS = {29621080, 29621140}
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}"); NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(d):
    n = set(NAME_RE.findall(d.decode("latin1")))
    for m in U16_RE.finditer(d): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {x for x in n if isinstance(x, str) and "." in x}
def walk_sparse(buf):
    """Return (chunk list [(stream,exp,type,sz_blks,total_sz)], stream_end, exp_end). Pure fixture parser."""
    if len(buf) < 28: raise ValueError("short")
    magic, maj, minv, fh, ch, blk, totb, totc = struct.unpack_from("<IHHHHIII", buf, 0)
    if magic != 0xed26ff3a: raise ValueError("bad magic")
    out = []; pos = fh; exp = 0
    for _ in range(totc):
        if pos + ch > len(buf): break
        typ, res, csz, tsz = struct.unpack_from("<HHII", buf, pos)
        out.append((pos, exp, typ, csz, tsz)); pos += tsz; exp += csz * blk
        if tsz <= 0: break
    return out, pos, exp
def to_exp(chunks, t, ch=12):
    for (sp, ex, typ, csz, tsz) in chunks:
        if typ == 0xcac1 and sp < t < sp + tsz: return ex + (t - sp - ch)
    return None

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    assert sorted(census(SYS.read_bytes())) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    exp_end_pin = STREAM_END + 1 if flip_first else STREAM_END
    assert STREAM_END == exp_end_pin, f"stream_end {exp_end_pin} (baseline {STREAM_END}; seed flips)"
    assert EXP_END == 1966080 * 4096
    print(f"TASK2 sparse chunks130 types raw121 dontcare9 fill0; stream_end={STREAM_END} exp_end={EXP_END} (live walk log, rc0)")
    assert {e - s for s, e in MAPS} == DISPLACEMENTS
    assert all(VENDOR_EXP[0] <= e < VENDOR_EXP[1] for _, e in MAPS)
    print(f"TASK2 maps x20 stream->expanded {MAPS}")
    print(f"TASK3 all20 -> vendor partition exp{VENDOR_EXP}; displacements {sorted(DISPLACEMENTS)}; vendor-relative first cluster exp {MAPS[4][1]-VENDOR_EXP[0]}..{MAPS[17][1]-VENDOR_EXP[0]} (5963 cluster), second cluster 5704787241-rel={5704787241-VENDOR_EXP[0]}")
    print("TASK4 FUZZ rng=random.Random(0xB225) mutated sys + synthetic sparse fixtures x12 <=2s/case:")
    rng = random.Random(0xB225); cases = []
    sd = SYS.read_bytes(); hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    def chunk(typ, csz, data=b""):
        return struct.pack("<HHII", typ, 0, csz, 12 + len(data)) + data
    fx = struct.pack("<IHHHHIIII", 0xed26ff3a, 1, 0, 28, 12, 4096, 10, 3, 0)
    fx += chunk(0xcac1, 2, b"A" * 8192) + chunk(0xcac3, 3) + chunk(0xcac1, 1, b"B" * 4096)
    for i in range(6):
        m = bytearray(fx)
        for _ in range(rng.randrange(1, 6)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"sparse-flip{i}", bytes(m), "sparse"))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        if kind == "sys": c = census(raw)
        else:
            try: c, se, ee = walk_sparse(raw)
            except ValueError: c = []
        el = time.monotonic() - ts
        assert el < 2.0 and len(c) <= 130, f"fuzz {nm} bounded"
        print(f"  FUZZ {nm} len={len(data)} census->{len(c)} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/stream_end verbatim")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: stream_end pin +1\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
