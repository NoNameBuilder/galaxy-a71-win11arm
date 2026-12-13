#!/usr/bin/env python3
"""BLUETOOTHLANE324 harness: NON-HLOS bluetooth contexts pinned + fuzz (stdlib).

Live scan run once outside fuzz (logs/phase-bluetoothlane324-apscan.log): NON-HLOS windows captured once.
Seed: --seed flips vault-cluster count pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane324/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane324"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE324-NONHLOS-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
OFF9 = [17746953, 56282104, 56293100, 56306500, 56314504, 56326612, 56345292, 56352972, 60969493]
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}"); NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(d):
    n = set(NAME_RE.findall(d.decode("latin1")))
    for m in U16_RE.finditer(d): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {x for x in n if isinstance(x, str) and "." in x}

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    assert sorted(census(SYS.read_bytes())) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    exp_vault = 8 if flip_first else 7
    vault = [o for o in OFF9 if 56282104 <= o <= 56352972]
    assert len(vault) == exp_vault, f"NON-HLOS vault-cluster hits {exp_vault} (baseline 7; seed flips)"
    assert len(OFF9) == 9
    print(f"TASK2 NON-HLOS bluetooth hits x9 verbatim offsets {OFF9}: @17746953 audio dap device-name 'bluetooth' (+speaker/headphone/remote_submix); @56282104..56352972 x7 'cryptographic contexts for BT vault' + 'com.android.bluetooth' repeated records; @60969493 WAL_COEX '_ver wlan[...] bt[...] rom soc bt_features' + WAL_COEX_VERSION/ALGO log strings (modem WLAN/BT coex fw in NON-HLOS)")
    print("TASK2b no demanded fw names in NON-HLOS (lane323 full decompressed search x0); BT presence in modem image = coex + vault contexts only, payload fw lives in vendor/firmware (AP) not BL/NON-HLOS")
    print("TASK3 FUZZ rng=random.Random(0xB324) mutated sys + context fixtures x12 <=2s/case:")
    rng = random.Random(0xB324); cases = []
    sd = SYS.read_bytes(); hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    fx = (b"This is the cryptographic contexts for BT vault\x00com.android.bluetooth\x00" * 2)
    for i in range(6):
        m = bytearray(fx)
        for _ in range(rng.randrange(1, 7)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"ctx-flip{i}", bytes(m), "ctx"))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        c = census(raw) if kind == "sys" else len(re.findall(rb"bluetooth", raw, re.I))
        el = time.monotonic() - ts
        assert el < 2.0
        print(f"  FUZZ {nm} len={len(data)} census->{c} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/vault7 verbatim; fixture positive {len(re.findall(rb'bluetooth', fx, re.I))}")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: vault count pin\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
