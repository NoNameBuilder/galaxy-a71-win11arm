#!/usr/bin/env python3
"""FINGERPRINTLANE49 harness: lane18 INF edit -> CAT staleness re-pin (read-only).
Pins verbatim: INF sha256 16f69dd7... post-lane18 (pre-fix e794391f in lane18
harness), PlayReady/DxHdcp2 Enabled=0 lines; CAT sha256 68559e08... 11036B
unchanged, UTF16 members qctree8150.sys/.inf x2 + QCOM1476 x0 (8150-era names
stale vs current INF stem/HWID). Any INF byte change stales catalog plainly.
Fuzz Random(0xF149) mutated scratch CAT copies <=2s/case, baseline verbatim.
Seed --seed flips INF-sha expectation prefix -> FAIL rc1.
Scratch tmp/phase-fingerprintlane49/ only, removed all modes. No compiling."""
import hashlib, pathlib, random, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp/phase-fingerprintlane49"
BASE = ROOT / "vendor/drivers/Drivers/SOC/TrEE"
VERDICT = "FINGERPRINTLANE49-CAT-STALE-POSTLANE18-REPIN"
INF_SHA = "16f69dd7f99c46cc6e0a3afa74c14a87d9535d57c85cb962d113f73cb0cce35f"
CAT_SHA = "68559e081959705d5c1b5009347cd55ec515929dbf0889d145f1ee8afa0ea2e3"

def uc(b, s): return b.lower().count(s.lower().encode("utf-16le"))

def check_live(flip=False):
    inf_b = (BASE/"QcTrEE7150.inf").read_bytes(); inf = inf_b.decode("utf-16")
    exp_sha = ("e794391f" + INF_SHA[8:]) if flip else INF_SHA
    assert hashlib.sha256(inf_b).hexdigest() == exp_sha, "seed flips INF sha prefix to pre-fix"
    assert hashlib.sha256(inf_b).hexdigest().startswith("16f69dd7")
    for svc in ("PlayReadyService", "DxHdcp2Service"):
        lines = [l for l in inf.splitlines() if svc in l and "Enabled" in l]
        assert len(lines) == 1 and ",    0" in lines[0], (svc, lines)
    print("TASK1 INF post-lane18 verbatim: sha16f69dd7... PlayReady+DxHdcp2 Enabled=0 L129/L217 (pre-fix sha in lane18 harness)")
    cat = (BASE/"QcTrEE7150.cat").read_bytes()
    assert len(cat) == 11036 and hashlib.sha256(cat).hexdigest() == CAT_SHA
    assert uc(cat, "qctree8150.sys") == 2 and uc(cat, "qctree8150.inf") == 2 and uc(cat, "QCOM1476") == 0 and uc(cat, "QcTrEE7150.inf") == 0
    print("TASK1 CAT verbatim: 11036B sha68559e08... members qctree8150.* x2, QCOM1476/QcTrEE7150.inf x0 — catalog predates lane18 edit + wrong stem/HWID")
    print("TASK1 staleness plainly: INF bytes changed lane18, catalog hashes old INF, so CAT stale regardless of name defects; regen per QCTREE-CAT-REGEN-SPEC.txt on Windows host (binary read-only here)")
    print("TASK2 FUZZ rng=random.Random(0xF149) mutated scratch CAT copies x12 (6 trunc+6 flip), <=2s/case:")
    TMP.mkdir(parents=True, exist_ok=True)
    (TMP/"base.cat").write_bytes(cat)
    def cnt(bb): return uc(bb, "qctree8150"), bb.count(bytes.fromhex("30822b18"))
    assert cnt(cat) == (4, 1), cnt(cat)
    print("  BASELINE verbatim CAT qctree8150-U x4 PKCS7head x1")
    rng = random.Random(0xF149); cases = []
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
        assert el < 2.0 and c[0] <= 8 and c[1] <= 3, f"fuzz {nm} bounded {c}"
        print(f"  FUZZ {nm} len={len(data)} wrong8150->{c[0]} head->{c[1]} (base(4,1)) ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline verbatim above")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    try:
        if "--seed" in sys.argv:
            TMP.mkdir(parents=True, exist_ok=True); (TMP/"seed.txt").write_text("mutated: INF sha expectation prefix flipped\n")
            check_live(flip=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
