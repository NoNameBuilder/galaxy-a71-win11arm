#!/usr/bin/env python3
"""BLUETOOTHLANE54 harness: DefaultBaudRate rows@0x482c0/@0x4a770 FULL + baud gaps + BaudRate census x17 + fuzz (stdlib).

Basis quoted from lane53 (scripts/test-bluetoothlane53.py): maximal A-runs>=6 lane9 basis in
qcbtfmuart7150.sys; [coex] exact-substring census x19 whole sys; leading-star regex \\[coex\\](\\*+)
(lane36 basis); placeholders regex %[0-9a-zA-Z%]* wide (lane23 basis).
Methods: CS substring containment whole sys; gaps = consecutive start diffs.
Seed: --seed flips coex-count 19->20 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane54/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane54"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE54-SYSOK-COEX19-BAUD17-GAP8880-FUZZ12"
STARS_LANE53 = [10, 10, 5, 11, 13, 14, 9, 9, 8, 10, 8, 10, 10, 13, 13, 12, 12, 5, 12]
BAUD482C0 = (0x482C0, 23, "DefaultBaudRate = 0x%X.")
BAUD4A770 = (0x4A770, 31, "HighBaudRate == DefaultBaudRate")
BAUDRATE17 = [
    (0x482C0, 23, "DefaultBaudRate = 0x%X."), (0x48EF8, 14, "SetNVMBaudRate"),
    (0x4A4B8, 25, "+FdoDevConfigHighBaudRate"), (0x4A4F8, 24, "FdoDevConfigHighBaudRate"),
    (0x4A570, 29, "DefaultBaudRate = %d is wrong"), (0x4A5C8, 25, "-FdoDevConfigHighBaudRate"),
    (0x4A730, 30, "+FdoDevConfigHighBaudRate_rome"), (0x4A750, 29, "FdoDevConfigHighBaudRate_rome"),
    (0x4A770, 31, "HighBaudRate == DefaultBaudRate"), (0x4A7A8, 30, "-FdoDevConfigHighBaudRate_rome"),
    (0x4AAD8, 32, "+FdoDevConfigHighBaudRate_rome_1"), (0x4AB30, 31, "FdoDevConfigHighBaudRate_rome_1"),
    (0x4AB50, 32, "-FdoDevConfigHighBaudRate_rome_1"), (0x4AB78, 34, "+FdoDevConfigHighBaudRate_cherokee"),
    (0x4ABC0, 33, "FdoDevConfigHighBaudRate_cherokee"), (0x4ABE8, 34, "-FdoDevConfigHighBaudRate_cherokee"),
    (0x4B998, 38, "ConfigHighBaudRate fail, error = 0x%8X")]
COEX19_OFFS = [0x47410, 0x47448, 0x586E8, 0x58730, 0x58E98, 0x58ED0, 0x58F08, 0x58F48, 0x58FA0,
               0x58FD0, 0x59018, 0x59048, 0x59080, 0x590A8, 0x59110, 0x593E0, 0x59430, 0x59460, 0x594A0]
SL_LO, SL_HI = 0x47400, 0x59500
STAR_RE = re.compile(r"\[coex\](\*+)")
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
    assert [s for s, _, _ in coex] == COEX19_OFFS, "coex19 offsets exact MATCH lane53 (no drift)"
    stars = [stars_of(t) for _, _, t in coex]
    assert stars == STARS_LANE53 and sum(stars) == 194, "star list/sum MATCH lane53 (no drift)"
    print(f"  COEX19 count={len(coex)} offsets+star-list MATCH lane53 (no drift); star-sum=194")
    # Task 2: row@0x482c0
    print("TASK2 row@0x482c0 FULL: len + verbatim + '%' placeholders + 'DefaultBaudRate' count in text:")
    sel = [r for r in ar if r[0] == 0x482C0]
    assert len(sel) == 1 and (sel[0][0], sel[0][1] - sel[0][0], sel[0][2]) == BAUD482C0, "row@0x482c0 offset/len23/text exact"
    t2 = sel[0][2]
    assert PH_RE.findall(t2) == ["%X"] and t2.count("DefaultBaudRate") == 1, "placeholders [%X], 'DefaultBaudRate' x1 exact plainly"
    print(f"  ROW482C0 @{hex(sel[0][0])} len={len(t2)} placeholders={PH_RE.findall(t2)} DefaultBaudRate-x{t2.count('DefaultBaudRate')} {t2!r} (<=80c)")
    # Task 3: row@0x4a770
    print("TASK3 row@0x4a770 FULL: len + verbatim + '%' placeholders statement:")
    sel3 = [r for r in ar if r[0] == 0x4A770]
    assert len(sel3) == 1 and (sel3[0][0], sel3[0][1] - sel3[0][0], sel3[0][2]) == BAUD4A770, "row@0x4a770 offset/len31/text exact"
    t3 = sel3[0][2]
    assert PH_RE.findall(t3) == [] and t3.count("%") == 0, "placeholders [] / '%' x0 exact plainly"
    print(f"  ROW4A770 @{hex(sel3[0][0])} len={len(t3)} placeholders={PH_RE.findall(t3)} pct-count={t3.count('%')} {t3!r} (<=80c)")
    # Task 4: baud gaps
    print("TASK4 baud gaps: (0x4a570-0x482c0) + (0x4a770-0x4a570) arithmetic from re-derived offsets:")
    baud_offs = [0x482C0, 0x4A570, 0x4A770]
    assert all(any(s == o for s, _, _ in ar) for o in baud_offs), "baud offsets re-derived present exact"
    g1, g2 = baud_offs[1] - baud_offs[0], baud_offs[2] - baud_offs[1]
    assert (g1, g2) == (8880, 512), "baud gaps 8880/512 exact"
    print(f"  BAUDGAPS g1=0x4a570-0x482c0={g1}B plainly; g2=0x4a770-0x4a570={g2}B plainly; larger={max(g1, g2)}B plainly")
    # Task 5: BaudRate census
    print("TASK5 'BaudRate' CS run-census whole sys (expect>=3 candidate plainly — actuals stated): count + offsets + @0x4a570 membership:")
    br = find(sd, "BaudRate")
    assert br == BAUDRATE17, "BaudRate x17 table exact (actuals plainly; expect>=3 CONFIRMED, far above)"
    memb = any(s == 0x4A570 for s, _, _ in br)
    assert memb, "@0x4a570 membership YES plainly"
    for s, ln, t in br:
        print(f"  BAUDRATE @{hex(s)} len={ln} {t!r}")
    print(f"  BAUDRATE count={len(br)} offsets {[hex(s) for s, _, _ in br]}; @0x4a570 membership=YES plainly")
    # Task 6: fuzz
    print("TASK6 FUZZ rng=random.Random(0xB58) mutated big-slice copies x12 (6 trunc + 6 flip, hot baud rows incl 0x48280-0x48300 + 0x4a700-0x4a7c0) -> coex extractor, bounded <=25:")
    buf = sd[SL_LO:SL_HI]
    base = len(coex_runs(buf))
    assert base == 19, f"slice baseline [coex] x19 verbatim {base}"
    rng = random.Random(0xB58); cases = []
    hot = [0x482C0 - SL_LO, 0x4A770 - SL_LO]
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
    print(f"live OK: {VERDICT}; row482c0 PH[%X], row4a770 PH[], baud gaps8880/512, baudrate17")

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
