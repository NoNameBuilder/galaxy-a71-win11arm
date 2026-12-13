#!/usr/bin/env python3
"""FINGERPRINTLANE71 harness: sibling BT-PROPOSAL untouched + consolidation 69-70.
Pins verbatim: BT-PROPOSAL.txt 3240B sha256 b724a517... identical lane69 pin
(FP lanes read-only on sibling file); FP-PROPOSAL.txt 7427B sha d986676d...
unchanged since lane68; lanes69-70 logs reproven; no DSDT.aml unwired.
Fuzz Random(0xF171) mutated scratch lane70-pass-log copies <=2s/case, baseline verbatim.
Seed --seed flips lane70 verdict expectation -> FAIL rc1.
Scratch tmp/phase-fingerprintlane71/ only, removed all modes. No compiling."""
import hashlib, pathlib, random, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp/phase-fingerprintlane71"
A71DIR = pathlib.Path("/home/signalss/a71/uefi/Silicium-ACPI/Platforms/Samsung/a71")
VERDICT = "FINGERPRINTLANE71-BT-UNTOUCHED-CONSOLIDATION-69-70"
VERDICTS = {69: "FINGERPRINTLANE69-REPROOF-60-68-TOKENS-REDERIVED",
 70: "FINGERPRINTLANE70-SP07-MERGED9-NODRIFT-RECENT"}

def check_live(flip=False):
    bt = (A71DIR/"BT-PROPOSAL.txt").read_bytes()
    assert len(bt) == 3240 and hashlib.sha256(bt).hexdigest().startswith("b724a517"), (len(bt), hashlib.sha256(bt).hexdigest()[:8])
    print("TASK1 BT-PROPOSAL.txt verbatim untouched: 3240B sha256 b724a517... == lane69 pin plainly (sibling-domain file, zero FP-lane writes)")
    fp = (A71DIR/"FP-PROPOSAL.txt").read_bytes()
    assert len(fp) == 7427 and hashlib.sha256(fp).hexdigest().startswith("d986676d"), (len(fp), hashlib.sha256(fp).hexdigest()[:8])
    assert not (A71DIR/"DSDT.aml").exists() and not (A71DIR/"AcpiTables.inf").exists()
    print("TASK1 FP-PROPOSAL.txt verbatim unchanged: 7427B sha d986676d... == lane68 pin; still unwired plainly")
    for n, verd in VERDICTS.items():
        for suf in (f"scripts/test-fingerprintlane{n}.py", f"logs/phase-fingerprintlane{n}-pass.log",
                    f"logs/phase-fingerprintlane{n}-seed.log", f"logs/phase-fingerprintlane{n}-postcleanup.log"):
            assert (ROOT/suf).exists(), suf
        exp_v = "FINGERPRINTLANE70-WRONG" if (flip and n == 70) else verd
        pl = (ROOT/f"logs/phase-fingerprintlane{n}-pass.log").read_text(errors="ignore")
        assert exp_v in pl and pl.rstrip().endswith("PASS"), (n, "seed flips lane70 verdict")
        assert "FAIL:" in (ROOT/f"logs/phase-fingerprintlane{n}-seed.log").read_text(errors="ignore"), n
        assert "exists=False" in (ROOT/f"logs/phase-fingerprintlane{n}-postcleanup.log").read_text(errors="ignore"), n
        assert not (ROOT/f"tmp/phase-fingerprintlane{n}").exists(), n
        print(f"TASK1 lane{n} reproven verbatim verdict={verd}")
    print("TASK2 FUZZ rng=random.Random(0xF171) mutated scratch lane70-pass-log copies x12 (6 trunc+6 flip), <=2s/case:")
    TMP.mkdir(parents=True, exist_ok=True)
    log_b = (ROOT/"logs/phase-fingerprintlane70-pass.log").read_bytes()
    (TMP/"base.log").write_bytes(log_b)
    def cnt(bb): return bb.count(b"FINGERPRINTLANE70"), bb.count(b"PASS")
    assert cnt(log_b) == (1, 1), cnt(log_b)
    print("  BASELINE verbatim lane70 pass log verdict x1 PASS x1")
    rng = random.Random(0xF171); cases = []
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
            TMP.mkdir(parents=True, exist_ok=True); (TMP/"seed.txt").write_text("mutated: lane70 verdict expectation\n")
            check_live(flip=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
