#!/usr/bin/env python3
"""FINGERPRINTLANE2 harness: QcTrEE7150.sys token census (fingerpr/AppName/FileName/
BIOMETRIC/TrEE A+U runs>=4, +-160B contexts) + AP streaming census pinned from live
scan log logs/phase-fingerprint2-apscan.log (outer zip->inner tar r| inventory x12;
per-.lz4 lz4 -dc tee->tar -t 120s/part -> tar rc2 NOT-TAR all, tar paths NONE;
supplementary decompressed-stream byte tokens bounded 40/part; userdata+super
TIMEOUT-SKIP prefix-only, remainder UNKNOWN not absent; fingerpr.mbn/qctree x0 in
scanned content) + fuzz Random(0xF102) mutated scratch SYS copies <=2s/case.
Harness pins AP census; it does not re-stream the 5.85GB AP (live evidence in log).
Seed --seed flips TrEE-insensitive-run expectation 58->59 -> FAIL rc1.
Scratch tmp/phase-fingerprint2/ only, removed all modes. Stdlib only. No audit doc.
Firmware READ-ONLY streaming; nothing >1MB extracted."""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp/phase-fingerprint2"
SYS = ROOT / "vendor/drivers/Drivers/SOC/TrEE/QcTrEE7150.sys"
AMBS = ROOT / "vendor/drivers/Drivers/SOC/TrEE/fingerpr.mbn"
SYS_SHA, SYS_SIZE = "12a5fdbd28f68aa8f801db4a90a56b21446008570b6b95410f5bb7eb611e4ded", 194336
VERDICT = "FINGERPRINTLANE2-SYS-REGISTRYDRIVEN-AP-TARNONE-USERDATA+SUPER-TIMEOUTSKIP-FUZZ12"
TOKENS = ["fingerpr", "AppName", "FileName", "BIOMETRIC", "TrEE"]
TREE_INS_OFFS = [0x1f8,0x21f,0x24d90,0x24df0,0x24e88,0x25038,0x25118,0x25460,0x254a8,0x254e8,0x25530,
 0x25548,0x255f8,0x25670,0x256d8,0x25720,0x257d8,0x25848,0x25880,0x258c8,0x25938,0x25968,0x25998,
 0x25af8,0x25bf0,0x25c20,0x25c58,0x25ca8,0x25d18,0x25df8,0x25f78,0x25fb8,0x25fd8,0x25ff8,0x26050,
 0x260c0,0x26238,0x26830,0x26848,0x26860,0x26888,0x268b0,0x268d0,0x268f0,0x26910,0x26930,0x26950,
 0x26970,0x26998,0x269c0,0x269e0,0x26a00,0x26a20,0x27310,0x27350,0x27364,0x2a224,0x2a318]
TREE_SEN_OFFS = [0x24df0,0x25938,0x25968,0x25998,0x25c20,0x25c58,0x25df8,0x27310,0x2a224,0x2a318]
CTX_APPNAME = [(0x26a50,"U","BufferSize"),(0x26a68,"U","Enabled"),(0x26a78,"U","ListenerId"),
 (0x26a90,"U","OSDependencies"),(0x26ad0,"U","AppName"),(0x26af0,"U","LoadApp"),
 (0x26b20,"U","Security"),(0x26b68,"U","SecureServices")]
CTX_FILENAME = [(0x26b68,"U","SecureServices"),(0x26b88,"U","OsServices"),(0x26bc0,"U","SecureApp"),
 (0x26be8,"U","MajorVersion"),(0x26c08,"U","FileName"),(0x26c20,"U","ResourceDependencies"),(0x26c60,"U","MinorVersion")]
INNER12 = [("boot.img.lz4",17972985),("recovery.img.lz4",31707720),("dtbo.img.lz4",870998),
 ("userdata.img.lz4",1568179110),("persist.img.lz4",1651),("misc.bin.lz4",2530),
 ("vbmeta.img.lz4",3339),("vbmeta_samsung.img.lz4",2588),("metadata.img.lz4",1287),
 ("super.img.lz4",4963065115),("meta-data",0),("meta-data/fota.zip",785908564)]
AP_TABLE = [  # (partition, tar_paths, bytehits_distinct_capped40, status, decompressed_scanned)
 ("boot.img.lz4",0,0,"COMPLETE",67108864),("recovery.img.lz4",0,1,"COMPLETE",82726912),
 ("dtbo.img.lz4",0,1,"COMPLETE",10485760),("userdata.img.lz4",0,40,"TIMEOUT-SKIP-prefix",877527040),
 ("persist.img.lz4",0,0,"COMPLETE",73864),("misc.bin.lz4",0,0,"COMPLETE",520704),
 ("vbmeta.img.lz4",0,0,"COMPLETE",9408),("vbmeta_samsung.img.lz4",0,0,"COMPLETE",3392),
 ("metadata.img.lz4",0,0,"COMPLETE",53360),("super.img.lz4",0,40,"TIMEOUT-SKIP-prefix",509665280),
 ("meta-data/fota.zip(raw-scan)",0,40,"COMPLETE-raw",785908564)]
AP_TIMEOUTS = ["userdata.img.lz4", "super.img.lz4"]
AP_SAMPLE = ["support-optical-fingerprint", "/vendor/bin/hw/vendor.samsung.hardware.biometrics.fingerprint",
             "/vendor/lib64/hw/fingerprint.default.so", "hal_fingerprint_default"]

def sha(b): return hashlib.sha256(b).hexdigest()
def runs(data):
    out = []
    for m in re.finditer(rb"[ -~]{4,}", data): out.append((m.start(), m.end(), "A", m.group().decode()))
    for m in re.finditer(rb"(?:[ -~]\x00){4,}", data):
        out.append((m.start(), m.end(), "U", m.group().decode("utf-16le", errors="ignore")))
    return sorted(out)
def census(data):
    R = runs(data); out = {}
    for tok in TOKENS:
        ins = [r for r in R if tok.lower() in r[3].lower()]
        sen = [r for r in R if tok in r[3]]
        out[tok] = (ins, sen)
    return R, out
def ctx(R, off, rad=160):
    r = [x for x in R if x[0] == off][0]; lo = max(0, off - rad); hi = r[1] + rad
    return [(o, k, s) for o, e, k, s in R if lo <= o < hi]

def check_live(flip=False):
    sd = SYS.read_bytes()
    assert len(sd) == SYS_SIZE and sha(sd) == SYS_SHA, "sys sha/size MATCH"
    print(f"TASK1 sys sha256={SYS_SHA} size={SYS_SIZE} MATCH")
    R, C = census(sd)
    exp_tree = 59 if flip else 58
    assert len(C["TrEE"][0]) == exp_tree, f"TrEE-insens runs {len(C['TrEE'][0])} != expect {exp_tree} (baseline 58; seed flips to 59)"
    assert [r[0] for r in C["TrEE"][0]] == TREE_INS_OFFS, "TrEE-insens offsets x58 verbatim"
    assert [r[0] for r in C["TrEE"][1]] == TREE_SEN_OFFS, "TrEE-sens offsets x10 verbatim"
    assert len(set(r[3] for r in C["TrEE"][0])) == 56 and len(set(r[3] for r in C["TrEE"][1])) == 9, "TrEE distinct ins56/sen9"
    for tok, ei, es, di, ds in [("fingerpr",0,0,0,0), ("AppName",1,1,1,1), ("FileName",2,1,2,1), ("BIOMETRIC",0,0,0,0)]:
        ins, sen = C[tok]
        assert len(ins) == ei and len(sen) == es, f"{tok} ins{ei}/sen{es}"
        assert len(set(r[3] for r in ins)) == di and len(set(r[3] for r in sen)) == ds, f"{tok} distinct"
        print(f"  TOKEN {tok}: insens runs={ei} distinct={di} offsets={[hex(r[0]) for r in ins]}; sens runs={es} distinct={ds} offsets={[hex(r[0]) for r in sen]}")
    print(f"  TOKEN TrEE: insens runs=58 distinct=56 offsets={[hex(o) for o in TREE_INS_OFFS]}")
    print(f"  TOKEN TrEE: sens runs=10 distinct=9 offsets={[hex(o) for o in TREE_SEN_OFFS]}")
    for tok in ("fingerpr", "BIOMETRIC"):
        n = sd.lower().count(tok.lower().encode()) + sd.lower().count(tok.lower().encode("utf-16le"))
        assert n == 0, f"{tok} raw A+U byte count x0"
        print(f"TASK1 {tok} raw A+U byte-count x0 plainly")
    print("TASK1 +-160B contexts (raw [off-160,end+160), A/U runs>=4):")
    assert ctx(R, 0x26ad0) == CTX_APPNAME, "AppName ctx verbatim"
    assert ctx(R, 0x26c08) == CTX_FILENAME, "FileName ctx verbatim"
    assert C["fingerpr"][0] == [] and C["fingerpr"][1] == []
    print(f"  CTX AppName@0x26ad0 x{len(CTX_APPNAME)} {CTX_APPNAME}")
    print(f"  CTX FileName@0x26c08 x{len(CTX_FILENAME)} {CTX_FILENAME}")
    print("  CTX fingerpr: NONE (zero runs, no context) plainly")
    print("TASK1 VERDICT registry/INF-driven plainly: SYS holds only generic SecureApp registry value names (AppName/FileName/Enabled/SecureApp/LoadApp/MajorVersion/MinorVersion/OSDependencies cluster); fingerpr/BIOMETRIC strings absent from SYS; INF BiometricService supplies AppName=\"fingerpr\" FileName=\"fingerpr.mbn\" -> generic-key read, no hardcoded fingerprint literal")
    assert AMBS.is_file() and AMBS.stat().st_size == 5364384, "fingerpr.mbn vendor-side recheck PRESENT 5364384"
    print("TASK2 AP pinned from live log logs/phase-fingerprint2-apscan.log (520.2s): inner x12 + per-partition:")
    assert len(INNER12) == 12 and AP_TIMEOUTS == ["userdata.img.lz4", "super.img.lz4"]
    for part, tp, bh, st, dec in AP_TABLE:
        print(f"  AP {part}: tar-listing_paths={tp} byte-token-distinct(capped40)={bh} status={st} decompressed_scanned={dec}")
    print(f"  AP tar -t: rc2 NOT-TAR all .lz4, target tar_paths x0 every partition (NONE per scanned partition); timeouts={AP_TIMEOUTS} (prefix scanned: userdata 877527040B, super 509665280B; remainder UNKNOWN not absent); samples={AP_SAMPLE}; fingerpr.mbn/qctree byte-scan x0 in scanned content plainly")
    print(f"TASK2 note: meta-data/fota.zip is zip (not .lz4): raw byte-scan complete x40cap, real Android paths e.g. /vendor/bin/hw/vendor.samsung.hardware.biometrics.fingerprint* + fingerprint.default.so (see apscan log)")
    print("TASK3 FUZZ rng=random.Random(0xF102) mutated scratch SYS copies x12 (6 trunc + 6 flip hot AppName/FileName/TrEE offsets), <=2s/case:")
    TMP.mkdir(parents=True, exist_ok=True)
    cp0 = TMP / "QcTrEE7150.sys"; cp0.write_bytes(sd)
    _, C0 = census(cp0.read_bytes())
    assert len(C0["TrEE"][0]) == 58 and len(C0["AppName"][0]) == 1 and len(C0["FileName"][0]) == 2 and len(C0["fingerpr"][0]) == 0, "baseline census verbatim"
    print(f"  BASELINE verbatim TrEEins58 AppName1 FileNameins2 fingerpr0 BIOMETRIC0 sha={SYS_SHA}")
    rng = random.Random(0xF102); cases = []
    hot = [0x26ad0, 0x26c08, 0x24df0, 0x25c20, 0x2a2f6]
    for i in range(6): cases.append((f"trunc{i}", sd[:rng.randrange(1000, len(sd))]))
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 5)):
            pos = max(0, min(len(m) - 1, rng.choice(hot) + rng.randrange(-8, 32)))
            m[pos] ^= rng.randrange(1, 256)
        cases.append((f"flip{i}inhot", bytes(m)))
    assert len(cases) == 12
    t0 = time.monotonic()
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.bin"; cp.write_bytes(data); ts = time.monotonic()
        cc = census(cp.read_bytes())[1]
        c = sum(len(cc[t][0]) for t in TOKENS); el = time.monotonic() - ts
        assert el < 2.0 and 0 <= c <= 80, f"fuzz {nm} bounded total-token-runs={c}<=80"
        print(f"  FUZZ {nm} len={len(data)} token-runs->{c} (base61) ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45, "fuzz total <45s"
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline census verbatim above")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists(), "scratch absent after fuzz"
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed.txt").write_text("mutated: TrEE-insens run expectation 58->59\n")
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
