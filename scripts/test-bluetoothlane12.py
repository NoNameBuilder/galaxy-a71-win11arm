#!/usr/bin/env python3
"""BLUETOOTHLANE12 harness: cherokee CI maximal-run census in qcbtfmuart7150.sys + fuzz (stdlib).

Basis quoted from lane11 (scripts/test-bluetoothlane11.py): maximal runs A>=6/U>=4 lane9 basis;
cherokee CI byte-substring count A x39/U x0 in lowered sys bytes (lane11 TOKENS method).
Cherokee runs = maximal runs whose decoded text contains 'cherokee' CI substring (lower()).
Positions use FIRST occurrence, buckets in order: startswith-CI / elif endswith-CI / else middle.
Classes are overlapping occurrence counts over cherokee runs (substring tests: 'download' CI,
'nvm' CI, 'board' CI, '.bin' CI, '%' CS). Geography window [0x4af00,0x4b200) lane9/10 NVM-download
neighborhood. Seed: --seed flips cherokee-run total expectation 39->40 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane12/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane12"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE12-SYSOK-CHER39A-DIST39-GEO1IN-FUZZ12"
CHER_OFFS = [0x44A90, 0x49328, 0x4AB78, 0x4ABC0, 0x4ABE8, 0x4AEF8, 0x4AF30, 0x4B470,
             0x4B4A8, 0x4B600, 0x4B630, 0x4B658, 0x4B688, 0x4B6C8, 0x4B728, 0x4B878,
             0x4BA38, 0x4BA50, 0x4BA68, 0x4BA80, 0x4BA98, 0x4BAB0, 0x51808, 0x51858,
             0x51A90, 0x51B38, 0x51BC0, 0x51F48, 0x51F90, 0x52228, 0x52248, 0x52298,
             0x52860, 0x528B0, 0x52998, 0x529B8, 0x52A20, 0x52B00, 0x52B78]
FIRST25 = [  # (offset, text) first-25 distinct cherokee runs in offset order (of 39)
    (0x44A90, "Cherokee Pin Connectivity command complete, status = 0x%x, intefaceID = 0x%x."),
    (0x49328, "GPIO Connection, For 10.5.1, don't store the GPIO resource for cherokee."),
    (0x4AB78, "+FdoDevConfigHighBaudRate_cherokee"),
    (0x4ABC0, "FdoDevConfigHighBaudRate_cherokee"),
    (0x4ABE8, "-FdoDevConfigHighBaudRate_cherokee"),
    (0x4AEF8, "+FdoDevDownLoadNVM_cherokee"),
    (0x4AF30, "FdoDevDownLoadNVM_cherokee"),
    (0x4B470, "+FdoDevDownLoadPatch_cherokee"),
    (0x4B4A8, "FdoDevDownLoadPatch_cherokee"),
    (0x4B600, "Do not skip events in cherokee patch download"),
    (0x4B630, "Skip events in cherokee patch download"),
    (0x4B658, "Skip one event in cherokee patch download"),
    (0x4B688, "-FdoDevDownLoadPatch_cherokee"),
    (0x4B6C8, "PowerDownCherokee"),
    (0x4B728, "ResetCherokee"),
    (0x4B878, "Reset cherokee: count=%d status=0x%x ."),
    (0x4BA38, "It is cherokee 1.0"), (0x4BA50, "It is cherokee 1.1"),
    (0x4BA68, "It is cherokee 2.0"), (0x4BA80, "It is cherokee 2.1"),
    (0x4BA98, "It is cherokee 3.0"), (0x4BAB0, "It is cherokee 3.2"),
    (0x51808, "Cherokee_SlimBusQueryInterface ++"),
    (0x51858, "Cherokee_SlimBusQueryInterface"),
    (0x51A90, "write cherokee register multiple channel setting failed, status=%x ")]
SL_LO, SL_HI = 0x44000, 0x53000

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def allruns(data):
    out = [(m.start(), m.end(), "A", m.group().decode()) for m in re.finditer(rb"[\x20-\x7e]{6,}", data)]
    out += [(m.start(), m.end(), "U", m.group().decode("utf-16le"))
            for m in re.finditer(rb"(?:[\x20-\x7e]\x00){4,}", data)]
    return sorted(out)
def cher_runs(data):
    return [r for r in allruns(data) if "cherokee" in r[3].lower()]

def check_live(flip_first=False):
    sp = BTDIR / "qcbtfmuart7150.sys"
    assert sp.stat().st_size == SYS_SIZE and sha(sp) == SYS_SHA, "sys sha/size MATCH"
    print(f"TASK1 sys sha256={SYS_SHA} size={SYS_SIZE} MATCH")
    sd = sp.read_bytes(); runs = allruns(sd)
    # Task 1: run count vs byte occurrences
    print("TASK1 cherokee maximal runs A>=6/U>=4 containing 'cherokee' CI (runs vs byte-occurrences stated separately):")
    ch = cher_runs(sd)
    exp_n = 40 if flip_first else 39
    assert len(ch) == exp_n, f"cherokee runs x{exp_n} (baseline x39; seed flips to 40)"
    cntf = Counter(enc for _, _, enc, _ in ch)
    assert dict(cntf) == {"A": 39}, "cherokee runs per-form A39/U0 exact (U drift headline if >0)"
    inrun_occ = sum(t.lower().count("cherokee") for _, _, _, t in ch)
    byte_occ = sd.lower().count(b"cherokee")
    assert inrun_occ == 39 and byte_occ == 39, "in-run occ x39 == byte CI occ x39 (lane11) exact; no occ outside maximal runs"
    assert all(t.lower().count("cherokee") == 1 for _, _, _, t in ch), "every cherokee run exactly 1 occ (no multi-occ runs)"
    offs = [s for s, _, _, _ in ch]
    assert offs == CHER_OFFS, "cherokee run offsets x39 exact sorted"
    print(f"  CHER runs total={len(ch)} A={cntf['A']} U={cntf.get('U',0)}; in-run occ={inrun_occ}; byte-CI occ A-form={byte_occ} (lane11 x39 MATCH)")
    # Task 2: distinct + classes
    print("TASK2 distinct cherokee run-texts (case-sensitive) + classes (overlapping occ counts, substring tests stated):")
    dc = Counter(t for _, _, _, t in ch)
    assert len(dc) == 39 and set(dc.values()) == {1}, "distinct x39 each occ1 exact (all singleton)"
    first_off = {}
    for s, _, _, t in ch: first_off.setdefault(t, s)
    got25 = [(first_off[t], t) for t in dict.fromkeys(t for _, _, _, t in ch)][:25]
    assert got25 == FIRST25, "first25 distinct (offset-order) exact"
    for off, t in FIRST25:
        print(f"  DIST occ=1 first@{hex(off)} {t!r}")
    print(f"  DIST total distinct={len(dc)} (first25 listed above of 39; remaining 14 in log-table asserted by offset list/count)")
    classes = {
        "Download CI ('download' in lower)": sum(1 for r in ch if "download" in r[3].lower()),
        "NVM CI ('nvm' in lower)": sum(1 for r in ch if "nvm" in r[3].lower()),
        "board CI ('board' in lower)": sum(1 for r in ch if "board" in r[3].lower()),
        ".bin CI ('.bin' in lower)": sum(1 for r in ch if ".bin" in r[3].lower()),
        "% CS ('%' in text)": sum(1 for r in ch if "%" in r[3])}
    assert list(classes.values()) == [8, 2, 0, 0, 5], "class counts Download8/NVM2/board0/.bin0/pct5 exact"
    for k, v in classes.items(): print(f"  CLASS {k} x{v} (occ over cherokee runs, multi-class ok)")
    # Task 3: geography
    print("TASK3 offset geography: cherokee run starts sorted vs NVM-download neighborhood [0x4af00,0x4b200):")
    in_win = [o for o in offs if 0x4AF00 <= o < 0x4B200]
    assert min(offs) == 0x44A90 and max(offs) == 0x52B78, "min/max offsets exact"
    assert in_win == [0x4AF30] and len(offs) - len(in_win) == 38, "in-window x1 (FdoDevDownLoadNVM_cherokee @0x4af30) elsewhere x38 exact"
    print(f"  GEO min={hex(min(offs))} max={hex(max(offs))} in-[0x4af00,0x4b200) x{len(in_win)} {[hex(x) for x in in_win]} elsewhere x{len(offs)-len(in_win)}")
    print(f"  GEO first5 offsets verbatim {[hex(x) for x in offs[:5]]}")
    # Task 4: positions
    print("TASK4 token position buckets (first occ, order startswith-CI > endswith-CI > middle):")
    starts = ends = mids = 0
    for _, _, _, t in ch:
        lt = t.lower()
        if lt.startswith("cherokee"): starts += 1
        elif lt.endswith("cherokee"): ends += 1
        else: mids += 1
    assert (starts, ends, mids) == (13, 10, 16), "position buckets start13/suffix10/middle16 exact"
    print(f"  POS startswith-CI x{starts}, endswith-CI(suffix) x{ends}, middle x{mids} (sum {starts+ends+mids})")
    # Task 5: fuzz
    print("TASK5 FUZZ rng=random.Random(0xB22) mutated sys-slice copies x12 (6 trunc + 6 flip in cherokee run bytes) -> run extractor, bounded <=42:")
    buf = sd[SL_LO:SL_HI]
    base_c = len(cher_runs(buf))
    assert base_c == 39, f"slice baseline cherokee runs x39 verbatim {base_c}"
    rng = random.Random(0xB22); cases = []
    hot = [o - SL_LO for o in CHER_OFFS]
    for i in range(6):
        cut = rng.randrange(200, len(buf))
        cases.append((f"slice-trunc{i}@{cut}", buf[:cut]))
    for i in range(6):
        m = bytearray(buf)
        for _ in range(rng.randrange(1, 5)):
            pos = max(0, min(len(m) - 1, rng.choice(hot) + rng.randrange(0, 40)))
            m[pos] ^= rng.randrange(1, 256)
        cases.append((f"slice-flip{i}incherokee", bytes(m)))
    assert len(cases) == 12
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.bin"; cp.write_bytes(data); ts = time.monotonic()
        c = len(cher_runs(cp.read_bytes())); el = time.monotonic() - ts
        assert el < 2.0 and 0 <= c <= 42, f"fuzz {nm} bounded cher={c}<=42"
        print(f"  FUZZ {nm} len={len(data)} cherokee-runs->{c} (base39) ({el:.4f}s)")
    tot = time.monotonic() - t0
    assert tot < 45, "fuzz total <45s"
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline reproduces task1 cherokee-run count x39 verbatim")
    shutil.rmtree(TMP, ignore_errors=True)
    assert not TMP.exists(), "scratch absent after fuzz"
    print(f"live OK: {VERDICT}; distinct39 singleton, classes 8/2/0/0/5, geo in-window x1")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed.txt").write_text("mutated: cherokee-run total expectation 39->40\n")
            check_live(flip_first=True)  # must FAIL at Task1 cherokee assert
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
