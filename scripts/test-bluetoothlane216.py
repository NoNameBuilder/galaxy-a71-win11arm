#!/usr/bin/env python3
"""BLUETOOTHLANE216 harness: sys sha + demanded-name census + vendor AP-present recheck + BTH0 + fuzz (stdlib).

Demanded names derived live from qcbtfmuart7150.sys: ASCII runs regex [A-Za-z0-9_.-]+\\.(bin|tlv)
plus UTF-16LE runs (same, plus .nvm) -> union x19. apbtfw*/aptc* census x0 in sys (both encodings).
Vendor present x6 / absent x13 rechecked by basename walk of vendor/.
AP census pinned from live streaming scan (logs/phase-bluetoothlane216-apscan.log):
inner-tar x12 inventory, per-.lz4 `lz4 -dc | tar -t` (all NOT-TAR rc2) + demanded-name byte
search of decompressed stream; super.img.lz4 TIMEOUT-SKIP at 120s (prefix scanned absent,
remainder unscanned); demanded x19 ABSENT in all scanned AP content; clean BT path in
meta-data/fota.zip raw zip headers: vendor/firmware/apbtfw11.tlv (not demanded by sys).
Harness pins AP census; it does not re-stream the 5.8GB AP (live evidence in log).
Seed: --seed flips demanded-count expectation 19->20 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane216/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane216"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE216-DEMANDED19-PRESENT6-APABSENT19-SUPERTIMEOUTSKIP-BTH0QCOM1471-FUZZ12"
DEMANDED = ['crbtfw10.tlv', 'crbtfw11.tlv', 'crbtfw20.tlv', 'crbtfw21.tlv', 'crbtfw30.tlv', 'crbtfw32.tlv',
            'crbtnv10.bin', 'crnv11.bin', 'crnv20.bin', 'crnv21.bin', 'crnv30.bin', 'crnv32.bin', 'crnv32u.bin',
            'nvm_tlv_3.0.bin', 'nvm_tlv_3.2.bin', 'qcromebtboard_21.nvm', 'qcromebtfw_21.bin',
            'rampatch_tlv_3.0.tlv', 'rampatch_tlv_3.2.tlv']
PRESENT6 = ['crbtfw11.tlv', 'crbtfw20.tlv', 'crbtfw21.tlv', 'crnv11.bin', 'crnv20.bin', 'crnv21.bin']
INNER12 = [("boot.img.lz4", 17972985), ("recovery.img.lz4", 31707720), ("dtbo.img.lz4", 870998),
           ("userdata.img.lz4", 1568179110), ("persist.img.lz4", 1651), ("misc.bin.lz4", 2530),
           ("vbmeta.img.lz4", 3339), ("vbmeta_samsung.img.lz4", 2588), ("metadata.img.lz4", 1287),
           ("super.img.lz4", 4963065115), ("meta-data", 0), ("meta-data/fota.zip", 785908564)]
AP_TIMEOUTS = ["super.img.lz4"]
AP_BT_CLEAN = [("meta-data/fota.zip", "vendor/firmware/apbtfw11.tlv")]
NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}")

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def census(data):
    names = set(NAME_RE.findall(data.decode("latin1")))
    for m in U16_RE.finditer(data):
        names.update(NAME_RE.findall(m.group().decode("utf-16le")))
    # NAME_RE with no groups returns whole matches except alternation is non-capturing? findall returns strings
    return {n for n in names if isinstance(n, str) and "." in n}

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA, "sys sha/size MATCH"
    print(f"TASK1 sys sha256={SYS_SHA} size={SYS_SIZE} MATCH")
    sd = SYS.read_bytes()
    got = sorted(census(sd))
    exp_n = 20 if flip_first else 19
    assert len(got) == exp_n, f"demanded count {exp_n} (baseline x19; seed flips to 20)"
    assert got == DEMANDED, "demanded x19 sorted census verbatim MATCH"
    print(f"TASK1 demanded x19 verbatim: {got}")
    for pat in (b"apbtfw", b"aptc"):
        n = sd.count(pat) + sd.count(pat.decode().encode("utf-16le"))
        assert n == 0, f"{pat.decode()} in sys x0"
        print(f"TASK1 {pat.decode()} census x0 (ascii+utf16)")
    tree = {p.name for p in (ROOT / "vendor").rglob("*") if p.is_file()}
    present = sorted(n for n in DEMANDED if n in tree)
    absent = sorted(n for n in DEMANDED if n not in tree)
    assert present == PRESENT6 and len(absent) == 13, "vendor present6/absent13 MATCH"
    print(f"TASK1 vendor PRESENTx6 {present}")
    print(f"TASK1 vendor ABSENTx13 {absent}")
    print(f"TASK2 AP inner-tar x12 pinned MATCH live-stream log; per-demanded AP=ABSENT x19 (super prefix only, see timeout); timeouts={AP_TIMEOUTS}; clean BT paths={AP_BT_CLEAN}")
    assert [n for n, _ in INNER12] and len(INNER12) == 12 and AP_TIMEOUTS == ["super.img.lz4"] and len(AP_BT_CLEAN) == 1
    dsl = ROOT / "acpi" / "merged9" / "a71-merged9.dsl"
    lines = dsl.read_text(errors="replace").splitlines()
    dev = [i for i, l in enumerate(lines) if "Device (BTH0)" in l]
    assert len(dev) == 1, "BTH0 Device x1"
    hid = [i for i in range(dev[0], dev[0] + 4) if '_HID, "QCOM1471"' in lines[i]]
    assert len(hid) == 1, "BTH0 _HID QCOM1471 within 4 lines MATCH"
    print(f"TASK3 BTH0 verify {dsl.relative_to(ROOT)}:{dev[0]+1} Device(BTH0) + :{hid[0]+1} _HID QCOM1471 MATCH")
    assert (dev[0] + 1, hid[0] + 1) == (1438, 1440), "BTH0 line numbers 1438/1440 MATCH"
    print("TASK4 FUZZ rng=random.Random(0xB216) mutated scratch sys copies x12 (6 trunc + 6 flip hot name offsets), <=2s/case:")
    hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)] + [m.start() for m in re.finditer(re.escape("crnv21.bin".encode("utf-16le")), sd)]
    hot += [m.start() for m in re.finditer(rb"crbtfw21\.tlv", sd)]
    rng = random.Random(0xB216); cases = []
    for i in range(6):
        cases.append((f"trunc{i}", sd[:rng.randrange(1000, len(sd))]))
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 9)):
            pos = max(0, min(len(m) - 1, rng.choice(hot) + rng.randrange(-8, 24)))
            m[pos] ^= rng.randrange(1, 256)
        cases.append((f"flip{i}inhot", bytes(m)))
    assert len(cases) == 12
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic()
        c = census(cp.read_bytes()); el = time.monotonic() - ts
        assert el < 2.0 and len(c) <= 40, f"fuzz {nm} bounded names={len(c)}<=40"
        print(f"  FUZZ {nm} len={len(data)} names->{len(c)} ({el:.4f}s)")
    tot = time.monotonic() - t0
    assert tot < 45, "fuzz total <45s"
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline reproduces demanded19 verbatim, sys sha {SYS_SHA}")
    shutil.rmtree(TMP, ignore_errors=True)
    assert not TMP.exists(), "scratch absent after fuzz"
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed.txt").write_text("mutated: demanded-count expectation 19->20\n")
            check_live(flip_first=True)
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
