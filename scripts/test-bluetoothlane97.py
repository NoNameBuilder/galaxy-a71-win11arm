#!/usr/bin/env python3
"""BLUETOOTHLANE97 harness: row@0x49540 FULL + Disable@0x48a98 neighbors + UARTnotready census + Disable census + fuzz (stdlib).

Basis quoted from lane96 (scripts/test-bluetoothlane96.py): maximal A-runs>=6 lane9 basis in
qcbtfmuart7150.sys; [coex] exact-substring census x19 whole sys; leading-star regex \\[coex\\](\\*+)
(lane36 basis). Methods: CS substring containment whole sys; neighbors = adjacent maximal A-runs
in file order; gaps = start-offset arithmetic.
Seed: --seed flips coex-count 19->20 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane97/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane97"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE97-SYSOK-COEX19-UARTNOTREADY1-DISABLE23-FUZZ12"
STARS_LANE96 = [10, 10, 5, 11, 13, 14, 9, 9, 8, 10, 8, 10, 10, 13, 13, 12, 12, 5, 12]
ROW49540 = (0x49540, 56, "UART physical port not yet ready!! Waiting for 500 ms...")
NEXT49540 = (0x49580, 39, "FdoOpenDevice, Target device name: %wZ.")
DISABLE = (0x48A98, 7, "Disable")
PREV48A98 = (0x48A90, 6, "Enable")
DISABLE23_OFFS = [0x44058, 0x44080, 0x440C0, 0x44100, 0x44120, 0x44210, 0x46C40, 0x46C60, 0x47298, 0x48A98,
                  0x4C120, 0x4C1E8, 0x4DA20, 0x50C70, 0x50C88, 0x52450, 0x52488, 0x52550, 0x52588, 0x52768,
                  0x527A0, 0x53018, 0x53030]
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
    assert [s for s, _, _ in coex] == COEX19_OFFS, "coex19 offsets exact MATCH lane96 (no drift)"
    stars = [stars_of(t) for _, _, t in coex]
    assert stars == STARS_LANE96 and sum(stars) == 194, "star list/sum MATCH lane96 (no drift)"
    print(f"  COEX19 count={len(coex)} offsets+star-list MATCH lane96 (no drift); star-sum=194")
    print("TASK2 row@0x49540 FULL vs lane96 next-token (agree plainly) + prev==row@49508 plainly + next-A (<=60c log+brief) + gap:")
    idx2 = [j for j, r in enumerate(ar) if r[0] == 0x49540]
    assert len(idx2) == 1, "row@0x49540 x1 exact"
    i2 = idx2[0]
    assert (ar[i2][0], ar[i2][1] - ar[i2][0], ar[i2][2]) == ROW49540, "row@0x49540 offset/len56/text AGREE lane96 plainly (no drift)"
    assert ar[i2 - 1][0] == 0x49508, "prev==row@0x49508 recheck YES plainly"
    nxt2 = (ar[i2 + 1][0], ar[i2 + 1][1] - ar[i2 + 1][0], ar[i2 + 1][2])
    assert nxt2 == NEXT49540, "next-A @0x49580 len39 text exact (derived actuals)"
    gap2 = nxt2[0] - 0x49540
    assert gap2 == 64, "gap next-start minus 0x49540 = 64B exact plainly"
    print(f"  ROW49540 @{hex(ar[i2][0])} len={ROW49540[1]} {ROW49540[2]!r} (<=80c) AGREE plainly; prev@{hex(ar[i2-1][0])} YES plainly")
    print(f"  NEXT49540 @{hex(nxt2[0])} {nxt2[2][:60]!r} (<=60c); gap=0x49580-0x49540={gap2}B plainly")
    print("TASK3 Disable@0x48a98: len/text FULL log (brief <=60c) + next==SetAFHStatus@48aa8 plainly + prev-A (<=60c log) + gap:")
    idx3 = [j for j, r in enumerate(ar) if r[0] == 0x48A98]
    assert len(idx3) == 1, "Disable row x1 exact"
    i3 = idx3[0]
    assert (ar[i3][0], ar[i3][1] - ar[i3][0], ar[i3][2]) == DISABLE, "Disable offset/len7/text exact (derived actuals)"
    assert ar[i3 + 1][0] == 0x48AA8, "next==SetAFHStatus@0x48aa8 recheck YES plainly"
    prev3 = (ar[i3 - 1][0], ar[i3 - 1][1] - ar[i3 - 1][0], ar[i3 - 1][2])
    assert prev3 == PREV48A98, "prev-A @0x48a90 len6 text exact (derived actuals)"
    gap3 = 0x48A98 - prev3[0]
    assert gap3 == 8, "gap 0x48a98-prev-start=8B exact plainly"
    print(f"  DISABLE @{hex(DISABLE[0])} len={DISABLE[1]} {DISABLE[2]!r} (<=60c); next@{hex(ar[i3+1][0])} YES plainly")
    print(f"  PREV48A98 @{hex(prev3[0])} {prev3[2][:60]!r} (<=60c log); gap=0x48a98-{hex(prev3[0])}={gap3}B plainly")
    print("TASK4 UART physical port not yet ready CS run-census whole sys (expect1 candidate plainly — actuals stated) + @0x49540 membership:")
    un = find(sd, "UART physical port not yet ready")
    assert [s for s, _, _ in un] == [0x49540] and len(un) == 1, "UARTnotready x1 exact (expect1 CONFIRMED)"
    memb = any(s == 0x49540 for s, _, _ in un)
    assert memb, "@0x49540 membership YES plainly"
    print(f"  UARTNOTREADY count={len(un)} offsets {[hex(s) for s, _, _ in un]}; @0x49540 membership=YES plainly")
    print("TASK5 Disable CS run-census whole sys (derive actuals): count + offsets <=10 log:")
    di = find(sd, "Disable")
    assert [s for s, _, _ in di] == DISABLE23_OFFS and len(di) == 23, "Disable x23 offsets exact (derived actuals plainly)"
    print(f"  DISABLEC count={len(di)} first10 {[hex(s) for s, _, _ in di[:10]]} all {[hex(s) for s, _, _ in di]} plainly")
    print("TASK6 FUZZ rng=random.Random(0xB95) mutated big-slice copies x12 (6 trunc + 6 flip, hot rows incl 0x48a70-0x48aa0 + 0x49520-0x49580) -> coex extractor, bounded <=25:")
    buf = sd[SL_LO:SL_HI]
    base = len(coex_runs(buf))
    assert base == 19, f"slice baseline [coex] x19 verbatim {base}"
    rng = random.Random(0xB95); cases = []
    hot = [o - SL_LO for o in (0x48A90, 0x48A98, 0x48AA8, 0x49508, 0x49540, 0x49580)]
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
    print(f"live OK: {VERDICT}; row49540 agree next gap64, disable prev gap8, uartnotready1, disablec23")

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
