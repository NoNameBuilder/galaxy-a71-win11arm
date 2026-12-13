#!/usr/bin/env python3
"""BLUETOOTHLANE335 harness: INF 39 Parameters vs sys string universe pinned + fuzz (stdlib).

Live scan run once outside fuzz (logs/phase-bluetoothlane335-apscan.log): INF+sys parsed once.
Seed: --seed flips distinct-count pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane335/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane335"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"; INF = BTDIR / "qcbtfmuart7150.inf"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE335-PARAMS39-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
ABSENT39 = ['A2dpOffloadEnabled', 'BaudRate', 'LTECoexEnabled']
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
    inf = INF.read_text(encoding="utf-16")
    names = re.findall(r"HKR, Parameters, ([A-Za-z0-9_]+),", inf)
    uniq = sorted(set(names))
    exp_n = 40 if flip_first else 39
    assert len(names) == 78 and len(uniq) == exp_n, f"distinct params {exp_n} (baseline 39, entries 78; seed flips)"
    sysd = SYS.read_bytes()
    u16 = {r.decode("utf-16le") for r in re.findall(rb"(?:[\x20-\x7e]\x00){3,}", sysd)}
    pres = [p for p in uniq if p in u16]
    absent = [p for p in uniq if p not in u16]
    assert len(pres) == 36 and absent == ABSENT39, f"present36 absent={absent}"
    assert "Baudrate" in u16 and "DefaultBaudRate" in u16 and "LteCoexEnabled" in u16
    assert sysd.lower().count("a2dpoffloadenabled".encode("utf-16le")) == 0
    print("TASK2 params pinned: 39 distinct (78 entries device+service), 36 exact-case utf16-present in sys; BaudRate->sys 'Baudrate' + LTECoexEnabled->sys 'LteCoexEnabled' (case-insensitive registry match, no fix needed); A2dpOffloadEnabled string-absent even ci (unread NOT claimed -- constructed names possible)")
    print("TASK3 FUZZ rng=random.Random(0xB335) mutated sys + INF fixtures x12 <=2s/case:")
    rng = random.Random(0xB335); cases = []
    sd = SYS.read_bytes(); hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    fx = INF.read_bytes()
    for i in range(6):
        m = bytearray(fx)
        for _ in range(rng.randrange(1, 7)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"inf-flip{i}", bytes(m), "inf"))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        c = census(raw) if kind == "sys" else len(set(re.findall(r"HKR, Parameters, ([A-Za-z0-9_]+),", raw.decode("utf-16", errors="replace"))))
        el = time.monotonic() - ts
        assert el < 2.0
        print(f"  FUZZ {nm} len={len(data)} census->{c} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/params39 verbatim; fixture positive {len(uniq)}")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: params count pin\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
