#!/usr/bin/env python3
"""BLUETOOTHLANE78 harness: row@0x491f8 FULL + dpp-data@0x48cc0 neighbors + minus/plus Disarm censuses + fuzz (stdlib).

Basis quoted from lane77 (scripts/test-bluetoothlane77.py): maximal A-runs>=6 lane9 basis in
qcbtfmuart7150.sys; [coex] exact-substring census x19 whole sys; leading-star regex \\[coex\\](\\*+)
(lane36 basis). Methods: CS substring containment whole sys; neighbors = adjacent maximal A-runs
in file order; gaps = start-offset arithmetic.
Seed: --seed flips coex-count 19->20 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane78/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane78"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE78-SYSOK-COEX19-MINUSDISARM1-PLUS1-FUZZ12"
STARS_LANE77 = [10, 10, 5, 11, 13, 14, 9, 9, 8, 10, 8, 10, 10, 13, 13, 12, 12, 5, 12]
ROW491F8 = (0x491F8, 23, "-FdoEvtDeviceDisarmWake")
NEXT491F8 = (0x49210, 20, "+FdoEvtDeviceArmWake")
DPPDATA = (0x48CC0, 56, "dpp data:  dppReadResult=0x%x. tagNum=0x%x, tagLen=0x%x.")
PREV48CC0 = (0x48C90, 46, "no registry to change starting power fine tune")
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
    assert [s for s, _, _ in coex] == COEX19_OFFS, "coex19 offsets exact MATCH lane77 (no drift)"
    stars = [stars_of(t) for _, _, t in coex]
    assert stars == STARS_LANE77 and sum(stars) == 194, "star list/sum MATCH lane77 (no drift)"
    print(f"  COEX19 count={len(coex)} offsets+star-list MATCH lane77 (no drift); star-sum=194")
    # Task 2: row@0x491f8 FULL
    print("TASK2 row@0x491f8 FULL vs lane77 next-token (agree plainly) + prev==row@491e0 plainly + next-A (<=60c log+brief) + gap:")
    idx2 = [j for j, r in enumerate(ar) if r[0] == 0x491F8]
    assert len(idx2) == 1, "row@0x491f8 x1 exact"
    i2 = idx2[0]
    assert (ar[i2][0], ar[i2][1] - ar[i2][0], ar[i2][2]) == ROW491F8, "row@0x491f8 offset/len23/text AGREE lane77 plainly (no drift)"
    assert ar[i2 - 1][0] == 0x491E0, "prev==row@0x491e0 recheck YES plainly"
    nxt2 = (ar[i2 + 1][0], ar[i2 + 1][1] - ar[i2 + 1][0], ar[i2 + 1][2])
    assert nxt2 == NEXT491F8, "next-A @0x49210 len20 text exact (derived actuals)"
    gap2 = nxt2[0] - 0x491F8
    assert gap2 == 24, "gap next-start minus 0x491f8 = 24B exact plainly"
    print(f"  ROW491F8 @{hex(ar[i2][0])} len={ROW491F8[1]} {ROW491F8[2]!r} (<=60c) AGREE plainly; prev@{hex(ar[i2-1][0])} YES plainly")
    print(f"  NEXT491F8 @{hex(nxt2[0])} {nxt2[2][:60]!r} (<=60c); gap=0x49210-0x491f8={gap2}B plainly")
    # Task 3: dpp-data row + neighbors
    print("TASK3 dpp-data@0x48cc0: len/text FULL log (brief <=100c) + next==DppData36@48d00 plainly + '%x' count + double-space x1 (numbers only) + prev-A + gap:")
    idx3 = [j for j, r in enumerate(ar) if r[0] == 0x48CC0]
    assert len(idx3) == 1, "dpp-data row x1 exact"
    i3 = idx3[0]
    assert (ar[i3][0], ar[i3][1] - ar[i3][0], ar[i3][2]) == DPPDATA, "dpp-data offset/len56/text exact (derived actuals)"
    t3 = ar[i3][2]
    assert t3.count("%x") == 3, "'%x' count x3 exact plainly"
    assert t3.count("  ") == 1, "double-space substring x1 exact plainly (numbers only)"
    assert ar[i3 + 1][0] == 0x48D00, "next==DppData36@0x48d00 recheck YES plainly"
    prev3 = (ar[i3 - 1][0], ar[i3 - 1][1] - ar[i3 - 1][0], ar[i3 - 1][2])
    assert prev3 == PREV48CC0, "prev-A @0x48c90 len46 text exact (derived actuals)"
    gap3 = 0x48CC0 - prev3[0]
    assert gap3 == 48, "gap 0x48cc0-prev-start=48B exact plainly"
    print(f"  DPPDATA @{hex(DPPDATA[0])} len={DPPDATA[1]} pctx-count=3 dblsp-count=1 {DPPDATA[2]!r} (FULL log; <=100c brief); next@{hex(ar[i3+1][0])} YES plainly")
    print(f"  PREV48CC0 @{hex(prev3[0])} {prev3[2][:60]!r} (<=60c log); gap=0x48cc0-{hex(prev3[0])}={gap3}B plainly")
    # Task 4: -FdoEvtDeviceDisarmWake census
    print("TASK4 -FdoEvtDeviceDisarmWake CS run-census whole sys (expect1 candidate plainly — actuals stated) + @0x491f8 membership:")
    md = find(sd, "-FdoEvtDeviceDisarmWake")
    assert [s for s, _, _ in md] == [0x491F8] and len(md) == 1, "-FdoDisarm x1 exact (expect1 CONFIRMED)"
    memb = any(s == 0x491F8 for s, _, _ in md)
    assert memb, "@0x491f8 membership YES plainly"
    print(f"  MINUSDISARM count={len(md)} offsets {[hex(s) for s, _, _ in md]}; @0x491f8 membership=YES plainly")
    # Task 5: +FdoEvtDeviceDisarmWake census
    print("TASK5 +FdoEvtDeviceDisarmWake CS run-census whole sys (expect1 candidate plainly — actuals stated): count + offset log:")
    pd = find(sd, "+FdoEvtDeviceDisarmWake")
    assert [s for s, _, _ in pd] == [0x491E0] and len(pd) == 1, "+FdoDisarm x1 exact (expect1 CONFIRMED)"
    print(f"  PLUSDISARM count={len(pd)} offsets {[hex(s) for s, _, _ in pd]} plainly")
    # Task 6: fuzz
    print("TASK6 FUZZ rng=random.Random(0xB82) mutated big-slice copies x12 (6 trunc + 6 flip, hot rows incl 0x48cb0-0x48cd0 + 0x491e0-0x49230) -> coex extractor, bounded <=25:")
    buf = sd[SL_LO:SL_HI]
    base = len(coex_runs(buf))
    assert base == 19, f"slice baseline [coex] x19 verbatim {base}"
    rng = random.Random(0xB82); cases = []
    hot = [o - SL_LO for o in (0x48C90, 0x48CC0, 0x48D00, 0x491E0, 0x491F8, 0x49210)]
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
    print(f"live OK: {VERDICT}; row491f8 agree next gap24, dppdata pctx3 dblsp1 prev gap48, minusdisarm1, plusdisarm1")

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
