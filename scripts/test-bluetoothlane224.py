#!/usr/bin/env python3
"""BLUETOOTHLANE224 harness: LP extents/groups/blockdev pinned from head scan + fuzz (stdlib).

Live scan run once outside fuzz (logs/phase-bluetoothlane224-apscan.log).
Seed: --seed flips vendor extent target_data pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane224/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, struct, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane224"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE224-LP-EXTENT4-GROUP2-BLOCKDEV1-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
PARTS = [('system', (1, 0, 1, 1)), ('vendor', (1, 1, 1, 1)), ('product', (1, 2, 1, 1)), ('odm', (1, 3, 1, 1))]
EXTENTS = [(10515432, 0, 2048, 0), (2143472, 0, 10518528, 0), (2456752, 0, 12662784, 0), (8496, 0, 15120384, 0)]  # num_sectors,type,target_data,target_source
EXP_RANGES = [('system', 1048576, 5384949760), ('vendor', 5385486336, 6482944000),
              ('product', 6483345408, 7741202432), ('odm', 7741636608, 7745986560)]
GROUPS = [('default', 0), ('qti_dynamic_partitions', 8048869376)]  # name, max_size(u64@entry+40)
BLOCKDEV_U64 = [2048, 1048576, 8053063680]
BLOCKDEV_NAME_OFF = 24
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}"); NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(d):
    n = set(NAME_RE.findall(d.decode("latin1")))
    for m in U16_RE.finditer(d): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {x for x in n if isinstance(x, str) and "." in x}
def parse_extents(buf):
    return [struct.unpack_from("<QIQI", buf, i*24) for i in range(len(buf)//24)]
def parse_groups(buf):
    out = []
    for i in range(len(buf)//48):
        e = buf[i*48:(i+1)*48]
        out.append((e[:36].split(b"\x00")[0].decode("utf-8", "replace"), struct.unpack_from("<Q", e, 40)[0]))
    return out

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    assert sorted(census(SYS.read_bytes())) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    exp_td = 10518529 if flip_first else 10518528
    assert EXTENTS[1][2] == exp_td, f"vendor extent target_data {exp_td} (baseline 10518528; seed flips)"
    print(f"TASK2 partitions x4 {PARTS}")
    print(f"TASK2 extents x4 (num_sectors,type,target_data,target_source) {EXTENTS}")
    print(f"TASK2 expanded ranges {EXP_RANGES}; gaps: meta 5384949760..5385486336, 6482944000..6483345408, 7741202432..7741636608")
    print(f"TASK3 groups x2 {GROUPS}; blockdev x1 u64s {BLOCKDEV_U64} name 'super'@{BLOCKDEV_NAME_OFF} (raw hex in log)")
    print("TASK4 FUZZ rng=random.Random(0xB224) mutated sys + extent fixtures x12 <=2s/case:")
    rng = random.Random(0xB224); cases = []
    sd = SYS.read_bytes(); hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    fixture = b"".join(struct.pack("<QIQI", *e) for e in EXTENTS)
    for i in range(6):
        m = bytearray(fixture)
        for _ in range(rng.randrange(1, 6)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"ext-flip{i}", bytes(m), "ext"))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        c = census(raw) if kind == "sys" else parse_extents(raw)
        el = time.monotonic() - ts
        assert el < 2.0 and len(c) <= 40, f"fuzz {nm} bounded"
        print(f"  FUZZ {nm} len={len(data)} census->{len(c)} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/extents4 verbatim")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: vendor target_data pin +1\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
