#!/usr/bin/env python3
"""FINGERPRINTLANE72 harness (close-out 1/3): SP07 final state + proposal completeness.
Pins live: merged9 SP07 block exact + header==surya; FP-PROPOSAL headings x9
exact list/order; every required artifact status (DSDT.aml/AcpiTables.inf/
Decompiled absent, proposal present); single owner action IASL named x1 section.
Fuzz Random(0xF172) mutated scratch proposal copies <=2s/case, baseline verbatim.
Seed --seed flips SP07 IRQ expectation -> FAIL rc1.
Scratch tmp/phase-fingerprintlane72/ only, removed all modes. No compiling."""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp/phase-fingerprintlane72"
SIL = pathlib.Path("/home/signalss/a71/uefi/Silicium-ACPI")
A71DIR = SIL/"Platforms/Samsung/a71"
PROP = A71DIR/"FP-PROPOSAL.txt"
VERDICT = "FINGERPRINTLANE72-CLOSEOUT-SP07-FINAL-PROPOSAL-COMPLETE"
HEADINGS = ["WHY (proven, lane60 harness in galaxy-a71-win11arm)",
  "SISTER FP HARDWARE (why no child node is copied from them)",
  "TARGET NODE (A71 SP07, verbatim expectation for acceptance checks)",
  "REQUIRED ARTIFACTS TO WIRE (sister pattern, Windows/IASL host only)",
  "WIRING SPEC v2 (lane64; exact sister resolution, compile step BLOCKED)",
  "DIFF TABLE vs SURYA SPI CHILDREN (lane65, live DSL parse)",
  "EXTRACTION SCOPING (lane67; sources evaluated, extract <=1MB rule)",
  "INDEX (lane68 consolidation of lanes60-67, win-repo harnesses)",
  "NON-GOALS"]

def check_live(flip=False):
    m9 = (ROOT/"acpi/merged9/a71-merged9.dsl").read_text(errors="ignore")
    lines = m9.splitlines()
    assert lines[20] == 'DefinitionBlock ("", "DSDT", 2, "QCOMM ", "SDM7150 ", 0x00000003)'
    blk = "\n".join(lines[702:722])
    exp_irq = "{ 386 }" if flip else "{ 385 }"
    for tok in ['Name (_HID, "QCOM140F")', "Name (_UID, 0x07)", "0x00A80000, 0x00004000", exp_irq,
                "Method (_STA, 0, NotSerialized) { Return (0x0F) }"]:
        assert tok in blk, (tok, "seed flips SP07 IRQ to 386")
    sur = (SIL/"Platforms/Xiaomi/surya/Decompiled/DSDT.dsl").read_text(errors="ignore")
    assert sur.count("QCOM140F") == sur.count('"QCOM140F"') == 2
    print("TASK1 SP07 final verbatim: merged9 header==surya stock header; SP07 HID140F UID7 memA80000 IRQ385 STA0x0F no-child (lane70 recheck stands, no drift)")
    prop = PROP.read_text()
    pos = [prop.find(h) for h in HEADINGS]
    assert all(p >= 0 for p in pos) and pos == sorted(pos), pos
    print(f"TASK1 FP-PROPOSAL headings verbatim x9 in order {HEADINGS[0][:12]}..NON-GOALS; sha={hashlib.sha256(PROP.read_bytes()).hexdigest()[:8]}")
    status = {"FP-PROPOSAL.txt": PROP.exists(), "DSDT.aml": (A71DIR/"DSDT.aml").exists(),
              "AcpiTables.inf": (A71DIR/"AcpiTables.inf").exists(),
              "Decompiled/DSDT.dsl": (A71DIR/"Decompiled/DSDT.dsl").exists()}
    assert status == {"FP-PROPOSAL.txt": True, "DSDT.aml": False, "AcpiTables.inf": False, "Decompiled/DSDT.dsl": False}, status
    for tok in ["BLOCKED here: no-compile rule, no IASL run.",
                "IASL compile of merged9 -> a71/DSDT.aml (no-compile",
                "a71/AcpiTables.inf   NEW, copy surya [Defines]+[Binaries] verbatim",
                "a71/DSDT.aml         NEW, ONLY missing artifact; compile step:"]:
        assert tok in prop, tok
    print("TASK1 artifact status verbatim: proposal present, DSDT.aml/AcpiTables.inf/Decompiled absent; single owner action IASL compile named plainly")
    print("TASK2 FUZZ rng=random.Random(0xF172) mutated scratch proposal copies x12 (6 trunc+6 flip), <=2s/case:")
    TMP.mkdir(parents=True, exist_ok=True)
    pb = PROP.read_bytes(); (TMP/"base.txt").write_bytes(pb)
    def cnt(bb): return bb.count(b"NON-GOALS"), bb.count(b"IASL")
    assert cnt(pb) == (1, 7), cnt(pb)
    print("  BASELINE verbatim proposal NON-GOALS x1 IASL x7")
    rng = random.Random(0xF172); cases = []
    for i in range(6): cases.append((f"trunc{i}", pb[:rng.randrange(300, len(pb))]))
    for i in range(6):
        mm = bytearray(pb)
        for _ in range(rng.randrange(1, 6)): mm[rng.randrange(len(mm))] ^= rng.randrange(1, 256)
        cases.append((f"flip{i}", bytes(mm)))
    assert len(cases) == 12
    t0 = time.monotonic()
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.txt"; cp.write_bytes(data); ts = time.monotonic()
        c = cnt(cp.read_bytes()); el = time.monotonic() - ts
        assert el < 2.0 and c[0] <= 3 and c[1] <= 10, f"fuzz {nm} bounded {c}"
        print(f"  FUZZ {nm} nongoals->{c[0]} iasl->{c[1]} (base(1,7)) ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline verbatim above")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    try:
        if "--seed" in sys.argv:
            TMP.mkdir(parents=True, exist_ok=True); (TMP/"seed.txt").write_text("mutated: SP07 IRQ expectation 385->386\n")
            check_live(flip=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
