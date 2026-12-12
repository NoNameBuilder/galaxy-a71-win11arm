#!/usr/bin/env python3
"""BLUETOOTHLANE37 harness: max-star row @0x58ed0 + HciFltInsertEvent census + stars=10 rows + fuzz (stdlib).

Basis quoted from lane36 (scripts/test-bluetoothlane36.py): maximal A-runs>=6 lane9 basis in
qcbtfmuart7150.sys; [coex] exact-substring census x19 whole sys; star-run regex \\[coex\\](\\*+)
list19 lane30/36; middle-token regex \\[coex\\]\\*+([A-Za-z_][A-Za-z0-9_]*) (lane30 basis, None
when a space follows the star run). Methods: CS substring containment whole sys; gaps start diffs;
top3 by text length desc, ties by offset asc. Seed: --seed flips coex-count 19->20 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane37/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane37"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE37-SYSOK-COEX19-SUM194-HCIFLT2-S10X5-FUZZ12"
STARS_LANE36 = [10, 10, 5, 11, 13, 14, 9, 9, 8, 10, 8, 10, 10, 13, 13, 12, 12, 5, 12]
MAXROW = (0x58ED0, 51, "[coex]************** palSendCoexPacket return = %d ")
HCIFLT2 = [(0x586E8, 39, "[coex]*****enter fun HciFltInsertEvent "),
           (0x58730, 63, "[coex]***********enter fun HciFltInsertEvent Evt = null return ")]
S10_ROWS = [(1, 0x47410, 45, "[coex]**********CoexIoWdmIrpPreprocess Enter:"),
            (2, 0x47448, 44, "[coex]**********CoexIoWdmIrpPreprocess Exit:"),
            (10, 0x58FD0, 70, "[coex]**********ATH_PAL_IOCTL_DEVICE_START palSendCoexPacket != NULL ,"),
            (12, 0x59048, 49, "[coex]**********ATH_PAL_IOCTL_DEVICE_CHANNEL = %d"),
            (13, 0x59080, 36, "[coex]**********RestoreCoexSendData.")]
TOP3 = [(0x594A0, 78, 12), (0x593E0, 72, 12), (0x58FD0, 70, 10)]  # (offset, len, stars)
COEX19_OFFS = [0x47410, 0x47448, 0x586E8, 0x58730, 0x58E98, 0x58ED0, 0x58F08, 0x58F48, 0x58FA0,
               0x58FD0, 0x59018, 0x59048, 0x59080, 0x590A8, 0x59110, 0x593E0, 0x59430, 0x59460, 0x594A0]
SL_LO, SL_HI = 0x47400, 0x59500
STAR_RE = re.compile(r"\[coex\](\*+)")
TOK_RE = re.compile(r"\[coex\]\*+([A-Za-z_][A-Za-z0-9_]*)")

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
    # Task 1: re-derive 19 + star list + sum
    print("TASK1 re-derive [coex]x19 + star list19 (drift headline count/list) + star-sum arithmetic:")
    coex = coex_runs(sd)
    exp_n = 20 if flip_first else 19
    assert len(coex) == exp_n, f"[coex] runs x{exp_n} (baseline x19 expect; seed flips to 20; drift headline if !=19)"
    assert [s for s, _, _ in coex] == COEX19_OFFS, "coex19 offsets exact MATCH lane36 (no drift)"
    stars = [stars_of(t) for _, _, t in coex]
    assert stars == STARS_LANE36, "star list == lane36 list19 exact (no drift)"
    ssum = sum(stars)
    assert ssum == 194, "star-sum 194 exact"
    print(f"  COEX19 count={len(coex)} star-list MATCH lane36 (no drift); star-sum={ssum} (10+10+5+11+13+14+9+9+8+10+8+10+10+13+13+12+12+5+12=194 plainly)")
    # Task 2: max-star row
    print("TASK2 max-star row @0x58ed0 FULL recheck (drift headline) + token-after-stars + prev/next gaps:")
    sel = [i for i, r in enumerate(coex) if r[0] == 0x58ED0]
    assert len(sel) == 1, "max-row @0x58ed0 x1"
    mi = sel[0]
    s, ln, t = coex[mi]
    assert (s, ln, t) == MAXROW and stars[mi] == 14 == max(stars), "max-row offset/len/stars14 exact (no drift)"
    tok = token_of(t)
    assert tok is None, "token-after-stars None (space after star run) exact"
    pgap, ngap = s - coex[mi - 1][0], coex[mi + 1][0] - s
    assert (pgap, ngap) == (56, 56), "prev/next [coex] gaps 56/56 exact"
    print(f"  MAXROW @{hex(s)} len={ln} stars={stars[mi]} token={tok!r} {t!r}")
    print(f"  MAXROW prev-coex @{hex(coex[mi-1][0])} gap-in={pgap}B (0x58ed0-0x58e98); next-coex @{hex(coex[mi+1][0])} gap-out={ngap}B (0x58f08-0x58ed0)")
    # Task 3: HciFlt census
    print("TASK3 HciFltInsertEvent CS census whole sys (expect1 candidate plainly) + HciFlt CS count + pos3 membership:")
    hf = find(sd, "HciFltInsertEvent")
    assert hf == HCIFLT2, "HciFltInsertEvent x2 exact (DRIFT vs expect1 candidate: second enter-row @0x58730 also contains)"
    short = find(sd, "HciFlt")
    assert short == HCIFLT2, "HciFlt CS x2 exact (same rows)"
    pos3_in = [(s, ln, t) for s, ln, t in hf if s == 0x586E8]
    assert len(pos3_in) == 1, "pos3-row membership YES plainly"
    for s, ln, t in hf:
        print(f"  HCIFLT @{hex(s)} len={ln} {t!r}")
    print(f"  HCIFLT count={len(hf)}; HciFlt-CS count={len(short)}; pos3-row(@0x586e8) membership YES plainly")
    # Task 4: stars=10 rows
    print("TASK4 stars=10 rows: count actual (expect5 candidate) + offsets/positions + ALL texts (<=120c ea):")
    s10 = [(i + 1, s, ln, t) for i, (s, ln, t) in enumerate(coex) if stars[i] == 10]
    assert s10 == S10_ROWS, "stars10 rows x5 table exact (positions 1,2,10,12,13)"
    for pos, s, ln, t in s10:
        print(f"  S10 pos={pos}/19 @{hex(s)} len={ln} {t!r}")
    print(f"  S10 count={len(s10)} positions {[p for p, _, _, _ in s10]} offsets {[hex(s) for _, s, _, _ in s10]}")
    print(f"  S10 first @{hex(s10[0][1])} {s10[0][3]!r} (<=100c); fourth @{hex(s10[3][1])} {s10[3][3]!r} (<=100c)")
    # Task 5: top3 len-vs-stars
    print("TASK5 top3 by text-len (desc, tie offset-asc): offset/len/stars + longest recheck (numbers only):")
    order = sorted(range(len(coex)), key=lambda i: (-coex[i][1], coex[i][0]))[:3]
    top3 = [(coex[i][0], coex[i][1], stars[i]) for i in order]
    assert top3 == TOP3, "top3 (offset,len,stars) exact"
    for (s, ln, st_), i in zip(top3, order):
        print(f"  TOP @{hex(s)} len={ln} stars={st_} {coex[i][2]!r}")
    print(f"  TOP3={[(hex(s), ln, st_) for s, ln, st_ in top3]}; longest @0x594a0 len78 recheck YES, its stars=12 plainly (max-star row len51 excluded from rank statement per task)")
    # Task 6: fuzz
    print("TASK6 FUZZ rng=random.Random(0xB41) mutated big-slice copies x12 (6 trunc + 6 flip in [coex] bytes) -> extractor, bounded <=25:")
    buf = sd[SL_LO:SL_HI]
    base = len(coex_runs(buf))
    assert base == 19, f"slice baseline [coex] x19 verbatim {base}"
    rng = random.Random(0xB41); cases = []
    hot = [o - SL_LO for o in COEX19_OFFS]
    for i in range(6):
        cut = rng.randrange(200, len(buf))
        cases.append((f"slice-trunc{i}@{cut}", buf[:cut]))
    for i in range(6):
        m = bytearray(buf)
        for _ in range(rng.randrange(1, 5)):
            pos = max(0, min(len(m) - 1, rng.choice(hot) + rng.randrange(0, 40)))
            m[pos] ^= rng.randrange(1, 256)
        cases.append((f"slice-flip{i}incoex", bytes(m)))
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
    print(f"live OK: {VERDICT}; sum194, HciFlt2 drift, S10 first/fourth quoted")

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
