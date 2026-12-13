#!/usr/bin/env python3
"""BLUETOOTHLANE318 harness: INF Strings-case fix + BTDIR inventory pinned + fuzz (stdlib).

Live scan run once outside fuzz (logs/phase-bluetoothlane318-apscan.log): INF/BTDIR parsed once, fix applied to INF text.
Seed: --seed flips Strings-key pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane318/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane318"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
INF = BTDIR / "qcbtfmuart7150.inf"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
INF_BEFORE_SHA = "ec8ae016554eec97c3b0910da4bfcd728d23b08801894177876caf71e8fde9f1"
INF_AFTER_SHA = "60ad12ccfe7c503a97f65656690f4d3c6e6c722d2eff43be0c2ca70851b02ce0"
VERDICT = "BLUETOOTHLANE318-INFSTR-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
SDF11 = ['crnv11.bin','crnv20.bin','crnv21.bin','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv',
         'apnv10.bin','apnv11.bin','apbtfw10.tlv','apbtfw11.tlv','qcbtfmuart7150.sys']
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}"); NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(d):
    n = set(NAME_RE.findall(d.decode("latin1")))
    for m in U16_RE.finditer(d): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {x for x in n if isinstance(x, str) and "." in x}
def sdf_list(text):
    lines = text.splitlines()
    i = lines.index("[SourceDisksFiles]")
    out = []
    for l in lines[i+1:]:
        if l.startswith("["): break
        if l.strip(): out.append(l.split("=")[0].strip())
    return out

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    assert sorted(census(SYS.read_bytes())) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    assert sha(INF) == INF_AFTER_SHA and sha(INF) != INF_BEFORE_SHA
    text = INF.read_text(encoding="utf-16")
    good = "UartBTAPQ7150" if flip_first else "UartBtAPQ7150"
    bad = "UartBtAPQ7150" if flip_first else "UartBTAPQ7150"
    assert text.count(good) == 6 and text.count(bad) == 0, f"Strings key {good} (seed stage flips; baseline UartBtAPQ7150 x6 = 5 usages + 1 def)"
    print(f"TASK2 INF Strings-case FIX pinned: before318 sha={INF_BEFORE_SHA[:12]}.. after318 sha={INF_AFTER_SHA[:12]}.. Strings key UartBtAPQ7150 verbatim x6 (5 model usages L44-48 + 1 def); UartBTAPQ7150 x0; lane317 INF_AFTER pin cascaded to current sha")
    sdf = sdf_list(text)
    assert sdf == SDF11
    files = sorted(x.name for x in BTDIR.iterdir())
    assert set(SDF11) <= set(files) and sorted(set(files) - set(SDF11)) == ["qcbtfmuart7150.cat", "qcbtfmuart7150.inf"]
    assert len(files) == 13
    print(f"TASK3 BTDIR inventory x13 == SourceDisksFiles x11 {SDF11} + cat + inf exactly; staged firmware complete vs INF lists, no stray/missing files")
    print("TASK4 FUZZ rng=random.Random(0xB318) mutated sys + INF fixtures x12 <=2s/case:")
    rng = random.Random(0xB318); cases = []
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
        c = census(raw) if kind == "sys" else sdf_list(raw.decode("utf-16", errors="replace"))
        el = time.monotonic() - ts
        assert el < 2.0
        print(f"  FUZZ {nm} len={len(data)} census->{len(c)} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/sdf11 verbatim; fixture positive {sdf_list(fx.decode('utf-16'))}")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: Strings key pin\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
