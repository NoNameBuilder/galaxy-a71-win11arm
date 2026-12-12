#!/usr/bin/env python3
"""WIFILANE54 harness: Harddisk row + RPEC row + PIL row + Harddisk census (stdlib only).

Basis quoted: scripts/test-wifilane53.py imported (lane53) for FILES, RPEN_TEXT/HD0_TEXT, uruns
(maximal UTF16>=4 runs), mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated:
neighbors = adjacent uruns file-order (U-run order); idx0 no prev. No audit doc. Binaries read-only.

Task6 fuzz: Random(0x54), 12 cases cycling slices [0x37fa0,0x37fc0), [0x38260,0x382a0),
[0xb73f0,0xb7560) of base, mut_region kinds i%7, scratch tmp/phase-wifilane54/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane54"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane53 = _load("test_wifilane53", "test-wifilane53.py")
lane10 = lane53.lane10
uruns, mut_region, classifier_sanity = lane53.uruns, lane53.mut_region, lane53.classifier_sanity
FILES, BS, RPEN_TEXT, HD0_TEXT, PIL_TEXT = lane53.FILES, lane53.BS, lane53.RPEN_TEXT, lane53.HD0_TEXT, lane53.PIL_TEXT
VERDICT = "WIFILANE54-HARDDISK2-RPEC-FUZZ12-0VIOL"
HD_NEIGH = ((0x37fb0,RPEN_TEXT),(0x382b0,"INVALID PATH"))
RPEC_NEIGH = ((0xb7378,"ca742bc3f7d8f262d70fb51c5bd97a035d724834c895d700dfbd97eaa952139f"),(0xb7410,"Interfaces"))
PIL_NEIGH = ((0xb7510,"FreeReservedMemory"),(0xb7550,"QSMG"))
HD_OFFS = [0x38270,0x382d0]
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x54, 12, 2.0, 45.0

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
    # Task1 RPEN recheck
    _i, _p, rc, _n = neigh(U, 0x37fb0)
    assert (rc[0],rc[1],rc[2]) == (0x37fb0,0x37fc8,RPEN_TEXT) and len(rc[2]) == 12, "RPEN == lane53 (drift headline)"
    print(f"TASK1 RPEN @{hex(rc[0])} len{len(rc[2])} MATCH")
    # Task2 Harddisk row
    hi, hp, hc, hn = neigh(U, 0x38270)
    assert (hc[0],hc[1],hc[2]) == (0x38270,0x382aa,HD0_TEXT) and len(hc[2]) == 29, "Harddisk row text/len29 exact (drift headline, %u preserved)"
    assert (hp, hn) == HD_NEIGH, "Harddisk prev/next exact (U-run order)"
    assert hp == (0x37fb0,RPEN_TEXT), "Harddisk prev==RPEN@0x37fb0 yes exact"
    assert len(hn[1]) <= 60, "Harddisk next <=60c"
    gap_h = hn[0] - 0x38270
    assert gap_h == 0x40 == 64, "gap Harddisk-next 0x40(64B) exact"
    print(f"TASK2 Harddisk {hc[2]!r} len29 prev@{hex(hp[0])} {hp[1]!r} prev==RPEN={'yes' if hp==(0x37fb0,RPEN_TEXT) else 'no'} "
          f"next@{hex(hn[0])} {hn[1][:60]!r} gap={hex(gap_h)}({gap_h}B)")
    # Task3 RPEC row
    ri, rp, rc2, rn = neigh(U, 0xb7400)
    assert (rc2[0],rc2[1],rc2[2]) == (0xb7400,0xb7408,"RPEC") and len(rc2[2]) == 4, "RPEC row @0xb7400 text/len4 exact"
    assert (rp, rn) == RPEC_NEIGH, "RPEC prev/next exact"
    assert rn == (0xb7410,"Interfaces"), "RPEC next==Interfaces@0xb7410 yes exact"
    assert rp[1][:60], "RPEC prev head logged <=60c (full prev len64, display truncated)"
    gap_r = 0xb7410 - 0xb7400
    assert gap_r == 0x10 == 16, "gap Interfaces-RPEC 0x10(16B) exact"
    print(f"TASK3 RPEC @{hex(rc2[0])} len4 {rc2[2]!r} prev@{hex(rp[0])} {rp[1][:60]!r} "
          f"next@{hex(rn[0])} {rn[1]!r} next==Interfaces={'yes' if rn==(0xb7410,'Interfaces') else 'no'} gap={hex(gap_r)}({gap_r}B)")
    # Task4 PIL row
    pi, pp, pc, pn = neigh(U, 0xb7538)
    assert (pc[0],pc[1],pc[2]) == (0xb7538,0xb754e,PIL_TEXT) and len(pc[2]) == 11, "PIL row text/len11 exact (drift headline)"
    assert (pp, pn) == PIL_NEIGH, "PIL prev/next exact"
    assert pp == (0xb7510,"FreeReservedMemory"), "PIL prev==FreeReserved@0xb7510 yes exact"
    assert len(pn[1]) <= 60, "PIL next <=60c"
    gap_p = pn[0] - 0xb7538
    assert gap_p == 0x18 == 24, "gap PIL-next 0x18(24B) exact"
    print(f"TASK4 PIL {pc[2]!r} len11 prev@{hex(pp[0])} {pp[1]!r} prev==FreeRes={'yes' if pp==(0xb7510,'FreeReservedMemory') else 'no'} "
          f"next@{hex(pn[0])} {pn[1][:60]!r} gap={hex(gap_p)}({gap_p}B)")
    # Task5 Harddisk census
    hd = [(s,t) for s,e,t in U if "Harddisk" in t]
    assert [s for s,_t in hd] == HD_OFFS and len(hd) == 2, "Harddisk-containing x2 offsets exact plainly actual"
    print(f"TASK5 Harddisk-CS x{len(hd)} offsets={[hex(s) for s,_ in hd]}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-53)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("rpen", d[0x37fa0:0x37fc0]), ("harddisk", d[0x38260:0x382a0]), ("pil", d[0xb73f0:0xb7560])]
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
    print(f"FUZZ-DONE seed=0x54 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane54)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; RPEN no drift; Harddisk next=INVALIDPATH gap64; RPEC@b7400 gap16 next=Interfaces yes; "
              f"PIL next=QSMG gap24; Harddiskx2; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
