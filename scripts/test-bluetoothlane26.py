#!/usr/bin/env python3
"""BLUETOOTHLANE26 harness: between7 full7 completion — bare5 texts/placeholders + PairCnt + gap88 + fuzz (stdlib).

Basis quoted from lane25 (scripts/test-bluetoothlane25.py): maximal A-runs>=6 in qcbtfmuart7150.sys;
between7 = A-runs starting in (lastdump_end=0x58d1c, SaveCoex++start=0x58e68] endpoint-inclusive;
suffix endswith ++/--/bare (lane17); placeholders regex %[0-9a-zA-Z%]* wide (lane23 basis).
Gap88 endpoints @0x58d70/@0x58dc8 re-derived in-code from max consecutive start-diff.
Seed: --seed flips between-count expectation 7->8 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane26/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane26"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE26-SYSOK-BET7-BARE5INFO2-GAP88-FUZZ12"
LO, HI = 0x58D1C, 0x58E68
BET7 = [
    (0x58D20, 18, "ShowRecList:dump--"),
    (0x58D38, 54, "IsPairEntryExistInList: info! pair count = PairCnt(%d)"),
    (0x58D70, 80, "IsPairEntryExistInList: error! pair count greater than 1, oid(0x%x)  PairCnt(%d)"),
    (0x58DC8, 56, "IsPairEntryExistInList: info! need not check match entry"),
    (0x58E08, 45, "IsPairEntryExistInList: cur (0x%x) ret (0x%x)"),
    (0x58E38, 42, "AddEntryToList: error! entry malloc fail! "),
    (0x58E68, 18, "SaveCoexSendData++")]
BARE5_PH = [["%d"], ["%x", "%d"], [], ["%x", "%x"], []]
PH_RE = re.compile(r"%[0-9a-zA-Z%]*")

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def aruns(data):
    return [(m.start(), m.end(), m.group().decode()) for m in re.finditer(rb"[\x20-\x7e]{6,}", data)]
def between(data):
    return [(s, e - s, t) for s, e, t in aruns(data) if LO < s <= HI]
def is_bare(t): return not (t.endswith("++") or t.endswith("--"))

def check_live(flip_first=False):
    sp = BTDIR / "qcbtfmuart7150.sys"
    assert sp.stat().st_size == SYS_SIZE and sha(sp) == SYS_SHA, "sys sha/size MATCH"
    print(f"TASK1 sys sha256={SYS_SHA} size={SYS_SIZE} MATCH")
    sd = sp.read_bytes(); ar = aruns(sd)
    # Task 1: full7 table
    print(f"TASK1 between7 full table: A-runs>=6 starting in ({hex(LO)},{hex(HI)}] — ALL 7 rows offset/len/FULL text verbatim:")
    bet = between(sd)
    exp_n = 8 if flip_first else 7
    assert len(bet) == exp_n, f"between runs x{exp_n} (baseline x7; seed flips to 8; drift headline if !=7)"
    assert bet == BET7, "between7 FULL table exact MATCH lane25 (no drift)"
    for i, (s, ln, t) in enumerate(bet, 1):
        suf = "++" if t.endswith("++") else ("--" if t.endswith("--") else "bare")
        print(f"  BET[{i}] @{hex(s)} len={ln} suffix={suf} {t!r}")
    print(f"  BET count={len(bet)} (no drift); bare5 shortlist rows 2-6 in log Task2")
    # Task 2: bare5 placeholders + info!
    print("TASK2 bare5: suffix-bare rows; placeholders regex %[0-9a-zA-Z%]* (lane23 wide); 'info!' substring count:")
    bare = [(s, ln, t) for s, ln, t in bet if is_bare(t)]
    assert len(bare) == 5 and bare == [r for r in BET7 if is_bare(r[2])], "bare5 subset exact"
    n_info = 0
    for (s, ln, t), ph in zip(bare, BARE5_PH):
        got = PH_RE.findall(t)
        assert got == ph, f"placeholders exact @{hex(s)}"
        has = "info!" in t
        n_info += 1 if has else 0
        print(f"  BARE @{hex(s)} len={ln} info!={'YES' if has else 'no'} placeholders={got} {t!r}")
    assert n_info == 2, "info! among bare5 x2 exact"
    print(f"  BARE info! x{n_info}/5 (pair-count info + need-not-check info; error!/cur/AddEntry none)")
    # Task 3: PairCnt run + neighbors
    print("TASK3 PairCnt run @0x58d38 re-extract (drift headline) + prev/next A-runs file-order (<=80c):")
    sel = [i for i, r in enumerate(ar) if r[0] == 0x58D38]
    assert len(sel) == 1, "PairCnt start @0x58d38 x1 (drift headline if !=0x58d38)"
    s, e, t = ar[sel[0]]
    assert (s, e - s, t) == (0x58D38, 54, "IsPairEntryExistInList: info! pair count = PairCnt(%d)"), "PairCnt text/len exact (no drift)"
    prev_r, next_r = ar[sel[0] - 1], ar[sel[0] + 1]
    assert (prev_r[0], prev_r[2]) == (0x58D20, "ShowRecList:dump--"), "prev == ShowRecList:dump-- exact (candidate CONFIRMED)"
    assert (next_r[0], next_r[2]) == (0x58D70, "IsPairEntryExistInList: error! pair count greater than 1, oid(0x%x)  PairCnt(%d)"), "next exact"
    print(f"  PAIRCNT @{hex(s)} len={e-s} {t!r}")
    print(f"  NB prev-A @{hex(prev_r[0])} {prev_r[2][:80]!r} (<=80c; ShowRecList candidate CONFIRMED)")
    print(f"  NB next-A @{hex(next_r[0])} {next_r[2][:80]!r} (<=80c)")
    # Task 4: gap88 pair re-derived
    print("TASK4 gap-88 endpoints re-derived (max consecutive start-diff): both texts <=100c + arithmetic:")
    gaps = [(bet[i + 1][0] - bet[i][0], bet[i], bet[i + 1]) for i in range(len(bet) - 1)]
    gmax, ga, gb = max(gaps, key=lambda g: g[0])
    assert gmax == 88 and (ga[0], gb[0]) == (0x58D70, 0x58DC8), "gap88 endpoints re-derived exact @0x58d70/@0x58dc8"
    print(f"  GAP88 prev @{hex(ga[0])} len={ga[1]} {ga[2][:100]!r}")
    print(f"  GAP88 next @{hex(gb[0])} len={gb[1]} {gb[2][:100]!r}")
    print(f"  GAP88 arithmetic nextstart-prevstart = {hex(gb[0])}-{hex(ga[0])} = {gmax}B (start-diff, stated)")
    # Task 5: fuzz (full copies, mutations confined to between region; extractor=between census)
    print("TASK5 FUZZ rng=random.Random(0xB36) mutated sys copies x12 (6 trunc + 6 flip confined to between region) -> extractor, bounded <=12:")
    base = len(between(sd))
    assert base == 7, f"baseline between7 count verbatim {base}"
    rng = random.Random(0xB36); cases = []
    for i in range(6):
        cut = rng.randrange(LO + 200, HI + 2000)
        cases.append((f"trunc{i}@{hex(cut)}", sd[:cut]))
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 5)):
            m[rng.randrange(LO + 1, HI + 1)] ^= rng.randrange(1, 256)
        cases.append((f"flip{i}inbetween", bytes(m)))
    assert len(cases) == 12
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.bin"; cp.write_bytes(data); ts = time.monotonic()
        c = len(between(cp.read_bytes())); el = time.monotonic() - ts
        assert el < 2.0 and 0 <= c <= 12, f"fuzz {nm} bounded between={c}<=12"
        print(f"  FUZZ {nm} len={len(data)} between->{c} (base7) ({el:.4f}s)")
    tot = time.monotonic() - t0
    assert tot < 45, "fuzz total <45s"
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline reproduces between7 count x7 verbatim")
    shutil.rmtree(TMP, ignore_errors=True)
    assert not TMP.exists(), "scratch absent after fuzz"
    print(f"live OK: {VERDICT}; bare5 info2, PairCnt prev confirmed, gap88 re-derived")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed.txt").write_text("mutated: between-count expectation 7->8\n")
            check_live(flip_first=True)  # must FAIL at Task1 between assert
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
