#!/usr/bin/env python3
"""BLUETOOTHLANE169 harness: row@0x4a1a8 FULL + prev@0x47ea8 neighbors + FailedToCreateWorkItem recheck + WaitSSR census + fuzz (stdlib).

Basis quoted from lane168 (scripts/test-bluetoothlane168.py): maximal A-runs>=6 lane9 basis in
qcbtfmuart7150.sys; [coex] exact-substring census x19 whole sys; leading-star regex \\[coex\\](\\*+)
(lane36 basis). Methods: CS substring containment whole sys; neighbors = adjacent maximal A-runs
in file order; gaps = start-offset arithmetic.
Seed: --seed flips coex-count 19->20 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane169/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane169"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE169-SYSOK-COEX19-WAITSSR1-ROW4A1A8-FUZZ12"
STARS_LANE168 = [10, 10, 5, 11, 13, 14, 9, 9, 8, 10, 8, 10, 10, 13, 13, 12, 12, 5, 12]
ROW4A1A8 = (0x4A1A8, 36, "Wait for the ssr done, status = 0x%x")
NEXT4A1A8 = (0x4A1D0, 21, "FdoDevReleaseHardware")
PREV47ED8 = (0x47EA8, 45, "Failed to create collection object, error=%X.")
FAILWORK = (0x47ED8, 37, "Failed to create work item, error=%X.")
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
    assert [s for s, _, _ in coex] == COEX19_OFFS, "coex19 offsets exact MATCH lane168 (no drift)"
    stars = [stars_of(t) for _, _, t in coex]
    assert stars == STARS_LANE168 and sum(stars) == 194, "star list/sum MATCH lane168 (no drift)"
    print(f"  COEX19 count={len(coex)} offsets+star-list MATCH lane168 (no drift); star-sum=194")
    print("TASK2 row@0x4a1a8 FULL vs lane168 next-token (agree plainly) + prev==row@4a190 plainly + '%x' count (lowercase) + next-A (<=60c log+brief) + gap:")
    idx2 = [j for j, r in enumerate(ar) if r[0] == 0x4A1A8]
    assert len(idx2) == 1, "row@0x4a1a8 x1 exact"
    i2 = idx2[0]
    assert (ar[i2][0], ar[i2][1] - ar[i2][0], ar[i2][2]) == ROW4A1A8, "row@0x4a1a8 offset/len36/text AGREE lane168 plainly (no drift)"
    assert ar[i2 - 1][0] == 0x4A190, "prev==row@0x4a190 recheck YES plainly"
    t2 = ar[i2][2]
    assert t2.count("%x") == 1, "'%x' count x1 exact plainly (lowercase needle verbatim, derived actuals)"
    nxt2 = (ar[i2 + 1][0], ar[i2 + 1][1] - ar[i2 + 1][0], ar[i2 + 1][2])
    assert nxt2 == NEXT4A1A8, "next-A @0x4a1d0 len21 text exact (derived actuals)"
    gap2 = nxt2[0] - 0x4A1A8
    assert gap2 == 40, "gap next-start minus 0x4a1a8 = 40B exact plainly"
    print(f"  ROW4A1A8 @{hex(ar[i2][0])} len={ROW4A1A8[1]} pctx-count={t2.count('%x')} {t2!r} (<=80c) AGREE plainly; prev@{hex(ar[i2-1][0])} YES plainly")
    print(f"  NEXT4A1A8 @{hex(nxt2[0])} {nxt2[2][:60]!r} (<=60c); gap=0x4a1d0-0x4a1a8={gap2}B plainly")
    print("TASK3 prev-of-47ed8: maximal A-run>=6 immediately before @0x47ed8 offset/len + FULL (<=80c log; brief <=60c) + gap + next==FailedToCreateWorkItem recheck:")
    idx3 = [j for j, r in enumerate(ar) if r[0] == 0x47ED8]
    assert len(idx3) == 1, "row@0x47ed8 x1 exact"
    j3 = idx3[0]
    prev3 = (ar[j3 - 1][0], ar[j3 - 1][1] - ar[j3 - 1][0], ar[j3 - 1][2])
    assert prev3 == PREV47ED8, "prev-of-47ed8 @0x47ea8 len45 text exact (derived actuals)"
    gap3 = 0x47ED8 - prev3[0]
    assert gap3 == 48, "gap 0x47ed8-prev-start=48B exact plainly"
    assert ar[j3][0] == 0x47ED8, "next==FailedToCreateWorkItem@0x47ed8 recheck YES plainly"
    print(f"  PREV47ED8 @{hex(prev3[0])} len={prev3[1]} gap={gap3}B {prev3[2]!r} (<=80c log; <=60c brief); next==FailedToCreateWorkItem@0x47ed8 YES plainly")
    print("TASK4 FailedToCreateWorkItem row recheck len37 (numbers only) + next==FailedToCreateAsyncObject@47f00 recheck + gap (0x47f00 basis):")
    assert (ar[j3][0], ar[j3][1] - ar[j3][0], ar[j3][2]) == FAILWORK, "FailedToCreateWorkItem @0x47ed8 len37/text exact MATCH lane168 plainly (no drift)"
    assert ar[j3 + 1][0] == 0x47F00, "next==FailedToCreateAsyncObject@0x47f00 recheck YES plainly"
    gap4 = ar[j3 + 1][0] - 0x47ED8
    assert gap4 == 40, "gap 0x47f00-0x47ed8=40B exact plainly (lane168 basis CONFIRMED)"
    print(f"  FAILWORK @{hex(FAILWORK[0])} len={FAILWORK[1]} (numbers only; lane168 token actuals stated); next@{hex(ar[j3+1][0])} YES plainly; gap=0x47f00-0x47ed8={gap4}B plainly")
    print("TASK5 Wait for the ssr done CS run-census whole sys (derive actuals only) + @0x4a1a8 membership:")
    ws = find(sd, "Wait for the ssr done")
    assert [s for s, _, _ in ws] == [0x4A1A8] and len(ws) == 1, "WaitSSR x1 exact plainly (derive actuals only)"
    memb = any(s == 0x4A1A8 for s, _, _ in ws)
    assert memb, "@0x4a1a8 membership YES plainly"
    print(f"  WAITSSR count={len(ws)} offsets {[hex(s) for s, _, _ in ws]}; @0x4a1a8 membership=YES plainly")
    print("TASK6 FUZZ rng=random.Random(0xBC29) mutated big-slice copies x12 (6 trunc + 6 flip, hot rows incl 0x47eb8-0x47ed8 + 0x4a190-0x4a1d8) -> coex extractor, bounded <=25:")
    buf = sd[SL_LO:SL_HI]
    base = len(coex_runs(buf))
    assert base == 19, f"slice baseline [coex] x19 verbatim {base}"
    rng = random.Random(0xBC29); cases = []
    hot = [o - SL_LO for o in (0x47EA8, 0x47ED8, 0x47F00, 0x4A190, 0x4A1A8, 0x4A1D0)]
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
    print(f"live OK: {VERDICT}; row4a1a8 agree pctx1 next gap40, prev47ed8 gap48, failwork next gap40, waitssr1")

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
