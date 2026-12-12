#!/usr/bin/env python3
"""BLUETOOTHLANE79 harness: row@0x49210 FULL + prev@0x48c90 neighbors + ArmWake census + dpp-data census + fuzz (stdlib).

Basis quoted from lane78 (scripts/test-bluetoothlane78.py): maximal A-runs>=6 lane9 basis in
qcbtfmuart7150.sys; [coex] exact-substring census x19 whole sys; leading-star regex \\[coex\\](\\*+)
(lane36 basis). Methods: CS substring containment whole sys; neighbors = adjacent maximal A-runs
in file order; gaps = start-offset arithmetic.
Seed: --seed flips coex-count 19->20 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane79/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane79"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE79-SYSOK-COEX19-ARMWAKE2-DPPDATA1-FUZZ12"
STARS_LANE78 = [10, 10, 5, 11, 13, 14, 9, 9, 8, 10, 8, 10, 10, 13, 13, 12, 12, 5, 12]
ROW49210 = (0x49210, 20, "+FdoEvtDeviceArmWake")
NEXT49210 = (0x49228, 20, "-FdoEvtDeviceArmWake")
PREV48CC0 = (0x48C90, 46, "no registry to change starting power fine tune")
ARM2 = [(0x49210, 20, "+FdoEvtDeviceArmWake"), (0x49228, 20, "-FdoEvtDeviceArmWake")]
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
    assert [s for s, _, _ in coex] == COEX19_OFFS, "coex19 offsets exact MATCH lane78 (no drift)"
    stars = [stars_of(t) for _, _, t in coex]
    assert stars == STARS_LANE78 and sum(stars) == 194, "star list/sum MATCH lane78 (no drift)"
    print(f"  COEX19 count={len(coex)} offsets+star-list MATCH lane78 (no drift); star-sum=194")
    # Task 2: row@0x49210 FULL
    print("TASK2 row@0x49210 FULL vs lane78 next-token (agree plainly) + prev==row@491f8 plainly + next-A (<=60c log+brief) + gap:")
    idx2 = [j for j, r in enumerate(ar) if r[0] == 0x49210]
    assert len(idx2) == 1, "row@0x49210 x1 exact"
    i2 = idx2[0]
    assert (ar[i2][0], ar[i2][1] - ar[i2][0], ar[i2][2]) == ROW49210, "row@0x49210 offset/len20/text AGREE lane78 plainly (no drift)"
    assert ar[i2 - 1][0] == 0x491F8, "prev==row@0x491f8 recheck YES plainly"
    nxt2 = (ar[i2 + 1][0], ar[i2 + 1][1] - ar[i2 + 1][0], ar[i2 + 1][2])
    assert nxt2 == NEXT49210, "next-A @0x49228 len20 text exact (derived actuals)"
    gap2 = nxt2[0] - 0x49210
    assert gap2 == 24, "gap next-start minus 0x49210 = 24B exact plainly"
    print(f"  ROW49210 @{hex(ar[i2][0])} len={ROW49210[1]} {ROW49210[2]!r} (<=80c) AGREE plainly; prev@{hex(ar[i2-1][0])} YES plainly")
    print(f"  NEXT49210 @{hex(nxt2[0])} {nxt2[2][:60]!r} (<=60c); gap=0x49228-0x49210={gap2}B plainly")
    # Task 3: prev-of-48cc0
    print("TASK3 prev-of-48cc0: maximal A-run>=6 immediately before @0x48cc0 offset/len + FULL (<=80c log; brief <=60c) + gap (lane78 gap48 basis):")
    idx3 = [j for j, r in enumerate(ar) if r[0] == 0x48CC0]
    assert len(idx3) == 1, "row@0x48cc0 x1 exact"
    j3 = idx3[0]
    prev3 = (ar[j3 - 1][0], ar[j3 - 1][1] - ar[j3 - 1][0], ar[j3 - 1][2])
    assert prev3 == PREV48CC0, "prev-of-48cc0 @0x48c90 len46 text exact MATCH lane78 (no drift)"
    gap3 = 0x48CC0 - prev3[0]
    assert gap3 == 48, "gap 0x48cc0-prev-start=48B exact plainly (lane78 basis CONFIRMED)"
    print(f"  PREV48CC0 @{hex(prev3[0])} len={prev3[1]} gap={gap3}B {prev3[2]!r} (<=80c log; <=60c brief)")
    # Task 4: FdoEvtDeviceArmWake census
    print("TASK4 FdoEvtDeviceArmWake CS run-census whole sys (derive actuals) + @0x49210 membership:")
    aw = find(sd, "FdoEvtDeviceArmWake")
    assert aw == ARM2, "ArmWake x2 table exact (derived actuals plainly: +/- pair)"
    memb = any(s == 0x49210 for s, _, _ in aw)
    assert memb, "@0x49210 membership YES plainly"
    print(f"  ARMWAKE count={len(aw)} offsets {[hex(s) for s, _, _ in aw]}; @0x49210 membership=YES plainly")
    # Task 5: dpp data: census
    print("TASK5 'dpp data:' CS run-census whole sys (expect1 candidate plainly — actuals stated):")
    dd = find(sd, "dpp data:")
    assert [s for s, _, _ in dd] == [0x48CC0] and len(dd) == 1, "'dpp data:' x1 exact (expect1 CONFIRMED)"
    print(f"  DPPDATA count={len(dd)} offsets {[hex(s) for s, _, _ in dd]} plainly")
    # Task 6: fuzz
    print("TASK6 FUZZ rng=random.Random(0xB83) mutated big-slice copies x12 (6 trunc + 6 flip, hot rows incl 0x48c80-0x48ca0 + 0x49200-0x49240) -> coex extractor, bounded <=25:")
    buf = sd[SL_LO:SL_HI]
    base = len(coex_runs(buf))
    assert base == 19, f"slice baseline [coex] x19 verbatim {base}"
    rng = random.Random(0xB83); cases = []
    hot = [o - SL_LO for o in (0x48C90, 0x48CC0, 0x491F8, 0x49210, 0x49228)]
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
    print(f"live OK: {VERDICT}; row49210 agree next gap24, prev48cc0 gap48, armwake2, dppdata1")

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
