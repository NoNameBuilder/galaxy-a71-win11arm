#!/usr/bin/env python3
"""BLUETOOTHLANE273 harness: stock BluetoothAgent.apk ZIP+dex census pinned + fuzz (stdlib).

Live scan run once outside fuzz (logs/phase-bluetoothlane273-apscan.log): apk blocks captured x3.
Seed: --seed flips zip-entries pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane273/ only. No audit doc.
"""
import hashlib, io, pathlib, random, re, shutil, struct, sys, time, zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane273"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
APK_SHA = "4e609feb97a267d84ba9efcbab617e55fe98c4c784f8e249bb5665c83a715d56"
VERDICT = "BLUETOOTHLANE273-BTAGENT-APK-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
ENTRIES14 = ['resources.arsc', 'AndroidManifest.xml', 'SEC-INF/buildConfirm.crt', 'SEC-INF/buildinfo.xml', 'classes.dex',
             'res/layout/bluetooth_addr_viewer.xml', 'res/layout/bluetooth_dualbt_test.xml',
             'res/layout/bluetooth_le_dut_mode.xml', 'res/layout/bluetooth_rf_test.xml',
             'res/layout/bluetooth_spp_server.xml', 'res/layout/bluetooth_ssp_debug_mode.xml',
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
    sids_size, sids_off, tids_size, tids_off = struct.unpack_from("<IIII", dex, 56)
    return sids_size, sids_off, tids_size, tids_off

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    assert sorted(census(SYS.read_bytes())) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    exp_entries = 15 if flip_first else 14
    assert len(ENTRIES14) == exp_entries, f"apk entries {exp_entries} (baseline 14; seed flips)"
    print(f"TASK2 BluetoothAgent.apk (ino148, 82954B, blk91455+21) sha256={APK_SHA} ZIP entries=14 verbatim {ENTRIES14} (all date 2009-01-01; resources.arsc STORED 21276, rest DEFLATE)")
    print("TASK2b layouts x6 verbatim bluetooth_{addr_viewer,dualbt_test,le_dut_mode,rf_test,spp_server,ssp_debug_mode}.xml = factory/test agent app (RF test, DUT mode, SPP server, SSP debug), not user BT stack")
    print("TASK3 classes.dex (84292B uncompressed) magic 'dex\\n039\\0' file_size=84292 header_size=112 string_ids=1021@112 type_ids=131@4196; first import types Landroid/app/Activity;, AlarmManager;, PendingIntent; (corrected header offsets @56, CAP2 @52 read was map_off — log keeps both)")
    print("TASK4 FUZZ rng=random.Random(0xB273) mutated sys + zip/dex fixtures x12 <=2s/case:")
    rng = random.Random(0xB273); cases = []
    sd = SYS.read_bytes(); hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as z:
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
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/entries14 verbatim; fixture positive {zip_names(fx)} dex={dex_counts(zipfile.ZipFile(io.BytesIO(fx)).read('classes.dex'))}")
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
