#!/usr/bin/env python3
"""FINGERPRINTLANE35 harness: fingerprint DTSI family second-source vs spec.
Read-only git show sm7150 4 fingerprint dtsi. Pins: a70q_00/_02 differ exactly
1 line (chipid ET711->ET713); a70q sleep94/ldo42/model A705/pos13.96; a71
sleep58-only/regulator/rb555/cpufreq2169600/model A715/pos14.42; m51 et5xx
ET523/drdy30/sleep58/orient2. Spec SECOND SOURCE section asserted.
Fuzz Random(0xF135) mutated scratch spec copies <=2s/case, baseline verbatim.
Seed --seed flips a70q diff-line expectation 1->2 -> FAIL rc1.
Scratch tmp/phase-fingerprintlane35/ only, removed all modes. No compiling."""
import difflib, hashlib, pathlib, random, shutil, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp/phase-fingerprintlane35"
SPEC = ROOT / "vendor/drivers/Drivers/SOC/TrEE/ET713-SPI6-SPEC.txt"
SM = ROOT / "tmp/srcdiff/sm7150-kernel"
VERDICT = "FINGERPRINTLANE35-DTSI-FAMILY-SECONDSOURCE-VERBATIM"
P = {k: f"arch/arm64/boot/dts/samsung/drivers/sm6150-sec-a70q-fingerprint_0{k}.dtsi" for k in (0, 2)}
P["a71"] = "arch/arm64/boot/dts/samsung/drivers/sm7150-sec-a71-fingerprint_00.dtsi"
P["m51"] = "arch/arm64/boot/dts/samsung/drivers/sm7150-sec-m51-fingerprint_00.dtsi"

def show(path):
    r = subprocess.run(["git", "-C", str(SM), "show", f"HEAD:{path}"], capture_output=True, text=True, timeout=120)
    assert r.returncode == 0, f"git show {path} rc={r.returncode}: {r.stderr[:200]}"
    return r.stdout

def check_live(flip=False):
    a0, a2 = show(P[0]), show(P[2])
    diff = [l for l in difflib.unified_diff(a0.splitlines(), a2.splitlines(), lineterm="") if l[:1] in "+-" and l[:3] not in ("---", "+++")]
    exp_n = 4 if flip else 2
    assert len(diff) == exp_n and 'etspi-chipid = "ET711"' in diff[0] and 'etspi-chipid = "ET713"' in diff[1], (diff, "seed flips diff count to 4")
    for tok in ['etspi-sleepPin = <&tlmm 94 0>', 'etspi-ldoPin = <&tlmm 42 0>', 'etspi-modelinfo = "A705"',
                'etspi-position = "13.96,0.00,7.30,7.30,14.80,14.80,12.00,12.00,5.00"']:
        assert tok in a0 and tok in a2, tok
    print("TASK1 a70q pair verbatim: diff exactly 1 line ET711->ET713; sleep94/ldo42/A705/pos13.96 both")
    a71 = show(P["a71"])
    for tok in ['etspi-sleepPin = <&tlmm 58 0>', 'etspi-regulator = "pm6150l_l7"', 'etspi-rb = "555,-1,-1"',
                'etspi-min_cpufreq_limit = <2169600>', 'etspi-modelinfo = "A715"', 'etspi-chipid = "ET713"',
                'etspi-position = "14.42,0.00,9.10,9.10,14.80,14.80,12.00,12.00,5.00"']:
        assert tok in a71, tok
    assert "etspi-ldoPin" not in a71 and "etspi-drdyPin" not in a71
    print("TASK1 a71 verbatim: sleep58-only (ldo/drdy x0), regulator/rb555/cpufreq/A715/ET713/pos14.42")
    m51 = show(P["m51"])
    for tok in ['compatible = "etspi,et5xx"', 'etspi-chipid = "ET523"', 'etspi-drdyPin = <&tlmm 30 1>',
                'etspi-sleepPin = <&tlmm 58 0>', 'etspi-orient = <2>']:
        assert tok in m51, tok
    print("TASK1 m51 verbatim: et5xx/ET523/drdy30/sleep58/orient2 (distinct family member)")
    spec = SPEC.read_text()
    for tok in ["SECOND SOURCE (fingerprint DTSI family, lane35", "differ in exactly 1 line", "a71_00 ET713 (this spec)", "m51_00 ET523"]:
        assert tok in spec, tok
    print(f"TASK1 spec SECOND SOURCE verbatim present; spec sha={hashlib.sha256(SPEC.read_bytes()).hexdigest()[:8]}")
    print("TASK2 FUZZ rng=random.Random(0xF135) mutated scratch spec copies x12 (6 trunc+6 flip), <=2s/case:")
    TMP.mkdir(parents=True, exist_ok=True)
    spec_b = SPEC.read_bytes(); (TMP/"base.spec.txt").write_bytes(spec_b)
    def cnt(txt): return txt.count("SECOND SOURCE"), txt.count("ET711")
    assert cnt(spec) == (1, 2), cnt(spec)
    print("  BASELINE verbatim spec SECOND SOURCE x1 ET711 x2")
    rng = random.Random(0xF135); cases = []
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
        assert el < 2.0 and c[0] <= 3 and c[1] <= 5, f"fuzz {nm} bounded {c}"
        print(f"  FUZZ {nm} secsrc->{c[0]} ET711->{c[1]} (base(1,2)) ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline verbatim above")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    try:
        if "--seed" in sys.argv:
            TMP.mkdir(parents=True, exist_ok=True); (TMP/"seed.txt").write_text("mutated: a70q diff-line expectation 1->2\n")
            check_live(flip=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
