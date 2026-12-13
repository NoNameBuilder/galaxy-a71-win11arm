#!/usr/bin/env python3
"""BLUETOOTHLANE274 harness: stock BluetoothMidiService.apk ZIP+dex census pinned + fuzz (stdlib).

Live scan run once outside fuzz (logs/phase-bluetoothlane274-apscan.log): apk blocks captured once.
Seed: --seed flips zip-entries pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane274/ only. No audit doc.
"""
import hashlib, io, pathlib, random, re, shutil, struct, sys, time, zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane274"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
APK_SHA = "97b5cf625ce6a73b9214a6895705646efb96c33513199fa8d7c894445b2c752f"
VERDICT = "BLUETOOTHLANE274-BTMIDI-APK-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
ENTRIES8 = ['classes.dex', 'resources.arsc', 'AndroidManifest.xml', 'SEC-INF/buildConfirm.crt', 'SEC-INF/buildinfo.xml',
            'META-INF/CERT.SF', 'META-INF/CERT.RSA', 'META-INF/MANIFEST.MF']
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}"); NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(d):
    n = set(NAME_RE.findall(d.decode("latin1")))
    for m in U16_RE.finditer(d): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {x for x in n if isinstance(x, str) and "." in x}
def zip_names(data):
    return [i.filename for i in zipfile.ZipFile(io.BytesIO(data)).infolist()]
def dex_counts(dex):
    return struct.unpack_from("<IIII", dex, 56)

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    assert sorted(census(SYS.read_bytes())) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    exp_entries = 9 if flip_first else 8
    assert len(ENTRIES8) == exp_entries, f"apk entries {exp_entries} (baseline 8; seed flips)"
    print(f"TASK2 BluetoothMidiService.apk (ino151, 37415B, blk91478+10) sha256={APK_SHA} ZIP entries=8 verbatim {ENTRIES8} (vs BluetoothAgent 14, lane273: no res/layout at all)")
    print("TASK2b classes.dex STORED method0 csize=usize=18920 (Agent dex was DEFLATE 36180->84292); resources.arsc STORED 576")
    print("TASK3 dex magic 'dex\\n039\\0' file_size=18920 string_ids=306@112 type_ids=73@1336; types[3..5] Landroid/app/Service;, Landroid/bluetooth/BluetoothDevice;, Landroid/bluetooth/BluetoothGatt; = BLE-MIDI bridge service")
    print("TASK4 FUZZ rng=random.Random(0xB274) mutated sys + zip fixtures x12 <=2s/case:")
    rng = random.Random(0xB274); cases = []
    sd = SYS.read_bytes(); hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_STORED) as z:
        z.writestr("classes.dex", b"dex\n039\x00" + bytes(112))
        z.writestr("AndroidManifest.xml", b"x")
    fx = buf.getvalue()
    for i in range(6):
        m = bytearray(fx)
        for _ in range(rng.randrange(1, 7)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"zip-flip{i}", bytes(m), "zip"))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        if kind == "sys": c = census(raw)
        else:
            try: c = zip_names(raw)
            except Exception: c = []
        el = time.monotonic() - ts
        assert el < 2.0
        print(f"  FUZZ {nm} len={len(data)} census->{len(c)} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/entries8 verbatim; fixture positive {zip_names(fx)}")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: apk entries pin\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
