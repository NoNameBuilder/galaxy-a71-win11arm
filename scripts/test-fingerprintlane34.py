#!/usr/bin/env python3
"""FINGERPRINTLANE34 harness: CAT member-hash encoding probe (negative).
Recomputes live: sha1/md5/sha256 over raw/name+raw/raw+name/UTF16name+raw/
lowername+raw for fingerpr.mbn/rtic.mbn/QcTrEE7150.sys -> bytes in CAT x0 all;
sha256 hex ASCII/UTF16 x0. Spec MEMBER-HASH paragraph asserted. Encoding or
8150-version mismatch UNKNOWN plainly; regen tool computes hashes.
Fuzz Random(0xF134) mutated scratch CAT copies <=2s/case, baseline verbatim.
Seed --seed flips probe-hit expectation 0->1 (fingerpr sha256 raw) -> FAIL rc1.
Scratch tmp/phase-fingerprintlane34/ only, removed all modes. No compiling."""
import hashlib, pathlib, random, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp/phase-fingerprintlane34"
BASE = ROOT / "vendor/drivers/Drivers/SOC/TrEE"
SPEC = BASE / "QCTREE-CAT-REGEN-SPEC.txt"
VERDICT = "FINGERPRINTLANE34-CAT-HASH-ENCODING-UNKNOWN-NOMANUALINPUT"

def variants(name, data):
    return {"raw": data, "name+raw": name.encode()+data, "raw+name": data+name.encode(),
            "uname+raw": name.encode("utf-16le")+data, "lower+raw": name.lower().encode()+data}

def check_live(flip=False):
    cat = (BASE/"QcTrEE7150.cat").read_bytes()
    hits = 0; probes = 0
    for name in ("fingerpr.mbn", "rtic.mbn", "QcTrEE7150.sys"):
        data = (BASE/name).read_bytes()
        for vn, v in variants(name, data).items():
            for alg in ("sha1", "md5", "sha256"):
                c = cat.count(getattr(hashlib, alg)(v).digest()); probes += 1
                expc = 1 if (flip and name == "fingerpr.mbn" and vn == "raw" and alg == "sha256") else 0
                assert c == expc, (name, vn, alg, c, "seed flips fingerpr sha256 expectation to 1")
                hits += c
    assert hits == 0 or flip
    h = hashlib.sha256((BASE/"fingerpr.mbn").read_bytes()).hexdigest()
    assert cat.count(h.encode()) == 0 and cat.count(h.encode("utf-16le")) == 0 and cat.count(h.upper().encode()) == 0
    print(f"TASK1 CAT hash probe verbatim: {probes} digest probes (3 members x5 variants x3 algos) x0 in cat; sha256 hex A/U/upper x0")
    spec = SPEC.read_text()
    assert "MEMBER-HASH ENCODING (probe, lane34)" in spec and "all x0 in cat" in spec
    print("TASK1 verdict plainly: encoding/version-match UNKNOWN host-side (8150 members may hash differently); no manual hash input needed, inf2cat computes")
    print("TASK2 FUZZ rng=random.Random(0xF134) mutated scratch CAT copies x12 (6 trunc+6 flip), <=2s/case:")
    TMP.mkdir(parents=True, exist_ok=True)
    (TMP/"base.cat").write_bytes(cat)
    def cnt(bb): return bb.count(b"qcom0576".decode().encode("utf-16le").lower()), bb.count(bytes.fromhex("30822b18"))
    assert cnt(cat) == (1, 1), cnt(cat)
    print("  BASELINE verbatim CAT qcom0576-U x1 PKCS7head x1")
    rng = random.Random(0xF134); cases = []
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
        assert el < 2.0 and c[0] <= 3 and c[1] <= 3, f"fuzz {nm} bounded {c}"
        print(f"  FUZZ {nm} len={len(data)} hw0576->{c[0]} head->{c[1]} (base(1,1)) ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline verbatim above")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    try:
        if "--seed" in sys.argv:
            TMP.mkdir(parents=True, exist_ok=True); (TMP/"seed.txt").write_text("mutated: fingerpr sha256-hit expectation 0->1\n")
            check_live(flip=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
