#!/usr/bin/env python3
"""FINGERPRINTLANE44 harness: consolidation re-proof lanes35-43 (disk only).
For each lane35..43: harness file exists, pass log tail PASS, seed log FAIL,
postcleanup exists=False, scratch dir absent now. Verdict strings pinned.
No new driver text (TrEE dir x10 unchanged). Fuzz Random(0xF144) mutated
scratch copies of lane43 pass log <=2s/case, baseline verbatim.
Seed --seed flips lane43 verdict expectation -> FAIL rc1.
Scratch tmp/phase-fingerprintlane44/ only, removed all modes. No compiling."""
import pathlib, random, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp/phase-fingerprintlane44"
VERDICT = "FINGERPRINTLANE44-CONSOLIDATION-35-43-REPROVEN"
VERDICTS = {35: "FINGERPRINTLANE35-DTSI-FAMILY-SECONDSOURCE-VERBATIM",
 36: "FINGERPRINTLANE36-INF-PARAMS19-SYS-X1-NOEDIT",
 37: "FINGERPRINTLANE37-WINBIO-X0-BIOMETRIC-TREEINF-ONLY",
 38: "FINGERPRINTLANE38-PARSEDT-CROSSTREE-IDENTICAL",
 39: "FINGERPRINTLANE39-MBN-ELF-HEADERS-X5-VERBATIM",
 40: "FINGERPRINTLANE40-QSEECOM-CROSSTREE-QCOMQSEECOM",
 41: "FINGERPRINTLANE41-SYS-BUILDPATHS21-PDB8180",
 42: "FINGERPRINTLANE42-PE-SECTIONS10-AARCH64",
 43: "FINGERPRINTLANE43-SYS-IMPORTS55-NTOS50-HAL1-WDF4"}

def check_live(flip=False):
    for n, verd in VERDICTS.items():
        h = ROOT/f"scripts/test-fingerprintlane{n}.py"
        pl = ROOT/f"logs/phase-fingerprintlane{n}-pass.log"
        sl = ROOT/f"logs/phase-fingerprintlane{n}-seed.log"
        pc = ROOT/f"logs/phase-fingerprintlane{n}-postcleanup.log"
        for f in (h, pl, sl, pc): assert f.exists(), f
        exp_v = "FINGERPRINTLANE43-WRONG" if (flip and n == 43) else verd
        assert exp_v in pl.read_text(errors="ignore"), (n, "seed flips lane43 verdict")
        assert pl.read_text(errors="ignore").rstrip().endswith("PASS"), n
        assert "FAIL:" in sl.read_text(errors="ignore"), n
        assert "exists=False" in pc.read_text(errors="ignore"), n
        assert not (ROOT/f"tmp/phase-fingerprintlane{n}").exists(), n
        print(f"TASK1 lane{n} reproven verbatim verdict={verd}")
    tree = ROOT/"vendor/drivers/Drivers/SOC/TrEE"
    assert len(list(tree.iterdir())) == 10
    print("TASK1 TrEE dir x10 unchanged verbatim (no index doc added); lanes35-43 x9 all re-proven from disk logs/harnesses")
    print("TASK2 FUZZ rng=random.Random(0xF144) mutated scratch lane43-pass-log copies x12 (6 trunc+6 flip), <=2s/case:")
    TMP.mkdir(parents=True, exist_ok=True)
    log_b = (ROOT/"logs/phase-fingerprintlane43-pass.log").read_bytes()
    (TMP/"base.log").write_bytes(log_b)
    def cnt(bb): return bb.count(b"FINGERPRINTLANE43"), bb.count(b"PASS")
    assert cnt(log_b) == (1, 1), cnt(log_b)
    print("  BASELINE verbatim lane43 pass log verdict-refs x1 PASS x1")
    rng = random.Random(0xF144); cases = []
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
        assert el < 2.0 and c[0] <= 5 and c[1] <= 10, f"fuzz {nm} bounded {c}"
        print(f"  FUZZ {nm} verdrefs->{c[0]} PASS->{c[1]} (base(1,1)) ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline verbatim above")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    try:
        if "--seed" in sys.argv:
            TMP.mkdir(parents=True, exist_ok=True); (TMP/"seed.txt").write_text("mutated: lane43 verdict expectation\n")
            check_live(flip=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
