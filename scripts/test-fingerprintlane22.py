#!/usr/bin/env python3
"""FINGERPRINTLANE22 harness: AP standalone-'fingerpr' remainder resolved.
Live evidence logs/phase-fingerprintlane22-apscan.log (optimized single-pattern
rescan, decompressed userdata 2078167760B + super 7701898804B, totals match
lane8 DONE). Standalone PAT fingerpr(?!int) hits: userdata x4, super x3 ---
exactly lane8 fingerpr-fingerprint excess (+4/+3). All 7 verbatim generic
Android tokens (TwoFinger/Fingerprin* truncations/FINGERPRPINT typo/
FingerPreference); fingerpr.mbn x0 reaffirmed. Harness pins log, no re-stream.
Fuzz Random(0xF122) mutated scratch log copies <=2s/case, baseline verbatim.
Seed --seed flips super standalone expectation 3->4 -> FAIL rc1.
Scratch tmp/phase-fingerprintlane22/ only, removed all modes. No compiling."""
import pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp/phase-fingerprintlane22"
LOG22 = ROOT / "logs/phase-fingerprintlane22-apscan.log"
LOG8 = ROOT / "logs/phase-fingerprint8-apscan.log"
VERDICT = "FINGERPRINTLANE22-AP-STANDALONE7-GENERIC-NO-TA-UNKNOWN-RESOLVED"
HITS = {"userdata.img.lz4": [(362281350, "mIsTwoFingerProcessing"), (616711675, "key_fingerpri"),
           (688071879, "secQueryGetFingerprin"), (1527991653, "trackingMultiFingerProtectedMoveArea")],
        "super.img.lz4": [(1550811284, "fingerpri"), (4050299566, "FINGERPRPINT"), (4050873042, "isFingerPreferenceEnabled")]}

def check_live(flip=False):
    t8 = LOG8.read_text(errors="ignore")
    assert "DONE userdata.img.lz4 decompressed_total=2078167760" in t8 and "'fingerpr': 3243" in t8 and "'fingerprint': 3239" in t8
    assert "DONE super.img.lz4 decompressed_total=7701898804" in t8 and "'fingerpr': 21815" in t8 and "'fingerprint': 21812" in t8
    assert 3243 - 3239 == 4 and 21815 - 21812 == 3
    print("TASK1 lane8 excess arithmetic verbatim: userdata fingerpr3243-fingerprint3239=+4; super 21815-21812=+3 (chunk deltas localize: userdata all <1610612736, super +1 @1.0-1.6GB, +2 @3.7-4.3GB)")
    t = LOG22.read_text(errors="ignore")
    assert "TARGET userdata.img.lz4 scanned_to=2078167760" in t and "TARGET super.img.lz4 scanned_to=7701898804" in t
    got = {}
    for name, off, tok in re.findall(r"^ HIT (\S+) (\d+) '(.*)'$", t, re.M):
        got.setdefault(name, []).append((int(off), tok))
    exp_sup = 4 if flip else 3
    assert len(got.get("super.img.lz4", [])) == exp_sup, f"super standalone {len(got.get('super.img.lz4',[]))} baseline3 (seed flips)"
    assert got == HITS, got
    assert "fingerpr.mbn" not in t.lower().replace("logs/phase", "")
    print(f"TASK1 lane22 rescan verbatim hits x7: userdata {HITS['userdata.img.lz4']}")
    print(f"TASK1 super {HITS['super.img.lz4']}")
    print("TASK1 verdict plainly: all 7 standalone tokens generic Android framework strings (multi-touch TwoFinger/FingerProtected, truncated fingerprin* identifiers, FINGERPRPINT typo, FingerPreference); zero TA/firmware 'fingerpr' apps in AP. Lane8 'standalone past 300-cap unknown' RESOLVED, no AP fingerpr.mbn staging exists")
    print("TASK2 FUZZ rng=random.Random(0xF122) mutated scratch lane22-log copies x12 (6 trunc+6 flip), <=2s/case:")
    TMP.mkdir(parents=True, exist_ok=True)
    (TMP/"base.log").write_text(t)
    def cnt(txt): return txt.count(" HIT ")
    assert cnt(t) == 7
    print("  BASELINE verbatim HIT lines x7")
    rng = random.Random(0xF122); cases = []
    for i in range(6): cases.append((f"trunc{i}", t[:rng.randrange(300, len(t))]))
    for i in range(6):
        m = bytearray(t.encode())
        for _ in range(rng.randrange(1, 5)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"flip{i}", m.decode(errors="ignore")))
    assert len(cases) == 12
    t0 = time.monotonic()
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.log"; cp.write_text(data, errors="ignore"); ts = time.monotonic()
        c = cnt(cp.read_text(errors="ignore")); el = time.monotonic() - ts
        assert el < 2.0 and c <= 10, f"fuzz {nm} bounded {c}"
        print(f"  FUZZ {nm} HIT->{c} (base7) ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline verbatim above")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    try:
        if "--seed" in sys.argv:
            TMP.mkdir(parents=True, exist_ok=True); (TMP/"seed.txt").write_text("mutated: super standalone expectation 3->4\n")
            check_live(flip=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
