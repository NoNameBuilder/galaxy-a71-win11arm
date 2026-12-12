#!/usr/bin/env python3
"""BLUETOOTHLANE43 harness: Restore trailing/leading stars + pair gap/intervening + DEVICE_ star sum + CHANNEL detail + fuzz (stdlib).

Basis quoted from lane42 (scripts/test-bluetoothlane42.py): maximal A-runs>=6 lane9 basis in
qcbtfmuart7150.sys; [coex] exact-substring census x19 whole sys; star-run regex \\[coex\\](\\*+)
(lane36 basis) list19; DEVICE_ CS method (lane41 basis). Methods: leading stars = \\*+ run after
'[coex]'; trailing stars = \\*+ suffix run at text end (0 if none); gaps = start-offset diffs;
placeholders regex %[0-9a-zA-Z%]* wide (lane23 basis).
Seed: --seed flips coex-count 19->20 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane43/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane43"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE43-SYSOK-COEX19-TRAIL8-PAIR312-SUM36-FUZZ12"
STARS_LANE42 = [10, 10, 5, 11, 13, 14, 9, 9, 8, 10, 8, 10, 10, 13, 13, 12, 12, 5, 12]
RESTORE2 = [(0x58F48, 42, 9, 8, "[coex]*********RestoreCoexSendData********"),
            (0x59080, 36, 10, 0, "[coex]**********RestoreCoexSendData.")]  # offset,len,lead,trail,text
BETWEEN_OFFS = [0x58FA0, 0x58FD0, 0x59018, 0x59048]
DEV_OFFS = [0x58FA0, 0x58FD0, 0x59018, 0x59048]
DEV_STARS_LANE42 = [8, 10, 8, 10]
CHAN = (0x59048, 49, 10, "[coex]**********ATH_PAL_IOCTL_DEVICE_CHANNEL = %d")  # offset,len,stars,text
COEX19_OFFS = [0x47410, 0x47448, 0x586E8, 0x58730, 0x58E98, 0x58ED0, 0x58F08, 0x58F48, 0x58FA0,
               0x58FD0, 0x59018, 0x59048, 0x59080, 0x590A8, 0x59110, 0x593E0, 0x59430, 0x59460, 0x594A0]
SL_LO, SL_HI = 0x47400, 0x59500
STAR_RE = re.compile(r"\[coex\](\*+)")
TRAIL_RE = re.compile(r"(\*+)$")
PH_RE = re.compile(r"%[0-9a-zA-Z%]*")

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def aruns(data):
    return [(m.start(), m.end(), m.group().decode()) for m in re.finditer(rb"[\x20-\x7e]{6,}", data)]
def coex_runs(data):
    return [(s, e - s, t) for s, e, t in aruns(data) if "[coex]" in t]
def find(data, sub):
    return [(s, e - s, t) for s, e, t in aruns(data) if sub in t]
def lead_stars(t):
    m = STAR_RE.search(t)
    return len(m.group(1)) if m else -1
def trail_stars(t):
    m = TRAIL_RE.search(t)
    return len(m.group(1)) if m else 0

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
    assert [s for s, _, _ in coex] == COEX19_OFFS, "coex19 offsets exact MATCH lane42 (no drift)"
    stars = [lead_stars(t) for _, _, t in coex]
    assert stars == STARS_LANE42 and sum(stars) == 194, "star list/sum MATCH lane42 (no drift)"
    print(f"  COEX19 count={len(coex)} offsets+star-list MATCH lane42 (no drift); star-sum=194")
    # Tasks 2/3: Restore rows stars + second-row recheck
    print(r"TASK2/3 Restore rows: trailing-`*` suffix-run counts + leading stars (regex \[coex\](\*+)) + @0x59080 FULL recheck vs lane34:")
    rest = find(sd, "RestoreCoexSendData")
    assert len(rest) == 2, "Restore x2 exact"
    rows = [(s, ln, lead_stars(t), trail_stars(t), t) for s, ln, t in rest]
    assert rows == RESTORE2, "Restore2 (offset,len,lead,trail,text) exact: lead 9/10, trail 8/0 (candidates CONFIRMED)"
    assert rows[1][4] == "[coex]**********RestoreCoexSendData." and rows[1][0] == 0x59080 and rows[1][1] == 36, "@0x59080 vs lane34 token AGREE plainly (no drift)"
    ph = PH_RE.findall(rows[1][4])
    assert ph == [] and rows[1][4].count("%") == 0, "@0x59080 '%' count x0, placeholders [] exact"
    for s, ln, ld, tr, t in rows:
        print(f"  RESTORE @{hex(s)} len={ln} lead-stars={ld} trail-stars={tr} {t!r}")
    print(f"  RESTORE trail@0x58f48={rows[0][3]} (8 candidate CONFIRMED); lead 9/10 plainly; @0x59080 pct-count={rows[1][4].count('%')} placeholders={ph}")
    # Task 4: pair gap + intervening
    print("TASK4 pair gap: 0x59080-0x58f48 arithmetic (312 candidate) + [coex] starts in open interval (0x58f48,0x59080):")
    pairgap = rows[1][0] - rows[0][0]
    assert pairgap == 312, "pair gap 0x59080-0x58f48=312 exact (candidate CONFIRMED)"
    between = [s for s, _, _ in coex if rows[0][0] < s < rows[1][0]]
    assert between == BETWEEN_OFFS, "intervening [coex] starts x4 exact"
    print(f"  PAIRGAP = 0x59080-0x58f48 = {pairgap}B plainly; intervening(x{len(between)}) {[hex(x) for x in between]}")
    # Task 5: DEVICE stars sum/pattern
    print("TASK5 DEVICE_ stars sum/pattern: [8,10,8,10] re-derived + sum (36 candidate) + positions-agree vs lane42:")
    dev = find(sd, "ATH_PAL_IOCTL_DEVICE_")
    assert [s for s, _, _ in dev] == DEV_OFFS, "DEVICE_ offsets x4 exact MATCH lane42"
    dstars = [lead_stars(t) for _, _, t in dev]
    assert dstars == DEV_STARS_LANE42, "DEVICE_ stars exact MATCH lane42"
    dsum = sum(dstars)
    agree = sum(1 for a, b in zip(dstars, DEV_STARS_LANE42) if a == b)
    assert dsum == 36 and agree == 4, "DEVICE star-sum 36 + positions-agree 4/4 exact (candidates CONFIRMED)"
    print(f"  DEV stars={dstars} sum={dsum} (8+10+8+10=36 plainly); positions-agree-vs-lane42={agree}/4 plainly")
    # Task 6: CHANNEL detail
    print("TASK6 CHANNEL detail: @0x59048 len/stars recheck (49/10 candidates) + prev-gap (48 candidate) + next offset:")
    sel = [i for i, r in enumerate(coex) if r[0] == 0x59048]
    assert len(sel) == 1, "CHANNEL @0x59048 x1"
    i = sel[0]; s, ln, t = coex[i]
    assert (s, ln, stars[i], t) == CHAN, "CHANNEL offset/len49/stars10/text exact (candidates CONFIRMED)"
    pgap = s - coex[i - 1][0]
    assert coex[i - 1][0] == 0x59018 and pgap == 48, "CHANNEL prev-gap 0x59048-0x59018=48 exact"
    print(f"  CHAN @{hex(s)} len={ln} stars={stars[i]} {t!r}")
    print(f"  CHAN prev-coex @{hex(coex[i-1][0])} gap={pgap}B plainly; next-coex @{hex(coex[i+1][0])} (log numbers)")
    # Task 7: fuzz
    print("TASK7 FUZZ rng=random.Random(0xB47) mutated big-slice copies x12 (6 trunc + 6 flip, hot rows incl 0x58f00-0x59100) -> extractor, bounded <=25:")
    buf = sd[SL_LO:SL_HI]
    base = len(coex_runs(buf))
    assert base == 19, f"slice baseline [coex] x19 verbatim {base}"
    rng = random.Random(0xB47); cases = []
    hot = [o - SL_LO for o in COEX19_OFFS if 0x58F00 <= o < 0x59100]
    assert len(hot) == 8, "fuzz hot rows in named region x8 exact"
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
    print(f"live OK: {VERDICT}; trail8 lead9/10, pair312 between4, devsum36")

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
