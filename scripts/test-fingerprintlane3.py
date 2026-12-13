#!/usr/bin/env python3
"""FINGERPRINTLANE3 harness: fingerpr.mbn firmware census (ELF32 ARM MBn, Goodix TA
strings) + QcTrEE7150.sys SecureApp registry-key cluster vs INF BiometricService keys.
A+U runs>=4 case-insensitive substring census. Fuzz Random(0xF103) mutated scratch
SYS/MBN copies <=2s/case, unmutated baseline verbatim. Seed --seed flips goodix-run
expectation 4->5 -> FAIL rc1. Scratch tmp/phase-fingerprint3/ only, removed all modes.
Stdlib only. No audit doc. Read-only vendor."""
import hashlib, pathlib, random, re, shutil, struct, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp/phase-fingerprint3"
MBN = ROOT / "vendor/drivers/Drivers/SOC/TrEE/fingerpr.mbn"
SYS = ROOT / "vendor/drivers/Drivers/SOC/TrEE/QcTrEE7150.sys"
MBN_SHA, MBN_SIZE = "56ad3ed47e687f728e218f0595fe0768961cc48502ef6927c17961948b2680ea", 5364384
SYS_SHA, SYS_SIZE = "12a5fdbd28f68aa8f801db4a90a56b21446008570b6b95410f5bb7eb611e4ded", 194336
VERDICT = "FINGERPRINTLANE3-GOODIXFP-TA-ELF32ARM-SYS-GENERIC-KEYS-FUZZ12"
FP_OFFS = [0x13234f,0x1348d3,0x135814,0x13ffce,0x1426f4,0x150462,0x20882f,0x208877,0x208fa5,0x208ffa,0x20a674,0x20a6c8,0x51b71c,0x51d572]
BIO_OFFS = [0x15026d,0x1502a1,0x150360,0x150394,0x1503ca,0x1503e6,0x150404,0x150432,0x209fc4,0x20a074,
 0x20a0eb,0x20a1b5,0x20a249,0x20a28f,0x20a2c6,0x20a309,0x20a34b,0x20a39d,0x20a3ef,0x20a442,0x20a482,0x20a4df,0x20a514,0x20a584]
GOODIX_OFFS = [0x12cbc3,0x12e07d,0x2097bc,0x20a710]
KEYS = [("Enabled",0x26a68),("SecureApp",0x26bc0),("LoadApp",0x26af0),("AppName",0x26ad0),
        ("FileName",0x26c08),("MajorVersion",0x26be8),("MinorVersion",0x26c60),("OSDependencies",0x26a90)]
CLUSTER = [(0x26a50,"U","BufferSize"),(0x26a68,"U","Enabled"),(0x26a78,"U","ListenerId"),
 (0x26a90,"U","OSDependencies"),(0x26ad0,"U","AppName"),(0x26af0,"U","LoadApp"),
 (0x26b20,"U","Security"),(0x26b68,"U","SecureServices"),(0x26b88,"U","OsServices"),
 (0x26bc0,"U","SecureApp"),(0x26be8,"U","MajorVersion"),(0x26c08,"U","FileName"),
 (0x26c20,"U","ResourceDependencies"),(0x26c60,"U","MinorVersion")]

def sha(b): return hashlib.sha256(b).hexdigest()
def runs(data):
    out = []
    for m in re.finditer(rb"[ -~]{4,}", data): out.append((m.start(), "A", m.group().decode()))
    for m in re.finditer(rb"(?:[ -~]\x00){4,}", data): out.append((m.start(), "U", m.group().decode("utf-16le", errors="ignore")))
    return sorted(out)
def tok_offs(R, tok):
    return [r for r in R if tok.lower() in r[2].lower()]

def check_live(flip=False):
    mb = MBN.read_bytes()
    assert len(mb) == MBN_SIZE and sha(mb) == MBN_SHA, "mbn sha/size MATCH"
    assert mb[:4] == b"\x7fELF" and mb[4] == 1 and mb[5] == 1, "ELF32 LE ident"
    et, mach, ver, entry, phoff, shoff, flags, ehsz, phesz, phnum, shesz, shnum, shstr = struct.unpack("<HHIIIIIHHHHHH", mb[16:52])
    assert (et, mach, ver, entry, phoff, ehsz, phesz, phnum) == (3, 40, 1, 0, 52, 52, 32, 8), "ELF hdr verbatim"
    print(f"TASK1 fingerpr.mbn sha256={MBN_SHA} size={MBN_SIZE} MATCH; ELF32-LE ET_DYN(3) EM_ARM(40) entry0 phoff52 ehsize52 phentsize32 phnum8 shnum0 (MBn stripped)")
    R = runs(mb)
    exp_g = 5 if flip else 4
    assert len(tok_offs(R, "goodix")) == exp_g, f"goodix runs {exp_g} baseline4 (seed flips to 5)"
    assert [r[0] for r in tok_offs(R, "goodix")] == GOODIX_OFFS, "goodix offsets verbatim"
    assert [r[0] for r in tok_offs(R, "fingerprint")] == FP_OFFS and len(set(r[2] for r in tok_offs(R, "fingerprint"))) == 12, "fingerprint x14/12 verbatim"
    assert [r[0] for r in tok_offs(R, "biometric")] == BIO_OFFS and len(set(r[2] for r in tok_offs(R, "biometric"))) == 24, "biometric x24/24 verbatim"
    assert len(tok_offs(R, "fpc")) == 7 and len(tok_offs(R, "qctree")) == 0 and len(tok_offs(R, "silead")) == 0 and len(tok_offs(R, "synaptics")) == 0, "fpc7/qctree0/silead0/synaptics0"
    sole = [r for r in R if "fingerpr" in r[2].lower() and "fingerprint" not in r[2].lower()]
    assert sole == [], "standalone fingerpr runs x0 in mbn"
    print(f"TASK1 mbn tokens A+U: fingerprint runs14 distinct12, biometric runs24 distinct24, goodix runs4 distinct4 {GOODIX_OFFS}, fpc runs7, qctree/silead/synaptics x0, standalone-fingerpr x0")
    gx = [r[2] for r in tok_offs(R, "goodix")]
    assert any("goodixfp/src/platform/qsee/gf_available_memory.c" in s for s in gx) and any(s == "goodixfp" for s in gx) and any("finger_goodix.c" in s for s in gx)
    print(f"TASK1 GOODIX-TA verbatim samples: {gx[0]!r} | '/data/vendor/goodix/%s' | {gx[2]!r} | 'goodixfp' -> Goodix fingerprint TA in TZ (vendor.qti.hardware.fingerprint Android-side, Win side TrEE-loaded)")
    sb = SYS.read_bytes(); assert len(sb) == SYS_SIZE and sha(sb) == SYS_SHA, "sys sha/size MATCH"
    S = runs(sb)
    exact = {s: [o for o, k, t in S if t == s] for s, _ in KEYS}
    for k, off in KEYS:
        assert exact[k] == [off], f"key {k} exact x1 @{hex(off)}"
    print(f"TASK2 SYS exact-U registry keys x1 each: {[(k, hex(o)) for k, o in KEYS]} (all 8 INF BiometricService keys generic-present)")
    clus = [(o, k, s) for o, k, s in S if 0x26a50 <= o < 0x26c80]
    assert clus == CLUSTER, "cluster 0x26a50-0x26c80 verbatim"
    print(f"TASK2 cluster x{len(CLUSTER)} verbatim {CLUSTER}")
    for g in (b"2A51AA84", "2A51AA84".encode("utf-16le")):
        assert sb.lower().count(g.lower()) == 0, "Biometric GUID absent in SYS"
    print("TASK2 GUID {2A51AA84-...} A+U x0 in SYS plainly: INF-expanded registry path not hardcoded; SYS enumerates SecureServices generically (exact U run @0x26b68)")
    print("TASK3 FUZZ rng=random.Random(0xF103) mutated scratch SYS+MBN copies x12 (3 trunc+3 flip each), <=2s/case:")
    TMP.mkdir(parents=True, exist_ok=True)
    fixtures = [("sys", sb), ("mbn", mb)]
    base = {n: (len(tok_offs(runs(d), "fingerprint")), len(tok_offs(runs(d), "goodix"))) for n, d in fixtures}
    # fingerprint token applies to mbn; for sys count TrEE instead in baseline print below
    sR = runs(sb); assert len(tok_offs(sR, "TrEE")) == 58
    print(f"  BASELINE verbatim sys TrEEins58; mbn fingerprint14 goodix4 biometric24 sha={MBN_SHA[:8]}")
    rng = random.Random(0xF103); cases = []
    for n, d in fixtures:
        for i in range(3): cases.append((f"{n}-trunc{i}", d[:rng.randrange(4096, len(d))], n))
        for i in range(3):
            m = bytearray(d)
            for _ in range(rng.randrange(1, 5)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
            cases.append((f"{n}-flip{i}", bytes(m), n))
    assert len(cases) == 12
    t0 = time.monotonic()
    for idx, (nm, data, kind) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.bin"; cp.write_bytes(data); ts = time.monotonic()
        RR = runs(cp.read_bytes())
        c = len(tok_offs(RR, "TrEE")) if kind == "sys" else len(tok_offs(RR, "fingerprint"))
        el = time.monotonic() - ts
        assert el < 2.0 and 0 <= c <= 80, f"fuzz {nm} bounded c={c}"
        print(f"  FUZZ {nm} len={len(data)} count->{c} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45, "fuzz total <45s"
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline verbatim above")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists(), "scratch absent after fuzz"
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed.txt").write_text("mutated: goodix-run expectation 4->5\n")
            check_live(flip=True)
            print("FAIL unexpected: seed passed"); return 1
        check_live()
        assert not TMP.exists(), "scratch absent pre-PASS"
        print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
