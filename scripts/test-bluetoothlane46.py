#!/usr/bin/env python3
"""BLUETOOTHLANE46 harness: row@0x59110 placeholders + 'return false' census + next-row@0x593e0 gap + fuzz (stdlib).

Basis quoted from lane45 (scripts/test-bluetoothlane45.py): maximal A-runs>=6 lane9 basis in
qcbtfmuart7150.sys; [coex] exact-substring census x19 whole sys; leading-star regex \\[coex\\](\\*+)
(lane36 basis); placeholders regex %[0-9a-zA-Z%]* wide (lane23 basis). Methods: CS substring
containment whole sys / within x19 subset; gaps/intervening = start-offset arithmetic.
Seed: --seed flips coex-count 19->20 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane46/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane46"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE46-SYSOK-COEX19-RF4-GAP720-FUZZ12"
STARS_LANE45 = [10, 10, 5, 11, 13, 14, 9, 9, 8, 10, 8, 10, 10, 13, 13, 12, 12, 5, 12]
ROW59110 = (0x59110, 69, "[coex]*************HandleBluetoothHciEvent cmd._oid = 0 return false ")
RF_OFFS = [0x59110, 0x593E0, 0x59460, 0x594A0]
COEX19_OFFS = [0x47410, 0x47448, 0x586E8, 0x58730, 0x58E98, 0x58ED0, 0x58F08, 0x58F48, 0x58FA0,
               0x58FD0, 0x59018, 0x59048, 0x59080, 0x590A8, 0x59110, 0x593E0, 0x59430, 0x59460, 0x594A0]
SL_LO, SL_HI = 0x47400, 0x59500
STAR_RE = re.compile(r"\[coex\](\*+)")
PH_RE = re.compile(r"%[0-9a-zA-Z%]*")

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
    assert [s for s, _, _ in coex] == COEX19_OFFS, "coex19 offsets exact MATCH lane45 (no drift)"
    stars = [stars_of(t) for _, _, t in coex]
    assert stars == STARS_LANE45 and sum(stars) == 194, "star list/sum MATCH lane45 (no drift)"
    print(f"  COEX19 count={len(coex)} offsets+star-list MATCH lane45 (no drift); star-sum=194")
    # Task 2: row@0x59110 detail
    print("TASK2 row@0x59110 FULL recheck + '%'/placeholders + 'cmd._oid'/'= 0' substring counts plainly:")
    sel = [r for r in coex if r[0] == 0x59110]
    assert len(sel) == 1 and sel[0] == ROW59110, "row@0x59110 (offset,len69,text) exact MATCH lane45 (no drift)"
    s, ln, t = sel[0]
    ph = PH_RE.findall(t)
    assert t.count("%") == 0 and ph == [], "'%' count x0, placeholders [] exact"
    assert t.count("cmd._oid") == 1, "'cmd._oid' substring x1 exact"
    assert t.count("= 0") == 1, "'= 0' substring x1 exact"
    print(f"  ROW59110 @{hex(s)} len={ln} pct-count={t.count('%')} placeholders={ph} cmd._oid-x{t.count('cmd._oid')} eq0-x{t.count('= 0')} {t!r} (<=80c)")
    # Task 3: return false census whole sys
    print("TASK3 'return false' CS census whole sys: count + offsets (<=10) + memberships @0x59110/@0x593e0:")
    rf = find(sd, "return false")
    assert [s for s, _, _ in rf] == RF_OFFS and len(rf) == 4, "'return false' x4 offsets exact"
    m1 = any(s == 0x59110 for s, _, _ in rf)
    m2 = any(s == 0x593E0 for s, _, _ in rf)
    assert m1 and m2, "memberships @0x59110=YES @0x593e0=YES plainly ea"
    for s, ln, t in rf:
        print(f"  RF @{hex(s)} len={ln} {t!r}")
    print(f"  RF count={len(rf)} offsets {[hex(x) for x in RF_OFFS]}; @0x59110=YES @0x593e0=YES plainly")
    # Task 4: next-row gap
    print("TASK4 next-row gap: next [coex] after @0x59110 (0x593e0 candidate) + start-diff (720) + intervening (651):")
    idx = COEX19_OFFS.index(0x59110)
    nxt = coex[idx + 1]
    assert nxt[0] == 0x593E0, "next offset 0x593e0 exact (candidate CONFIRMED)"
    gap = nxt[0] - 0x59110
    intervening = nxt[0] - (0x59110 + 69)
    assert (gap, intervening) == (720, 651), "gap720 + intervening651 exact (candidates CONFIRMED)"
    print(f"  GAP next@{hex(nxt[0])} start-diff=0x593e0-0x59110={gap}B plainly; intervening=0x593e0-(0x59110+69)={intervening}B plainly")
    # Task 5: return false in-window (coex subset)
    print("TASK5 'return false' among [coex]x19 subset + rows-with-'return'(any) among x19 (subset of task3 numbers):")
    sub = [s for s, _, t in coex if "return false" in t]
    anyret = [s for s, _, t in coex if "return" in t]
    assert sub == RF_OFFS, "in-coex 'return false' subset == whole-sys x4 exact (all 4 are [coex] rows)"
    assert len(anyret) == 6, "rows-with-'return'(any) among x19 = x6 exact"
    print(f"  INCOEX return-false x{len(sub)} {[hex(x) for x in sub]} (subset==whole-sys plainly); any-'return' rows x{len(anyret)} {[hex(x) for x in anyret]}")
    # Task 6: fuzz
    print("TASK6 FUZZ rng=random.Random(0xB50) mutated big-slice copies x12 (6 trunc + 6 flip, hot rows incl 0x59080-0x59400) -> extractor, bounded <=25:")
    buf = sd[SL_LO:SL_HI]
    base = len(coex_runs(buf))
    assert base == 19, f"slice baseline [coex] x19 verbatim {base}"
    rng = random.Random(0xB50); cases = []
    hot = [o - SL_LO for o in COEX19_OFFS if 0x59080 <= o < 0x59400]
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
    print(f"live OK: {VERDICT}; rf4, gap720/651, anyret6")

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
