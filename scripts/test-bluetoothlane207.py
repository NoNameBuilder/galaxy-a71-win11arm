#!/usr/bin/env python3
"""BLUETOOTHLANE207 harness: row@0x4a688 FULL + prev@0x47068 neighbors + ProbingUART recheck + TagValuePct census + fuzz (stdlib).

Basis quoted from lane206 (scripts/test-bluetoothlane206.py): maximal A-runs>=6 lane9 basis in
qcbtfmuart7150.sys; [coex] exact-substring census x19 whole sys; leading-star regex \\[coex\\](\\*+)
(lane36 basis). Methods: CS substring containment whole sys; neighbors = adjacent maximal A-runs
in file order; gaps = start-offset arithmetic.
Seed: --seed flips coex-count 19->20 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane207/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane207"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE207-SYSOK-COEX19-TAGVALUEPCT1-ROW4A688-FUZZ12"
STARS_LANE206 = [10, 10, 5, 11, 13, 14, 9, 9, 8, 10, 8, 10, 10, 13, 13, 12, 12, 5, 12]
ROW4A688 = (0x4A688, 15, "TagValue = 0x%X")
NEXT4A688 = (0x4A6A0, 33, "NVM download failed, status = %8X")
PREV47088 = (0x47068, 24, "qca_uart_get_comm_status")
PROBINGUART = (0x47088, 31, "Probing for UART port status...")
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
    assert [s for s, _, _ in coex] == COEX19_OFFS, "coex19 offsets exact MATCH lane206 (no drift)"
    stars = [stars_of(t) for _, _, t in coex]
    assert stars == STARS_LANE206 and sum(stars) == 194, "star list/sum MATCH lane206 (no drift)"
    print(f"  COEX19 count={len(coex)} offsets+star-list MATCH lane206 (no drift); star-sum=194")
    print("TASK2 row@0x4a688 FULL vs lane206 next-token (agree plainly) + prev==row@4a668 plainly + '%X'/'%x'/'%d'/'%p' counts each plainly + next-A (<=60c log+brief) + gap:")
    idx2 = [j for j, r in enumerate(ar) if r[0] == 0x4A688]
    assert len(idx2) == 1, "row@0x4a688 x1 exact"
    i2 = idx2[0]
    assert (ar[i2][0], ar[i2][1] - ar[i2][0], ar[i2][2]) == ROW4A688, "row@0x4a688 offset/len15/text AGREE lane206 plainly (no drift)"
    assert ar[i2 - 1][0] == 0x4A668, "prev==row@0x4a668 recheck YES plainly"
    t2 = ar[i2][2]
    assert t2.count("%X") == 1 and t2.count("%x") == 0 and t2.count("%d") == 0 and t2.count("%p") == 0, "'%X' x1 + '%x' x0 + '%d' x0 + '%p' x0 exact plainly (each form stated, derived actuals)"
    nxt2 = (ar[i2 + 1][0], ar[i2 + 1][1] - ar[i2 + 1][0], ar[i2 + 1][2])
    assert nxt2 == NEXT4A688, "next-A @0x4a6a0 len33 text exact (derived actuals)"
    gap2 = nxt2[0] - 0x4A688
    assert gap2 == 24, "gap next-start minus 0x4a688 = 24B exact plainly"
    print(f"  ROW4A688 @{hex(ar[i2][0])} len={ROW4A688[1]} pctX-count={t2.count('%X')} pctx-count={t2.count('%x')} pctd-count={t2.count('%d')} pctp-count={t2.count('%p')} {t2!r} (<=80c) AGREE plainly; prev@{hex(ar[i2-1][0])} YES plainly")
    print(f"  NEXT4A688 @{hex(nxt2[0])} {nxt2[2][:60]!r} (<=60c); gap=0x4a6a0-0x4a688={gap2}B plainly")
    print("TASK3 prev-of-47088: maximal A-run>=6 immediately before @0x47088 offset/len + FULL (<=80c log; brief <=60c) + gap + next==ProbingUART recheck:")
    idx3 = [j for j, r in enumerate(ar) if r[0] == 0x47088]
    assert len(idx3) == 1, "row@0x47088 x1 exact"
    j3 = idx3[0]
    prev3 = (ar[j3 - 1][0], ar[j3 - 1][1] - ar[j3 - 1][0], ar[j3 - 1][2])
    assert prev3 == PREV47088, "prev-of-47088 @0x47068 len24 text exact (derived actuals)"
    gap3 = 0x47088 - prev3[0]
    assert gap3 == 32, "gap 0x47088-prev-start=32B exact plainly"
    assert ar[j3][0] == 0x47088, "next==ProbingUART@0x47088 recheck YES plainly"
    print(f"  PREV47088 @{hex(prev3[0])} len={prev3[1]} gap={gap3}B {prev3[2]!r} (<=80c log; <=60c brief); next==ProbingUART@0x47088 YES plainly")
    print("TASK4 ProbingUART row recheck len31 (numbers only) + next==bthci@470b0 recheck + gap (0x470b0 basis):")
    assert (ar[j3][0], ar[j3][1] - ar[j3][0], ar[j3][2]) == PROBINGUART, "ProbingUART @0x47088 len31/text exact MATCH lane206 plainly (no drift)"
    assert ar[j3 + 1][0] == 0x470B0, "next==bthci@0x470b0 recheck YES plainly"
    gap4 = ar[j3 + 1][0] - 0x47088
    assert gap4 == 40, "gap 0x470b0-0x47088=40B exact plainly (lane206 basis CONFIRMED)"
    print(f"  PROBINGUART @{hex(PROBINGUART[0])} len={PROBINGUART[1]} (numbers only; lane206 token actuals stated); next@{hex(ar[j3+1][0])} YES plainly; gap=0x470b0-0x47088={gap4}B plainly")
    print("TASK5 TagValue = 0x%X CS run-census whole sys (derive actuals only) + @0x4a688 membership:")
    ti = find(sd, "TagValue = 0x%X")
    assert [s for s, _, _ in ti] == [0x4A688] and len(ti) == 1, "TagValuePct x1 exact plainly (derive actuals only)"
    memb = any(s == 0x4A688 for s, _, _ in ti)
    assert memb, "@0x4a688 membership YES plainly"
    print(f"  TAGVALUEPCT count={len(ti)} offsets {[hex(s) for s, _, _ in ti]}; @0x4a688 membership=YES plainly")
    print("TASK6 FUZZ rng=random.Random(0xBC4F) mutated big-slice copies x12 (6 trunc + 6 flip, hot rows incl 0x47068-0x47088 + 0x4a668-0x4a6b8) -> coex extractor, bounded <=25:")
    buf = sd[SL_LO:SL_HI]
    base = len(coex_runs(buf))
    assert base == 19, f"slice baseline [coex] x19 verbatim {base}"
    rng = random.Random(0xBC4F); cases = []
    hot = [o - SL_LO for o in (0x47068, 0x47088, 0x470B0, 0x4A668, 0x4A688, 0x4A6A0)]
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
    print(f"live OK: {VERDICT}; row4a688 agree pctX1 pctx0 pctd0 pctp0 next gap24, prev47088 gap32, probing next gap40, tagvaluepct1")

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
