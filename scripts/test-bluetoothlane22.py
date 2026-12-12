#!/usr/bin/env python3
"""BLUETOOTHLANE22 harness: OID5 full table + PROFILE prefix compare + link-handle run + fuzz (stdlib).

Basis quoted from lane21 (scripts/test-bluetoothlane21.py): maximal A-runs>=6 in qcbtfmuart7150.sys;
OID_ATH_COEX exact-case runs x5 offset-sorted; dump! oid x5, link-handle @0x58c70 placeholders
(%x,%d,%d,%d); window [0x58b00,0x59000) start-in. Methods: suffix = after 'OID_ATH_COEX_';
common-prefix length = first index where texts differ capped at min(len) (== len(shorter) iff
shorter is prefix of longer); gaps = consecutive start-offset diffs.
Seed: --seed flips OID-count expectation 5->6 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane22/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane22"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE22-SYSOK-OID5-PROFPREFIX-LINK4PH-FUZZ12"
OID5 = [
    (0x58AE0, 49, "IsSaveRestoreCoexData: info! OID_ATH_COEX_INQUIRY"),
    (0x58B18, 59, "IsSaveRestoreCoexData: info! OID_ATH_COEX_CONNECT_PROCEDURE"),
    (0x58B58, 49, "IsSaveRestoreCoexData: info! OID_ATH_COEX_PROFILE"),
    (0x58B90, 54, "IsSaveRestoreCoexData: info! OID_ATH_COEX_SCO_PKT_INFO"),
    (0x58BC8, 54, "IsSaveRestoreCoexData: info! OID_ATH_COEX_PROFILE_INFO")]
OID_GAPS = [56, 64, 56, 56]
LINK = (0x58C70, 71, "dump! oid =(0x%x) link handle = (%d) _profileType = (%d) _action = (%d)")
LINK_PH = ["%x", "%d", "%d", "%d"]
LINK_PREV = (0x58C40, "dump! oid =(0x%x) connectAction = (%d)")
LINK_NEXT = (0x58CC0, "dump! oid =(0x%x) SCO/ESCO handle = (%d)")
DUMP5_OFFS = [0x58C18, 0x58C40, 0x58C70, 0x58CC0, 0x58CF0]
DUMP_GAPS = [40, 48, 80, 48]
LO, HI = 0x58B00, 0x59000
SL_LO, SL_HI = 0x58AE0, 0x58D00
PH_RE = re.compile(r"%[0-9a-z%]*")

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def aruns(data):
    return [(m.start(), m.end(), m.group().decode()) for m in re.finditer(rb"[\x20-\x7e]{6,}", data)]
def counts(data):
    rs = [t for _, _, t in aruns(data)]
    return (sum(1 for t in rs if "OID_ATH_COEX" in t), sum(1 for t in rs if "dump! oid" in t))
def common_prefix(a, b):
    n = 0
    for x, y in zip(a, b):
        if x != y: break
        n += 1
    return n

def check_live(flip_first=False):
    sp = BTDIR / "qcbtfmuart7150.sys"
    assert sp.stat().st_size == SYS_SIZE and sha(sp) == SYS_SHA, "sys sha/size MATCH"
    print(f"TASK1 sys sha256={SYS_SHA} size={SYS_SIZE} MATCH")
    sd = sp.read_bytes(); ar = aruns(sd)
    # Task 1: OID5 full table + gaps
    print("TASK1 OID5 full table: ALL 5 rows offset/len/full-text verbatim; suffixes by offset; 4 consecutive gaps:")
    oid = [(s, e - s, t) for s, e, t in ar if "OID_ATH_COEX" in t]
    exp_n = 6 if flip_first else 5
    assert len(oid) == exp_n, f"OID runs x{exp_n} (baseline x5; seed flips to 6)"
    assert oid == OID5, "OID5 table exact"
    gaps = [oid[i + 1][0] - oid[i][0] for i in range(4)]
    assert gaps == OID_GAPS, "OID consecutive gaps exact"
    for s, ln, t in oid:
        print(f"  OID @{hex(s)} len={ln} suffix={t.partition('OID_ATH_COEX_')[2]!r} {t!r}")
    print(f"  OID suffix-order-by-offset={[t.partition('OID_ATH_COEX_')[2] for _, _, t in oid]}")
    print(f"  OID gaps start-diffs={gaps}")
    # Task 2: PROFILE vs PROFILE_INFO
    print("TASK2 PROFILE vs PROFILE_INFO: both texts verbatim; len-diff arithmetic; prefix test exact:")
    prof = [r for r in oid if r[2].endswith("PROFILE")][0]
    profi = [r for r in oid if r[2].endswith("PROFILE_INFO")][0]
    assert (prof[0], profi[0]) == (0x58B58, 0x58BC8), "PROFILE offsets exact"
    cp = common_prefix(prof[2], profi[2])
    assert profi[2].startswith(prof[2]) and cp == len(prof[2]) == 49, "PROFILE text IS prefix of PROFILE_INFO text (CP49) exact"
    assert profi[1] - prof[1] == 5, "len diff 54-49=5 exact"
    print(f"  PROF @{hex(prof[0])} len={prof[1]} {prof[2]!r}")
    print(f"  PROFI @{hex(profi[0])} len={profi[1]} {profi[2]!r}")
    print(f"  PROFCMP len-diff=54-49=5B; PROFILE-is-prefix-of-PROFILE_INFO=YES; common-prefix-length={cp}")
    # Task 3: link-handle run
    print("TASK3 link-handle dump run @0x58c70: maximal re-extract + placeholders + A-order neighbors (<=80c):")
    sel = [i for i, r in enumerate(ar) if r[0] == 0x58C70]
    assert len(sel) == 1, "link-handle start @0x58c70 x1 (drift headline if !=0x58c70)"
    s, e, t = ar[sel[0]]
    assert (s, e - s, t) == LINK, "link-handle text/len exact (no drift)"
    ph = PH_RE.findall(t)
    assert ph == LINK_PH, "link placeholders (%x,%d,%d,%d) exact (no drift)"
    prev_r, next_r = ar[sel[0] - 1], ar[sel[0] + 1]
    assert (prev_r[0], prev_r[2]) == LINK_PREV and (next_r[0], next_r[2]) == LINK_NEXT, "link neighbors exact (connectAction prev)"
    print(f"  LINK @{hex(s)} len={e-s} placeholders={ph} {t!r}")
    print(f"  NB prev-A @{hex(prev_r[0])} {prev_r[2][:80]!r} (<=80c; connectAction candidate CONFIRMED)")
    print(f"  NB next-A @{hex(next_r[0])} {next_r[2][:80]!r} (<=80c)")
    # Task 4: dump5 gaps + geography
    print("TASK4 dump5 offsets sorted: 4 start-gaps; inside window[0x58b00,0x59000) count vs outside:")
    dump = [(s, e - s, t) for s, e, t in ar if "dump! oid" in t]
    assert [s for s, _, _ in dump] == DUMP5_OFFS, "dump5 offsets exact"
    dgaps = [dump[i + 1][0] - dump[i][0] for i in range(4)]
    assert dgaps == DUMP_GAPS, "dump5 gaps exact"
    n_in = sum(1 for s, _, _ in dump if LO <= s < HI)
    assert (n_in, len(dump) - n_in) == (5, 0), "dump5 geography in5/out0 exact"
    print(f"  DUMP5 gaps start-diffs={dgaps}; in-window x{n_in} outside x{len(dump)-n_in}")
    # Task 5: fuzz
    print("TASK5 FUZZ rng=random.Random(0xB32) mutated slice copies x12 (6 trunc + 6 flip in 0x58ae0-0x58d00 bytes) -> extractor, bounded <=10:")
    buf = sd[SL_LO:SL_HI]
    base = counts(buf)
    assert base == (5, 5), f"slice baseline (OID,dump) verbatim {base}"
    rng = random.Random(0xB32); cases = []
    hot = [o - SL_LO for o, _, _ in OID5] + [o - SL_LO for o in DUMP5_OFFS]
    for i in range(6):
        cut = rng.randrange(200, len(buf))
        cases.append((f"slice-trunc{i}@{cut}", buf[:cut]))
    for i in range(6):
        m = bytearray(buf)
        for _ in range(rng.randrange(1, 5)):
            pos = max(0, min(len(m) - 1, rng.choice(hot) + rng.randrange(0, 40)))
            m[pos] ^= rng.randrange(1, 256)
        cases.append((f"slice-flip{i}inoid", bytes(m)))
    assert len(cases) == 12
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.bin"; cp.write_bytes(data); ts = time.monotonic()
        c = counts(cp.read_bytes()); el = time.monotonic() - ts
        assert el < 2.0 and all(v <= 10 for v in c), f"fuzz {nm} bounded {c}<=10"
        print(f"  FUZZ {nm} len={len(data)} (OID,dump)->{c} (base(5,5)) ({el:.4f}s)")
    tot = time.monotonic() - t0
    assert tot < 45, "fuzz total <45s"
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline reproduces OID5 count x5 verbatim")
    shutil.rmtree(TMP, ignore_errors=True)
    assert not TMP.exists(), "scratch absent after fuzz"
    print(f"live OK: {VERDICT}; OID gaps56/64/56/56, PROFILE prefix YES CP49")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed.txt").write_text("mutated: OID-count expectation 5->6\n")
            check_live(flip_first=True)  # must FAIL at Task1 OID assert
            print("FAIL unexpected: seed passed"); return 1
        check_live()
        assert not TMP.exists(), "scratch absent pre-PASS"
        print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
