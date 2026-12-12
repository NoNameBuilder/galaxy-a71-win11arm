#!/usr/bin/env python3
"""BLUETOOTHLANE41 harness: START1 @0x58fa0 stars/neighbors + DEVICE_ gaps recheck + 'Evt = null' census + fuzz (stdlib).

Basis quoted from lane40 (scripts/test-bluetoothlane40.py): maximal A-runs>=6 lane9 basis in
qcbtfmuart7150.sys; [coex] exact-substring census x19 whole sys; star-run regex \\[coex\\](\\*+)
(lane36 basis) list19; middle-token regex \\[coex\\]\\*+([A-Za-z_][A-Za-z0-9_]*) (lane30 basis).
Methods: CS substring containment whole sys; gaps = consecutive start diffs.
Seed: --seed flips coex-count 19->20 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane41/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane41"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE41-SYSOK-COEX19-START1ST8-DEV48-72-48-FUZZ12"
STARS_LANE40 = [10, 10, 5, 11, 13, 14, 9, 9, 8, 10, 8, 10, 10, 13, 13, 12, 12, 5, 12]
START1 = (0x58FA0, 42, 8, "[coex]********ATH_PAL_IOCTL_DEVICE_START ,")  # offset, len, stars, text
DEV_OFFS = [0x58FA0, 0x58FD0, 0x59018, 0x59048]
DEV_GAPS = [48, 72, 48]
EVT1 = [(0x58730, 63, "[coex]***********enter fun HciFltInsertEvent Evt = null return ")]
ENTER2 = [(0x586E8, 39, "[coex]*****enter fun HciFltInsertEvent "),
          (0x58730, 63, "[coex]***********enter fun HciFltInsertEvent Evt = null return ")]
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
    assert [s for s, _, _ in coex] == COEX19_OFFS, "coex19 offsets exact MATCH lane40 (no drift)"
    stars = [stars_of(t) for _, _, t in coex]
    assert stars == STARS_LANE40 and sum(stars) == 194, "star list/sum MATCH lane40 (no drift)"
    print(f"  COEX19 count={len(coex)} offsets+star-list MATCH lane40 (no drift); star-sum=194")
    # Task 2: START1 recheck
    print(r"TASK2 START1 @0x58fa0 recheck: offset/len/stars (regex \[coex\](\*+)) + FULL + prev/next [coex] gaps:")
    sel = [i for i, r in enumerate(coex) if r[0] == 0x58FA0]
    assert len(sel) == 1, "START1 @0x58fa0 x1 (drift headline)"
    i = sel[0]; s, ln, t = coex[i]
    assert (s, ln, stars[i], t) == START1, "START1 offset/len42/stars8/text exact (candidate 8 CONFIRMED)"
    pgap, ngap = s - coex[i - 1][0], coex[i + 1][0] - s
    assert (coex[i - 1][0], pgap, coex[i + 1][0], ngap) == (0x58F48, 88, 0x58FD0, 48), "START1 prev/next gaps 88/48 exact"
    print(f"  START1 @{hex(s)} len={ln} stars={stars[i]} {t!r} (text <=60c)")
    print(f"  START1 prev-coex @{hex(coex[i-1][0])} gap-in={pgap}B (0x58fa0-0x58f48); next-coex @{hex(coex[i+1][0])} gap-out={ngap}B (0x58fd0-0x58fa0) plainly ea")
    # Task 3: DEVICE_ gaps recheck
    print("TASK3 DEVICE_ gaps recheck: offsets re-derived (candidates plainly) + 3 diffs + middle gap:")
    dev = find(sd, "ATH_PAL_IOCTL_DEVICE_")
    assert [s for s, _, _ in dev] == DEV_OFFS, "DEVICE_ offsets x4 exact (candidates CONFIRMED)"
    gaps = [DEV_OFFS[i + 1] - DEV_OFFS[i] for i in range(3)]
    assert gaps == DEV_GAPS, "DEVICE_ gaps 48/72/48 exact (candidates CONFIRMED)"
    assert gaps[1] == 72 and (DEV_OFFS[1], DEV_OFFS[2]) == (0x58FD0, 0x59018), "middle gap START2->STOP = 72 exact"
    for s, ln, t in dev:
        print(f"  DEV @{hex(s)} len={ln} {t!r}")
    print(f"  DEV offsets {[hex(x) for x in DEV_OFFS]} gaps={gaps}; middle-gap(START2->STOP)=72B plainly")
    # Task 4: Evt = null census
    print("TASK4 'Evt = null' CS census whole sys: count actual + texts (<=3) + @0x58730 membership:")
    evt = find(sd, "Evt = null")
    assert evt == EVT1, "'Evt = null' x1 exact"
    memb = [s for s, _, _ in evt]
    assert memb == [0x58730], "@0x58730-row membership YES plainly"
    for s, ln, t in evt:
        print(f"  EVT @{hex(s)} len={ln} {t!r}")
    print(f"  EVT count={len(evt)}; text recheck {evt[0][2]!r} (<=80c)")
    # Task 5: enter first-gap detail
    print("TASK5 enter first-gap detail: @0x586e8+@0x58730 recheck (drift headline) + gap72 + HciFltInsertEvent both:")
    pair = find(sd, "HciFltInsertEvent")
    assert pair == ENTER2, "HciFltInsertEvent pair table exact (drift headline)"
    gap = pair[1][0] - pair[0][0]
    assert gap == 72 and (pair[0][0], pair[1][0]) == (0x586E8, 0x58730), "gap 0x58730-0x586e8=72 exact"
    both = all("HciFltInsertEvent" in t for _, _, t in pair)
    assert both, "BOTH rows contain HciFltInsertEvent YES/YES plainly (substring x2)"
    for s, ln, t in pair:
        print(f"  PAIR @{hex(s)} len={ln} {t!r}")
    print(f"  PAIR gap={gap}B recheck plainly; both-contain-HciFltInsertEvent=YES/YES plainly")
    # Task 6: fuzz
    print("TASK6 FUZZ rng=random.Random(0xB45) mutated big-slice copies x12 (6 trunc + 6 flip, hot rows incl 0x58f50-0x59060 + 0x58650 slice) -> extractor, bounded <=25:")
    buf = sd[SL_LO:SL_HI]
    base = len(coex_runs(buf))
    assert base == 19, f"slice baseline [coex] x19 verbatim {base}"
    rng = random.Random(0xB45); cases = []
    hot = [o - SL_LO for o in COEX19_OFFS if (0x58F50 <= o < 0x59060) or (0x58650 <= o < 0x58800)]
    assert len(hot) == 6, "fuzz hot rows in named regions x6 exact"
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
    print(f"live OK: {VERDICT}; start1 stars8 gaps88/48, evt1")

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
