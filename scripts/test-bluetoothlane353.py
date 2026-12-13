#!/usr/bin/env python3
"""BLUETOOTHLANE353 harness: Mu-Silicium a71 BT packaging gap vs surya pinned + fuzz (stdlib).

Live recon in logs/phase-bluetoothlane353-apscan.log (uefi tree read-only, parsed once outside fuzz).
Seed: --seed flips surya PSUB pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane353/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane353"
UEFI = pathlib.Path("/home/signalss/a71/uefi")
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE353-MURECON-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}"); NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(d):
    n = set(NAME_RE.findall(d.decode("latin1")))
    for m in U16_RE.finditer(d): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {x for x in n if isinstance(x, str) and "." in x}
def bth0_tokens(txt):
    i = txt.index("Device (BTH0)")
    j = txt.index("{", i); depth = 0; k = j
    while k < len(txt):
        if txt[k] == "{": depth += 1
        elif txt[k] == "}":
            depth -= 1
            if depth == 0: break
        k += 1
    body = txt[i:k]
    return sorted(re.findall(r"_[A-Z0-9]+|UartSerialBusV2|FlowControlHardware|QCOM[0-9A-F]+|\\\\_SB\.UAR\d|0x[0-9A-Fa-f]+", body))

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    assert sorted(census(SYS.read_bytes())) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    a71dsc = (UEFI / "Platforms/Samsung/a71Pkg/a71.dsc").read_text(errors="replace")
    assert "#a71/AcpiTables.inf" in a71dsc and "\n  a71/AcpiTables.inf" not in a71dsc
    assert "surya/AcpiTables.inf" in (UEFI / "Platforms/Xiaomi/suryaPkg/surya.dsc").read_text(errors="replace")
    sdir = UEFI / "Silicium-ACPI/Platforms/Samsung/a71"
    assert (sdir / "FP-PROPOSAL.txt").exists() and not (sdir / "Decompiled/DSDT.dsl").exists() and not (sdir / "AcpiTables.inf").exists()
    surya = (UEFI / "Silicium-ACPI/Platforms/Xiaomi/surya/Decompiled/DSDT.dsl").read_text(errors="replace")
    live = (ROOT / "acpi/merged9/a71-merged9.dsl").read_text(errors="replace")
    exp_psub = "IDP07151" if flip_first else "IDP07150"
    assert f'Name (PSUB, "{exp_psub}")' in surya, f"surya PSUB {exp_psub} (baseline IDP07150; seed flips)"
    assert 'Name (PSUB, "SEC07150")' in live
    assert set(bth0_tokens(surya)) == set(bth0_tokens(live)), "BTH0 token sets differ"
    print("TASK2 Mu-recon pinned: a71 AcpiTables.inf commented (a71.dsc L150) + Silicium-ACPI Samsung/a71 proposal-only (FP-PROPOSAL.txt x1, no DSDT/AcpiTables), surya active; BTH0 token sets surya==a71-live identical modulo PSUB IDP07150 vs SEC07150; packaging gap = proposal-only (AML build out of scope)")
    print("TASK3 FUZZ rng=random.Random(0xB353) mutated sys + dsc fixtures x12 <=2s/case:")
    rng = random.Random(0xB353); cases = []
    sd = SYS.read_bytes(); hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    fx = a71dsc.encode()
    for i in range(6):
        m = bytearray(fx)
        for _ in range(rng.randrange(1, 7)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"dsc-flip{i}", bytes(m), "dsc"))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        c = census(raw) if kind == "sys" else raw.decode(errors="replace").count("AcpiTables.inf")
        el = time.monotonic() - ts
        assert el < 2.0
        print(f"  FUZZ {nm} len={len(data)} census->{c} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/psubIDP07150 verbatim; fixture positive {a71dsc.count('AcpiTables.inf')}")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: surya PSUB pin\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
