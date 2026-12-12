#!/usr/bin/env python3
"""BLUETOOTHLANE214 harness: row@0x4a798 FULL + prev@0x46F30 neighbors + FAILCLEAR recheck + StatusPctx census + fuzz (stdlib).

Basis quoted from lane213 (scripts/test-bluetoothlane213.py): maximal A-runs>=6 lane9 basis in
qcbtfmuart7150.sys; [coex] exact-substring census x19 whole sys; leading-star regex \\[coex\\](\\*+)
(lane36 basis). Methods: CS substring containment whole sys; neighbors = adjacent maximal A-runs
in file order; gaps = start-offset arithmetic.
Seed: --seed flips coex-count 19->20 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane214/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane214"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE214-SYSOK-COEX19-STATUSPCTX4-ROW4A798-FUZZ12"
STARS_LANE213 = [10, 10, 5, 11, 13, 14, 9, 9, 8, 10, 8, 10, 10, 13, 13, 12, 12, 5, 12]
ROW4A798 = (0x4A798, 13, "status = 0x%X")
NEXT4A798 = (0x4A7A8, 30, "-FdoDevConfigHighBaudRate_rome")
PREV46F48 = (0x46F30, 22, "UART modem status: %X.")
FAILCLEAR = (0x46F48, 45, "Failed to clear UART RTS signal, error = %8X.")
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
    assert [s for s, _, _ in coex] == COEX19_OFFS, "coex19 offsets exact MATCH lane213 (no drift)"
    stars = [stars_of(t) for _, _, t in coex]
    assert stars == STARS_LANE213 and sum(stars) == 194, "star list/sum MATCH lane213 (no drift)"
    print(f"  COEX19 count={len(coex)} offsets+star-list MATCH lane213 (no drift); star-sum=194")
    print("TASK2 row@0x4a798 FULL vs lane213 next-token (agree plainly) + prev==row@4a770 plainly + '%X'/'%x'/'%d'/'%p' counts each plainly + next-A (<=60c log+brief) + gap:")
    idx2 = [j for j, r in enumerate(ar) if r[0] == 0x4A798]
    assert len(idx2) == 1, "row@0x4a798 x1 exact"
    i2 = idx2[0]
    assert (ar[i2][0], ar[i2][1] - ar[i2][0], ar[i2][2]) == ROW4A798, "row@0x4a798 offset/len13/text AGREE lane213 plainly (no drift)"
    assert ar[i2 - 1][0] == 0x4A770, "prev==row@0x4a770 recheck YES plainly"
    t2 = ar[i2][2]
    assert t2.count("%X") == 1 and t2.count("%x") == 0 and t2.count("%d") == 0 and t2.count("%p") == 0, "'%X' x1 + '%x' x0 + '%d' x0 + '%p' x0 exact plainly (each form stated, derived actuals)"
    nxt2 = (ar[i2 + 1][0], ar[i2 + 1][1] - ar[i2 + 1][0], ar[i2 + 1][2])
    assert nxt2 == NEXT4A798, "next-A @0x4a7a8 len30 text exact (derived actuals)"
    gap2 = nxt2[0] - 0x4A798
    assert gap2 == 16, "gap next-start minus 0x4a798 = 16B exact plainly"
    print(f"  ROW4A798 @{hex(ar[i2][0])} len={ROW4A798[1]} pctX-count={t2.count('%X')} pctx-count={t2.count('%x')} pctd-count={t2.count('%d')} pctp-count={t2.count('%p')} {t2!r} (<=80c) AGREE plainly; prev@{hex(ar[i2-1][0])} YES plainly")
    print(f"  NEXT4A798 @{hex(nxt2[0])} {nxt2[2][:60]!r} (<=60c); gap=0x4a7a8-0x4a798={gap2}B plainly")
    print("TASK3 prev-of-46f48: maximal A-run>=6 immediately before @0x46F48 offset/len + FULL (<=80c log; brief <=60c) + gap + next==FailClear recheck:")
    idx3 = [j for j, r in enumerate(ar) if r[0] == 0x46F48]
    assert len(idx3) == 1, "row@0x46F48 x1 exact"
    j3 = idx3[0]
    prev3 = (ar[j3 - 1][0], ar[j3 - 1][1] - ar[j3 - 1][0], ar[j3 - 1][2])
    assert prev3 == PREV46F48, "prev-of-46f48 @0x46F30 len22 text exact (derived actuals)"
    gap3 = 0x46F48 - prev3[0]
    assert gap3 == 24, "gap 0x46F48-prev-start=24B exact plainly"
    assert ar[j3][0] == 0x46F48, "next==FailClear@0x46F48 recheck YES plainly"
    print(f"  PREV46F48 @{hex(prev3[0])} len={prev3[1]} gap={gap3}B {prev3[2]!r} (<=80c log; <=60c brief); next==FailClear@0x46F48 YES plainly")
    print("TASK4 FailClear row recheck len45 (numbers only) + next==gcqrts@46f78 recheck + gap (0x46f78 basis):")
    assert (ar[j3][0], ar[j3][1] - ar[j3][0], ar[j3][2]) == FAILCLEAR, "FAILCLEAR @0x46F48 len45/text exact MATCH lane213 plainly (no drift)"
    assert ar[j3 + 1][0] == 0x46F78, "next==ProbingUART@0x46F78 recheck YES plainly"
    gap4 = ar[j3 + 1][0] - 0x46F48
    assert gap4 == 48, "gap 0x46F78-0x46F48=48B exact plainly (lane213 basis CONFIRMED)"
    print(f"  FAILCLEAR @{hex(FAILCLEAR[0])} len={FAILCLEAR[1]} (numbers only; lane213 token actuals stated); next@{hex(ar[j3+1][0])} YES plainly; gap=0x46F78-0x46F48={gap4}B plainly")
    print("TASK5 status = 0x%X CS run-census whole sys (derive actuals only) + @0x4a798 membership:")
    ti = find(sd, "status = 0x%X")
    assert [s for s, _, _ in ti] == [0x4A798, 0x4A8A0, 0x4A8C8, 0x4AC88] and len(ti) == 4, "StatusPctx x4 exact plainly (derive actuals only)"
    memb = any(s == 0x4A798 for s, _, _ in ti)
    assert memb, "@0x4a798 membership YES plainly"
    print(f"  STATUSPCTX count={len(ti)} offsets {[hex(s) for s, _, _ in ti]}; @0x4a798 membership=YES plainly")
    print("TASK6 FUZZ rng=random.Random(0xBC56) mutated big-slice copies x12 (6 trunc + 6 flip, hot rows incl 0x46f28-0x46f48 + 0x4a778-0x4a7c8) -> coex extractor, bounded <=25:")
    buf = sd[SL_LO:SL_HI]
    base = len(coex_runs(buf))
    assert base == 19, f"slice baseline [coex] x19 verbatim {base}"
    rng = random.Random(0xBC56); cases = []
    hot = [o - SL_LO for o in (0x46F30, 0x46F48, 0x46F78, 0x4A770, 0x4A798, 0x4A7A8)]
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
    print(f"live OK: {VERDICT}; row4a798 agree pctX1 pctx0 pctd0 pctp0 next gap16, prev46f48 gap24, failclear next gap48, statuspctx4")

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
