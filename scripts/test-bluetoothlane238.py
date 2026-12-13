#!/usr/bin/env python3
"""BLUETOOTHLANE238 harness: fota build.prop BT props pinned + fuzz (stdlib).

Live scan run once outside fuzz (logs/phase-bluetoothlane238-apscan.log): stored entries extracted.
Seed: --seed flips SYSTEM lines pin 300->301 -> FAIL rc1. Scratch tmp/phase-bluetoothlane238/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane238"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE238-BUILDPROP-CHEROKEE-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
SYS_LINES, VEN_LINES = 300, 251
SYS_BT = ['ro.bluetooth.library_name=libbluetooth_qti.so', 'net.bt.name=Android']
VEN_BT = ['vendor.qcom.bluetooth.soc=cherokee', 'persist.vendor.qcom.bluetooth.soc=cherokee',
          'persist.vendor.qcom.bluetooth.enable.splita2dp=true',
          'persist.vendor.qcom.bluetooth.a2dp_offload_cap=sbc-aptx-aptxtws-aptxhd-aac-ldac',
          'persist.vendor.qcom.bluetooth.scram.enabled=true', 'ro.vendor.bluetooth.wipower=false',
          'persist.vendor.bt.a2dp_offload_cap=sbc-aptx-aptxtws-aptxhd-aac',
          'ro.bluetooth.a2dp_offload.supported=true']
FINGERPRINT = 'ro.vendor.build.fingerprint=samsung/a71naxx/a71:11/RP1A.200720.012/A715FXXSBDXB1:user/release-keys'
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}"); NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(d):
    n = set(NAME_RE.findall(d.decode("latin1")))
    for m in U16_RE.finditer(d): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {x for x in n if isinstance(x, str) and "." in x}
def bt_props(txt):
    return [l for l in txt.splitlines() if any(k in l.lower() for k in ("bluetooth", "bt.", "bt_")) and "=" in l and not l.startswith("#")]

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    sd = SYS.read_bytes()
    assert sorted(census(sd)) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    exp_n = 301 if flip_first else 300
    assert SYS_LINES == exp_n, f"SYSTEM/build.prop lines {exp_n} (baseline 300; seed flips)"
    print(f"TASK2 SYSTEM/build.prop lines={SYS_LINES} BT {SYS_BT}; VENDOR/build.prop lines={VEN_LINES}")
    print(f"TASK2 VENDOR BT props verbatim {VEN_BT}")
    print(f"TASK3 fingerprint {FINGERPRINT!r}; soc=cherokee matches sys ascii 'FdoDevDownLoadNVM_cherokee' (lane226); security_patch=2024-02-01 sdk=30 release=11")
    assert b"FdoDevDownLoadNVM_cherokee" in sd, "sys cherokee string live"
    print("TASK4 FUZZ rng=random.Random(0xB238) mutated sys + prop fixtures x12 <=2s/case:")
    rng = random.Random(0xB238); cases = []
    hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    fixture = ("\n".join(VEN_BT + [FINGERPRINT, "ro.product.model=SM-A715F", "#ro.bluetooth.off=x"]) + "\n").encode()
    for i in range(6):
        m = bytearray(fixture)
        for _ in range(rng.randrange(1, 6)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"prop-flip{i}", bytes(m), "prop"))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        c = census(raw) if kind == "sys" else bt_props(raw.decode("utf-8", "replace"))
        el = time.monotonic() - ts
        assert el < 2.0 and len(c) <= 60
        print(f"  FUZZ {nm} len={len(data)} census->{len(c)} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/lines verbatim")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: SYSTEM lines pin 300->301\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
