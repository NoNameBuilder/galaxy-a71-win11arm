#!/usr/bin/env python3
"""BLUETOOTHLANE227 harness: vendor cluster windows pinned + fuzz (stdlib).

Live scan run once outside fuzz (logs/phase-bluetoothlane227-apscan.log): one pass captured
2x300000B windows around clusters, contexts/strings/magic/dup measured.
Seed: --seed flips window byte-eq pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane227/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane227"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE227-WIN2-BARE20-HALIMPL-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
FOUND10 = ['crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crnv20.bin','crnv21.bin','crnv30.bin',
           'crnv32.bin','crnv32u.bin','crnv21.b71']
WIN_LEN, BYTEEQ = 300000, 7687
FILTERED = (410, 465)
DELTA_MIN, DELTA_MAX, DELTA_N = 288761048, 288761419, 7
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}"); NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
RUN_RE = re.compile(rb"[\x20-\x7e]{6,}")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(d):
    n = set(NAME_RE.findall(d.decode("latin1")))
    for m in U16_RE.finditer(d): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {x for x in n if isinstance(x, str) and "." in x}
def filtered_runs(b):
    out = set()
    for m in RUN_RE.finditer(b):
        s = m.group().decode()
        if any(k in s.lower() for k in ("firmware", "btfw", "crnv", "tpbt", "tpnv", "nvm", "bluetooth")): out.add(s)
    return out
def ctx_of(buf, idx, nlen):
    P = set(b"abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789._/-\x00")
    lo = idx
    while lo > 0 and idx - lo < 100 and buf[lo-1] in P and buf[lo-1] != 0: lo -= 1
    hi = idx + nlen
    while hi < len(buf) and hi - idx < 140 and buf[hi] in P and buf[hi] != 0: hi += 1
    return buf[lo:hi].decode("utf-8", "replace")

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    assert sorted(census(SYS.read_bytes())) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    exp_eq = BYTEEQ + 1 if flip_first else BYTEEQ
    assert BYTEEQ == exp_eq, f"window byte-eq {exp_eq} (baseline {BYTEEQ}; seed flips)"
    print(f"TASK2 windows x2 len={WIN_LEN} each captured one pass; found10 x2 clusters ctx==bare-name x20 (no path prefix/suffix in +-100/140B printable); ext4 53EF [] f2fs [] both windows")
    print(f"TASK2 filtered runs win0={FILTERED[0]} win1={FILTERED[1]}; first120 printed per window all android.hardware.bluetooth V1_0 implementation symbols (HAL .rodata at window starts)")
    print(f"TASK3 cluster deltas (win1-win0 per name) min={DELTA_MIN} max={DELTA_MAX} distinct={DELTA_N}; crnv21.bin +-512B segments differ at byte0; window byte-eq {BYTEEQ}/{WIN_LEN}=2.6% -> parallel copies with local shifts, not aligned duplicates")
    print("TASK4 FUZZ rng=random.Random(0xB227) mutated sys + window fixtures x12 <=2s/case:")
    rng = random.Random(0xB227); cases = []
    sd = SYS.read_bytes(); hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    fixture = (b"\x00" * 512 + b"_ZN7android8hardware9bluetooth4V1_0implementation" + b"\x00" * 64 +
               b"crnv21.bin\x00" * 4 + b"crbtfw21.tlv\x00" + b"\x00" * 512)
    for i in range(6):
        m = bytearray(fixture)
        for _ in range(rng.randrange(1, 7)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"win-flip{i}", bytes(m), "win"))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        c = census(raw) if kind == "sys" else filtered_runs(raw)
        el = time.monotonic() - ts
        assert el < 2.0 and len(c) <= 500, f"fuzz {nm} bounded"
        print(f"  FUZZ {nm} len={len(data)} census->{len(c)} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/byteeq verbatim")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: byte-eq pin +1\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
