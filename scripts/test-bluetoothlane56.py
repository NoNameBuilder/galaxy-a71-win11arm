#!/usr/bin/env python3
"""BLUETOOTHLANE56 harness: HighBaudRate x14 offsets + row@0x48ef8 FULL + row@0x482e0 FULL + DynamicSwitch census + fuzz (stdlib).

Basis quoted from lane55 (scripts/test-bluetoothlane55.py): maximal A-runs>=6 lane9 basis in
qcbtfmuart7150.sys; [coex] exact-substring census x19 whole sys; leading-star regex \\[coex\\](\\*+)
(lane36 basis); placeholders regex %[0-9a-zA-Z%]* wide (lane23 basis).
Methods: CS substring containment whole sys; neighbors = adjacent maximal A-runs in file order;
gaps = start-offset arithmetic.
Seed: --seed flips coex-count 19->20 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane56/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane56"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE56-SYSOK-COEX19-HIGH14-DYN1-FUZZ12"
STARS_LANE55 = [10, 10, 5, 11, 13, 14, 9, 9, 8, 10, 8, 10, 10, 13, 13, 12, 12, 5, 12]
HIGH14_OFFS = [0x4A4B8, 0x4A4F8, 0x4A5C8, 0x4A730, 0x4A750, 0x4A770, 0x4A7A8, 0x4AAD8,
               0x4AB30, 0x4AB50, 0x4AB78, 0x4ABC0, 0x4ABE8, 0x4B998]
ROW48EF8 = (0x48EF8, 14, "SetNVMBaudRate")
ROW482E0 = (0x482E0, 16, "Baudrate = 0x%X.")
DYN1 = [(0x482A8, 21, "DynamicSwitch = 0x%X.")]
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
    assert [s for s, _, _ in coex] == COEX19_OFFS, "coex19 offsets exact MATCH lane55 (no drift)"
    stars = [stars_of(t) for _, _, t in coex]
    assert stars == STARS_LANE55 and sum(stars) == 194, "star list/sum MATCH lane55 (no drift)"
    print(f"  COEX19 count={len(coex)} offsets+star-list MATCH lane55 (no drift); star-sum=194")
    # Task 2: HighBaudRate offsets
    print("TASK2 HighBaudRate CS x14 (lane55 method, runs>=6): ALL offsets log; brief count14 + 2nd offset plainly:")
    hb = find(sd, "HighBaudRate")
    assert [s for s, _, _ in hb] == HIGH14_OFFS and len(hb) == 14, "HighBaudRate x14 offsets exact MATCH lane55"
    assert hb[1][0] == 0x4A4F8, "2nd HighBaudRate offset 0x4a4f8 exact plainly"
    print(f"  HIGHBAUD count={len(hb)} offsets {[hex(s) for s, _, _ in hb]}; 2nd-offset={hex(hb[1][0])} plainly")
    # Task 3: row@0x48ef8 FULL
    print("TASK3 row@0x48ef8 FULL: len + verbatim + 'BaudRate' count in text + '%' placeholders:")
    sel3 = [r for r in ar if r[0] == 0x48EF8]
    assert len(sel3) == 1 and (sel3[0][0], sel3[0][1] - sel3[0][0], sel3[0][2]) == ROW48EF8, "row@0x48ef8 offset/len14/text exact"
    t3 = sel3[0][2]
    assert t3.count("BaudRate") == 1 and PH_RE.findall(t3) == [] and t3.count("%") == 0, "'BaudRate' x1, placeholders []/'%'x0 exact plainly"
    print(f"  ROW48EF8 @{hex(sel3[0][0])} len={len(t3)} BaudRate-x{t3.count('BaudRate')} placeholders={PH_RE.findall(t3)} {t3!r} (<=80c)")
    # Task 4: row@0x482e0 FULL + prev recheck
    print("TASK4 row@0x482e0 FULL vs lane55 next-token (agree plainly) + '%X' count + prev==row@482c0 recheck (gap32 candidate):")
    idx4 = [j for j, r in enumerate(ar) if r[0] == 0x482E0]
    assert len(idx4) == 1, "row@0x482e0 x1 exact"
    i4 = idx4[0]; s4, e4, t4 = ar[i4]
    assert (s4, e4 - s4, t4) == ROW482E0, "row@0x482e0 offset/len16/text AGREE lane55 plainly (no drift)"
    assert t4.count("%X") == 1, "'%X' count x1 exact plainly"
    prev4 = ar[i4 - 1]
    assert prev4[0] == 0x482C0 and (s4 - prev4[0]) == 32, "prev==row@0x482c0 recheck YES, gap32B exact plainly (candidate CONFIRMED)"
    print(f"  ROW482E0 @{hex(s4)} len={e4-s4} pctX-count={t4.count('%X')} {t4!r} (<=80c) AGREE plainly; prev@{hex(prev4[0])} gap={s4-prev4[0]}B plainly")
    # Task 5: DynamicSwitch census
    print("TASK5 DynamicSwitch CS run-census whole sys (expect>=1 candidate plainly — actuals stated) + prev-of-482c0 membership:")
    dyn = find(sd, "DynamicSwitch")
    assert dyn == DYN1, "DynamicSwitch x1 exact (expect>=1 CONFIRMED, actual x1 plainly)"
    i5 = [j for j, r in enumerate(ar) if r[0] == 0x482C0][0]
    assert ar[i5 - 1][0] == 0x482A8 and ar[i5 - 1][2] == DYN1[0][2], "prev-of-482c0 membership YES, text==lane55 prev exact"
    print(f"  DYN count={len(dyn)} offsets {[hex(s) for s, _, _ in dyn]}; prev-of-482c0 @0x482a8 membership=YES plainly")
    # Task 6: fuzz
    print("TASK6 FUZZ rng=random.Random(0xB60) mutated big-slice copies x12 (6 trunc + 6 flip, hot rows incl 0x48280-0x48320 + 0x48ec0-0x48f30) -> coex extractor, bounded <=25:")
    buf = sd[SL_LO:SL_HI]
    base = len(coex_runs(buf))
    assert base == 19, f"slice baseline [coex] x19 verbatim {base}"
    rng = random.Random(0xB60); cases = []
    hot = [o - SL_LO for o in (0x482A8, 0x482C0, 0x482E0, 0x48EF8)]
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
    print(f"live OK: {VERDICT}; high14 2nd0x4a4f8, row48ef8 PH[], row482e0 agree, dyn1")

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
