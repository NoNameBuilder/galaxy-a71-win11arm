#!/usr/bin/env python3
"""BLUETOOTHLANE76 harness: row@0x491c8 FULL + GotTag@0x48d18 neighbors + minus/plus Wakeup censuses + fuzz (stdlib).

Basis quoted from lane75 (scripts/test-bluetoothlane75.py): maximal A-runs>=6 lane9 basis in
qcbtfmuart7150.sys; [coex] exact-substring census x19 whole sys; leading-star regex \\[coex\\](\\*+)
(lane36 basis). Methods: CS substring containment whole sys; neighbors = adjacent maximal A-runs
in file order; gaps = start-offset arithmetic.
Seed: --seed flips coex-count 19->20 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane76/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane76"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE76-SYSOK-COEX19-MINUSWAKE1-PLUSWAKE1-FUZZ12"
STARS_LANE75 = [10, 10, 5, 11, 13, 14, 9, 9, 8, 10, 8, 10, 10, 13, 13, 12, 12, 5, 12]
ROW491C8 = (0x491C8, 22, "-FdoWakeupIdleChildren")
NEXT491C8 = (0x491E0, 23, "+FdoEvtDeviceDisarmWake")
GOT = (0x48D18, 11, "Got Tag %d.")
PREV48D18 = (0x48D00, 19, "SetNVMTag36_DppData")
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
    assert [s for s, _, _ in coex] == COEX19_OFFS, "coex19 offsets exact MATCH lane75 (no drift)"
    stars = [stars_of(t) for _, _, t in coex]
    assert stars == STARS_LANE75 and sum(stars) == 194, "star list/sum MATCH lane75 (no drift)"
    print(f"  COEX19 count={len(coex)} offsets+star-list MATCH lane75 (no drift); star-sum=194")
    # Task 2: row@0x491c8 FULL
    print("TASK2 row@0x491c8 FULL recheck (len22) + prev==row@49190 plainly (lane75 token numbers only) + next-A (<=60c log+brief) + gap:")
    idx2 = [j for j, r in enumerate(ar) if r[0] == 0x491C8]
    assert len(idx2) == 1, "row@0x491c8 x1 exact"
    i2 = idx2[0]
    assert (ar[i2][0], ar[i2][1] - ar[i2][0], ar[i2][2]) == ROW491C8, "row@0x491c8 offset/len22/text exact MATCH lane75 (no drift)"
    assert ar[i2 - 1][0] == 0x49190, "prev==row@0x49190 recheck YES plainly"
    nxt2 = (ar[i2 + 1][0], ar[i2 + 1][1] - ar[i2 + 1][0], ar[i2 + 1][2])
    assert nxt2 == NEXT491C8, "next-A @0x491e0 len23 text exact (derived actuals)"
    gap2 = nxt2[0] - 0x491C8
    assert gap2 == 24, "gap next-start minus 0x491c8 = 24B exact plainly"
    print(f"  ROW491C8 @{hex(ar[i2][0])} len={ROW491C8[1]} {ROW491C8[2]!r} (<=60c); prev@{hex(ar[i2-1][0])} YES plainly")
    print(f"  NEXT491C8 @{hex(nxt2[0])} {nxt2[2][:60]!r} (<=60c); gap=0x491e0-0x491c8={gap2}B plainly")
    # Task 3: GotTag row + neighbors
    print("TASK3 GotTag@0x48d18: len/text verbatim + next==DppData@48d28 plainly + '%d' count + prev-A (<=60c log) + gap:")
    idx3 = [j for j, r in enumerate(ar) if r[0] == 0x48D18]
    assert len(idx3) == 1, "GotTag row x1 exact"
    i3 = idx3[0]
    assert (ar[i3][0], ar[i3][1] - ar[i3][0], ar[i3][2]) == GOT, "GotTag offset/len11/text exact (derived actuals)"
    assert ar[i3][2].count("%d") == 1, "'%d' count x1 exact plainly"
    assert ar[i3 + 1][0] == 0x48D28, "next==DppData@0x48d28 recheck YES plainly"
    prev3 = (ar[i3 - 1][0], ar[i3 - 1][1] - ar[i3 - 1][0], ar[i3 - 1][2])
    assert prev3 == PREV48D18, "prev-A @0x48d00 len19 text exact (derived actuals)"
    gap3 = 0x48D18 - prev3[0]
    assert gap3 == 24, "gap 0x48d18-prev-start=24B exact plainly"
    print(f"  GOT @{hex(GOT[0])} len={GOT[1]} pctd-count=1 {GOT[2]!r} (<=60c); next@{hex(ar[i3+1][0])} YES plainly")
    print(f"  PREV48D18 @{hex(prev3[0])} {prev3[2][:60]!r} (<=60c log); gap=0x48d18-{hex(prev3[0])}={gap3}B plainly")
    # Task 4: -FdoWakeupIdleChildren census
    print("TASK4 -FdoWakeupIdleChildren CS run-census whole sys (expect1 candidate plainly — actuals stated) + @0x491c8 membership:")
    mw = find(sd, "-FdoWakeupIdleChildren")
    assert [s for s, _, _ in mw] == [0x491C8] and len(mw) == 1, "-FdoWakeup x1 exact (expect1 CONFIRMED)"
    memb = any(s == 0x491C8 for s, _, _ in mw)
    assert memb, "@0x491c8 membership YES plainly"
    print(f"  MINUSWAKE count={len(mw)} offsets {[hex(s) for s, _, _ in mw]}; @0x491c8 membership=YES plainly")
    # Task 5: +FdoWakeupIdleChildren census
    print("TASK5 +FdoWakeupIdleChildren CS run-census whole sys (expect1 candidate plainly — actuals stated; 0x49160 candidate lane73): count + offset log:")
    pw = find(sd, "+FdoWakeupIdleChildren")
    assert [s for s, _, _ in pw] == [0x49160] and len(pw) == 1, "+FdoWakeup x1 exact (expect1 CONFIRMED, candidate 0x49160 CONFIRMED)"
    print(f"  PLUSWAKE count={len(pw)} offsets {[hex(s) for s, _, _ in pw]} plainly")
    # Task 6: fuzz
    print("TASK6 FUZZ rng=random.Random(0xB80) mutated big-slice copies x12 (6 trunc + 6 flip, hot rows incl 0x48d00-0x48d30 + 0x491b0-0x49210) -> coex extractor, bounded <=25:")
    buf = sd[SL_LO:SL_HI]
    base = len(coex_runs(buf))
    assert base == 19, f"slice baseline [coex] x19 verbatim {base}"
    rng = random.Random(0xB80); cases = []
    hot = [o - SL_LO for o in (0x48D00, 0x48D18, 0x48D28, 0x49190, 0x491C8, 0x491E0)]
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
    print(f"live OK: {VERDICT}; row491c8 next gap24, got pctd1 prev gap24, minuswake1, pluswake1@0x49160")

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
