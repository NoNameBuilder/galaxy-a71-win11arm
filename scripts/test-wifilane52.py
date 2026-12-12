#!/usr/bin/env python3
"""WIFILANE52 harness: local row + SUBSYS_SCSS row + DHMS row + SUBSYS census (stdlib only).

Basis quoted: scripts/test-wifilane51.py imported (lane51) for FILES, uruns (maximal UTF16>=4
runs), mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated: neighbors = adjacent
uruns file-order (U-run order); idx0 no prev. Census = CS substring on decoded runs (plain).
No audit doc. Binaries read-only.

Task6 fuzz: Random(0x52), 12 cases cycling slices [0x375f0,0x37650) and [0xb7440,0xb7530)
of base, mut_region kinds i%7, scratch tmp/phase-wifilane52/. Checks: readback, classifier
sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane52"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane51 = _load("test_wifilane51", "test-wifilane51.py")
lane10 = lane51.lane10
uruns, mut_region, classifier_sanity = lane51.uruns, lane51.mut_region, lane51.classifier_sanity
FILES, BS, DDQSM_TEXT = lane51.FILES, lane51.BS, lane51.DDQSM_TEXT
VERDICT = "WIFILANE52-LOCAL-SUBSYS4-FUZZ12-0VIOL"
RPEN_TEXT = BS+"Device"+BS+"RPEN"
SUB_SCSS_TEXT = BS+"Device"+BS+"SUBSYS_SCSS"
SUBTOK = BS+"Device"+BS+"SUBSYS"
LOCAL52_NEIGH = ((0x37600,"Mappings"),(0x37fb0,RPEN_TEXT))
SUBSCSS_NEIGH = ((0xb7410,"Interfaces"),(0xb7450,"SCSS"))
DHMS_NEIGH = ((0xb74e0,DDQSM_TEXT),(0xb7510,"FreeReservedMemory"))
SUB_OFFS = [0xb6cc0,0xb7428,0xb7560,0xb7696]
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x52, 12, 2.0, 45.0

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
    # Task1 Mappings recheck
    _i, _p, mc, _n = neigh(U, 0x37600)
    assert (mc[0],mc[1],mc[2]) == (0x37600,0x37610,"Mappings") and len(mc[2]) == 8, "Mappings == lane51 (drift headline)"
    print(f"TASK1 Mappings @{hex(mc[0])} len{len(mc[2])} MATCH")
    # Task2 local row
    li, lp, lc, ln = neigh(U, 0x37618)
    assert (lc[0],lc[1],lc[2]) == (0x37618,0x37622,"local") and len(lc[2]) == 5, "local row text/len5 exact (drift headline)"
    assert (lp, ln) == LOCAL52_NEIGH, "local prev/next exact (U-run order)"
    assert lp == (0x37600,"Mappings"), "local prev==Mappings@0x37600 yes exact"
    assert len(ln[1]) <= 60, "local next <=60c"
    gap_l = ln[0] - 0x37618
    assert gap_l == 0x998 == 2456, "gap local-next 0x998(2456B) exact"
    print(f"TASK2 local {lc[2]!r} len5 prev@{hex(lp[0])} {lp[1]!r} prev==Mappings={'yes' if lp==(0x37600,'Mappings') else 'no'} "
          f"next@{hex(ln[0])} {ln[1][:60]!r} gap={hex(gap_l)}({gap_l}B)")
    # Task3 SUBSYS_SCSS row
    si, sp, sc, sn = neigh(U, 0xb7428)
    assert (sc[0],sc[1],sc[2]) == (0xb7428,0xb744e,SUB_SCSS_TEXT) and len(sc[2]) == 19, "SUBSYS_SCSS row @0xb7428 text/len19 exact"
    assert (sp, sn) == SUBSCSS_NEIGH, "SUBSYS_SCSS prev/next exact"
    assert sn == (0xb7450,"SCSS"), "SUBSYS_SCSS next==SCSS@0xb7450 yes exact"
    assert len(sp[1]) <= 60, "SUBSYS_SCSS prev <=60c"
    gap_s = 0xb7450 - 0xb7428
    assert gap_s == 0x28 == 40, "gap SCSS-SUBSYS 0x28(40B) exact"
    print(f"TASK3 SUBSYS_SCSS @{hex(sc[0])} len19 {sc[2]!r} prev@{hex(sp[0])} {sp[1][:60]!r} "
          f"next@{hex(sn[0])} {sn[1]!r} next==SCSS={'yes' if sn==(0xb7450,'SCSS') else 'no'} gap={hex(gap_s)}({gap_s}B)")
    # Task4 DHMS row
    hi, hp, hc, hn = neigh(U, 0xb7500)
    assert (hc[0],hc[1],hc[2]) == (0xb7500,0xb7508,"DHMS") and len(hc[2]) == 4, "DHMS row text/len4 exact (drift headline)"
    assert (hp, hn) == DHMS_NEIGH, "DHMS prev/next exact"
    assert hp == (0xb74e0,DDQSM_TEXT), "DHMS prev==DDQSM@0xb74e0 yes exact"
    assert len(hn[1]) <= 60, "DHMS next <=60c"
    gap_h = hn[0] - 0xb7500
    assert gap_h == 0x10 == 16, "gap DHMS-next 0x10(16B) exact"
    print(f"TASK4 DHMS {hc[2]!r} len4 prev@{hex(hp[0])} {hp[1]!r} prev==DDQSM={'yes' if hp==(0xb74e0,DDQSM_TEXT) else 'no'} "
          f"next@{hex(hn[0])} {hn[1][:60]!r} gap={hex(gap_h)}({gap_h}B)")
    # Task5 SUBSYS census
    sub = [(s,t) for s,e,t in U if SUBTOK in t]
    assert [s for s,_t in sub] == SUB_OFFS and len(sub) == 4, "SUBSYS-containing x4 offsets exact plainly actual"
    print(f"TASK5 SUBSYS-CS x{len(sub)} offsets={[hex(s) for s,_ in sub]}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-51)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("local", d[0x375f0:0x37650]), ("dhms", d[0xb7440:0xb7530])]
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
    print(f"FUZZ-DONE seed=0x52 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane52)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; Mappings no drift; local next=RPEN gap2456; SUBSCSS@b7428 gap40 next=SCSS yes; "
              f"DHMS next=FreeReserved gap16; SUBSYSx4; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
