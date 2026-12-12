#!/usr/bin/env python3
"""BLUETOOTHLANE59 harness: next-after-48f08 + prev-of-48ed8 neighbors + 'registry baud rate'/'NVM baud rate' censuses + fuzz (stdlib).

Basis quoted from lane58 (scripts/test-bluetoothlane58.py): maximal A-runs>=6 lane9 basis in
qcbtfmuart7150.sys; [coex] exact-substring census x19 whole sys; leading-star regex \\[coex\\](\\*+)
(lane36 basis). Methods: CS substring containment whole sys; neighbors = adjacent maximal A-runs
in file order; gaps = start-offset arithmetic.
Seed: --seed flips coex-count 19->20 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane59/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane59"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE59-SYSOK-COEX19-REG2-NVM2-FUZZ12"
STARS_LANE58 = [10, 10, 5, 11, 13, 14, 9, 9, 8, 10, 8, 10, 10, 13, 13, 12, 12, 5, 12]
NEXT48F08 = (0x48F40, 57, "NVM baud rate and registry baud rate have same baud rate.")
PREV48ED8 = (0x48EC8, 8, "NVMTAG64")
REG2 = [(0x48F08, 53, "NVM baud rate index=%d, registry baud rate index=%d ."),
        (0x48F40, 57, "NVM baud rate and registry baud rate have same baud rate.")]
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
    assert [s for s, _, _ in coex] == COEX19_OFFS, "coex19 offsets exact MATCH lane58 (no drift)"
    stars = [stars_of(t) for _, _, t in coex]
    assert stars == STARS_LANE58 and sum(stars) == 194, "star list/sum MATCH lane58 (no drift)"
    print(f"  COEX19 count={len(coex)} offsets+star-list MATCH lane58 (no drift); star-sum=194")
    # Task 2: next-after-48f08
    print("TASK2 next-after-48f08: next maximal A-run>=6 start>0x48f08 offset/len + FULL (<=80c) + gap arithmetic:")
    idx2 = [j for j, r in enumerate(ar) if r[0] == 0x48F08]
    assert len(idx2) == 1, "row@0x48f08 x1 exact"
    i2 = idx2[0]
    nxt2 = (ar[i2 + 1][0], ar[i2 + 1][1] - ar[i2 + 1][0], ar[i2 + 1][2])
    assert nxt2 == NEXT48F08, "next-after-48f08 @0x48f40 len57 text exact (derived actuals)"
    gap2 = nxt2[0] - 0x48F08
    assert gap2 == 56, "gap next-start-0x48f08=56B exact plainly"
    print(f"  NEXT48F08 @{hex(nxt2[0])} len={nxt2[1]} gap={gap2}B {nxt2[2]!r} (<=80c)")
    # Task 3: prev-of-48ed8
    print("TASK3 prev-of-48ed8: maximal A-run>=6 immediately before @0x48ed8 offset/len + FULL (<=80c log; brief <=60c) + gap:")
    idx3 = [j for j, r in enumerate(ar) if r[0] == 0x48ED8]
    assert len(idx3) == 1, "row@0x48ed8 x1 exact"
    j3 = idx3[0]
    prev3 = (ar[j3 - 1][0], ar[j3 - 1][1] - ar[j3 - 1][0], ar[j3 - 1][2])
    assert prev3 == PREV48ED8, "prev-of-48ed8 @0x48ec8 len8 text exact (derived actuals)"
    gap3 = 0x48ED8 - prev3[0]
    assert gap3 == 16, "gap 0x48ed8-prev-start=16B exact plainly"
    print(f"  PREV48ED8 @{hex(prev3[0])} len={prev3[1]} gap={gap3}B {prev3[2]!r} (<=80c log; <=60c brief)")
    # Task 4: registry baud rate census
    print("TASK4 'registry baud rate' CS run-census whole sys (expect1 candidate plainly — actuals stated) + @0x48f08 membership:")
    reg = find(sd, "registry baud rate")
    assert reg == REG2, "'registry baud rate' x2 exact (DRIFT vs expect1 candidate plainly: +next-row@0x48f40)"
    memb = any(s == 0x48F08 for s, _, _ in reg)
    assert memb, "@0x48f08 membership YES plainly"
    print(f"  REG count={len(reg)} offsets {[hex(s) for s, _, _ in reg]}; @0x48f08 membership=YES plainly")
    # Task 5: NVM baud rate census + baud rate= numbers only
    print("TASK5 'NVM baud rate' CS run-census whole sys (expect1 candidate plainly — actuals stated) + 'baud rate=' count (numbers only):")
    nvm = find(sd, "NVM baud rate")
    assert nvm == REG2, "'NVM baud rate' x2 exact (DRIFT vs expect1 candidate plainly: same 2 rows)"
    bre = find(sd, "baud rate=")
    assert [s for s, _, _ in bre] == [0x48ED8] and len(bre) == 1, "'baud rate=' x1 exact (numbers only)"
    print(f"  NVMBAUD count={len(nvm)} offsets {[hex(s) for s, _, _ in nvm]} plainly; baud-rate-eq count={len(bre)} plainly")
    # Task 6: fuzz
    print("TASK6 FUZZ rng=random.Random(0xB63) mutated big-slice copies x12 (6 trunc + 6 flip, hot rows incl 0x48ea0-0x48f80) -> coex extractor, bounded <=25:")
    buf = sd[SL_LO:SL_HI]
    base = len(coex_runs(buf))
    assert base == 19, f"slice baseline [coex] x19 verbatim {base}"
    rng = random.Random(0xB63); cases = []
    hot = [o - SL_LO for o in (0x48EC8, 0x48ED8, 0x48EF8, 0x48F08, 0x48F40)]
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
    print(f"live OK: {VERDICT}; next48f40 gap56, prev48ec8 gap16, reg2 drift, nvm2 drift")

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
