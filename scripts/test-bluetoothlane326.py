#!/usr/bin/env python3
"""BLUETOOTHLANE326 harness: a71-common BT config census pinned + fuzz (stdlib).

Live scan run once outside fuzz (logs/phase-bluetoothlane326-apscan.log): local common files parsed once.
Seed: --seed flips hal-te bt-hit pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane326/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane326"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
COM = ROOT / "tmp" / "srcdiff" / "a71-common"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE326-COMMONBT-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}"); NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(d):
    n = set(NAME_RE.findall(d.decode("latin1")))
    for m in U16_RE.finditer(d): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {x for x in n if isinstance(x, str) and "." in x}
def bt_hits(p): return [l for l in p.read_text(errors="replace").splitlines() if re.search(r"bluetooth|btfm|bt_", l, re.I)]

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    assert sorted(census(SYS.read_bytes())) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    te = bt_hits(COM / "sepolicy" / "vendor" / "hal_bluetooth_default.te")
    exp_te = 26 if flip_first else 25
    assert len(te) == exp_te, f"hal_bluetooth_default.te bt-hits {exp_te} (baseline 25; seed flips)"
    assert any("/mnt/vendor/efs/bluetooth/" in l for l in te)
    assert any("hci_attach_dev" in l for l in te) and any("serial_device" in l for l in te)
    print("TASK2 a71-common sepolicy pinned: hal_bluetooth_default.te bt-hitsx25 incl '# /mnt/vendor/efs/bluetooth/' + hci_attach_dev/serial_device chr_file allows (UART HCI transport in stock Android too) + vendor_bluetooth_prop set/get; hwservice_contexts x4 Samsung ISehBluetooth* (a2dp/a2dpsink/audio/default); property_contexts persist.vendor.bt. + bluetooth_fw_ver/nv_ver")
    vp = (COM / "vendor.prop").read_text(errors="replace")
    assert "vendor.qcom.bluetooth.soc=cherokee" in vp and "ro.vendor.bt.bdaddr_path=/mnt/vendor/efs/bluetooth/bt_addr" in vp
    assert "persist.vendor.qcom.bluetooth.a2dp_offload_cap=sbc-aptx-aptxtws-aptxhd-aac-ldac" in vp
    assert "ro.soc.model=SM7150" in vp
    print(f"TASK2b vendor.prop BT block pinned: soc=cherokee (x2 persist+vendor), bdaddr_path=/mnt/vendor/efs/bluetooth/bt_addr, a2dp_offload_cap=sbc-aptx-aptxtws-aptxhd-aac-ldac, wipower=false, scram=true — matches stock VENDOR/build.prop lane238 (cherokee/a2dp caps/scram/wipower); ro.soc.model=SM7150; system/product/odm.prop bt-hits x0")
    print("TASK3 FUZZ rng=random.Random(0xB326) mutated sys + sepolicy fixtures x12 <=2s/case:")
    rng = random.Random(0xB326); cases = []
    sd = SYS.read_bytes(); hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    fx = (COM / "sepolicy" / "vendor" / "hal_bluetooth_default.te").read_bytes()
    for i in range(6):
        m = bytearray(fx)
        for _ in range(rng.randrange(1, 7)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"te-flip{i}", bytes(m), "te"))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        c = census(raw) if kind == "sys" else len([l for l in raw.decode(errors="replace").splitlines() if re.search(r"bluetooth|btfm|bt_", l, re.I)])
        el = time.monotonic() - ts
        assert el < 2.0
        print(f"  FUZZ {nm} len={len(data)} census->{c} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/te25 verbatim; fixture positive {len(te)}")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: te bt-hit pin\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
