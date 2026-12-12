#!/usr/bin/env python3
"""WIFILANE27 harness: INVALID PATH census + Harddisk rows + Partition runs (stdlib only).

Basis quoted: scripts/test-wifilane26.py imported (lane26) for FILES, uruns (maximal UTF16>=4
runs), mut_region (fuzz9 kinds), classifier_sanity, DEV_U via DEV_PAT census, BS. Method
stated: placeholders regex %[0-9]*[a-zA-Z%]+ (lane12/lane26); Partition-suffix = segment after
'Partition' up to next BS or end. Neighbors = adjacent uruns file-order. No audit doc.

Task5 fuzz: Random(0x27), 12 cases cycling slices [0x38200,0x38400) and INVALID+-256 of base,
mut_region kinds i%7, scratch tmp/phase-wifilane27/. Checks: readback, classifier sanity,
uruns bound n*8<=len, Partition-count bounded, elapsed<=2s, wall<=45s. Baseline whole-base
Partition count 2 asserted (seed flips 2->3 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane27"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane26 = _load("test_wifilane26", "test-wifilane26.py")
lane10 = lane26.lane10
uruns, mut_region, classifier_sanity = lane26.uruns, lane26.mut_region, lane26.classifier_sanity
FILES, BS = lane26.FILES, lane26.BS
VERDICT = "WIFILANE27-INVALID1-PART2-FUZZ12-0VIOL"
HARD_ROWS = [(0x38270,0x382aa,BS+"Device"+BS+"Harddisk%u"+BS+"Partition0"),
             (0x382d0,0x3830e,BS+"Device"+BS+"Harddisk%u"+BS+"Partition%u"+BS)]
HARD_PH = [["%u"],["%u","%u"]]
ROW3_NEIGH = ((0x382b0,"INVALID PATH"),(0x38a10,BS+"Device"+BS+"IPC"))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x27, 12, 2.0, 45.0

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def neigh(U, off):
    i = [j for j,(s,e,t) in enumerate(U) if s == off][0]
    return (U[i-1][0], U[i-1][2]), U[i], (U[i+1][0], U[i+1][2])

def check_census(expect_part=2):
    datas = {}
    for label, rel, size, want, hit in FILES:
        p = ROOT / rel
        assert p.exists() and p.stat().st_size == size and sha(p) == want, f"{label} sha/size MATCH (drift headline)"
        print(f"SHA {label} size={size} sha256={want} MATCH")
        datas[label] = p.read_bytes()
    d = datas["base"]
    U = [(s,e,t) for s,e,_enc,t in uruns(d)]
    # Task1 Harddisk x2
    hard = [(s,e,t) for s,e,t in U if "Harddisk" in t]
    assert hard == HARD_ROWS, "Harddisk x2 (offset,end,text) exact (drift headline)"
    for (s,e,t), want_ph in zip(hard, HARD_PH):
        ph = re.findall(r"%[0-9]*[a-zA-Z%]+", t)
        assert ph == want_ph, f"@{hex(s)} placeholders exact"
        print(f"TASK1 HARD @{hex(s)} len={len(t)} {t!r} placeholders={ph}")
    # Task2 INVALID PATH
    inv = [(s,e,t) for s,e,t in U if "INVALID PATH" in t]
    assert inv == [(0x382b0,0x382c8,"INVALID PATH")] and len(inv) == 1, "INVALID PATH U x1 exact"
    assert inv[0][0] == 0x382b0, "@0x382b0 membership yes"
    print(f"TASK2 INVALID PATH U-CS x{len(inv)} (<=6 quoted):")
    for s,e,t in inv[:6]: print(f"  INVALID {hex(s)} len={len(t)} {t!r}")
    print(f"  @0x382b0 membership={'yes' if any(s==0x382b0 for s,_,_ in inv) else 'no'}")
    # Task3 Partition
    part = [(s,e,t) for s,e,t in U if "Partition" in t]
    assert len(part) == expect_part, f"Partition count x{expect_part} (seed mutates this)"
    assert part == HARD_ROWS and len(part) == 2, "Partition x2 == Harddisk rows exact"
    mem = {s: any(s == ss for ss,_,_ in part) for s,_,_ in HARD_ROWS}
    assert mem == {0x38270:True, 0x382d0:True}, "Harddisk rows Partition membership yes/yes exact"
    segs = [t.split("Partition",1)[1].split(BS)[0] for s,e,t in part]
    assert segs == ["0","%u"] and len(set(segs)) == 2, "distinct Partition-suffixes ['0','%u'] exact"
    print(f"TASK3 Partition U-CS x{len(part)} (<=8 quoted) Harddisk-membership={mem}:")
    for s,e,t in part[:8]: print(f"  PART {hex(s)} len={len(t)} {t!r}")
    print(f"  PARTITION-SUFFIXES distinct={segs} (segment to next backslash-or-end, <=8)")
    # Task4 row3 neighbors + gap
    p, c, n = neigh(U, 0x382d0)
    assert (p, n) == ROW3_NEIGH, "row3@0x382d0 prev/next exact"
    assert len(p[1]) <= 60 and len(n[1]) <= 60, "row3 neighbors <=60c"
    gap = 0x382d0 - 0x38270
    assert gap == 0x60 == 96, "gap row3-Harddisk0 =0x60(96B) exact"
    print(f"TASK4 row3 prev@{hex(p[0])} {p[1][:60]!r} next@{hex(n[0])} {n[1][:60]!r} gap-to-Harddisk0={hex(gap)}({gap}B)")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("hard", d[0x38200:0x38400]), ("invalid", d[0x382b0-256:0x382b0+256])]
    for i in range(N_FUZZ):
        sname, orig = slices[i % 2]; kind = i % 7; t0 = time.monotonic()
        try:
            mutated = mut_region(orig, rng, kind)
            path = TMP / f"fuzz-case-{i:02d}.bin"; path.write_bytes(mutated)
            data = path.read_bytes()
            assert data == mutated, "scratch readback == mutated copy"
            classifier_sanity(data)
            U = uruns(data)
            assert len(U)*8 <= len(data), "uruns count bounded n*8<=len"
            np_ = sum(1 for _s,_e,_enc,t in U if "Partition" in t)
            assert 0 <= np_ <= len(U), "Partition slice count bounded"
            el = time.monotonic() - t0; maxt = max(maxt, el)
            assert el <= CASE_MAX_S, f"elapsed {el:.3f}s <=2s"
            print(f"FUZZ case={i:02d} slice={sname} kind={lane10.fuzz9.REGION_KINDS[kind]} len={len(data)} uruns={len(U)} part={np_} elapsed={el:.3f}s OK")
        except AssertionError as ex:
            violations.append(f"case-{i:02d}({sname}): AssertionError: {ex}")
            print(f"FUZZ case={i:02d} slice={sname} VIOLATION {ex}")
        except Exception as ex:
            violations.append(f"case-{i:02d}({sname}): {type(ex).__name__}: {ex}")
            print(f"FUZZ case={i:02d} slice={sname} VIOLATION {type(ex).__name__}: {ex}")
    wall = time.monotonic() - t_start
    print(f"FUZZ-DONE seed=0x27 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
    for v in violations: print(f"  VIOLATION {v}")
    assert wall <= WALL_MAX_S, f"wall {wall:.3f}s <=45s"
    assert violations == [], f"fuzz violations x{len(violations)} must be 0"
    return wall, maxt

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed-expectation.txt").write_text(f"{VERDICT}\nmutated Partition count 2->3\n")
            check_census(expect_part=3)  # must FAIL
            print("FAIL unexpected: seed passed"); return 1
        datas = check_census()
        wall, maxt = run_fuzz(datas)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane27)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; Harddisk x2 no drift ph %u / %u%u; INVALID x1 @382b0; Partition x2 suffixes0/%u; "
              f"row3 neigh INVALID/IPC gap96; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
