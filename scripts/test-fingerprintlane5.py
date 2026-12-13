#!/usr/bin/env python3
"""FINGERPRINTLANE5 harness: vendor-tree (770 files) byte distribution of
fingerpr/goodix/QCOM1476/biometric (A+U, case-insensitive, single-pass lower copy).
Fuzz Random(0xF105) mutated scratch TrEE dir copies <=2s/case, unmutated baseline
verbatim. Seed --seed flips fingerpr-file-count expectation 3->4 -> FAIL rc1.
Scratch tmp/phase-fingerprint5/ only, removed all modes. Stdlib only. No audit doc."""
import pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp/phase-fingerprint5"
VD = ROOT / "vendor/drivers"
TRDIR = VD / "Drivers/SOC/TrEE"
VERDICT = "FINGERPRINTLANE5-VENDORDIST-FINGERPR3-GOODIXMBNONLY-QCOM1476INFONLY-FUZZ12"
TOKS = ["fingerpr", "goodix", "QCOM1476", "biometric"]
EXP = {
 "fingerpr": [("vendor/drivers/Drivers/SOC/TrEE/QcTrEE7150.cat", 2),
              ("vendor/drivers/Drivers/SOC/TrEE/QcTrEE7150.inf", 4),
              ("vendor/drivers/Drivers/SOC/TrEE/fingerpr.mbn", 14)],
 "goodix": [("vendor/drivers/Drivers/SOC/TrEE/fingerpr.mbn", 4)],
 "QCOM1476": [("vendor/drivers/Drivers/SOC/TrEE/QcTrEE7150.inf", 1)],
 "biometric": [("vendor/drivers/Drivers/SOC/TrEE/QcTrEE7150.inf", 10),
               ("vendor/drivers/Drivers/SOC/TrEE/fingerpr.mbn", 24)],
}
PAT = {t: (t.lower().encode(), t.lower().encode("utf-16le")) for t in TOKS}

def scan_tree(root=VD):
    files = [p for p in root.rglob("*") if p.is_file()]
    out = {t: [] for t in TOKS}
    for p in files:
        low = p.read_bytes().lower()
        for t, (a, u) in PAT.items():
            n = low.count(a) + low.count(u)
            if n: out[t].append((str(p.relative_to(ROOT)) if root == VD else p.name, n))
    return files, {t: sorted(v) for t, v in out.items()}

def check_live(flip=False):
    files, dist = scan_tree()
    assert len(files) == 770, f"vendor files {len(files)} baseline770"
    print(f"TASK1 vendor/drivers files=770 single-pass A+U counts:")
    exp_f = 4 if flip else 3
    assert len(dist["fingerpr"]) == exp_f, f"fingerpr files {len(dist['fingerpr'])} != expect {exp_f} baseline3 (seed flips)"
    for t in TOKS:
        assert dist[t] == EXP[t], f"{t} distribution drift {dist[t]}"
        print(f"  {t}: files={len(EXP[t])} {EXP[t]}")
    print("TASK1 verdict plainly: fingerpr confined to TrEE dir (INF+CAT+mbn; SYS x0 lane2); goodix only inside fingerpr.mbn TA; QCOM1476 only QcTrEE INF; biometric INF+mbn only")
    print(f"TASK2 FUZZ rng=random.Random(0xF105) mutated scratch TrEE copies x12 (6 trunc+6 flip across INF/SYS/MBN), <=2s/case:")
    TMP.mkdir(parents=True, exist_ok=True)
    fixtures = []
    for p in sorted(TRDIR.iterdir()):
        if p.is_file() and p.suffix.lower() in (".inf", ".sys", ".mbn", ".cat"):
            cp = TMP / p.name; cp.write_bytes(p.read_bytes()); fixtures.append((p.name, cp.read_bytes()))
    def counts(data):
        low = data.lower(); return {t: low.count(a) + low.count(u) for t, (a, u) in PAT.items()}
    base = {n: counts(d) for n, d in fixtures}
    assert base["QcTrEE7150.inf"]["fingerpr"] == 4 and base["QcTrEE7150.sys"]["fingerpr"] == 0 and base["fingerpr.mbn"]["goodix"] == 4, "baseline verbatim"
    print(f"  BASELINE verbatim fingerpr inf4/sys0/mbn14 goodix mbn4 QCOM1476 inf1 biometric inf10/mbn24 (subset {sorted(base)})")
    rng = random.Random(0xF105); cases = []
    picks = [f for f in fixtures if f[0] in ("QcTrEE7150.inf", "QcTrEE7150.sys", "fingerpr.mbn")]
    for i in range(6):
        n, d = picks[i % 3]; cases.append((f"trunc{i}-{n}", d[:rng.randrange(512, len(d))]))
    for i in range(6):
        n, d = picks[(i + 1) % 3]; m = bytearray(d)
        for _ in range(rng.randrange(1, 5)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"flip{i}-{n}", bytes(m)))
    assert len(cases) == 12
    t0 = time.monotonic()
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.bin"; cp.write_bytes(data); ts = time.monotonic()
        c = counts(cp.read_bytes()); el = time.monotonic() - ts
        tot = sum(c.values())
        assert el < 2.0 and tot <= 120, f"fuzz {nm} bounded tot={tot}"
        print(f"  FUZZ {nm} len={len(data)} counts={c} ({el:.4f}s)")
    tot_t = time.monotonic() - t0; assert tot_t < 45, "fuzz total <45s"
    print(f"  FUZZ x12 no crash/hang total {tot_t:.3f}s; baseline verbatim above")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists(), "scratch absent after fuzz"
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed.txt").write_text("mutated: fingerpr-file expectation 3->4\n")
            check_live(flip=True)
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
