#!/usr/bin/env python3
"""BLUETOOTHLANE25 harness: between7 (lastdump_end -> SaveCoex++) texts/classes/gaps/suffixes + fuzz (stdlib).

Basis quoted from lane24 (scripts/test-bluetoothlane24.py): maximal A-runs>=6 in qcbtfmuart7150.sys;
dump5 last run A2DP/PAN/HID @0x58cf0 len44, lastdump_end=0x58d1c re-derived in-code (not assumed);
SaveCoexSendData++ start 0x58e68 re-derived in-code. Between7 = A-runs with start in
(lastdump_end, savepp_start] (endpoint inclusive, lane24 method). Classes: 'dump' CI substring,
'ShowRecList'/'SaveCoex' exact-case substrings, '%' CS char (overlaps allowed). Suffix by
endswith ++/--/bare (lane17 method). Gaps = consecutive start diffs.
Seed: --seed flips between-count expectation 7->8 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane25/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane25"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE25-SYSOK-BET7-NODRIFT-GAP88-FUZZ12"
BET7 = [
    (0x58D20, 18, "ShowRecList:dump--"),
    (0x58D38, 54, "IsPairEntryExistInList: info! pair count = PairCnt(%d)"),
    (0x58D70, 80, "IsPairEntryExistInList: error! pair count greater than 1, oid(0x%x)  PairCnt(%d)"),
    (0x58DC8, 56, "IsPairEntryExistInList: info! need not check match entry"),
    (0x58E08, 45, "IsPairEntryExistInList: cur (0x%x) ret (0x%x)"),
    (0x58E38, 42, "AddEntryToList: error! entry malloc fail! "),
    (0x58E68, 18, "SaveCoexSendData++")]
BET_GAPS = [24, 56, 88, 64, 48, 48]
LASTDUMP_START, LASTDUMP_END, SAVEPP_START = 0x58CF0, 0x58D1C, 0x58E68

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def aruns(data):
    return [(m.start(), m.end(), m.group().decode()) for m in re.finditer(rb"[\x20-\x7e]{6,}", data)]
def between(data, lo=LASTDUMP_END, hi=SAVEPP_START):
    return [(s, e - s, t) for s, e, t in aruns(data) if lo < s <= hi]
def suffix(t): return "++" if t.endswith("++") else ("--" if t.endswith("--") else "bare")

def check_live(flip_first=False):
    sp = BTDIR / "qcbtfmuart7150.sys"
    assert sp.stat().st_size == SYS_SIZE and sha(sp) == SYS_SHA, "sys sha/size MATCH"
    print(f"TASK1 sys sha256={SYS_SHA} size={SYS_SIZE} MATCH")
    sd = sp.read_bytes(); ar = aruns(sd)
    # boundaries re-derived from actuals
    dump = [r for r in ar if "dump! oid" in r[2]]
    assert len(dump) == 5 and dump[-1][0] == LASTDUMP_START and dump[-1][1] == LASTDUMP_END, "lastdump start/end re-derived exact (lane24 basis)"
    spp = [r for r in ar if r[2] == "SaveCoexSendData++"]
    assert len(spp) == 1 and spp[0][0] == SAVEPP_START, "SaveCoex++ start re-derived exact"
    print(f"TASK1 boundaries re-derived: lastdump_end={hex(dump[-1][1])} SavePP_start={hex(spp[0][0])} (interval (end,start] endpoint-incl):")
    # Task 1: between7
    bet = between(sd)
    exp_n = 8 if flip_first else 7
    assert len(bet) == exp_n, f"between runs x{exp_n} (baseline x7 expect; seed flips to 8; drift headline if !=7)"
    assert bet == BET7, "between7 table exact MATCH lane24 (no drift)"
    for s, ln, t in bet:
        print(f"  BET @{hex(s)} len={ln} {t!r}")
    print(f"  BET count={len(bet)} MATCH lane24 expect7 (no drift)")
    # Task 2: classes
    print("TASK2 classes: dump-CI / ShowRecList-exact / SaveCoex-exact / '%' CS (overlaps stated):")
    c_dump = [s for s, _, t in bet if "dump" in t.lower()]
    c_show = [s for s, _, t in bet if "ShowRecList" in t]
    c_save = [s for s, _, t in bet if "SaveCoex" in t]
    c_pct = [s for s, _, t in bet if "%" in t]
    assert c_dump == [0x58D20] and c_show == [0x58D20] and c_save == [0x58E68], "dump1/Show1/Save1 offsets exact (ShowRecList:dump-- @0x58d20 MATCH lane19/24)"
    assert c_pct == [0x58D38, 0x58D70, 0x58E08], "%-carrying runs x3 exact"
    for s, ln, t in bet:
        print(f"  CLS @{hex(s)} dumpCI={'Y' if 'dump' in t.lower() else 'n'} ShowEx={'Y' if 'ShowRecList' in t else 'n'} SaveEx={'Y' if 'SaveCoex' in t else 'n'} pct={'Y' if '%' in t else 'n'}")
    print(f"  CLS dumpCI x{len(c_dump)} ShowRecListEx x{len(c_show)} SaveCoexEx x{len(c_save)} pct x{len(c_pct)} (overlap: @0x58d20 dump+Show both)")
    # Task 3: gaps
    print("TASK3 gaps: 6 consecutive start-diffs + lastdump.start->first-between-start; largest pair:")
    gaps = [bet[i + 1][0] - bet[i][0] for i in range(len(bet) - 1)]
    assert gaps == BET_GAPS, "between gaps exact"
    pre = bet[0][0] - LASTDUMP_START
    assert pre == 48, "lastdump.start->first-between = 0x58d20-0x58cf0 = 48 exact"
    mi = gaps.index(max(gaps))
    assert max(gaps) == 88 and (bet[mi][0], bet[mi + 1][0]) == (0x58D70, 0x58DC8), "largest gap 88 @0x58d70->0x58dc8 exact"
    print(f"  GAPS 6-diffs={gaps}; pre-gap lastdump.start->first={pre}B; largest={max(gaps)}B between starts {hex(bet[mi][0])} -> {hex(bet[mi+1][0])}")
    # Task 4: suffixes
    print("TASK4 suffixes (endswith ++/--/bare, lane17 method) per between-run:")
    sufs = [suffix(t) for _, _, t in bet]
    assert sufs == ["--", "bare", "bare", "bare", "bare", "bare", "++"], "suffix sequence exact"
    for (s, ln, t), sf in zip(bet, sufs):
        print(f"  SUF @{hex(s)} class={sf} {t!r}")
    print(f"  SUF counts ++ x{sufs.count('++')} -- x{sufs.count('--')} bare x{sufs.count('bare')}")
    # Task 5: fuzz (full copies; mutations confined to (lastdump_end, savepp] bytes; extractor=between census)
    print("TASK5 FUZZ rng=random.Random(0xB35) mutated sys copies x12 (6 trunc + 6 flip confined to between-region bytes) -> extractor, bounded <=12:")
    base = len(between(sd))
    assert base == 7, f"baseline between-count x7 verbatim {base}"
    rng = random.Random(0xB35); cases = []
    for i in range(6):
        cut = rng.randrange(LASTDUMP_END + 200, SAVEPP_START + 2000)
        cases.append((f"trunc{i}@{hex(cut)}", sd[:cut]))
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 5)):
            m[rng.randrange(LASTDUMP_END + 1, SAVEPP_START + 1)] ^= rng.randrange(1, 256)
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
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline reproduces between-count x7 verbatim")
    shutil.rmtree(TMP, ignore_errors=True)
    assert not TMP.exists(), "scratch absent after fuzz"
    print(f"live OK: {VERDICT}; classes dump1/show1/save1/pct3, largest gap88")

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
