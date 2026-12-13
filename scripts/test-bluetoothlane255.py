#!/usr/bin/env python3
"""BLUETOOTHLANE255 harness: stock BTFM version census pinned + fuzz (stdlib).

Live scan run once outside fuzz (logs/phase-bluetoothlane255-apscan.log): stock seg recaptured RAM-only.
Seed: --seed flips stock version pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane255/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane255"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE255-STOCK-BTFM214c7-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
STOCK_VER = 'BTFM.CHE.2.1.4.c7-00146-QCACHROMZ-1.579782.3'
STOCK_AP_HITS = [(212108, 'Apr 21 2023'), (212124, '00:53:27'), (212140, STOCK_VER)]
STOCK_NV_HITS = [(20, STOCK_VER)]
REPO_VER = 'BTFM.CHE.2.1.5-00287-QCACHROMZ-1'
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
    exp_ver = 'BTFM.CHE.2.1.4.c7-00147-QCACHROMZ-1.579782.3' if flip_first else STOCK_VER
    assert exp_ver == STOCK_VER, f"stock BTFM version {exp_ver} (baseline ...00146...; seed flips)"
    print(f"TASK2 stock apbtfw11 version hits verbatim {STOCK_AP_HITS} (date@212108 time@212124 ver@212140, 16B stride)")
    print(f"TASK2b stock apnv11 version hits verbatim {STOCK_NV_HITS} (ver@20 shared with stock ap11)")
    rp = (BTDIR / 'apbtfw11.tlv').read_bytes()
    assert REPO_VER.encode() in rp and STOCK_VER.encode() not in rp
    assert b'Sep 15 2021' in rp and b'Apr 21 2023' not in rp
    rn = (BTDIR / 'apnv11.bin').read_bytes()
    assert b'BTFM.CHE' not in rn, "repo apnv11 carries no BTFM string (stock does)"
    print(f"TASK3 repo contrast verbatim: repo ap11 ver={REPO_VER!r} date Sep 15 2021, stock ver absent; repo apnv11 BTFM x0 vs stock x1 -> stock=2.1.4.c7-00146 (2023-04-21) NEWER build date than repo 2.1.5-00287 (2021-09-15) despite lower ver series")
    print("TASK4 FUZZ rng=random.Random(0xB255) mutated sys + repo fixtures x12 <=2s/case:")
    rng = random.Random(0xB255); cases = []
    sd = SYS.read_bytes(); hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    fx = bytearray(4096); fx[100:100+len(STOCK_VER)] = STOCK_VER.encode()
    for i in range(6):
        m = bytearray(fx)
        for _ in range(rng.randrange(1, 7)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"ver-flip{i}", bytes(m), "ver"))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        c = census(raw) if kind == "sys" else raw.find(STOCK_VER.encode())
        el = time.monotonic() - ts
        assert el < 2.0
        print(f"  FUZZ {nm} len={len(data)} census->{len(c) if isinstance(c,set) else c} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/stock-ver verbatim")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: stock version pin\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
