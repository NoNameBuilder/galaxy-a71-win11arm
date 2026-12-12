#!/usr/bin/env python3
"""BLUETOOTHLANE96 harness: row@0x49508 FULL + SetAFH@0x48aa8 neighbors + FailFDOdeviface census + SetAFH census + fuzz (stdlib).

Basis quoted from lane95 (scripts/test-bluetoothlane95.py): maximal A-runs>=6 lane9 basis in
qcbtfmuart7150.sys; [coex] exact-substring census x19 whole sys; leading-star regex \\[coex\\](\\*+)
(lane36 basis). Methods: CS substring containment whole sys; neighbors = adjacent maximal A-runs
in file order; gaps = start-offset arithmetic.
Seed: --seed flips coex-count 19->20 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane96/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane96"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE96-SYSOK-COEX19-FAILFDODEVIFACE1-SETAFH1-FUZZ12"
STARS_LANE95 = [10, 10, 5, 11, 13, 14, 9, 9, 8, 10, 8, 10, 10, 13, 13, 12, 12, 5, 12]
ROW49508 = (0x49508, 48, "Failed to create FDO device interface, error:%X.")
NEXT49508 = (0x49540, 56, "UART physical port not yet ready!! Waiting for 500 ms...")
SETAFH = (0x48AA8, 12, "SetAFHStatus")
PREV48AA8 = (0x48A98, 7, "Disable")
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
    print("TASK1 re-derive [coex]x19 whole sys (drift headline count):")
    coex = coex_runs(sd)
    exp_n = 20 if flip_first else 19
    assert len(coex) == exp_n, f"[coex] runs x{exp_n} (baseline x19 expect; seed flips to 20; drift headline if !=19)"
    assert [s for s, _, _ in coex] == COEX19_OFFS, "coex19 offsets exact MATCH lane95 (no drift)"
    stars = [stars_of(t) for _, _, t in coex]
    assert stars == STARS_LANE95 and sum(stars) == 194, "star list/sum MATCH lane95 (no drift)"
    print(f"  COEX19 count={len(coex)} offsets+star-list MATCH lane95 (no drift); star-sum=194")
    print("TASK2 row@0x49508 FULL vs lane95 next-token (agree plainly) + prev==row@494d8 plainly + '%X' count + next-A (<=60c log+brief) + gap:")
    idx2 = [j for j, r in enumerate(ar) if r[0] == 0x49508]
    assert len(idx2) == 1, "row@0x49508 x1 exact"
    i2 = idx2[0]
    assert (ar[i2][0], ar[i2][1] - ar[i2][0], ar[i2][2]) == ROW49508, "row@0x49508 offset/len48/text AGREE lane95 plainly (no drift)"
    assert ar[i2 - 1][0] == 0x494D8, "prev==row@0x494d8 recheck YES plainly"
    t2 = ar[i2][2]
    assert t2.count("%X") == 1, "'%X' count x1 exact plainly (derived actuals)"
    nxt2 = (ar[i2 + 1][0], ar[i2 + 1][1] - ar[i2 + 1][0], ar[i2 + 1][2])
    assert nxt2 == NEXT49508, "next-A @0x49540 len56 text exact (derived actuals)"
    gap2 = nxt2[0] - 0x49508
    assert gap2 == 56, "gap next-start minus 0x49508 = 56B exact plainly"
    print(f"  ROW49508 @{hex(ar[i2][0])} len={ROW49508[1]} pctX-count={t2.count('%X')} {t2!r} (<=80c) AGREE plainly; prev@{hex(ar[i2-1][0])} YES plainly")
    print(f"  NEXT49508 @{hex(nxt2[0])} {nxt2[2][:60]!r} (<=60c); gap=0x49540-0x49508={gap2}B plainly")
    print("TASK3 SetAFH@0x48aa8 recheck (len12) + next==maskset@48ab8 plainly + prev-A (<=60c log) + gap:")
    idx3 = [j for j, r in enumerate(ar) if r[0] == 0x48AA8]
    assert len(idx3) == 1, "SetAFH row x1 exact (drift headline)"
    i3 = idx3[0]
    assert (ar[i3][0], ar[i3][1] - ar[i3][0], ar[i3][2]) == SETAFH, "SetAFH @0x48aa8 len12/text exact MATCH lane95 (no drift)"
    assert ar[i3 + 1][0] == 0x48AB8, "next==maskset@0x48ab8 recheck YES plainly"
    prev3 = (ar[i3 - 1][0], ar[i3 - 1][1] - ar[i3 - 1][0], ar[i3 - 1][2])
    assert prev3 == PREV48AA8, "prev-A @0x48a98 len7 text exact (derived actuals)"
    gap3 = 0x48AA8 - prev3[0]
    assert gap3 == 16, "gap 0x48aa8-prev-start=16B exact plainly"
    print(f"  SETAFH @{hex(SETAFH[0])} len={SETAFH[1]} {SETAFH[2]!r}; next@{hex(ar[i3+1][0])} YES plainly")
    print(f"  PREV48AA8 @{hex(prev3[0])} {prev3[2][:60]!r} (<=60c log); gap=0x48aa8-{hex(prev3[0])}={gap3}B plainly")
    print("TASK4 Failed to create FDO device interface CS run-census whole sys (expect1 candidate plainly — actuals stated) + @0x49508 membership:")
    fd = find(sd, "Failed to create FDO device interface")
    assert [s for s, _, _ in fd] == [0x49508] and len(fd) == 1, "FailFDOdeviface x1 exact (expect1 CONFIRMED)"
    memb = any(s == 0x49508 for s, _, _ in fd)
    assert memb, "@0x49508 membership YES plainly"
    print(f"  FAILFDODEVIFACE count={len(fd)} offsets {[hex(s) for s, _, _ in fd]}; @0x49508 membership=YES plainly")
    print("TASK5 SetAFHStatus CS run-census whole sys (derive actuals) + @0x48aa8 membership (numbers only):")
    sa = find(sd, "SetAFHStatus")
    assert [s for s, _, _ in sa] == [0x48AA8] and len(sa) == 1, "SetAFH-census x1 exact (derived actuals plainly)"
    memb5 = any(s == 0x48AA8 for s, _, _ in sa)
    assert memb5, "@0x48aa8 membership YES (numbers only)"
    print(f"  SETAFHC count={len(sa)} offsets {[hex(s) for s, _, _ in sa]}; @0x48aa8 membership=YES (numbers only)")
    print("TASK6 FUZZ rng=random.Random(0xB94) mutated big-slice copies x12 (6 trunc + 6 flip, hot rows incl 0x48a70-0x48ab0 + 0x494f0-0x49530) -> coex extractor, bounded <=25:")
    buf = sd[SL_LO:SL_HI]
    base = len(coex_runs(buf))
    assert base == 19, f"slice baseline [coex] x19 verbatim {base}"
    rng = random.Random(0xB94); cases = []
    hot = [o - SL_LO for o in (0x48A98, 0x48AA8, 0x48AB8, 0x494D8, 0x49508, 0x49540)]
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
    print(f"live OK: {VERDICT}; row49508 agree pctX1 next gap56, setafh prev gap16, failfdodeviface1, setafhc1")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed.txt").write_text("mutated: coex-count expectation 19->20\n")
            check_live(flip_first=True)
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
