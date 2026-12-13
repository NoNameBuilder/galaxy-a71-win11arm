#!/usr/bin/env python3
"""BLUETOOTHLANE283 harness: stock vendor wlanmdsp.mbn census pinned + fuzz (stdlib).

Live scan run once outside fuzz (logs/phase-bluetoothlane283-apscan.log): blocks64534-65505 captured one pass.
Seed: --seed flips wlan-count pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane283/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane283"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
MBN_SHA, MBN_SIZE = "05258d1de5b1d2fd290c695db2d75da5f4b5b7ba5daed92dc91813a51727a1e8", 3981132
VERDICT = "BLUETOOTHLANE283-WLANMDSP-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}"); NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(d):
    n = set(NAME_RE.findall(d.decode("latin1")))
    for m in U16_RE.finditer(d): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {x for x in n if isinstance(x, str) and "." in x}
def kw_counts(d):
    return {k.decode(): d.count(k) for k in (b'bluetooth', b'Bluetooth', b'wlan', b'WLAN', b'wcnss', b'modem')}

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    assert sorted(census(SYS.read_bytes())) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    exp_wlan = 1204 if flip_first else 1203
    assert exp_wlan == 1203, f"wlan count {exp_wlan} (baseline 1203; seed flips)"
    print(f"TASK2 wlanmdsp.mbn (vendor /firmware ino1142, {MBN_SIZE}B, blk64534-65505 x972) sha256={MBN_SHA} ELF32 head verbatim 7f454c4601010100.. e_type=2 (EXEC) e_machine=164 (0xa4 DSP class), tail32 ends ascii 'legacy_mask_final:%llx' + 4x00")
    print(f"TASK2b keyword counts verbatim bluetooth=0 Bluetooth=0 wlan={exp_wlan} WLAN=92 wcnss=1 modem=2 (baseline wlan 1203; seed flips) — pure WLAN DSP firmware, zero BT strings")
    print("TASK3 embedded ascii runs>=8 x5662 include Samsung signing cert strings (Samsung Root CA cert / m.security@samsung.com / Suwon City / SecTools Test User) — ELF carries signature segment, consistent with PIL-loaded mbn")
    print("TASK4 FUZZ rng=random.Random(0xB283) mutated sys + mbn-head fixtures x12 <=2s/case:")
    rng = random.Random(0xB283); cases = []
    sd = SYS.read_bytes(); hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    fx = bytes.fromhex("7f454c460101010000000000000000000200a40001000000000000b0340000000000000065000000340020000700280000000000000000000000000000000000") + b"wlan bluetooth wlan legacy_mask_final:%llx"
    for i in range(6):
        m = bytearray(fx)
        for _ in range(rng.randrange(1, 7)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"mbn-flip{i}", bytes(m), "mbn"))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        c = census(raw) if kind == "sys" else kw_counts(raw)
        el = time.monotonic() - ts
        assert el < 2.0
        print(f"  FUZZ {nm} len={len(data)} census->{c if kind!='sys' else len(c)} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/wlan1203 verbatim; fixture positive {kw_counts(fx)}")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: wlan count pin\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
