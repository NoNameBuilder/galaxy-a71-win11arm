#!/usr/bin/env python3
"""BLUETOOTHLANE73 harness: row@0x49160 FULL + searchkey@0x48d40 neighbors + Wakeup census + searchkey census + fuzz (stdlib).

Basis quoted from lane72 (scripts/test-bluetoothlane72.py): maximal A-runs>=6 lane9 basis in
qcbtfmuart7150.sys; [coex] exact-substring census x19 whole sys; leading-star regex \\[coex\\](\\*+)
(lane36 basis). Methods: CS substring containment whole sys; neighbors = adjacent maximal A-runs
in file order; gaps = start-offset arithmetic.
Seed: --seed flips coex-count 19->20 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane73/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane73"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE73-SYSOK-COEX19-WAKEUP3-SEARCHKEY1-FUZZ12"
STARS_LANE72 = [10, 10, 5, 11, 13, 14, 9, 9, 8, 10, 8, 10, 10, 13, 13, 12, 12, 5, 12]
ROW49160 = (0x49160, 22, "+FdoWakeupIdleChildren")
NEXT49160 = (0x49178, 21, "FdoWakeupIdleChildren")
SEARCHKEY = (0x48D40, 64, "search key value from registry len=0x%x. type=0x%x, result=0x%x.")
PREV48D40 = (0x48D28, 19, "SetNVMTag83_DppData")
WAKEUP3 = [(0x49160, 22, "+FdoWakeupIdleChildren"), (0x49178, 21, "FdoWakeupIdleChildren"),
           (0x491C8, 22, "-FdoWakeupIdleChildren")]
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
    assert [s for s, _, _ in coex] == COEX19_OFFS, "coex19 offsets exact MATCH lane72 (no drift)"
    stars = [stars_of(t) for _, _, t in coex]
    assert stars == STARS_LANE72 and sum(stars) == 194, "star list/sum MATCH lane72 (no drift)"
    print(f"  COEX19 count={len(coex)} offsets+star-list MATCH lane72 (no drift); star-sum=194")
    # Task 2: row@0x49160 FULL
    print("TASK2 row@0x49160 FULL vs lane72 next-token (agree plainly) + prev==row@49148 plainly + next-A (<=60c log+brief) + gap:")
    idx2 = [j for j, r in enumerate(ar) if r[0] == 0x49160]
    assert len(idx2) == 1, "row@0x49160 x1 exact"
    i2 = idx2[0]
    assert (ar[i2][0], ar[i2][1] - ar[i2][0], ar[i2][2]) == ROW49160, "row@0x49160 offset/len22/text AGREE lane72 plainly (no drift)"
    assert ar[i2 - 1][0] == 0x49148, "prev==row@0x49148 recheck YES plainly"
    nxt2 = (ar[i2 + 1][0], ar[i2 + 1][1] - ar[i2 + 1][0], ar[i2 + 1][2])
    assert nxt2 == NEXT49160, "next-A @0x49178 len21 text exact (derived actuals)"
    gap2 = nxt2[0] - 0x49160
    assert gap2 == 24, "gap next-start minus 0x49160 = 24B exact plainly"
    print(f"  ROW49160 @{hex(ar[i2][0])} len={ROW49160[1]} {ROW49160[2]!r} (<=80c) AGREE plainly; prev@{hex(ar[i2-1][0])} YES plainly")
    print(f"  NEXT49160 @{hex(nxt2[0])} {nxt2[2][:60]!r} (<=60c); gap=0x49178-0x49160={gap2}B plainly")
    # Task 3: searchkey row + neighbors
    print("TASK3 searchkey@0x48d40: len/text FULL log (brief <=100c) + next==SetNVMTag36@48d88 plainly + '%x' count + prev-A (<=60c log) + gaps:")
    idx3 = [j for j, r in enumerate(ar) if r[0] == 0x48D40]
    assert len(idx3) == 1, "searchkey row x1 exact"
    i3 = idx3[0]
    assert (ar[i3][0], ar[i3][1] - ar[i3][0], ar[i3][2]) == SEARCHKEY, "searchkey offset/len64/text exact (derived actuals)"
    assert ar[i3][2].count("%x") == 3, "'%x' count x3 exact plainly"
    assert ar[i3 + 1][0] == 0x48D88, "next==SetNVMTag36@0x48d88 recheck YES plainly"
    gapn3 = ar[i3 + 1][0] - ar[i3][0]
    assert gapn3 == 72, "gap next-start minus 0x48d40 = 72B exact plainly"
    prev3 = (ar[i3 - 1][0], ar[i3 - 1][1] - ar[i3 - 1][0], ar[i3 - 1][2])
    assert prev3 == PREV48D40, "prev-A @0x48d28 len19 text exact (derived actuals)"
    gap3 = 0x48D40 - prev3[0]
    assert gap3 == 24, "gap 0x48d40-prev-start=24B exact plainly"
    print(f"  SEARCHKEY @{hex(SEARCHKEY[0])} len={SEARCHKEY[1]} pctx-count=3 {SEARCHKEY[2]!r} (FULL log; <=100c brief); next@{hex(ar[i3+1][0])} YES gap={gapn3}B plainly")
    print(f"  PREV48D40 @{hex(prev3[0])} {prev3[2][:60]!r} (<=60c log); gap=0x48d40-{hex(prev3[0])}={gap3}B plainly")
    # Task 4: FdoWakeupIdleChildren census
    print("TASK4 FdoWakeupIdleChildren CS run-census whole sys (derive actuals) + @0x49160 membership:")
    wk = find(sd, "FdoWakeupIdleChildren")
    assert wk == WAKEUP3, "Wakeup x3 table exact (derived actuals plainly: +/-/bare triple)"
    memb = any(s == 0x49160 for s, _, _ in wk)
    assert memb, "@0x49160 membership YES plainly"
    print(f"  WAKEUP count={len(wk)} offsets {[hex(s) for s, _, _ in wk]}; @0x49160 membership=YES plainly")
    # Task 5: search key value from registry census
    print("TASK5 'search key value from registry' CS run-census whole sys (expect1 candidate plainly — actuals stated):")
    sk = find(sd, "search key value from registry")
    assert [s for s, _, _ in sk] == [0x48D40] and len(sk) == 1, "searchkey-census x1 exact (expect1 CONFIRMED)"
    print(f"  SEARCHKEYC count={len(sk)} offsets {[hex(s) for s, _, _ in sk]} plainly")
    # Task 6: fuzz
    print("TASK6 FUZZ rng=random.Random(0xB77) mutated big-slice copies x12 (6 trunc + 6 flip, hot rows incl 0x48d30-0x48d90 + 0x49150-0x491a0) -> coex extractor, bounded <=25:")
    buf = sd[SL_LO:SL_HI]
    base = len(coex_runs(buf))
    assert base == 19, f"slice baseline [coex] x19 verbatim {base}"
    rng = random.Random(0xB77); cases = []
    hot = [o - SL_LO for o in (0x48D28, 0x48D40, 0x48D88, 0x49148, 0x49160, 0x49178)]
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
    print(f"live OK: {VERDICT}; row49160 agree next gap24, searchkey next gap72 prev gap24, wakeup3, searchkeyc1")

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
