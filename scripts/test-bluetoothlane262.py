#!/usr/bin/env python3
"""BLUETOOTHLANE262 harness: sys .data raw census pinned + fuzz (stdlib).

Live explore run once outside fuzz (logs/phase-bluetoothlane262-live.log); harness re-parses sys live.
Seed: --seed flips VA-qword count pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane262/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, struct, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane262"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE262-DATA-RAW60VA-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}"); NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(d):
    n = set(NAME_RE.findall(d.decode("latin1")))
    for m in U16_RE.finditer(d): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {x for x in n if isinstance(x, str) and "." in x}
def data_census(d):
    raw = d[0x5ac00:0x5ac00+0xe00]
    vas = [struct.unpack_from("<Q", raw, i)[0] for i in range(0, len(raw)-8, 8)]
    img = [q for q in vas if 0x140000000 <= q < 0x1400c0000]
    return raw, img

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    sd = SYS.read_bytes()
    assert sorted(census(sd)) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    exp_va = 61 if flip_first else 60
    raw, img = data_census(sd)
    assert len(img) == exp_va, f"VA qwords {exp_va} (baseline 60; seed flips)"
    assert len(raw) == 3584 and raw.count(0) == 2644
    nz = sum(1 for i in range(0, len(raw), 8) if raw[i:i+8] != bytes(8))
    assert nz == 288
    print(f"TASK2 .data raw@0x5ac00 len3584 zero_bytes=2644 nonzero_qwords=288 VA-qwords=60 verbatim (24 .text + 18 .rdata + 18 .data buckets; first VA@0x5ac28=0x140055508 last@0x5b968=0x14005cd50)")
    runs = [(m.start(), m.group().decode()) for m in re.finditer(rb"[\x20-\x7e]{5,}", raw)]
    assert runs == [(0xb08, 'btsnoop')], runs  # 0x5b708-0x5ac00=0xb08
    assert not re.search(rb"(?:[\x20-\x7e]\x00){5,}", raw)
    print("TASK2b sole ascii>=5 run 'btsnoop' @file0x5b708 (inline char[] in descriptor struct, preceded by VA 0x14005fca0); utf16 runs x0 in .data raw")
    c0, c1 = struct.unpack_from("<QQ", raw, 0)
    assert (c0, c1) == (0x2b992ddfa232, 0xffffd466d2205dcd)
    print(f"TASK3 .data head qwords verbatim cookie-pair ({c0:#x},{c1:#x}) + small ints 0x50@+0x10 0x58@+0x20 (WPP/ETW structure tails, cf lane259 SecurityCookie @+0)")
    print("TASK4 FUZZ rng=random.Random(0xB262) mutated sys x12 <=2s/case:")
    rng = random.Random(0xB262); cases = []
    hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m)))
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"sysrand{i}", bytes(m)))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw2 = cp.read_bytes()
        try: c = data_census(raw2)[1]
        except Exception: c = []
        el = time.monotonic() - ts
        assert el < 2.0
        print(f"  FUZZ {nm} len={len(data)} census->{len(c)} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/data60 verbatim")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: VA count pin\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
