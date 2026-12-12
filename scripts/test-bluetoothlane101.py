#!/usr/bin/env python3
"""BLUETOOTHLANE101 harness: row@0x49600 FULL + MACResponse@0x489c0 FULL + FdoIdle census + MACRespHead census + fuzz (stdlib).

Basis quoted from lane100 (scripts/test-bluetoothlane100.py): maximal A-runs>=6 lane9 basis in
qcbtfmuart7150.sys; [coex] exact-substring census x19 whole sys; leading-star regex \\[coex\\](\\*+)
(lane36 basis). Methods: CS substring containment whole sys; neighbors = adjacent maximal A-runs
in file order; gaps = start-offset arithmetic.
Seed: --seed flips coex-count 19->20 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane101/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane101"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE101-SYSOK-COEX19-FDOIDLE2-MACRESPHEAD1-FUZZ12"
STARS_LANE100 = [10, 10, 5, 11, 13, 14, 9, 9, 8, 10, 8, 10, 10, 13, 13, 12, 12, 5, 12]
ROW49600 = (0x49600, 19, "+FdoSetIdleSettings")
NEXT49600 = (0x49618, 19, "-FdoSetIdleSettings")
MACRESP = (0x489C0, 121, "MAC Response: ReturnStatus=0x%x, ExpectedBufferSize=0x%x, REQRESP_DATA buffer size=0x%x, [0x%x 0x%x 0x%x 0x%x 0x%x 0x%x ]")
PREV489C0 = (0x48970, 31, "NVMTAG83 Responsestatus = 0x%x!")
FDOIDLE_OFFS = [0x49600, 0x49618]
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
    assert [s for s, _, _ in coex] == COEX19_OFFS, "coex19 offsets exact MATCH lane100 (no drift)"
    stars = [stars_of(t) for _, _, t in coex]
    assert stars == STARS_LANE100 and sum(stars) == 194, "star list/sum MATCH lane100 (no drift)"
    print(f"  COEX19 count={len(coex)} offsets+star-list MATCH lane100 (no drift); star-sum=194")
    print("TASK2 row@0x49600 FULL vs lane100 next-token (agree plainly) + prev==row@495e0 plainly + next-A (<=60c log+brief) + gap:")
    idx2 = [j for j, r in enumerate(ar) if r[0] == 0x49600]
    assert len(idx2) == 1, "row@0x49600 x1 exact"
    i2 = idx2[0]
    assert (ar[i2][0], ar[i2][1] - ar[i2][0], ar[i2][2]) == ROW49600, "row@0x49600 offset/len19/text AGREE lane100 plainly (no drift)"
    assert ar[i2 - 1][0] == 0x495E0, "prev==row@0x495e0 recheck YES plainly"
    nxt2 = (ar[i2 + 1][0], ar[i2 + 1][1] - ar[i2 + 1][0], ar[i2 + 1][2])
    assert nxt2 == NEXT49600, "next-A @0x49618 len19 text exact (derived actuals)"
    gap2 = nxt2[0] - 0x49600
    assert gap2 == 24, "gap next-start minus 0x49600 = 24B exact plainly"
    print(f"  ROW49600 @{hex(ar[i2][0])} len={ROW49600[1]} {ROW49600[2]!r} (<=60c) AGREE plainly; prev@{hex(ar[i2-1][0])} YES plainly")
    print(f"  NEXT49600 @{hex(nxt2[0])} {nxt2[2][:60]!r} (<=60c); gap=0x49618-0x49600={gap2}B plainly")
    print("TASK3 MACResponse@0x489c0 len121 FULL recheck (log FULL; brief <=100c head, lane100 head reconcile) + next==MACrow@48a40 plainly + '%x' count + prev-A (<=60c log) + gap:")
    idx3 = [j for j, r in enumerate(ar) if r[0] == 0x489C0]
    assert len(idx3) == 1, "MACResponse row x1 exact (drift headline)"
    i3 = idx3[0]
    assert (ar[i3][0], ar[i3][1] - ar[i3][0], ar[i3][2]) == MACRESP, "MACResponse @0x489c0 len121/FULL text exact MATCH lane100 head plainly (no drift)"
    t3 = ar[i3][2]
    assert t3.count("%x") == 9, "'%x' count x9 exact plainly (derived actuals)"
    assert ar[i3 + 1][0] == 0x48A40, "next==MACrow@0x48a40 recheck YES plainly"
    prev3 = (ar[i3 - 1][0], ar[i3 - 1][1] - ar[i3 - 1][0], ar[i3 - 1][2])
    assert prev3 == PREV489C0, "prev-A @0x48970 len31 text exact (derived actuals)"
    gap3 = 0x489C0 - prev3[0]
    assert gap3 == 80, "gap 0x489c0-prev-start=80B exact plainly"
    print(f"  MACRESP @{hex(MACRESP[0])} len={MACRESP[1]} pctx-count={t3.count('%x')} {t3!r} (FULL log; brief <=100c head {t3[:100]!r}; lane100 <=60c head {t3[:60]!r} reconcile AGREE); next@{hex(ar[i3+1][0])} YES plainly")
    print(f"  PREV489C0 @{hex(prev3[0])} {prev3[2][:60]!r} (<=60c log); gap=0x489c0-{hex(prev3[0])}={gap3}B plainly")
    print("TASK4 FdoSetIdleSettings CS run-census whole sys (derive actuals) + offsets<=5 log + @0x49600 membership:")
    fi = find(sd, "FdoSetIdleSettings")
    assert [s for s, _, _ in fi] == FDOIDLE_OFFS and len(fi) == 2, "FdoIdle x2 offsets exact (derived actuals plainly: +/- pair)"
    memb = any(s == 0x49600 for s, _, _ in fi)
    assert memb, "@0x49600 membership YES plainly"
    print(f"  FDOIDLE count={len(fi)} offsets {[hex(s) for s, _, _ in fi]}; @0x49600 membership=YES plainly")
    print("TASK5 'MAC Response: ReturnStatus' CS run-census whole sys (expect1 candidate plainly — actuals stated) + @0x489c0 membership (numbers only):")
    mh = find(sd, "MAC Response: ReturnStatus")
    assert [s for s, _, _ in mh] == [0x489C0] and len(mh) == 1, "MACRespHead x1 exact (expect1 CONFIRMED)"
    memb5 = any(s == 0x489C0 for s, _, _ in mh)
    assert memb5, "@0x489c0 membership YES (numbers only)"
    print(f"  MACRESPHEAD count={len(mh)} offsets {[hex(s) for s, _, _ in mh]}; @0x489c0 membership=YES (numbers only)")
    print("TASK6 FUZZ rng=random.Random(0xB99) mutated big-slice copies x12 (6 trunc + 6 flip, hot rows incl 0x489a0-0x489f0 + 0x495e0-0x49620) -> coex extractor, bounded <=25:")
    buf = sd[SL_LO:SL_HI]
    base = len(coex_runs(buf))
    assert base == 19, f"slice baseline [coex] x19 verbatim {base}"
    rng = random.Random(0xB99); cases = []
    hot = [o - SL_LO for o in (0x48970, 0x489C0, 0x48A40, 0x495E0, 0x49600, 0x49618)]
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
    print(f"live OK: {VERDICT}; row49600 agree next gap24, macresp pctx9 prev gap80, fdoidle2, macresphead1")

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
