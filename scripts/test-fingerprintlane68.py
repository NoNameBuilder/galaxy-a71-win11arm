#!/usr/bin/env python3
"""FINGERPRINTLANE68 harness: consolidation re-proof lanes60-67 + proposal INDEX.
Each lane: harness exists, own verdict in pass log + ends PASS, seed FAIL:,
postcleanup exists=False, scratch absent. Proposal INDEX tokens asserted;
DSDT.aml/AcpiTables.inf still absent unwired.
Fuzz Random(0xF168) mutated scratch lane67-pass-log copies <=2s/case, baseline verbatim.
Seed --seed flips lane67 verdict expectation -> FAIL rc1.
Scratch tmp/phase-fingerprintlane68/ only, removed all modes. No compiling."""
import hashlib, pathlib, random, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp/phase-fingerprintlane68"
UEFI = pathlib.Path("/home/signalss/a71/uefi")
PROP = UEFI/"Silicium-ACPI/Platforms/Samsung/a71/FP-PROPOSAL.txt"
VERDICT = "FINGERPRINTLANE68-CONSOLIDATION-60-67-REPROVEN"
VERDICTS = {60: "FINGERPRINTLANE60-MU-A71-NO-ACPI-TABLES-NO-SILICIUM-A71",
 61: "FINGERPRINTLANE61-MU-A71-FP-PROPOSAL-TEXT-UNWIRED",
 62: "FINGERPRINTLANE62-MU-FPCONFIG-X0-MOOREA-AML-X10",
 63: "FINGERPRINTLANE63-CONSOLIDATION-60-62-REPROVEN",
 64: "FINGERPRINTLANE64-MU-WIRING-V2-X11-RESOLVED-X10",
 65: "FINGERPRINTLANE65-SP07-VS-SURYA-SPI-DIFFTABLE",
 66: "FINGERPRINTLANE66-CONSOLIDATION-63-65-REPROVEN",
 67: "FINGERPRINTLANE67-DSDT-SCOPE-KAMORTA-REJECT-MERGED9-SRC"}

def check_live(flip=False):
    for n, verd in VERDICTS.items():
        for suf in (f"scripts/test-fingerprintlane{n}.py", f"logs/phase-fingerprintlane{n}-pass.log",
                    f"logs/phase-fingerprintlane{n}-seed.log", f"logs/phase-fingerprintlane{n}-postcleanup.log"):
            assert (ROOT/suf).exists(), suf
        exp_v = "FINGERPRINTLANE67-WRONG" if (flip and n == 67) else verd
        pl = (ROOT/f"logs/phase-fingerprintlane{n}-pass.log").read_text(errors="ignore")
        assert exp_v in pl and pl.rstrip().endswith("PASS"), (n, "seed flips lane67 verdict")
        assert "FAIL:" in (ROOT/f"logs/phase-fingerprintlane{n}-seed.log").read_text(errors="ignore"), n
        assert "exists=False" in (ROOT/f"logs/phase-fingerprintlane{n}-postcleanup.log").read_text(errors="ignore"), n
        assert not (ROOT/f"tmp/phase-fingerprintlane{n}").exists(), n
        print(f"TASK1 lane{n} reproven verbatim verdict={verd}")
    prop = PROP.read_text()
    for tok in ["INDEX (lane68 consolidation of lanes60-67, win-repo harnesses)",
                "lane64 wiring spec v2: surya Binaries x11, x10 resolve, DSDT.aml sole gap",
                "lane67 extraction scoping: KAMORTA dump rejected, merged9 source",
                "IASL compile of merged9 -> a71/DSDT.aml (no-compile\n  rule)"]:
        assert tok in prop, tok
    a71dir = PROP.parent
    assert not (a71dir/"DSDT.aml").exists() and not (a71dir/"AcpiTables.inf").exists()
    print(f"TASK1 proposal INDEX verbatim present sha={hashlib.sha256(PROP.read_bytes()).hexdigest()[:8]}; still unwired plainly (no DSDT.aml/AcpiTables.inf)")
    print("TASK2 FUZZ rng=random.Random(0xF168) mutated scratch lane67-pass-log copies x12 (6 trunc+6 flip), <=2s/case:")
    TMP.mkdir(parents=True, exist_ok=True)
    log_b = (ROOT/"logs/phase-fingerprintlane67-pass.log").read_bytes()
    (TMP/"base.log").write_bytes(log_b)
    def cnt(bb): return bb.count(b"FINGERPRINTLANE67"), bb.count(b"PASS")
    assert cnt(log_b) == (1, 1), cnt(log_b)
    print("  BASELINE verbatim lane67 pass log verdict x1 PASS x1")
    rng = random.Random(0xF168); cases = []
    for i in range(6): cases.append((f"trunc{i}", log_b[:rng.randrange(200, len(log_b))]))
    for i in range(6):
        mm = bytearray(log_b)
        for _ in range(rng.randrange(1, 6)): mm[rng.randrange(len(mm))] ^= rng.randrange(1, 256)
        cases.append((f"flip{i}", bytes(mm)))
    assert len(cases) == 12
    t0 = time.monotonic()
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.log"; cp.write_bytes(data); ts = time.monotonic()
        c = cnt(cp.read_bytes()); el = time.monotonic() - ts
        assert el < 2.0 and c[0] <= 4 and c[1] <= 4, f"fuzz {nm} bounded {c}"
        print(f"  FUZZ {nm} verd->{c[0]} PASS->{c[1]} (base(1,1)) ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline verbatim above")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    try:
        if "--seed" in sys.argv:
            TMP.mkdir(parents=True, exist_ok=True); (TMP/"seed.txt").write_text("mutated: lane67 verdict expectation\n")
            check_live(flip=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
