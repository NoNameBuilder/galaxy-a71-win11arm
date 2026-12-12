#!/usr/bin/env python3
"""BLUETOOTHLANE84 harness: row@0x492b0 FULL + set-power-class@0x48bf8 neighbors + FindConn census + set-power census + fuzz (stdlib).

Basis quoted from lane83 (scripts/test-bluetoothlane83.py): maximal A-runs>=6 lane9 basis in
qcbtfmuart7150.sys; [coex] exact-substring census x19 whole sys; leading-star regex \\[coex\\](\\*+)
(lane36 basis). Methods: CS substring containment whole sys; neighbors = adjacent maximal A-runs
in file order; gaps = start-offset arithmetic.
Seed: --seed flips coex-count 19->20 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane84/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane84"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE84-SYSOK-COEX19-FINDCONN1-SETPOWER3-FUZZ12"
STARS_LANE83 = [10, 10, 5, 11, 13, 14, 9, 9, 8, 10, 8, 10, 10, 13, 13, 12, 12, 5, 12]
ROW492B0 = (0x492B0, 23, "FdoFindConnectResources")
NEXT492B0 = (0x492C8, 45, "I2C Connection, LowPart: 0x%X, HighPart: 0x%X")
SETPOWERCLASS = (0x48BF8, 43, "set starting power class[0x00-0x04] to 0x%x")
PREV48BF8 = (0x48BC8, 41, "no registry to change maximum power level")
SETPOWER3_OFFS = [0x48B38, 0x48BF8, 0x48C58]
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
    assert [s for s, _, _ in coex] == COEX19_OFFS, "coex19 offsets exact MATCH lane83 (no drift)"
    stars = [stars_of(t) for _, _, t in coex]
    assert stars == STARS_LANE83 and sum(stars) == 194, "star list/sum MATCH lane83 (no drift)"
    print(f"  COEX19 count={len(coex)} offsets+star-list MATCH lane83 (no drift); star-sum=194")
    # Task 2: row@0x492b0 FULL
    print("TASK2 row@0x492b0 FULL vs lane83 next-token (agree plainly) + prev==row@49280 plainly + next-A (<=60c log+brief) + gap:")
    idx2 = [j for j, r in enumerate(ar) if r[0] == 0x492B0]
    assert len(idx2) == 1, "row@0x492b0 x1 exact"
    i2 = idx2[0]
    assert (ar[i2][0], ar[i2][1] - ar[i2][0], ar[i2][2]) == ROW492B0, "row@0x492b0 offset/len23/text AGREE lane83 plainly (no drift)"
    assert ar[i2 - 1][0] == 0x49280, "prev==row@0x49280 recheck YES plainly"
    nxt2 = (ar[i2 + 1][0], ar[i2 + 1][1] - ar[i2 + 1][0], ar[i2 + 1][2])
    assert nxt2 == NEXT492B0, "next-A @0x492c8 len45 text exact (derived actuals)"
    gap2 = nxt2[0] - 0x492B0
    assert gap2 == 24, "gap next-start minus 0x492b0 = 24B exact plainly"
    print(f"  ROW492B0 @{hex(ar[i2][0])} len={ROW492B0[1]} {ROW492B0[2]!r} (<=80c) AGREE plainly; prev@{hex(ar[i2-1][0])} YES plainly")
    print(f"  NEXT492B0 @{hex(nxt2[0])} {nxt2[2][:60]!r} (<=60c); gap=0x492c8-0x492b0={gap2}B plainly")
    # Task 3: set-power-class row + neighbors
    print("TASK3 set-power-class@0x48bf8: len/text FULL log (brief <=80c) + next==noregistry-class@48c28 plainly + '%x' count + prev-A (<=60c log) + gap:")
    idx3 = [j for j, r in enumerate(ar) if r[0] == 0x48BF8]
    assert len(idx3) == 1, "set-power-class row x1 exact"
    i3 = idx3[0]
    assert (ar[i3][0], ar[i3][1] - ar[i3][0], ar[i3][2]) == SETPOWERCLASS, "set-power-class offset/len43/text exact (derived actuals)"
    assert ar[i3][2].count("%x") == 1, "'%x' count x1 exact plainly"
    assert ar[i3 + 1][0] == 0x48C28, "next==noregistry-class@0x48c28 recheck YES plainly"
    prev3 = (ar[i3 - 1][0], ar[i3 - 1][1] - ar[i3 - 1][0], ar[i3 - 1][2])
    assert prev3 == PREV48BF8, "prev-A @0x48bc8 len41 text exact (derived actuals)"
    gap3 = 0x48BF8 - prev3[0]
    assert gap3 == 48, "gap 0x48bf8-prev-start=48B exact plainly"
    print(f"  SETPOWERCLASS @{hex(SETPOWERCLASS[0])} len={SETPOWERCLASS[1]} pctx-count=1 {SETPOWERCLASS[2]!r} (<=80c); next@{hex(ar[i3+1][0])} YES plainly")
    print(f"  PREV48BF8 @{hex(prev3[0])} {prev3[2][:60]!r} (<=60c log); gap=0x48bf8-{hex(prev3[0])}={gap3}B plainly")
    # Task 4: FdoFindConnectResources census
    print("TASK4 FdoFindConnectResources CS run-census whole sys (derive actuals) + @0x492b0 membership:")
    fc = find(sd, "FdoFindConnectResources")
    assert [s for s, _, _ in fc] == [0x492B0] and len(fc) == 1, "FindConn x1 exact (derived actuals plainly)"
    memb = any(s == 0x492B0 for s, _, _ in fc)
    assert memb, "@0x492b0 membership YES plainly"
    print(f"  FINDCONN count={len(fc)} offsets {[hex(s) for s, _, _ in fc]}; @0x492b0 membership=YES plainly")
    # Task 5: set starting power census
    print("TASK5 'set starting power' CS run-census whole sys (derive actuals; fine-tune/class subset numbers only): count + offsets <=5 log:")
    spw = find(sd, "set starting power")
    assert [s for s, _, _ in spw] == SETPOWER3_OFFS and len(spw) == 3, "set-power x3 offsets exact (derived actuals plainly)"
    assert 0x48C58 in SETPOWER3_OFFS and 0x48BF8 in SETPOWER3_OFFS, "fine-tune/class rows subset statement (numbers only)"
    print(f"  SETPOWER count={len(spw)} offsets {[hex(s) for s, _, _ in spw]} plainly (fine-tune/class subset numbers only)")
    # Task 6: fuzz
    print("TASK6 FUZZ rng=random.Random(0xB88) mutated big-slice copies x12 (6 trunc + 6 flip, hot rows incl 0x48be0-0x48c20 + 0x492a0-0x492f0) -> coex extractor, bounded <=25:")
    buf = sd[SL_LO:SL_HI]
    base = len(coex_runs(buf))
    assert base == 19, f"slice baseline [coex] x19 verbatim {base}"
    rng = random.Random(0xB88); cases = []
    hot = [o - SL_LO for o in (0x48BC8, 0x48BF8, 0x48C28, 0x49280, 0x492B0, 0x492C8)]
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
    print(f"live OK: {VERDICT}; row492b0 agree next gap24, setpowerclass pctx1 prev gap48, findconn1, setpower3")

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
