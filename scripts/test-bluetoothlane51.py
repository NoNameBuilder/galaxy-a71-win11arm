#!/usr/bin/env python3
"""BLUETOOTHLANE51 harness: CoexSendDataToWifi census + palSend@0x58f08 token/trailing + 'send condition' census + fuzz (stdlib).

Basis quoted from lane50 (scripts/test-bluetoothlane50.py): maximal A-runs>=6 lane9 basis in
qcbtfmuart7150.sys; [coex] exact-substring census x19 whole sys; leading-star regex \\[coex\\](\\*+)
(lane36 basis); middle-token regex \\[coex\\]\\*+([A-Za-z_][A-Za-z0-9_]*) (lane30/32 basis).
Methods: CS substring containment whole sys; gaps = start-offset arithmetic.
Seed: --seed flips CoexSendDataToWifi-count expectation 1->2 -> FAIL rc1 (Task2).
Scratch tmp/phase-bluetoothlane51/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane51"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE51-SYSOK-COEX19-COEXWIFI1-SENDCOND1-FUZZ12"
STARS_LANE50 = [10, 10, 5, 11, 13, 14, 9, 9, 8, 10, 8, 10, 10, 13, 13, 12, 12, 5, 12]
WIFI1 = [(0x58E98, 48, "[coex]*************enter fun CoexSendDataToWifi ")]
PALF08 = (0x58F08, 56, 9, "palSendCoexPacket", "[coex]*********palSendCoexPacket send condition is wrong")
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
    assert [s for s, _, _ in coex] == COEX19_OFFS, "coex19 offsets exact MATCH lane50 (no drift)"
    stars = [stars_of(t) for _, _, t in coex]
    assert stars == STARS_LANE50 and sum(stars) == 194, "star list/sum MATCH lane50 (no drift)"
    print(f"  COEX19 count={len(coex)} offsets+star-list MATCH lane50 (no drift); star-sum=194")
    # Task 2: CoexSendDataToWifi census (seed flips here)
    print("TASK2 CoexSendDataToWifi CS run-census whole sys (expect1 candidate @0x58e98 plainly): count/offsets/lens:")
    wifi = find(sd, "CoexSendDataToWifi")
    exp_n = 2 if flip_first else 1
    assert len(wifi) == exp_n, f"CoexSendDataToWifi runs x{exp_n} (baseline x1 expect; seed flips to 2; actuals plainly)"
    assert wifi == WIFI1, "CoexSendDataToWifi x1 table exact @0x58e98 len48 (candidate CONFIRMED)"
    for s, ln, t in wifi:
        print(f"  WIFI @{hex(s)} len={ln} {t!r}")
    print(f"  WIFI count={len(wifi)} offsets {[hex(s) for s, _, _ in wifi]} lens {[ln for _, ln, _ in wifi]} plainly")
    # Task 3: row58f08 token/trailing/stars
    print(r"TASK3 row@0x58f08 token-after-stars (lane32/36) + trailing-char + stars9 recheck:")
    i = COEX19_OFFS.index(0x58F08)
    s, ln, t = coex[i]
    tok = token_of(t)
    assert (s, ln, stars[i], tok, t) == PALF08, "row@0x58f08 (offset,len56,stars9,token,text) exact MATCH lane50"
    assert t[-1] == "g" and not t.endswith(" "), "trailing char 'g', trailing-space NO exact plainly"
    print(f"  TOKF08 @{hex(s)} len={ln} stars={stars[i]} token={tok!r} last-char={t[-1]!r} trailing-space=NO plainly {t!r}")
    # Task 4: send condition census
    print("TASK4 'send condition' CS run-census whole sys (expect1 candidate plainly): count + @0x58f08 membership:")
    sc = find(sd, "send condition")
    assert [s for s, _, _ in sc] == [0x58F08] and len(sc) == 1, "'send condition' x1 exact (expect1 CONFIRMED)"
    memb = any(s == 0x58F08 for s, _, _ in sc)
    assert memb, "@0x58f08 membership YES plainly"
    for s, ln, t in sc:
        print(f"  SENDCOND @{hex(s)} len={ln} {t!r}")
    print(f"  SENDCOND count={len(sc)}; @0x58f08 membership=YES plainly")
    # Task 5: row58e98 gaps recheck
    print("TASK5 row@0x58e98 gaps recheck: prev-start-gap + next-start-gap arithmetic (1896/56 candidates lane50 plainly):")
    j = COEX19_OFFS.index(0x58E98)
    pgap = coex[j][0] - coex[j - 1][0]
    ngap = coex[j + 1][0] - coex[j][0]
    assert coex[j - 1][0] == 0x58730 and pgap == 1896, "prev-gap 0x58e98-0x58730=1896 exact (candidate CONFIRMED)"
    assert coex[j + 1][0] == 0x58ED0 and ngap == 56, "next-gap 0x58ed0-0x58e98=56 exact (candidate CONFIRMED)"
    print(f"  GAPS58E98 prev@{hex(coex[j-1][0])} gap-in={pgap}B plainly; next@{hex(coex[j+1][0])} gap-out={ngap}B plainly (next-gap=56 stated)")
    # Task 6: fuzz (slice baseline palSend x3)
    print("TASK6 FUZZ rng=random.Random(0xB55) mutated slice copies x12 (6 trunc + 6 flip, hot rows incl 0x58e80-0x58f80) -> palSend extractor, bounded <=25:")
    buf = sd[SL_LO:SL_HI]
    base = pal_count(buf)
    assert base == 3, f"slice baseline palSend x3 verbatim (lane49/50) {base}"
    rng = random.Random(0xB55); cases = []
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
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline reproduces palSend-count x3 verbatim")
    shutil.rmtree(TMP, ignore_errors=True)
    assert not TMP.exists(), "scratch absent after fuzz"
    print(f"live OK: {VERDICT}; wifi1, tokf08 palSend trail-g, sendcond1")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed.txt").write_text("mutated: CoexSendDataToWifi-count expectation 1->2\n")
            check_live(flip_first=True)  # must FAIL at Task2 wifi assert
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
