#!/usr/bin/env python3
"""BLUETOOTHLANE108 harness: row@0x496e8 FULL + NVMTAG36Resp@0x487c0 FULL + GotException census + NVMTAG36Head census + fuzz (stdlib).

Basis quoted from lane107 (scripts/test-bluetoothlane107.py): maximal A-runs>=6 lane9 basis in
qcbtfmuart7150.sys; [coex] exact-substring census x19 whole sys; leading-star regex \\[coex\\](\\*+)
(lane36 basis). Methods: CS substring containment whole sys; neighbors = adjacent maximal A-runs
in file order; gaps = start-offset arithmetic.
Seed: --seed flips coex-count 19->20 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane108/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane108"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE108-SYSOK-COEX19-GOTEXC1-NVMTAG36HEAD1-FUZZ12"
STARS_LANE107 = [10, 10, 5, 11, 13, 14, 9, 9, 8, 10, 8, 10, 10, 13, 13, 12, 12, 5, 12]
ROW496E8 = (0x496E8, 16, " Got exception! ")
NEXT496E8 = (0x49700, 11, "FdoSetupRPE")
NVMTAG36RESP = (0x487C0, 92, "NVMTAG36 Response: ReturnStatus=0x%x, ExpectedBufferSize=0x%x, REQRESP_DATA buffer size=0x%x")
PREV487C0 = (0x48728, 16, "WPP initialized.")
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
    assert [s for s, _, _ in coex] == COEX19_OFFS, "coex19 offsets exact MATCH lane107 (no drift)"
    stars = [stars_of(t) for _, _, t in coex]
    assert stars == STARS_LANE107 and sum(stars) == 194, "star list/sum MATCH lane107 (no drift)"
    print(f"  COEX19 count={len(coex)} offsets+star-list MATCH lane107 (no drift); star-sum=194")
    print("TASK2 row@0x496e8 FULL vs lane107 next-token (agree plainly) + prev==row@496d8 plainly + next-A (<=60c log+brief) + gap:")
    idx2 = [j for j, r in enumerate(ar) if r[0] == 0x496E8]
    assert len(idx2) == 1, "row@0x496e8 x1 exact"
    i2 = idx2[0]
    assert (ar[i2][0], ar[i2][1] - ar[i2][0], ar[i2][2]) == ROW496E8, "row@0x496e8 offset/len16/text AGREE lane107 plainly (no drift)"
    assert ar[i2 - 1][0] == 0x496D8, "prev==row@0x496d8 recheck YES plainly"
    nxt2 = (ar[i2 + 1][0], ar[i2 + 1][1] - ar[i2 + 1][0], ar[i2 + 1][2])
    assert nxt2 == NEXT496E8, "next-A @0x49700 len11 text exact (derived actuals)"
    gap2 = nxt2[0] - 0x496E8
    assert gap2 == 24, "gap next-start minus 0x496e8 = 24B exact plainly"
    print(f"  ROW496E8 @{hex(ar[i2][0])} len={ROW496E8[1]} {ROW496E8[2]!r} (<=60c) AGREE plainly; prev@{hex(ar[i2-1][0])} YES plainly")
    print(f"  NEXT496E8 @{hex(nxt2[0])} {nxt2[2][:60]!r} (<=60c); gap=0x49700-0x496e8={gap2}B plainly")
    print("TASK3 NVMTAG36Resp@0x487c0 len92 FULL recheck (log FULL; brief <=100c, lane107 head reconcile) + next==DPP_read@48820 plainly + '%x' count + prev-A (<=60c log) + gap:")
    idx3 = [j for j, r in enumerate(ar) if r[0] == 0x487C0]
    assert len(idx3) == 1, "NVMTAG36Resp row x1 exact (drift headline)"
    i3 = idx3[0]
    assert (ar[i3][0], ar[i3][1] - ar[i3][0], ar[i3][2]) == NVMTAG36RESP, "NVMTAG36Resp @0x487c0 len92/FULL text exact MATCH lane107 head plainly (no drift)"
    t3 = ar[i3][2]
    assert t3.count("%x") == 3, "'%x' count x3 exact plainly (derived actuals)"
    assert ar[i3 + 1][0] == 0x48820, "next==DPP_read@0x48820 recheck YES plainly"
    prev3 = (ar[i3 - 1][0], ar[i3 - 1][1] - ar[i3 - 1][0], ar[i3 - 1][2])
    assert prev3 == PREV487C0, "prev-A @0x48728 len16 text exact (derived actuals)"
    gap3 = 0x487C0 - prev3[0]
    assert gap3 == 152, "gap 0x487c0-prev-start=152B exact plainly"
    print(f"  NVMTAG36RESP @{hex(NVMTAG36RESP[0])} len={NVMTAG36RESP[1]} pctx-count={t3.count('%x')} {t3!r} (FULL log; brief <=100c head {t3[:100]!r}; lane107 <=60c head {t3[:60]!r} reconcile AGREE); next@{hex(ar[i3+1][0])} YES plainly")
    print(f"  PREV487C0 @{hex(prev3[0])} {prev3[2][:60]!r} (<=60c log); gap=0x487c0-{hex(prev3[0])}={gap3}B plainly")
    print("TASK4 Got exception CS run-census whole sys (derive actuals) + offsets<=5 log + @0x496e8 membership:")
    ge = find(sd, "Got exception")
    assert [s for s, _, _ in ge] == [0x496E8] and len(ge) == 1, "GotException x1 exact (derived actuals plainly)"
    memb = any(s == 0x496E8 for s, _, _ in ge)
    assert memb, "@0x496e8 membership YES plainly"
    print(f"  GOTEXC count={len(ge)} offsets {[hex(s) for s, _, _ in ge]}; @0x496e8 membership=YES plainly")
    print("TASK5 'NVMTAG36 Response: ReturnStatus' CS run-census whole sys (expect1 candidate plainly — actuals stated) + @0x487c0 membership (numbers only):")
    nh = find(sd, "NVMTAG36 Response: ReturnStatus")
    assert [s for s, _, _ in nh] == [0x487C0] and len(nh) == 1, "NVMTAG36Head x1 exact (expect1 CONFIRMED)"
    memb5 = any(s == 0x487C0 for s, _, _ in nh)
    assert memb5, "@0x487c0 membership YES (numbers only)"
    print(f"  NVMTAG36HEAD count={len(nh)} offsets {[hex(s) for s, _, _ in nh]}; @0x487c0 membership=YES (numbers only)")
    print("TASK6 FUZZ rng=random.Random(0xBA0) mutated big-slice copies x12 (6 trunc + 6 flip, hot rows incl 0x487a0-0x487d0 + 0x496d0-0x496f0) -> coex extractor, bounded <=25:")
    buf = sd[SL_LO:SL_HI]
    base = len(coex_runs(buf))
    assert base == 19, f"slice baseline [coex] x19 verbatim {base}"
    rng = random.Random(0xBA0); cases = []
    hot = [o - SL_LO for o in (0x48728, 0x487C0, 0x48820, 0x496D8, 0x496E8, 0x49700)]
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
    print(f"live OK: {VERDICT}; row496e8 agree next gap24, nvmtag36resp pctx3 prev gap152, gotexc1, nvmtag36head1")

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
