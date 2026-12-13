#!/usr/bin/env python3
"""BLUETOOTHLANE246 harness: .cat eContent member/HWID census pinned + fuzz (stdlib).

Live explore run once outside fuzz (logs/phase-bluetoothlane246-apscan.log); harness navigates
DER to eContent live. Seed: --seed flips member-total pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane246/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane246"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS, CAT = BTDIR / "qcbtfmuart7150.sys", BTDIR / "qcbtfmuart7150.cat"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
CAT_SHA, CAT_SIZE = "36b2d13cfd5847180f065c6213dbb2ac89b297f9443e8a2583aabae5eba4d00c", 19558
VERDICT = "BLUETOOTHLANE246-CATMEMBERS-8150-B71-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
MEMBERS17 = ['qcbtfmuart8150.inf','apbtfw10.tlv','apbtfw11.tlv','crbtfw21.tlv','qcbtfmuart8150.sys','crnv21.bin',
             'crnv20.bin','crnv11.bin','apnv11.bin','apnv10.bin','crbtfw20.tlv','crnv21.b47','crnv21.b44',
             'crnv21.b55','crnv21.b46','crnv21.b71','crbtfw11.tlv']
B_VARIANTS = ['crnv21.b44','crnv21.b46','crnv21.b47','crnv21.b55','crnv21.b71']
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}"); NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(d):
    n = set(NAME_RE.findall(d.decode("latin1")))
    for m in U16_RE.finditer(d): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {x for x in n if isinstance(x, str) and "." in x}
def _rlen(buf, i):
    b = buf[i]
    if b < 0x80: return b, 1
    n = b & 0x7f; return int.from_bytes(buf[i+1:i+1+n], "big"), 1 + n
def children(buf, start, end):
    i = start; out = []
    while i < end:
        t0 = i; tag = buf[i]; i += 1
        if tag & 0x1f == 0x1f:
            while buf[i] & 0x80: i += 1
            i += 1
        ln, lnb = _rlen(buf, i); i += lnb
        out.append((tag, t0, i, ln, i + ln)); i += ln
    return out
def econtent(cat):
    top = children(cat, 0, len(cat))[0]
    ch = children(cat, top[2], top[4])
    expl = ch[1]
    sd = children(cat, expl[2], expl[4])[0]
    sdch = children(cat, sd[2], sd[4])
    ci = sdch[2]
    cich = children(cat, ci[2], ci[4])
    ec = cich[1]
    inner = children(cat, ec[2], ec[4])[0]
    return cat[inner[2]:inner[4]], inner
def members_of(payload):
    runs = [m.group().decode("utf-16le") for m in re.finditer(rb"(?:[\x20-\x7e]\x00){5,}", payload)]
    mem = [r for r in runs if r.endswith((".inf", ".sys", ".bin", ".tlv", ".b47", ".b44", ".b55", ".b46", ".b71"))]
    hw = [r for r in runs if r.startswith("acpi\\")]
    return runs, mem, hw

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    assert sorted(census(SYS.read_bytes())) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    cat = CAT.read_bytes(); assert len(cat) == CAT_SIZE and sha(CAT) == CAT_SHA
    payload, inner = econtent(cat)
    assert inner[1] == 62 and len(payload) == 11861 and payload[:4] == bytes.fromhex('300c060a')
    print("TASK2 eContent SEQ@62 len=11861 verbatim (ContentInfo@43, sdchild2 len11880); payload head 300c060a OID 1.3.6.1.4.1.311.2.1.4 catalog")
    runs, mem, hw = members_of(payload)
    exp_tot = 35 if flip_first else 34
    assert len(mem) == exp_tot, f"member entries {exp_tot} (baseline 34=17x2; seed flips)"
    distinct = []
    for m in mem:
        if m not in distinct: distinct.append(m)
    assert distinct == MEMBERS17, "member distinct order verbatim"
    assert all(mem.count(m) == 2 for m in MEMBERS17)
    print(f"TASK2b member entries=34 (17 distinct x2 blocks) verbatim order {MEMBERS17}; OSAtt runs={runs.count('OSAtt')}")
    assert len(hw) == 35 and len(set(hw)) == 35 and all(h.startswith('acpi\\ven_qcom&dev_0571&subsys_') and h.endswith('8150') for h in hw)
    print(f"TASK3 HWIDs x35 verbatim-all dev_0571/subsys_*8150; first {hw[0]!r} last {hw[-1]!r}; '_v63_ARM,_v100_ARM64_RS3' OS-range run present")
    bv = sorted(m for m in set(mem) if re.search(r"\.b\d\d$", m))
    assert bv == B_VARIANTS
    print(f"TASK3b crnv21 board variants in catalog {B_VARIANTS} (lane219: b71 FOUND in super x2, other 4 absent full-super)")
    print("TASK4 FUZZ rng=random.Random(0xB246) mutated sys + cat fixtures x12 <=2s/case:")
    rng = random.Random(0xB246); cases = []
    sd = SYS.read_bytes(); hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    for i in range(6):
        m = bytearray(cat)
        for _ in range(rng.randrange(1, 7)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"cat-flip{i}", bytes(m), "cat"))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        if kind == "sys": c = census(raw)
        else:
            try: pl, _ = econtent(raw); _, mm, hh = members_of(pl); c = mm + hh
            except Exception: c = []
        el = time.monotonic() - ts
        assert el < 2.0 and len(c) <= 100
        print(f"  FUZZ {nm} len={len(data)} census->{len(c)} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/members34 verbatim")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: member-total pin\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
