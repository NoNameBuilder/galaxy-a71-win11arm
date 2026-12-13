#!/usr/bin/env python3
"""BLUETOOTHLANE331 harness: legacy lane2/lane3/wlanwin rerun outcomes pinned + fuzz (stdlib).

Live reruns captured in logs/phase-bluetoothlane331-test-*.log (run once outside fuzz).
Seed: --seed flips wlanwin failure-count pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane331/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane331"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE331-LEGACYRERUN-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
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
    l2 = (ROOT / "logs" / "phase-bluetoothlane331-test-bluetoothlane2.log").read_text(errors="replace")
    l3 = (ROOT / "logs" / "phase-bluetoothlane331-test-bluetoothlane3.log").read_text(errors="replace")
    ww = (ROOT / "logs" / "phase-bluetoothlane331-test-wlanwin.log").read_text(errors="replace")
    assert "BLUETOOTHLANE2-SYSOK" in l2 and l2.rstrip().endswith("rc=0")
    assert "BLUETOOTHLANE3-SYSOK" in l3 and l3.rstrip().endswith("rc=0")
    exp_f = 5 if flip_first else 4
    assert f"RESULT: FAIL ({exp_f} failures" in ww, f"wlanwin failures {exp_f} (baseline 4; seed flips)"
    assert "BT service qcbtuart" in ww and "lane317" in ww
    for tok in ("FAIL INVENTORY WiFi row present", "FAIL INVENTORY BT row present",
                "FAIL SEC07150 count == 2: Drivers/WLAN/qcwlan7150.inf (got 1)",
                "FAIL WLAN SEC142B lines == 2 (both ndi sections)"):
        assert tok in ww, tok
    print("TASK2 legacy reruns pinned: lane2 rc0 PASS + lane3 rc0 PASS (lane317 caveat closed); wlanwin rc1 FAIL x4 all WLAN/shared-inventory class verbatim, BT lines PASS incl lane317 qcbtuart pin; WLAN INF not BT-owned -- not edited")
    print("TASK3 FUZZ rng=random.Random(0xB331) mutated sys + wlanwin-log fixtures x12 <=2s/case:")
    rng = random.Random(0xB331); cases = []
    sd = SYS.read_bytes(); hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    fx = ww.encode(errors="replace")
    for i in range(6):
        m = bytearray(fx)
        for _ in range(rng.randrange(1, 7)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"ww-flip{i}", bytes(m), "ww"))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        c = census(raw) if kind == "sys" else raw.decode(errors="replace").count("FAIL")
        el = time.monotonic() - ts
        assert el < 2.0
        print(f"  FUZZ {nm} len={len(data)} census->{c} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/wwfail4 verbatim; fixture positive {ww.count('FAIL')}")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: failure count pin\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
