#!/usr/bin/env python3
"""FINGERPRINTLANE51 harness: qseecom binding + sdmmagpie DT node (both trees).
Read-only git show: a71 bindings/qseecom/qseecom.txt compatible/example;
sm7150 sdmmagpie.dtsi qseecom@86d00000 node props verbatim; a71+sm7150
qseecom.c compatible [qcom,qseecom] re-pin (lane40).
Fuzz Random(0xF151) mutated scratch fetched binding copies <=2s/case, baseline verbatim.
Seed --seed flips node reg size expectation 0xe00000->0x1400000 -> FAIL rc1.
Scratch tmp/phase-fingerprintlane51/ only, removed all modes. No compiling."""
import pathlib, random, re, shutil, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp/phase-fingerprintlane51"
A71 = ROOT / "tmp/srcdiff/a71-kernel"; SM = ROOT / "tmp/srcdiff/sm7150-kernel"
VERDICT = "FINGERPRINTLANE51-QSEECOM-BINDING-NODE-86D00000"

def show(tree, path):
    r = subprocess.run(["git", "-C", str(tree), "show", f"HEAD:{path}"], capture_output=True, text=True, timeout=120)
    assert r.returncode == 0, f"git show {path} rc={r.returncode}: {r.stderr[:200]}"
    return r.stdout

def check_live(flip=False):
    bind = show(A71, "Documentation/devicetree/bindings/qseecom/qseecom.txt")
    assert '- compatible : Should be "qcom,qseecom"' in bind
    assert 'qcom,qseecom@fe806000 {' in bind and 'reg-names = "secapp-region"' in bind
    print("TASK1 binding txt verbatim: compatible qcom,qseecom required; example node qseecom@fe806000 secapp-region")
    dtsi = show(SM, "arch/arm64/boot/dts/qcom/sdmmagpie.dtsi")
    lines = dtsi.splitlines()
    i = next(i for i, l in enumerate(lines) if "qseecom@86d00000 {" in l)
    blk = "\n".join(lines[i:i+16])
    exp_sz = "0x1400000" if flip else "0xe00000"
    assert 'compatible = "qcom,qseecom";' in blk and f"reg = <0x86d00000 {exp_sz}>;" in blk, ("seed flips reg size to 0x1400000", blk[:120])
    for tok in ['reg-names = "secapp-region"', "memory-region = <&qseecom_mem>", "qcom,disk-encrypt-pipe-pair = <2>",
                "qcom,qsee-reentrancy-support = <2>", "qcom,no-clock-support"]:
        assert tok in blk, tok
    print(f"TASK1 sdmmagpie node verbatim L{i+1}: qseecom@86d00000 compatible qcom,qseecom reg 0x86d00000/0xe00000 secapp-region qseecom_mem pipe-pair2 reentrancy2")
    for tree, tag in ((A71, "a71"), (SM, "sm7150")):
        t = show(tree, "drivers/misc/qseecom.c")
        comps = re.findall(r'\.compatible\s*=\s*"([^"]+)"', t)
        assert comps == ["qcom,qseecom"], (tag, comps)
    print("TASK1 driver compatibles verbatim both trees [qcom,qseecom] (lane40 re-pin)")
    print("TASK2 FUZZ rng=random.Random(0xF151) mutated scratch binding copies x12 (6 trunc+6 flip), <=2s/case:")
    TMP.mkdir(parents=True, exist_ok=True)
    bb = bind.encode(); (TMP/"base.txt").write_bytes(bb)
    def cnt(bts): return bts.count(b"qcom,qseecom"), bts.count(b"secapp-region")
    assert cnt(bb) == (5, 2), cnt(bb)
    print("  BASELINE verbatim binding qcom,qseecom x5 secapp-region x2")
    rng = random.Random(0xF151); cases = []
    for i in range(6): cases.append((f"trunc{i}", bb[:rng.randrange(200, len(bb))]))
    for i in range(6):
        mm = bytearray(bb)
        for _ in range(rng.randrange(1, 6)): mm[rng.randrange(len(mm))] ^= rng.randrange(1, 256)
        cases.append((f"flip{i}", bytes(mm)))
    assert len(cases) == 12
    t0 = time.monotonic()
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.txt"; cp.write_bytes(data); ts = time.monotonic()
        c = cnt(cp.read_bytes()); el = time.monotonic() - ts
        assert el < 2.0 and c[0] <= 6 and c[1] <= 5, f"fuzz {nm} bounded {c}"
        print(f"  FUZZ {nm} compat->{c[0]} secapp->{c[1]} (base(5,2)) ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline verbatim above")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    try:
        if "--seed" in sys.argv:
            TMP.mkdir(parents=True, exist_ok=True); (TMP/"seed.txt").write_text("mutated: node reg size expectation 0xe00000->0x1400000\n")
            check_live(flip=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
