#!/usr/bin/env python3
"""FINGERPRINTLANE66 harness: consolidation re-proof lanes63-65 (disk only).
Each lane: harness exists, pass verdict + ends PASS, seed FAIL:, postcleanup
exists=False, scratch absent. FP-PROPOSAL.txt present, DSDT.aml still absent.
Fuzz Random(0xF166) mutated scratch lane65-pass-log copies <=2s/case, baseline verbatim.
Seed --seed flips lane65 verdict expectation -> FAIL rc1.
Scratch tmp/phase-fingerprintlane66/ only, removed all modes. No compiling."""
import pathlib, random, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp/phase-fingerprintlane66"
UEFI = pathlib.Path("/home/signalss/a71/uefi")
VERDICT = "FINGERPRINTLANE66-CONSOLIDATION-63-65-REPROVEN"
VERDICTS = {63: "FINGERPRINTLANE63-CONSOLIDATION-60-62-REPROVEN",
 64: "FINGERPRINTLANE64-MU-WIRING-V2-X11-RESOLVED-X10",
 65: "FINGERPRINTLANE65-SP07-VS-SURYA-SPI-DIFFTABLE"}

def check_live(flip=False):
    for n, verd in VERDICTS.items():
        for suf in (f"scripts/test-fingerprintlane{n}.py", f"logs/phase-fingerprintlane{n}-pass.log",
                    f"logs/phase-fingerprintlane{n}-seed.log", f"logs/phase-fingerprintlane{n}-postcleanup.log"):
            assert (ROOT/suf).exists(), suf
        exp_v = "FINGERPRINTLANE65-WRONG" if (flip and n == 65) else verd
        pl = (ROOT/f"logs/phase-fingerprintlane{n}-pass.log").read_text(errors="ignore")
        assert exp_v in pl and pl.rstrip().endswith("PASS"), (n, "seed flips lane65 verdict")
        assert "FAIL:" in (ROOT/f"logs/phase-fingerprintlane{n}-seed.log").read_text(errors="ignore"), n
        assert "exists=False" in (ROOT/f"logs/phase-fingerprintlane{n}-postcleanup.log").read_text(errors="ignore"), n
        assert not (ROOT/f"tmp/phase-fingerprintlane{n}").exists(), n
        print(f"TASK1 lane{n} reproven verbatim verdict={verd}")
    a71dir = UEFI/"Silicium-ACPI/Platforms/Samsung/a71"
    assert (a71dir/"FP-PROPOSAL.txt").exists() and not (a71dir/"DSDT.aml").exists() and not (a71dir/"AcpiTables.inf").exists()
    print("TASK1 FP-PROPOSAL.txt present, DSDT.aml/AcpiTables.inf still absent unwired plainly (sibling BT-PROPOSAL.txt not FP, ignored)")
    print("TASK2 FUZZ rng=random.Random(0xF166) mutated scratch lane65-pass-log copies x12 (6 trunc+6 flip), <=2s/case:")
    TMP.mkdir(parents=True, exist_ok=True)
    log_b = (ROOT/"logs/phase-fingerprintlane65-pass.log").read_bytes()
    (TMP/"base.log").write_bytes(log_b)
    def cnt(bb): return bb.count(b"FINGERPRINTLANE65"), bb.count(b"PASS")
    assert cnt(log_b) == (1, 1), cnt(log_b)
    print("  BASELINE verbatim lane65 pass log verdict x1 PASS x1")
    rng = random.Random(0xF166); cases = []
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
            TMP.mkdir(parents=True, exist_ok=True); (TMP/"seed.txt").write_text("mutated: lane65 verdict expectation\n")
            check_live(flip=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
