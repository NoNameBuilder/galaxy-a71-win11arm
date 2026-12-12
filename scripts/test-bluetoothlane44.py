#!/usr/bin/env python3
"""BLUETOOTHLANE44 harness: Restore pair-gap segments x5 + trailing-stars census x19 + row after Restore2 + fuzz (stdlib).

Basis quoted from lane43 (scripts/test-bluetoothlane43.py): maximal A-runs>=6 lane9 basis in
qcbtfmuart7150.sys; [coex] exact-substring census x19 whole sys; leading-star regex \\[coex\\](\\*+)
(lane36 basis); trailing stars = \\*+ suffix run at text end, 0 if last char != '*' (lane43 basis).
Methods: segments/gaps = consecutive start-offset diffs from the x19 table.
Seed: --seed flips coex-count 19->20 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane44/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane44"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE44-SYSOK-COEX19-SEG88-TRAIL1MAX8-FUZZ12"
STARS_LANE43 = [10, 10, 5, 11, 13, 14, 9, 9, 8, 10, 8, 10, 10, 13, 13, 12, 12, 5, 12]
SEQ6 = [0x58F48, 0x58FA0, 0x58FD0, 0x59018, 0x59048, 0x59080]
SEG5 = [88, 48, 72, 48, 56]
TRAILS19 = [0, 0, 0, 0, 0, 0, 0, 8, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
NEXT_ROW = (0x590A8, 53, 40, "[coex]*************enter fun HandleBluetoothHciEvent ")
INTERV_LENS = [(0x58FA0, 42), (0x58FD0, 70), (0x59018, 41), (0x59048, 49)]
COEX19_OFFS = [0x47410, 0x47448, 0x586E8, 0x58730, 0x58E98, 0x58ED0, 0x58F08, 0x58F48, 0x58FA0,
               0x58FD0, 0x59018, 0x59048, 0x59080, 0x590A8, 0x59110, 0x593E0, 0x59430, 0x59460, 0x594A0]
SL_LO, SL_HI = 0x47400, 0x59500
STAR_RE = re.compile(r"\[coex\](\*+)")
TRAIL_RE = re.compile(r"(\*+)$")
TOK_RE = re.compile(r"\[coex\]\*+([A-Za-z_][A-Za-z0-9_]*)")

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def aruns(data):
    return [(m.start(), m.end(), m.group().decode()) for m in re.finditer(rb"[\x20-\x7e]{6,}", data)]
def coex_runs(data):
    return [(s, e - s, t) for s, e, t in aruns(data) if "[coex]" in t]
def lead_stars(t):
    m = STAR_RE.search(t)
    return len(m.group(1)) if m else -1
def trail_stars(t):
    m = TRAIL_RE.search(t)
    return len(m.group(1)) if m else 0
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
    assert [s for s, _, _ in coex] == COEX19_OFFS, "coex19 offsets exact MATCH lane43 (no drift)"
    stars = [lead_stars(t) for _, _, t in coex]
    assert stars == STARS_LANE43 and sum(stars) == 194, "star list/sum MATCH lane43 (no drift)"
    print(f"  COEX19 count={len(coex)} offsets+star-list MATCH lane43 (no drift); star-sum=194")
    # Task 2: pair segments
    print("TASK2 pair segments: 5 consecutive start-diffs across SEQ6 re-derived from x19 table + largest + sum==312:")
    table = {s: ln for s, ln, _ in coex}
    assert all(o in table for o in SEQ6), "SEQ6 offsets all present in x19 table exact"
    segs = [SEQ6[i + 1] - SEQ6[i] for i in range(5)]
    assert segs == SEG5, "segments [88,48,72,48,56] exact (candidates plainly stated)"
    mi = segs.index(max(segs))
    assert max(segs) == 88 and (SEQ6[mi], SEQ6[mi + 1]) == (0x58F48, 0x58FA0), "largest segment pair exact"
    assert sum(segs) == 312 == SEQ6[-1] - SEQ6[0], "segment sum == 312 plainly (88+48+72+48+56=312; 0x59080-0x58f48=312)"
    print(f"  SEG seq={[hex(x) for x in SEQ6]} diffs={segs}; largest={max(segs)}B between {hex(SEQ6[mi])} -> {hex(SEQ6[mi+1])}; sum={sum(segs)}==312 plainly")
    # Task 3: trailing census
    print(r"TASK3 trailing-stars census x19: suffix-run (\*+)$ per row (0 if last char != '*') + >0 count + max:")
    trails = [trail_stars(t) for _, _, t in coex]
    assert trails == TRAILS19, "trails19 list exact (only pos8 = 8)"
    gt0 = sum(1 for x in trails if x > 0)
    assert gt0 == 1 and max(trails) == 8, "rows-with-trail>0 x1, max-trailing 8 exact"
    mi2 = trails.index(max(trails))
    assert coex[mi2][0] == 0x58F48, "max-trailing row @0x58f48 (Restore1 trail8 candidate CONFIRMED)"
    for (s, ln, t), tr in zip(coex, trails):
        print(f"  TRAIL @{hex(s)} len={ln} trail={tr} {t[:60]!r}")
    print(f"  TRAIL list19={trails}; >0 x{gt0}; max={max(trails)} @pos{mi2+1} {hex(coex[mi2][0])} plainly")
    # Task 4: row after Restore2
    print("TASK4 row after Restore2 @0x59080: next [coex] row offset/gap/len/head + token plainly:")
    sel = [i for i, r in enumerate(coex) if r[0] == 0x59080]
    assert len(sel) == 1, "Restore2 @0x59080 x1"
    i = sel[0]; nxt = coex[i + 1]
    gap = nxt[0] - 0x59080
    assert (nxt[0], nxt[1], gap, nxt[2]) == NEXT_ROW, "next-row (offset,len,gap,text) exact"
    tok = token_of(nxt[2])
    assert tok == "enter", "next-row token == 'enter' (NOT PrepareVSEHeader candidate) plainly"
    print(f"  NEXT @{hex(nxt[0])} len={nxt[1]} gap-from-0x59080={gap}B token={tok!r} head={nxt[2][:60]!r} (<=60c)")
    print(f"  NEXT offset={hex(nxt[0])} gap={gap}B len={nxt[1]} plainly; PrepareVSEHeader-token=NO plainly")
    # Task 5: intervening lens
    print("TASK5 intervening lens: 4 rows (0x58fa0/58fd0/59018/59048) len recheck (candidates plainly):")
    lens = [(s, table[s]) for s in SEQ6[1:-1]]
    assert lens == INTERV_LENS, "intervening lens [(0x58fa0,42),(0x58fd0,70),(0x59018,41),(0x59048,49)] exact (candidates CONFIRMED)"
    print(f"  LENS {[(hex(s), ln) for s, ln in lens]}; STOP-row@0x59018 len={table[0x59018]} plainly")
    # Task 6: fuzz
    print("TASK6 FUZZ rng=random.Random(0xB48) mutated big-slice copies x12 (6 trunc + 6 flip, hot rows incl 0x58f00-0x59100) -> extractor, bounded <=25:")
    buf = sd[SL_LO:SL_HI]
    base = len(coex_runs(buf))
    assert base == 19, f"slice baseline [coex] x19 verbatim {base}"
    rng = random.Random(0xB48); cases = []
    hot = [o - SL_LO for o in COEX19_OFFS if 0x58F00 <= o < 0x59100]
    assert len(hot) == 8, "fuzz hot rows in named region x8 exact"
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
    print(f"live OK: {VERDICT}; seg largest88, trail1max8, next gap40")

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
