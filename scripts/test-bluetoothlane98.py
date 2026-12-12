#!/usr/bin/env python3
"""BLUETOOTHLANE98 harness: row@0x49580 FULL + Enable@0x48a90 neighbors + FdoOpenTarget census + Enable census + fuzz (stdlib).

Basis quoted from lane97 (scripts/test-bluetoothlane97.py): maximal A-runs>=6 lane9 basis in
qcbtfmuart7150.sys; [coex] exact-substring census x19 whole sys; leading-star regex \\[coex\\](\\*+)
(lane36 basis). Methods: CS substring containment whole sys; neighbors = adjacent maximal A-runs
in file order; gaps = start-offset arithmetic.
Seed: --seed flips coex-count 19->20 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane98/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane98"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE98-SYSOK-COEX19-FDOOPENTARGET1-ENABLE37-FUZZ12"
STARS_LANE97 = [10, 10, 5, 11, 13, 14, 9, 9, 8, 10, 8, 10, 10, 13, 13, 12, 12, 5, 12]
ROW49580 = (0x49580, 39, "FdoOpenDevice, Target device name: %wZ.")
NEXT49580 = (0x495B0, 40, "Failed to open FDO I/O target, error:%X.")
ENABLE = (0x48A90, 6, "Enable")
PREV48A90 = (0x48A40, 26, "MAC Responsestatus = 0x%x!")
ENABLE37_OFFS = [0x44038, 0x44290, 0x442A8, 0x45330, 0x45630, 0x45660, 0x45690, 0x456C8, 0x46BE0, 0x46C10,
                 0x47298, 0x48118, 0x48158, 0x48248, 0x48268, 0x482F8, 0x48358, 0x48370, 0x48390, 0x483D0,
                 0x483F0, 0x48420, 0x48478, 0x48498, 0x484B0, 0x484C8, 0x48580, 0x485A0, 0x485C0, 0x48A90,
                 0x4D9C0, 0x4FD70, 0x50CD0, 0x50CE8, 0x52FC8, 0x52FF8, 0x53008]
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
    assert [s for s, _, _ in coex] == COEX19_OFFS, "coex19 offsets exact MATCH lane97 (no drift)"
    stars = [stars_of(t) for _, _, t in coex]
    assert stars == STARS_LANE97 and sum(stars) == 194, "star list/sum MATCH lane97 (no drift)"
    print(f"  COEX19 count={len(coex)} offsets+star-list MATCH lane97 (no drift); star-sum=194")
    print("TASK2 row@0x49580 FULL vs lane97 next-token (agree plainly) + prev==row@49540 plainly + '%' count + next-A (<=60c log+brief) + gap:")
    idx2 = [j for j, r in enumerate(ar) if r[0] == 0x49580]
    assert len(idx2) == 1, "row@0x49580 x1 exact"
    i2 = idx2[0]
    assert (ar[i2][0], ar[i2][1] - ar[i2][0], ar[i2][2]) == ROW49580, "row@0x49580 offset/len39/text AGREE lane97 plainly (no drift)"
    assert ar[i2 - 1][0] == 0x49540, "prev==row@0x49540 recheck YES plainly"
    t2 = ar[i2][2]
    assert t2.count("%") == 1, "'%' count x1 exact plainly (derived actuals)"
    nxt2 = (ar[i2 + 1][0], ar[i2 + 1][1] - ar[i2 + 1][0], ar[i2 + 1][2])
    assert nxt2 == NEXT49580, "next-A @0x495b0 len40 text exact (derived actuals)"
    gap2 = nxt2[0] - 0x49580
    assert gap2 == 48, "gap next-start minus 0x49580 = 48B exact plainly"
    print(f"  ROW49580 @{hex(ar[i2][0])} len={ROW49580[1]} pct-count={t2.count('%')} {t2!r} (<=80c) AGREE plainly; prev@{hex(ar[i2-1][0])} YES plainly")
    print(f"  NEXT49580 @{hex(nxt2[0])} {nxt2[2][:60]!r} (<=60c); gap=0x495b0-0x49580={gap2}B plainly")
    print("TASK3 Enable@0x48a90: len/text FULL log (brief <=60c) + next==Disable@48a98 plainly + prev-A (<=60c log) + gap:")
    idx3 = [j for j, r in enumerate(ar) if r[0] == 0x48A90]
    assert len(idx3) == 1, "Enable row x1 exact"
    i3 = idx3[0]
    assert (ar[i3][0], ar[i3][1] - ar[i3][0], ar[i3][2]) == ENABLE, "Enable offset/len6/text exact (derived actuals)"
    assert ar[i3 + 1][0] == 0x48A98, "next==Disable@0x48a98 recheck YES plainly"
    prev3 = (ar[i3 - 1][0], ar[i3 - 1][1] - ar[i3 - 1][0], ar[i3 - 1][2])
    assert prev3 == PREV48A90, "prev-A @0x48a40 len26 text exact (derived actuals)"
    gap3 = 0x48A90 - prev3[0]
    assert gap3 == 80, "gap 0x48a90-prev-start=80B exact plainly"
    print(f"  ENABLE @{hex(ENABLE[0])} len={ENABLE[1]} {ENABLE[2]!r} (<=60c); next@{hex(ar[i3+1][0])} YES plainly")
    print(f"  PREV48A90 @{hex(prev3[0])} {prev3[2][:60]!r} (<=60c log); gap=0x48a90-{hex(prev3[0])}={gap3}B plainly")
    print("TASK4 FdoOpenDevice, Target device name CS run-census whole sys (expect1 candidate plainly — actuals stated) + @0x49580 membership:")
    ft = find(sd, "FdoOpenDevice, Target device name")
    assert [s for s, _, _ in ft] == [0x49580] and len(ft) == 1, "FdoOpenTarget x1 exact (expect1 CONFIRMED)"
    memb = any(s == 0x49580 for s, _, _ in ft)
    assert memb, "@0x49580 membership YES plainly"
    print(f"  FDOOPENTARGET count={len(ft)} offsets {[hex(s) for s, _, _ in ft]}; @0x49580 membership=YES plainly")
    print("TASK5 Enable CS run-census whole sys (derive actuals; Disable x23 basis numbers only): count + offsets <=10 log:")
    en = find(sd, "Enable")
    assert [s for s, _, _ in en] == ENABLE37_OFFS and len(en) == 37, "Enable x37 offsets exact (derived actuals plainly)"
    print(f"  ENABLEC count={len(en)} first10 {[hex(s) for s, _, _ in en[:10]]} all {[hex(s) for s, _, _ in en]} plainly (Disable-keyword x23 basis numbers only)")
    print("TASK6 FUZZ rng=random.Random(0xB96) mutated big-slice copies x12 (6 trunc + 6 flip, hot rows incl 0x48a60-0x48aa0 + 0x49560-0x495b0) -> coex extractor, bounded <=25:")
    buf = sd[SL_LO:SL_HI]
    base = len(coex_runs(buf))
    assert base == 19, f"slice baseline [coex] x19 verbatim {base}"
    rng = random.Random(0xB96); cases = []
    hot = [o - SL_LO for o in (0x48A40, 0x48A90, 0x48A98, 0x49540, 0x49580, 0x495B0)]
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
    print(f"live OK: {VERDICT}; row49580 agree pct1 next gap48, enable prev gap80, fdoopentarget1, enablec37")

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
