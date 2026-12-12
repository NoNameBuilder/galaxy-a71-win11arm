#!/usr/bin/env python3
"""BLUETOOTHLANE53 harness: DefaultBaudRate row@0x4a570 FULL/census + enter-fun gaps + row@0x58fd0 FULL recheck + fuzz (stdlib).

Basis quoted from lane52 (scripts/test-bluetoothlane52.py): maximal A-runs>=6 lane9 basis in
qcbtfmuart7150.sys; [coex] exact-substring census x19 whole sys; leading-star regex \\[coex\\](\\*+)
(lane36 basis). Methods: CS substring containment whole sys; gaps = consecutive start diffs;
neighbors = adjacent maximal A-runs in file order.
Seed: --seed flips coex-count 19->20 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane53/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane53"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE53-SYSOK-COEX19-BAUD3-EFGAP1896-FUZZ12"
STARS_LANE52 = [10, 10, 5, 11, 13, 14, 9, 9, 8, 10, 8, 10, 10, 13, 13, 12, 12, 5, 12]
BAUD_ROW = (0x4A570, 29, "DefaultBaudRate = %d is wrong")
BAUD3 = [(0x482C0, 23, "DefaultBaudRate = 0x%X."),
         (0x4A570, 29, "DefaultBaudRate = %d is wrong"),
         (0x4A770, 31, "HighBaudRate == DefaultBaudRate")]
BAUD_PREV = (0x4A540, "Soc baudrate set to %d, retry count is %d")
BAUD_NEXT = (0x4A590, "Failed to set soc baud rate")
ENTER7_OFFS = [0x586E8, 0x58730, 0x58E98, 0x590A8, 0x593E0, 0x59430, 0x594A0]
ENTER7_GAPS = [72, 1896, 528, 824, 80, 112]
ROW58FD0 = (0x58FD0, 70, 10, "[coex]**********ATH_PAL_IOCTL_DEVICE_START palSendCoexPacket != NULL ,")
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
    assert [s for s, _, _ in coex] == COEX19_OFFS, "coex19 offsets exact MATCH lane52 (no drift)"
    stars = [stars_of(t) for _, _, t in coex]
    assert stars == STARS_LANE52 and sum(stars) == 194, "star list/sum MATCH lane52 (no drift)"
    print(f"  COEX19 count={len(coex)} offsets+star-list MATCH lane52 (no drift); star-sum=194")
    # Task 2: row@0x4a570 FULL + neighbors
    print("TASK2 row@0x4a570 FULL recheck vs lane52 (agree plainly) + '%d' count + prev/next A-runs (<=60c log):")
    sel = [i for i, r in enumerate(ar) if r[0] == 0x4A570]
    assert len(sel) == 1, "row@0x4a570 x1 (drift headline if differs)"
    i = sel[0]; s, e, t = ar[i]
    assert (s, e - s, t) == BAUD_ROW, "row@0x4a570 offset/len29/text AGREE lane52 plainly (no drift)"
    assert t.count("%d") == 1, "'%d' count x1 exact plainly"
    prev_r, next_r = ar[i - 1], ar[i + 1]
    assert (prev_r[0], prev_r[2]) == BAUD_PREV and (next_r[0], next_r[2]) == BAUD_NEXT, "neighbors exact"
    print(f"  BAUDROW @{hex(s)} len={e-s} pctd-count={t.count('%d')} {t!r} (<=80c) AGREE plainly")
    print(f"  BAUDROW prev-A @{hex(prev_r[0])} {prev_r[2][:60]!r} (<=60c); next-A @{hex(next_r[0])} {next_r[2][:60]!r} (<=60c)")
    # Task 3: DefaultBaudRate census
    print("TASK3 DefaultBaudRate CS run-census whole sys (expect1 candidate plainly — actuals stated) + @0x4a570 membership:")
    baud = find(sd, "DefaultBaudRate")
    assert baud == BAUD3, "DefaultBaudRate x3 exact (DRIFT vs expect1 candidate: +@0x482c0 0x%X-row, +@0x4a770 HighBaudRate-row)"
    memb = any(s == 0x4A570 for s, _, _ in baud)
    assert memb, "@0x4a570 membership YES plainly"
    for s, ln, t in baud:
        print(f"  BAUDC @{hex(s)} len={ln} {t!r}")
    print(f"  BAUDC count={len(baud)} offsets {[hex(s) for s, _, _ in baud]}; @0x4a570 membership=YES plainly")
    # Task 4: enter-fun gaps
    print("TASK4 enter-fun gaps: 6 consecutive diffs among 7 offsets re-derived + largest pair (1896 candidate lane47 plainly):")
    ef = [s for s, _, t in coex if "enter fun" in t]
    assert ef == ENTER7_OFFS, "enter-fun offsets x7 exact MATCH lane52"
    gaps = [ef[i + 1] - ef[i] for i in range(6)]
    assert gaps == ENTER7_GAPS, "enter gaps [72,1896,528,824,80,112] exact"
    mi = gaps.index(max(gaps))
    assert max(gaps) == 1896 and (ef[mi], ef[mi + 1]) == (0x58730, 0x58E98), "largest enter-gap pair exact (candidate CONFIRMED)"
    print(f"  EFGAPS offsets {[hex(x) for x in ef]} diffs={gaps}; largest={max(gaps)}B between {hex(ef[mi])} -> {hex(ef[mi+1])} plainly")
    # Task 5: row58fd0 FULL recheck
    print("TASK5 row@0x58fd0 FULL recheck vs lane39 (agree plainly) + len70/stars10 + '!= NULL' count (expect1 candidate):")
    j = COEX19_OFFS.index(0x58FD0)
    s5, ln5, t5 = coex[j]
    assert (s5, ln5, stars[j], t5) == ROW58FD0, "row@0x58fd0 offset/len70/stars10/text AGREE lane39 plainly (no drift)"
    assert t5.count("!= NULL") == 1, "'!= NULL' count x1 exact plainly (expect1 CONFIRMED)"
    print(f"  ROW58FD0 @{hex(s5)} len={ln5} stars={stars[j]} null-count={t5.count('!= NULL')} {t5!r} (<=80c) AGREE plainly")
    # Task 6: fuzz
    print("TASK6 FUZZ rng=random.Random(0xB57) mutated big-slice copies x12 (6 trunc + 6 flip, hot incl 0x4a500-0x4a600 row + 0x58f80-0x59040 coex rows) -> coex extractor, bounded <=25:")
    buf = sd[SL_LO:SL_HI]
    base = len(coex_runs(buf))
    assert base == 19, f"slice baseline [coex] x19 verbatim {base}"
    rng = random.Random(0xB57); cases = []
    hot = [o - SL_LO for o in COEX19_OFFS if 0x58F80 <= o < 0x59040] + [0x4A570 - SL_LO]
    assert len(hot) == 4, "fuzz hot positions (3 coex-in-region + baud row) x4 exact"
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
    print(f"live OK: {VERDICT}; baudrow agree, baudc3 drift, efgap1896, row58fd0 agree")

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
