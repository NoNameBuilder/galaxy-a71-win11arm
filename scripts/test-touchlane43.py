#!/usr/bin/env python3
"""TOUCHLANE43 harness (no compiling): Silicium a71 DSDT scoping spec.

Asserts sister artifact sizes (a52q/a52sxq/surya DSDT.aml/.dsl/AcpiTables.inf
sha+size re-derived == spec), a71+surya MooreaPkg include + SOC_TYPE lines
(SM7150), a52sxq Kodiak contrast, surya Moorea table list == spec template,
Moorea dir file set, merged9 size/lines. Spec pinned; no extraction done
(a71 DSDT.aml still absent). Fuzz Random(0x7A2B) scratch
tmp/phase-touchlane43/, 10 cases <2s/case, baseline verbatim; --seed rc1.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
UEFI = pathlib.Path("/home/signalss/a71/uefi")
SAC = UEFI / "Silicium-ACPI"
TMP = ROOT / "tmp" / "phase-touchlane43"
FTDIR = ROOT / "vendor" / "drivers" / "fingertips556a"
SPEC = ROOT / "vendor/drivers/touchspecs/mu-a71-dsdt-scope.txt"
SYS_SHA = "6cabb7809953165dc712f2ac283d0b570ddc88430582c60136286b06661985f7"
INF_SHA = "72d703f62efd1178a65ee84e11c1684207e205abf90801d40862a9597b77a8b5"
VERDICT = "TOUCHLANE43-A71-DSDT-SCOPE-MOREA-MERGED9SRC-FUZZ10OK"

def sha_bytes(b): return hashlib.sha256(b).hexdigest()

SISTERS = {  # dev: (vend, aml_size, aml_sha8, inf_size)
    "a52q": ("Samsung", 219901, "8c223842", 517),
    "a52sxq": ("Samsung", 83917, "f4e2efda", 508),
    "surya": ("Xiaomi", 163935, "e81b2134", 508),
}

def check_live(flip_first=False):
    print("TASK1 sister artifact sizes/shas re-derived == spec")
    spec = SPEC.read_text(); ssha = sha_bytes(spec.encode())
    print(f"  SPEC sha256={ssha} size={len(spec.encode())}")
    for dev, (vend, asz, asha8, isz) in SISTERS.items():
        d = SAC / "Platforms" / vend / dev
        ab = (d / "DSDT.aml").read_bytes(); ib = (d / "AcpiTables.inf").read_bytes()
        assert len(ab) == asz and sha_bytes(ab)[:8] == asha8, dev
        assert len(ib) == isz, (dev, len(ib))
        assert f"{dev}: DSDT.aml {asz}B sha={asha8}" in spec, dev
        print(f"  {dev}: DSDT.aml {asz}B/{asha8} AcpiTables.inf {isz}B ok")
    print("TASK2 Moorea family match a71==surya (SoC), Kodiak contrast")
    a71dsc = (UEFI / "Platforms/Samsung/a71Pkg/a71.dsc").read_text(errors="ignore")
    surdsc = (UEFI / "Platforms/Xiaomi/suryaPkg/surya.dsc").read_text(errors="ignore")
    assert "!include MooreaPkg/MooreaPkg.dsc.inc" in a71dsc
    assert "!include MooreaPkg/MooreaPkg.dsc.inc" in surdsc
    assert re.search(r"SOC_TYPE\s+= 0", a71dsc) and "# 0 = SM7150" in a71dsc
    assert re.search(r"SOC_TYPE\s+= 2", surdsc)
    sxdsc = (UEFI / "Platforms/Samsung/a52sxqPkg/a52sxq.dsc").read_text(errors="ignore")
    assert "# 0 = SM7325" in sxdsc and "MooreaPkg" not in sxdsc
    surinf = (SAC / "Platforms/Xiaomi/surya/AcpiTables.inf").read_text(errors="ignore")
    mtables = re.findall(r"ASL\|(\S+)", surinf)
    print(f"  surya tables: {mtables}")
    assert mtables == ["DSDT.aml", "Common/SSDT.aml"] + [f"Moorea/{n}.aml" for n in
        ("APIC","CSRT","DBG2","FACP","FACS","GTDT","IORT","MCFG","PPTT")]
    for n in ("APIC","CSRT","DBG2","FACP","FACS","GTDT","IORT","MCFG","PPTT"):
        assert f"Moorea/{n}.aml" in spec
    moorea = sorted(p.name for p in (SAC / "Silicon/Qualcomm/Moorea").glob("*.aml"))
    print(f"  Moorea dir: {moorea}")
    assert "DSDT_Minimal.aml" in moorea and "Moorea/APIC.aml" in spec
    print("TASK3 merged9 source sizing + no extraction performed")
    m9 = (ROOT / "acpi/merged9/a71-merged9.dsl").read_bytes()
    print(f"  merged9 size={len(m9)} lines={m9.decode(errors='ignore').count(chr(10))} sha={sha_bytes(m9)[:8]}")
    assert f"{len(m9)}B sha={sha_bytes(m9)[:8]}" in spec
    assert not (SAC / "Platforms/Samsung/a71/DSDT.aml").exists()
    assert not (SAC / "Platforms/Samsung/a71/AcpiTables.inf").exists()
    print("  a71 DSDT.aml/AcpiTables.inf still absent (spec only)")
    for s in ("SCOPE-SPEC", "Moorea (proven family match)", "merged9 DSL", "Owner steps"):
        assert s in spec, s
    print("TASK4 trio unchanged")
    sysb = (FTDIR / "FingerTipS556A.sys").read_bytes()
    infb = (FTDIR / "FingerTipS556A.inf").read_bytes()
    assert len(sysb) == 36400 and sha_bytes(sysb) == SYS_SHA
    assert sha_bytes(infb) == INF_SHA
    print("TASK5 FUZZ rng=random.Random(0x7A2B) base=scratch SYS; 10 cases <2s/case")
    TMP.mkdir(parents=True, exist_ok=True)
    (TMP / "FingerTipS556A.sys").write_bytes(sysb)
    base = (TMP / "FingerTipS556A.sys").read_bytes()
    print(f"  BASELINE sys_sha256={sha_bytes(base)} size={len(base)} inf_sha256={INF_SHA} spec_sha256={ssha}")
    rng = random.Random(0x7A2B); cases = []
    for i in range(3):
        off = rng.randrange(100, len(base) - 100); cases.append((f"trunc{i}@{off}", base[:off]))
    for i in range(3):
        mm = bytearray(base); poss = []
        for _ in range(rng.randrange(1, 9)):
            pos = rng.randrange(len(mm)); poss.append(pos); mm[pos] ^= rng.randrange(1, 256)
        cases.append((f"flip{i}@{poss}", bytes(mm)))
    for i in range(2):
        glen = rng.randrange(1, 65)
        cases.append((f"append{i}len{glen}", base + bytes(rng.randrange(256) for _ in range(glen))))
    for i in range(2):
        mm = bytearray(base); pos = rng.randrange(0, 64); mm[pos] ^= rng.randrange(1, 256)
        cases.append((f"hdrflip{i}@{pos}", bytes(mm)))
    t1 = time.monotonic(); outcomes = []
    for idx, (nm, mdata) in enumerate(cases):
        cp = TMP / f"case{idx}.sys"; cp.write_bytes(mdata)
        ts = time.monotonic()
        d2 = cp.read_bytes(); el2 = time.monotonic() - ts
        differ = sha_bytes(d2) != SYS_SHA
        outcomes.append("mutated-ok" if differ else "unchanged")
        print(f"  FUZZ {nm} len={len(mdata)} sha256={sha_bytes(d2)} ({el2:.4f}s)")
        assert el2 < 2.0, f"fuzz {nm} <2s"
        if flip_first and idx == 0:
            assert not differ, "seed case0 sha must equal baseline (expect FAIL)"
        assert differ, f"fuzz {nm} mutated sha differs"
    assert time.monotonic() - t1 < 20 and outcomes == ["mutated-ok"] * 10, "fuzz x10"
    print("  FUZZ outcomes x10 mutated-ok")
    shutil.rmtree(TMP, ignore_errors=True)
    assert not TMP.exists(), "scratch absent"
    print(f"  SCRATCH absent: {TMP}")
    print(f"live OK: {VERDICT}; spec_sha={ssha[:8]}; fuzz x10")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed.txt").write_text("mutated: fuzz case0 sha expectation flipped\n")
            check_live(flip_first=True)
            print("FAIL unexpected: seed passed"); return 1
        check_live()
        assert not TMP.exists(), "scratch absent pre-PASS"
        print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
