#!/usr/bin/env python3
"""BLUETOOTHLANE330 harness: .cat regen input spec for 7150 pinned (text only) + fuzz (stdlib).

Live scan run once outside fuzz (logs/phase-bluetoothlane330-apscan.log): cat utf16 strings enumerated once.
Seed: --seed flips member-count pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane330/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane330"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"; CAT = BTDIR / "qcbtfmuart7150.cat"; INF = BTDIR / "qcbtfmuart7150.inf"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
INF_SHA_NOW = "60ad12ccfe7c503a97f65656690f4d3c6e6c722d2eff43be0c2ca70851b02ce0"
VERDICT = "BLUETOOTHLANE330-CATSPEC-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
MEMBERS17 = ['apbtfw10.tlv','apbtfw11.tlv','apnv10.bin','apnv11.bin','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv',
             'crnv11.bin','crnv20.bin','crnv21.b44','crnv21.b46','crnv21.b47','crnv21.b55','crnv21.b71','crnv21.bin',
             'qcbtfmuart8150.inf','qcbtfmuart8150.sys']
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}"); NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(d):
    n = set(NAME_RE.findall(d.decode("latin1")))
    for m in U16_RE.finditer(d): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {x for x in n if isinstance(x, str) and "." in x}
def cat_strings(cat):
    return [r.decode("utf-16le") for r in re.findall(rb"(?:[\x20-\x7e]\x00){5,}", cat)]

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    assert sorted(census(SYS.read_bytes())) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    strs = cat_strings(CAT.read_bytes())
    exp_n = 18 if flip_first else 17
    members = sorted({s for s in strs if re.fullmatch(r"[A-Za-z0-9_.]+\.(?:bin|tlv|inf|sys|b\d+)", s)})
    assert len(members) == exp_n and members == sorted(MEMBERS17), f"cat members x{exp_n} (baseline 17 verbatim; seed flips)"
    hwids = [s for s in strs if s.startswith("acpi\\ven_qcom&dev_0571")]
    assert len(hwids) == 35 and strs.count("2:6.3,2:10.0") == 34 and strs.count("_v63_ARM,_v100_ARM64_RS3") == 1
    assert sha(INF) == INF_SHA_NOW
    print("TASK2 regen spec pinned: cat members x17 verbatim (incl qcbtfmuart8150.inf/.sys + crnv21.b44/b46/b47/b55/b71 unstaged); HWIDs x35 DEV_0571/*8150; OSAttr x34 '2:6.3,2:10.0'; CDF x1 '_v63_ARM,_v100_ARM64_RS3'. 7150 regen: swap inf/sys members+hashes (inf 60ad12cc.., sys cf02bd6e..), rehash .1-series fw (x0 lane247), vendor decides b44-b71 members, DEV_1471 HWIDs from INF x5 models, keep OSAttr/CDF")
    print("TASK3 FUZZ rng=random.Random(0xB330) mutated sys + cat fixtures x12 <=2s/case:")
    rng = random.Random(0xB330); cases = []
    sd = SYS.read_bytes(); hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    fx = CAT.read_bytes()[:8192]
    for i in range(6):
        m = bytearray(fx)
        for _ in range(rng.randrange(1, 7)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"cat-flip{i}", bytes(m), "cat"))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        c = census(raw) if kind == "sys" else len(cat_strings(raw))
        el = time.monotonic() - ts
        assert el < 2.0
        print(f"  FUZZ {nm} len={len(data)} census->{c} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/members17 verbatim; fixture positive {len(cat_strings(fx))}")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: member count pin\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
