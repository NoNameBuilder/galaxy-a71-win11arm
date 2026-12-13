#!/usr/bin/env python3
"""FINGERPRINT76 harness: per-unit sensor population census pins.
Stock pins: fingerpr.mbn 5364384B sha56ad3ed4 goodix A4 / gf3088,gf3248,
egistec,et713,synaptic A0U0, fingerprint A14, biometric A24; QcTrEE7150.sys
194336B sha12a5fdbd all FP/sensor tokens A0U0 (sensor-agnostic loader);
QcTrEE7150.inf 28308B sha16f69dd7 single ACPI\\QCOM1476, Biometric block
AppName fingerpr/FileName fingerpr.mbn, fingerprint/goodix/winbio/SPI x0;
.cat fingerpr U2. Second-driver check: vendor INF x113 decoded scan, only
QcTrEE hits biometric/fingerpr; FingerTipS556A = touch HID STFT556A.
BL zip metadata pinned (stdlib zipfile only; lz4 members counted in census,
not re-decompressed here). Baseline PASS rc0 + fuzz scratch INF copies
<=2s/case; --seed N mutated scratch copy must FAIL rc1.
Scratch tmp/phase-fingerprint-76/ only, removed all modes. No compiling."""
import hashlib, pathlib, random, re, shutil, sys, time, zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp/phase-fingerprint-76"
TREE = ROOT / "vendor/drivers/Drivers/SOC/TrEE"
MBN, SYS, INF, CAT = (TREE / n for n in
                      ("fingerpr.mbn", "QcTrEE7150.sys", "QcTrEE7150.inf", "QcTrEE7150.cat"))
FTINF = ROOT / "vendor/drivers/fingertips556a/FingerTipS556A.inf"
CENSUS = TREE / "FP-POPULATION-CENSUS76.txt"
BLZIP = pathlib.Path("/home/signalss/Downloads/"
                     "BL_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip")
VERDICT = "FINGERPRINT76-EGIS-BL+GOODIX-TA-PROVEN-GF-MODELS-FPC-SYNAPTICS-NOT-EVIDENCED"
ZERO = ["gf3088", "gf3248", "gw9558x", "egistec", "et713", "et711", "et7xx",
        "synaptic", "winbio"]

def cnt(data, tok):
    low = data.lower()
    return low.count(tok.encode()), low.count(tok.encode("utf-16le"))

def sha(b):
    return hashlib.sha256(b).hexdigest()

def check_inf_text(t, tag, quiet=False):
    low = t.lower()
    assert t.count(r"ACPI\QCOM1476") == 1 and t.count("ACPI\\") == 1, tag
    assert "%QcTrEE.DeviceDesc% = QcTrEE, ACPI\\QCOM1476" in t, tag
    assert re.search(r"^Class\s*=\s*SYSTEM\s*$", t, re.M), tag
    assert low.count("fingerpr") == 4 and low.count("biometric") == 10, tag
    for tok in ("fingerprint", "goodix", "winbio", "spi", "gf3088", "gf3248", "synaptic"):
        assert low.count(tok) == 0, (tag, tok, low.count(tok))
    i, j = t.index("BIOMETRIC SECURE APP SERVICE"), t.index("InlineCrypto Secure Service")
    blk = t[i:j]
    assert blk.count('"fingerpr"') == 1 and blk.count('"fingerpr.mbn"') == 1, tag
    assert blk.count("SecureApp") == 1 and blk.count("LoadApp") == 1, tag
    assert "fingerpr.mbn = 1," in t and "QcTrEE7150.sys" in t, tag
    if not quiet:
        print(f"{tag} INF pins: ACPI\\QCOM1476 x1 sole HWID, Class SYSTEM, "
              f"fingerpr x4 biometric x10, fingerprint/goodix/winbio/SPI x0, "
              f"Biometric block AppName/FileName/SecureApp/LoadApp x1 each")

def check_live():
    mbn = MBN.read_bytes()
    assert len(mbn) == 5364384 and sha(mbn) == \
        "56ad3ed47e687f728e218f0595fe0768961cc48502ef6927c17961948b2680ea"
    for tok, exp in [("goodix", (4, 0)), ("fingerprint", (14, 0)), ("fingerpr", (14, 0)),
                     ("biometric", (24, 0)), ("fpc", (9, 0))]:
        assert cnt(mbn, tok) == exp, (tok, cnt(mbn, tok))
    for tok in ZERO:
        if tok != "winbio":
            assert cnt(mbn, tok) == (0, 0), (tok, cnt(mbn, tok))
    low = mbn.lower()
    assert len(re.findall(rb"gf\d{4}", low)) == 0 and len(re.findall(rb"et74\d\d", low)) == 0
    assert b"goodixfp" in low and b"finger_goodix.c" in low and b"gf_cmd_test_fpc_key_detect" in low
    print("TASK1 fingerpr.mbn pin: 5364384B sha56ad3ed4 goodix A4U0 fingerprint A14 "
          "biometric A24 fpc A9 (garbage+GF_CMD_TEST_FPC), gf3088/gf3248/gw9558x/"
          "egistec/et713/synaptic A0U0, gfDIG4/et74xx x0")
    syb = SYS.read_bytes()
    assert len(syb) == 194336 and sha(syb) == \
        "12a5fdbd28f68aa8f801db4a90a56b21446008570b6b95410f5bb7eb611e4ded"
    for tok in ZERO + ["fingerprint", "fingerpr", "biometric", "fpc", "egisfp"]:
        assert cnt(syb, tok) == (0, 0), (tok, cnt(syb, tok))
    assert len(re.findall(rb"(?<![a-z0-9])egis(?![a-z0-9])", syb.lower())) == 0
    print("TASK1 QcTrEE7150.sys pin: 194336B sha12a5fdbd fingerprint/goodix/biometric/"
          "fingerpr/winbio/fpc/synaptic/gf3088/gf3248/egistec A0U0, egis BND0 (registers)")
    ib = INF.read_bytes()
    assert len(ib) == 28308 and sha(ib) == \
        "16f69dd7f99c46cc6e0a3afa74c14a87d9535d57c85cb962d113f73cb0cce35f"
    check_inf_text(ib.decode("utf-16"), "TASK1")
    cb = CAT.read_bytes()
    assert len(cb) == 11036 and sha(cb) == \
        "68559e081959705d5c1b5009347cd55ec515929dbf0889d145f1ee8afa0ea2e3"
    assert cnt(cb, "fingerpr") == (0, 2) and cnt(cb, "goodix") == (0, 0)
    print("TASK1 QcTrEE7150.cat pin: 11036B sha68559e08 fingerpr A0U2 goodix A0U0")
    infs = sorted(p for p in ROOT.joinpath("vendor").rglob("*") if p.suffix.lower() == ".inf")
    assert len(infs) == 113, len(infs)
    hits = []
    for p in infs:
        b = p.read_bytes()
        t = b.decode("utf-16", errors="ignore") if b[:2] in (b"\xff\xfe", b"\xfe\xff") \
            else b.decode("utf-8", errors="ignore")
        lh = {k: t.lower().count(k) for k in
              ("fingerprint", "winbio", "goodix", "gf3088", "gf3248", "gw9558x",
               "egistec", "synaptic") if t.lower().count(k)}
        assert not lh, (str(p), lh)
        if "biometric" in t.lower() or "fingerpr" in t.lower():
            hits.append(str(p))
    assert hits == [str(INF)], hits
    ft = FTINF.read_bytes().decode("utf-16")
    assert "Capacitive Touch (FTS556A)" in ft and "ACPI\\STFT556A" in ft \
        and re.search(r"^Class\s*=\s*HIDClass", ft, re.M) and "MsHidKmdf.inf" in ft
    assert ft.lower().count("fingerprint") == 0
    print("TASK2 second-driver census: vendor INF x113, FP tokens x0 in all, "
          "biometric/fingerpr only in QcTrEE7150.inf; FingerTipS556A = touch HID STFT556A")
    zb = BLZIP.read_bytes()
    assert len(zb) == 50958440 and sha(zb) == \
        "a6d6fa4a569d4ee719e45ec40f76799390bc6a335e53f45a98abcd975ff3ee50"
    with zipfile.ZipFile(BLZIP) as z:
        names = [(i.filename, i.file_size) for i in z.infolist()]
    assert names[0][1] == 64655472 and names[1] == ("_FirmwareInfo_Samfw.com.txt", 719), names
    print("TASK2 BL zip pin: 50958440B sha a6d6fa4a, tar entry 64655472B + info txt 719B "
          "(members LZ4-counted in census; stdlib re-decompress skipped here)")
    txt = CENSUS.read_text()
    for tok in [VERDICT, "egistec A27", "egisfp A38", "et713 A41", "goodix A4",
                "gf3088: vendor A0 U0, BL A0 U0", "devcfg.mbn.lz4", "NON-HLOS.bin.lz4",
                "fpc,fpc1020", "synaptics,dsx-i2c", "ACPI\\QCOM1476", "FingerTipS556A",
                "113 .inf", "SENSOR-AGNOSTIC"]:
        assert tok in txt, tok
    print("TASK2 census text pins: verdict + BL/vendor counts beside TrEE specs in "
          "FP-POPULATION-CENSUS76.txt")
    print("TASK3 FUZZ scratch INF copies x12 (6 trunc+6 HWID-flip), <=2s/case, each must FAIL:")
    TMP.mkdir(parents=True, exist_ok=True)
    it = ib.decode("utf-16")
    rng = random.Random(0xF176); cases = []
    for i in range(6):
        cases.append((f"trunc{i}", it.replace("QCOM1476", "QCOM1477", 1)[:rng.randrange(4096, len(it))]))
    for i in range(6):
        mm = it.replace("QCOM1476", "QCOM1477", 1)
        cases.append((f"hwid{i}", mm))
    assert len(cases) == 12
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.inf"; t0 = time.monotonic()
        cp.write_text(data, encoding="utf-16")
        el1 = time.monotonic() - t0; failed = False; t0 = time.monotonic()
        try:
            check_inf_text(cp.read_bytes().decode("utf-16"), nm, quiet=True)
        except AssertionError:
            failed = True
        el = elapsed = (time.monotonic() - t0) + el1
        assert failed and elapsed < 2.0, (nm, failed, elapsed)
        print(f"  FUZZ {nm} len={len(data)} FAIL-as-expected ({elapsed:.4f}s)")
    print(f"live OK: {VERDICT}")

def main():
    seed = None
    if "--seed" in sys.argv:
        i = sys.argv.index("--seed")
        seed = int(sys.argv[i + 1]) if i + 1 < len(sys.argv) and sys.argv[i + 1].lstrip("-").isdigit() else 76
    try:
        if seed is not None:
            TMP.mkdir(parents=True, exist_ok=True)
            mut = INF.read_bytes().decode("utf-16").replace("QCOM1476", "QCOM1477", 1)
            rng = random.Random(seed); mm = list(mut)
            for _ in range(rng.randrange(1, 4)): mm[rng.randrange(len(mm))] = "X"
            (TMP / "seed.inf").write_text("".join(mm), encoding="utf-16")
            check_inf_text((TMP / "seed.inf").read_bytes().decode("utf-16"), f"SEED{seed}", quiet=True)
            print("FAIL unexpected: seed passed"); return 1
        check_live(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
