#!/usr/bin/env python3
"""BLUETOOTHLANE83 harness: row@0x49280 FULL + power-class@0x48c28 neighbors + UartConn census + noreg-power census + fuzz (stdlib).

Basis quoted from lane82 (scripts/test-bluetoothlane82.py): maximal A-runs>=6 lane9 basis in
qcbtfmuart7150.sys; [coex] exact-substring census x19 whole sys; leading-star regex \\[coex\\](\\*+)
(lane36 basis). Methods: CS substring containment whole sys; neighbors = adjacent maximal A-runs
in file order; gaps = start-offset arithmetic.
Seed: --seed flips coex-count 19->20 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane83/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane83"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE83-SYSOK-COEX19-UARTCONN1-NOREGPOWER3-FUZZ12"
STARS_LANE82 = [10, 10, 5, 11, 13, 14, 9, 9, 8, 10, 8, 10, 10, 13, 13, 12, 12, 5, 12]
ROW49280 = (0x49280, 46, "Uart Connection, LowPart: 0x%X, HighPart: 0x%X")
NEXT49280 = (0x492B0, 23, "FdoFindConnectResources")
POWERCLASS = (0x48C28, 42, "no registry to change starting power class")
PREV48C28 = (0x48BF8, 43, "set starting power class[0x00-0x04] to 0x%x")
NOREGPOWER3_OFFS = [0x48B68, 0x48C28, 0x48C90]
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
    assert [s for s, _, _ in coex] == COEX19_OFFS, "coex19 offsets exact MATCH lane82 (no drift)"
    stars = [stars_of(t) for _, _, t in coex]
    assert stars == STARS_LANE82 and sum(stars) == 194, "star list/sum MATCH lane82 (no drift)"
    print(f"  COEX19 count={len(coex)} offsets+star-list MATCH lane82 (no drift); star-sum=194")
    # Task 2: row@0x49280 FULL
    print("TASK2 row@0x49280 FULL vs lane82 next-token (agree plainly) + prev==row@49260 plainly + '%X' count + next-A + gap:")
    idx2 = [j for j, r in enumerate(ar) if r[0] == 0x49280]
    assert len(idx2) == 1, "row@0x49280 x1 exact"
    i2 = idx2[0]
    assert (ar[i2][0], ar[i2][1] - ar[i2][0], ar[i2][2]) == ROW49280, "row@0x49280 offset/len46/text AGREE lane82 plainly (no drift)"
    assert ar[i2 - 1][0] == 0x49260, "prev==row@0x49260 recheck YES plainly"
    t2 = ar[i2][2]
    assert t2.count("%X") == 2, "'%X' count x2 exact plainly (derived actuals)"
    nxt2 = (ar[i2 + 1][0], ar[i2 + 1][1] - ar[i2 + 1][0], ar[i2 + 1][2])
    assert nxt2 == NEXT49280, "next-A @0x492b0 len23 text exact (derived actuals)"
    gap2 = nxt2[0] - 0x49280
    assert gap2 == 48, "gap next-start minus 0x49280 = 48B exact plainly"
    print(f"  ROW49280 @{hex(ar[i2][0])} len={ROW49280[1]} pctX-count={t2.count('%X')} {t2!r} (<=80c) AGREE plainly; prev@{hex(ar[i2-1][0])} YES plainly")
    print(f"  NEXT49280 @{hex(nxt2[0])} {nxt2[2][:60]!r} (<=60c); gap=0x492b0-0x49280={gap2}B plainly")
    # Task 3: power-class row + neighbors
    print("TASK3 power-class@0x48c28 recheck (len42) + next==set-power@48c58 plainly + prev-A (<=60c log) + gap:")
    idx3 = [j for j, r in enumerate(ar) if r[0] == 0x48C28]
    assert len(idx3) == 1, "power-class row x1 exact (drift headline)"
    i3 = idx3[0]
    assert (ar[i3][0], ar[i3][1] - ar[i3][0], ar[i3][2]) == POWERCLASS, "power-class @0x48c28 len42/text exact MATCH lane82 (no drift)"
    assert ar[i3 + 1][0] == 0x48C58, "next==set-power@0x48c58 recheck YES plainly"
    prev3 = (ar[i3 - 1][0], ar[i3 - 1][1] - ar[i3 - 1][0], ar[i3 - 1][2])
    assert prev3 == PREV48C28, "prev-A @0x48bf8 len43 text exact (derived actuals)"
    gap3 = 0x48C28 - prev3[0]
    assert gap3 == 48, "gap 0x48c28-prev-start=48B exact plainly"
    print(f"  POWERCLASS @{hex(POWERCLASS[0])} len={POWERCLASS[1]} {POWERCLASS[2]!r}; next@{hex(ar[i3+1][0])} YES plainly")
    print(f"  PREV48C28 @{hex(prev3[0])} {prev3[2][:60]!r} (<=60c log); gap=0x48c28-{hex(prev3[0])}={gap3}B plainly")
    # Task 4: Uart Connection census
    print("TASK4 Uart Connection CS run-census whole sys (expect1 candidate plainly — actuals stated) + @0x49280 membership:")
    uc = find(sd, "Uart Connection")
    assert [s for s, _, _ in uc] == [0x49280] and len(uc) == 1, "UartConn x1 exact (expect1 CONFIRMED)"
    memb = any(s == 0x49280 for s, _, _ in uc)
    assert memb, "@0x49280 membership YES plainly"
    print(f"  UARTCONN count={len(uc)} offsets {[hex(s) for s, _, _ in uc]}; @0x49280 membership=YES plainly")
    # Task 5: no registry to change starting power census
    print("TASK5 'no registry to change starting power' CS run-census whole sys (expect>=2 candidates plainly — actuals stated; fine-tune/class subset numbers only):")
    nrp = find(sd, "no registry to change starting power")
    assert [s for s, _, _ in nrp] == NOREGPOWER3_OFFS and len(nrp) == 3, "noreg-power x3 offsets exact (expect>=2 CONFIRMED plainly)"
    assert 0x48C28 in NOREGPOWER3_OFFS and 0x48C90 in NOREGPOWER3_OFFS, "fine-tune/class rows subset statement (numbers only)"
    print(f"  NOREGPOWER count={len(nrp)} offsets {[hex(s) for s, _, _ in nrp]} plainly (fine-tune/class subset numbers only)")
    # Task 6: fuzz
    print("TASK6 FUZZ rng=random.Random(0xB87) mutated big-slice copies x12 (6 trunc + 6 flip, hot rows incl 0x48c10-0x48c40 + 0x49270-0x492c0) -> coex extractor, bounded <=25:")
    buf = sd[SL_LO:SL_HI]
    base = len(coex_runs(buf))
    assert base == 19, f"slice baseline [coex] x19 verbatim {base}"
    rng = random.Random(0xB87); cases = []
    hot = [o - SL_LO for o in (0x48BF8, 0x48C28, 0x48C58, 0x49260, 0x49280, 0x492B0)]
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
    print(f"live OK: {VERDICT}; row49280 agree pctX2 next gap48, powerclass prev gap48, uartconn1, noregpower3")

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
