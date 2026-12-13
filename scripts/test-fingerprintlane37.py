#!/usr/bin/env python3
"""FINGERPRINTLANE37 harness: WinBio absence evidence pack (vendor tree).
Scans vendor/drivers *.inf/*.sys/*.cat (binaries read-only): winbio token
ASCII+UTF16LE x0 every file; biometric hits only QcTrEE7150.inf (count pinned);
FingerTipS556A classified HIDClass Capacitive Touch (false-positive name).
Absence in scanned set plainly, not proof of absence elsewhere.
Fuzz Random(0xF137) mutated scratch INF copies <=2s/case, baseline verbatim.
Seed --seed flips winbio-hit-file expectation 0->1 -> FAIL rc1.
Scratch tmp/phase-fingerprintlane37/ only, removed all modes. No compiling."""
import pathlib, random, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp/phase-fingerprintlane37"
V = ROOT / "vendor/drivers"
TR = V / "Drivers/SOC/TrEE/QcTrEE7150.inf"
VERDICT = "FINGERPRINTLANE37-WINBIO-X0-BIOMETRIC-TREEINF-ONLY"

def tok(b, s): return b.lower().count(s.encode()) + b.lower().count(s.encode("utf-16le"))

def check_live(flip=False):
    files = [p for p in V.rglob("*") if p.is_file() and p.suffix.lower() in (".inf", ".sys", ".cat")]
    winbio_files = []; bio_hits = {}
    for p in files:
        b = p.read_bytes()
        if tok(b, "winbio"): winbio_files.append(str(p.relative_to(V)))
        c = tok(b, "biometric")
        if c: bio_hits[str(p.relative_to(V))] = c
    exp_w = 1 if flip else 0
    assert len(winbio_files) == exp_w, (winbio_files, "seed flips winbio file expectation to 1")
    assert bio_hits == {"Drivers/SOC/TrEE/QcTrEE7150.inf": 10}, bio_hits
    print(f"TASK1 vendor inf/sys/cat x{len(files)} verbatim: winbio A+U x0 all files; biometric hits only TrEE INF x{bio_hits}")
    ft = (V/"fingertips556a/FingerTipS556A.inf").read_bytes()
    t = ft.decode("utf-16", errors="ignore") if ft[:2] == b"\xff\xfe" else ft.decode(errors="ignore")
    assert "Class       = HIDClass" in t and "Capacitive Touch (FTS556A)" in t and "STFT556A" in t
    assert tok(ft, "winbio") == 0 and tok(ft, "biometric") == 0
    print("TASK1 FingerTipS556A verbatim: HIDClass/Capacitive Touch/ACPI\\STFT556A, winbio+biometric x0 — name false positive reaffirmed")
    print("TASK1 absence plainly scoped: x0 within scanned vendor inf/sys/cat set only; TrEE biometric service loads Goodix TA via INF Parameters (lane36), no WinBio driver/INF ships in tree")
    print("TASK2 FUZZ rng=random.Random(0xF137) mutated scratch TrEE INF copies x12 (6 trunc+6 flip), <=2s/case:")
    TMP.mkdir(parents=True, exist_ok=True)
    inf_b = TR.read_bytes(); (TMP/"base.inf").write_bytes(inf_b)
    def cnt(bb): return tok(bb, "winbio"), tok(bb, "biometric")
    assert cnt(inf_b) == (0, 10), cnt(inf_b)
    print("  BASELINE verbatim TrEE INF winbio x0 biometric x10")
    rng = random.Random(0xF137); cases = []
    for i in range(6): cases.append((f"trunc{i}", inf_b[:rng.randrange(1024, len(inf_b))]))
    for i in range(6):
        mm = bytearray(inf_b)
        for _ in range(rng.randrange(1, 6)): mm[rng.randrange(len(mm))] ^= rng.randrange(1, 256)
        cases.append((f"flip{i}", bytes(mm)))
    assert len(cases) == 12
    t0 = time.monotonic()
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.inf"; cp.write_bytes(data); ts = time.monotonic()
        c = cnt(cp.read_bytes()); el = time.monotonic() - ts
        assert el < 2.0 and c[0] <= 3 and c[1] <= 16, f"fuzz {nm} bounded {c}"
        print(f"  FUZZ {nm} winbio->{c[0]} biometric->{c[1]} (base(0,10)) ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline verbatim above")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    try:
        if "--seed" in sys.argv:
            TMP.mkdir(parents=True, exist_ok=True); (TMP/"seed.txt").write_text("mutated: winbio file expectation 0->1\n")
            check_live(flip=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
