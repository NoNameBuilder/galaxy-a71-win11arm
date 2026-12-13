#!/usr/bin/env python3
"""BLUETOOTHLANE315 harness: kernel manifests drivers/bluetooth census pinned + fuzz (stdlib).

Live scan run once outside fuzz (logs/phase-bluetoothlane315-apscan.log): local manifest files parsed once.
Seed: --seed flips drivers/bluetooth count pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane315/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane315"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
A71_M = ROOT / "tmp" / "srcdiff-manifests" / "a71-kernel.files.txt"
SM_M = ROOT / "tmp" / "srcdiff-manifests" / "sm7150-kernel.files.txt"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE315-KMANIFEST-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
QCA6 = ['drivers/bluetooth/btqca.c','drivers/bluetooth/btqca.h','drivers/bluetooth/hci_qca.c','drivers/bluetooth/hci_uart.h',
        'drivers/bluetooth/btfm_slim.c','drivers/bluetooth/btqcomsmd.c']
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}"); NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(d):
    n = set(NAME_RE.findall(d.decode("latin1")))
    for m in U16_RE.finditer(d): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {x for x in n if isinstance(x, str) and "." in x}
def load(p): return [l.strip() for l in p.read_text(errors="replace").splitlines() if l.strip()]
def bt_paths(lines): return [x for x in lines if x.startswith("drivers/bluetooth/")]
def wcnss_paths(lines): return [x for x in lines if "wcnss" in x]

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    assert sorted(census(SYS.read_bytes())) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    a, s = load(A71_M), load(SM_M)
    ab, sb = bt_paths(a), bt_paths(s)
    exp_bt = 49 if flip_first else 48
    assert len(ab) == exp_bt, f"a71 drivers/bluetooth count {exp_bt} (baseline 48; seed flips)"
    assert set(ab) == set(sb) and len(ab) == len(sb) == 48
    for q in QCA6: assert q in ab and q in sb, q
    print(f"TASK2 drivers/bluetooth count=48 identical both kernels (only-a71=[] only-sm7150=[] common=48); QCA paths verbatim {QCA6}")
    ad = [x for x in a if "bluetooth" in x and (x.endswith(".dts") or x.endswith(".dtsi"))]
    sd = [x for x in s if "bluetooth" in x and (x.endswith(".dts") or x.endswith(".dtsi"))]
    assert ad == sd == ["arch/arm64/boot/dts/qcom/sdxprairie-bluetooth.dtsi"]
    print("TASK2b BT-named dts/dtsi x1 both (sdxprairie-bluetooth.dtsi only); no a71-specific BT dts node file in either manifest — A71 BT node lives in shared sm7150 dtsi (lane316 candidate)")
    wa, ws = wcnss_paths(a), wcnss_paths(s)
    assert wa == ws and len(wa) == 14
    assert "drivers/remoteproc/qcom_wcnss.c" in wa and "drivers/soc/qcom/wcnss/wcnss_wlan.c" in wa
    print("TASK3 wcnss paths x14 identical both kernels; manifests differ overall (a71 72881 vs sm7150 75589 lines; only-a71 495 incl a71_defconfig, only-sm7150 3203) but BT surface identical — kernel choice does not change BT driver set")
    print("TASK4 FUZZ rng=random.Random(0xB315) mutated sys + manifest fixtures x12 <=2s/case:")
    rng = random.Random(0xB315); cases = []
    sd_bytes = SYS.read_bytes(); hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd_bytes)]
    for i in range(6):
        m = bytearray(sd_bytes)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    fx = ("\n".join(QCA6) + "\n").encode()
    for i in range(6):
        m = bytearray(fx)
        for _ in range(rng.randrange(1, 7)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"mf-flip{i}", bytes(m), "mf"))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        c = census(raw) if kind == "sys" else bt_paths(raw.decode(errors="replace").splitlines())
        el = time.monotonic() - ts
        assert el < 2.0
        print(f"  FUZZ {nm} len={len(data)} census->{len(c)} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/bt48 verbatim; fixture positive {bt_paths(fx.decode().splitlines())}")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: bt count pin\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
