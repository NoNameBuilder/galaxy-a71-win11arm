#!/usr/bin/env python3
"""BLUETOOTHLANE193 harness: row@0x4a4f8 FULL + prev@0x47330 neighbors + Clearing recheck + ConfigHigh census + fuzz (stdlib).

Basis quoted from lane192 (scripts/test-bluetoothlane192.py): maximal A-runs>=6 lane9 basis in
qcbtfmuart7150.sys; [coex] exact-substring census x19 whole sys; leading-star regex \\[coex\\](\\*+)
(lane36 basis). Methods: CS substring containment whole sys; neighbors = adjacent maximal A-runs
in file order; gaps = start-offset arithmetic.
Seed: --seed flips coex-count 19->20 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane193/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane193"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE193-SYSOK-COEX19-CONFIGHIGH12-ROW4A4F8-FUZZ12"
STARS_LANE192 = [10, 10, 5, 11, 13, 14, 9, 9, 8, 10, 8, 10, 10, 13, 13, 12, 12, 5, 12]
ROW4A4F8 = (0x4A4F8, 24, "FdoDevConfigHighBaudRate")
NEXT4A4F8 = (0x4A518, 31, "Purge failed with status = 0x%x")
PREV47340 = (0x47330, 13, "DriverCleanup")
CLEARING = (0x47340, 35, "Clearing up debug trace settings...")
CONFIGHIGH_OFFS = [0x4A4B8, 0x4A4F8, 0x4A5C8, 0x4A730, 0x4A750, 0x4A7A8, 0x4AAD8, 0x4AB30, 0x4AB50, 0x4AB78, 0x4ABC0, 0x4ABE8]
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
    assert [s for s, _, _ in coex] == COEX19_OFFS, "coex19 offsets exact MATCH lane192 (no drift)"
    stars = [stars_of(t) for _, _, t in coex]
    assert stars == STARS_LANE192 and sum(stars) == 194, "star list/sum MATCH lane192 (no drift)"
    print(f"  COEX19 count={len(coex)} offsets+star-list MATCH lane192 (no drift); star-sum=194")
    print("TASK2 row@0x4a4f8 FULL vs lane192 next-token (agree plainly) + prev==row@4a4d8 plainly + '%X'/'%x' counts both plainly + next-A (<=60c log+brief) + gap:")
    idx2 = [j for j, r in enumerate(ar) if r[0] == 0x4A4F8]
    assert len(idx2) == 1, "row@0x4a4f8 x1 exact"
    i2 = idx2[0]
    assert (ar[i2][0], ar[i2][1] - ar[i2][0], ar[i2][2]) == ROW4A4F8, "row@0x4a4f8 offset/len24/text AGREE lane192 plainly (no drift)"
    assert ar[i2 - 1][0] == 0x4A4D8, "prev==row@0x4a4d8 recheck YES plainly"
    t2 = ar[i2][2]
    assert t2.count("%X") == 0 and t2.count("%x") == 0, "'%X' x0 + '%x' x0 exact plainly (both forms stated, derived actuals)"
    nxt2 = (ar[i2 + 1][0], ar[i2 + 1][1] - ar[i2 + 1][0], ar[i2 + 1][2])
    assert nxt2 == NEXT4A4F8, "next-A @0x4a518 len31 text exact (derived actuals)"
    gap2 = nxt2[0] - 0x4A4F8
    assert gap2 == 32, "gap next-start minus 0x4a4f8 = 32B exact plainly"
    print(f"  ROW4A4F8 @{hex(ar[i2][0])} len={ROW4A4F8[1]} pctX-count={t2.count('%X')} pctx-count={t2.count('%x')} {t2!r} (<=80c) AGREE plainly; prev@{hex(ar[i2-1][0])} YES plainly")
    print(f"  NEXT4A4F8 @{hex(nxt2[0])} {nxt2[2][:60]!r} (<=60c); gap=0x4a518-0x4a4f8={gap2}B plainly")
    print("TASK3 prev-of-47340: maximal A-run>=6 immediately before @0x47340 offset/len + FULL (<=80c log; brief <=60c) + gap + next==Clearing recheck:")
    idx3 = [j for j, r in enumerate(ar) if r[0] == 0x47340]
    assert len(idx3) == 1, "row@0x47340 x1 exact"
    j3 = idx3[0]
    prev3 = (ar[j3 - 1][0], ar[j3 - 1][1] - ar[j3 - 1][0], ar[j3 - 1][2])
    assert prev3 == PREV47340, "prev-of-47340 @0x47330 len13 text exact (derived actuals)"
    gap3 = 0x47340 - prev3[0]
    assert gap3 == 16, "gap 0x47340-prev-start=16B exact plainly"
    assert ar[j3][0] == 0x47340, "next==Clearing@0x47340 recheck YES plainly"
    print(f"  PREV47340 @{hex(prev3[0])} len={prev3[1]} gap={gap3}B {prev3[2]!r} (<=80c log; <=60c brief); next==Clearing@0x47340 YES plainly")
    print("TASK4 Clearing row recheck len35 (numbers only) + next==FdoDeviceObjectCleanup@47368 recheck + gap (0x47368 basis):")
    assert (ar[j3][0], ar[j3][1] - ar[j3][0], ar[j3][2]) == CLEARING, "Clearing @0x47340 len35/text exact MATCH lane192 plainly (no drift)"
    assert ar[j3 + 1][0] == 0x47368, "next==FdoDeviceObjectCleanup@0x47368 recheck YES plainly"
    gap4 = ar[j3 + 1][0] - 0x47340
    assert gap4 == 40, "gap 0x47368-0x47340=40B exact plainly (lane192 basis CONFIRMED)"
    print(f"  CLEARING @{hex(CLEARING[0])} len={CLEARING[1]} (numbers only; lane192 token actuals stated); next@{hex(ar[j3+1][0])} YES plainly; gap=0x47368-0x47340={gap4}B plainly")
    print("TASK5 FdoDevConfigHighBaudRate CS run-census whole sys (derive actuals only) + @0x4a4f8 membership:")
    ch = find(sd, "FdoDevConfigHighBaudRate")
    assert [s for s, _, _ in ch] == CONFIGHIGH_OFFS and len(ch) == 12, "ConfigHigh x12 exact plainly (derive actuals only)"
    memb = any(s == 0x4A4F8 for s, _, _ in ch)
    assert memb, "@0x4a4f8 membership YES plainly"
    print(f"  CONFIGHIGH count={len(ch)} offsets {[hex(s) for s, _, _ in ch]}; @0x4a4f8 membership=YES plainly")
    print("TASK6 FUZZ rng=random.Random(0xBC41) mutated big-slice copies x12 (6 trunc + 6 flip, hot rows incl 0x47320-0x47340 + 0x4a4d8-0x4a528) -> coex extractor, bounded <=25:")
    buf = sd[SL_LO:SL_HI]
    base = len(coex_runs(buf))
    assert base == 19, f"slice baseline [coex] x19 verbatim {base}"
    rng = random.Random(0xBC41); cases = []
    hot = [o - SL_LO for o in (0x47330, 0x47340, 0x47368, 0x4A4D8, 0x4A4F8, 0x4A518)]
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
    print(f"live OK: {VERDICT}; row4a4f8 agree pctX0 pctx0 next gap32, prev47340 gap16, clearing next gap40, confighigh12")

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
