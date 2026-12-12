#!/usr/bin/env python3
"""BLUETOOTHLANE20 harness: window dump-7 verbatim + boundary crosser @0x58ae0 + Rec7 overlap + fuzz (stdlib).

Basis quoted from lane19 (scripts/test-bluetoothlane19.py): maximal A-runs>=6 in qcbtfmuart7150.sys;
window [0x58b00,0x59000) START-IN membership (overlapping x26 with crosser @0x58ae0);
inter-run gap = next_start - prev_end (lane19 plain method). dump/Rec/oid tests CI substring on
lower() text; '!' is CS char presence. Seed: --seed flips dump-count expectation 7->8 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane20/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane20"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE20-SYSOK-DUMP7-CROSSER49-RECINT2-FUZZ12"
LO, HI = 0x58B00, 0x59000
DUMP7 = [  # (offset, len, text)
    (0x58C00, 19, "ShowRecList: dump++"),
    (0x58C18, 31, "dump! oid =(0x%x) action = (%d)"),
    (0x58C40, 38, "dump! oid =(0x%x) connectAction = (%d)"),
    (0x58C70, 71, "dump! oid =(0x%x) link handle = (%d) _profileType = (%d) _action = (%d)"),
    (0x58CC0, 40, "dump! oid =(0x%x) SCO/ESCO handle = (%d)"),
    (0x58CF0, 44, "dump! oid =(0x%x) A2DP/PAN/HID handle = (%d)"),
    (0x58D20, 18, "ShowRecList:dump--")]
CROSSER = (0x58AE0, 0x58B11, "IsSaveRestoreCoexData: info! OID_ATH_COEX_INQUIRY")
PREV_TXT = "status is not match with usermode livelog==========="
NEXT_TXT = "IsSaveRestoreCoexData: info! OID_ATH_COEX_CONNECT_PROCEDURE"
REC7_OFFS = [0x58B18, 0x58B58, 0x58B90, 0x58BC8, 0x58C00, 0x58D20, 0x58F48]

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def aruns(data):
    return [(m.start(), m.end(), m.group().decode()) for m in re.finditer(rb"[\x20-\x7e]{6,}", data)]
def dump_count(data):
    return sum(1 for s, _, t in aruns(data) if LO <= s < HI and "dump" in t.lower())

def check_live(flip_first=False):
    sp = BTDIR / "qcbtfmuart7150.sys"
    assert sp.stat().st_size == SYS_SIZE and sha(sp) == SYS_SHA, "sys sha/size MATCH"
    print(f"TASK1 sys sha256={SYS_SHA} size={SYS_SIZE} MATCH")
    sd = sp.read_bytes(); ar = aruns(sd)
    win = [r for r in ar if LO <= r[0] < HI]
    assert len(win) == 25, "window25 start-in reproduced (lane19 basis)"
    # Task 1: dump7
    print("TASK1 dump7: window start-in runs containing 'dump' CI — ALL texts verbatim + oid/'!' presence:")
    dump = [(s, e - s, t) for s, e, t in win if "dump" in t.lower()]
    exp_d = 8 if flip_first else 7
    assert len(dump) == exp_d, f"dump runs x{exp_d} (baseline x7; seed flips to 8; drift headline if !=7)"
    assert dump == DUMP7, "dump7 table exact"
    c_oid = sum(1 for _, _, t in dump if "oid" in t.lower())
    c_bang = sum(1 for _, _, t in dump if "!" in t)
    assert (c_oid, c_bang) == (5, 5), "oid x5 / '!' x5 exact (dump! runs only; ShowRecList runs neither)"
    for s, ln, t in dump:
        print(f"  DUMP @{hex(s)} len={ln} oid={'YES' if 'oid' in t.lower() else 'no'} bang={'YES' if '!' in t else 'no'} {t!r}")
    print(f"  DUMP oid-present x{c_oid} bang-present x{c_bang} (5 dump! runs; 2 ShowRecList runs have neither)")
    # Task 2: crosser
    print("TASK2 boundary crosser @0x58ae0: maximal A-run re-extract + window-entry arithmetic + A-order neighbors:")
    ci = [i for i, r in enumerate(ar) if r[0] == 0x58AE0]
    assert len(ci) == 1, "crosser start @0x58ae0 x1 (drift headline if start!=0x58ae0)"
    s, e, t = ar[ci[0]]
    assert (s, e, t) == CROSSER, "crosser full text/end exact"
    assert e > LO, f"crosser enters window: end {hex(e)} > LO {hex(LO)} by {e-LO}B"
    print(f"  CROSS @{hex(s)}..{hex(e)} len={e-s} text={t!r}")
    print(f"  CROSS enters window YES: end {hex(e)} - LO {hex(LO)} = {e-LO}B inside (start {hex(s)} < LO, hence start-in x25 excludes it)")
    prev_r, next_r = ar[ci[0] - 1], ar[ci[0] + 1]
    assert prev_r[2] == PREV_TXT and next_r[2] == NEXT_TXT, "crosser neighbors exact"
    print(f"  NB prev-A @{hex(prev_r[0])} {prev_r[2][:80]!r} (<=80c)")
    print(f"  NB next-A @{hex(next_r[0])} {next_r[2][:80]!r} (<=80c; first start-in window run)")
    # Task 3: Rec7 + intersection
    print("TASK3 Rec7: window runs containing 'Rec' CI — shortlist first40c+len; dump∩Rec intersection offsets:")
    rec = [(s, e - s, t) for s, e, t in win if "rec" in t.lower()]
    assert [s for s, _, _ in rec] == REC7_OFFS, "Rec7 offsets exact x7"
    for s, ln, t in rec:
        print(f"  REC @{hex(s)} len={ln} {t[:40]!r} (first40c)")
    inter = sorted({s for s, _, _ in dump} & {s for s, _, _ in rec})
    assert inter == [0x58C00, 0x58D20], "dump∩Rec x2 (ShowRecList pair) exact"
    print(f"  INTER dump∩Rec x{len(inter)} offsets {[hex(x) for x in inter]} (the two ShowRecList runs)")
    # Task 4: gaps >10
    print("TASK4 window25 inter-run gaps (next_start-prev_end, lane19 method): count >10B (lane19 largest was 10B — drift statement):")
    gaps = [(win[i + 1][0] - win[i][1], win[i][0], win[i + 1][0]) for i in range(len(win) - 1)]
    big = [g for g in gaps if g[0] > 10]
    assert big == [] and max(g[0] for g in gaps) == 10, "gaps>10 x0, max10 MATCH lane19 (no drift)"
    sts = [win[i + 1][0] - win[i][0] for i in range(len(win) - 1)]
    print(f"  GAPS inter-run>10B x{len(big)} (list<=5 empty); max inter-run gap={max(g[0] for g in gaps)}B MATCH lane19 (no drift)")
    print(f"  GAPS start-to-start diffs plain: min={min(sts)}B max={max(sts)}B over {len(sts)} consecutive pairs")
    # Task 5: fuzz (mutations confined to window bytes of full-sys copies)
    print("TASK5 FUZZ rng=random.Random(0xB30) mutated full-sys copies x12 (flips/trunc in window bytes) -> dump extractor, bounded <=30:")
    base = dump_count(sd)
    assert base == 7, f"baseline dump7 count verbatim {base}"
    rng = random.Random(0xB30); cases = []
    for i in range(6):
        cut = rng.randrange(LO + 200, HI + 2000)
        cases.append((f"trunc{i}@{hex(cut)}", sd[:cut]))
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 5)):
            m[rng.randrange(LO, HI)] ^= rng.randrange(1, 256)
        cases.append((f"flip{i}inwindow", bytes(m)))
    assert len(cases) == 12
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.bin"; cp.write_bytes(data); ts = time.monotonic()
        c = dump_count(cp.read_bytes()); el = time.monotonic() - ts
        assert el < 2.0 and 0 <= c <= 30, f"fuzz {nm} bounded dump={c}<=30"
        print(f"  FUZZ {nm} len={len(data)} dumpCI->{c} (base7) ({el:.4f}s)")
    tot = time.monotonic() - t0
    assert tot < 45, "fuzz total <45s"
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline reproduces dump7 count x7 verbatim")
    shutil.rmtree(TMP, ignore_errors=True)
    assert not TMP.exists(), "scratch absent after fuzz"
    print(f"live OK: {VERDICT}; oid5/bang5, crosser end0x58b11 (+17B), inter2")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed.txt").write_text("mutated: dump-count expectation 7->8\n")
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
