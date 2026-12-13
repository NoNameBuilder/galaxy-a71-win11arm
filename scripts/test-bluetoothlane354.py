#!/usr/bin/env python3
"""BLUETOOTHLANE354 harness: BT-PROPOSAL.txt placement + inertness pinned + fuzz (stdlib).

Live placement in logs/phase-bluetoothlane354-apscan.log (uefi a71 dir, parsed once outside fuzz).
Seed: --seed flips proposal token pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane354/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane354"
UEFI = pathlib.Path("/home/signalss/a71/uefi")
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE354-BTPROPOSAL-FUZZ12"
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
    prop = UEFI / "Silicium-ACPI/Platforms/Samsung/a71/BT-PROPOSAL.txt"
    assert prop.exists()
    txt = prop.read_text(errors="replace")
    exp_guid = "7E374E25-8E01-4FEE-87F2-390C23C606CD" if not flip_first else "7E374E25-8E01-4FEE-87F2-390C23C606CE"
    assert exp_guid in txt, f"proposal GUID pin (baseline ...06CD; seed flips)"
    for tok in ("QCOM1471", "SEC07150", "IDP07150", "_STA 0x0F", "NOT wired"):
        assert tok in txt, tok
    dsc = (UEFI / "Platforms/Samsung/a71Pkg/a71.dsc").read_text(errors="replace")
    fdf = (UEFI / "Platforms/Samsung/a71Pkg/a71.fdf").read_text(errors="replace")
    assert "#a71/AcpiTables.inf" in dsc and "#INF RuleOverride = ACPITABLE a71/AcpiTables.inf" in fdf
    adir = prop.parent
    assert not (adir / "AcpiTables.inf").exists() and not (adir / "Decompiled/DSDT.dsl").exists()
    print("TASK2 proposal pinned: BT-PROPOSAL.txt present with QCOM1471/SEC07150/GUID/target tokens; dsc+fdf lines still commented; no AcpiTables/DSDT added -- inert, build output unchanged")
    print("TASK3 FUZZ rng=random.Random(0xB354) mutated sys + proposal fixtures x12 <=2s/case:")
    rng = random.Random(0xB354); cases = []
    sd = SYS.read_bytes(); hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    fx = txt.encode()
    for i in range(6):
        m = bytearray(fx)
        for _ in range(rng.randrange(1, 7)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"prop-flip{i}", bytes(m), "prop"))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        c = census(raw) if kind == "sys" else raw.decode(errors="replace").count("QCOM1471")
        el = time.monotonic() - ts
        assert el < 2.0
        print(f"  FUZZ {nm} len={len(data)} census->{c} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/guid06CD verbatim; fixture positive {txt.count('QCOM1471')}")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: proposal GUID pin\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
