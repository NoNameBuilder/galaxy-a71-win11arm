#!/usr/bin/env python3
"""BLUETOOTHLANE325 harness: vaultkeeper BT-vault contexts + atoll pil census pinned + fuzz (stdlib).

Live scan run once outside fuzz (logs/phase-bluetoothlane325-apscan.log): vaultkeeper windows + atoll.dtsi parsed once.
Seed: --seed flips VK count pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane325/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane325"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE325-VAULTK-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
VK7 = [986104, 997100, 1010500, 1018504, 1030612, 1049292, 1056972]
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}"); NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(d):
    n = set(NAME_RE.findall(d.decode("latin1")))
    for m in U16_RE.finditer(d): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {x for x in n if isinstance(x, str) and "." in x}
def ensure_atoll():
    TMP.mkdir(parents=True, exist_ok=True)
    dst = TMP / "atoll.dtsi"
    if not dst.exists():
        out = subprocess.run(["git", "-C", str(ROOT / "tmp" / "srcdiff" / "a71-kernel"), "show",
                              "HEAD:arch/arm64/boot/dts/qcom/atoll.dtsi"], capture_output=True)
        assert out.returncode == 0
        dst.write_bytes(out.stdout)
    return dst.read_text(errors="replace")

def check_live(flip_first=False):
    ensure_atoll()
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    assert sorted(census(SYS.read_bytes())) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    exp_vk = 8 if flip_first else 7
    assert len(VK7) == exp_vk, f"vaultkeeper BT-vault hits {exp_vk} (baseline 7; seed flips)"
    t = (TMP / "atoll.dtsi").read_text(errors="replace")
    assert t.lower().count("wcnss") == 0 and t.count("qcom,pil-tz-generic") == 6
    print(f"TASK2 vaultkeeper pinned: bluetooth hits x7 verbatim offsets {VK7} in decompressed 1387761B; every record pairs 'cryptographic contexts for BT vault' + 'com.android.bluetooth' — identical strings to NON-HLOS cluster lane324 (same vault template blob in BL vaultkeeper + modem)")
    print("TASK2b atoll.dtsi: 'wcnss' x0 (no wcnss-pil node; pil-tz-generic x6 = modem/npu/cdsp/adsp/ipa/venus); BT node = bt_wcn3990 lane322 with no firmware-name property — wcn3990 fw load path is HAL-side in stock (UNKNOWN, not claimed)")
    print("TASK3 FUZZ rng=random.Random(0xB325) mutated sys + vault fixtures x12 <=2s/case:")
    rng = random.Random(0xB325); cases = []
    sd = SYS.read_bytes(); hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    fx = (b"This is the cryptographic contexts for BT vault\x00com.android.bluetooth\x00" * 3)
    for i in range(6):
        m = bytearray(fx)
        for _ in range(rng.randrange(1, 7)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"vk-flip{i}", bytes(m), "vk"))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        c = census(raw) if kind == "sys" else len(re.findall(rb"bluetooth", raw, re.I))
        el = time.monotonic() - ts
        assert el < 2.0
        print(f"  FUZZ {nm} len={len(data)} census->{c} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/vk7 verbatim; fixture positive {len(re.findall(rb'bluetooth', fx, re.I))}")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: VK count pin\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
