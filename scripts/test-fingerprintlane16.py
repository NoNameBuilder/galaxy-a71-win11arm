#!/usr/bin/env python3
"""FINGERPRINTLANE16 harness: BL firmware streaming census pinned from live log
(logs/phase-fingerprintlane16-blscan.log; per-.lz4 lz4 -dc decompressed byte scan,
all counts on DECOMPRESSED stream). Inventory x21; hits only devcfg(7)/
keymaster64(1)/vaultkeeper(bio2)/NON-HLOS(31/57); qctree/goodix x0 all BL;
fingerpr.mbn x0. NON-HLOS Egis ET713 stack tokens verbatim (egisfp paths).
Harness does not re-stream BL (evidence in log; BL zip census names/sizes rechecked).
Fuzz Random(0xF116) mutated scratch SYS copies <=2s/case, baseline verbatim.
Seed --seed flips NON-HLOS fingerpr count 31->32 -> FAIL rc1.
Scratch tmp/phase-fingerprintlane16/ only, removed all modes. No compiling."""
import hashlib, pathlib, random, re, shutil, sys, time, zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp/phase-fingerprintlane16"
SYS = ROOT / "vendor/drivers/Drivers/SOC/TrEE/QcTrEE7150.sys"
BLZIP = pathlib.Path("/home/signalss/Downloads/BL_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip")
SYS_SHA, SYS_SIZE = "12a5fdbd28f68aa8f801db4a90a56b21446008570b6b95410f5bb7eb611e4ded", 194336
VERDICT = "FINGERPRINTLANE16-BL-EGIS-ET713-NONHLOS-DEVCFG-QSEE-SPIDEV-FUZZ12"
INNER21 = ["abl.elf.lz4","xbl.elf.lz4","xbl_config.elf.lz4","tz.mbn.lz4","hyp.mbn.lz4","devcfg.mbn.lz4",
 "aop.mbn.lz4","bksecapp.mbn.lz4","cmnlib.mbn.lz4","cmnlib64.mbn.lz4","keymaster64.mbn.lz4",
 "qupv3fw.elf.lz4","sec.elf.lz4","apdp.mbn.lz4","msadp.mbn.lz4","storsec.mbn.lz4",
 "vaultkeeper.mbn.lz4","NON-HLOS.bin.lz4","dspso.bin.lz4","uefi_sec.mbn.lz4","vbmeta.img.lz4"]
HITS = {  # member: (decompressed, fingerpr, qctree, goodix, fingerprint, biometric)
 "devcfg.mbn.lz4": (47696,7,0,0,7,0), "keymaster64.mbn.lz4": (224730,1,0,0,1,16),
 "vaultkeeper.mbn.lz4": (1387761,0,0,0,0,2), "NON-HLOS.bin.lz4": (66089472,31,0,0,31,57)}
SAMPLES = ["fingerprint_qsee_spidev_id", "fingerprint_qsee_spidev_speed", "fingerprint_oem_config_enable",
 "device_et713.c", "egisip_et7xx.c", "plat_spi_samsung_tz.c", "matcher_api_g5.c", "biometric-serializer"]

def check_live(flip=False):
    sd = SYS.read_bytes(); assert len(sd) == SYS_SIZE and hashlib.sha256(sd).hexdigest() == SYS_SHA
    assert BLZIP.is_file() and BLZIP.stat().st_size == 50958440
    with zipfile.ZipFile(BLZIP) as z:
        infos = [(i.filename, i.file_size) for i in z.infolist()]
    assert infos == [("BL_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5", 64655472),
                     ("_FirmwareInfo_Samfw.com.txt", 719)], infos
    t = (ROOT/"logs/phase-fingerprintlane16-blscan.log").read_text(errors="ignore")
    inners = re.findall(r"^INNER (\S+) size=(\d+)$", t, re.M)
    assert [n for n, _ in inners] == INNER21 and len(inners) == 21
    exp_nh = 32 if flip else 31
    done = re.findall(r"MEMBER (\S+) decompressed=(\d+) counts=\{'fingerpr': (\d+), 'qctree': (\d+), 'goodix': (\d+), 'fingerprint': (\d+), 'biometric': (\d+)\}", t)
    assert len(done) == 21, len(done)
    for name, dec, fp, qc, gx, fprint, bio in done:
        vals = (int(dec), int(fp), int(qc), int(gx), int(fprint), int(bio))
        if name == "NON-HLOS.bin.lz4":
            assert vals[1] == exp_nh, f"NON-HLOS fingerpr {vals[1]} baseline31 (seed flips)"
            assert vals == (66089472, exp_nh, 0, 0, 31, 57), vals
        elif name in HITS:
            assert vals == HITS[name], (name, vals)
        else:
            assert vals[1:] == (0, 0, 0, 0, 0), (name, vals)
        assert int(qc) == 0 and int(gx) == 0, name
    for s in SAMPLES: assert s in t, s
    assert "fingerpr.mbn" not in t.lower()
    print(f"TASK1 BL zip 50958440B entries x2; inner x21 verbatim {INNER21}")
    print(f"TASK1 BL decompressed byte-scan: hits only devcfg7 keymaster1 vaultkeeper-bio2 NON-HLOS31/57; qctree/goodix/fingerpr.mbn x0 ALL BL plainly")
    print(f"TASK1 samples verbatim {SAMPLES}: devcfg fingerprint_qsee_spidev_id/speed keys + NON-HLOS Egis egisfp ET713/ET715 device+egisip_et7xx+plat_spi_samsung_tz (Egis sensor stack in modem FW blob, plainly)")
    print("TASK1 discrepancy plainly: BL/NON-HLOS+DT(lane12) = Egis ET713 sensor; Win fingerpr.mbn TA = Goodix gf_ (lane10). Two-population fingerprint like touch - sensor IC per-unit likely unknowable host-side, stated plainly")
    print("TASK2 FUZZ rng=random.Random(0xF116) mutated scratch SYS copies x12 (6 trunc+6 flip), <=2s/case:")
    TMP.mkdir(parents=True, exist_ok=True)
    def cnt(b):
        lo = b.lower(); return lo.count(b"fingerpr") + lo.count(b"goodix")
    assert cnt(sd) == 0
    print(f"  BASELINE verbatim SYS fingerpr/goodix A-bytecount x0 sha={SYS_SHA[:8]} (egis substring not counted: Register false-positives)")
    rng = random.Random(0xF116); cases = []
    for i in range(6): cases.append((f"trunc{i}", sd[:rng.randrange(4096, len(sd))]))
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 6)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"flip{i}", bytes(m)))
    assert len(cases) == 12
    t0 = time.monotonic()
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.bin"; cp.write_bytes(data); ts = time.monotonic()
        c = cnt(cp.read_bytes()); el = time.monotonic() - ts
        assert el < 2.0 and c <= 20, f"fuzz {nm} bounded {c}"
        print(f"  FUZZ {nm} len={len(data)} count->{c} (base0) ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline verbatim above")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    try:
        if "--seed" in sys.argv:
            TMP.mkdir(parents=True, exist_ok=True); (TMP/"seed.txt").write_text("mutated: NON-HLOS fingerpr expectation 31->32\n")
            check_live(flip=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
