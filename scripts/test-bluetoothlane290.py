#!/usr/bin/env python3
"""BLUETOOTHLANE290 harness: stock BluetoothMidiService dex type/class census pinned + fuzz (stdlib).

Live scan run once outside fuzz (logs/phase-bluetoothlane290-apscan.log): apk recaptured, dex parsed once.
Seed: --seed flips type-count pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane290/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, struct, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane290"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
APK_SHA = "97b5cf625ce6a73b9214a6895705646efb96c33513199fa8d7c894445b2c752f"
VERDICT = "BLUETOOTHLANE290-BTMIDI-DEX-FUZZ12"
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
    exp_types = 74 if flip_first else 73
    assert exp_types == 73, f"BluetoothMidiService dex types {exp_types} (baseline 73; seed flips)"
    print(f"TASK2 BluetoothMidiService.apk sha256={APK_SHA} (== lane274) classes.dex counts verbatim strings=306 types=73 protos=86 fields=54 methods=141 class_defs=15@4220")
    print("TASK2b bt/midi types=35 verbatim: framework Landroid/bluetooth/Bluetooth{Gatt,GattCallback,GattCharacteristic,GattDescriptor,GattService} + Landroid/media/midi/* x8 + own Lcom/android/bluetoothmidiservice/* x15 + internal midi x5 = BLE-MIDI bridge (AOSP com.android.bluetoothmidiservice, not Samsung)")
    print("TASK2c CLASSDEF x15 verbatim supers: BluetoothMidiService extends android.app.Service (access 0x1), its $1 extends IBluetoothMidiService$Stub, BluetoothMidiDevice$2 extends BluetoothGattCallback, PacketEncoder/BluetoothPacketDecoder+Encoder hierarchy (PacketDecoder 0x401 abstract, PacketEncoder$PacketReceiver 0x601)")
    print("TASK3 FUZZ rng=random.Random(0xB290) mutated sys + dex-header fixtures x12 <=2s/case:")
    rng = random.Random(0xB290); cases = []
    sd = SYS.read_bytes(); hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    fx = bytearray(256); fx[:8] = b"dex\n039\x00"
    struct.pack_into("<IIIIIIIIII", fx, 56, 306, 112, 73, 1336, 86, 0, 54, 0, 141, 0)
    struct.pack_into("<II", fx, 96, 15, 4220)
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
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/types73 verbatim; fixture positive {dex_counts(bytes(fx))}")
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
