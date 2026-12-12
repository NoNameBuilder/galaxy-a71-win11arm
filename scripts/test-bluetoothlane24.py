#!/usr/bin/env python3
"""BLUETOOTHLANE24 harness: fifth dump run (len44) + dump5->SaveCoex neighborhood + fuzz (stdlib).

Basis quoted from lane23 (scripts/test-bluetoothlane23.py): maximal A-runs>=6 in qcbtfmuart7150.sys;
dump! oid exact-case runs x5 offset-sorted (action/connectAction/link/SCO-ESCO/A2DP-PAN-HID),
SaveCoexSendData++@0x58e68 / --@0x58e80 (lane18). Methods: gaps = consecutive start diffs;
tail neighborhood = A-runs with start in (lastdump_end, 0x58e68] (endpoint inclusive, stated);
gap-after-len44 within dump5 = none (it is last, position5) — reported gap to next A-run instead.
Seed: --seed flips dump-count expectation 5->6 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane24/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane24"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE24-SYSOK-LEN44POS5-TAIL7-DIST376-FUZZ12"
DUMP5 = [
    (0x58C18, 31, "dump! oid =(0x%x) action = (%d)"),
    (0x58C40, 38, "dump! oid =(0x%x) connectAction = (%d)"),
    (0x58C70, 71, "dump! oid =(0x%x) link handle = (%d) _profileType = (%d) _action = (%d)"),
    (0x58CC0, 40, "dump! oid =(0x%x) SCO/ESCO handle = (%d)"),
    (0x58CF0, 44, "dump! oid =(0x%x) A2DP/PAN/HID handle = (%d)")]
FIFTH = (0x58CF0, 44, "dump! oid =(0x%x) A2DP/PAN/HID handle = (%d)")
NEXT_AFTER = (0x58D20, "ShowRecList:dump--")
TAIL7 = [
    (0x58D20, 18, "ShowRecList:dump--"),
    (0x58D38, 54, "IsPairEntryExistInList: info! pair count = PairCnt(%d)"),
    (0x58D70, 80, "IsPairEntryExistInList: error! pair count greater than 1, oid(0x%x)  PairCnt(%d)"),
    (0x58DC8, 56, "IsPairEntryExistInList: info! need not check match entry"),
    (0x58E08, 45, "IsPairEntryExistInList: cur (0x%x) ret (0x%x)"),
    (0x58E38, 42, "AddEntryToList: error! entry malloc fail! "),
    (0x58E68, 18, "SaveCoexSendData++")]
SAVE2 = [(0x58E68, 18, "SaveCoexSendData++"), (0x58E80, 18, "SaveCoexSendData--")]
SL_LO, SL_HI = 0x58C00, 0x58F00

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def aruns(data):
    return [(m.start(), m.end(), m.group().decode()) for m in re.finditer(rb"[\x20-\x7e]{6,}", data)]
def counts(data):
    rs = [t for _, _, t in aruns(data)]
    return (sum(1 for t in rs if "dump! oid" in t), sum(1 for t in rs if "SaveCoexSendData" in t))
def len44_offset(data, base=0):
    for s, e, t in aruns(data):
        if e - s == 44 and "dump! oid" in t:
            return base + s
    return -1

def check_live(flip_first=False):
    sp = BTDIR / "qcbtfmuart7150.sys"
    assert sp.stat().st_size == SYS_SIZE and sha(sp) == SYS_SHA, "sys sha/size MATCH"
    print(f"TASK1 sys sha256={SYS_SHA} size={SYS_SIZE} MATCH")
    sd = sp.read_bytes(); ar = aruns(sd)
    # Task 1: fifth (len44) run
    print("TASK1 fifth run: dump5 offset-sorted re-derive; len44 row offset/FULL text (drift headline if differs):")
    dump = [(s, e - s, t) for s, e, t in ar if "dump! oid" in t]
    exp_n = 6 if flip_first else 5
    assert len(dump) == exp_n, f"dump runs x{exp_n} (baseline x5; seed flips to 6)"
    assert dump == DUMP5, "dump5 table exact MATCH lane23 (no drift)"
    fifth = [r for r in dump if r[1] == 44]
    assert len(fifth) == 1 and fifth[0] == FIFTH, "len44 run exact (A2DP/PAN/HID)"
    pos = dump.index(fifth[0]) + 1
    assert pos == 5, "len44 sorted position 5 (last) exact"
    for i, (s, ln, t) in enumerate(dump, 1):
        print(f"  DUMP[{i}] @{hex(s)} len={ln} {t!r}")
    print(f"  FIFTH position={pos}/5 @{hex(fifth[0][0])} len44 text={fifth[0][2]!r}")
    # Task 2: gaps
    print("TASK2 gaps recompute: sorted5 start-gaps (expect 40,48,80,48); gap into len44 + after it:")
    gaps = [dump[i + 1][0] - dump[i][0] for i in range(4)]
    assert gaps == [40, 48, 80, 48], "dump5 gaps exact MATCH lane22 (no drift)"
    gap_into = fifth[0][0] - dump[pos - 2][0] if pos >= 2 else -1
    assert gap_into == 48, "gap into len44 = 0x58cf0-0x58cc0 = 48 exact"
    li = ar.index([r for r in ar if r[0] == FIFTH[0]][0])
    nxt = ar[li + 1]
    assert (nxt[0], nxt[2]) == NEXT_AFTER and nxt[0] - FIFTH[0] == 48, "gap after len44 (to next A-run) 48 exact; within-dump5 after-gap none (last)"
    print(f"  GAPS {gaps}; into-len44 prev-start->its-start = {gap_into}B (0x58cf0-0x58cc0)")
    print(f"  GAPS after-len44 within dump5 = none (position5 last); to next A-run @{hex(nxt[0])} {nxt[2]!r} start-gap={nxt[0]-FIFTH[0]}B")
    # Task 3: tail neighborhood
    print("TASK3 tail neighborhood: A-runs>=6 starting in (lastdump_end, 0x58e68] (endpoint incl, stated):")
    last_end = dump[-1][0] + dump[-1][1]
    assert last_end == 0x58D1C, "lastdump end 0x58d1c exact"
    tail = [(s, e - s, t) for s, e, t in ar if last_end < s <= 0x58E68]
    assert tail == TAIL7, "tail x7 table exact"
    for s, ln, t in tail:
        print(f"  TAIL @{hex(s)} len={ln} {t!r}")
    dump_ci = [s for s, _, t in tail if "dump" in t.lower()]
    assert dump_ci == [0x58D20], "dump-CI in-between set x1 (@0x58d20 ShowRecList:dump--) exact"
    print(f"  TAIL count={len(tail)} (<=10 all logged); dump-CI in set x{len(dump_ci)} offsets {[hex(x) for x in dump_ci]}")
    # Task 4: SaveCoex recheck + distance
    print("TASK4 SaveCoex recheck (same pass) + distance lastdump.start -> SaveCoex++.start:")
    save = [(s, e - s, t) for s, e, t in ar if "SaveCoexSendData" in t]
    assert save == SAVE2, "SaveCoex pair exact MATCH lane18 (no drift)"
    dist = save[0][0] - dump[-1][0]
    assert dist == 376, "distance 0x58e68-0x58cf0=376 exact"
    for s, ln, t in save:
        print(f"  SAVE @{hex(s)} len={ln} {t!r}")
    print(f"  DIST lastdump.start {hex(dump[-1][0])} -> SaveCoex++.start {hex(save[0][0])} = {dist}B (0x58e68-0x58cf0=376 arithmetic)")
    # Task 5: fuzz
    print("TASK5 FUZZ rng=random.Random(0xB34) mutated slice copies x12 (6 trunc + 6 flip in 0x58c00-0x58f00 bytes) -> extractor, bounded <=12:")
    buf = sd[SL_LO:SL_HI]
    base = counts(buf)
    assert base == (5, 2), f"slice baseline (dump,SaveCoex) verbatim {base}"
    assert len44_offset(buf, SL_LO) == 0x58CF0, "slice len44 offset verbatim 0x58cf0"
    rng = random.Random(0xB34); cases = []
    hot = [o - SL_LO for o, _, _ in DUMP5] + [o - SL_LO for o, _, _ in SAVE2]
    for i in range(6):
        cut = rng.randrange(200, len(buf))
        cases.append((f"slice-trunc{i}@{cut}", buf[:cut]))
    for i in range(6):
        m = bytearray(buf)
        for _ in range(rng.randrange(1, 5)):
            pos = max(0, min(len(m) - 1, rng.choice(hot) + rng.randrange(0, 40)))
            m[pos] ^= rng.randrange(1, 256)
        cases.append((f"slice-flip{i}intail", bytes(m)))
    assert len(cases) == 12
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.bin"; cp.write_bytes(data); ts = time.monotonic()
        c = counts(cp.read_bytes()); el = time.monotonic() - ts
        assert el < 2.0 and all(v <= 12 for v in c), f"fuzz {nm} bounded {c}<=12"
        print(f"  FUZZ {nm} len={len(data)} (dump,Save)->{c} (base(5,2)) len44off={hex(len44_offset(cp.read_bytes(), SL_LO))} ({el:.4f}s)")
    tot = time.monotonic() - t0
    assert tot < 45, "fuzz total <45s"
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline reproduces len44-run offset 0x58cf0 verbatim")
    shutil.rmtree(TMP, ignore_errors=True)
    assert not TMP.exists(), "scratch absent after fuzz"
    print(f"live OK: {VERDICT}; fifth pos5, tail7 dumpCI1, dist376")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed.txt").write_text("mutated: dump-count expectation 5->6\n")
            check_live(flip_first=True)  # must FAIL at Task1 dump assert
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
