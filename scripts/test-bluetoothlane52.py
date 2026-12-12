#!/usr/bin/env python3
"""BLUETOOTHLANE52 harness: row@0x58f08 FULL recheck + 'is wrong' census + 'enter fun' [coex] recount + row@0x58fd0 token + fuzz (stdlib).

Basis quoted from lane51 (scripts/test-bluetoothlane51.py): maximal A-runs>=6 lane9 basis in
qcbtfmuart7150.sys; [coex] exact-substring census x19 whole sys; leading-star regex \\[coex\\](\\*+)
(lane36 basis); middle-token regex \\[coex\\]\\*+([A-Za-z_][A-Za-z0-9_]*) (lane30/32 basis).
Methods: CS substring containment (whole sys / within x19 subset).
Seed: --seed flips coex-count 19->20 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane52/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane52"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE52-SYSOK-COEX19-F08AGREE-ISWRONG2-EF7-FUZZ12"
STARS_LANE51 = [10, 10, 5, 11, 13, 14, 9, 9, 8, 10, 8, 10, 10, 13, 13, 12, 12, 5, 12]
PALF08 = (0x58F08, 56, 9, "[coex]*********palSendCoexPacket send condition is wrong")
ISWRONG2 = [(0x4A570, 29, "DefaultBaudRate = %d is wrong"),
            (0x58F08, 56, "[coex]*********palSendCoexPacket send condition is wrong")]
ENTERFUN7_OFFS = [0x586E8, 0x58730, 0x58E98, 0x590A8, 0x593E0, 0x59430, 0x594A0]
ROW58FD0_TOKEN = "ATH_PAL_IOCTL_DEVICE_START"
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
    assert [s for s, _, _ in coex] == COEX19_OFFS, "coex19 offsets exact MATCH lane51 (no drift)"
    stars = [stars_of(t) for _, _, t in coex]
    assert stars == STARS_LANE51 and sum(stars) == 194, "star list/sum MATCH lane51 (no drift)"
    print(f"  COEX19 count={len(coex)} offsets+star-list MATCH lane51 (no drift); star-sum=194")
    # Task 2: row58f08 FULL recheck
    print("TASK2 row@0x58f08 FULL recheck vs lane50 (agree plainly) + len56/stars9 + trailing-space (NO candidate):")
    i = COEX19_OFFS.index(0x58F08)
    s, ln, t = coex[i]
    assert (s, ln, stars[i], t) == PALF08, "row@0x58f08 offset/len56/stars9/text AGREE lane50 plainly (no drift)"
    assert not t.endswith(" "), "trailing-space NO exact plainly (candidate CONFIRMED, last char 'g')"
    print(f"  ROWF08 @{hex(s)} len={ln} stars={stars[i]} trailing-space=NO {t!r} (<=80c) AGREE plainly")
    # Task 3: is wrong census
    print("TASK3 'is wrong' CS run-census whole sys (expect1 candidate plainly — actuals stated): count + @0x58f08 membership:")
    iw = find(sd, "is wrong")
    assert iw == ISWRONG2, "'is wrong' x2 exact (DRIFT vs expect1 candidate: second non-[coex] row @0x4a570 DefaultBaudRate)"
    memb = any(s == 0x58F08 for s, _, _ in iw)
    assert memb, "@0x58f08 membership YES plainly"
    for s, ln, t in iw:
        print(f"  ISWRONG @{hex(s)} len={ln} {t!r}")
    print(f"  ISWRONG count={len(iw)} offsets {[hex(s) for s, _, _ in iw]}; @0x58f08 membership=YES plainly")
    # Task 4: enter fun recount within coex19
    print("TASK4 'enter fun' recount: [coex]x19 rows containing CS 'enter fun' (expect7 candidate lane39 plainly):")
    ef = [s for s, _, t in coex if "enter fun" in t]
    assert ef == ENTERFUN7_OFFS and len(ef) == 7, "enter-fun-in-coex x7 offsets exact (expect7 CONFIRMED)"
    print(f"  EFUN count={len(ef)} offsets {[hex(x) for x in ef]} plainly")
    # Task 5: row58fd0 token
    print(r"TASK5 row@0x58fd0 token-after-stars (lane32/36): verbatim (START candidate plainly) + stars (10 candidate plainly):")
    j = COEX19_OFFS.index(0x58FD0)
    s5, ln5, t5 = coex[j]
    assert token_of(t5) == ROW58FD0_TOKEN, "row@0x58fd0 token == ATH_PAL_IOCTL_DEVICE_START exact (candidate CONFIRMED)"
    assert stars[j] == 10, "row@0x58fd0 stars=10 exact (candidate CONFIRMED)"
    print(f"  ROW58FD0 @{hex(s5)} len={ln5} stars={stars[j]} token={token_of(t5)!r} (token+stars stated plainly)")
    # Task 6: fuzz
    print("TASK6 FUZZ rng=random.Random(0xB56) mutated big-slice copies x12 (6 trunc + 6 flip, hot rows incl 0x58e80-0x59000) -> coex extractor, bounded <=25:")
    buf = sd[SL_LO:SL_HI]
    base = len(coex_runs(buf))
    assert base == 19, f"slice baseline [coex] x19 verbatim {base}"
    rng = random.Random(0xB56); cases = []
    hot = [o - SL_LO for o in COEX19_OFFS if 0x58E80 <= o < 0x59000]
    assert len(hot) == 6, "fuzz hot rows in named region x6 exact"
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
    print(f"live OK: {VERDICT}; f08 agree trailNO, iswrong2 drift, efun7")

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
