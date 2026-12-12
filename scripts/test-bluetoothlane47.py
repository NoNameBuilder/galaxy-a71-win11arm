#!/usr/bin/env python3
"""BLUETOOTHLANE47 harness: any-'return' rows x6 + Prepare@0x593e0 recheck + 'return false' gaps + 'Event default' census + fuzz (stdlib).

Basis quoted from lane46 (scripts/test-bluetoothlane46.py): maximal A-runs>=6 lane9 basis in
qcbtfmuart7150.sys; [coex] exact-substring census x19 whole sys; leading-star regex \\[coex\\](\\*+)
(lane36 basis). Methods: CS substring containment (whole sys / within x19); gaps = consecutive
start diffs. Seed: --seed flips coex-count 19->20 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane47/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane47"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE47-SYSOK-COEX19-RET6-PREP12-RFGAPS-FUZZ12"
STARS_LANE46 = [10, 10, 5, 11, 13, 14, 9, 9, 8, 10, 8, 10, 10, 13, 13, 12, 12, 5, 12]
ANYRET_OFFS = [0x58730, 0x58ED0, 0x59110, 0x593E0, 0x59460, 0x594A0]
NOTRF_OFFS = [0x58730, 0x58ED0]
PREP_ROW = (0x593E0, 72, 12, "[coex]************enter fun PrepareVSEHeader Event default return false ")
RF_OFFS = [0x59110, 0x593E0, 0x59460, 0x594A0]
RF_GAPS = [720, 128, 64]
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
    assert [s for s, _, _ in coex] == COEX19_OFFS, "coex19 offsets exact MATCH lane46 (no drift)"
    stars = [stars_of(t) for _, _, t in coex]
    assert stars == STARS_LANE46 and sum(stars) == 194, "star list/sum MATCH lane46 (no drift)"
    print(f"  COEX19 count={len(coex)} offsets+star-list MATCH lane46 (no drift); star-sum=194")
    # Task 2: any-return rows
    print("TASK2 any-'return' [coex] rows (CS 'return' within x19, lane46 method): offsets x6 + 2 not-'return false':")
    anyret = [r for r in coex if "return" in r[2]]
    assert [s for s, _, _ in anyret] == ANYRET_OFFS and len(anyret) == 6, "any-return rows x6 offsets exact (expect6 CONFIRMED)"
    notrf = [r for r in anyret if "return false" not in r[2]]
    assert [s for s, _, _ in notrf] == NOTRF_OFFS and len(notrf) == 2, "return-but-not-return-false x2 offsets exact"
    for s, ln, t in anyret:
        print(f"  RET @{hex(s)} len={ln} rf={'Y' if 'return false' in t else 'n'} {t!r}")
    print(f"  RET count={len(anyret)} offsets {[hex(x) for x in ANYRET_OFFS]}; not-return-false x{len(notrf)} {[hex(x) for x in NOTRF_OFFS]}")
    # Task 3: Prepare recheck
    print(r"TASK3 Prepare@0x593e0 recheck: offset/len72/stars (regex \[coex\](\*+), 12 candidate) + FULL vs lane39:")
    sel = [i for i, r in enumerate(coex) if r[0] == 0x593E0]
    assert len(sel) == 1, "Prepare @0x593e0 x1 (drift headline)"
    i = sel[0]; s, ln, t = coex[i]
    assert (s, ln, stars[i], t) == PREP_ROW, "Prepare offset/len72/stars12/text AGREE lane39 plainly (no drift)"
    print(f"  PREP @{hex(s)} len={ln} stars={stars[i]} {t!r} (<=80c) AGREE plainly")
    # Task 4: return-false gaps
    print("TASK4 'return false' gaps: 3 consecutive diffs among RF offsets re-derived + middle gap:")
    rf = find(sd, "return false")
    assert [s for s, _, _ in rf] == RF_OFFS, "RF offsets x4 exact MATCH lane46"
    gaps = [RF_OFFS[i + 1] - RF_OFFS[i] for i in range(3)]
    assert gaps == RF_GAPS, "RF gaps [720,128,64] exact"
    assert gaps[1] == 128 and (RF_OFFS[1], RF_OFFS[2]) == (0x593E0, 0x59460), "middle gap 0x593e0->0x59460=128 exact"
    print(f"  RFGAPS offsets {[hex(x) for x in RF_OFFS]} diffs={gaps}; middle-gap=128B plainly (0x59460-0x593e0)")
    # Task 5: Event default census
    print("TASK5 'Event default' CS census whole sys: count actual + @0x593e0 membership:")
    ed = find(sd, "Event default")
    assert [s for s, _, _ in ed] == [0x593E0] and len(ed) == 1, "'Event default' x1 exact"
    memb = any(s == 0x593E0 for s, _, _ in ed)
    assert memb, "@0x593e0 membership YES plainly"
    for s, ln, t in ed:
        print(f"  EVDEF @{hex(s)} len={ln} {t!r}")
    print(f"  EVDEF count={len(ed)}; @0x593e0 membership=YES plainly")
    # Task 6: fuzz
    print("TASK6 FUZZ rng=random.Random(0xB51) mutated big-slice copies x12 (6 trunc + 6 flip, hot rows incl 0x59300-0x59500) -> extractor, bounded <=25:")
    buf = sd[SL_LO:SL_HI]
    base = len(coex_runs(buf))
    assert base == 19, f"slice baseline [coex] x19 verbatim {base}"
    rng = random.Random(0xB51); cases = []
    hot = [o - SL_LO for o in COEX19_OFFS if 0x59300 <= o < 0x59500]
    assert len(hot) == 4, "fuzz hot rows in named region x4 exact"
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
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.bin"; cp.write_bytes(data); ts = time.monotonic()
        c = len(coex_runs(cp.read_bytes())); el = time.monotonic() - ts
        assert el < 2.0 and 0 <= c <= 25, f"fuzz {nm} bounded coex={c}<=25"
        print(f"  FUZZ {nm} len={len(data)} coex->{c} (base19) ({el:.4f}s)")
    tot = time.monotonic() - t0
    assert tot < 45, "fuzz total <45s"
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline reproduces coex19 x19 verbatim")
    shutil.rmtree(TMP, ignore_errors=True)
    assert not TMP.exists(), "scratch absent after fuzz"
    print(f"live OK: {VERDICT}; ret6 notrf2, prep stars12, rfgaps720/128/64")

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
