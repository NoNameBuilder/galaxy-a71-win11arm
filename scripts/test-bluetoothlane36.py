#!/usr/bin/env python3
"""BLUETOOTHLANE36 harness: [coex] star-run lengths (min/max rows) + DEVICE_ rows + fuzz (stdlib).

Basis quoted from lane35 (scripts/test-bluetoothlane35.py): maximal A-runs>=6 lane9 basis in
qcbtfmuart7150.sys; [coex] exact-substring census x19 whole sys; DEVICE_ CS counts START2/STOP1/
CHANNEL1 (lanes32/35). Methods: star count per row = len of '\\*+' run immediately after '[coex]'
(regex \\[coex\\](\\*+)); DEVICE_ rows = A-runs (coex19 subset check + whole-sys CS) containing
'ATH_PAL_IOCTL_DEVICE_'. Seed: --seed flips coex-count expectation 19->20 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane36/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane36"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE36-SYSOK-COEX19-STARS36-MIN5-DEV4-FUZZ12"
STARS19_LANE30 = [10, 10, 5, 11, 13, 14, 9, 9, 8, 10, 8, 10, 10, 13, 13, 12, 12, 5, 12]
MIN5_ROWS = [(3, 0x586E8, 39, "[coex]*****enter fun HciFltInsertEvent "),
             (18, 0x59460, 53, "[coex]*****ProcessHciEvent pdata = null return false ")]
MAX14_ROW = (6, 0x58ED0, 51, "[coex]************** palSendCoexPacket return = %d ")
LONGEST = (0x594A0, 78)
DEV4_OFFS = [0x58FA0, 0x58FD0, 0x59018, 0x59048]
DEV4_GAPS = [48, 72, 48]
COEX19_OFFS = [0x47410, 0x47448, 0x586E8, 0x58730, 0x58E98, 0x58ED0, 0x58F08, 0x58F48, 0x58FA0,
               0x58FD0, 0x59018, 0x59048, 0x59080, 0x590A8, 0x59110, 0x593E0, 0x59430, 0x59460, 0x594A0]
SL_LO, SL_HI = 0x47400, 0x59500
STAR_RE = re.compile(r"\[coex\](\*+)")

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def aruns(data):
    return [(m.start(), m.end(), m.group().decode()) for m in re.finditer(rb"[\x20-\x7e]{6,}", data)]
def coex_runs(data):
    return [(s, e - s, t) for s, e, t in aruns(data) if "[coex]" in t]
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
    assert [s for s, _, _ in coex] == COEX19_OFFS, "coex19 offsets exact MATCH lane35 (no drift)"
    print(f"  COEX19 count={len(coex)} offsets MATCH lane35 (no drift)")
    # Task 2: star lengths
    print(r"TASK2 star lengths: per row regex \[coex\](\*+) count; list19 offset-order vs lane30 both lists + equal-positions:")
    stars = [stars_of(t) for _, _, t in coex]
    assert -1 not in stars, "every [coex] row has a star run"
    eq_pos = sum(1 for a, b in zip(stars, STARS19_LANE30) if a == b)
    assert stars == STARS19_LANE30 and eq_pos == 19, "star list == lane30 list at all 19 positions (no drift)"
    cnt = Counter(stars)
    assert sorted(cnt) == [5, 8, 9, 10, 11, 12, 13, 14], "distinct star counts x8 exact"
    for v in sorted(cnt):
        print(f"  STARCOUNT stars={v} rows x{cnt[v]}")
    print(f"  STARS list19={stars}")
    print(f"  STARS lane30={STARS19_LANE30} equal-positions={eq_pos}/19 (lists compare plainly)")
    print(f"  STARS distinct x{len(cnt)} {sorted(cnt)} per-count {dict(sorted(cnt.items()))}")
    # Task 3: min-stars rows
    print("TASK3 min-stars rows (candidate 5): rows at minimum star count — offsets/FULL texts + sorted positions:")
    mn = min(stars)
    assert mn == 5, "minimum star count 5 exact (candidate CONFIRMED)"
    min_rows = [(i + 1, s, ln, t) for i, (s, ln, t) in enumerate(coex) if stars[i] == mn]
    assert min_rows == MIN5_ROWS, "min5 rows table exact (positions 3 and 18)"
    for pos, s, ln, t in min_rows:
        print(f"  MIN5 pos={pos}/19 @{hex(s)} len={ln} stars={mn} {t!r}")
    print(f"  MIN5 rows x{len(min_rows)} positions {[p for p, _, _, _ in min_rows]} (1-19 sorted positions)")
    # Task 4: max-stars + longest
    print("TASK4 max-stars rows (candidate 14) + longest-text row vs max-star len (numbers only):")
    mx = max(stars)
    assert mx == 14, "maximum star count 14 exact (candidate CONFIRMED)"
    max_rows = [(i + 1, s, ln, t) for i, (s, ln, t) in enumerate(coex) if stars[i] == mx]
    assert max_rows == [MAX14_ROW], "max14 rows x1 exact"
    longest = max(coex, key=lambda r: r[1])
    assert (longest[0], longest[1]) == LONGEST, "longest-text row @0x594a0 len78 exact"
    for pos, s, ln, t in max_rows:
        print(f"  MAX14 pos={pos}/19 @{hex(s)} len={ln} stars={mx} {t!r}")
    print(f"  MAX rows x{len(max_rows)} offsets {[hex(s) for _, s, _, _ in max_rows]}; longest-text @{hex(longest[0])} len={longest[1]} vs max-star-row len={max_rows[0][2]} (78 vs 51 plainly: longest row is not the max-star row)")
    # Task 5: DEVICE_ rows
    print("TASK5 DEVICE_ rows: texts containing CS 'ATH_PAL_IOCTL_DEVICE_' — count/offsets/gaps (expect4 candidate):")
    dev = [(s, ln, t) for s, ln, t in ar if "ATH_PAL_IOCTL_DEVICE_" in t]
    assert [s for s, _, _ in dev] == DEV4_OFFS and len(dev) == 4, "DEVICE_ x4 offsets exact (START2/STOP1/CHANNEL1 candidate CONFIRMED)"
    assert all(any(s == cs for cs, _, _ in coex) for s, _, _ in dev), "DEVICE_ rows subset of coex19 exact"
    gaps = [dev[i + 1][0] - dev[i][0] for i in range(len(dev) - 1)]
    assert gaps == DEV4_GAPS, "DEVICE_ gaps 48/72/48 exact"
    for s, ln, t in dev:
        print(f"  DEV @{hex(s)} len={ln} {t!r}")
    print(f"  DEV count={len(dev)} offsets {[hex(x) for x in DEV4_OFFS]} gaps={gaps}")
    # Task 6: fuzz
    print("TASK6 FUZZ rng=random.Random(0xB40) mutated big-slice copies x12 (6 trunc + 6 flip in [coex] bytes) -> extractor, bounded <=25:")
    buf = sd[SL_LO:SL_HI]
    base = len(coex_runs(buf))
    assert base == 19, f"slice baseline [coex] x19 verbatim {base}"
    rng = random.Random(0xB40); cases = []
    hot = [o - SL_LO for o in COEX19_OFFS]
    for i in range(6):
        cut = rng.randrange(200, len(buf))
        cases.append((f"slice-trunc{i}@{cut}", buf[:cut]))
    for i in range(6):
        m = bytearray(buf)
        for _ in range(rng.randrange(1, 5)):
            pos = max(0, min(len(m) - 1, rng.choice(hot) + rng.randrange(0, 40)))
            m[pos] ^= rng.randrange(1, 256)
        cases.append((f"slice-flip{i}incoex", bytes(m)))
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
    print(f"live OK: {VERDICT}; stars distinct8 min5x2 max14x1, DEV4 gaps48/72/48")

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
