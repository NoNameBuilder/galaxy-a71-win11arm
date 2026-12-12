#!/usr/bin/env python3
"""BLUETOOTHLANE38 harness: second HciFltInsertEvent row @0x58730 + palSend census + top3-len + fuzz (stdlib).

Basis quoted from lane37 (scripts/test-bluetoothlane37.py): maximal A-runs>=6 lane9 basis in
qcbtfmuart7150.sys; [coex] exact-substring census x19 whole sys; star-run regex \\[coex\\](\\*+)
list19 lane36/37 star-sum194; middle-token regex \\[coex\\]\\*+([A-Za-z_][A-Za-z0-9_]*) (lane30
basis, None when a space follows the star run); placeholders regex %[0-9a-zA-Z%]* wide (lane23
basis). Methods: CS substring containment whole sys; gaps = consecutive start diffs; top3 by
text length desc, ties by offset asc. Seed: --seed flips coex-count 19->20 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane38/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane38"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE38-SYSOK-COEX19-HCIFLT2-PAL3-S10GAP-FUZZ12"
STARS_LANE37 = [10, 10, 5, 11, 13, 14, 9, 9, 8, 10, 8, 10, 10, 13, 13, 12, 12, 5, 12]
POS3_ROW = (0x586E8, 39, "[coex]*****enter fun HciFltInsertEvent ")
ROW58730 = (0x58730, 63, "[coex]***********enter fun HciFltInsertEvent Evt = null return ")
PAL3 = [(0x58ED0, 51, "[coex]************** palSendCoexPacket return = %d "),
        (0x58F08, 56, "[coex]*********palSendCoexPacket send condition is wrong"),
        (0x58FD0, 70, "[coex]**********ATH_PAL_IOCTL_DEVICE_START palSendCoexPacket != NULL ,")]
TOP3 = [(0x594A0, 78, 12), (0x593E0, 72, 12), (0x58FD0, 70, 10)]  # (offset, len, stars)
LEN72_ROW = (0x593E0, 72, 12, "[coex]************enter fun PrepareVSEHeader Event default return false ")
S10_OFFS = [0x47410, 0x47448, 0x58FD0, 0x59048, 0x59080]
S10_GAPS = [56, 72584, 120, 56]
COEX19_OFFS = [0x47410, 0x47448, 0x586E8, 0x58730, 0x58E98, 0x58ED0, 0x58F08, 0x58F48, 0x58FA0,
               0x58FD0, 0x59018, 0x59048, 0x59080, 0x590A8, 0x59110, 0x593E0, 0x59430, 0x59460, 0x594A0]
SL_LO, SL_HI = 0x47400, 0x59500
STAR_RE = re.compile(r"\[coex\](\*+)")
TOK_RE = re.compile(r"\[coex\]\*+([A-Za-z_][A-Za-z0-9_]*)")
PH_RE = re.compile(r"%[0-9a-zA-Z%]*")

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
    # Task 1: re-derive 19 + star list anchor
    print("TASK1 re-derive [coex]x19 whole sys (drift headline count) + star-list anchor vs lane37:")
    coex = coex_runs(sd)
    exp_n = 20 if flip_first else 19
    assert len(coex) == exp_n, f"[coex] runs x{exp_n} (baseline x19 expect; seed flips to 20; drift headline if !=19)"
    assert [s for s, _, _ in coex] == COEX19_OFFS, "coex19 offsets exact MATCH lane37 (no drift)"
    stars = [stars_of(t) for _, _, t in coex]
    assert stars == STARS_LANE37 and sum(stars) == 194, "star list/sum MATCH lane37 (no drift)"
    print(f"  COEX19 count={len(coex)} offsets+star-list MATCH lane37 (no drift); star-sum=194")
    # Task 2: second HciFlt row
    print("TASK2 second HciFltInsertEvent row @0x58730 FULL recheck (drift headline) + token + gap vs pos3 + '%':")
    hf = find(sd, "HciFltInsertEvent")
    assert hf == [POS3_ROW, ROW58730], "HciFltInsertEvent x2 table exact (pos3 + second @0x58730)"
    s, ln, t = hf[1]
    tok = token_of(t)
    assert tok == "enter", "row@0x58730 token-after-stars == 'enter' exact"
    gap = s - hf[0][0]
    assert gap == 72, "gap 0x58730-0x586e8=72 exact"
    ph = PH_RE.findall(t)
    assert ph == [] and t.count("%") == 0, "row@0x58730 '%' count x0, placeholders [] exact"
    print(f"  ROW58730 @{hex(s)} len={ln} token={tok!r} pct-count={t.count('%')} placeholders={ph} {t!r}")
    print(f"  ROW58730 gap-vs-pos3 = 0x58730-0x586e8 = {gap}B plainly")
    # Task 3: palSend census
    print("TASK3 palSendCoexPacket CS census whole sys (expect3 candidate plainly): ALL verbatim + max-row membership:")
    pal = find(sd, "palSendCoexPacket")
    assert pal == PAL3, "palSend x3 table exact (expect3 CONFIRMED)"
    member = [r for r in pal if r[0] == 0x58ED0]
    assert len(member) == 1 and member[0] == PAL3[0], "max-row @0x58ed0 membership YES exact"
    for s, ln, t in pal:
        print(f"  PAL @{hex(s)} len={ln} {t!r}")
    print(f"  PAL count={len(pal)}; max-row@0x58ed0 membership=YES plainly; max-row text recheck {PAL3[0][2]!r} (<=80c)")
    # Task 4: top3-len rows
    print("TASK4 top3-len rows (desc len, tie offset-asc): offset/len/stars + len72 text/token + len70 numbers:")
    order = sorted(range(len(coex)), key=lambda i: (-coex[i][1], coex[i][0]))[:3]
    top3 = [(coex[i][0], coex[i][1], stars[i]) for i in order]
    assert top3 == TOP3, "top3 (offset,len,stars) exact MATCH lane37"
    len72 = coex[order[1]]
    assert (len72[0], len72[1], stars[order[1]], len72[2]) == LEN72_ROW, "len72 row @0x593e0 full exact"
    assert token_of(len72[2]) == "enter", "len72 token-after-stars == 'enter' exact"
    for (s, ln, st_), i in zip(top3, order):
        print(f"  TOP @{hex(s)} len={ln} stars={st_} {coex[i][2]!r}")
    print(f"  TOP3={[(hex(s), ln, st_) for s, ln, st_ in top3]}; len72-row @{hex(len72[0])} token='enter' text-above (<=120c); len70-row @0x58fd0 len={top3[2][1]} stars={top3[2][2]} plainly (text in log only)")
    # Task 5: stars=10 offsets/gaps
    print("TASK5 stars=10 offsets (positions 1/2/10/12/13 lane37): list + consecutive gaps (4) + largest pair:")
    s10 = [(i + 1, s) for i, (s, _, _) in enumerate(coex) if stars[i] == 10]
    assert [s for _, s in s10] == S10_OFFS and [p for p, _ in s10] == [1, 2, 10, 12, 13], "stars10 offsets/positions exact"
    gaps = [S10_OFFS[i + 1] - S10_OFFS[i] for i in range(len(S10_OFFS) - 1)]
    assert gaps == S10_GAPS, "stars10 gaps 56/72584/120/56 exact"
    mi = gaps.index(max(gaps))
    assert max(gaps) == 72584 and (S10_OFFS[mi], S10_OFFS[mi + 1]) == (0x47448, 0x58FD0), "largest stars10 gap pair exact"
    print(f"  S10 offsets {[hex(x) for x in S10_OFFS]} gaps={gaps}; largest={max(gaps)}B between {hex(S10_OFFS[mi])} -> {hex(S10_OFFS[mi+1])}")
    # Task 6: fuzz
    print("TASK6 FUZZ rng=random.Random(0xB42) mutated big-slice copies x12 (6 trunc + 6 flip, hot rows incl 0x58600-0x58800 + 0x58e00-0x58f50) -> extractor, bounded <=25:")
    buf = sd[SL_LO:SL_HI]
    base = len(coex_runs(buf))
    assert base == 19, f"slice baseline [coex] x19 verbatim {base}"
    rng = random.Random(0xB42); cases = []
    hot = [o - SL_LO for o in COEX19_OFFS if (0x58600 <= o < 0x58800) or (0x58E00 <= o < 0x58F50)]
    assert len(hot) == 6, "fuzz hot rows in named regions x6 exact"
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
    print(f"live OK: {VERDICT}; row58730 gap72 pct0, pal3, S10 largest72584")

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
