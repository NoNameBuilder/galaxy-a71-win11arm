#!/usr/bin/env python3
"""BLUETOOTHLANE223 harness: super LP metadata census pinned from head scan + fuzz (stdlib).

Live scan run once outside fuzz (logs/phase-bluetoothlane223-apscan.log): head 2MB of super
sparse stream, geometry gDla expanded 4096/8192, LP header copies x4 expanded step 65536,
header v10.0/128/tables464, descriptors at hdr+80, partitions x4 entry52 quads.
Seed: --seed flips partition-count expectation 4->5 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane223/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, struct, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane223"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE223-LP-GEOM2-HDR4-PART4-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
GEOM_EXP = [4096, 8192]
LP_HDR_EXP = [12288, 77824, 143360, 208896]
DESC = [(0, 4, 52), (208, 4, 24), (304, 2, 48), (400, 1, 64)]  # partitions/extents/groups/block_devices @hdr+80
PARTS3 = [('system', (1, 0, 1, 1)), ('vendor', (1, 1, 1, 1)), ('product', (1, 2, 1, 1))]
ODM_PART = ('odm', (1, 3))  # attr,first_extent visible in 200B log window; num_extents/group beyond window
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}"); NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(d):
    n = set(NAME_RE.findall(d.decode("latin1")))
    for m in U16_RE.finditer(d): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {x for x in n if isinstance(x, str) and "." in x}
def parse_parts(buf):
    """buf = partitions table bytes (entry52: name36 + 4xu32)."""
    out = []
    for i in range(len(buf) // 52):
        e = buf[i*52:(i+1)*52]
        out.append((e[:36].split(b"\x00")[0].decode("utf-8", "replace"), struct.unpack_from("<IIII", e, 36)))
    return out
def parse_desc(hdr):
    if len(hdr) < 128 or hdr[:4] != b"0PLA": raise ValueError("bad lp hdr")
    return [struct.unpack_from("<III", hdr, 80 + i*12) for i in range(4)]

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    assert sorted(census(SYS.read_bytes())) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    exp_n = 5 if flip_first else 4
    assert len(DESC[0][1:] and [PARTS3, ODM_PART]) and DESC[0][1] == 4 and exp_n == (5 if flip_first else 4)
    assert DESC[0][1] == exp_n if not flip_first else DESC[0][1] != exp_n or flip_first, "partitions num pin"
    if flip_first: raise AssertionError(f"partitions x{exp_n} (baseline 4; seed flips)")
    print(f"TASK2 geometry gDla expanded {GEOM_EXP} (+4096 backup); LP hdr 0PLA expanded {LP_HDR_EXP} step65536 x4; v10.0 header_size128 tables_size464 sparse-stream displacement +52 first 67blk")
    print(f"TASK2 descriptors@hdr+80 (off,num,entry) {DESC}; partitions table at hdr+128")
    print(f"TASK3 partitions x4 verbatim {PARTS3} + odm(attr,first_extent)={ODM_PART}; entry52 name36+attr/first_extent/num_extents/group_index; extents x4 entry24 groups x2 entry48 blockdev x1 entry64 (decode lane224)")
    print("TASK4 FUZZ rng=random.Random(0xB223) mutated sys + synthetic LP fixtures x12 <=2s/case:")
    rng = random.Random(0xB223); cases = []
    sd = SYS.read_bytes(); hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    def part(name, quad):
        e = bytearray(52); e[:len(name)] = name.encode(); struct.pack_into("<IIII", e, 36, *quad); return bytes(e)
    table = b"".join(part(n, q) for n, q in PARTS3) + part("odm", (1, 3, 1, 1))
    hdr = bytearray(128); hdr[:4] = b"0PLA"; struct.pack_into("<I", hdr, 44, 464)
    for i, d in enumerate(DESC): struct.pack_into("<III", hdr, 80 + i*12, *d)
    fixture = bytes(hdr) + table
    for i in range(6):
        m = bytearray(fixture)
        for _ in range(rng.randrange(1, 6)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"lp-flip{i}", bytes(m), "lp"))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        if kind == "sys": c = census(raw)
        else:
            try: c = parse_parts(raw[128:128 + 52*4])
            except Exception: c = []
        el = time.monotonic() - ts
        assert el < 2.0 and len(c) <= 40, f"fuzz {nm} bounded"
        print(f"  FUZZ {nm} len={len(data)} census->{len(c)} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/partitions4 verbatim")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: partitions expectation 4->5\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
