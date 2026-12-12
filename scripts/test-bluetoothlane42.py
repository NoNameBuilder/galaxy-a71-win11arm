#!/usr/bin/env python3
"""BLUETOOTHLANE42 harness: prev-row @0x58f48 full/stars + gap88 decomposition + Restore x2 + DEVICE_ stars x4 + fuzz (stdlib).

Basis quoted from lane41 (scripts/test-bluetoothlane41.py): maximal A-runs>=6 lane9 basis in
qcbtfmuart7150.sys; [coex] exact-substring census x19 whole sys; star-run regex \\[coex\\](\\*+)
(lane36 basis) list19; DEVICE_ CS method (lane41 quoted). Methods: CS substring containment
whole sys; gaps/intervening = start-offset arithmetic.
Seed: --seed flips coex-count 19->20 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane42/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane42"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE42-SYSOK-COEX19-PREV42ST9-GAP88-46-FUZZ12"
STARS_LANE41 = [10, 10, 5, 11, 13, 14, 9, 9, 8, 10, 8, 10, 10, 13, 13, 12, 12, 5, 12]
PREV_ROW = (0x58F48, 42, 9, "[coex]*********RestoreCoexSendData********")  # offset, len, stars, text
RESTORE2_OFFS = [0x58F48, 0x59080]
DEV_OFFS = [0x58FA0, 0x58FD0, 0x59018, 0x59048]
DEV_STARS = [8, 10, 8, 10]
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
    assert [s for s, _, _ in coex] == COEX19_OFFS, "coex19 offsets exact MATCH lane41 (no drift)"
    stars = [stars_of(t) for _, _, t in coex]
    assert stars == STARS_LANE41 and sum(stars) == 194, "star list/sum MATCH lane41 (no drift)"
    print(f"  COEX19 count={len(coex)} offsets+star-list MATCH lane41 (no drift); star-sum=194")
    # Task 2: prev-row recheck
    print(r"TASK2 prev-row @0x58f48 FULL recheck vs lane35 candidate (agree/differ plainly) + stars (regex \[coex\](\*+)):")
    sel = [i for i, r in enumerate(coex) if r[0] == 0x58F48]
    assert len(sel) == 1, "prev-row @0x58f48 x1 (drift headline)"
    i = sel[0]; s, ln, t = coex[i]
    assert (s, ln, stars[i], t) == PREV_ROW, "prev-row offset/len42/stars9/text AGREE with lane35 candidate plainly (no drift)"
    print(f"  PREV @{hex(s)} len={ln} stars={stars[i]} {t!r} AGREE plainly")
    # Task 3: gap88 decomposition
    print("TASK3 gap88 decomposition: START1-start - prev-start + intervening bytes arithmetic (candidates plainly):")
    start1 = 0x58FA0
    assert any(r[0] == start1 for r in coex), "START1 @0x58fa0 present exact"
    gap88 = start1 - s
    intervening = start1 - (s + ln)
    assert (gap88, intervening) == (88, 46), "gap88 + intervening46 exact (candidates CONFIRMED)"
    print(f"  GAP88 = 0x58fa0-0x58f48 = {gap88}B plainly; intervening = 0x58fa0-(0x58f48+{ln}) = {intervening}B plainly")
    # Task 4: Restore x2 recheck
    print("TASK4 RestoreCoexSendData CS census whole sys (expect2 candidate plainly): offsets + @0x58f48 membership:")
    rest = find(sd, "RestoreCoexSendData")
    assert [s for s, _, _ in rest] == RESTORE2_OFFS and len(rest) == 2, "Restore x2 offsets exact (expect2 CONFIRMED)"
    memb = any(s == 0x58F48 for s, _, _ in rest)
    assert memb, "@0x58f48 membership YES plainly"
    for s, ln, t in rest:
        print(f"  RESTORE @{hex(s)} len={ln} {t!r}")
    print(f"  RESTORE count={len(rest)} offsets {[hex(x) for x in RESTORE2_OFFS]}; @0x58f48 membership=YES plainly")
    # Task 5: DEVICE_ stars x4
    print(r"TASK5 DEVICE_ stars x4: rows containing CS 'ATH_PAL_IOCTL_DEVICE_' offsets + star-count ea (regex \[coex\](\*+)):")
    dev = find(sd, "ATH_PAL_IOCTL_DEVICE_")
    assert [s for s, _, _ in dev] == DEV_OFFS, "DEVICE_ offsets x4 exact MATCH lane41"
    dstars = [stars_of(t) for _, _, t in dev]
    assert dstars == DEV_STARS, "DEVICE_ stars [8,10,8,10] exact"
    for (s, ln, t), st in zip(dev, dstars):
        print(f"  DEV @{hex(s)} len={ln} stars={st} {t!r}")
    print(f"  DEV offsets {[hex(x) for x in DEV_OFFS]} stars={dstars}; START2-row(@0x58fd0) stars={dstars[1]} plainly")
    # Task 6: fuzz
    print("TASK6 FUZZ rng=random.Random(0xB46) mutated big-slice copies x12 (6 trunc + 6 flip, hot rows incl 0x58f00-0x59000) -> extractor, bounded <=25:")
    buf = sd[SL_LO:SL_HI]
    base = len(coex_runs(buf))
    assert base == 19, f"slice baseline [coex] x19 verbatim {base}"
    rng = random.Random(0xB46); cases = []
    hot = [o - SL_LO for o in COEX19_OFFS if 0x58F00 <= o < 0x59000]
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
    print(f"live OK: {VERDICT}; prev stars9, gap88/46, dev stars 8/10/8/10")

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
