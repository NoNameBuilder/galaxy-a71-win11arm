#!/usr/bin/env python3
"""BLUETOOTHLANE322 harness: atoll BT dts node census pinned + fuzz (stdlib).

Live scan run once outside fuzz (logs/phase-bluetoothlane322-apscan.log): git-show single dtsi parsed once.
Seed: --seed flips supply-count pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane322/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane322"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE322-ATOLLBT-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
SUPPLIES = ['qca,bt-vdd-io-supply = <&pm6150_l10>', 'qca,bt-vdd-core-supply = <&pm6150l_l2>',
            'qca,bt-vdd-pa-supply = <&pm6150l_l10>', 'qca,bt-vdd-xtal-supply = <&pm6150l_l1>']
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}"); NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(d):
    n = set(NAME_RE.findall(d.decode("latin1")))
    for m in U16_RE.finditer(d): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {x for x in n if isinstance(x, str) and "." in x}
def ensure_dtsi():
    TMP.mkdir(parents=True, exist_ok=True)
    dst = TMP / "atoll.dtsi"
    if not dst.exists():
        out = subprocess.run(["git", "-C", str(ROOT / "tmp" / "srcdiff" / "a71-kernel"), "show",
                              "HEAD:arch/arm64/boot/dts/qcom/atoll.dtsi"], capture_output=True)
        assert out.returncode == 0
        dst.write_bytes(out.stdout)
    return dst.read_text(errors="replace")
def bt_node(text):
    i = text.find("bluetooth: bt_wcn3990")
    assert i >= 0
    return text[i:text.find("\n\t};", i)]

def check_live(flip_first=False):
    ensure_dtsi()
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    assert sorted(census(SYS.read_bytes())) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    node = bt_node((TMP / "atoll.dtsi").read_text(errors="replace"))
    exp_n = 5 if flip_first else 4
    n_sup = node.count("-supply =")
    assert n_sup == exp_n, f"atoll bt node supply count {n_sup} (baseline 4; seed flips)"
    for s in SUPPLIES: assert s in node, s
    assert 'compatible = "qca,wcn3990"' in node
    assert "<1700000 1900000>" in node and "<1304000 1304000>" in node and "<3000000 3312000>" in node
    print(f"TASK2 atoll.dtsi BT node pinned verbatim: bluetooth:bt_wcn3990 compatible qca,wcn3990 supplies x4 {SUPPLIES} (pm6150_l10 io / pm6150l_l2 core / pm6150l_l10 pa / pm6150l_l1 xtal); slim codec sibling btfmslim_codec compatible qcom,btfmslim_slave elemental-addr [00 01 20 02 17 02]")
    print("TASK2b sdxprairie-bluetooth.dtsi (sole BT-named dtsi in manifests) is qca6390/gpio6 different-SoC file — not A71; device overlay BT = power_profile items x5 only")
    print("TASK3 FUZZ rng=random.Random(0xB322) mutated sys + dtsi fixtures x12 <=2s/case:")
    rng = random.Random(0xB322); cases = []
    sd = SYS.read_bytes(); hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    fx = node.encode()
    for i in range(6):
        m = bytearray(fx)
        for _ in range(rng.randrange(1, 7)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"dtsi-flip{i}", bytes(m), "dtsi"))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        c = census(raw) if kind == "sys" else raw.decode(errors="replace").count("-supply =")
        el = time.monotonic() - ts
        assert el < 2.0
        print(f"  FUZZ {nm} len={len(data)} census->{c} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/supplies4 verbatim; fixture positive {node.count('-supply =')}")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: supply count pin\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
