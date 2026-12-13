#!/usr/bin/env python3
"""FINGERPRINTLANE74 harness (close-out 3/3): ONE final verification pass, then stop.
Single pass over FP-PROPOSAL.txt: size/sha/lines exact, headings x9 exact order,
token census exact (QCOM140F9 SP07x11 IASLx7 DSDT.amlx13 AcpiTables.infx13
Mooreax8 BLOCKEDx3 no-compilex3 fingerprx5), artifacts absent, lanes72-73
logs PASS, BT-PROPOSAL sha unchanged. No re-derivation beyond this pass.
Fuzz Random(0xF174) mutated scratch proposal copies <=2s/case, baseline verbatim.
Seed --seed flips QCOM140F census expectation -> FAIL rc1.
Scratch tmp/phase-fingerprintlane74/ only, removed all modes. No compiling."""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp/phase-fingerprintlane74"
A71DIR = pathlib.Path("/home/signalss/a71/uefi/Silicium-ACPI/Platforms/Samsung/a71")
PROP = A71DIR/"FP-PROPOSAL.txt"
VERDICT = "FINGERPRINTLANE74-FINAL-PASS-PROPOSAL-TOKENS-CLOSEOUT"
HEADS = ["WHY", "SISTER", "TARGET", "REQUIRED", "WIRING", "DIFF", "EXTRACTION", "INDEX", "NON-GOALS"]
CENSUS = {"QCOM140F": 9, "SP07": 11, "IASL": 7, "DSDT.aml": 13, "AcpiTables.inf": 13,
          "Moorea": 8, "BLOCKED": 3, "no-compile": 3, "fingerpr": 5, "NON-GOALS": 1}

def check_live(flip=False):
    b = PROP.read_bytes(); t = b.decode()
    assert len(b) == 7427 and hashlib.sha256(b).hexdigest().startswith("d986676d") and t.count("\n") == 125, (len(b), hashlib.sha256(b).hexdigest()[:8])
    heads = re.findall(r"^(WHY|SISTER|TARGET|REQUIRED|WIRING|DIFF|EXTRACTION|INDEX|NON-GOALS)\b.*$", t, re.M)
    assert heads == HEADS, heads
    got = {k: t.count(k) for k in CENSUS}
    exp = dict(CENSUS)
    if flip: exp["QCOM140F"] = 10
    assert got == exp, (got, "seed flips QCOM140F census to 10")
    print(f"TASK1 final pass verbatim: FP-PROPOSAL.txt 7427B sha d986676d 125L; headings x9 {HEADS}; census {got}")
    assert not (A71DIR/"DSDT.aml").exists() and not (A71DIR/"AcpiTables.inf").exists() and not (A71DIR/"Decompiled").exists()
    bt = (A71DIR/"BT-PROPOSAL.txt").read_bytes()
    assert len(bt) == 3240 and hashlib.sha256(bt).hexdigest().startswith("b724a517")
    print("TASK1 final status verbatim: DSDT.aml/AcpiTables.inf/Decompiled absent (IASL owner action blocked here); BT-PROPOSAL 3240B b724a517 untouched")
    for n in (72, 73):
        pl = (ROOT/f"logs/phase-fingerprintlane{n}-pass.log").read_text(errors="ignore")
        assert pl.rstrip().endswith("PASS") and f"FINGERPRINTLANE{n}-" in pl, n
        assert "FAIL:" in (ROOT/f"logs/phase-fingerprintlane{n}-seed.log").read_text(errors="ignore"), n
        assert not (ROOT/f"tmp/phase-fingerprintlane{n}").exists(), n
    print("TASK1 close-out chain verbatim: lanes72-73 PASS logs + seed FAIL + scratch absent rechecked once plainly")
    print("TASK2 FUZZ rng=random.Random(0xF174) mutated scratch proposal copies x12 (6 trunc+6 flip), <=2s/case:")
    TMP.mkdir(parents=True, exist_ok=True)
    (TMP/"base.txt").write_bytes(b)
    def cnt(bb): return bb.decode(errors="ignore").count("SP07"), bb.decode(errors="ignore").count("IASL")
    assert cnt(b) == (11, 7), cnt(b)
    print("  BASELINE verbatim proposal SP07 x11 IASL x7")
    rng = random.Random(0xF174); cases = []
    for i in range(6): cases.append((f"trunc{i}", b[:rng.randrange(300, len(b))]))
    for i in range(6):
        mm = bytearray(b)
        for _ in range(rng.randrange(1, 6)): mm[rng.randrange(len(mm))] ^= rng.randrange(1, 256)
        cases.append((f"flip{i}", bytes(mm)))
    assert len(cases) == 12
    t0 = time.monotonic()
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.txt"; cp.write_bytes(data); ts = time.monotonic()
        c = cnt(cp.read_bytes()); el = time.monotonic() - ts
        assert el < 2.0 and c[0] <= 16 and c[1] <= 12, f"fuzz {nm} bounded {c}"
        print(f"  FUZZ {nm} sp07->{c[0]} iasl->{c[1]} (base(11,7)) ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline verbatim above")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    try:
        if "--seed" in sys.argv:
            TMP.mkdir(parents=True, exist_ok=True); (TMP/"seed.txt").write_text("mutated: QCOM140F census expectation 9->10\n")
            check_live(flip=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
