#!/usr/bin/env python3
"""BLUETOOTHLANE87 harness: row@0x49328 FULL + set-maxpower@0x48b98 neighbors + GPIO recount + set-max census + fuzz (stdlib).

Basis quoted from lane86 (scripts/test-bluetoothlane86.py): maximal A-runs>=6 lane9 basis in
qcbtfmuart7150.sys; [coex] exact-substring census x19 whole sys; leading-star regex \\[coex\\](\\*+)
(lane36 basis). Methods: CS substring containment whole sys; neighbors = adjacent maximal A-runs
in file order; gaps = start-offset arithmetic.
Seed: --seed flips coex-count 19->20 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane87/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane87"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE87-SYSOK-COEX19-GPIOCONN2RX-SETMAX1-FUZZ12"
STARS_LANE86 = [10, 10, 5, 11, 13, 14, 9, 9, 8, 10, 8, 10, 10, 13, 13, 12, 12, 5, 12]
ROW49328 = (0x49328, 72, "GPIO Connection, For 10.5.1, don't store the GPIO resource for cherokee.")
NEXT49328 = (0x49378, 33, "Memory, Start: 0x%X, Length: 0x%X")
SETMAX = (0x48B98, 42, "set maximum power level[0x00-0x09] to 0x%X")
PREV48B98 = (0x48B68, 42, "no registry to change starting power level")
GPIO2_OFFS = [0x492F8, 0x49328]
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
    assert [s for s, _, _ in coex] == COEX19_OFFS, "coex19 offsets exact MATCH lane86 (no drift)"
    stars = [stars_of(t) for _, _, t in coex]
    assert stars == STARS_LANE86 and sum(stars) == 194, "star list/sum MATCH lane86 (no drift)"
    print(f"  COEX19 count={len(coex)} offsets+star-list MATCH lane86 (no drift); star-sum=194")
    # Task 2: row@0x49328 FULL
    print("TASK2 row@0x49328 FULL (len72) + prev==row@492f8 plainly + '%X' count + next-A (<=60c log+brief) + gap:")
    idx2 = [j for j, r in enumerate(ar) if r[0] == 0x49328]
    assert len(idx2) == 1, "row@0x49328 x1 exact"
    i2 = idx2[0]
    assert (ar[i2][0], ar[i2][1] - ar[i2][0], ar[i2][2]) == ROW49328, "row@0x49328 offset/len72/text exact MATCH lane86 next-token (no drift)"
    assert ar[i2 - 1][0] == 0x492F8, "prev==row@0x492f8 recheck YES plainly"
    t2 = ar[i2][2]
    assert t2.count("%X") == 0, "'%X' count x0 exact plainly (derived actuals)"
    nxt2 = (ar[i2 + 1][0], ar[i2 + 1][1] - ar[i2 + 1][0], ar[i2 + 1][2])
    assert nxt2 == NEXT49328, "next-A @0x49378 len33 text exact (derived actuals)"
    gap2 = nxt2[0] - 0x49328
    assert gap2 == 80, "gap next-start minus 0x49328 = 80B exact plainly"
    print(f"  ROW49328 @{hex(ar[i2][0])} len={ROW49328[1]} pctX-count={t2.count('%X')} {t2!r} (<=80c); prev@{hex(ar[i2-1][0])} YES plainly")
    print(f"  NEXT49328 @{hex(nxt2[0])} {nxt2[2][:60]!r} (<=60c); gap=0x49378-0x49328={gap2}B plainly")
    # Task 3: set-maxpower row + neighbors
    print("TASK3 set-maxpower@0x48b98: len/text FULL log (brief <=80c) + next==noregistry-maxpower@48bc8 plainly + '%X'/'%x' counts (lane86 token actuals) + prev-A + gap:")
    idx3 = [j for j, r in enumerate(ar) if r[0] == 0x48B98]
    assert len(idx3) == 1, "set-maxpower row x1 exact"
    i3 = idx3[0]
    assert (ar[i3][0], ar[i3][1] - ar[i3][0], ar[i3][2]) == SETMAX, "set-maxpower offset/len42/text exact (derived actuals)"
    t3 = ar[i3][2]
    assert (t3.count("%X"), t3.count("%x")) == (1, 0), "'%X'/'%x' counts x1/x0 exact plainly (lane86 token actuals CONFIRMED)"
    assert ar[i3 + 1][0] == 0x48BC8, "next==noregistry-maxpower@0x48bc8 recheck YES plainly"
    prev3 = (ar[i3 - 1][0], ar[i3 - 1][1] - ar[i3 - 1][0], ar[i3 - 1][2])
    assert prev3 == PREV48B98, "prev-A @0x48b68 len42 text exact (derived actuals)"
    gap3 = 0x48B98 - prev3[0]
    assert gap3 == 48, "gap 0x48b98-prev-start=48B exact plainly"
    print(f"  SETMAX @{hex(SETMAX[0])} len={SETMAX[1]} pctX-count={t3.count('%X')} pctx-count={t3.count('%x')} {SETMAX[2]!r} (<=80c); next@{hex(ar[i3+1][0])} YES plainly")
    print(f"  PREV48B98 @{hex(prev3[0])} {prev3[2][:60]!r} (<=60c log); gap=0x48b98-{hex(prev3[0])}={gap3}B plainly")
    # Task 4: GPIO Connection recount
    print("TASK4 GPIO Connection CS run-census whole sys (lane86 method re-derived; expect2 candidate plainly — actuals stated) + offsets <=5 log + @0x49328 membership:")
    gp = find(sd, "GPIO Connection")
    assert [s for s, _, _ in gp] == GPIO2_OFFS and len(gp) == 2, "GPIOConn x2 offsets exact (expect2 CONFIRMED)"
    memb = any(s == 0x49328 for s, _, _ in gp)
    assert memb, "@0x49328 membership YES plainly"
    print(f"  GPIOCONN count={len(gp)} offsets {[hex(s) for s, _, _ in gp]}; @0x49328 membership=YES plainly (expect2 CONFIRMED)")
    # Task 5: set maximum power level census
    print("TASK5 'set maximum power level' CS run-census whole sys (expect1 candidate plainly — actuals stated): count + offset log:")
    sm = find(sd, "set maximum power level")
    assert [s for s, _, _ in sm] == [0x48B98] and len(sm) == 1, "set-maxpower-census x1 exact (expect1 CONFIRMED)"
    print(f"  SETMAXC count={len(sm)} offsets {[hex(s) for s, _, _ in sm]} plainly")
    # Task 6: fuzz
    print("TASK6 FUZZ rng=random.Random(0xB8B) mutated big-slice copies x12 (6 trunc + 6 flip, hot rows incl 0x48b80-0x48bc0 + 0x49310-0x49360) -> coex extractor, bounded <=25:")
    buf = sd[SL_LO:SL_HI]
    base = len(coex_runs(buf))
    assert base == 19, f"slice baseline [coex] x19 verbatim {base}"
    rng = random.Random(0xB8B); cases = []
    hot = [o - SL_LO for o in (0x48B68, 0x48B98, 0x48BC8, 0x492F8, 0x49328, 0x49378)]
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
    print(f"live OK: {VERDICT}; row49328 pctX0 next gap80, setmax pctX1/pctx0 prev gap48, gpioconn2rx, setmaxc1")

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
