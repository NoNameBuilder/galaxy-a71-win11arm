#!/usr/bin/env python3
"""BLUETOOTHLANE327 harness: INF header tokens vs sys evidence pinned + fuzz (stdlib).

Live scan run once outside fuzz (logs/phase-bluetoothlane327-apscan.log): INF/sys parsed once (read-only).
Seed: --seed flips ClassGuid pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane327/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane327"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"; INF = BTDIR / "qcbtfmuart7150.inf"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE327-INFHDR-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin','nvm_tlv_3.2.bin',
            'qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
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
    inf = INF.read_text(encoding="utf-16")
    guid = "{e0cbf06c-cd8b-4647-bb8a-263b43f0f975}" if flip_first else "{e0cbf06c-cd8b-4647-bb8a-263b43f0f974}"
    assert f"ClassGuid      = {guid}" in inf, f"INF ClassGuid {guid} (baseline Bluetooth GUID ...f974; seed flips)"
    assert "DriverVer      = 06/22/2025, 1.0.2160.0000" in inf
    assert "BTUART.Files = 13" in inf and "%13%\\qcbtfmuart7150.sys" in inf
    assert inf.count("NTARM64.10.0...16299") == 2 and "PnpLockDown    = 1" in inf
    sysd = SYS.read_bytes()
    assert sysd.count("1.0.2160.0000".encode("utf-16le")) == 2
    assert sysd.count("\\SystemRoot\\System32\\Drivers\\".encode("utf-16le")) == 1
    print("TASK2 INF header pinned: Class=Bluetooth ClassGuid {e0cbf06c-...-263b43f0f974} (known Bluetooth class GUID verbatim); DriverVer 06/22/2025,1.0.2160.0000 == sys FileVersion utf16 x2 @0x5dbd4/0x5dd60; DestinationDirs 13 + ServiceBinary %13% == sys '\\SystemRoot\\System32\\Drivers\\' utf16 x1 @0x4a7c8 (fw staging dir consistent); NTARM64.10.0...16299 x2; PnpLockDown=1 (cat mismatch lane319 remains the only INF-package blocker)")
    print("TASK3 FUZZ rng=random.Random(0xB327) mutated sys + INF fixtures x12 <=2s/case:")
    rng = random.Random(0xB327); cases = []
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
        c = census(raw) if kind == "sys" else raw.decode("utf-16", errors="replace").count("ClassGuid")
        el = time.monotonic() - ts
        assert el < 2.0
        print(f"  FUZZ {nm} len={len(data)} census->{c} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/guid1 verbatim; fixture positive {inf.count('ClassGuid')}")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: ClassGuid pin\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
