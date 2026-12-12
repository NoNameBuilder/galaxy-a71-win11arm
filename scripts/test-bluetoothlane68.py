#!/usr/bin/env python3
"""BLUETOOTHLANE68 harness: row@0x490c0 FULL + tag_len-1st@0x48db8 neighbors + UART_H4 census + FdoRemove-2nd@0x4bf90 + fuzz (stdlib).

Basis quoted from lane67 (scripts/test-bluetoothlane67.py): maximal A-runs>=6 lane9 basis in
qcbtfmuart7150.sys; [coex] exact-substring census x19 whole sys; leading-star regex \\[coex\\](\\*+)
(lane36 basis). Methods: CS substring containment whole sys; neighbors = adjacent maximal A-runs
in file order; gaps = start-offset arithmetic.
Seed: --seed flips coex-count 19->20 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane68/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane68"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE68-SYSOK-COEX19-UARTH4-1-FDO2ND-FUZZ12"
STARS_LANE67 = [10, 10, 5, 11, 13, 14, 9, 9, 8, 10, 8, 10, 10, 13, 13, 12, 12, 5, 12]
ROW490C0 = (0x490C0, 19, "QCA_SHB\\UART_H4_CHE")
NEXT490C0 = (0x490D8, 22, "+FdoIsAllChildPowerOff")
TAGLEN1ST = (0x48DB8, 65, "length invalid. nvm_length=%d, nvm_index=%d, nvm_ptr->tag_len=%d ")
PREV48DB8 = (0x48DA8, 12, "SetNVMTag192")
FDO2ND = (0x4BF90, 37, "FdoRemoveOneChildDevice status=0x%x. ")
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
    assert [s for s, _, _ in coex] == COEX19_OFFS, "coex19 offsets exact MATCH lane67 (no drift)"
    stars = [stars_of(t) for _, _, t in coex]
    assert stars == STARS_LANE67 and sum(stars) == 194, "star list/sum MATCH lane67 (no drift)"
    print(f"  COEX19 count={len(coex)} offsets+star-list MATCH lane67 (no drift); star-sum=194")
    # Task 2: row@0x490c0 FULL
    print("TASK2 row@0x490c0 FULL vs lane67 next-token (agree plainly) + prev==row@490a8 plainly + next-A (<=60c log+brief) + gap:")
    idx2 = [j for j, r in enumerate(ar) if r[0] == 0x490C0]
    assert len(idx2) == 1, "row@0x490c0 x1 exact"
    i2 = idx2[0]
    assert (ar[i2][0], ar[i2][1] - ar[i2][0], ar[i2][2]) == ROW490C0, "row@0x490c0 offset/len19/text AGREE lane67 plainly (no drift)"
    assert ar[i2 - 1][0] == 0x490A8, "prev==row@0x490a8 recheck YES plainly"
    nxt2 = (ar[i2 + 1][0], ar[i2 + 1][1] - ar[i2 + 1][0], ar[i2 + 1][2])
    assert nxt2 == NEXT490C0, "next-A @0x490d8 len22 text exact (derived actuals)"
    gap2 = nxt2[0] - 0x490C0
    assert gap2 == 24, "gap next-start minus 0x490c0 = 24B exact plainly"
    print(f"  ROW490C0 @{hex(ar[i2][0])} len={ROW490C0[1]} {ROW490C0[2]!r} (<=80c) AGREE plainly; prev@{hex(ar[i2-1][0])} YES plainly")
    print(f"  NEXT490C0 @{hex(nxt2[0])} {nxt2[2][:60]!r} (<=60c); gap=0x490d8-0x490c0={gap2}B plainly")
    # Task 3: tag_len-1st row + neighbors
    print("TASK3 tag_len-1st row@0x48db8: len/text verbatim + next==TagNumber@48e00 plainly (gap72 lane67 basis) + prev-A (<=60c log) + gap:")
    idx3 = [j for j, r in enumerate(ar) if r[0] == 0x48DB8]
    assert len(idx3) == 1, "tag_len-1st row x1 exact"
    i3 = idx3[0]
    assert (ar[i3][0], ar[i3][1] - ar[i3][0], ar[i3][2]) == TAGLEN1ST, "tag_len-1st offset/len65/text exact (derived actuals)"
    assert ar[i3 + 1][0] == 0x48E00 and (ar[i3 + 1][0] - ar[i3][0]) == 72, "next==TagNumber@0x48e00 YES, gap72B exact plainly (lane67 basis CONFIRMED)"
    prev3 = (ar[i3 - 1][0], ar[i3 - 1][1] - ar[i3 - 1][0], ar[i3 - 1][2])
    assert prev3 == PREV48DB8, "prev-A @0x48da8 len12 text exact (derived actuals)"
    gap3 = 0x48DB8 - prev3[0]
    assert gap3 == 16, "gap 0x48db8-prev-start=16B exact plainly"
    print(f"  TAGLEN1ST @{hex(TAGLEN1ST[0])} len={TAGLEN1ST[1]} {TAGLEN1ST[2]!r} (<=80c); next@{hex(ar[i3+1][0])} YES gap72B plainly")
    print(f"  PREV48DB8 @{hex(prev3[0])} {prev3[2][:60]!r} (<=60c log); gap=0x48db8-{hex(prev3[0])}={gap3}B plainly")
    # Task 4: UART_H4 census
    print("TASK4 UART_H4 CS run-census whole sys (derive actuals) + @0x490c0 membership:")
    uh = find(sd, "UART_H4")
    assert [s for s, _, _ in uh] == [0x490C0] and len(uh) == 1, "UART_H4 x1 exact (derived actuals plainly)"
    memb = any(s == 0x490C0 for s, _, _ in uh)
    assert memb, "@0x490c0 membership YES plainly"
    print(f"  UARTH4 count={len(uh)} offsets {[hex(s) for s, _, _ in uh]}; @0x490c0 membership=YES plainly")
    # Task 5: FdoRemove-2nd row
    print("TASK5 FdoRemove-2nd row@0x4bf90: len/text verbatim (<=60c brief) + 'FdoRemoveOneChildDevice' substring count in text:")
    sel5 = [r for r in ar if r[0] == 0x4BF90]
    assert len(sel5) == 1 and (sel5[0][0], sel5[0][1] - sel5[0][0], sel5[0][2]) == FDO2ND, "FdoRemove-2nd offset/len37/text exact (derived actuals)"
    t5 = sel5[0][2]
    assert t5.count("FdoRemoveOneChildDevice") == 1, "'FdoRemoveOneChildDevice' substring x1 in text exact plainly"
    print(f"  FDO2ND @{hex(sel5[0][0])} len={len(t5)} substr-x{t5.count('FdoRemoveOneChildDevice')} {t5!r} (<=60c)")
    # Task 6: fuzz
    print("TASK6 FUZZ rng=random.Random(0xB72) mutated big-slice copies x12 (6 trunc + 6 flip, hot rows incl 0x48da0-0x48e10 + 0x49090-0x49100) -> coex extractor, bounded <=25:")
    buf = sd[SL_LO:SL_HI]
    base = len(coex_runs(buf))
    assert base == 19, f"slice baseline [coex] x19 verbatim {base}"
    rng = random.Random(0xB72); cases = []
    hot = [o - SL_LO for o in (0x48DA8, 0x48DB8, 0x48E00, 0x490A8, 0x490C0, 0x490D8)]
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
    print(f"live OK: {VERDICT}; row490c0 agree next gap24, taglen1st next gap72 prev gap16, uarth4-1, fdo2nd substr1")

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
