#!/usr/bin/env python3
"""FINGERPRINTLANE38 harness: et7xx-spi.c cross-tree parse identity vs spec.
Read-only git show a71-kernel + sm7150-kernel drivers/fingerprint/et7xx-spi.c.
Pins verbatim: lines 1468 vs 1485; etspi_parse_dt 3000-char segment identical
both trees (9 etspi-* props); both of_match etspi,et7xx + esfp0; sm-only
etspi_device_create. Spec Cross-tree note asserted.
Fuzz Random(0xF138) mutated scratch fetched a71 et7xx-spi.c copies <=2s/case,
baseline verbatim. Seed --seed flips segment-identity expectation -> FAIL rc1.
Scratch tmp/phase-fingerprintlane38/ only, removed all modes. No compiling."""
import hashlib, pathlib, random, re, shutil, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp/phase-fingerprintlane38"
SPEC = ROOT / "vendor/drivers/Drivers/SOC/TrEE/ET713-SPI6-SPEC.txt"
VERDICT = "FINGERPRINTLANE38-PARSEDT-CROSSTREE-IDENTICAL"

def show(tree):
    r = subprocess.run(["git", "-C", str(tree), "show", "HEAD:drivers/fingerprint/et7xx-spi.c"],
                       capture_output=True, text=True, timeout=120)
    assert r.returncode == 0, f"git show rc={r.returncode}: {r.stderr[:200]}"
    return r.stdout

def check_live(flip=False):
    a = show(ROOT/"tmp/srcdiff/a71-kernel"); b = show(ROOT/"tmp/srcdiff/sm7150-kernel")
    assert len(a.splitlines()) == 1468 and len(b.splitlines()) == 1485
    ia, ib = a.index("etspi_parse_dt(struct device"), b.index("etspi_parse_dt(struct device")
    same = a[ia:ia+3000] == b[ib:ib+3000]
    exp_same = not flip
    assert same == exp_same, ("parse segment identical baseline True (seed flips)", same)
    props = sorted(set(re.findall(r'"(etspi-\w+)"', a[ia:ia+3000])))
    assert props == ['etspi-chipid', 'etspi-drdyPin', 'etspi-ldoPin', 'etspi-modelinfo', 'etspi-orient',
                     'etspi-position', 'etspi-rb', 'etspi-regulator', 'etspi-sleepPin'], props
    for t in (a, b):
        assert '{ .compatible = "etspi,et7xx",}' in t and '"esfp0"' in t
    assert "etspi_device_create" in b and "etspi_device_create" not in a
    print("TASK1 cross-tree verbatim: lines1468/1485; parse_dt 3000B segment identical; 9 props both; of_match+esfp0 both; etspi_device_create sm-only")
    spec = SPEC.read_text()
    assert "etspi_parse_dt byte-identical in a71-kernel and" in spec and "1468 vs 1485 lines" in spec
    print(f"TASK1 spec Cross-tree note verbatim present; spec sha={hashlib.sha256(SPEC.read_bytes()).hexdigest()[:8]}")
    print("TASK2 FUZZ rng=random.Random(0xF138) mutated scratch fetched a71 et7xx-spi.c copies x12 (6 trunc+6 flip), <=2s/case:")
    TMP.mkdir(parents=True, exist_ok=True)
    (TMP/"fetched.c").write_text(a)
    def cnt(txt): return txt.count("etspi_parse_dt"), txt.count('"esfp0"')
    assert cnt(a) == (2, 1), cnt(a)
    print("  BASELINE verbatim a71 et7xx-spi.c parse_dt refs x2 esfp0 x1")
    rng = random.Random(0xF138); cases = []
    for i in range(6): cases.append((f"trunc{i}", a[:rng.randrange(4096, len(a))]))
    for i in range(6):
        mm = bytearray(a.encode())
        for _ in range(rng.randrange(1, 5)): mm[rng.randrange(len(mm))] ^= rng.randrange(1, 256)
        cases.append((f"flip{i}", mm.decode(errors="ignore")))
    assert len(cases) == 12
    t0 = time.monotonic()
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.c"; cp.write_text(data, errors="ignore"); ts = time.monotonic()
        c = cnt(cp.read_text(errors="ignore")); el = time.monotonic() - ts
        assert el < 2.0 and c[0] <= 5 and c[1] <= 3, f"fuzz {nm} bounded {c}"
        print(f"  FUZZ {nm} parseref->{c[0]} esfp0->{c[1]} (base(2,1)) ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline verbatim above")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    try:
        if "--seed" in sys.argv:
            TMP.mkdir(parents=True, exist_ok=True); (TMP/"seed.txt").write_text("mutated: parse-segment identity expectation flipped\n")
            check_live(flip=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
