#!/usr/bin/env python3
"""FINGERPRINTLANE73 harness (close-out 2/3): TrEE INF/.cat/signer blockers final list.
Pins live once each: INF sha16f69dd7 + PlayReady/DxHdcp2 Enabled0 + Biometric
fingerpr block; CAT 11036B sha68559e08 members qctree8150 x2 HWID qcom0576,
QCOM1476/QcTrEE7150.inf x0; signer CNs/validity via openssl parse; SYS 8180
stems (PDB+VERSIONINFO); both spec files carry blocker sections (no new text).
Fuzz Random(0xF173) mutated scratch CAT copies <=2s/case, baseline verbatim.
Seed --seed flips CAT HWID expectation -> FAIL rc1.
Scratch tmp/phase-fingerprintlane73/ only, removed all modes. No compiling."""
import hashlib, pathlib, random, shutil, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp/phase-fingerprintlane73"
BASE = ROOT/"vendor/drivers/Drivers/SOC/TrEE"
VERDICT = "FINGERPRINTLANE73-CLOSEOUT-TREE-BLOCKERS-FINAL"

def uc(b, s): return b.lower().count(s.lower().encode("utf-16le"))

def check_live(flip=False):
    inf_b = (BASE/"QcTrEE7150.inf").read_bytes(); inf = inf_b.decode("utf-16")
    assert hashlib.sha256(inf_b).hexdigest() == "16f69dd7f99c46cc6e0a3afa74c14a87d9535d57c85cb962d113f73cb0cce35f"
    for svc in ("PlayReadyService", "DxHdcp2Service"):
        ls = [l for l in inf.splitlines() if svc in l and "Enabled" in l]
        assert len(ls) == 1 and ",    0" in ls[0], (svc, ls)
    assert '"fingerpr"' in inf and '"fingerpr.mbn"' in inf
    print("TASK1 INF blockers/fixes verbatim: sha16f69dd7 post-lane18, PlayReady+DxHdcp2 Enabled=0, Biometric fingerpr/fingerpr.mbn enabled-intact")
    cat = (BASE/"QcTrEE7150.cat").read_bytes()
    assert len(cat) == 11036 and hashlib.sha256(cat).hexdigest().startswith("68559e08")
    exp_hwid = 1 if flip else 0
    assert uc(cat, "QCOM1476") == exp_hwid and uc(cat, "qcom0576") == 1 and uc(cat, "qctree8150.sys") == 2 and uc(cat, "QcTrEE7150.inf") == 0, ("seed flips QCOM1476 expectation to present", uc(cat, "QCOM1476"))
    print("TASK1 CAT blockers verbatim: 11036B sha68559e08, members qctree8150.* x2, HWID qcom0576 x1, QCOM1476/QcTrEE7150.inf x0 — stale stem+HID+pre-lane18 hashes")
    r = subprocess.run(["openssl", "pkcs7", "-inform", "DER", "-in", str(BASE/"QcTrEE7150.cat"),
                        "-print_certs", "-text", "-noout"], capture_output=True, text=True, timeout=60)
    assert r.returncode == 0 and "CN=Windows On Andromeda KMCI Codesigning" in r.stdout
    assert "CN=Windows On Andromeda Production PCA 2023" in r.stdout and "Dec 31 23:59:59 2039" in r.stdout
    print("TASK1 signer blocker verbatim: Andromeda KMCI Codesigning / PCA 2023 / ..2039 — regen needs production chain (Windows host)")
    sysb = (BASE/"QcTrEE7150.sys").read_bytes()
    assert sysb.count(b"QcTrEE8180.pdb") == 1 and sysb.decode("utf-16le", errors="ignore").count("QcTrEE8180.sys") == 2
    print("TASK1 SYS stem blockers verbatim: PDB8180 x1 + VERSIONINFO QcTrEE8180.sys x2 vs shipped 7150 names (vendor confirm/replace, proposal lane46/56)")
    catspec = (BASE/"QCTREE-CAT-REGEN-SPEC.txt").read_text(); etspec = (BASE/"ET713-SPI6-SPEC.txt").read_text()
    for tok in ["REQUIRED CATALOG INPUTS (exact, post lane18 INF)", "SIGNER CENSUS (lane57,", "MEMBER-HASH ENCODING (probe, lane34):"]:
        assert tok in catspec, tok
    for tok in ["SYS PROVENANCE PROPOSAL (PDB stem; lane41/46 census, proposal only)", "VERSIONINFO (lane56)", "DEBUG DIR (lane58)"]:
        assert tok in etspec, tok
    print("TASK1 specs complete verbatim: CAT regen spec sections + ET713 spec provenance/versioninfo/debug present — blockers listed once, no new text needed")
    print("TASK2 FUZZ rng=random.Random(0xF173) mutated scratch CAT copies x12 (6 trunc+6 flip), <=2s/case:")
    TMP.mkdir(parents=True, exist_ok=True)
    (TMP/"base.cat").write_bytes(cat)
    def cnt(bb): return uc(bb, "qcom0576"), uc(bb, "QCOM1476")
    assert cnt(cat) == (1, 0), cnt(cat)
    print("  BASELINE verbatim CAT qcom0576-U x1 QCOM1476-U x0")
    rng = random.Random(0xF173); cases = []
    for i in range(6): cases.append((f"trunc{i}", cat[:rng.randrange(512, len(cat))]))
    for i in range(6):
        mm = bytearray(cat)
        for _ in range(rng.randrange(1, 6)): mm[rng.randrange(len(mm))] ^= rng.randrange(1, 256)
        cases.append((f"flip{i}", bytes(mm)))
    assert len(cases) == 12
    t0 = time.monotonic()
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.cat"; cp.write_bytes(data); ts = time.monotonic()
        c = cnt(cp.read_bytes()); el = time.monotonic() - ts
        assert el < 2.0 and c[0] <= 4 and c[1] <= 3, f"fuzz {nm} bounded {c}"
        print(f"  FUZZ {nm} len={len(data)} wronghwid->{c[0]} righthwid->{c[1]} (base(1,0)) ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline verbatim above")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    try:
        if "--seed" in sys.argv:
            TMP.mkdir(parents=True, exist_ok=True); (TMP/"seed.txt").write_text("mutated: CAT QCOM1476 expectation\n")
            check_live(flip=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
