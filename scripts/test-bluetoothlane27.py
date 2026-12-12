#!/usr/bin/env python3
"""BLUETOOTHLANE27 harness: IsPairEntryExistInList whole-sys census + AddEntryToList + fuzz (stdlib).

Basis quoted from lane26 (scripts/test-bluetoothlane26.py): maximal A-runs>=6 lane9 basis in
qcbtfmuart7150.sys; between7 window rows @0x58d38/@0x58d70/@0x58dc8/@0x58e08; placeholders regex
%[0-9a-zA-Z%]* wide (lane23 basis); window [0x58b00,0x59000) start-in (lane19 basis).
Methods: exact-case substring containment on decoded A-runs; U-check = maximal U-runs>=4
containing 'ispairentryexistinlist' CI (lower) + byte-CI U-form cross-check (lane11 method);
segment = text after 'IsPairEntryExistInList: ' (split once); level info!/error! substrings (CS).
Seed: --seed flips IsPair-count expectation 4->5 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane27/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane27"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE27-SYSOK-ISPAIR4-U0-ADD1-FUZZ12"
ISPAIR4 = [  # (offset, len, text, segment, level, placeholders)
    (0x58D38, 54, "IsPairEntryExistInList: info! pair count = PairCnt(%d)", "info! pair count = PairCnt(%d)", "info!", ["%d"]),
    (0x58D70, 80, "IsPairEntryExistInList: error! pair count greater than 1, oid(0x%x)  PairCnt(%d)", "error! pair count greater than 1, oid(0x%x)  PairCnt(%d)", "error!", ["%x", "%d"]),
    (0x58DC8, 56, "IsPairEntryExistInList: info! need not check match entry", "info! need not check match entry", "info!", []),
    (0x58E08, 45, "IsPairEntryExistInList: cur (0x%x) ret (0x%x)", "cur (0x%x) ret (0x%x)", "none", ["%x", "%x"])]
ADD1 = [(0x58E38, 42, "AddEntryToList: error! entry malloc fail! ")]
LO, HI = 0x58B00, 0x59000
SL_LO, SL_HI = 0x58D00, 0x58F00
PH_RE = re.compile(r"%[0-9a-zA-Z%]*")

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def aruns(data):
    return [(m.start(), m.end(), m.group().decode()) for m in re.finditer(rb"[\x20-\x7e]{6,}", data)]
def uruns(data):
    return [(m.start(), m.end(), m.group().decode("utf-16le"))
            for m in re.finditer(rb"(?:[\x20-\x7e]\x00){4,}", data)]
def counts(data):
    rs = [t for _, _, t in aruns(data)]
    return (sum(1 for t in rs if "IsPairEntryExistInList" in t), sum(1 for t in rs if "AddEntryToList" in t))

def check_live(flip_first=False):
    sp = BTDIR / "qcbtfmuart7150.sys"
    assert sp.stat().st_size == SYS_SIZE and sha(sp) == SYS_SHA, "sys sha/size MATCH"
    print(f"TASK1 sys sha256={SYS_SHA} size={SYS_SIZE} MATCH")
    sd = sp.read_bytes(); ar = aruns(sd)
    # Task 1: census + U check
    print("TASK1 IsPair census: maximal A-runs>=6 containing exact 'IsPairEntryExistInList' (whole sys); U-runs>=4 CI check:")
    sel = [(s, e - s, t) for s, e, t in ar if "IsPairEntryExistInList" in t]
    exp_n = 5 if flip_first else 4
    assert len(sel) == exp_n, f"IsPair runs x{exp_n} (baseline x4; seed flips to 5; drift headline if window subset !=4)"
    assert sel == [(o, ln, t) for o, ln, t, _, _, _ in ISPAIR4], "IsPair4 table exact"
    n_in = sum(1 for s, _, _ in sel if LO <= s < HI)
    assert n_in == 4, "in-window subset x4 exact (no drift vs expect>=4)"
    u_ci = [r for r in uruns(sd) if "ispairentryexistinlist" in r[2].lower()]
    byte_u = sd.lower().count("ispairentryexistinlist".encode("utf-16le"))
    assert u_ci == [] and byte_u == 0, "U-runs CI x0 + byte-U x0 exact (A-form only)"
    for s, ln, t in sel:
        print(f"  ISPAIR @{hex(s)} len={ln} {t!r}")
    print(f"  ISPAIR count={len(sel)} in-window x{n_in}; U-runs>=4 containing CI x{len(u_ci)} (byte-U-form x{byte_u}) A-form only")
    # Task 2: classification
    print("TASK2 classification: segment after 'IsPairEntryExistInList: ' (split once); levels info!/error!; placeholders wide regex:")
    lv = {"info!": 0, "error!": 0, "none": 0}
    for (s, ln, t), (_, _, _, seg, level, ph) in zip(sel, ISPAIR4):
        got_seg = t.split("IsPairEntryExistInList: ", 1)[1] if "IsPairEntryExistInList: " in t else "?"
        assert got_seg == seg, f"segment exact @{hex(s)}"
        got_lv = "info!" if "info!" in t else ("error!" if "error!" in t else "none")
        assert got_lv == level, f"level exact @{hex(s)}"
        lv[got_lv] += 1
        got_ph = PH_RE.findall(t)
        assert got_ph == ph, f"placeholders exact @{hex(s)}"
        print(f"  SEG @{hex(s)} level={got_lv} placeholders={got_ph} segment={seg!r}")
    assert (lv["info!"], lv["error!"], lv["none"]) == (2, 1, 1), "levels info2/error1/none1 exact"
    print(f"  LVL info! x{lv['info!']} error! x{lv['error!']} none x{lv['none']}")
    # Task 3: geography
    print(f"TASK3 geography: offsets min/max; in-window [{hex(LO)},{hex(HI)}) vs outside:")
    offs = [s for s, _, _ in sel]
    outside = [(s, t) for s, _, t in sel if not (LO <= s < HI)]
    assert (min(offs), max(offs)) == (0x58D38, 0x58E08) and outside == [], "geo min/max exact, outside x0 exact"
    print(f"  GEO min={hex(min(offs))} max={hex(max(offs))} in-window x{len(sel)-len(outside)} outside x{len(outside)} (x0 statement: no outside runs)")
    # Task 4: AddEntryToList companion
    print("TASK4 AddEntryToList: runs containing exact 'AddEntryToList' (<=5 verbatim); malloc-fail recheck @0x58e38:")
    add = [(s, e - s, t) for s, e, t in ar if "AddEntryToList" in t]
    assert add == ADD1, "AddEntry x1 exact (malloc-fail @0x58e38 len42 MATCH lane26, no drift)"
    for s, ln, t in add:
        print(f"  ADD @{hex(s)} len={ln} {t!r}")
    print(f"  ADD count={len(add)} malloc-fail text rechecked exact @0x58e38 len42")
    # Task 5: fuzz
    print("TASK5 FUZZ rng=random.Random(0xB37) mutated slice copies x12 (6 trunc + 6 flip in 0x58d00-0x58f00 bytes) -> extractor, bounded <=10:")
    buf = sd[SL_LO:SL_HI]
    base = counts(buf)
    assert base == (4, 1), f"slice baseline (IsPair,AddEntry) verbatim {base}"
    rng = random.Random(0xB37); cases = []
    hot = [o - SL_LO for o, _, _ in sel] + [ADD1[0][0] - SL_LO]
    for i in range(6):
        cut = rng.randrange(200, len(buf))
        cases.append((f"slice-trunc{i}@{cut}", buf[:cut]))
    for i in range(6):
        m = bytearray(buf)
        for _ in range(rng.randrange(1, 5)):
            pos = max(0, min(len(m) - 1, rng.choice(hot) + rng.randrange(0, 40)))
            m[pos] ^= rng.randrange(1, 256)
        cases.append((f"slice-flip{i}inispair", bytes(m)))
    assert len(cases) == 12
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.bin"; cp.write_bytes(data); ts = time.monotonic()
        c = counts(cp.read_bytes()); el = time.monotonic() - ts
        assert el < 2.0 and all(v <= 10 for v in c), f"fuzz {nm} bounded {c}<=10"
        print(f"  FUZZ {nm} len={len(data)} (IsPair,Add)->{c} (base(4,1)) ({el:.4f}s)")
    tot = time.monotonic() - t0
    assert tot < 45, "fuzz total <45s"
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline reproduces IsPair count x4 verbatim")
    shutil.rmtree(TMP, ignore_errors=True)
    assert not TMP.exists(), "scratch absent after fuzz"
    print(f"live OK: {VERDICT}; levels info2/error1/none1, geo in4/out0")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed.txt").write_text("mutated: IsPair-count expectation 4->5\n")
            check_live(flip_first=True)  # must FAIL at Task1 census assert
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
