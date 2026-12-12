#!/usr/bin/env python3
"""BLUETOOTHLANE123 harness: row@0x49938 FULL + prev@0x48540 neighbors + PowerCfgFineTune recheck + RegClientRPE census + fuzz (stdlib).

Basis quoted from lane122 (scripts/test-bluetoothlane122.py): maximal A-runs>=6 lane9 basis in
qcbtfmuart7150.sys; [coex] exact-substring census x19 whole sys; leading-star regex \\[coex\\](\\*+)
(lane36 basis). Methods: CS substring containment whole sys; neighbors = adjacent maximal A-runs
in file order; gaps = start-offset arithmetic.
Seed: --seed flips coex-count 19->20 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane123/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane123"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE123-SYSOK-COEX19-REGCLIENTRPE3-ROW49938-FUZZ12"
STARS_LANE122 = [10, 10, 5, 11, 13, 14, 9, 9, 8, 10, 8, 10, 10, 13, 13, 12, 12, 5, 12]
ROW49938 = (0x49938, 49, "register client with RPE sucessfully, status: %X.")
NEXT49938 = (0x49970, 40, "RPE driver is not available, status: %X.")
PREV48560 = (0x48540, 26, "PowerCfgPowerClass = 0x%X.")
POWERCFGFINE = (0x48560, 29, "PowerCfgPowerFineTune = 0x%X.")
REG_OFFS = [0x49938, 0x499A0, 0x49AB8]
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
    assert [s for s, _, _ in coex] == COEX19_OFFS, "coex19 offsets exact MATCH lane122 (no drift)"
    stars = [stars_of(t) for _, _, t in coex]
    assert stars == STARS_LANE122 and sum(stars) == 194, "star list/sum MATCH lane122 (no drift)"
    print(f"  COEX19 count={len(coex)} offsets+star-list MATCH lane122 (no drift); star-sum=194")
    print("TASK2 row@0x49938 FULL vs lane122 next-token (agree plainly) + prev==row@49918 plainly + '%X' count + next-A (<=60c log+brief) + gap:")
    idx2 = [j for j, r in enumerate(ar) if r[0] == 0x49938]
    assert len(idx2) == 1, "row@0x49938 x1 exact"
    i2 = idx2[0]
    assert (ar[i2][0], ar[i2][1] - ar[i2][0], ar[i2][2]) == ROW49938, "row@0x49938 offset/len49/text AGREE lane122 plainly (no drift)"
    assert ar[i2 - 1][0] == 0x49918, "prev==row@0x49918 recheck YES plainly"
    t2 = ar[i2][2]
    assert t2.count("%X") == 1, "'%X' count x1 exact plainly (derived actuals)"
    nxt2 = (ar[i2 + 1][0], ar[i2 + 1][1] - ar[i2 + 1][0], ar[i2 + 1][2])
    assert nxt2 == NEXT49938, "next-A @0x49970 len40 text exact (derived actuals)"
    gap2 = nxt2[0] - 0x49938
    assert gap2 == 56, "gap next-start minus 0x49938 = 56B exact plainly"
    print(f"  ROW49938 @{hex(ar[i2][0])} len={ROW49938[1]} pctX-count={t2.count('%X')} {t2!r} (<=80c) AGREE plainly; prev@{hex(ar[i2-1][0])} YES plainly")
    print(f"  NEXT49938 @{hex(nxt2[0])} {nxt2[2][:60]!r} (<=60c); gap=0x49970-0x49938={gap2}B plainly")
    print("TASK3 prev-of-48560: maximal A-run>=6 immediately before @0x48560 offset/len + FULL (<=80c log; brief <=60c) + gap + next==PowerCfgFineTune recheck:")
    idx3 = [j for j, r in enumerate(ar) if r[0] == 0x48560]
    assert len(idx3) == 1, "row@0x48560 x1 exact"
    j3 = idx3[0]
    prev3 = (ar[j3 - 1][0], ar[j3 - 1][1] - ar[j3 - 1][0], ar[j3 - 1][2])
    assert prev3 == PREV48560, "prev-of-48560 @0x48540 len26 text exact (derived actuals)"
    gap3 = 0x48560 - prev3[0]
    assert gap3 == 32, "gap 0x48560-prev-start=32B exact plainly"
    assert ar[j3][0] == 0x48560, "next==PowerCfgFineTune@0x48560 recheck YES plainly"
    print(f"  PREV48560 @{hex(prev3[0])} len={prev3[1]} gap={gap3}B {prev3[2]!r} (<=80c log; <=60c brief); next==PowerCfgFineTune@0x48560 YES plainly")
    print("TASK4 PowerCfgFineTune row recheck len29 (numbers only) + next==RandomBTAddr@48580 recheck + gap (0x48580 basis):")
    assert (ar[j3][0], ar[j3][1] - ar[j3][0], ar[j3][2]) == POWERCFGFINE, "PowerCfgFineTune @0x48560 len29/text exact MATCH lane122 plainly (no drift)"
    assert ar[j3 + 1][0] == 0x48580, "next==RandomBTAddr@0x48580 recheck YES plainly"
    gap4 = ar[j3 + 1][0] - 0x48560
    assert gap4 == 32, "gap 0x48580-0x48560=32B exact plainly (lane122 basis CONFIRMED)"
    print(f"  POWERCFGFINE @{hex(POWERCFGFINE[0])} len={POWERCFGFINE[1]} (numbers only; lane122 token actuals stated); next@{hex(ar[j3+1][0])} YES plainly; gap=0x48580-0x48560={gap4}B plainly")
    print("TASK5 register client with RPE CS run-census whole sys (expect1 candidate plainly — actuals stated) + @0x49938 membership:")
    rc = find(sd, "register client with RPE")
    assert [s for s, _, _ in rc] == REG_OFFS and len(rc) == 3, "RegClientRPE x3 offsets exact (DRIFT vs expect1 candidate plainly)"
    memb = any(s == 0x49938 for s, _, _ in rc)
    assert memb, "@0x49938 membership YES plainly"
    print(f"  REGCLIENTRPE count={len(rc)} offsets {[hex(s) for s, _, _ in rc]}; @0x49938 membership=YES plainly")
    print("TASK6 FUZZ rng=random.Random(0xBAF) mutated big-slice copies x12 (6 trunc + 6 flip, hot rows incl 0x48540-0x48560 + 0x49918-0x49940) -> coex extractor, bounded <=25:")
    buf = sd[SL_LO:SL_HI]
    base = len(coex_runs(buf))
    assert base == 19, f"slice baseline [coex] x19 verbatim {base}"
    rng = random.Random(0xBAF); cases = []
    hot = [o - SL_LO for o in (0x48540, 0x48560, 0x48580, 0x49918, 0x49938, 0x49970)]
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
    print(f"live OK: {VERDICT}; row49938 agree pctX1 next gap56, prev48560 gap32, powercfgfine next gap32, regclientrpe3 drift")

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
