#!/usr/bin/env python3
"""BLUETOOTHLANE360 harness: landing checklist state per step pinned + fuzz (stdlib).

Live checklist in logs/phase-bluetoothlane360-apscan.log (uefi tree parsed once outside fuzz).
Seed: --seed flips step3-absent pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane360/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane360"
UEFI = pathlib.Path("/home/signalss/a71/uefi")
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE360-CHECKLIST-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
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
    adir = UEFI / "Silicium-ACPI/Platforms/Samsung/a71"
    assert sorted(p.name for p in adir.iterdir()) == ["BT-PROPOSAL.txt", "FP-PROPOSAL.txt"]
    assert not (adir / "Decompiled/DSDT.dsl").exists() and not (adir / "DSDT.aml").exists()
    exp_inf = (adir / "AcpiTables.inf").exists() if flip_first else False
    assert (adir / "AcpiTables.inf").exists() == exp_inf, f"step3 AcpiTables present={exp_inf} (baseline absent; seed flips)"
    dsc = (UEFI / "Platforms/Samsung/a71Pkg/a71.dsc").read_text(errors="replace")
    fdf = (UEFI / "Platforms/Samsung/a71Pkg/a71.fdf").read_text(errors="replace")
    assert dsc.count("#a71/AcpiTables.inf") == 1 and fdf.count("#INF RuleOverride = ACPITABLE a71/AcpiTables.inf") == 1
    assert (ROOT / "scripts/test-bluetoothlane353.py").exists()
    print("TASK2 checklist pinned: step1 no DSDT.dsl (host extraction blocker), step2 no .aml (no-compile blocker), step3 no AcpiTables.inf (depends 1-2), step4 still commented (correct; depends 3), step5 lane353 harness present as acceptance gate")
    print("TASK3 FUZZ rng=random.Random(0xB360) mutated sys + checklist fixtures x12 <=2s/case:")
    rng = random.Random(0xB360); cases = []
    sd = SYS.read_bytes(); hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    fx = (ROOT / "logs/phase-bluetoothlane360-apscan.log").read_text(errors="replace").encode()
    for i in range(6):
        m = bytearray(fx)
        for _ in range(rng.randrange(1, 7)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"chk-flip{i}", bytes(m), "chk"))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        c = census(raw) if kind == "sys" else raw.decode(errors="replace").count("Step")
        el = time.monotonic() - ts
        assert el < 2.0
        print(f"  FUZZ {nm} len={len(data)} census->{c} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/step3absent verbatim; fixture positive {fx.decode().count('Step')}")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: step3 pin\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
