#!/usr/bin/env python3
"""BLUETOOTHLANE321 harness: BTH0 ACPI<->INF consistency pinned + fuzz (stdlib).

Live scan run once outside fuzz (logs/phase-bluetoothlane321-apscan.log): dsl+INF parsed once (read-only).
Seed: --seed flips baud pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane321/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane321"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"; INF = BTDIR / "qcbtfmuart7150.inf"
DSL = ROOT / "acpi" / "merged9" / "a71-merged9.dsl"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE321-BTH0CONS-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}"); NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(d):
    n = set(NAME_RE.findall(d.decode("latin1")))
    for m in U16_RE.finditer(d): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {x for x in n if isinstance(x, str) and "." in x}
def bth0_block(dsl):
    i = next(n for n, l in enumerate(dsl) if "Device (BTH0)" in l)
    return dsl[i:i+21]

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    assert sorted(census(SYS.read_bytes())) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    dsl = DSL.read_text(errors="replace").splitlines()
    block = bth0_block(dsl)
    exp_baud = 115201 if flip_first else 115200
    m = re.search(r"UartSerialBusV2 \(0x([0-9A-Fa-f]+)", "\n".join(block))
    assert m and int(m.group(1), 16) == exp_baud, f"BTH0 _CRS baud {exp_baud} (baseline 0x1C200=115200; seed flips)"
    assert any('_HID, "QCOM1471"' in l for l in block)
    assert any(r"Alias (\_SB.PSUB, _SUB)" in l for l in block)
    assert any('Name (PSUB, "SEC07150")' in l for l in dsl)
    assert any(r"\_SB.UAR4" in l and "_DEP" in l for l in block)
    inf = INF.read_text(encoding="utf-16")
    assert sum(1 for l in inf.splitlines() if "DEV_1471" in l) == 5
    assert inf.count("SUBSYS_SEC07150") == 1 and "DefaultBaudRate,                   0x10001, 115200" in inf
    print("TASK2 BTH0<->INF consistency pinned: _HID QCOM1471 / _SUB=PSUB SEC07150 / _DEP{UAR4} / _CRS baud 0x1C200=115200 FlowControlHardware ->INFx5 DEV_1471, SUBSYS_SEC07150 x1, DefaultBaudRate 115200; no discrepancy, shared acpi/merged9 untouched")
    print("TASK3 FUZZ rng=random.Random(0xB321) mutated sys + dsl fixtures x12 <=2s/case:")
    rng = random.Random(0xB321); cases = []
    sd = SYS.read_bytes(); hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    fx = ("\n".join(block) + "\n").encode()
    for i in range(6):
        m = bytearray(fx)
        for _ in range(rng.randrange(1, 7)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"dsl-flip{i}", bytes(m), "dsl"))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        if kind == "sys": c = census(raw)
        else:
            mm = re.search(r"UartSerialBusV2 \(0x([0-9A-Fa-f]+)", raw.decode(errors="replace"))
            c = int(mm.group(1), 16) if mm else -1
        el = time.monotonic() - ts
        assert el < 2.0
        print(f"  FUZZ {nm} len={len(data)} census->{c} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/baud115200 verbatim; fixture positive {[int(re.search(r'UartSerialBusV2 .0x([0-9A-Fa-f]+)', chr(10).join(block)).group(1),16)]}")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: baud pin\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
