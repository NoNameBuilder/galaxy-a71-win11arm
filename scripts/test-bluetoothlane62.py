#!/usr/bin/env python3
"""BLUETOOTHLANE62 harness: row@0x48fb0 FULL (Parent FDO) + length-mismatch row@0x48e60 neighbors + Parent FDO census + tag_len census + fuzz (stdlib).

Basis quoted from lane61 (scripts/test-bluetoothlane61.py): maximal A-runs>=6 lane9 basis in
qcbtfmuart7150.sys; [coex] exact-substring census x19 whole sys; leading-star regex \\[coex\\](\\*+)
(lane36 basis). Methods: CS substring containment whole sys; neighbors = adjacent maximal A-runs
in file order; gaps = start-offset arithmetic.
Seed: --seed flips coex-count 19->20 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane62/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane62"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE62-SYSOK-COEX19-PARENTFDO1-TAGLEN2-FUZZ12"
STARS_LANE61 = [10, 10, 5, 11, 13, 14, 9, 9, 8, 10, 8, 10, 10, 13, 13, 12, 12, 5, 12]
ROW48FB0 = (0x48FB0, 47, "Parent FDO: %X, hardware ID: %s, serial No. %d.")
NEXT48FB0 = (0x48FE8, 23, "FdoCreateOneChildDevice")
MISMATCH = (0x48E60, 52, "length mis-match nvm_ptr->tag_len=%d,  TagLength=%d.")
PREV48E60 = (0x48E40, 25, "Got Tag %d from NVM data.")
TAGLEN2 = [(0x48DB8, 65, "length invalid. nvm_length=%d, nvm_index=%d, nvm_ptr->tag_len=%d "),
           (0x48E60, 52, "length mis-match nvm_ptr->tag_len=%d,  TagLength=%d.")]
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
    assert [s for s, _, _ in coex] == COEX19_OFFS, "coex19 offsets exact MATCH lane61 (no drift)"
    stars = [stars_of(t) for _, _, t in coex]
    assert stars == STARS_LANE61 and sum(stars) == 194, "star list/sum MATCH lane61 (no drift)"
    print(f"  COEX19 count={len(coex)} offsets+star-list MATCH lane61 (no drift); star-sum=194")
    # Task 2: row@0x48fb0 FULL
    print("TASK2 row@0x48fb0 FULL vs lane61 next-token (agree plainly) + prev==row@48f80 plainly + %X/%s/%d counts + next-A + gap:")
    idx2 = [j for j, r in enumerate(ar) if r[0] == 0x48FB0]
    assert len(idx2) == 1, "row@0x48fb0 x1 exact"
    i2 = idx2[0]
    assert (ar[i2][0], ar[i2][1] - ar[i2][0], ar[i2][2]) == ROW48FB0, "row@0x48fb0 offset/len47/text AGREE lane61 plainly (no drift)"
    assert ar[i2 - 1][0] == 0x48F80, "prev==row@0x48f80 recheck YES plainly"
    t2 = ar[i2][2]
    assert (t2.count("%X"), t2.count("%s"), t2.count("%d")) == (1, 1, 1), "placeholders %X/%s/%d counts x1/x1/x1 exact plainly"
    nxt2 = (ar[i2 + 1][0], ar[i2 + 1][1] - ar[i2 + 1][0], ar[i2 + 1][2])
    assert nxt2 == NEXT48FB0, "next-A @0x48fe8 len23 text exact (derived actuals)"
    gap2 = nxt2[0] - 0x48FB0
    assert gap2 == 56, "gap next-start minus 0x48fb0 = 56B exact plainly"
    print(f"  ROW48FB0 @{hex(ar[i2][0])} len={ROW48FB0[1]} %Xx{t2.count('%X')} %sx{t2.count('%s')} %dx{t2.count('%d')} {t2!r} (<=80c) AGREE plainly; prev@{hex(ar[i2-1][0])} YES plainly")
    print(f"  NEXT48FB0 @{hex(nxt2[0])} {nxt2[2][:60]!r} (<=60c); gap=0x48fe8-0x48fb0={gap2}B plainly")
    # Task 3: length-mismatch row + neighbors
    print("TASK3 length-mismatch row@0x48e60: len/text verbatim + next==NVMTAG6@48ea8 plainly + prev-A (<=60c log) + gap arithmetic:")
    idx3 = [j for j, r in enumerate(ar) if r[0] == 0x48E60]
    assert len(idx3) == 1, "mismatch row x1 exact"
    i3 = idx3[0]
    assert (ar[i3][0], ar[i3][1] - ar[i3][0], ar[i3][2]) == MISMATCH, "mismatch row offset/len52/text exact (derived actuals)"
    assert ar[i3 + 1][0] == 0x48EA8, "next==NVMTAG6@0x48ea8 recheck YES plainly"
    prev3 = (ar[i3 - 1][0], ar[i3 - 1][1] - ar[i3 - 1][0], ar[i3 - 1][2])
    assert prev3 == PREV48E60, "prev-A @0x48e40 len25 text exact (derived actuals)"
    gap3 = 0x48E60 - prev3[0]
    assert gap3 == 32, "gap 0x48e60-prev-start=32B exact plainly"
    print(f"  MISMATCH @{hex(MISMATCH[0])} len={MISMATCH[1]} {MISMATCH[2]!r} (<=80c); next@{hex(ar[i3+1][0])} YES plainly")
    print(f"  PREV48E60 @{hex(prev3[0])} {prev3[2][:60]!r} (<=60c log); gap=0x48e60-{hex(prev3[0])}={gap3}B plainly")
    # Task 4: Parent FDO census
    print("TASK4 Parent FDO CS run-census whole sys (expect1 candidate plainly — actuals stated) + @0x48fb0 membership:")
    pf = find(sd, "Parent FDO")
    assert [s for s, _, _ in pf] == [0x48FB0] and len(pf) == 1, "Parent FDO x1 exact (expect1 CONFIRMED)"
    memb = any(s == 0x48FB0 for s, _, _ in pf)
    assert memb, "@0x48fb0 membership YES plainly"
    print(f"  PARENTFDO count={len(pf)} offsets {[hex(s) for s, _, _ in pf]}; @0x48fb0 membership=YES plainly")
    # Task 5: tag_len census
    print("TASK5 tag_len CS run-census whole sys (derive actuals): count + offsets <=10 log:")
    tl = find(sd, "tag_len")
    assert tl == TAGLEN2, "tag_len x2 table exact (derived actuals plainly)"
    print(f"  TAGLEN count={len(tl)} offsets {[hex(s) for s, _, _ in tl]} plainly")
    # Task 6: fuzz
    print("TASK6 FUZZ rng=random.Random(0xB66) mutated big-slice copies x12 (6 trunc + 6 flip, hot rows incl 0x48e40-0x48ec0 + 0x48f90-0x48fe0) -> coex extractor, bounded <=25:")
    buf = sd[SL_LO:SL_HI]
    base = len(coex_runs(buf))
    assert base == 19, f"slice baseline [coex] x19 verbatim {base}"
    rng = random.Random(0xB66); cases = []
    hot = [o - SL_LO for o in (0x48E40, 0x48E60, 0x48EA8, 0x48FB0, 0x48FE8)]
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
    print(f"live OK: {VERDICT}; row48fb0 agree PH1/1/1 next gap56, mismatch prev gap32, parentfdo1, taglen2")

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
