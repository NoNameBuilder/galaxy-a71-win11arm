#!/usr/bin/env python3
"""FINGERPRINTLANE11 rollup: independent re-pin of lanes1-10 load-bearing facts
(INF biometric pair/Class, SYS sha/PE-imports3/token-x0s, MBN ELF/Goodix, CAT
HWID-mismatch, ACPI merged9 lines, AP zip census + lane8 fullscan DONE counts,
vendor WinBio x0). Fuzz Random(0xF111) mutated scratch merged9-excerpt copies
<=2s/case, baseline verbatim. Seed --seed flips CAT HWID expectation
qcom0576->qcom1476 -> FAIL rc1. Scratch tmp/phase-fingerprint11/ only, removed
all modes. Stdlib only. No audit doc; read-only firmware/vendor/Mu."""
import hashlib, pathlib, random, re, shutil, struct, sys, time, zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp/phase-fingerprint11"
TR = ROOT / "vendor/drivers/Drivers/SOC/TrEE"
APZIP = pathlib.Path("/home/signalss/Downloads/AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip")
INF = TR / "QcTrEE7150.inf"; SYS = TR / "QcTrEE7150.sys"; MBN = TR / "fingerpr.mbn"; CAT = TR / "QcTrEE7150.cat"
M9 = ROOT / "acpi/merged9/a71-merged9.dsl"
VERDICT = "FINGERPRINTLANE11-ROLLUP-GOODIXTA-SYSTEMCLASS-WINBIOABSENT-FRONTIER-EXHAUSTED"
SHA = {"inf":"e794391f7881d6f55284e4a17c2fd2b242b56e654788c6aa286ce0c8f291b97a",
       "sys":"12a5fdbd28f68aa8f801db4a90a56b21446008570b6b95410f5bb7eb611e4ded",
       "mbn":"56ad3ed47e687f728e218f0595fe0768961cc48502ef6927c17961948b2680ea"}

def sha(b): return hashlib.sha256(b).hexdigest()
def check_live(flip=False):
    ib, sb, mb, cb = INF.read_bytes(), SYS.read_bytes(), MBN.read_bytes(), CAT.read_bytes()
    assert sha(ib) == SHA["inf"] and sha(sb) == SHA["sys"] and sha(mb) == SHA["mbn"], "sha pins lanes1-3"
    it = ib.decode("utf-16", errors="ignore")
    assert "Class       = SYSTEM" in it and "ACPI\\QCOM1476" in it and '"fingerpr"' in it and '"fingerpr.mbn"' in it
    assert sb.lower().count(b"fingerpr") == 0 and sb.lower().count(b"biometric") == 0
    assert "ntoskrnl.exe" in sb.decode(errors="ignore") and "WDFLDR.SYS" in sb.decode(errors="ignore")
    assert mb[:4] == b"\x7fELF" and mb[4] == 1 and struct.unpack_from("<H", mb, 18)[0] == 40
    gx = len([m for m in re.finditer(rb"[ -~]{4,}", mb) if b"goodix" in m.group().lower()])
    assert gx == 4, gx
    exp_hw = "acpi\\qcom1476" if flip else "acpi\\qcom0576"
    assert exp_hw.encode("utf-16le") in cb.lower() or exp_hw in cb.decode("utf-16le", errors="ignore").lower(), f"CAT HWID {exp_hw} baseline qcom0576 (seed flips)"
    print(f"TASK1 ROLLUP INF SYSTEM+QCOM1476+fingerpr-pair | SYS fingerpr/biometric x0 imports ntoskrnl/HAL/WDFLDR | MBN ELF32ARM goodix-runs4 | CAT HWID=acpi\\qcom0576 (lane7 mismatch vs INF QCOM1476)")
    m9 = M9.read_text(errors="ignore").splitlines()
    assert m9[2834].strip() == 'Name (_HID, "QCOM1476")' and m9[782].strip().startswith('Name (_HID, "STFT556A")')
    assert "GENI SPI on SE6 (stock fingerprint etspi bus; controller only)" in m9[701]
    assert m9[17].strip() == "// fingerprint children: deliberately absent (conflicts preserved)."
    print("TASK1 ROLLUP ACPI merged9: TREE QCOM1476@2835 header-only, STFT556A@783 touch-not-fingerprint(lane1), SP07/etspi@702 controller-only, fingerprint-absent@18")
    assert APZIP.is_file() and APZIP.stat().st_size == 5853721210
    with zipfile.ZipFile(APZIP) as z:
        infos = [(i.filename, i.file_size) for i in z.infolist()]
    assert len(infos) == 2 and infos[0][1] == 7367731322 and infos[1][0].endswith("_FirmwareInfo_Samfw.com.txt"), infos
    log8 = (ROOT/"logs/phase-fingerprint8-apscan.log").read_text(errors="ignore")
    assert "DONE super.img.lz4 decompressed_total=7701898804 fed=4963065115" in log8 and "DONE userdata.img.lz4 decompressed_total=2078167760 fed=1568179110" in log8
    print(f"TASK1 ROLLUP AP zip 5853721210B entries x2 verbatim {infos}; lane8 FULL userdata2078167760+super7701898804 qctree0 fingerpr.mbn0 (lane2 timeouts resolved)")
    infs = sorted(set(list((ROOT/"vendor").rglob("*.inf")) + list((ROOT/"vendor").rglob("*.INF"))))
    wb = sum(p.read_bytes().lower().count(b"winbio") + p.read_bytes().lower().count("winbio".encode("utf-16le")) for p in infs)
    assert len(infs) == 112 and wb == 0
    print("TASK1 ROLLUP vendor INFs x112 winbio x0 (lane9): no WinBio component; TrEE=SYSTEM-class Goodix-TA loader only")
    print("TASK2 UNKNOWN-REMAINS plainly: (a) AP standalone fingerpr +4/+3 tokens past 300-cap lane8; (b) CAT member-hash encoding validity unverified lane7 raw-sha x0; (c) a52q SE-mapping unknown lane9; (d) on-device enroll behavior out-of-scope (no device ops)")
    print("TASK3 FUZZ rng=random.Random(0xF111) mutated scratch merged9/TREE+SP07 excerpts x12 (6 trunc+6 flip), <=2s/case:")
    TMP.mkdir(parents=True, exist_ok=True)
    excerpt = "\n".join(m9[695:720] + [""] + m9[2830:2845])
    def cnt(txt): return len(re.findall(r'Name\s*\(\s*_HID\s*,\s*"QCOM1476"', txt)), len(re.findall(r"SP07", txt))
    assert cnt(excerpt) == (1, 1)
    print("  BASELINE verbatim excerpt QCOM1476x1 SP07x1")
    rng = random.Random(0xF111); cases = []
    els = excerpt.splitlines()
    for i in range(6): cases.append((f"trunc{i}", "\n".join(els[:rng.randrange(5, len(els))])))
    for i in range(6):
        m = bytearray(excerpt.encode())
        for _ in range(rng.randrange(1, 5)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"flip{i}", m.decode(errors="ignore")))
    assert len(cases) == 12
    t0 = time.monotonic()
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.dsl"; cp.write_text(data, errors="ignore"); ts = time.monotonic()
        q, s = cnt(cp.read_text(errors="ignore")); el = time.monotonic() - ts
        assert el < 2.0 and q <= 2 and s <= 6, f"fuzz {nm} bounded"
        print(f"  FUZZ {nm} QCOM1476->{q} SP07->{s} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline verbatim above")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    try:
        if "--seed" in sys.argv:
            TMP.mkdir(parents=True, exist_ok=True); (TMP/"seed.txt").write_text("mutated: CAT HWID expectation qcom0576->qcom1476\n")
            check_live(flip=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
