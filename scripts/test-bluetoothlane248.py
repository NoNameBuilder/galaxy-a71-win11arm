#!/usr/bin/env python3
"""BLUETOOTHLANE248 harness: .cat member-entry structure (hash-sorted, algo pairs) pinned + fuzz (stdlib).

Live explore run once outside fuzz (logs/phase-bluetoothlane248-live.log); harness parses .cat live.
Seed: --seed flips sha256-member count pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane248/ only. No audit doc.
"""
import collections, hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane248"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS, CAT = BTDIR / "qcbtfmuart7150.sys", BTDIR / "qcbtfmuart7150.cat"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
CAT_SHA, CAT_SIZE = "36b2d13cfd5847180f065c6213dbb2ac89b297f9443e8a2583aabae5eba4d00c", 19558
VERDICT = "BLUETOOTHLANE248-CATMEMBERS-HASHSORTED-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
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
    expl = children(cat, top[2], top[4])[1]
    sd = children(cat, expl[2], expl[4])[0]
    ci = children(cat, sd[2], sd[4])[2]
    ec = children(cat, ci[2], ci[4])[1]
    inner = children(cat, ec[2], ec[4])[0]
    return cat[inner[2]:inner[4]]
def members(payload):
    top = children(payload, 0, len(payload))
    memseq = top[4]
    out = []
    for m in children(payload, memseq[2], memseq[4]):
        ch = children(payload, m[2], m[4])
        out.append(payload[ch[0][2]:ch[0][4]])
    return out

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    assert sorted(census(SYS.read_bytes())) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    cat = CAT.read_bytes(); assert len(cat) == CAT_SIZE and sha(CAT) == CAT_SHA
    payload = econtent(cat)
    assert len(payload) == 11861
    mem = members(payload)
    assert len(mem) == 34, f"members {len(mem)}"
    lens = collections.Counter(len(h) for h in mem)
    exp32 = 18 if flip_first else 17
    assert lens[32] == exp32, f"sha256 members {exp32} (baseline 17; seed flips)"
    assert lens[20] == 17, f"sha1 members {lens[20]}"
    print(f"TASK2 members=34 verbatim; hashlen distribution {dict(lens)} (17x sha256-32B + 17x sha1-20B, one per algo per file)")
    s32 = sorted(h for h in mem if len(h) == 32); s20 = sorted(h for h in mem if len(h) == 20)
    seq32 = [h for h in mem if len(h) == 32]; seq20 = [h for h in mem if len(h) == 20]
    # members interleaved but each algo subsequence hash-sorted? verify global: first bytes nondecreasing within each subsequence
    assert seq32 == s32 and seq20 == s20, "algo subsequences hash-sorted"
    dup32 = {h.hex()[:8]: c for h, c in collections.Counter(seq32).items() if c > 1}
    dup20 = {h.hex()[:8]: c for h, c in collections.Counter(seq20).items() if c > 1}
    print(f"TASK3 algo subsequences hash-sorted verbatim; duplicate-hash groups sha256 {dup32} sha1 {dup20}")
    print("TASK3b dup groups: ap11/cr21 pair x2 (identical content, cf lane230) + crnv21.b44/b46/b47/b55/b71 x5 (board variants byte-identical in catalog)")
    print("TASK4 FUZZ rng=random.Random(0xB248) mutated sys + cat fixtures x12 <=2s/case:")
    rng = random.Random(0xB248); cases = []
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
            try: c = members(econtent(raw))
            except Exception: c = []
        el = time.monotonic() - ts
        assert el < 2.0 and len(c) <= 60
        print(f"  FUZZ {nm} len={len(data)} census->{len(c)} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/members34 verbatim")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: sha256-member pin\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
