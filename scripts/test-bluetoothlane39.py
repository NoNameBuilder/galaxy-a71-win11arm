#!/usr/bin/env python3
"""BLUETOOTHLANE39 harness: PrepareVSEHeader census + len70 row @0x58fd0 + enter-fun x7 census + fuzz (stdlib).

Basis quoted from lane38 (scripts/test-bluetoothlane38.py): maximal A-runs>=6 lane9 basis in
qcbtfmuart7150.sys; [coex] exact-substring census x19 whole sys; star-run regex \\[coex\\](\\*+)
list19 lane36-38; middle-token regex \\[coex\\]\\*+([A-Za-z_][A-Za-z0-9_]*) (lane30 basis, None
when a space follows the star run). Methods: CS substring containment whole sys; gaps = start
diffs. Seed: --seed flips coex-count 19->20 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane39/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane39"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE39-SYSOK-COEX19-PREP1-LEN70-ENTER7-FUZZ12"
STARS_LANE38 = [10, 10, 5, 11, 13, 14, 9, 9, 8, 10, 8, 10, 10, 13, 13, 12, 12, 5, 12]
PREP1 = [(0x593E0, 72, "[coex]************enter fun PrepareVSEHeader Event default return false ")]
LEN70_ROW = (0x58FD0, 70, "[coex]**********ATH_PAL_IOCTL_DEVICE_START palSendCoexPacket != NULL ,")
ENTERFUN7_OFFS = [0x586E8, 0x58730, 0x58E98, 0x590A8, 0x593E0, 0x59430, 0x594A0]
S10_OFFS = [0x47410, 0x47448, 0x58FD0, 0x59048, 0x59080]
S10_GAPS = [56, 72584, 120, 56]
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
    assert [s for s, _, _ in coex] == COEX19_OFFS, "coex19 offsets exact MATCH lane38 (no drift)"
    stars = [stars_of(t) for _, _, t in coex]
    assert stars == STARS_LANE38 and sum(stars) == 194, "star list/sum MATCH lane38 (no drift)"
    print(f"  COEX19 count={len(coex)} offsets+star-list MATCH lane38 (no drift); star-sum=194")
    # Task 2: PrepareVSEHeader census
    print("TASK2 PrepareVSEHeader CS census whole sys: count actual + ALL verbatim + @0x593e0 membership + token:")
    prep = find(sd, "PrepareVSEHeader")
    assert prep == PREP1, "PrepareVSEHeader x1 table exact"
    toks = [token_of(t) for _, _, t in prep]
    assert toks == ["enter"], "Prepare token-after-stars == 'enter' exact (lane30 regex)"
    member = [r for r in prep if r[0] == 0x593E0]
    assert len(member) == 1, "@0x593e0-row membership YES plainly"
    for (s, ln, t), tk in zip(prep, toks):
        print(f"  PREP @{hex(s)} len={ln} token={tk!r} {t!r}")
    print(f"  PREP count={len(prep)}; @0x593e0 membership=YES plainly; text recheck {prep[0][2]!r} (<=80c)")
    # Task 3: len70 row
    print("TASK3 len70 row @0x58fd0 FULL recheck (drift headline) + token + prev/next [coex] gaps:")
    sel = [i for i, r in enumerate(coex) if r[0] == 0x58FD0]
    assert len(sel) == 1, "len70-row @0x58fd0 x1"
    i = sel[0]; s, ln, t = coex[i]
    assert (s, ln, t) == LEN70_ROW and stars[i] == 10, "len70 offset/len/stars10 exact (no drift)"
    tok = token_of(t)
    assert tok == "ATH_PAL_IOCTL_DEVICE_START", "len70 token-after-stars == ATH_PAL_IOCTL_DEVICE_START exact"
    pgap, ngap = s - coex[i - 1][0], coex[i + 1][0] - s
    assert (coex[i - 1][0], pgap, coex[i + 1][0], ngap) == (0x58FA0, 48, 0x59018, 72), "len70 prev/next gaps 48/72 exact"
    print(f"  LEN70 @{hex(s)} len={ln} stars={stars[i]} token={tok!r} {t!r}")
    print(f"  LEN70 prev-coex @{hex(coex[i-1][0])} gap-in={pgap}B (0x58fd0-0x58fa0); next-coex @{hex(coex[i+1][0])} gap-out={ngap}B (0x59018-0x58fd0) plainly")
    # Task 4: enter fun census
    print("TASK4 'enter fun' CS census whole sys (expect7 candidate plainly): offsets sorted + memberships:")
    ef = find(sd, "enter fun")
    assert [s for s, _, _ in ef] == ENTERFUN7_OFFS, "enter-fun x7 offsets exact (expect7 CONFIRMED)"
    assert all("[coex]" in t and token_of(t) == "enter" for _, _, t in ef), "enter-fun rows == coex enter-token rows x7 exact"
    m58730 = any(s == 0x58730 for s, _, _ in ef)
    m593e0 = any(s == 0x593E0 for s, _, _ in ef)
    assert m58730 and m593e0, "@0x58730/@0x593e0 memberships YES/YES plainly"
    for s, ln, t in ef:
        print(f"  EFUN @{hex(s)} len={ln} {t!r}")
    print(f"  EFUN count={len(ef)} offsets {[hex(x) for x in ENTERFUN7_OFFS]}; @0x58730-row=YES @0x593e0-row=YES plainly")
    # Task 5: stars10 largest-gap recheck
    print("TASK5 stars=10 largest-gap recheck: offsets x5 re-derived from star list + gaps 4 (candidates plainly):")
    s10 = [s for i, (s, _, _) in enumerate(coex) if stars[i] == 10]
    assert s10 == S10_OFFS, "stars10 offsets x5 exact (re-derived)"
    gaps = [s10[i + 1] - s10[i] for i in range(len(s10) - 1)]
    assert gaps == S10_GAPS, "stars10 gaps 56/72584/120/56 exact (candidates CONFIRMED)"
    mi = gaps.index(max(gaps))
    assert max(gaps) == 72584 and (s10[mi], s10[mi + 1]) == (0x47448, 0x58FD0), "largest stars10 gap pair exact"
    print(f"  S10 offsets {[hex(x) for x in s10]} gaps={gaps}; largest={max(gaps)}B between {hex(s10[mi])} -> {hex(s10[mi+1])}")
    # Task 6: fuzz
    print("TASK6 FUZZ rng=random.Random(0xB43) mutated big-slice copies x12 (6 trunc + 6 flip, hot rows incl 0x58600-0x58800 + 0x59300-0x59400) -> extractor, bounded <=25:")
    buf = sd[SL_LO:SL_HI]
    base = len(coex_runs(buf))
    assert base == 19, f"slice baseline [coex] x19 verbatim {base}"
    rng = random.Random(0xB43); cases = []
    hot = [o - SL_LO for o in COEX19_OFFS if (0x58600 <= o < 0x58800) or (0x59300 <= o < 0x59400)]
    assert len(hot) == 3, "fuzz hot rows in named regions x3 exact"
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
    print(f"live OK: {VERDICT}; prep1, len70 gaps48/72, efun7")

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
