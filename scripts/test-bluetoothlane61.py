#!/usr/bin/env python3
"""BLUETOOTHLANE61 harness: row@0x48f80 FULL + NVMTAG6@0x48ea8 neighbors + 'Change nvm baud rate' census + 'registry setting' census + fuzz (stdlib).

Basis quoted from lane60 (scripts/test-bluetoothlane60.py): maximal A-runs>=6 lane9 basis in
qcbtfmuart7150.sys; [coex] exact-substring census x19 whole sys; leading-star regex \\[coex\\](\\*+)
(lane36 basis). Methods: CS substring containment whole sys; neighbors = adjacent maximal A-runs
in file order; gaps = start-offset arithmetic.
Seed: --seed flips coex-count 19->20 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane61/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane61"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE61-SYSOK-COEX19-CHANGENVM1-REGSET1-FUZZ12"
STARS_LANE60 = [10, 10, 5, 11, 13, 14, 9, 9, 8, 10, 8, 10, 10, 13, 13, 12, 12, 5, 12]
ROW48F80 = (0x48F80, 41, "Change nvm baud rate to registry setting.")
NEXT48F80 = (0x48FB0, 47, "Parent FDO: %X, hardware ID: %s, serial No. %d.")
TAG6 = (0x48EA8, 7, "NVMTAG6")
PREV48EA8 = (0x48E60, 52, "length mis-match nvm_ptr->tag_len=%d,  TagLength=%d.")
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
    assert [s for s, _, _ in coex] == COEX19_OFFS, "coex19 offsets exact MATCH lane60 (no drift)"
    stars = [stars_of(t) for _, _, t in coex]
    assert stars == STARS_LANE60 and sum(stars) == 194, "star list/sum MATCH lane60 (no drift)"
    print(f"  COEX19 count={len(coex)} offsets+star-list MATCH lane60 (no drift); star-sum=194")
    # Task 2: row@0x48f80 FULL + prev/next
    print("TASK2 row@0x48f80 FULL vs lane60 next-token (agree plainly) + prev==row@48f40 plainly + next-A (<=60c log+brief) + gap:")
    idx2 = [j for j, r in enumerate(ar) if r[0] == 0x48F80]
    assert len(idx2) == 1, "row@0x48f80 x1 exact (drift headline)"
    i2 = idx2[0]
    assert (ar[i2][0], ar[i2][1] - ar[i2][0], ar[i2][2]) == ROW48F80, "row@0x48f80 offset/len41/text AGREE lane60 plainly (no drift)"
    assert ar[i2 - 1][0] == 0x48F40, "prev==row@0x48f40 recheck YES plainly"
    nxt2 = (ar[i2 + 1][0], ar[i2 + 1][1] - ar[i2 + 1][0], ar[i2 + 1][2])
    assert nxt2 == NEXT48F80, "next-A @0x48fb0 len47 text exact (derived actuals)"
    gap2 = nxt2[0] - 0x48F80
    assert gap2 == 48, "gap next-start minus 0x48f80 = 48B exact plainly"
    print(f"  ROW48F80 @{hex(ar[i2][0])} len={ROW48F80[1]} {ROW48F80[2]!r} (<=80c) AGREE plainly; prev@{hex(ar[i2-1][0])} YES plainly")
    print(f"  NEXT48F80 @{hex(nxt2[0])} {nxt2[2][:60]!r} (<=60c); gap=0x48fb0-0x48f80={gap2}B plainly")
    # Task 3: NVMTAG6 row + neighbors
    print("TASK3 NVMTAG6@0x48ea8 recheck + next==NVMTAG64@48ec8 plainly + prev-A (<=60c log+brief) + gap:")
    idx3 = [j for j, r in enumerate(ar) if r[0] == 0x48EA8]
    assert len(idx3) == 1, "NVMTAG6 row x1 exact (drift headline)"
    i3 = idx3[0]
    assert (ar[i3][0], ar[i3][1] - ar[i3][0], ar[i3][2]) == TAG6, "NVMTAG6 @0x48ea8 len7/text exact (no drift)"
    assert ar[i3 + 1][0] == 0x48EC8, "next==NVMTAG64@0x48ec8 recheck YES plainly"
    prev3 = (ar[i3 - 1][0], ar[i3 - 1][1] - ar[i3 - 1][0], ar[i3 - 1][2])
    assert prev3 == PREV48EA8, "prev-A @0x48e60 len52 text exact (derived actuals)"
    gap3 = 0x48EA8 - prev3[0]
    assert gap3 == 72, "gap 0x48ea8-prev-start=72B exact plainly"
    print(f"  TAG6 @{hex(TAG6[0])} len={TAG6[1]} {TAG6[2]!r}; next@{hex(ar[i3+1][0])} YES plainly")
    print(f"  PREV48EA8 @{hex(prev3[0])} {prev3[2][:60]!r} (<=60c); gap=0x48ea8-{hex(prev3[0])}={gap3}B plainly")
    # Task 4: Change nvm baud rate census
    print("TASK4 'Change nvm baud rate' CS run-census whole sys (expect1 candidate plainly — actuals stated) + @0x48f80 membership:")
    cn = find(sd, "Change nvm baud rate")
    assert [s for s, _, _ in cn] == [0x48F80] and len(cn) == 1, "'Change nvm baud rate' x1 exact (expect1 CONFIRMED)"
    memb = any(s == 0x48F80 for s, _, _ in cn)
    assert memb, "@0x48f80 membership YES plainly"
    print(f"  CHANGENVM count={len(cn)} offsets {[hex(s) for s, _, _ in cn]}; @0x48f80 membership=YES plainly")
    # Task 5: registry setting census
    print("TASK5 'registry setting' CS run-census whole sys (expect1 candidate plainly — actuals stated):")
    rs = find(sd, "registry setting")
    assert [s for s, _, _ in rs] == [0x48F80] and len(rs) == 1, "'registry setting' x1 exact (expect1 CONFIRMED)"
    print(f"  REGSET count={len(rs)} offsets {[hex(s) for s, _, _ in rs]} plainly")
    # Task 6: fuzz
    print("TASK6 FUZZ rng=random.Random(0xB65) mutated big-slice copies x12 (6 trunc + 6 flip, hot rows incl 0x48e80-0x48f00 + 0x48f70-0x48fc0) -> coex extractor, bounded <=25:")
    buf = sd[SL_LO:SL_HI]
    base = len(coex_runs(buf))
    assert base == 19, f"slice baseline [coex] x19 verbatim {base}"
    rng = random.Random(0xB65); cases = []
    hot = [o - SL_LO for o in (0x48EA8, 0x48EC8, 0x48EF8, 0x48F80, 0x48FB0)]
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
    print(f"live OK: {VERDICT}; row48f80 agree next gap48, tag6 prev gap72, changenvm1, regset1")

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
