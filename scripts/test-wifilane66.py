#!/usr/bin/env python3
"""WIFILANE66 harness: DIAG row + WmiQueryTraceInformation row + \\VEN_ row + DIAG census (stdlib only).

Basis quoted: scripts/test-wifilane65.py imported (lane65) for FILES, uruns (maximal UTF16>=4
runs), mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated: neighbors = adjacent
uruns file-order (U-run order); idx0 no prev. No audit doc. Binaries read-only.

Task6 fuzz: Random(0x66), 12 cases cycling slices [0x46a90,0x46ab0), [0xb77b0,0xb77f0),
[0xb7270,0xb7290) of base, mut_region kinds i%7, scratch tmp/phase-wifilane66/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane66"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane65 = _load("test_wifilane65", "test-wifilane65.py")
lane10 = lane65.lane10
uruns, mut_region, classifier_sanity = lane65.uruns, lane65.mut_region, lane65.classifier_sanity
FILES, BS = lane65.FILES, lane65.BS
VERDICT = "WIFILANE66-DIAG1-WMIQUERY-FUZZ12-0VIOL"
QCOM_TEXT = "Qualcomm(R) Aqstic(TM)"
DIAG_NEIGH = ((0x46988,"AMSS_MPTM"),(0x46c30,QCOM_TEXT))
WMIQ_NEIGH = ((0xb77a8,"WmiTraceMessage"),(0xb7800,"EtwRegisterClassicProvider"))
VEN_TEXT = BS+"VEN_"
VEN_NEIGH = ((0xb7268,"Desktop"),(0xb7290,"&DEV_"))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x66, 12, 2.0, 45.0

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
    # Task1 AMSS_MPTM recheck
    _i, _p, mc, _n = neigh(U, 0x46988)
    assert (mc[0],mc[1],mc[2]) == (0x46988,0x4699a,"AMSS_MPTM") and len(mc[2]) == 9, "AMSS_MPTM == lane65 (drift headline)"
    print(f"TASK1 AMSS_MPTM @{hex(mc[0])} len{len(mc[2])} MATCH")
    # Task2 DIAG row
    di, dp, dc, dn = neigh(U, 0x46aa0)
    assert (dc[0],dc[1],dc[2]) == (0x46aa0,0x46aa8,"DIAG") and len(dc[2]) == 4, "DIAG row text/len4 exact (drift headline)"
    assert (dp, dn) == DIAG_NEIGH, "DIAG prev/next exact (U-run order)"
    assert dp == (0x46988,"AMSS_MPTM"), "DIAG prev==AMSS_MPTM@0x46988 yes exact"
    assert len(dn[1]) <= 60, "DIAG next <=60c"
    gap_d = dn[0] - 0x46aa0
    assert gap_d == 0x190 == 400, "gap DIAG-next 0x190(400B) exact"
    print(f"TASK2 DIAG {dc[2]!r} len4 prev@{hex(dp[0])} {dp[1]!r} prev==AMSSMPTM={'yes' if dp==(0x46988,'AMSS_MPTM') else 'no'} "
          f"next@{hex(dn[0])} {dn[1][:60]!r} gap={hex(gap_d)}({gap_d}B)")
    # Task3 WmiQueryTraceInformation row
    wi, wp, wc, wn = neigh(U, 0xb77c8)
    assert (wc[0],wc[1],wc[2]) == (0xb77c8,0xb77f8,"WmiQueryTraceInformation") and len(wc[2]) == 24, "WmiQuery row text/len24 exact (drift headline)"
    assert (wp, wn) == WMIQ_NEIGH, "WmiQuery prev/next exact"
    assert wp == (0xb77a8,"WmiTraceMessage"), "WmiQuery prev==WmiTrace@0xb77a8 yes exact"
    assert len(wn[1]) <= 60, "WmiQuery next <=60c"
    gap_w = wn[0] - 0xb77c8
    assert gap_w == 0x38 == 56, "gap WmiQuery-next 0x38(56B) exact"
    print(f"TASK3 WmiQuery {wc[2]!r} len24 prev@{hex(wp[0])} {wp[1]!r} prev==WmiTrace={'yes' if wp==(0xb77a8,'WmiTraceMessage') else 'no'} "
          f"next@{hex(wn[0])} {wn[1][:60]!r} gap={hex(gap_w)}({gap_w}B)")
    # Task4 \VEN_ row
    vi, vp, vc, vn = neigh(U, 0xb7280)
    assert (vc[0],vc[1],vc[2]) == (0xb7280,0xb728a,VEN_TEXT) and len(vc[2]) == 5, "VEN_ row @0xb7280 text/len5 exact"
    assert (vp, vn) == VEN_NEIGH, "VEN_ prev/next exact"
    assert vn == (0xb7290,"&DEV_"), "VEN_ next==&DEV_@0xb7290 yes exact"
    assert len(vp[1]) <= 60, "VEN_ prev <=60c"
    gap_v = 0xb7290 - 0xb7280
    assert gap_v == 0x10 == 16, "gap DEV-VEN 0x10(16B) exact"
    print(f"TASK4 VENprev @{hex(vc[0])} len5 {vc[2]!r} prev@{hex(vp[0])} {vp[1][:60]!r} "
          f"next@{hex(vn[0])} {vn[1]!r} next==DEV={'yes' if vn==(0xb7290,'&DEV_') else 'no'} gap={hex(gap_v)}({gap_v}B)")
    # Task5 DIAG exact census
    dg = [(s,t) for s,e,t in U if t == "DIAG"]
    assert dg == [(0x46aa0,"DIAG")] and len(dg) == 1, "DIAG-exact x1 exact plainly actual"
    assert (0x46aa0,"DIAG") in dg, "@0x46aa0 membership yes"
    print(f"TASK5 DIAGexact x{len(dg)} offsets={[hex(s) for s,_ in dg]} @46aa0-membership={'yes' if (0x46aa0,'DIAG') in dg else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-65)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("diag", d[0x46a90:0x46ab0]), ("wmiq", d[0xb77b0:0xb77f0]), ("ven", d[0xb7270:0xb7290])]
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
    print(f"FUZZ-DONE seed=0x66 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane66)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; AMSSMPTM no drift; DIAG next=Qualcomm gap400; WmiQuery next=Etw gap56; "
              f"VENprev@b7280 gap16 next=DEV yes; DIAGx1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
