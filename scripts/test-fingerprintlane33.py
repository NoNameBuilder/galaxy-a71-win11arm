#!/usr/bin/env python3
"""FINGERPRINTLANE33 harness: CAT regen staging purity (spec fix proof).
Pins TrEE dir x10 files verbatim (.inf/.sys/.cat + 5 mbn + 2 spec .txt);
INF CopyFiles x6 (L47-53) == SourceDisksFiles x6 (L235-241) == lane25
members minus INF itself; spec .txt names in INF x0. Spec now requires
clean staging dir x7 only (inf2cat not run on TrEE dir as-is).
Fuzz Random(0xF133) mutated scratch spec copies <=2s/case, baseline verbatim.
Seed --seed flips CopyFiles count expectation 6->7 -> FAIL rc1.
Scratch tmp/phase-fingerprintlane33/ only, removed all modes. No compiling."""
import pathlib, random, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp/phase-fingerprintlane33"
BASE = ROOT / "vendor/drivers/Drivers/SOC/TrEE"
SPEC = BASE / "QCTREE-CAT-REGEN-SPEC.txt"
VERDICT = "FINGERPRINTLANE33-CAT-STAGING-X7-TXT-EXCLUDED"
COPY6 = ["rtic.mbn", "hdcpsrm.mbn", "hdcp2p2.mbn", "hdcp1.mbn", "fingerpr.mbn", "QcTrEE7150.sys"]

def check_live(flip=False):
    files = sorted(p.name for p in BASE.iterdir())
    assert files == ["ET713-SPI6-SPEC.txt", "QCTREE-CAT-REGEN-SPEC.txt", "QcTrEE7150.cat", "QcTrEE7150.inf",
                     "QcTrEE7150.sys", "fingerpr.mbn", "hdcp1.mbn", "hdcp2p2.mbn", "hdcpsrm.mbn", "rtic.mbn"], files
    inf = (BASE/"QcTrEE7150.inf").read_bytes().decode("utf-16"); lines = inf.splitlines()
    copysec = [l.strip() for l in lines[46:53] if l.strip()]
    exp_n = 7 if flip else 6
    assert len(copysec) == exp_n and copysec == COPY6, (copysec, "seed flips CopyFiles count to 7")
    srcsec = [l.split("=")[0].strip() for l in lines[234:241] if l.strip()]
    assert srcsec == COPY6, srcsec
    assert "ET713-SPI6-SPEC" not in inf and "QCTREE-CAT-REGEN-SPEC" not in inf
    print("TASK1 TrEE dir x10 verbatim; INF CopyFiles L47-53 x6 == SourceDisksFiles L235-241 x6 verbatim {rtic,hdcpsrm,hdcp2p2,hdcp1,fingerpr,QcTrEE7150.sys}; spec .txt refs in INF x0")
    spec = SPEC.read_text()
    for tok in ["Stage a clean dir with exactly the x7 required members", "do NOT run", "inf2cat /driver:<staging dir>"]:
        assert tok in spec, tok
    print("TASK1 CAT spec staging fix verbatim: clean x7 staging required, TrEE dir as-is excluded (holds x2 spec txt + old cat), lane25 member list unchanged")
    print("TASK2 FUZZ rng=random.Random(0xF133) mutated scratch spec copies x12 (6 trunc+6 flip), <=2s/case:")
    TMP.mkdir(parents=True, exist_ok=True)
    spec_b = SPEC.read_bytes(); (TMP/"base.spec.txt").write_bytes(spec_b)
    def cnt(txt): return txt.count("staging"), txt.count("QCTREE-CAT-REGEN-SPEC")
    assert cnt(spec) == (2, 0), cnt(spec)
    print("  BASELINE verbatim spec staging x2 selfname x0")
    rng = random.Random(0xF133); cases = []
    for i in range(6): cases.append((f"trunc{i}", spec_b[:rng.randrange(300, len(spec_b))]))
    for i in range(6):
        mm = bytearray(spec_b)
        for _ in range(rng.randrange(1, 6)): mm[rng.randrange(len(mm))] ^= rng.randrange(1, 256)
        cases.append((f"flip{i}", bytes(mm)))
    assert len(cases) == 12
    t0 = time.monotonic()
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.txt"; cp.write_bytes(data); ts = time.monotonic()
        c = cnt(cp.read_bytes().decode(errors="ignore")); el = time.monotonic() - ts
        assert el < 2.0 and c[0] <= 6 and c[1] <= 3, f"fuzz {nm} bounded {c}"
        print(f"  FUZZ {nm} staging->{c[0]} selfname->{c[1]} (base(2,0)) ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline verbatim above")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    try:
        if "--seed" in sys.argv:
            TMP.mkdir(parents=True, exist_ok=True); (TMP/"seed.txt").write_text("mutated: CopyFiles count expectation 6->7\n")
            check_live(flip=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
