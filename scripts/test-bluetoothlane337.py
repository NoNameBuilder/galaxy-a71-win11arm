#!/usr/bin/env python3
"""BLUETOOTHLANE337 harness: CAT regen spec v2 (satellites) pinned + fuzz (stdlib).

Live scan run once outside fuzz (logs/phase-bluetoothlane337-apscan.log): satellite cats enumerated once.
Seed: --seed flips ext HWID-count pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane337/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane337"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
EXTCAT = ROOT / "vendor" / "drivers" / "Extensions" / "Bluetooth" / "qcbtfmuart_ext7150.cat"
ADDCAT = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "AddVSCRegistry" / "qcbtaddvscregistry7150.cat"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE337-CATSPEC2-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}"); NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(d):
    n = set(NAME_RE.findall(d.decode("latin1")))
    for m in U16_RE.finditer(d): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {x for x in n if isinstance(x, str) and "." in x}
def cstrs(cat): return [r.decode("utf-16le") for r in re.findall(rb"(?:[\x20-\x7e]\x00){5,}", cat)]

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    assert sorted(census(SYS.read_bytes())) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    es = cstrs(EXTCAT.read_bytes()); ads = cstrs(ADDCAT.read_bytes())
    exp_h = 11 if flip_first else 10
    eh = [s for s in es if s.startswith("acpi\\ven_qcom&dev_0871")]
    assert len(eh) == exp_h, f"ext.cat DEV_0871 HWIDs {exp_h} (baseline 10; seed flips)"
    assert es.count("qcbtfmuart_ext7180.inf") == 2 and es.count("2:10.0") == 2 and es.count("_v100_ARM64_21H2,_v100_ARM64_22H2") == 1
    assert ads.count("qcbtaddvscregistry8150.inf") == 2 and ads.count("qca_shb\\uart_h4_che") == 1 and ads.count("systembusqc\\smd_bt") == 1
    assert ads.count("2:6.3,2:10.0") == 2 and ads.count("_v63_ARM,_v100_ARM64_RS3") == 1
    print("TASK2 spec-v2 pinned: ext.cat member ext7180x2 HWIDx10 DEV_0871/*7180 OSAttr '2:10.0'x2 CDF 21H2/22H2; addvsc.cat member 8150x2 HWIDs uart_h4_che+smd_bt (chip-agnostic, unchanged by regen) OSAttr+CDF as lane330. Regen swaps member hashes (+ext HWIDs->DEV_1471x5 lane333); v2 completes lane330 base spec, all 3 cats wrong-chip")
    print("TASK3 FUZZ rng=random.Random(0xB337) mutated sys + cat fixtures x12 <=2s/case:")
    rng = random.Random(0xB337); cases = []
    sd = SYS.read_bytes(); hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    fx = EXTCAT.read_bytes()[:8192]
    for i in range(6):
        m = bytearray(fx)
        for _ in range(rng.randrange(1, 7)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"cat-flip{i}", bytes(m), "cat"))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        c = census(raw) if kind == "sys" else len(cstrs(raw))
        el = time.monotonic() - ts
        assert el < 2.0
        print(f"  FUZZ {nm} len={len(data)} census->{c} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/extHWID10 verbatim; fixture positive {len(cstrs(fx))}")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: ext HWID pin\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
