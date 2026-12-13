#!/usr/bin/env python3
"""FINGERPRINTLANE28 harness: devcfg hashed-entry probe (negative, strengthened).
Harness re-streams BL devcfg.mbn.lz4 only (read-only) to scratch, sha pinned
9003bcf0.../47696B (lane27 log). Computes crc32/fnv1a/fnv1/djb2 of 3 fingerprint
keys + 2 control keys (hdcp1_storage_type, kernel_version): LE32 hits x0 for
every algo/key incl. controls -> hash-probe method invalid for this format,
values remain UNKNOWN (not absent). UTF-16LE key forms x0; LE32 50000000 x0.
Fuzz Random(0xF128) mutated scratch devcfg copies <=2s/case, baseline verbatim.
Seed --seed flips control crc32-hit expectation 0->1 -> FAIL rc1.
Scratch tmp/phase-fingerprintlane28/ only, removed all modes. No compiling."""
import hashlib, pathlib, random, shutil, struct, subprocess, sys, tarfile, time, zipfile, zlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp/phase-fingerprintlane28"
BLZIP = pathlib.Path("/home/signalss/Downloads/BL_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip")
VERDICT = "FINGERPRINTLANE28-DEVCFG-HASHPROBE-X0-CONTROLS-VALUES-UNKNOWN"
DEVCFG_SHA = "9003bcf08fafdf07ccc76d4dcbe3857c84f3b9469bee1dea5c21c07c8110797a"
KEYS = [b"fingerprint_qsee_spidev_id", b"fingerprint_qsee_spidev_speed", b"fingerprint_oem_config_enable",
        b"hdcp1_storage_type", b"kernel_version"]

def fnv1a(s):
    h = 0x811c9dc5
    for c in s: h = ((h ^ c) * 0x01000193) & 0xFFFFFFFF
    return h
def fnv1(s):
    h = 0x811c9dc5
    for c in s: h = ((h * 0x01000193) & 0xFFFFFFFF) ^ c
    return h
def djb2(s):
    h = 5381
    for c in s: h = ((h * 33) + c) & 0xFFFFFFFF
    return h

def extract_devcfg():
    inner = [i.filename for i in zipfile.ZipFile(BLZIP).infolist() if i.filename.endswith(".tar.md5")][0]
    with zipfile.ZipFile(BLZIP) as z:
        with z.open(inner) as raw:
            tf = tarfile.open(fileobj=raw, mode="r|")
            for m in tf:
                if m.name == "devcfg.mbn.lz4":
                    data = tf.extractfile(m).read()
                    r = subprocess.run(["lz4", "-dc"], input=data, capture_output=True, timeout=60)
                    assert r.returncode == 0
                    return r.stdout
                ex = tf.extractfile(m)
                if ex:
                    while ex.read(1048576): pass
    raise AssertionError("devcfg member not found")

def check_live(flip=False):
    b = extract_devcfg()
    assert len(b) == 47696 and hashlib.sha256(b).hexdigest() == DEVCFG_SHA
    TMP.mkdir(parents=True, exist_ok=True)
    (TMP/"devcfg.mbn").write_bytes(b)
    algos = {"crc32": lambda s: zlib.crc32(s) & 0xFFFFFFFF, "fnv1a": fnv1a, "fnv1": fnv1, "djb2": djb2}
    total_hits = 0
    for tok in KEYS:
        assert b.count(tok) >= 1 and b.count(tok.decode().encode("utf-16le")) == 0, tok
        for an, fn in algos.items():
            c = b.count(struct.pack("<I", fn(tok)))
            expc = 1 if (flip and tok == b"kernel_version" and an == "crc32") else 0
            assert c == expc, (tok, an, c, "seed flips control crc32 expectation to 1")
            total_hits += c
    assert total_hits == 0
    assert b.count(struct.pack("<I", 50000000)) == 0 and b.count(struct.pack("<I", 20000000)) == 0
    print(f"TASK1 hash probe verbatim: crc32/fnv1a/fnv1/djb2 LE32 hits x0 for 3 fingerprint keys + 2 controls (hdcp1_storage_type, kernel_version) in devcfg 47696B sha={DEVCFG_SHA[:8]}; UTF16 forms x0; LE32 50000000/20000000 x0")
    print("TASK1 strengthened negative plainly: control keys expected present also hash-probe x0, so probe method/format assumption invalid; id/speed numeric values remain UNKNOWN host-side (lane27 verdict stands, no guessed values anywhere)")
    print("TASK2 FUZZ rng=random.Random(0xF128) mutated scratch devcfg copies x12 (6 trunc+6 flip), <=2s/case:")
    def cnt(bb):
        return bb.count(b"fingerprint_qsee_spidev_id"), bb.count(struct.pack("<I", zlib.crc32(b"kernel_version") & 0xFFFFFFFF))
    assert cnt(b) == (1, 0)
    print("  BASELINE verbatim devcfg spidev_id-string x1 control-crc32 x0")
    rng = random.Random(0xF128); cases = []
    for i in range(6): cases.append((f"trunc{i}", b[:rng.randrange(4096, len(b))]))
    for i in range(6):
        mm = bytearray(b)
        for _ in range(rng.randrange(1, 6)): mm[rng.randrange(len(mm))] ^= rng.randrange(1, 256)
        cases.append((f"flip{i}", bytes(mm)))
    assert len(cases) == 12
    t0 = time.monotonic()
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.mbn"; cp.write_bytes(data); ts = time.monotonic()
        c = cnt(cp.read_bytes()); el = time.monotonic() - ts
        assert el < 2.0 and c[0] <= 2 and c[1] <= 2, f"fuzz {nm} bounded {c}"
        print(f"  FUZZ {nm} spidevstr->{c[0]} ctrlcrc->{c[1]} (base(1,0)) ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline verbatim above")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    try:
        if "--seed" in sys.argv:
            TMP.mkdir(parents=True, exist_ok=True); (TMP/"seed.txt").write_text("mutated: control crc32-hit expectation 0->1\n")
            check_live(flip=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
