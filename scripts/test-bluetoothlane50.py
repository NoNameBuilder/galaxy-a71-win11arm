#!/usr/bin/env python3
"""BLUETOOTHLANE50 harness: palSend@0x58f08 FULL + intervening row@0x58e98 FULL/token + palSend gaps + fuzz (stdlib).

Basis quoted from lane49 (scripts/test-bluetoothlane49.py): maximal A-runs>=6 lane9 basis in
qcbtfmuart7150.sys; [coex] exact-substring census x19 whole sys; leading-star regex \\[coex\\](\\*+)
(lane36 basis); middle-token regex \\[coex\\]\\*+([A-Za-z_][A-Za-z0-9_]*) (lane30/32 basis).
Methods: CS substring containment whole sys; gaps = start-offset arithmetic.
Seed: --seed flips palSend-count expectation 3->4 -> FAIL rc1 (Task2).
Scratch tmp/phase-bluetoothlane50/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane50"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE50-SYSOK-COEX19-PALF08ST9-GAPS56-200-FUZZ12"
STARS_LANE49 = [10, 10, 5, 11, 13, 14, 9, 9, 8, 10, 8, 10, 10, 13, 13, 12, 12, 5, 12]
PALF08 = (0x58F08, 56, 9, "[coex]*********palSendCoexPacket send condition is wrong")
ROW58E98 = (0x58E98, 48, 13, "enter", "[coex]*************enter fun CoexSendDataToWifi ")
PAL_OFFS = [0x58ED0, 0x58F08, 0x58FD0]
COEX19_OFFS = [0x47410, 0x47448, 0x586E8, 0x58730, 0x58E98, 0x58ED0, 0x58F08, 0x58F48, 0x58FA0,
               0x58FD0, 0x59018, 0x59048, 0x59080, 0x590A8, 0x59110, 0x593E0, 0x59430, 0x59460, 0x594A0]
SL_LO, SL_HI = 0x58E00, 0x59050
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
def pal_count(data):
    return sum(1 for _, _, t in aruns(data) if "palSendCoexPacket" in t)

def check_live(flip_first=False):
    sp = BTDIR / "qcbtfmuart7150.sys"
    assert sp.stat().st_size == SYS_SIZE and sha(sp) == SYS_SHA, "sys sha/size MATCH"
    print(f"TASK1 sys sha256={SYS_SHA} size={SYS_SIZE} MATCH")
    sd = sp.read_bytes(); ar = aruns(sd)
    # Task 1: re-derive 19
    print("TASK1 re-derive [coex]x19 whole sys (drift headline count):")
    coex = coex_runs(sd)
    assert len(coex) == 19, "[coex] runs x19 (drift headline if !=19)"
    assert [s for s, _, _ in coex] == COEX19_OFFS, "coex19 offsets exact MATCH lane49 (no drift)"
    stars = [stars_of(t) for _, _, t in coex]
    assert stars == STARS_LANE49 and sum(stars) == 194, "star list/sum MATCH lane49 (no drift)"
    print(f"  COEX19 count={len(coex)} offsets+star-list MATCH lane49 (no drift); star-sum=194")
    # Task 2: palSend@0x58f08 FULL (seed flips pal count here)
    print(r"TASK2 palSend@0x58f08 FULL recheck (drift headline) + stars (regex \[coex\](\*+)) + '%' count (expect0 candidate):")
    pal = find(sd, "palSendCoexPacket")
    exp_n = 4 if flip_first else 3
    assert len(pal) == exp_n, f"palSend runs x{exp_n} (baseline x3 expect; seed flips to 4; actuals plainly)"
    assert pal[1] == (PALF08[0], PALF08[1], PALF08[3]), "pal@0x58f08 offset/len56/text exact (no drift)"
    i = COEX19_OFFS.index(0x58F08)
    s, ln, t = coex[i]
    assert (s, ln, stars[i], t) == PALF08, "pal@0x58f08 (offset,len,stars,text) exact"
    assert t.count("%") == 0, "'%' count x0 exact (expect0 CONFIRMED)"
    print(f"  PALF08 @{hex(s)} len={ln} stars={stars[i]} token={token_of(t)!r} pct-count={t.count('%')} {t!r} (<=80c)")
    # Task 3: row@0x58e98 FULL
    print("TASK3 row@0x58e98 FULL: offset/len + FULL verbatim + token-after-stars (lane32/36) + stars:")
    j = COEX19_OFFS.index(0x58E98)
    s3, ln3, t3 = coex[j]
    assert (s3, ln3, stars[j], token_of(t3), t3) == ROW58E98, "row@0x58e98 (offset,len48,stars13,token-enter,text) exact"
    print(f"  ROW58E98 @{hex(s3)} len={ln3} stars={stars[j]} token={token_of(t3)!r} {t3!r} (<=80c)")
    # Task 4: palSend gaps
    print("TASK4 palSend gaps: 0x58f08-0x58ed0 + 0x58fd0-0x58f08 arithmetic (56/200 candidates plainly):")
    assert [s for s, _, _ in pal] == PAL_OFFS, "palSend offsets x3 exact"
    g1, g2 = PAL_OFFS[1] - PAL_OFFS[0], PAL_OFFS[2] - PAL_OFFS[1]
    assert (g1, g2) == (56, 200), "pal gaps 56/200 exact (candidates CONFIRMED)"
    print(f"  PALGAPS g1=0x58f08-0x58ed0={g1}B plainly; g2=0x58fd0-0x58f08={g2}B plainly (second gap=200 plainly)")
    # Task 5: row58e98 gaps
    print("TASK5 row@0x58e98 gaps: prev-coex offset+start-gap (prev@0x58730 candidate; 360 candidate vs actuals plainly) + next offset:")
    pgap = coex[j][0] - coex[j - 1][0]
    ngap = coex[j + 1][0] - coex[j][0]
    assert coex[j - 1][0] == 0x58730 and pgap == 1896, "prev@0x58730 gap=1896B exact (360 candidate DRIFT plainly: actual 1896)"
    assert coex[j + 1][0] == 0x58ED0 and ngap == 56, "next@0x58ed0 gap=56 exact"
    print(f"  ROW58E98 prev-coex @{hex(coex[j-1][0])} gap-in={pgap}B (0x58e98-0x58730) plainly [360-candidate superseded by actuals]; next-coex @{hex(coex[j+1][0])} gap-out={ngap}B plainly")
    # Task 6: fuzz (slice [0x58e00,0x59050); baseline palSend x3)
    print("TASK6 FUZZ rng=random.Random(0xB54) mutated slice copies x12 (6 trunc + 6 flip, hot rows incl 0x58e80-0x58f80) -> palSend extractor, bounded <=25:")
    buf = sd[SL_LO:SL_HI]
    base = pal_count(buf)
    assert base == 3, f"slice baseline palSend x3 verbatim (lane49) {base}"
    rng = random.Random(0xB54); cases = []
    hot = [o - SL_LO for o in COEX19_OFFS if 0x58E80 <= o < 0x58F80]
    assert len(hot) == 4, "fuzz hot rows in named region x4 exact"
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
        c = pal_count(cp.read_bytes()); el = time.monotonic() - ts
        assert el < 2.0 and 0 <= c <= 25, f"fuzz {nm} bounded pal={c}<=25"
        print(f"  FUZZ {nm} len={len(data)} pal->{c} (base3) ({el:.4f}s)")
    tot = time.monotonic() - t0
    assert tot < 45, "fuzz total <45s"
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline reproduces palSend-count x3 verbatim (lane49)")
    shutil.rmtree(TMP, ignore_errors=True)
    assert not TMP.exists(), "scratch absent after fuzz"
    print(f"live OK: {VERDICT}; palf08 stars9 pct0, row58e98 prevgap1896")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed.txt").write_text("mutated: palSend-count expectation 3->4\n")
            check_live(flip_first=True)  # must FAIL at Task2 pal assert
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
