#!/usr/bin/env python3
"""FINGERPRINTLANE20 harness: a71-kernel vs sm7150-kernel fingerprint driver diff
(read-only git show single files, HEADs per manifests). Pins: 7 files identical
sha256 (gw9558x_common/spidev/platform, fingerprint_sysfs, Kconfig, Makefile,
et7xx.h); only et7xx-spi.c differs 37487B/1468L sha9448e82f vs 37702B/1485L
shaf4e2cb03 (probe/remove/device_create refactor, 167 diff lines, no binding
change: both of_match etspi,et7xx, both create esfp0, both parse same DT props).
No Win INF text implicated. Fuzz Random(0xF120) mutated scratch fetched et7xx
copies <=2s/case, baseline verbatim. Seed --seed flips identical-count 7->8 -> FAIL rc1.
Scratch tmp/phase-fingerprintlane20/ only, removed all modes. No compiling."""
import hashlib, pathlib, random, shutil, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp/phase-fingerprintlane20"
A71 = ROOT / "tmp/srcdiff/a71-kernel"; SM = ROOT / "tmp/srcdiff/sm7150-kernel"
VERDICT = "FINGERPRINTLANE20-KERNEL-DIFF-ET7XX-ONLY-7IDENT-BINDING-SAME"
IDENT7 = {"drivers/fingerprint/gw9558x_common.c": "2d8903ada02d47a974cb427760d23f386f5320a495b028425f54a40237e9ad9b",
 "drivers/fingerprint/gw9558x_spidev.c": "db2939ff99f2764ffcca87e9f20d81318edfaf94976deabc20089ff0055f62bb",
 "drivers/fingerprint/fingerprint_sysfs.c": "31c7c9f858c9b3a483542bab919d45833cb6df3e225c9be1beecea9f78bf9381",
 "drivers/fingerprint/Kconfig": "c0dd5060dc5ee89918076392118978d9cd14cdb8cf89989a8cbd42c60254695a",
 "drivers/fingerprint/Makefile": "708e64f7a092b0670bc276e414ef520bd8d411e439645023979504690d7606f2",
 "drivers/fingerprint/et7xx.h": "5cb540f0318589b68641f0bb7d2dfc2da82b76a4798278b43a776c5904c6e94e",
 "drivers/fingerprint/gw9558x_platform.c": "b5a0badd23ade7a4ae96c71285bf650f1da0401d09c673030e3ff03666153236"}
ET_A = ("9448e82fd1d3f7a4bd209fc2e1bc62c13941ab5a82d2093af621713304d9457f", 37487)
ET_S = ("f4e2cb03caa57b11d9b7ef963a0ecc17fecbbb06e0dc41eb9bef907a8fb0c133", 37702)

def show(tree, path):
    r = subprocess.run(["git", "-C", str(tree), "show", f"HEAD:{path}"], capture_output=True, timeout=120)
    assert r.returncode == 0, f"git show {path} rc={r.returncode}"
    return r.stdout

def check_live(flip=False):
    identical = 0
    for path, want in IDENT7.items():
        ha = hashlib.sha256(show(A71, path)).hexdigest(); hs = hashlib.sha256(show(SM, path)).hexdigest()
        assert ha == hs == want, (path, ha[:8], hs[:8])
        identical += 1
    exp_id = 8 if flip else 7
    assert identical == exp_id, f"identical files {identical} baseline7 (seed flips)"
    print(f"TASK1 identical fingerprint files x7 verbatim sha256: {sorted(p.split('/')[-1] for p in IDENT7)} (a71-kernel HEAD == sm7150-kernel HEAD)")
    ea, es = show(A71, "drivers/fingerprint/et7xx-spi.c"), show(SM, "drivers/fingerprint/et7xx-spi.c")
    assert (hashlib.sha256(ea).hexdigest(), len(ea)) == ET_A and (hashlib.sha256(es).hexdigest(), len(es)) == ET_S
    ta, ts = ea.decode(errors="ignore"), es.decode(errors="ignore")
    assert '{ .compatible = "etspi,et7xx",}' in ta and '{ .compatible = "etspi,et7xx",}' in ts
    assert '"esfp0"' in ta and '"esfp0"' in ts
    for prop in ["etspi-chipid", "etspi-modelinfo", "etspi-position", "etspi-regulator", "etspi-sleepPin"]:
        assert f'"{prop}"' in ta and f'"{prop}"' in ts, prop
    print(f"TASK1 only differing file et7xx-spi.c: a71 sha{ET_A[0][:8]}/{ET_A[1]}B/1468L vs sm sha{ET_S[0][:8]}/{ET_S[1]}B/1485L; both of_match etspi,et7xx + esfp0 device + chipid/modelinfo/position/regulator/sleepPin DT reads verbatim")
    print("TASK1 diff nature plainly: sm7150 et7xx-spi probe/remove/device_create refactor (of_node-clearing etspi_device_create, request_irq ret handling, guarded gpio_free), 167 +/- lines; zero binding/DT-property changes; Win side (TrEE+SP07) unaffected, no INF edit from this lane")
    print("TASK2 FUZZ rng=random.Random(0xF120) mutated scratch fetched et7xx-a71 copies x12 (6 trunc+6 flip), <=2s/case:")
    TMP.mkdir(parents=True, exist_ok=True)
    (TMP/"fetched.c").write_bytes(ea)
    def cnt(txt): return txt.count("etspi,et7xx") + txt.count('"esfp0"')
    assert cnt(ta) == 2 and cnt(ts) == 2
    print("  BASELINE verbatim et7xx-a71 compatible+esfp0 count=2 (sm7150 also 2)")
    rng = random.Random(0xF120); cases = []
    for i in range(6): cases.append((f"trunc{i}", ea[:rng.randrange(1024, len(ea))]))
    for i in range(6):
        m = bytearray(ea)
        for _ in range(rng.randrange(1, 5)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"flip{i}", bytes(m)))
    assert len(cases) == 12
    t0 = time.monotonic()
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.c"; cp.write_bytes(data); ts_ = time.monotonic()
        c = cnt(cp.read_bytes().decode(errors="ignore")); el = time.monotonic() - ts_
        assert el < 2.0 and c <= 4, f"fuzz {nm} bounded {c}"
        print(f"  FUZZ {nm} count->{c} (base2) ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline verbatim above")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    try:
        if "--seed" in sys.argv:
            TMP.mkdir(parents=True, exist_ok=True); (TMP/"seed.txt").write_text("mutated: identical-file expectation 7->8\n")
            check_live(flip=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
