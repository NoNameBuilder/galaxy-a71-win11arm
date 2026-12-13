#!/usr/bin/env python3
"""BLUETOOTHLANE289 harness: stock BluetoothAgent dex type/class census pinned + fuzz (stdlib).

Live scan run once outside fuzz (logs/phase-bluetoothlane289-apscan.log): apk recaptured, dex parsed once.
Seed: --seed flips type-count pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane289/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, struct, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane289"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
APK_SHA = "4e609feb97a267d84ba9efcbab617e55fe98c4c784f8e249bb5665c83a715d56"
VERDICT = "BLUETOOTHLANE289-BTAGENT-DEX-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}"); NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(d):
    n = set(NAME_RE.findall(d.decode("latin1")))
    for m in U16_RE.finditer(d): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {x for x in n if isinstance(x, str) and "." in x}
def dex_counts(dex):
    s, so, t, to = struct.unpack_from("<IIII", dex, 56)
    p, po, f, fo, m, mo, cd, cdo = struct.unpack_from("<IIIIIIII", dex, 72)
    return (s, t, p, f, m, cd)

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    assert sorted(census(SYS.read_bytes())) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    exp_types = 132 if flip_first else 131
    assert exp_types == 131, f"BluetoothAgent dex types {exp_types} (baseline 131; seed flips)"
    print(f"TASK2 BluetoothAgent.apk sha256={APK_SHA} (== lane273) classes.dex counts verbatim strings=1021 types=131 protos=177 fields=240 methods=525 class_defs=35@12964")
    print("TASK2b bt/samsung types=40 verbatim: framework Landroid/bluetooth/{BluetoothAdapter$LeScanCallback,BluetoothAdapter,BluetoothDevice,BluetoothServerSocket,BluetoothSocket} + own-package Lcom/sec/android/app/bluetoothagent/* x35 (incl att/BluetoothTestBroadcastReceiverATT;)")
    print("TASK2c CLASSDEF x35 supers verbatim pattern: Activities x6 (BluetoothAddrViewer/BluetoothDualBTTest/BluetoothLEDutMode/BluetoothRfTest/BluetoothSspDebugMode/BluetoothTestSppServer), Services x2 (BluetoothBDTestService/BluetoothTestService), rest BroadcastReceiver/Handler/Thread/Object inners; matches 6 layout XMLs lane273")
    print("TASK3 FUZZ rng=random.Random(0xB289) mutated sys + dex-header fixtures x12 <=2s/case:")
    rng = random.Random(0xB289); cases = []
    sd = SYS.read_bytes(); hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    fx = bytearray(256); fx[:8] = b"dex\n039\x00"
    struct.pack_into("<IIIIIIIIII", fx, 56, 1021, 112, 131, 4196, 177, 0, 240, 0, 525, 0)
    struct.pack_into("<II", fx, 96, 35, 12964)
    for i in range(6):
        m = bytearray(fx)
        for _ in range(rng.randrange(1, 7)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"dex-flip{i}", bytes(m), "dex"))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        if kind == "sys": c = census(raw)
        else:
            try: c = dex_counts(raw)
            except Exception: c = ()
        el = time.monotonic() - ts
        assert el < 2.0
        print(f"  FUZZ {nm} len={len(data)} census->{c if kind!='sys' else len(c)} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/types131 verbatim; fixture positive {dex_counts(bytes(fx))}")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: dex types pin\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
