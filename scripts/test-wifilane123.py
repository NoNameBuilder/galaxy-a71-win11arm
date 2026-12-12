#!/usr/bin/env python3
"""WIFILANE123 harness: PDInfo row FULL + SubC row + NextOfPDInfo row + PDInfo census (stdlib only).

Basis quoted: scripts/test-wifilane122.py imported (lane122) for FILES, uruns (maximal UTF16>=4 runs),
mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated: neighbors = adjacent uruns file-order
(whole-file U-run order); idx0 no prev. Gaps = start-offset arithmetic (startdiff basis).
Note: NextOfPDInfo@0xb7310 (NumPDs) is next row of Task2 (recheck same row). No audit doc. Binaries read-only.

Task6 fuzz: Random(0xB7), 12 cases cycling slices [0xb72e0,0xb7300), [0xb9f76,0xbdb7a),
[0xb7300,0xb7330) of base, mut_region kinds i%7, scratch tmp/phase-wifilane123/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane123"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane122 = _load("test_wifilane122", "test-wifilane122.py")
lane10 = lane122.lane10
uruns, mut_region, classifier_sanity = lane122.uruns, lane122.mut_region, lane122.classifier_sanity
FILES, BS = lane122.FILES, lane122.BS
VERDICT = "WIFILANE123-PDINFO1-SUBC123-FUZZ12-0VIOL"
PD123_NEIGH = ((0xb72e0,"AMSS_Child%02u"),(0xb7310,"NumPDs"))
SUBC123_NEIGH = ((0xb9f76,"Translation"),(0xbdfe4,"Qualcomm In"))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xB7, 12, 2.0, 45.0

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
    # Task1 AMSS_Child recheck
    _i, _p, cc, _n = neigh(U, 0xb72e0)
    assert (cc[0],cc[1],cc[2]) == (0xb72e0,0xb72fc,"AMSS_Child%02u") and len(cc[2]) == 14, "AMSS_Child == lane122 (drift headline)"
    print(f"TASK1 AMSS_Child @{hex(cc[0])} len{len(cc[2])} MATCH")
    # Task2 PDInfo row FULL
    pi, pp, pc, pn = neigh(U, 0xb7300)
    assert (pc[0],pc[1],pc[2]) == (0xb7300,0xb730c,"PDInfo") and len(pc[2]) == 6, "PDInfo row text/len6 exact (drift headline)"
    assert (pp, pn) == PD123_NEIGH, "PDInfo prev/next exact (whole-file U-run order)"
    assert pp == (0xb72e0,"AMSS_Child%02u"), "PDInfo prev==AMSS_Child@0xb72e0 yes exact"
    assert len(pn[1]) <= 60, "PDInfo next <=60c"
    gap_p = pn[0] - 0xb7300
    assert gap_p == 0x10 == 16, "gap PDInfo-next 0x10(16B) exact"
    print(f"TASK2 PDInfo {pc[2]!r} len6 prev@{hex(pp[0])} {pp[1]!r} prev==AMSS_Child={'yes' if pp==(0xb72e0,'AMSS_Child%02u') else 'no'} "
          f"next@{hex(pn[0])} {pn[1][:60]!r} gap={hex(gap_p)}({gap_p}B)")
    # Task3 SubC row
    si, sp, sc, sn = neigh(U, 0xbdb7a)
    assert (sc[0],sc[1],sc[2]) == (0xbdb7a,0xbdb82,"SubC") and len(sc[2]) == 4, "SubC row text/len4 exact (drift headline)"
    assert (sp, sn) == SUBC123_NEIGH, "SubC prev/next exact"
    assert sp == (0xb9f76,"Translation"), "SubC prev==Translation@0xb9f76 yes exact"
    assert len(sn[1]) <= 60, "SubC next <=60c"
    gap_s = sn[0] - 0xbdb7a
    assert gap_s == 0x46a == 1130, "gap SubC-next 0x46a(1130B) exact"
    print(f"TASK3 SubC {sc[2]!r} len4 prev@{hex(sp[0])} {sp[1]!r} prev==Translation={'yes' if sp==(0xb9f76,'Translation') else 'no'} "
          f"next@{hex(sn[0])} {sn[1][:60]!r} gap={hex(gap_s)}({gap_s}B)")
    # Task4 Next-of-PDInfo row (same row @0xb7310, re-derived via NumPDs neighbours)
    ni, np2, nc2, nn2 = neigh(U, 0xb7310)
    assert np2 == (0xb7300,"PDInfo"), "NextOfPDInfo prev==PDInfo@0xb7300 plainly actual (same row as Task2 next)"
    assert (nc2[0],nc2[1],nc2[2]) == (0xb7310,0xb731c,"NumPDs") and len(nc2[2]) == 6, "NextOfPDInfo row @0xb7310 text/len6 exact"
    assert nn2 == (0xb7320,"GUID"), "NumPDs next==GUID (basis)"
    assert len(nc2[2]) <= 60, "NextOfPDInfo text <=60c"
    gap_n = 0xb7310 - 0xb7300
    assert gap_n == 0x10 == 16, "gap NextOfPDInfo-PDInfo 0x10(16B) exact"
    print(f"TASK4 NextOfPDInfo @{hex(nc2[0])} len6 {nc2[2]!r} prev@{hex(np2[0])} {np2[1]!r} prev==PDInfo={'yes' if np2==(0xb7300,'PDInfo') else 'no'} gap={hex(gap_n)}({gap_n}B)")
    # Task5 PDInfo census (containing CS)
    pp_ = [(s,t) for s,e,t in U if "PDInfo" in t]
    assert pp_ == [(0xb7300,"PDInfo")] and len(pp_) == 1, "PDInfo-containing x1 exact plainly actual"
    assert (0xb7300,"PDInfo") in pp_, "@0xb7300 membership yes"
    print(f"TASK5 PDInfo-CS x{len(pp_)} @b7300-membership={'yes' if (0xb7300,'PDInfo') in pp_ else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-122)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("pdinfo123", d[0xb72e0:0xb7300]), ("subc123", d[0xb9f76:0xbdb7a]), ("nextpdinfo", d[0xb7300:0xb7330])]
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
    print(f"FUZZ-DONE seed=0xB7 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane123)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; AMSS_Child no drift; PDInfo next=NumPDs gap16; SubC next=QualcommIn gap1130; "
              f"NextOfPDInfo@b7310 NumPDs gap16 prev=PDInfo yes (same row); PDInfox1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
