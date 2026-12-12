#!/usr/bin/env python3
"""BLUETOOTHLANE55 harness: BaudRate x17 offsets + row@0x482c0 neighbors + HighBaudRate census + %X census + fuzz (stdlib).

Basis quoted from lane54 (scripts/test-bluetoothlane54.py): maximal A-runs>=6 lane9 basis in
qcbtfmuart7150.sys; [coex] exact-substring census x19 whole sys; leading-star regex \\[coex\\](\\*+)
(lane36 basis). Methods: CS substring containment whole sys; neighbors = adjacent maximal A-runs
in file order; gaps = start-offset arithmetic.
Seed: --seed flips coex-count 19->20 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane55/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane55"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE55-SYSOK-COEX19-BAUD17-HIGH14-PCTX289-FUZZ12"
STARS_LANE54 = [10, 10, 5, 11, 13, 14, 9, 9, 8, 10, 8, 10, 10, 13, 13, 12, 12, 5, 12]
BAUDRATE17 = [(0x482C0, 23, "DefaultBaudRate = 0x%X."), (0x48EF8, 14, "SetNVMBaudRate"),
    (0x4A4B8, 25, "+FdoDevConfigHighBaudRate"), (0x4A4F8, 24, "FdoDevConfigHighBaudRate"),
    (0x4A570, 29, "DefaultBaudRate = %d is wrong"), (0x4A5C8, 25, "-FdoDevConfigHighBaudRate"),
    (0x4A730, 30, "+FdoDevConfigHighBaudRate_rome"), (0x4A750, 29, "FdoDevConfigHighBaudRate_rome"),
    (0x4A770, 31, "HighBaudRate == DefaultBaudRate"), (0x4A7A8, 30, "-FdoDevConfigHighBaudRate_rome"),
    (0x4AAD8, 32, "+FdoDevConfigHighBaudRate_rome_1"), (0x4AB30, 31, "FdoDevConfigHighBaudRate_rome_1"),
    (0x4AB50, 32, "-FdoDevConfigHighBaudRate_rome_1"), (0x4AB78, 34, "+FdoDevConfigHighBaudRate_cherokee"),
    (0x4ABC0, 33, "FdoDevConfigHighBaudRate_cherokee"), (0x4ABE8, 34, "-FdoDevConfigHighBaudRate_cherokee"),
    (0x4B998, 38, "ConfigHighBaudRate fail, error = 0x%8X")]
NEIGH_PREV = (0x482A8, 21, "DynamicSwitch = 0x%X.")
NEIGH_NEXT = (0x482E0, 16, "Baudrate = 0x%X.")
HIGH14_OFFS = [0x4A4B8, 0x4A4F8, 0x4A5C8, 0x4A730, 0x4A750, 0x4A770, 0x4A7A8, 0x4AAD8,
               0x4AB30, 0x4AB50, 0x4AB78, 0x4ABC0, 0x4ABE8, 0x4B998]
PCTX_COUNT, PCTX_FIRST, PCTX_LAST = 289, 0x43740, 0x52AA8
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
    assert [s for s, _, _ in coex] == COEX19_OFFS, "coex19 offsets exact MATCH lane54 (no drift)"
    stars = [stars_of(t) for _, _, t in coex]
    assert stars == STARS_LANE54 and sum(stars) == 194, "star list/sum MATCH lane54 (no drift)"
    print(f"  COEX19 count={len(coex)} offsets+star-list MATCH lane54 (no drift); star-sum=194")
    # Task 2: BaudRate offsets all + first5 heads
    print("TASK2 BaudRate CS x17 (lane54 method, runs>=6): ALL offsets log + first5 heads <=40c; brief 2nd offset plainly:")
    br = find(sd, "BaudRate")
    assert br == BAUDRATE17, "BaudRate x17 table exact MATCH lane54"
    assert br[1][0] == 0x48EF8, "2nd BaudRate offset 0x48ef8 exact plainly"
    for s, ln, t in br[:5]:
        print(f"  BAUDHEAD @{hex(s)} len={ln} head40={t[:40]!r}")
    print(f"  BAUDRATE count={len(br)} offsets {[hex(s) for s, _, _ in br]}; 2nd-offset={hex(br[1][0])} plainly")
    # Task 3: row482c0 neighbors
    print("TASK3 row@0x482c0 neighbors: prev-A (<=60c log+brief) + next-A (<=60c log) + gap next-start minus 0x482c0:")
    idx = [j for j, r in enumerate(ar) if r[0] == 0x482C0]
    assert len(idx) == 1, "row@0x482c0 x1 exact"
    i = idx[0]
    prev_r = (ar[i - 1][0], ar[i - 1][1] - ar[i - 1][0], ar[i - 1][2])
    next_r = (ar[i + 1][0], ar[i + 1][1] - ar[i + 1][0], ar[i + 1][2])
    assert prev_r == NEIGH_PREV, "prev-A @0x482a8 len21 text exact"
    assert next_r == NEIGH_NEXT, "next-A @0x482e0 len16 text exact"
    gap_next = next_r[0] - 0x482C0
    assert gap_next == 32, "gap next-start minus 0x482c0 = 32B exact plainly"
    print(f"  NEIGH prev @{hex(prev_r[0])} {prev_r[2][:60]!r} (<=60c)")
    print(f"  NEIGH next @{hex(next_r[0])} {next_r[2][:60]!r} (<=60c); gap-next=0x482e0-0x482c0={gap_next}B plainly")
    # Task 4: HighBaudRate census
    print("TASK4 HighBaudRate CS run-census whole sys (expect1 candidate plainly — actuals stated) + @0x4a770 membership:")
    hb = find(sd, "HighBaudRate")
    assert [s for s, _, _ in hb] == HIGH14_OFFS and len(hb) == 14, "HighBaudRate x14 exact (DRIFT vs expect1 candidate plainly)"
    memb = any(s == 0x4A770 for s, _, _ in hb)
    assert memb, "@0x4a770 membership YES plainly"
    print(f"  HIGHBAUD count={len(hb)} offsets {[hex(s) for s, _, _ in hb]}; @0x4a770 membership=YES plainly")
    # Task 5: %X census
    print("TASK5 %X CS run-census whole sys (expect>=1 candidate @482c0 plainly — actuals stated) + @0x482c0 membership:")
    px = find(sd, "%X")
    assert len(px) == PCTX_COUNT and px[0][0] == PCTX_FIRST and px[-1][0] == PCTX_LAST, "%X x289 first/last exact (actuals plainly)"
    memb5 = any(s == 0x482C0 for s, _, _ in px)
    assert memb5, "@0x482c0 membership YES plainly"
    print(f"  PCTX count={len(px)} first={hex(px[0][0])} last={hex(px[-1][0])}; @0x482c0 membership=YES plainly")
    # Task 6: fuzz
    print("TASK6 FUZZ rng=random.Random(0xB59) mutated big-slice copies x12 (6 trunc + 6 flip, hot baud rows incl 0x48280-0x48300 + 0x4a700-0x4a7c0) -> coex extractor, bounded <=25:")
    buf = sd[SL_LO:SL_HI]
    base = len(coex_runs(buf))
    assert base == 19, f"slice baseline [coex] x19 verbatim {base}"
    rng = random.Random(0xB59); cases = []
    hot = [o - SL_LO for o in (0x482C0, 0x482E0, 0x4A730, 0x4A750, 0x4A770)]
    assert len(hot) == 5, "fuzz hot positions in named regions x5 exact"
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
    for idx2, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx2:02d}.bin"; cp.write_bytes(data); ts = time.monotonic()
        c = len(coex_runs(cp.read_bytes())); el = time.monotonic() - ts
        assert el < 2.0 and 0 <= c <= 25, f"fuzz {nm} bounded coex={c}<=25"
        print(f"  FUZZ {nm} len={len(data)} coex->{c} (base19) ({el:.4f}s)")
    tot = time.monotonic() - t0
    assert tot < 45, "fuzz total <45s"
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline reproduces coex19 x19 verbatim")
    shutil.rmtree(TMP, ignore_errors=True)
    assert not TMP.exists(), "scratch absent after fuzz"
    print(f"live OK: {VERDICT}; baud17 2nd0x48ef8, neigh prev/next gap32, high14, pctX289")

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
