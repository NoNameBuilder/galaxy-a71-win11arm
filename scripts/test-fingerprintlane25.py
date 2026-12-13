#!/usr/bin/env python3
"""FINGERPRINTLANE25 harness: QCTREE-CAT-REGEN-SPEC.txt vs live CAT/INF/files.
Pins current CAT census (11036B sha68559e08, PKCS7 head 30822b18, UTF16LE member
names x2: qctree8150.sys/.inf WRONG + 5 mbn right, qcom0576 U x1, QCOM1476/
QcTrEE7150.sys/.inf U x0, plain digests x0) and required regen inputs x7 members
(INF+CopyFiles6) sha256+size each, HWID ACPI\\QCOM1476 INF line, excl. x3 mbn.
CAT binary read-only, no regen/build performed; spec is the proposal.
Fuzz Random(0xF125) mutated scratch spec copies <=2s/case, baseline verbatim.
Seed --seed flips required-member count 7->8 -> FAIL rc1.
Scratch tmp/phase-fingerprintlane25/ only, removed all modes. No compiling."""
import hashlib, pathlib, random, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp/phase-fingerprintlane25"
BASE = ROOT / "vendor/drivers/Drivers/SOC/TrEE"
SPEC = BASE / "QCTREE-CAT-REGEN-SPEC.txt"
VERDICT = "FINGERPRINTLANE25-CAT-REGEN-SPEC-MEMBERS7-HWID1476-PROPOSALONLY"
MEMBERS7 = [("QcTrEE7150.inf", 28308, "16f69dd7f99c46cc6e0a3afa74c14a87d9535d57c85cb962d113f73cb0cce35f"),
 ("QcTrEE7150.sys", 194336, "12a5fdbd28f68aa8f801db4a90a56b21446008570b6b95410f5bb7eb611e4ded"),
 ("fingerpr.mbn", 5364384, "56ad3ed47e687f728e218f0595fe0768961cc48502ef6927c17961948b2680ea"),
 ("hdcp1.mbn", 45124, "2b7c6e200878871d4a4a20971cabfbcf11c1dd531a9437fe3867644bdca64065"),
 ("hdcp2p2.mbn", 115462, "4a9d964b6a271d012de0b8c383b8c29cfc607d3eb8c7b6c5c80db4ee9c3f6023"),
 ("hdcpsrm.mbn", 36610, "b97b3d04b60b88b8043a909a6e64a378263faf822cde0282edbc64e3ce716ab4"),
 ("rtic.mbn", 304543, "0f1e7d1bd986067ecc289c11e881cc33a3352a4bf0fb99bac9611b087b210e48")]

def ucount(b, s): return b.lower().count(s.lower().encode("utf-16le"))
def acount(b, s): return b.lower().count(s.lower().encode())

def check_live(flip=False):
    cat = (BASE/"QcTrEE7150.cat").read_bytes()
    assert len(cat) == 11036 and hashlib.sha256(cat).hexdigest() == "68559e081959705d5c1b5009347cd55ec515929dbf0889d145f1ee8afa0ea2e3" and cat[:4] == bytes.fromhex("30822b18")
    for wrong in ("qctree8150.sys", "qctree8150.inf"):
        assert ucount(cat, wrong) == 2 and acount(cat, wrong) == 0, wrong
    for right in ("fingerpr.mbn", "rtic.mbn", "hdcp1.mbn", "hdcp2p2.mbn", "hdcpsrm.mbn"):
        assert ucount(cat, right) == 2, right
    assert ucount(cat, "qcom0576") == 1 and ucount(cat, "QCOM1476") == 0 and ucount(cat, "QcTrEE7150.sys") == 0 and ucount(cat, "QcTrEE7150.inf") == 0
    for name, size, sha in MEMBERS7:
        if name.endswith((".mbn", ".sys")):
            assert cat.count(hashlib.sha256((BASE/name).read_bytes()).digest()) == 0, name
    print("TASK1 current CAT verbatim: 11036B sha68559e08 PKCS7; UTF16LE wrong members qctree8150.sys/.inf x2 each + 5 mbn x2 each; HWID qcom0576 x1 vs QCOM1476 x0; correct sys/inf names x0; plain sha256 digests x0")
    inf = (BASE/"QcTrEE7150.inf").read_bytes().decode("utf-16")
    assert "%QcTrEE.DeviceDesc% = QcTrEE, ACPI\\QCOM1476" in inf
    assert "[Standard.NTARM64.10.0...16299]" in inf and "CatalogFile = QcTrEE7150.cat" in inf
    exp_n = 8 if flip else 7
    assert len(MEMBERS7) == exp_n, f"required members {len(MEMBERS7)} baseline7 (seed flips)"
    spec = SPEC.read_text()
    for name, size, sha in MEMBERS7:
        fb = (BASE/name).read_bytes()
        assert len(fb) == size and hashlib.sha256(fb).hexdigest() == sha, name
        assert name in spec and sha in spec and str(size) in spec, name
    for excl in ("apttestapp.mbn", "dxhdcp2.mbn", "pr_3_wp.mbn"):
        assert excl in spec and not (BASE/excl).exists(), excl
    assert "ACPI\\QCOM1476" in spec and "qctree8150" in spec and "inf2cat" in spec
    print(f"TASK1 required regen inputs x7 verbatim sha256+size each in spec { [m[0] for m in MEMBERS7] }; HWID ACPI\\QCOM1476 INF Models line; excluded apttestapp/dxhdcp2/pr_3_wp absent disk+spec-listed; ET713/CAT spec .txt excluded")
    print("TASK1 proposal-only plainly: CAT binary read-only this lane, no inf2cat/signtool/build run (standing no-compile order); regen on Windows SDK host after member freeze, then acceptance checks in spec")
    print("TASK2 FUZZ rng=random.Random(0xF125) mutated scratch spec copies x12 (6 trunc+6 flip), <=2s/case:")
    TMP.mkdir(parents=True, exist_ok=True)
    spec_b = SPEC.read_bytes(); (TMP/"base.spec.txt").write_bytes(spec_b)
    def cnt(txt): return txt.count("QcTrEE7150.cat"), txt.count("qctree8150")
    assert cnt(spec) == (5, 3), cnt(spec)
    print(f"  BASELINE verbatim spec QcTrEE7150.cat x{cnt(spec)[0]} qctree8150 x{cnt(spec)[1]} sha={hashlib.sha256(spec_b).hexdigest()[:8]}")
    rng = random.Random(0xF125); cases = []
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
        assert el < 2.0 and c[0] <= 6 and c[1] <= 8, f"fuzz {nm} bounded {c}"
        print(f"  FUZZ {nm} cat->{c[0]} wrong8150->{c[1]} (base{cnt(spec)}) ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline verbatim above")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    try:
        if "--seed" in sys.argv:
            TMP.mkdir(parents=True, exist_ok=True); (TMP/"seed.txt").write_text("mutated: required-member expectation 7->8\n")
            check_live(flip=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
