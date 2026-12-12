#!/usr/bin/env python3
"""BLUETOOTHLANE70 harness: row@0x490f0 FULL (find child) + SetNVMTag192@0x48da8 neighbors + find-child census + FdoIsAll-2nd@0x49130 + fuzz (stdlib).

Basis quoted from lane69 (scripts/test-bluetoothlane69.py): maximal A-runs>=6 lane9 basis in
qcbtfmuart7150.sys; [coex] exact-substring census x19 whole sys; leading-star regex \\[coex\\](\\*+)
(lane36 basis). Methods: CS substring containment whole sys; neighbors = adjacent maximal A-runs
in file order; gaps = start-offset arithmetic.
Seed: --seed flips coex-count 19->20 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane70/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane70"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE70-SYSOK-COEX19-FINDCHILD1-FDOALL2ND-FUZZ12"
STARS_LANE69 = [10, 10, 5, 11, 13, 14, 9, 9, 8, 10, 8, 10, 10, 13, 13, 12, 12, 5, 12]
ROW490F0 = (0x490F0, 56, "find child = %p, bWaitWakeSignal = %d, CurrentPower = %d")
NEXT490F0 = (0x49130, 21, "FdoIsAllChildPowerOff")
SET192 = (0x48DA8, 12, "SetNVMTag192")
PREV48DA8 = (0x48D98, 11, "SetNVMTag83")
FDOALL2ND = (0x49130, 21, "FdoIsAllChildPowerOff")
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
    assert [s for s, _, _ in coex] == COEX19_OFFS, "coex19 offsets exact MATCH lane69 (no drift)"
    stars = [stars_of(t) for _, _, t in coex]
    assert stars == STARS_LANE69 and sum(stars) == 194, "star list/sum MATCH lane69 (no drift)"
    print(f"  COEX19 count={len(coex)} offsets+star-list MATCH lane69 (no drift); star-sum=194")
    # Task 2: row@0x490f0 FULL
    print("TASK2 row@0x490f0 FULL vs lane69 next-token (agree plainly) + prev==row@490d8 plainly + %p/%d counts + next-A + gap:")
    idx2 = [j for j, r in enumerate(ar) if r[0] == 0x490F0]
    assert len(idx2) == 1, "row@0x490f0 x1 exact"
    i2 = idx2[0]
    assert (ar[i2][0], ar[i2][1] - ar[i2][0], ar[i2][2]) == ROW490F0, "row@0x490f0 offset/len56/text AGREE lane69 plainly (no drift)"
    assert ar[i2 - 1][0] == 0x490D8, "prev==row@0x490d8 recheck YES plainly"
    t2 = ar[i2][2]
    assert (t2.count("%p"), t2.count("%d")) == (1, 2), "placeholders %p/%d counts x1/x2 exact plainly (derived actuals)"
    nxt2 = (ar[i2 + 1][0], ar[i2 + 1][1] - ar[i2 + 1][0], ar[i2 + 1][2])
    assert nxt2 == NEXT490F0, "next-A @0x49130 len21 text exact (derived actuals)"
    gap2 = nxt2[0] - 0x490F0
    assert gap2 == 64, "gap next-start minus 0x490f0 = 64B exact plainly"
    print(f"  ROW490F0 @{hex(ar[i2][0])} len={ROW490F0[1]} %px{t2.count('%p')} %dx{t2.count('%d')} {t2!r} (<=80c) AGREE plainly; prev@{hex(ar[i2-1][0])} YES plainly")
    print(f"  NEXT490F0 @{hex(nxt2[0])} {nxt2[2][:60]!r} (<=60c); gap=0x49130-0x490f0={gap2}B plainly")
    # Task 3: SetNVMTag192 row + neighbors
    print("TASK3 SetNVMTag192@0x48da8 recheck (len12) + next==tag_len-1st@48db8 plainly + prev-A (<=60c log+brief) + gap:")
    idx3 = [j for j, r in enumerate(ar) if r[0] == 0x48DA8]
    assert len(idx3) == 1, "SetNVMTag192 row x1 exact (drift headline)"
    i3 = idx3[0]
    assert (ar[i3][0], ar[i3][1] - ar[i3][0], ar[i3][2]) == SET192, "SetNVMTag192 @0x48da8 len12/text exact MATCH lane69 (no drift)"
    assert ar[i3 + 1][0] == 0x48DB8, "next==tag_len-1st@0x48db8 recheck YES plainly"
    prev3 = (ar[i3 - 1][0], ar[i3 - 1][1] - ar[i3 - 1][0], ar[i3 - 1][2])
    assert prev3 == PREV48DA8, "prev-A @0x48d98 len11 text exact (derived actuals)"
    gap3 = 0x48DA8 - prev3[0]
    assert gap3 == 16, "gap 0x48da8-prev-start=16B exact plainly"
    print(f"  SET192 @{hex(SET192[0])} len={SET192[1]} {SET192[2]!r}; next@{hex(ar[i3+1][0])} YES plainly")
    print(f"  PREV48DA8 @{hex(prev3[0])} {prev3[2][:60]!r} (<=60c); gap=0x48da8-{hex(prev3[0])}={gap3}B plainly")
    # Task 4: find child census
    print("TASK4 find child CS run-census whole sys (expect1 candidate plainly — actuals stated) + @0x490f0 membership:")
    fc = find(sd, "find child")
    assert [s for s, _, _ in fc] == [0x490F0] and len(fc) == 1, "find-child x1 exact (expect1 CONFIRMED)"
    memb = any(s == 0x490F0 for s, _, _ in fc)
    assert memb, "@0x490f0 membership YES plainly"
    print(f"  FINDCHILD count={len(fc)} offsets {[hex(s) for s, _, _ in fc]}; @0x490f0 membership=YES plainly")
    # Task 5: FdoIsAll-2nd row
    print("TASK5 FdoIsAll-2nd row@0x49130: len/text verbatim (<=60c brief) + 'FdoIsAllChildPowerOff' substring count in text:")
    sel5 = [r for r in ar if r[0] == 0x49130]
    assert len(sel5) == 1 and (sel5[0][0], sel5[0][1] - sel5[0][0], sel5[0][2]) == FDOALL2ND, "FdoIsAll-2nd offset/len21/text exact (derived actuals)"
    t5 = sel5[0][2]
    assert t5.count("FdoIsAllChildPowerOff") == 1, "'FdoIsAllChildPowerOff' substring x1 in text exact plainly"
    print(f"  FDOALL2ND @{hex(sel5[0][0])} len={len(t5)} substr-x{t5.count('FdoIsAllChildPowerOff')} {t5!r} (<=60c)")
    # Task 6: fuzz
    print("TASK6 FUZZ rng=random.Random(0xB74) mutated big-slice copies x12 (6 trunc + 6 flip, hot rows incl 0x48d90-0x48dc0 + 0x490e0-0x49160) -> coex extractor, bounded <=25:")
    buf = sd[SL_LO:SL_HI]
    base = len(coex_runs(buf))
    assert base == 19, f"slice baseline [coex] x19 verbatim {base}"
    rng = random.Random(0xB74); cases = []
    hot = [o - SL_LO for o in (0x48D98, 0x48DA8, 0x48DB8, 0x490D8, 0x490F0, 0x49130)]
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
    print(f"live OK: {VERDICT}; row490f0 agree PH1/2 next gap64, set192 prev gap16, findchild1, fdoall2nd substr1")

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
