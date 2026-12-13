#!/usr/bin/env python3
"""BLUETOOTHLANE338 harness: satellite/base key completeness vs sys pinned + fuzz (stdlib).

Live scan run once outside fuzz (logs/phase-bluetoothlane338-apscan.log): INFs+sys parsed once.
Seed: --seed flips NVMTAG36 count pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane338/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane338"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"; INF = BTDIR / "qcbtfmuart7150.inf"
ADD = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "AddVSCRegistry" / "qcbtaddvscregistry7150.inf"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE338-KEYCOMPLETE-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
TAGCOUNT = {'36': 2, '83': 2, '192': 1, '200': 1, '6': 2, '64': 1}
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}"); NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(d):
    n = set(NAME_RE.findall(d.decode("latin1")))
    for m in U16_RE.finditer(d): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {x for x in n if isinstance(x, str) and "." in x}

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    assert sorted(census(SYS.read_bytes())) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    sysd = SYS.read_bytes()
    exp36 = 3 if flip_first else 2
    assert sysd.count(b"N\x00V\x00M\x00T\x00A\x00G\x003\x006\x00") == exp36, f"NVMTAG36 utf16 count {exp36} (baseline 2; seed flips)"
    for t, cn in TAGCOUNT.items():
        assert sysd.count(("NVMTAG" + t).encode("utf-16le")) == cn, t
    assert sysd.count("DeviceCharacteristics".encode("utf-16le")) == 0
    assert sysd.count("VsMsftOpCode".encode("utf-16le")) == 0 and sysd.count(b"VsMsftOpCode") == 0
    inf = INF.read_text(encoding="utf-16"); add = ADD.read_text(encoding="utf-16")
    assert sorted(set(re.findall(r"HKR,, ([A-Za-z]+),", inf))) == ["DeviceCharacteristics", "Security"]
    assert "VsMsftOpCode" in add
    print("TASK2 completeness pinned: NVMTAG sys utf16 counts verbatim 36x2 83x2 192x1 200x1 6x2 64x1; base DeviceCharacteristics/Security + AddVSC VsMsftOpCode sys x0 both encodings -- OS/bth.inf-consumed keys, absence expected, no fix")
    print("TASK3 FUZZ rng=random.Random(0xB338) mutated sys + INF fixtures x12 <=2s/case:")
    rng = random.Random(0xB338); cases = []
    sd = SYS.read_bytes(); hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    fx = INF.read_bytes()
    for i in range(6):
        m = bytearray(fx)
        for _ in range(rng.randrange(1, 7)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"inf-flip{i}", bytes(m), "inf"))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        c = census(raw) if kind == "sys" else raw.decode("utf-16", errors="replace").count("HKR,,")
        el = time.monotonic() - ts
        assert el < 2.0
        print(f"  FUZZ {nm} len={len(data)} census->{c} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/tag36x2 verbatim; fixture positive {inf.count('HKR,,')}")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: NVMTAG36 pin\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
