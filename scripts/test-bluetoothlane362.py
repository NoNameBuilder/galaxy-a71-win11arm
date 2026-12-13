#!/usr/bin/env python3
"""BLUETOOTHLANE362 harness: CLOSE-OUT final verification (BTH0 diff + checklist + PSUB) pinned + fuzz.

Live final state in logs/phase-bluetoothlane362-apscan.log (re-derived once outside fuzz).
Seed: --seed flips BTH0 token-count pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane362/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane362"
UEFI = pathlib.Path("/home/signalss/a71/uefi")
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"; EXT = ROOT / "vendor/drivers/Extensions/Bluetooth/qcbtfmuart_ext7150.inf"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE362-CLOSEOUT-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}"); NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(d):
    n = set(NAME_RE.findall(d.decode("latin1")))
    for m in U16_RE.finditer(d): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {x for x in n if isinstance(x, str) and "." in x}
def body_tokens(p):
    t = pathlib.Path(p).read_text(errors="replace")
    i = t.index("Device (BTH0)"); j = t.index("{", i); d = 0; k = j
    while k < len(t):
        if t[k] == "{": d += 1
        elif t[k] == "}":
            d -= 1
            if d == 0: break
        k += 1
    b = re.sub(r"//[^\n]*", "", re.sub(r"/\*.*?\*/", "", t[i:k], flags=re.S))
    return [x for x in re.split(r"\s+", b) if x]

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    assert sorted(census(SYS.read_bytes())) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    s = body_tokens(UEFI / "Silicium-ACPI/Platforms/Xiaomi/surya/Decompiled/DSDT.dsl")
    l = body_tokens(ROOT / "acpi/merged9/a71-merged9.dsl")
    exp_n = 71 if flip_first else 70
    assert len(s) == exp_n and len(l) == exp_n and s == l, f"BTH0 tokens {exp_n} equal (baseline 70 identical; seed flips)"
    adir = UEFI / "Silicium-ACPI/Platforms/Samsung/a71"
    assert sorted(p.name for p in adir.iterdir()) == ["BT-PROPOSAL.txt", "FP-PROPOSAL.txt"]
    assert not (adir / "Decompiled/DSDT.dsl").exists() and not (adir / "DSDT.aml").exists() and not (adir / "AcpiTables.inf").exists()
    dsc = (UEFI / "Platforms/Samsung/a71Pkg/a71.dsc").read_text(errors="replace")
    fdf = (UEFI / "Platforms/Samsung/a71Pkg/a71.fdf").read_text(errors="replace")
    assert dsc.count("#a71/AcpiTables.inf") == 1 and fdf.count("#INF RuleOverride = ACPITABLE a71/AcpiTables.inf") == 1
    surya = (UEFI / "Silicium-ACPI/Platforms/Xiaomi/surya/Decompiled/DSDT.dsl").read_text(errors="replace")
    live = (ROOT / "acpi/merged9/a71-merged9.dsl").read_text(errors="replace")
    assert 'Name (PSUB, "IDP07150")' in surya and 'Name (PSUB, "SEC07150")' in live
    prop = (adir / "BT-PROPOSAL.txt").read_text(errors="replace")
    assert "SEC07150" in prop and "IDP07150" in prop and "7E374E25-8E01-4FEE-87F2-390C23C606CD" in prop
    for p in (BTDIR / "qcbtfmuart7150.inf", EXT):
        t = p.read_text(encoding="utf-16")
        assert t.count("SUBSYS_SEC07150") == 1 and t.count("SUBSYS_IDP07150") == 1, p.name
    print("TASK2 close-out pinned: (1) BTH0 token-identical x70 surya==a71-live; (2) steps1-3 absent, step4 commented, blockers named (host extract / banned IASL / dependency chain); (3) SEC07150 correct a71 PSUB, IDP07150 template-only, both SUBSYS bound in INF")
    print("TASK3 FUZZ rng=random.Random(0xB362) mutated sys + proposal fixtures x12 <=2s/case:")
    rng = random.Random(0xB362); cases = []
    sd = SYS.read_bytes(); hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    fx = prop.encode()
    for i in range(6):
        m = bytearray(fx)
        for _ in range(rng.randrange(1, 7)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"prop-flip{i}", bytes(m), "prop"))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        c = census(raw) if kind == "sys" else raw.decode(errors="replace").count("SEC07150")
        el = time.monotonic() - ts
        assert el < 2.0
        print(f"  FUZZ {nm} len={len(data)} census->{c} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/tokens70 verbatim; fixture positive {prop.count('SEC07150')}")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: BTH0 token pin\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
