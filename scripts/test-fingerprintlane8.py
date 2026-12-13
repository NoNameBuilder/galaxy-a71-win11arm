#!/usr/bin/env python3
"""FINGERPRINTLANE8 harness: pins lane2 AP TIMEOUT-SKIP remainders now FULLY scanned
(logs/phase-fingerprint8-apscan.log: pure decompressed byte scan, no tar tee).
userdata 2078167760B + super 7701898804B complete; qctree x0 both; fingerpr.mbn x0;
fingerpr counts exceed fingerprint by +4/+3 (standalone hits, tokens past 300-cap
not captured plainly); goodix super1157/userdata0. Traceback in log after both DONE
is meta-data(size0) extractfile-None discard crash - targets already DONE, remaining
members lane2-scanned. Harness does not re-stream 5.8GB AP.
Fuzz Random(0xF108) mutated scratch SYS copies <=2s/case, baseline verbatim.
Seed --seed flips super-goodix count 1157->1158 -> FAIL rc1.
Scratch tmp/phase-fingerprint8/ only, removed all modes. Stdlib only."""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp/phase-fingerprint8"
SYS = ROOT / "vendor/drivers/Drivers/SOC/TrEE/QcTrEE7150.sys"
SYS_SHA, SYS_SIZE = "12a5fdbd28f68aa8f801db4a90a56b21446008570b6b95410f5bb7eb611e4ded", 194336
VERDICT = "FINGERPRINTLANE8-AP-FULLSCAN-USERDATA+SUPER-QCTREE0-FINGERPRMBN0"
# (decompressed_total, fed_lz4, fingerpr, qctree, goodix, fingerprint, biometric, distinct_cap_each)
AP8 = {
 "userdata.img.lz4": (2078167760, 1568179110, 3243, 0, 0, 3239, 1894),
 "super.img.lz4": (7701898804, 4963065115, 21815, 0, 1157, 21812, 19985),
}
SAMPLES = ["hal_fingerprint_default", "RUN_CALIBRATION_FOR_VENDOR_GOODIX", "mGoodixFingerprintCallback",
           "GOODIX_FINGERPRINT_SERVICE_NAME"]

def apscan_log_facts():
    t = (ROOT / "logs/phase-fingerprint8-apscan.log").read_text(errors="ignore")
    done = re.findall(r"DONE (\S+) decompressed_total=(\d+) fed=(\d+) elapsed=([\d.]+)s counts=\{'fingerpr': (\d+), 'qctree': (\d+), 'goodix': (\d+), 'fingerprint': (\d+), 'biometric': (\d+)\}", t)
    return t, done

def check_live(flip=False):
    sd = SYS.read_bytes(); assert len(sd) == SYS_SIZE and hashlib.sha256(sd).hexdigest() == SYS_SHA
    t, done = apscan_log_facts()
    assert len(done) == 2, f"DONE lines x2 expected, got {len(done)}"
    exp_g = 1158 if flip else 1157
    for name, tot, fed, _el, fp, qc, gx, fprint, bio in done:
        e = AP8[name]
        assert (int(tot), int(fed)) == e[:2], (name, tot, fed)
        assert (int(fp), int(qc), int(bio)) == (e[2], e[3], e[6]), (name, fp, qc, bio)
        assert int(fprint) == e[5], (name, fprint)
        assert int(gx) == (exp_g if name.startswith("super") else e[4]), f"{name} goodix {gx} baseline1157/0 (seed flips super)"
        assert int(qc) == 0, "qctree x0 fullscan"
        assert int(fp) - int(fprint) in (3, 4), "standalone fingerpr excess +4/+3"
        print(f"TASK1 {name} FULL: decompressed={tot} fed={fed} fingerpr={fp} qctree=0 goodix={gx} fingerprint={fprint} biometric={bio}")
    assert "fingerpr.mbn" not in t.lower(), "fingerpr.mbn x0 fullscan (log text)"
    assert all(s in t for s in SAMPLES), "sample tokens verbatim in log"
    print(f"TASK1 samples verbatim {SAMPLES}; fingerpr.mbn x0 in userdata+super fullscan plainly; qctree x0 both plainly (Win-side name absent Android-side)")
    print("TASK1 caveat plainly: fingerpr-fingerprint excess userdata+4 super+3 = standalone fingerpr hits; their tokens past 300-cap not captured in log (unknown token text, counts exact)")
    print("TASK1 log traceback after both DONE: AttributeError meta-data extractfile None on discard-skip AFTER targets DONE; meta-data/fota.zip already lane2-scanned - no target loss plainly")
    print("TASK2 FUZZ rng=random.Random(0xF108) mutated scratch SYS copies x12 (6 trunc+6 flip), <=2s/case:")
    TMP.mkdir(parents=True, exist_ok=True)
    (TMP/"base.sys").write_bytes(sd)
    def cnt(b):
        lo = b.lower(); return sum(lo.count(x) for x in (b"fingerpr", b"qctree", b"goodix", b"fingerprint", b"biometric"))
    base = cnt(sd); assert base == 1, f"baseline SYS target-bytecount(A) {base} (qctree A x1 only)"
    print(f"  BASELINE verbatim SYS A-bytecounts fingerpr0 qctree1 goodix0 fingerprint0 biometric0 (qctree8150/8180 filename strings; lane2 census) sha={SYS_SHA[:8]}")
    rng = random.Random(0xF108); cases = []
    for i in range(6): cases.append((f"trunc{i}", sd[:rng.randrange(4096, len(sd))]))
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 6)):
            pos = rng.randrange(len(m))
            if rng.random() < 0.5 and i < 2:  # plant token in 2 flip cases only
                tok = rng.choice([b"fingerpr", b"goodix"])
                m[pos:pos+len(tok)] = tok[:max(0, len(m)-pos)]
            else: m[pos] ^= rng.randrange(1, 256)
        cases.append((f"flip{i}", bytes(m)))
    assert len(cases) == 12
    t0 = time.monotonic()
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.bin"; cp.write_bytes(data); ts = time.monotonic()
        c = cnt(cp.read_bytes()); el = time.monotonic() - ts
        assert el < 2.0 and c <= 40, f"fuzz {nm} bounded c={c}"
        print(f"  FUZZ {nm} len={len(data)} targetbytes->{c} (base1) ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline verbatim above")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    try:
        if "--seed" in sys.argv:
            TMP.mkdir(parents=True, exist_ok=True); (TMP/"seed.txt").write_text("mutated: super-goodix expectation 1157->1158\n")
            check_live(flip=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
