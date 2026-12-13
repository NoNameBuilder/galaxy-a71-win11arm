#!/usr/bin/env python3
"""BLUETOOTHLANE329 harness: btqca firmware name-mapping spec pinned (text only) + fuzz (stdlib).

Live scan run once outside fuzz (logs/phase-bluetoothlane329-apscan.log): lane316 log names + staged dir parsed once.
Seed: --seed flips upstream-name-count pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane329/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane329"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
LOG316 = ROOT / "logs" / "phase-bluetoothlane316-apscan.log"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE329-FWNAMEMAP-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
UP6 = ['image/btfw32.tlv', 'image/btnv32.bin', 'image/gnbtfw20.tlv', 'image/gnnv20.bin',
       'image/htbtfw20.tlv', 'image/htnv20.bin']
MAP = [("image/btfw32.tlv", "crbtfw32.tlv", False), ("image/btnv32.bin", "crnv32.bin", False),
       ("image/htbtfw20.tlv", "crbtfw20.tlv", True), ("image/htnv20.bin", "crnv20.bin", True),
       ("image/gnbtfw20.tlv", "crbtfw20.tlv", True), ("image/gnnv20.bin", "crnv20.bin", True),
       ("(none in btqca)", "crbtfw21.tlv", True), ("(none in btqca)", "crnv21.bin", True)]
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
    names = sorted(set(re.findall(r'"(image/[A-Za-z0-9_.]+)"', LOG316.read_text(errors="replace"))))
    exp_n = 7 if flip_first else 6
    assert len(names) == exp_n and names == UP6, f"upstream image/ names x{exp_n} (baseline 6 verbatim; seed flips)"
    staged = {x.name for x in BTDIR.iterdir()}
    assert len(staged) == 13
    for up, slot, present in MAP:
        assert slot in DEMANDED, slot
        assert (slot in staged) == present, f"{up}->{slot} present={present} (spec pin)"
    print("TASK2 mapping spec pinned (text only, no files invented): ROME_VER_3_2 btfw32.tlv->crbtfw32.tlv ABSENT, btnv32.bin->crnv32.bin ABSENT; HST_VER_2_0 ht*->crbtfw20/crnv20 PRESENT; GNA_VER_2_0 gn*->crbtfw20/crnv20 PRESENT (2.0 slot shared); CHEROKEE/A71 upstream x0 ->crbtfw21/crnv21 PRESENT (==apbtfw11 lane218). Layout: image/ prefix flattened into BTFMUART staging (x13), INF SDFx11 -> %13% System32 Drivers; sys opens demanded-slot names")
    print("TASK3 FUZZ rng=random.Random(0xB329) mutated sys + spec fixtures x12 <=2s/case:")
    rng = random.Random(0xB329); cases = []
    sd = SYS.read_bytes(); hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    fx = ("\\n".join(f"{u}->{s}" for u, s, _ in MAP) + "\\n").encode()
    for i in range(6):
        m = bytearray(fx)
        for _ in range(rng.randrange(1, 7)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"spec-flip{i}", bytes(m), "spec"))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        c = census(raw) if kind == "sys" else len(re.findall(rb"image/", raw))
        el = time.monotonic() - ts
        assert el < 2.0
        print(f"  FUZZ {nm} len={len(data)} census->{c} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/image6 verbatim; fixture positive {len(re.findall(rb'image/', fx))}")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: name count pin\\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
