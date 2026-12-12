#!/usr/bin/env python3
"""BLUETOOTHLANE64 harness: row@0x49000 FULL + GotTag@0x48e40 neighbors + tag_len 1st-offset + Failed-init census + fuzz (stdlib).

Basis quoted from lane63 (scripts/test-bluetoothlane63.py): maximal A-runs>=6 lane9 basis in
qcbtfmuart7150.sys; [coex] exact-substring census x19 whole sys; leading-star regex \\[coex\\](\\*+)
(lane36 basis). Methods: CS substring containment whole sys; neighbors = adjacent maximal A-runs
in file order; gaps = start-offset arithmetic.
Seed: --seed flips coex-count 19->20 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane64/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane64"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE64-SYSOK-COEX19-FAILINIT1-TAGLEN1ST-FUZZ12"
STARS_LANE63 = [10, 10, 5, 11, 13, 14, 9, 9, 8, 10, 8, 10, 10, 13, 13, 12, 12, 5, 12]
ROW49000 = (0x49000, 56, "Failed to init hardware IDs in unicode format, error:%X.")
NEXT49000 = (0x49040, 52, "Serial No. not unique, falling back with error %X...")
GOTTAG = (0x48E40, 25, "Got Tag %d from NVM data.")
PREV48E40 = (0x48E28, 16, "nvm_length = %d.")
TAGLEN_OFFS = [0x48DB8, 0x48E60]
TAGLEN1ST_HEAD = "length invalid. nvm_length=%d, nvm_index=%d, nvm_ptr->tag_le"
COEX19_OFFS = [0x47410, 0x47448, 0x586E8, 0x58730, 0x58E98, 0x58ED0, 0x58F08, 0x58F48, 0x58FA0,
               0x58FD0, 0x59018, 0x59048, 0x59080, 0x590A8, 0x59110, 0x593E0, 0x59430, 0x59460, 0x594A0]
SL_LO, SL_HI = 0x47400, 0x59500
STAR_RE = re.compile(r"\[coex\](\*+)")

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
    assert [s for s, _, _ in coex] == COEX19_OFFS, "coex19 offsets exact MATCH lane63 (no drift)"
    stars = [stars_of(t) for _, _, t in coex]
    assert stars == STARS_LANE63 and sum(stars) == 194, "star list/sum MATCH lane63 (no drift)"
    print(f"  COEX19 count={len(coex)} offsets+star-list MATCH lane63 (no drift); star-sum=194")
    # Task 2: row@0x49000 FULL
    print("TASK2 row@0x49000 FULL vs lane63 next-token (agree plainly) + prev==row@48fe8 plainly + '%X' count (expect1 candidate) + next-A + gap:")
    idx2 = [j for j, r in enumerate(ar) if r[0] == 0x49000]
    assert len(idx2) == 1, "row@0x49000 x1 exact"
    i2 = idx2[0]
    assert (ar[i2][0], ar[i2][1] - ar[i2][0], ar[i2][2]) == ROW49000, "row@0x49000 offset/len56/text AGREE lane63 plainly (no drift)"
    assert ar[i2 - 1][0] == 0x48FE8, "prev==row@0x48fe8 recheck YES plainly"
    t2 = ar[i2][2]
    assert t2.count("%X") == 1, "'%X' count x1 exact plainly (expect1 CONFIRMED)"
    nxt2 = (ar[i2 + 1][0], ar[i2 + 1][1] - ar[i2 + 1][0], ar[i2 + 1][2])
    assert nxt2 == NEXT49000, "next-A @0x49040 len52 text exact (derived actuals)"
    gap2 = nxt2[0] - 0x49000
    assert gap2 == 64, "gap next-start minus 0x49000 = 64B exact plainly"
    print(f"  ROW49000 @{hex(ar[i2][0])} len={ROW49000[1]} pctX-count={t2.count('%X')} {t2!r} (<=80c) AGREE plainly; prev@{hex(ar[i2-1][0])} YES plainly")
    print(f"  NEXT49000 @{hex(nxt2[0])} {nxt2[2][:60]!r} (<=60c); gap=0x49040-0x49000={gap2}B plainly")
    # Task 3: GotTag row + neighbors
    print("TASK3 GotTag@0x48e40 recheck (len25) + next==length-mismatch@48e60 plainly + prev-A (<=60c log+brief) + gap:")
    idx3 = [j for j, r in enumerate(ar) if r[0] == 0x48E40]
    assert len(idx3) == 1, "GotTag row x1 exact (drift headline)"
    i3 = idx3[0]
    assert (ar[i3][0], ar[i3][1] - ar[i3][0], ar[i3][2]) == GOTTAG, "GotTag @0x48e40 len25/text exact MATCH lane63 (no drift)"
    assert ar[i3 + 1][0] == 0x48E60, "next==length-mismatch@0x48e60 recheck YES plainly"
    prev3 = (ar[i3 - 1][0], ar[i3 - 1][1] - ar[i3 - 1][0], ar[i3 - 1][2])
    assert prev3 == PREV48E40, "prev-A @0x48e28 len16 text exact (derived actuals)"
    gap3 = 0x48E40 - prev3[0]
    assert gap3 == 24, "gap 0x48e40-prev-start=24B exact plainly"
    print(f"  GOTTAG @{hex(GOTTAG[0])} len={GOTTAG[1]} {GOTTAG[2]!r}; next@{hex(ar[i3+1][0])} YES plainly")
    print(f"  PREV48E40 @{hex(prev3[0])} {prev3[2][:60]!r} (<=60c); gap=0x48e40-{hex(prev3[0])}={gap3}B plainly")
    # Task 4: tag_len 1st offset
    print("TASK4 tag_len 1st-offset: among x2 runs containing 'tag_len' CS (lane62/63 method re-derived): 1st offset + head<=60c log:")
    tl = find(sd, "tag_len")
    assert [s for s, _, _ in tl] == TAGLEN_OFFS and len(tl) == 2, "tag_len x2 offsets exact MATCH lane62/63"
    assert tl[0][0] == 0x48DB8 and tl[0][2][:60] == TAGLEN1ST_HEAD, "1st tag_len offset 0x48db8 + head exact plainly"
    print(f"  TAGLEN1ST offset={hex(tl[0][0])} plainly head60={tl[0][2][:60]!r}")
    # Task 5: Failed to init hardware IDs census
    print("TASK5 Failed to init hardware IDs CS run-census whole sys (expect1 candidate plainly — actuals stated) + @0x49000 membership:")
    fi = find(sd, "Failed to init hardware IDs")
    assert [s for s, _, _ in fi] == [0x49000] and len(fi) == 1, "Failed-to-init x1 exact (expect1 CONFIRMED)"
    memb = any(s == 0x49000 for s, _, _ in fi)
    assert memb, "@0x49000 membership YES plainly"
    print(f"  FAILINIT count={len(fi)} offsets {[hex(s) for s, _, _ in fi]}; @0x49000 membership=YES plainly")
    # Task 6: fuzz
    print("TASK6 FUZZ rng=random.Random(0xB68) mutated big-slice copies x12 (6 trunc + 6 flip, hot rows incl 0x48e30-0x48e90 + 0x48ff0-0x49060) -> coex extractor, bounded <=25:")
    buf = sd[SL_LO:SL_HI]
    base = len(coex_runs(buf))
    assert base == 19, f"slice baseline [coex] x19 verbatim {base}"
    rng = random.Random(0xB68); cases = []
    hot = [o - SL_LO for o in (0x48E28, 0x48E40, 0x48E60, 0x48FE8, 0x49000, 0x49040)]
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
    for idx6, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx6:02d}.bin"; cp.write_bytes(data); ts = time.monotonic()
        c = len(coex_runs(cp.read_bytes())); el = time.monotonic() - ts
        assert el < 2.0 and 0 <= c <= 25, f"fuzz {nm} bounded coex={c}<=25"
        print(f"  FUZZ {nm} len={len(data)} coex->{c} (base19) ({el:.4f}s)")
    tot = time.monotonic() - t0
    assert tot < 45, "fuzz total <45s"
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline reproduces coex19 x19 verbatim")
    shutil.rmtree(TMP, ignore_errors=True)
    assert not TMP.exists(), "scratch absent after fuzz"
    print(f"live OK: {VERDICT}; row49000 agree next gap64, gottag prev gap24, taglen1st0x48db8, failinit1")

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
