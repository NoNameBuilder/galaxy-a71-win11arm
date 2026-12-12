#!/usr/bin/env python3
"""BLUETOOTHLANE104 harness: row@0x49668 FULL + HavenSaved@0x48930 recheck + FdoSmd census + havensaved census + fuzz (stdlib).

Basis quoted from lane103 (scripts/test-bluetoothlane103.py): maximal A-runs>=6 lane9 basis in
qcbtfmuart7150.sys; [coex] exact-substring census x19 whole sys; leading-star regex \\[coex\\](\\*+)
(lane36 basis). Methods: CS substring containment whole sys; neighbors = adjacent maximal A-runs
in file order; gaps = start-offset arithmetic.
Seed: --seed flips coex-count 19->20 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane104/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane104"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE104-SYSOK-COEX19-FDOSMD1-HAVENSAVED2-FUZZ12"
STARS_LANE103 = [10, 10, 5, 11, 13, 14, 9, 9, 8, 10, 8, 10, 10, 13, 13, 12, 12, 5, 12]
ROW49668 = (0x49668, 27, "FdoSmdMemoryReleaseCallback")
NEXT49668 = (0x49688, 54, "Not dump to UEFI area, release the memory. device = %X")
HAVENSAVED = (0x48930, 57, "NVMTAG83, haven't saved the dpp data to global variable. ")
PREV48930 = (0x488D0, 92, "NVMTAG83 Response: ReturnStatus=0x%x, ExpectedBufferSize=0x%x, REQRESP_DATA buffer size=0x%x")
HAVENSAVED_OFFS = [0x48830, 0x48930]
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
    assert [s for s, _, _ in coex] == COEX19_OFFS, "coex19 offsets exact MATCH lane103 (no drift)"
    stars = [stars_of(t) for _, _, t in coex]
    assert stars == STARS_LANE103 and sum(stars) == 194, "star list/sum MATCH lane103 (no drift)"
    print(f"  COEX19 count={len(coex)} offsets+star-list MATCH lane103 (no drift); star-sum=194")
    print("TASK2 row@0x49668 FULL vs lane103 next-token (agree plainly) + prev==row@49630 plainly + next-A (<=60c log+brief) + gap:")
    idx2 = [j for j, r in enumerate(ar) if r[0] == 0x49668]
    assert len(idx2) == 1, "row@0x49668 x1 exact"
    i2 = idx2[0]
    assert (ar[i2][0], ar[i2][1] - ar[i2][0], ar[i2][2]) == ROW49668, "row@0x49668 offset/len27/text AGREE lane103 plainly (no drift)"
    assert ar[i2 - 1][0] == 0x49630, "prev==row@0x49630 recheck YES plainly"
    nxt2 = (ar[i2 + 1][0], ar[i2 + 1][1] - ar[i2 + 1][0], ar[i2 + 1][2])
    assert nxt2 == NEXT49668, "next-A @0x49688 len54 text exact (derived actuals)"
    gap2 = nxt2[0] - 0x49668
    assert gap2 == 32, "gap next-start minus 0x49668 = 32B exact plainly"
    print(f"  ROW49668 @{hex(ar[i2][0])} len={ROW49668[1]} {ROW49668[2]!r} (<=60c) AGREE plainly; prev@{hex(ar[i2-1][0])} YES plainly")
    print(f"  NEXT49668 @{hex(nxt2[0])} {nxt2[2][:60]!r} (<=60c); gap=0x49688-0x49668={gap2}B plainly")
    print("TASK3 HavenSaved@0x48930 len57 FULL recheck (brief <=80c, trailing-space plainly) + next==NVMTAG83Resp@48970 plainly + prev-A (<=60c log) + gap:")
    idx3 = [j for j, r in enumerate(ar) if r[0] == 0x48930]
    assert len(idx3) == 1, "HavenSaved row x1 exact (drift headline)"
    i3 = idx3[0]
    assert (ar[i3][0], ar[i3][1] - ar[i3][0], ar[i3][2]) == HAVENSAVED, "HavenSaved @0x48930 len57/FULL text exact MATCH lane103 (no drift; trailing space plainly actual)"
    assert ar[i3][2].endswith(" "), "trailing-space YES plainly (actuals stated)"
    assert ar[i3 + 1][0] == 0x48970, "next==NVMTAG83Resp@0x48970 recheck YES plainly"
    prev3 = (ar[i3 - 1][0], ar[i3 - 1][1] - ar[i3 - 1][0], ar[i3 - 1][2])
    assert prev3 == PREV48930, "prev-A @0x488d0 len92 text exact (derived actuals)"
    gap3 = 0x48930 - prev3[0]
    assert gap3 == 96, "gap 0x48930-prev-start=96B exact plainly"
    print(f"  HAVENSAVED @{hex(HAVENSAVED[0])} len={HAVENSAVED[1]} trailing-space=YES {HAVENSAVED[2]!r} (<=80c); next@{hex(ar[i3+1][0])} YES plainly")
    print(f"  PREV48930 @{hex(prev3[0])} {prev3[2][:60]!r} (<=60c log); gap=0x48930-{hex(prev3[0])}={gap3}B plainly")
    print("TASK4 FdoSmdMemoryReleaseCallback CS run-census whole sys (derive actuals) + offsets<=5 log + @0x49668 membership:")
    fs = find(sd, "FdoSmdMemoryReleaseCallback")
    assert [s for s, _, _ in fs] == [0x49668] and len(fs) == 1, "FdoSmd x1 exact (derived actuals plainly)"
    memb = any(s == 0x49668 for s, _, _ in fs)
    assert memb, "@0x49668 membership YES plainly"
    print(f"  FDOSMD count={len(fs)} offsets {[hex(s) for s, _, _ in fs]}; @0x49668 membership=YES plainly")
    print("TASK5 haven't saved the dpp data CS run-census whole sys (expect1 candidate plainly — actuals stated) + @0x48930 membership (numbers only):")
    hs = find(sd, "haven't saved the dpp data")
    assert [s for s, _, _ in hs] == HAVENSAVED_OFFS and len(hs) == 2, "havensaved x2 offsets exact (DRIFT vs expect1 candidate plainly: NVMTAG36 row @0x48830)"
    memb5 = any(s == 0x48930 for s, _, _ in hs)
    assert memb5, "@0x48930 membership YES (numbers only)"
    print(f"  HAVENSAVEDC count={len(hs)} offsets {[hex(s) for s, _, _ in hs]}; @0x48930 membership=YES (numbers only)")
    print("TASK6 FUZZ rng=random.Random(0xB9C) mutated big-slice copies x12 (6 trunc + 6 flip, hot rows incl 0x488e0-0x48930 + 0x49640-0x49680) -> coex extractor, bounded <=25:")
    buf = sd[SL_LO:SL_HI]
    base = len(coex_runs(buf))
    assert base == 19, f"slice baseline [coex] x19 verbatim {base}"
    rng = random.Random(0xB9C); cases = []
    hot = [o - SL_LO for o in (0x488D0, 0x48930, 0x48970, 0x49630, 0x49668, 0x49688)]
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
    print(f"live OK: {VERDICT}; row49668 agree next gap32, havensaved trailing prev gap96, fdosmd1, havensavedc2 drift")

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
