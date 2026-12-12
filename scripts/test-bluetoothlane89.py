#!/usr/bin/env python3
"""BLUETOOTHLANE89 harness: row@0x493a0 FULL + powerlevel-noreg@0x48b68 neighbors + CmResource census + powerlevel census + fuzz (stdlib).

Basis quoted from lane88 (scripts/test-bluetoothlane88.py): maximal A-runs>=6 lane9 basis in
qcbtfmuart7150.sys; [coex] exact-substring census x19 whole sys; leading-star regex \\[coex\\](\\*+)
(lane36 basis). Methods: CS substring containment whole sys; neighbors = adjacent maximal A-runs
in file order; gaps = start-offset arithmetic.
Seed: --seed flips coex-count 19->20 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane89/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane89"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE89-SYSOK-COEX19-CMRESINT1-POWERLVL2-FUZZ12"
STARS_LANE88 = [10, 10, 5, 11, 13, 14, 9, 9, 8, 10, 8, 10, 10, 13, 13, 12, 12, 5, 12]
ROW493A0 = (0x493A0, 78, "CmResourceTypeInterrupt, Vector: %d, Level: %d, ShareDisposition: %d, Flags:%d")
NEXT493A0 = (0x493F0, 31, "Unexpected Resource, Type: 0x%X")
POWERLVLNOREG = (0x48B68, 42, "no registry to change starting power level")
PREV48B68 = (0x48B38, 43, "set starting power level[0x00-0x09] to 0x%x")
POWERLVL_OFFS = [0x48B38, 0x48B68]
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
    print("TASK1 re-derive [coex]x19 whole sys (drift headline count):")
    coex = coex_runs(sd)
    exp_n = 20 if flip_first else 19
    assert len(coex) == exp_n, f"[coex] runs x{exp_n} (baseline x19 expect; seed flips to 20; drift headline if !=19)"
    assert [s for s, _, _ in coex] == COEX19_OFFS, "coex19 offsets exact MATCH lane88 (no drift)"
    stars = [stars_of(t) for _, _, t in coex]
    assert stars == STARS_LANE88 and sum(stars) == 194, "star list/sum MATCH lane88 (no drift)"
    print(f"  COEX19 count={len(coex)} offsets+star-list MATCH lane88 (no drift); star-sum=194")
    print("TASK2 row@0x493a0 FULL vs lane88 next-head (agree plainly) + prev==row@49378 plainly + '%d' count + next-A (<=60c log+brief) + gap:")
    idx2 = [j for j, r in enumerate(ar) if r[0] == 0x493A0]
    assert len(idx2) == 1, "row@0x493a0 x1 exact"
    i2 = idx2[0]
    assert (ar[i2][0], ar[i2][1] - ar[i2][0], ar[i2][2]) == ROW493A0, "row@0x493a0 offset/len78/text AGREE lane88 head plainly (no drift)"
    assert ar[i2 - 1][0] == 0x49378, "prev==row@0x49378 recheck YES plainly"
    t2 = ar[i2][2]
    assert t2.count("%d") == 4, "'%d' count x4 exact plainly (derived actuals)"
    nxt2 = (ar[i2 + 1][0], ar[i2 + 1][1] - ar[i2 + 1][0], ar[i2 + 1][2])
    assert nxt2 == NEXT493A0, "next-A @0x493f0 len31 text exact (derived actuals)"
    gap2 = nxt2[0] - 0x493A0
    assert gap2 == 80, "gap next-start minus 0x493a0 = 80B exact plainly"
    print(f"  ROW493A0 @{hex(ar[i2][0])} len={ROW493A0[1]} pctd-count={t2.count('%d')} {t2!r} (<=100c) AGREE plainly; prev@{hex(ar[i2-1][0])} YES plainly")
    print(f"  NEXT493A0 @{hex(nxt2[0])} {nxt2[2][:60]!r} (<=60c); gap=0x493f0-0x493a0={gap2}B plainly")
    print("TASK3 powerlevel-noreg@0x48b68 recheck (len42) + next==set-maxpower@48b98 plainly + prev-A (<=60c log) + gap:")
    idx3 = [j for j, r in enumerate(ar) if r[0] == 0x48B68]
    assert len(idx3) == 1, "powerlevel-noreg row x1 exact (drift headline)"
    i3 = idx3[0]
    assert (ar[i3][0], ar[i3][1] - ar[i3][0], ar[i3][2]) == POWERLVLNOREG, "powerlevel-noreg @0x48b68 len42/text exact MATCH lane88 (no drift)"
    assert ar[i3 + 1][0] == 0x48B98, "next==set-maxpower@0x48b98 recheck YES plainly"
    prev3 = (ar[i3 - 1][0], ar[i3 - 1][1] - ar[i3 - 1][0], ar[i3 - 1][2])
    assert prev3 == PREV48B68, "prev-A @0x48b38 len43 text exact (derived actuals)"
    gap3 = 0x48B68 - prev3[0]
    assert gap3 == 48, "gap 0x48b68-prev-start=48B exact plainly"
    print(f"  POWERLVLNOREG @{hex(POWERLVLNOREG[0])} len={POWERLVLNOREG[1]} {POWERLVLNOREG[2]!r}; next@{hex(ar[i3+1][0])} YES plainly")
    print(f"  PREV48B68 @{hex(prev3[0])} {prev3[2][:60]!r} (<=60c log); gap=0x48b68-{hex(prev3[0])}={gap3}B plainly")
    print("TASK4 CmResourceTypeInterrupt CS run-census whole sys (expect>=1 candidate plainly — actuals stated) + @0x493a0 membership:")
    cm = find(sd, "CmResourceTypeInterrupt")
    assert [s for s, _, _ in cm] == [0x493A0] and len(cm) == 1, "CmResInt x1 exact (expect>=1 CONFIRMED plainly)"
    memb = any(s == 0x493A0 for s, _, _ in cm)
    assert memb, "@0x493a0 membership YES plainly"
    print(f"  CMRESINT count={len(cm)} offsets {[hex(s) for s, _, _ in cm]}; @0x493a0 membership=YES plainly")
    print("TASK5 'starting power level' CS run-census whole sys (derive actuals; set/no-registry subset numbers only): count + offsets <=5 log:")
    pl = find(sd, "starting power level")
    assert [s for s, _, _ in pl] == POWERLVL_OFFS and len(pl) == 2, "powerlvl x2 offsets exact (derived actuals plainly)"
    assert 0x48B38 in POWERLVL_OFFS and 0x48B68 in POWERLVL_OFFS, "set/no-registry rows subset statement (numbers only)"
    print(f"  POWERLVL count={len(pl)} offsets {[hex(s) for s, _, _ in pl]} plainly (set/no-registry subset numbers only)")
    print("TASK6 FUZZ rng=random.Random(0xB8D) mutated big-slice copies x12 (6 trunc + 6 flip, hot rows incl 0x48b40-0x48b70 + 0x49390-0x493e0) -> coex extractor, bounded <=25:")
    buf = sd[SL_LO:SL_HI]
    base = len(coex_runs(buf))
    assert base == 19, f"slice baseline [coex] x19 verbatim {base}"
    rng = random.Random(0xB8D); cases = []
    hot = [o - SL_LO for o in (0x48B38, 0x48B68, 0x48B98, 0x49378, 0x493A0, 0x493F0)]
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
    print(f"live OK: {VERDICT}; row493a0 agree pctd4 next gap80, powerlvl prev gap48, cmresint1, powerlvl2")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed.txt").write_text("mutated: coex-count expectation 19->20\n")
            check_live(flip_first=True)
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
