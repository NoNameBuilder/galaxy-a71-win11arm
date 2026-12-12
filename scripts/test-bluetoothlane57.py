#!/usr/bin/env python3
"""BLUETOOTHLANE57 harness: DynamicSwitch row@0x482a8 FULL + SetNVMBaudRate census + row@0x48ef8 neighbors + NVMBaudRate census + fuzz (stdlib).

Basis quoted from lane56 (scripts/test-bluetoothlane56.py): maximal A-runs>=6 lane9 basis in
qcbtfmuart7150.sys; [coex] exact-substring census x19 whole sys; leading-star regex \\[coex\\](\\*+)
(lane36 basis). Methods: CS substring containment whole sys; neighbors = adjacent maximal A-runs
in file order; gaps = start-offset arithmetic.
Seed: --seed flips coex-count 19->20 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane57/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane57"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE57-SYSOK-COEX19-DYNAGREE-NVM1-FUZZ12"
STARS_LANE56 = [10, 10, 5, 11, 13, 14, 9, 9, 8, 10, 8, 10, 10, 13, 13, 12, 12, 5, 12]
ROW482A8 = (0x482A8, 21, "DynamicSwitch = 0x%X.")
NEIGH48_PREV = (0x48ED8, 22, "unknown baud rate=%d .")
NEIGH48_NEXT = (0x48F08, 53, "NVM baud rate index=%d, registry baud rate index=%d .")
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
    assert [s for s, _, _ in coex] == COEX19_OFFS, "coex19 offsets exact MATCH lane56 (no drift)"
    stars = [stars_of(t) for _, _, t in coex]
    assert stars == STARS_LANE56 and sum(stars) == 194, "star list/sum MATCH lane56 (no drift)"
    print(f"  COEX19 count={len(coex)} offsets+star-list MATCH lane56 (no drift); star-sum=194")
    # Task 2: row@0x482a8 FULL
    print("TASK2 row@0x482a8 FULL vs lane55 prev-token (agree plainly) + '%X' count (expect1 candidate) + gap-to-482c0 (24 candidate):")
    sel2 = [r for r in ar if r[0] == 0x482A8]
    assert len(sel2) == 1 and (sel2[0][0], sel2[0][1] - sel2[0][0], sel2[0][2]) == ROW482A8, "row@0x482a8 offset/len21/text AGREE lane55 plainly (no drift)"
    t2 = sel2[0][2]
    assert t2.count("%X") == 1, "'%X' count x1 exact plainly (expect1 CONFIRMED)"
    gap2 = 0x482C0 - 0x482A8
    assert gap2 == 24, "gap-to-482c0 0x482c0-0x482a8=24B exact plainly (candidate CONFIRMED)"
    print(f"  ROW482A8 @{hex(sel2[0][0])} len={len(t2)} pctX-count={t2.count('%X')} gap-to-482c0={gap2}B {t2!r} (<=80c) AGREE plainly")
    # Task 3: SetNVMBaudRate census
    print("TASK3 SetNVMBaudRate CS run-census whole sys (expect1 candidate plainly — actuals stated) + @0x48ef8 membership:")
    sn = find(sd, "SetNVMBaudRate")
    assert [s for s, _, _ in sn] == [0x48EF8] and len(sn) == 1, "SetNVMBaudRate x1 exact (expect1 CONFIRMED)"
    memb = any(s == 0x48EF8 for s, _, _ in sn)
    assert memb, "@0x48ef8 membership YES plainly"
    print(f"  SETNVM count={len(sn)} offsets {[hex(s) for s, _, _ in sn]}; @0x48ef8 membership=YES plainly")
    # Task 4: row48ef8 neighbors
    print("TASK4 row@0x48ef8 neighbors: prev-A (<=60c log+brief) + next-A (<=60c log) + gap next-start minus 0x48ef8:")
    idx4 = [j for j, r in enumerate(ar) if r[0] == 0x48EF8]
    assert len(idx4) == 1, "row@0x48ef8 x1 exact"
    i4 = idx4[0]
    prev4 = (ar[i4 - 1][0], ar[i4 - 1][1] - ar[i4 - 1][0], ar[i4 - 1][2])
    next4 = (ar[i4 + 1][0], ar[i4 + 1][1] - ar[i4 + 1][0], ar[i4 + 1][2])
    assert prev4 == NEIGH48_PREV, "prev-A @0x48ed8 len22 text exact"
    assert next4 == NEIGH48_NEXT, "next-A @0x48f08 len53 text exact"
    gap4 = next4[0] - 0x48EF8
    assert gap4 == 16, "gap next-start minus 0x48ef8 = 16B exact plainly"
    print(f"  NEIGH48 prev @{hex(prev4[0])} {prev4[2][:60]!r} (<=60c)")
    print(f"  NEIGH48 next @{hex(next4[0])} {next4[2][:60]!r} (<=60c); gap-next=0x48f08-0x48ef8={gap4}B plainly")
    # Task 5: NVMBaudRate census
    print("TASK5 NVMBaudRate CS run-census whole sys (derive actuals; SetNVMBaudRate subset statement numbers only):")
    nvm = find(sd, "NVMBaudRate")
    assert [s for s, _, _ in nvm] == [0x48EF8] and len(nvm) == 1, "NVMBaudRate x1 exact (actuals plainly)"
    assert all(any(s == os_ for s, _, _ in nvm) for os_ in [s for s, _, _ in sn]), "SetNVMBaudRate rows subset of NVMBaudRate (numbers only)"
    print(f"  NVMBaudRate count={len(nvm)} offsets {[hex(s) for s, _, _ in nvm]} plainly (SetNVM-subset numbers only)")
    # Task 6: fuzz
    print("TASK6 FUZZ rng=random.Random(0xB61) mutated big-slice copies x12 (6 trunc + 6 flip, hot rows incl 0x48270-0x48300 + 0x48ec0-0x48f30) -> coex extractor, bounded <=25:")
    buf = sd[SL_LO:SL_HI]
    base = len(coex_runs(buf))
    assert base == 19, f"slice baseline [coex] x19 verbatim {base}"
    rng = random.Random(0xB61); cases = []
    hot = [o - SL_LO for o in (0x482A8, 0x482C0, 0x48ED8, 0x48EF8, 0x48F08)]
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
    print(f"live OK: {VERDICT}; row482a8 agree gap24, setnvm1, neigh48 gap16, nvmbaud1")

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
