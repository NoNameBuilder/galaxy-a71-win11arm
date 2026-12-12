#!/usr/bin/env python3
"""BLUETOOTHLANE48 harness: return-not-false rows @0x58730/@0x58ed0 FULL + return-row gaps x6 + 'return = %d' census + fuzz (stdlib).

Basis quoted from lane47 (scripts/test-bluetoothlane47.py): maximal A-runs>=6 lane9 basis in
qcbtfmuart7150.sys; [coex] exact-substring census x19 whole sys; leading-star regex \\[coex\\](\\*+)
(lane36 basis); middle-token regex \\[coex\\]\\*+([A-Za-z_][A-Za-z0-9_]*) (lane30 basis, None when
a space follows the star run); placeholders regex %[0-9a-zA-Z%]* wide (lane23 basis).
Methods: CS substring containment whole sys; gaps = consecutive start diffs.
Seed: --seed flips coex-count 19->20 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane48/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane48"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE48-SYSOK-COEX19-RETNOTRF2-GAP1952-FUZZ12"
STARS_LANE47 = [10, 10, 5, 11, 13, 14, 9, 9, 8, 10, 8, 10, 10, 13, 13, 12, 12, 5, 12]
ROW58730 = (0x58730, 63, 11, "[coex]***********enter fun HciFltInsertEvent Evt = null return ")
ROW58ED0 = (0x58ED0, 51, 14, "[coex]************** palSendCoexPacket return = %d ")
RET_OFFS = [0x58730, 0x58ED0, 0x59110, 0x593E0, 0x59460, 0x594A0]
RET_GAPS = [1952, 576, 720, 128, 64]
COEX19_OFFS = [0x47410, 0x47448, 0x586E8, 0x58730, 0x58E98, 0x58ED0, 0x58F08, 0x58F48, 0x58FA0,
               0x58FD0, 0x59018, 0x59048, 0x59080, 0x590A8, 0x59110, 0x593E0, 0x59430, 0x59460, 0x594A0]
SL_LO, SL_HI = 0x47400, 0x59500
STAR_RE = re.compile(r"\[coex\](\*+)")
TOK_RE = re.compile(r"\[coex\]\*+([A-Za-z_][A-Za-z0-9_]*)")
PH_RE = re.compile(r"%[0-9a-zA-Z%]*")

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def aruns(data):
    return [(m.start(), m.end(), m.group().decode()) for m in re.finditer(rb"[\x20-\x7e]{6,}", data)]
def coex_runs(data):
    return [(s, e - s, t) for s, e, t in aruns(data) if "[coex]" in t]
def find(data, sub):
    return [(s, e - s, t) for s, e, t in aruns(data) if sub in t]
def stars_of(t):
    m = STAR_RE.search(t)
    return len(m.group(1)) if m else -1
def token_of(t):
    m = TOK_RE.search(t)
    return m.group(1) if m else None

def check_live(flip_first=False):
    sp = BTDIR / "qcbtfmuart7150.sys"
    assert sp.stat().st_size == SYS_SIZE and sha(sp) == SYS_SHA, "sys sha/size MATCH"
    print(f"TASK1 sys sha256={SYS_SHA} size={SYS_SIZE} MATCH")
    sd = sp.read_bytes(); ar = aruns(sd)
    # Task 1: re-derive 19
    print("TASK1 re-derive [coex]x19 whole sys (drift headline count):")
    coex = coex_runs(sd)
    exp_n = 20 if flip_first else 19
    assert len(coex) == exp_n, f"[coex] runs x{exp_n} (baseline x19 expect; seed flips to 20; drift headline if !=19)"
    assert [s for s, _, _ in coex] == COEX19_OFFS, "coex19 offsets exact MATCH lane47 (no drift)"
    stars = [stars_of(t) for _, _, t in coex]
    assert stars == STARS_LANE47 and sum(stars) == 194, "star list/sum MATCH lane47 (no drift)"
    print(f"  COEX19 count={len(coex)} offsets+star-list MATCH lane47 (no drift); star-sum=194")
    # Task 2: row@0x58730
    print(r"TASK2 row@0x58730 FULL recheck vs lane41 (agree plainly) + len/stars (11 candidate) + '%'/placeholders:")
    sel = [i for i, r in enumerate(coex) if r[0] == 0x58730]
    assert len(sel) == 1, "row@0x58730 x1 (drift headline)"
    i = sel[0]; s, ln, t = coex[i]
    assert (s, ln, stars[i], t) == ROW58730, "row@0x58730 offset/len63/stars11/text AGREE lane41 plainly (no drift)"
    ph = PH_RE.findall(t)
    assert t.count("%") == 0 and ph == [], "'%' count x0, placeholders [] exact"
    print(f"  ROW58730 @{hex(s)} len={ln} stars={stars[i]} pct-count={t.count('%')} placeholders={ph} {t!r} (<=80c) AGREE plainly")
    # Task 3: row@0x58ed0
    print(r"TASK3 row@0x58ed0 FULL recheck vs lane38 (agree plainly) + len/stars14 + '%d' count + token (space/None candidate):")
    sel2 = [i for i, r in enumerate(coex) if r[0] == 0x58ED0]
    assert len(sel2) == 1, "row@0x58ed0 x1 (drift headline)"
    j = sel2[0]; s2, ln2, t2 = coex[j]
    assert (s2, ln2, stars[j], t2) == ROW58ED0, "row@0x58ed0 offset/len51/stars14/text AGREE lane38 plainly (no drift)"
    assert t2.count("%d") == 1, "'%d' count x1 exact"
    assert token_of(t2) is None, "token-after-stars None (space after star run) exact (candidate CONFIRMED)"
    print(f"  ROW58ED0 @{hex(s2)} len={ln2} stars={stars[j]} pctd-count={t2.count('%d')} token={token_of(t2)!r} {t2!r} (<=80c) AGREE plainly")
    # Task 4: return-row gaps
    print("TASK4 return-row gaps: 5 consecutive diffs among 6 return-row offsets re-derived (lane47 list) + largest pair:")
    ret = [s for s, _, t in coex if "return" in t]
    assert ret == RET_OFFS, "return-row offsets x6 exact MATCH lane47"
    gaps = [ret[i + 1] - ret[i] for i in range(5)]
    assert gaps == RET_GAPS, "return gaps [1952,576,720,128,64] exact"
    mi = gaps.index(max(gaps))
    assert max(gaps) == 1952 and (ret[mi], ret[mi + 1]) == (0x58730, 0x58ED0), "largest return-gap pair exact"
    print(f"  RETGAPS offsets {[hex(x) for x in ret]} diffs={gaps}; largest={max(gaps)}B between {hex(ret[mi])} -> {hex(ret[mi+1])} plainly")
    # Task 5: return = %d census
    print("TASK5 'return = %d' CS census whole sys (expect1 candidate plainly): count + @0x58ed0 membership:")
    rc = find(sd, "return = %d")
    assert [s for s, _, _ in rc] == [0x58ED0] and len(rc) == 1, "'return = %d' x1 exact (expect1 CONFIRMED)"
    memb = any(s == 0x58ED0 for s, _, _ in rc)
    assert memb, "@0x58ed0 membership YES plainly"
    for s, ln, t in rc:
        print(f"  REQD @{hex(s)} len={ln} {t!r}")
    print(f"  REQD count={len(rc)}; @0x58ed0 membership=YES plainly")
    # Task 6: fuzz
    print("TASK6 FUZZ rng=random.Random(0xB52) mutated big-slice copies x12 (6 trunc + 6 flip, hot rows incl 0x586e0-0x58780 + 0x58e80-0x58f20) -> extractor, bounded <=25:")
    buf = sd[SL_LO:SL_HI]
    base = len(coex_runs(buf))
    assert base == 19, f"slice baseline [coex] x19 verbatim {base}"
    rng = random.Random(0xB52); cases = []
    hot = [o - SL_LO for o in COEX19_OFFS if (0x586E0 <= o < 0x58780) or (0x58E80 <= o < 0x58F20)]
    assert len(hot) == 5, "fuzz hot rows in named regions x5 exact"
    for i in range(6):
        cut = rng.randrange(200, len(buf))
        cases.append((f"slice-trunc{i}@{cut}", buf[:cut]))
    for i in range(6):
        m = bytearray(buf)
        for _ in range(rng.randrange(1, 5)):
            pos = max(0, min(len(m) - 1, rng.choice(hot) + rng.randrange(0, 40)))
            m[pos] ^= rng.randrange(1, 256)
        cases.append((f"slice-flip{i}inhot", bytes(m)))
    assert len(cases) == 12
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.bin"; cp.write_bytes(data); ts = time.monotonic()
        c = len(coex_runs(cp.read_bytes())); el = time.monotonic() - ts
        assert el < 2.0 and 0 <= c <= 25, f"fuzz {nm} bounded coex={c}<=25"
        print(f"  FUZZ {nm} len={len(data)} coex->{c} (base19) ({el:.4f}s)")
    tot = time.monotonic() - t0
    assert tot < 45, "fuzz total <45s"
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline reproduces coex19 x19 verbatim")
    shutil.rmtree(TMP, ignore_errors=True)
    assert not TMP.exists(), "scratch absent after fuzz"
    print(f"live OK: {VERDICT}; 58730 agree pct0, 58ed0 stars14 tokenNone, retgap1952")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed.txt").write_text("mutated: coex-count expectation 19->20\n")
            check_live(flip_first=True)  # must FAIL at Task1 coex assert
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
