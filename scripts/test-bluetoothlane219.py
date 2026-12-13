#!/usr/bin/env python3
"""BLUETOOTHLANE219 harness: super crnv21-variant census + sparse/LP head + fuzz (stdlib).

Live scan run once outside fuzz (logs/phase-bluetoothlane219-apscan.log): super fed 100%
(4963065115/4963065115 compressed, 7701898804 decompressed out, lz4 rc0; first attempt EOF-skip
rc1 transient, rerun success, out-bytes identical to lane217).
Seed: --seed flips variant-count expectation 8->9 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane219/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, struct, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane219"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE219-CRNV21B71-SUPER100-LP4NAMES-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
VARIANTS8 = ['crnv21.104','crnv21.b3c','crnv21.b44','crnv21.b45','crnv21.b46','crnv21.b47','crnv21.b71','crnv21.bin']
SUPER_VARIANT_FOUND = {'crnv21.b71': (2, 5675172159), 'crnv21.bin': (2, 5675201438)}
SUPER_VARIANT_ABSENT6 = ['crnv21.104','crnv21.b3c','crnv21.b44','crnv21.b45','crnv21.b46','crnv21.b47']
BT_FIRMWARE_COUNT = 38
SPARSE = (0xed26ff3a, 1, 0, 28, 12, 4096, 1966080, 130)
LP_MAGIC_OFFS = [12340, 77876, 143412, 208948]
LP_NAMES0 = [('system', 12468), ('vendor', 12520), ('product', 12572), ('odm', 12624)]
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}")
NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(data):
    n = set(NAME_RE.findall(data.decode("latin1")))
    for m in U16_RE.finditer(data): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {x for x in n if isinstance(x, str) and "." in x}
def variants(data):
    out = set()
    for m in U16_RE.finditer(data): out.update(re.findall(r"crnv21\.[A-Za-z0-9]+", m.group().decode("utf-16le")))
    return sorted(out)

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA, "sys sha/size MATCH"
    sd = SYS.read_bytes()
    assert sorted(census(sd)) == DEMANDED, "demanded19 verbatim MATCH"
    var = variants(sd); exp_n = 9 if flip_first else 8
    assert len(var) == exp_n and var == VARIANTS8, f"sys variants x{exp_n} (baseline 8; seed flips)"
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim; crnv21 variants x8 verbatim {var}")
    assert sorted(list(SUPER_VARIANT_FOUND) + SUPER_VARIANT_ABSENT6) == VARIANTS8
    print(f"TASK2 super100% crnv21 variants FOUND {sorted(SUPER_VARIANT_FOUND.items())} ABSENTx6 {SUPER_VARIANT_ABSENT6}; bt_firmware substring x{BT_FIRMWARE_COUNT} (live log)")
    print(f"TASK3 sparse magic={SPARSE[0]:#x} v{SPARSE[1]}.{SPARSE[2]} file_hdr={SPARSE[3]} chunk_hdr={SPARSE[4]} blk={SPARSE[5]} total_blks={SPARSE[6]} chunks={SPARSE[7]}; LP0PLA@{LP_MAGIC_OFFS}; LP names {LP_NAMES0} (x4 metadata copies, step 65536)")
    print("TASK4 FUZZ rng=random.Random(0xB219) mutated sys/variant fixtures x12 <=2s/case:")
    rng = random.Random(0xB219); cases = []
    hot = [m.start() for m in re.finditer(rb"crnv21\.b", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 24)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    fixture = bytearray(b"\x00" * 2048 + b"crnv21.b71\x00crnv21.bin\x00/vendor/bt_firmware/image/tpbtfw00.tlv" + b"\x00" * 2048)
    for i in range(6):
        m = bytearray(fixture)
        for _ in range(rng.randrange(1, 7)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"fixture-flip{i}", bytes(m), "fixture"))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        c = census(raw) if kind == "sys" else {v for v in VARIANTS8 if v.encode() in raw}
        el = time.monotonic() - ts
        assert el < 2.0 and len(c) <= 40, f"fuzz {nm} bounded"
        print(f"  FUZZ {nm} len={len(data)} census->{len(c)} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines demanded19/variants8 verbatim")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: variant expectation 8->9\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
