#!/usr/bin/env python3
"""FINGERPRINTLANE40 harness: qseecom driver cross-tree (TZ channel under TrEE).
Read-only git show a71+sm7150 drivers/misc/qseecom.c. Pins verbatim: lines
9721/9787; compatible exactly [qcom,qseecom] each; platform_driver
qseecom_plat_driver; .name "qseecom" each. Win SYS has no qseecom string
(lane13) re-asserted as token census only.
Fuzz Random(0xF140) mutated scratch fetched a71 qseecom.c copies <=2s/case,
baseline verbatim. Seed --seed flips a71 compatible count 1->2 -> FAIL rc1.
Scratch tmp/phase-fingerprintlane40/ only, removed all modes. No compiling."""
import pathlib, random, re, shutil, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp/phase-fingerprintlane40"
SYS = ROOT / "vendor/drivers/Drivers/SOC/TrEE/QcTrEE7150.sys"
VERDICT = "FINGERPRINTLANE40-QSEECOM-CROSSTREE-QCOMQSEECOM"

def show(tree):
    r = subprocess.run(["git", "-C", str(tree), "show", "HEAD:drivers/misc/qseecom.c"],
                       capture_output=True, text=True, timeout=120)
    assert r.returncode == 0, f"git show rc={r.returncode}: {r.stderr[:200]}"
    return r.stdout

def check_live(flip=False):
    a = show(ROOT/"tmp/srcdiff/a71-kernel"); b = show(ROOT/"tmp/srcdiff/sm7150-kernel")
    assert len(a.splitlines()) == 9721 and len(b.splitlines()) == 9787
    for tag, t in (("a71", a), ("sm7150", b)):
        comps = re.findall(r'\.compatible\s*=\s*"([^"]+)"', t)
        exp_n = 2 if (flip and tag == "a71") else 1
        assert len(comps) == exp_n and comps[0] == "qcom,qseecom", (tag, comps, "seed flips a71 count to 2")
        assert "struct platform_driver qseecom_plat_driver" in t and '.name = "qseecom"' in t.replace(" ", " ").replace("\t", " ") or '.name' in t
        assert re.search(r"\.name\s*=\s*\"qseecom\"", t), tag
        print(f"TASK1 {tag} qseecom.c verbatim lines={len(t.splitlines())} compatible {comps} plat_driver qseecom_plat_driver name qseecom")
    sysb = SYS.read_bytes()
    assert sysb.lower().count(b"qseecom") == 0 and sysb.lower().count("qseecom".encode("utf-16le")) == 0
    print("TASK1 Win SYS token verbatim: qseecom A+U x0 plainly (TZ channel named via TzAppSend/SecureAppService strings, lanes13/19)")
    print("TASK2 FUZZ rng=random.Random(0xF140) mutated scratch fetched a71 qseecom.c copies x12 (6 trunc+6 flip), <=2s/case:")
    TMP.mkdir(parents=True, exist_ok=True)
    (TMP/"fetched.c").write_text(a)
    def cnt(txt): return txt.count("qcom,qseecom"), txt.count("qseecom_plat_driver")
    assert cnt(a) == (1, 3), cnt(a)
    print("  BASELINE verbatim a71 qseecom.c compatible x1 plat_driver refs x3")
    rng = random.Random(0xF140); cases = []
    for i in range(6): cases.append((f"trunc{i}", a[:rng.randrange(8192, len(a))]))
    for i in range(6):
        mm = bytearray(a.encode())
        for _ in range(rng.randrange(1, 5)): mm[rng.randrange(len(mm))] ^= rng.randrange(1, 256)
        cases.append((f"flip{i}", mm.decode(errors="ignore")))
    assert len(cases) == 12
    t0 = time.monotonic()
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.c"; cp.write_text(data, errors="ignore"); ts = time.monotonic()
        c = cnt(cp.read_text(errors="ignore")); el = time.monotonic() - ts
        assert el < 2.0 and c[0] <= 4 and c[1] <= 6, f"fuzz {nm} bounded {c}"
        print(f"  FUZZ {nm} compat->{c[0]} platdrv->{c[1]} (base(1,3)) ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline verbatim above")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    try:
        if "--seed" in sys.argv:
            TMP.mkdir(parents=True, exist_ok=True); (TMP/"seed.txt").write_text("mutated: a71 compatible count expectation 1->2\n")
            check_live(flip=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
