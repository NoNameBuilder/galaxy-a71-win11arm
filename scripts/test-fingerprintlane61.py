#!/usr/bin/env python3
"""FINGERPRINTLANE61 harness: a71 Mu FP proposal text vs sisters+merged9 (own-domain fix).
Created Silicium-ACPI/Platforms/Samsung/a71/FP-PROPOSAL.txt (text only, inert).
Pins verbatim: proposal tokens (SP07 target, Moorea list, shared FILE_GUID,
uncomment steps, non-goals); sisters FILE_GUID x3 identical; a71 dir holds
exactly FP-PROPOSAL.txt (no .inf/.aml wired plainly); merged9 SP07 block.
Fuzz Random(0xF161) mutated scratch proposal copies <=2s/case, baseline verbatim.
Seed --seed flips FILE_GUID expectation last digit -> FAIL rc1.
Scratch tmp/phase-fingerprintlane61/ only, removed all modes. No compiling."""
import hashlib, pathlib, random, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp/phase-fingerprintlane61"
UEFI = pathlib.Path("/home/signalss/a71/uefi")
A71DIR = UEFI/"Silicium-ACPI/Platforms/Samsung/a71"
PROP = A71DIR/"FP-PROPOSAL.txt"
VERDICT = "FINGERPRINTLANE61-MU-A71-FP-PROPOSAL-TEXT-UNWIRED"
GUID = "7E374E25-8E01-4FEE-87F2-390C23C606CD"

def check_live(flip=False):
    assert sorted(p.name for p in A71DIR.iterdir()) == ["FP-PROPOSAL.txt"], list(A71DIR.iterdir())
    prop = PROP.read_text()
    for tok in ["a71 FP ACPI NODE PROPOSAL (proposal text only, lane61; NOT wired, no .aml)",
                'Device (SP07) { _HID "QCOM140F", _UID 0x07', "Memory32Fixed 0x00A80000/0x4000",
                "Interrupt 385 (385 == 0x181)", "No child device under SP07",
                "FILE_GUID = 7E374E25-8E01-4FEE-87F2-390C23C606CD (shared x3)",
                "ASL|Moorea/APIC.aml", "CSRT, DBG2, FACP, FACS, GTDT, IORT, MCFG, PPTT (.aml each)",
                'Uncomment a71.dsc "#a71/AcpiTables.inf" -> "a71/AcpiTables.inf"',
                "inert .txt, unreferenced"]:
        assert tok in prop, tok
    print(f"TASK1 proposal verbatim present sha={hashlib.sha256(PROP.read_bytes()).hexdigest()[:8]}; a71/ holds FP-PROPOSAL.txt only (no .inf/.aml, unwired plainly)")
    exp_g = GUID[:-1] + "E" if flip else GUID
    for rel in ("Samsung/a52sxq/AcpiTables.inf", "Samsung/a52q/AcpiTables.inf", "Xiaomi/surya/AcpiTables.inf"):
        t = (UEFI/"Silicium-ACPI/Platforms"/rel).read_text()
        assert exp_g in t, (rel, "seed flips FILE_GUID last digit")
    sur = (UEFI/"Silicium-ACPI/Platforms/Xiaomi/surya/AcpiTables.inf").read_text()
    for tok in ("ASL|Moorea/APIC.aml", "ASL|Moorea/FACS.aml", "ASL|Moorea/PPTT.aml"):
        assert tok in sur
    print(f"TASK1 sister FILE_GUID verbatim x3 identical {GUID}; surya Moorea set (APIC..PPTT incl FACS) matches proposal Moorea list plainly")
    m9 = (ROOT/"acpi/merged9/a71-merged9.dsl").read_text(errors="ignore")
    j = m9.find("Device (SP07)"); blk = m9[j:j+700]
    assert '"QCOM140F"' in blk and "0x00A80000" in blk and "{ 385 }" in blk and "_UID, 0x07" in blk
    print("TASK1 merged9 SP07 target verbatim matches proposal target node plainly")
    print("TASK2 FUZZ rng=random.Random(0xF161) mutated scratch proposal copies x12 (6 trunc+6 flip), <=2s/case:")
    TMP.mkdir(parents=True, exist_ok=True)
    pb = PROP.read_bytes(); (TMP/"base.txt").write_bytes(pb)
    def cnt(bb): return bb.count(b"QCOM140F"), bb.count(b"Moorea")
    assert cnt(pb) == (4, 3), cnt(pb)
    print("  BASELINE verbatim proposal QCOM140F x4 Moorea x3")
    rng = random.Random(0xF161); cases = []
    for i in range(6): cases.append((f"trunc{i}", pb[:rng.randrange(200, len(pb))]))
    for i in range(6):
        mm = bytearray(pb)
        for _ in range(rng.randrange(1, 6)): mm[rng.randrange(len(mm))] ^= rng.randrange(1, 256)
        cases.append((f"flip{i}", bytes(mm)))
    assert len(cases) == 12
    t0 = time.monotonic()
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.txt"; cp.write_bytes(data); ts = time.monotonic()
        c = cnt(cp.read_bytes()); el = time.monotonic() - ts
        assert el < 2.0 and c[0] <= 6 and c[1] <= 8, f"fuzz {nm} bounded {c}"
        print(f"  FUZZ {nm} 140F->{c[0]} Moorea->{c[1]} (base(4,3)) ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline verbatim above")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    try:
        if "--seed" in sys.argv:
            TMP.mkdir(parents=True, exist_ok=True); (TMP/"seed.txt").write_text("mutated: FILE_GUID expectation\n")
            check_live(flip=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
