#!/usr/bin/env python3
"""BLUETOOTHLANE40 harness: ATH_PAL_IOCTL_DEVICE_START x2 pair + '!= NULL' census + enter7 gaps + fuzz (stdlib).

Basis quoted from lane39 (scripts/test-bluetoothlane39.py): maximal A-runs>=6 lane9 basis in
qcbtfmuart7150.sys; [coex] exact-substring census x19 whole sys; star-run regex \\[coex\\](\\*+)
list19; middle-token regex \\[coex\\]\\*+([A-Za-z_][A-Za-z0-9_]*) (lane30 basis). Methods: CS
substring containment whole sys; gaps = consecutive start diffs. Seed: --seed flips coex 19->20.
Scratch tmp/phase-bluetoothlane40/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane40"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE40-SYSOK-COEX19-START2-GAP48-NULL1-FUZZ12"
STARS_LANE39 = [10, 10, 5, 11, 13, 14, 9, 9, 8, 10, 8, 10, 10, 13, 13, 12, 12, 5, 12]
START2 = [(0x58FA0, 42, "[coex]********ATH_PAL_IOCTL_DEVICE_START ,"),
          (0x58FD0, 70, "[coex]**********ATH_PAL_IOCTL_DEVICE_START palSendCoexPacket != NULL ,")]
ENTER7_OFFS = [0x586E8, 0x58730, 0x58E98, 0x590A8, 0x593E0, 0x59430, 0x594A0]
ENTER7_GAPS = [72, 1896, 528, 824, 80, 112]
COEX19_OFFS = [0x47410, 0x47448, 0x586E8, 0x58730, 0x58E98, 0x58ED0, 0x58F08, 0x58F48, 0x58FA0,
               0x58FD0, 0x59018, 0x59048, 0x59080, 0x590A8, 0x59110, 0x593E0, 0x59430, 0x59460, 0x594A0]
SL_LO, SL_HI = 0x47400, 0x59500
STAR_RE = re.compile(r"\[coex\](\*+)")
TOK_RE = re.compile(r"\[coex\]\*+([A-Za-z_][A-Za-z0-9_]*)")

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
def token_of(t):
    m = TOK_RE.search(t)
    return m.group(1) if m else None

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
    assert [s for s, _, _ in coex] == COEX19_OFFS, "coex19 offsets exact MATCH lane39 (no drift)"
    stars = [stars_of(t) for _, _, t in coex]
    assert stars == STARS_LANE39 and sum(stars) == 194, "star list/sum MATCH lane39 (no drift)"
    print(f"  COEX19 count={len(coex)} offsets+star-list MATCH lane39 (no drift); star-sum=194")
    # Task 2: START x2
    print("TASK2 ATH_PAL_IOCTL_DEVICE_START CS census whole sys (expect2 candidate plainly): BOTH FULL + token ea:")
    start = find(sd, "ATH_PAL_IOCTL_DEVICE_START")
    assert start == START2, "START x2 table exact (expect2 CONFIRMED)"
    toks = [token_of(t) for _, _, t in start]
    assert toks == ["ATH_PAL_IOCTL_DEVICE_START", "ATH_PAL_IOCTL_DEVICE_START"], "token-after-stars == ATH_PAL_IOCTL_DEVICE_START both rows exact"
    for (s, ln, t), tk in zip(start, toks):
        print(f"  START @{hex(s)} len={ln} token={tk!r} {t!r}")
    print(f"  START count={len(start)}; row@0x58fa0 text-above (<=120c)")
    # Task 3: pair gap
    print("TASK3 pair gap: start-to-start arithmetic between the 2 START rows (48 candidate — actuals plainly):")
    gap = start[1][0] - start[0][0]
    assert gap == 48, "pair gap 0x58fd0-0x58fa0=48 exact (candidate CONFIRMED)"
    print(f"  PAIRGAP = 0x58fd0-0x58fa0 = {gap}B plainly")
    # Task 4: != NULL census
    print("TASK4 '!= NULL' CS census whole sys + 'palSendCoexPacket != NULL' count (expect1 candidate plainly):")
    nulls = find(sd, "!= NULL")
    assert nulls == [START2[1]], "'!= NULL' x1 exact (row @0x58fd0 only)"
    palnull = find(sd, "palSendCoexPacket != NULL")
    assert palnull == [START2[1]], "'palSendCoexPacket != NULL' x1 exact (expect1 CONFIRMED)"
    memb = [s for s, _, _ in palnull]
    assert memb == [0x58FD0], "palSend-null membership @0x58fd0 exact"
    for s, ln, t in nulls:
        print(f"  NULL @{hex(s)} len={ln} {t!r}")
    print(f"  NULL count={len(nulls)}; palSendCoexPacket-null count={len(palnull)} membership @0x58fd0 plainly")
    # Task 5: enter7 gaps
    print("TASK5 enter7 gaps: offsets x7 re-derived (basis lane31/39) + 6 consecutive diffs + largest pair:")
    ef = [s for s, _, t in ar if "enter fun" in t]
    assert ef == ENTER7_OFFS, "enter-fun offsets x7 exact MATCH lane39"
    gaps = [ef[i + 1] - ef[i] for i in range(len(ef) - 1)]
    assert gaps == ENTER7_GAPS, "enter7 gaps 72/1896/528/824/80/112 exact"
    mi = gaps.index(max(gaps))
    assert max(gaps) == 1896 and (ef[mi], ef[mi + 1]) == (0x58730, 0x58E98), "largest enter7 gap pair exact"
    print(f"  ENTER7 offsets {[hex(x) for x in ef]} gaps={gaps}; largest={max(gaps)}B between {hex(ef[mi])} -> {hex(ef[mi+1])}")
    # Task 6: fuzz
    print("TASK6 FUZZ rng=random.Random(0xB44) mutated big-slice copies x12 (6 trunc + 6 flip, hot rows incl 0x58f00-0x59050 + 0x58600 slice) -> extractor, bounded <=25:")
    buf = sd[SL_LO:SL_HI]
    base = len(coex_runs(buf))
    assert base == 19, f"slice baseline [coex] x19 verbatim {base}"
    rng = random.Random(0xB44); cases = []
    hot = [o - SL_LO for o in COEX19_OFFS if (0x58F00 <= o < 0x59050) or (0x58600 <= o < 0x58800)]
    assert len(hot) == 8, "fuzz hot rows in named regions x8 exact"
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
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.bin"; cp.write_bytes(data); ts = time.monotonic()
        c = len(coex_runs(cp.read_bytes())); el = time.monotonic() - ts
        assert el < 2.0 and 0 <= c <= 25, f"fuzz {nm} bounded coex={c}<=25"
        print(f"  FUZZ {nm} len={len(data)} coex->{c} (base19) ({el:.4f}s)")
    tot = time.monotonic() - t0
    assert tot < 45, "fuzz total <45s"
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline reproduces coex19 x19 verbatim")
    shutil.rmtree(TMP, ignore_errors=True)
    assert not TMP.exists(), "scratch absent after fuzz"
    print(f"live OK: {VERDICT}; start2 gap48, null1, enter7 largest1896")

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
