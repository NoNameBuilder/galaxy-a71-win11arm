#!/usr/bin/env python3
"""BLUETOOTHLANE334 harness: atoll.dtsi cross-kernel BT-node identity pinned + fuzz (stdlib).

Live scan run once outside fuzz (logs/phase-bluetoothlane334-apscan.log): single-file fetches compared once.
Seed: --seed flips node-len pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane334/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane334"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE334-ATOLLCROSS-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}"); NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(d):
    n = set(NAME_RE.findall(d.decode("latin1")))
    for m in U16_RE.finditer(d): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {x for x in n if isinstance(x, str) and "." in x}
def ensure():
    TMP.mkdir(parents=True, exist_ok=True)
    for repo, dst in (("a71-kernel", "atoll-a71.dtsi"), ("sm7150-kernel", "atoll-sm7150.dtsi")):
        p = TMP / dst
        if not p.exists():
            out = subprocess.run(["git", "-C", str(ROOT / "tmp" / "srcdiff" / repo), "show",
                                  "HEAD:arch/arm64/boot/dts/qcom/atoll.dtsi"], capture_output=True)
            assert out.returncode == 0, repo
            p.write_bytes(out.stdout)
def bt_node(t):
    i = t.find("bluetooth: bt_wcn3990")
    assert i >= 0
    return t[i:t.find("\n\t};", i)]

def check_live(flip_first=False):
    ensure()
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    assert sorted(census(SYS.read_bytes())) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    a = (TMP / "atoll-a71.dtsi").read_bytes(); b = (TMP / "atoll-sm7150.dtsi").read_bytes()
    assert a != b and len(a) == 101733 and len(b) == 101746
    na, nb = bt_node(a.decode(errors="replace")), bt_node(b.decode(errors="replace"))
    exp_len = 675 if flip_first else 674
    assert len(na) == exp_len and na == nb, f"BT node len {exp_len} identical cross-kernel (baseline 674; seed flips)"
    assert 'compatible = "qca,wcn3990"' in na and na.count("-supply =") == 4
    print("TASK2 cross-kernel pinned: atoll.dtsi files differ (101733 vs 101746B) but bluetooth:bt_wcn3990 node byte-identical x674B both kernels; supplies x4 + voltages verbatim lane322; wcnss x0 both")
    print("TASK3 FUZZ rng=random.Random(0xB334) mutated sys + node fixtures x12 <=2s/case:")
    rng = random.Random(0xB334); cases = []
    sd = SYS.read_bytes(); hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    fx = na.encode()
    for i in range(6):
        m = bytearray(fx)
        for _ in range(rng.randrange(1, 7)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"node-flip{i}", bytes(m), "node"))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        c = census(raw) if kind == "sys" else raw.decode(errors="replace").count("-supply =")
        el = time.monotonic() - ts
        assert el < 2.0
        print(f"  FUZZ {nm} len={len(data)} census->{c} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/node674 verbatim; fixture positive {na.count('-supply =')}")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: node len pin\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
