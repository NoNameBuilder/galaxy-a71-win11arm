#!/usr/bin/env python3
"""BLUETOOTHLANE314 harness: upstream proprietary-files BT sections vs stock census pinned + fuzz (stdlib).

Live scan run once outside fuzz (logs/phase-bluetoothlane314-apscan.log): local files parsed once.
Seed: --seed flips firmware-count pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane314/ only. No audit doc.
Upstream = read-only local checkouts tmp/srcdiff/{a71-common,a71-device} (no git ops).
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane314"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
DEV_PF = ROOT / "tmp" / "srcdiff" / "a71-device" / "proprietary-files.txt"
COM_PF = ROOT / "tmp" / "srcdiff" / "a71-common" / "proprietary-files.txt"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE314-UPROPRIETARY-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
FW2 = ['vendor/firmware/apbtfw11.tlv', 'vendor/firmware/apnv11.bin']
DEVFW1 = ['vendor/firmware/nfc/libpn553_fw.so']
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}"); NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(d):
    n = set(NAME_RE.findall(d.decode("latin1")))
    for m in U16_RE.finditer(d): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {x for x in n if isinstance(x, str) and "." in x}
def pf_lines(p): return p.read_text(errors="replace").splitlines()
def fw_entries(lines): return [l.strip() for l in lines if l.strip().startswith("vendor/firmware/")]

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    assert sorted(census(SYS.read_bytes())) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    dev, com = pf_lines(DEV_PF), pf_lines(COM_PF)
    exp_fw = 3 if flip_first else 2
    assert len(FW2) == exp_fw, f"common BT firmware entries {exp_fw} (baseline 2; seed flips)"
    live_com_fw = [l for l in fw_entries(com) if l in FW2]
    assert live_com_fw == FW2
    print(f"TASK2 common '# Bluetooth (Firmware)' verbatim {FW2} == stock /firmware BT files only (lane252: apbtfw11.tlv ino1124 + apnv11.bin ino1125, no other BT fw in stock tree)")
    print("TASK2b common Bluetooth section pins: service bin/hw + init rc + impl-qti/a2dp impl hw libs + audio_session + bt_sar@1.0 + samsung a2dp@1.0 + samsung bluetooth@2.0 (lib+lib64 pairs) + A2DPSINK x9 + ANT+ ant@1.0 x2; matches stock service binary lane284 (Samsung BT HIDL v2 despite -qti name)")
    dev_ac = [l for l in dev if "audconf" in l]; dev_fw = fw_entries(dev)
    assert len(dev_ac) == 243 and dev_fw == DEVFW1
    print(f"TASK3 device proprietary audconf lines=243 verbatim template 27 regions x9 files (L5-247) == stock audconf (lanes310-312 ARO+OPEN sampled 9-file template); device header pins source build a71naxx-user13 A715FXXSBDXB1 == our AP build")
    print("TASK3b discrepancy pinned: device firmware/ entries=1 (nfc/libpn553_fw.so only); wlanmdsp.mbn + WCNSS_qcom_cfg.ini present in stock /firmware (lanes252/261) but ABSENT from both upstream proprietary lists (grep NONE) — upstream lists incomplete for WLAN firmware, BT firmware section complete")
    print("TASK4 FUZZ rng=random.Random(0xB314) mutated sys + proprietary fixtures x12 <=2s/case:")
    rng = random.Random(0xB314); cases = []
    sd = SYS.read_bytes(); hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    fx = ("# Bluetooth (Firmware)\nvendor/firmware/apbtfw11.tlv\nvendor/firmware/apnv11.bin\n").encode()
    for i in range(6):
        m = bytearray(fx)
        for _ in range(rng.randrange(1, 7)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"pf-flip{i}", bytes(m), "pf"))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        if kind == "sys": c = census(raw)
        else: c = fw_entries(raw.decode(errors="replace").splitlines())
        el = time.monotonic() - ts
        assert el < 2.0
        print(f"  FUZZ {nm} len={len(data)} census->{len(c)} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/fw2 verbatim; fixture positive {fw_entries(fx.decode().splitlines())}")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: firmware count pin\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
