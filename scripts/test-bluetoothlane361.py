#!/usr/bin/env python3
"""BLUETOOTHLANE361 harness: PSUB evidence pack table pinned + fuzz (stdlib).

Live table in logs/phase-bluetoothlane361-apscan.log (re-derived once outside fuzz).
Seed: --seed flips a71 PSUB pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane361/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane361"
UEFI = pathlib.Path("/home/signalss/a71/uefi")
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"; EXT = ROOT / "vendor/drivers/Extensions/Bluetooth/qcbtfmuart_ext7150.inf"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE361-PSUBPACK-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}"); NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(d):
    n = set(NAME_RE.findall(d.decode("latin1")))
    for m in U16_RE.finditer(d): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {x for x in n if isinstance(x, str) and "." in x}
def psub_hid(p):
    t = pathlib.Path(p).read_text(errors="replace")
    ps = re.search(r'Name \(PSUB, "(\w+)"\)', t).group(1)
    i = t.index("Device (BTH0)")
    hid = re.search(r'_HID, "(\w+)"', t[i:i + 200]).group(1)
    return ps, hid

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    assert sorted(census(SYS.read_bytes())) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    table = {
        "surya": psub_hid(UEFI / "Silicium-ACPI/Platforms/Xiaomi/surya/Decompiled/DSDT.dsl"),
        "a52sxq": psub_hid(UEFI / "Silicium-ACPI/Platforms/Samsung/a52sxq/Decompiled/DSDT.dsl"),
        "a71": psub_hid(ROOT / "acpi/merged9/a71-merged9.dsl"),
    }
    exp_a71 = ("SEC07151", "QCOM1471") if flip_first else ("SEC07150", "QCOM1471")
    assert table["surya"] == ("IDP07150", "QCOM1471") and table["a52sxq"] == ("IDP07280", "QCOM0A6B")
    assert table["a71"] == exp_a71, f"a71 PSUB {exp_a71[0]} (baseline SEC07150; seed flips)"
    prop = (UEFI / "Silicium-ACPI/Platforms/Samsung/a71/BT-PROPOSAL.txt").read_text(errors="replace")
    assert "SEC07150" in prop and "IDP07150" in prop
    for p in (BTDIR / "qcbtfmuart7150.inf", EXT):
        t = p.read_text(encoding="utf-16")
        assert t.count("SUBSYS_SEC07150") == 1 and t.count("SUBSYS_IDP07150") == 1, p.name
    print("TASK2 pack pinned: surya IDP07150/QCOM1471 template, a71 SEC07150/QCOM1471 target, a52sxq IDP07280/QCOM0A6B non-template; both SUBSYS in INF x1; SEC07150 only correct a71 value")
    print("TASK3 FUZZ rng=random.Random(0xB361) mutated sys + pack fixtures x12 <=2s/case:")
    rng = random.Random(0xB361); cases = []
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
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/psubSEC07150 verbatim; fixture positive {prop.count('SEC07150')}")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: a71 PSUB pin\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
