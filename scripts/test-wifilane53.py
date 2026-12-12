#!/usr/bin/env python3
"""WIFILANE53 harness: RPEN row + Interfaces row + FreeReservedMemory row + RPEN census (stdlib only).

Basis quoted: scripts/test-wifilane52.py imported (lane52) for FILES, RPEN_TEXT/SUB_SCSS_TEXT,
uruns (maximal UTF16>=4 runs), mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated:
neighbors = adjacent uruns file-order (U-run order); idx0 no prev. No audit doc. Binaries read-only.

Task6 fuzz: Random(0x53), 12 cases cycling slices [0x37600,0x37640), [0x37fa0,0x37fd0),
[0xb7400,0xb7540) of base, mut_region kinds i%7, scratch tmp/phase-wifilane53/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane53"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane52 = _load("test_wifilane52", "test-wifilane52.py")
lane10 = lane52.lane10
uruns, mut_region, classifier_sanity = lane52.uruns, lane52.mut_region, lane52.classifier_sanity
FILES, BS, RPEN_TEXT, SUB_SCSS_TEXT = lane52.FILES, lane52.BS, lane52.RPEN_TEXT, lane52.SUB_SCSS_TEXT
VERDICT = "WIFILANE53-RPEN1-INTERFACES-FUZZ12-0VIOL"
HD0_TEXT = BS+"Device"+BS+"Harddisk%u"+BS+"Partition0"
PIL_TEXT = BS+"Device"+BS+"PIL"
RPEN_NEIGH = ((0x37618,"local"),(0x38270,HD0_TEXT))
IFACE_NEIGH = ((0xb7400,"RPEC"),(0xb7428,SUB_SCSS_TEXT))
FREE_NEIGH = ((0xb7500,"DHMS"),(0xb7538,PIL_TEXT))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x53, 12, 2.0, 45.0

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def neigh(U, off):
    i = [j for j,(s,e,t) in enumerate(U) if s == off][0]
    prev = (U[i-1][0], U[i-1][2]) if i > 0 else None
    nxt = (U[i+1][0], U[i+1][2]) if i+1 < len(U) else None
    return i, prev, U[i], nxt

def check_census(expect_count=5):
    datas = {}
    for label, rel, size, want, hit in FILES:
        p = ROOT / rel
        assert p.exists() and p.stat().st_size == size and sha(p) == want, f"{label} sha/size MATCH (drift headline)"
        print(f"SHA {label} size={size} sha256={want} MATCH")
        datas[label] = p.read_bytes()
    d = datas["base"]
    U = [(s,e,t) for s,e,_enc,t in uruns(d)]
    # Task1 local recheck
    _i, _p, lc, _n = neigh(U, 0x37618)
    assert (lc[0],lc[1],lc[2]) == (0x37618,0x37622,"local") and len(lc[2]) == 5, "local == lane52 (drift headline)"
    print(f"TASK1 local @{hex(lc[0])} len{len(lc[2])} MATCH")
    # Task2 RPEN row
    ri, rp, rc, rn = neigh(U, 0x37fb0)
    assert (rc[0],rc[1],rc[2]) == (0x37fb0,0x37fc8,RPEN_TEXT) and len(rc[2]) == 12, "RPEN row text/len12 exact (drift headline)"
    assert (rp, rn) == RPEN_NEIGH, "RPEN prev/next exact (U-run order)"
    assert rp == (0x37618,"local"), "RPEN prev==local@0x37618 yes exact"
    assert len(rn[1]) <= 60, "RPEN next <=60c"
    gap_r = rn[0] - 0x37fb0
    assert gap_r == 0x2c0 == 704, "gap RPEN-next 0x2c0(704B) exact"
    print(f"TASK2 RPEN {rc[2]!r} len12 prev@{hex(rp[0])} {rp[1]!r} prev==local={'yes' if rp==(0x37618,'local') else 'no'} "
          f"next@{hex(rn[0])} {rn[1][:60]!r} gap={hex(gap_r)}({gap_r}B)")
    # Task3 Interfaces row
    ii, ip, ic, inn = neigh(U, 0xb7410)
    assert (ic[0],ic[1],ic[2]) == (0xb7410,0xb7424,"Interfaces") and len(ic[2]) == 10, "Interfaces row @0xb7410 text/len10 exact"
    assert (ip, inn) == IFACE_NEIGH, "Interfaces prev/next exact"
    assert inn == (0xb7428,SUB_SCSS_TEXT), "Interfaces next==SUBSYS_SCSS@0xb7428 yes exact"
    assert len(ip[1]) <= 60, "Interfaces prev <=60c"
    gap_i = 0xb7428 - 0xb7410
    assert gap_i == 0x18 == 24, "gap SUBSCSS-Interfaces 0x18(24B) exact"
    print(f"TASK3 Interfaces @{hex(ic[0])} len10 {ic[2]!r} prev@{hex(ip[0])} {ip[1][:60]!r} "
          f"next@{hex(inn[0])} {inn[1]!r} next==SUBSCSS={'yes' if inn==(0xb7428,SUB_SCSS_TEXT) else 'no'} gap={hex(gap_i)}({gap_i}B)")
    # Task4 FreeReservedMemory row
    fi, fp, fc, fn = neigh(U, 0xb7510)
    assert (fc[0],fc[1],fc[2]) == (0xb7510,0xb7534,"FreeReservedMemory") and len(fc[2]) == 18, "FreeReservedMemory row text/len18 exact (drift headline)"
    assert (fp, fn) == FREE_NEIGH, "FreeReservedMemory prev/next exact"
    assert fp == (0xb7500,"DHMS"), "FreeReserved prev==DHMS@0xb7500 yes exact"
    assert len(fn[1]) <= 60, "FreeReserved next <=60c"
    gap_f = fn[0] - 0xb7510
    assert gap_f == 0x28 == 40, "gap FreeReserved-next 0x28(40B) exact"
    print(f"TASK4 FreeReserved {fc[2]!r} len18 prev@{hex(fp[0])} {fp[1]!r} prev==DHMS={'yes' if fp==(0xb7500,'DHMS') else 'no'} "
          f"next@{hex(fn[0])} {fn[1][:60]!r} gap={hex(gap_f)}({gap_f}B)")
    # Task5 RPEN census
    rpen = [(s,t) for s,e,t in U if RPEN_TEXT in t]
    assert rpen == [(0x37fb0,RPEN_TEXT)] and len(rpen) == 1, "RPEN-containing x1 exact (candidate x1 confirmed)"
    assert (0x37fb0,RPEN_TEXT) in rpen, "@0x37fb0 membership yes"
    print(f"TASK5 RPEN-CS x{len(rpen)} @37fb0-membership={'yes' if (0x37fb0,RPEN_TEXT) in rpen else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-52)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("local", d[0x37600:0x37640]), ("rpen", d[0x37fa0:0x37fd0]), ("free", d[0xb7400:0xb7540])]
    for i in range(N_FUZZ):
        sname, orig = slices[i % 3]; kind = i % 7; t0 = time.monotonic()
        try:
            mutated = mut_region(orig, rng, kind)
            path = TMP / f"fuzz-case-{i:02d}.bin"; path.write_bytes(mutated)
            data = path.read_bytes()
            assert data == mutated, "scratch readback == mutated copy"
            classifier_sanity(data)
            U = uruns(data)
            assert len(U)*8 <= len(data), "uruns count bounded n*8<=len"
            nc = sum(1 for _s,_e,_enc,t in U if ".count" in t)
            assert 0 <= nc <= len(U), ".count slice count bounded"
            el = time.monotonic() - t0; maxt = max(maxt, el)
            assert el <= CASE_MAX_S, f"elapsed {el:.3f}s <=2s"
            print(f"FUZZ case={i:02d} slice={sname} kind={lane10.fuzz9.REGION_KINDS[kind]} len={len(data)} uruns={len(U)} count={nc} elapsed={el:.3f}s OK")
        except AssertionError as ex:
            violations.append(f"case-{i:02d}({sname}): AssertionError: {ex}")
            print(f"FUZZ case={i:02d} slice={sname} VIOLATION {ex}")
        except Exception as ex:
            violations.append(f"case-{i:02d}({sname}): {type(ex).__name__}: {ex}")
            print(f"FUZZ case={i:02d} slice={sname} VIOLATION {type(ex).__name__}: {ex}")
    wall = time.monotonic() - t_start
    print(f"FUZZ-DONE seed=0x53 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
    for v in violations: print(f"  VIOLATION {v}")
    assert wall <= WALL_MAX_S, f"wall {wall:.3f}s <=45s"
    assert violations == [], f"fuzz violations x{len(violations)} must be 0"
    return wall, maxt

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed-expectation.txt").write_text(f"{VERDICT}\nmutated .count count 5->4\n")
            check_census(expect_count=4)  # must FAIL
            print("FAIL unexpected: seed passed"); return 1
        datas = check_census()
        wall, maxt = run_fuzz(datas)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane53)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; local no drift; RPEN next=Harddisk0 gap704; Interfaces@b7410 gap24 next=SUBSCSS yes; "
              f"FreeRes next=PIL gap40; RPEN1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
