#!/usr/bin/env python3
"""WIFILANE144 harness: nDeviceSUBSYS_CDSP row FULL + SubC-last + NextOfCDSP + census (stdlib only).

Basis quoted: scripts/test-wifilane143.py imported (lane143) for FILES, BS, NCDSP_TEXT, uruns (maximal UTF16>=4 runs),
mut_region (fuzz9 kinds), classifier_sanity. Method stated: neighbors = adjacent uruns file-order
(whole-file U-run order); idx0 no prev, last idx no next. Gaps = start-offset arithmetic (startdiff basis).
Note: NextOfCDSP@0xb76c0 (CDSP) is next row of Task2 (recheck same row). No audit doc. Binaries read-only.

Task6 fuzz: Random(0xCC), 12 cases cycling slices [0xb75a0,0xb75c0), [0xbdfe4,0xbee60),
[0xb7696,0xb76c0) of base, mut_region kinds i%7, scratch tmp/phase-wifilane144/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane144"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane143 = _load("test_wifilane143", "test-wifilane143.py")
lane10 = lane143.lane10
uruns, mut_region, classifier_sanity = lane143.uruns, lane143.mut_region, lane143.classifier_sanity
FILES, BS, NCDSP_TEXT = lane143.FILES, lane143.BS, lane143.NCDSP_TEXT
DEVCDSP_TEXT = BS+"Device"+BS+"SUBSYS_CDSP"
QCCDSP_TEXT = BS+"SystemRoot"+BS+"system32"+BS+"qccdsp.mbn"
VERDICT = "WIFILANE144-CDSP1-SUBCLAST144-FUZZ12-0VIOL"
CDSP144_NEIGH = ((0xb75a0,"SpssRestartEnabled"),(0xb76c0,"CDSP"))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xCC, 12, 2.0, 45.0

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
    # Task1 SpssRestartEnabled recheck
    _i, _p, rc, _n = neigh(U, 0xb75a0)
    assert (rc[0],rc[1],rc[2]) == (0xb75a0,0xb75c4,"SpssRestartEnabled") and len(rc[2]) == 18, "SpssRestartEnabled == lane143 (drift headline)"
    print(f"TASK1 SpssRestartEnabled @{hex(rc[0])} len{len(rc[2])} MATCH")
    # Task2 CDSP row FULL (leading 'n' verbatim from bytes)
    ci, cp, cc, cn = neigh(U, 0xb7696)
    assert (cc[0],cc[1],cc[2]) == (0xb7696,0xb76be,NCDSP_TEXT) and len(cc[2]) == 20, "CDSP row text/len20 exact leading-n verbatim (drift headline)"
    assert cc[2][0] == "n", "CDSP row leading char == 'n' verbatim"
    assert (cp, cn) == CDSP144_NEIGH, "CDSP prev/next exact (whole-file U-run order)"
    assert cp == (0xb75a0,"SpssRestartEnabled"), "CDSP prev==SpssRestartEnabled@0xb75a0 yes exact"
    assert len(cn[1]) <= 60, "CDSP next <=60c"
    gap_c = cn[0] - 0xb7696
    assert gap_c == 0x2a == 42, "gap CDSP-next 0x2a(42B) exact"
    print(f"TASK2 CDSP {cc[2]!r} len20 prev@{hex(cp[0])} {cp[1]!r} prev==SpssRestartEnabled={'yes' if cp==(0xb75a0,'SpssRestartEnabled') else 'no'} "
          f"next@{hex(cn[0])} {cn[1][:60]!r} gap={hex(gap_c)}({gap_c}B)")
    # Task3 SubC-last recheck (lane143 token actuals)
    si, sp, sc, sn = neigh(U, 0xbee60)
    assert si == len(U)-1 == 200 and len(U) == 201, "SubC-last idx200/201 numbers only (lane125-143 basis)"
    assert (sc[0],sc[1],sc[2]) == (0xbee60,0xbee68,"SubC") and len(sc[2]) == 4, "SubC-last row text/len4 exact (lane143 token)"
    assert sp == (0xbdfe4,"Qualcomm In"), "SubC-last prev==QualcommIn@0xbdfe4 yes exact"
    assert sn is None, "SubC-last next=None plainly actual (last U-run); gap n/a"
    print(f"TASK3 SubC-last {sc[2]!r} len4 prev@{hex(sp[0])} {sp[1]!r} prev==QualcommIn={'yes' if sp==(0xbdfe4,'Qualcomm In') else 'no'} "
          f"next=None (last idx{si}/201) gap=n/a MATCH")
    # Task4 Next-of-CDSP row (same row @0xb76c0, re-derived via CDSP neighbours)
    ni, np2, nc2, nn2 = neigh(U, 0xb76c0)
    assert np2 == (0xb7696,NCDSP_TEXT), "NextOfCDSP prev==CDSP@0xb7696 plainly actual (same row as Task2 next)"
    assert (nc2[0],nc2[1],nc2[2]) == (0xb76c0,0xb76c8,"CDSP") and len(nc2[2]) == 4, "NextOfCDSP row @0xb76c0 text/len4 exact"
    assert nn2 == (0xb76d8,QCCDSP_TEXT), "CDSP next==\\SystemRoot\\system32\\qccdsp.mbn (basis)"
    assert len(nc2[2]) <= 60, "NextOfCDSP text <=60c"
    gap_n = 0xb76c0 - 0xb7696
    assert gap_n == 0x2a == 42, "gap NextOfCDSP-CDSProw 0x2a(42B) exact"
    print(f"TASK4 NextOfCDSP @{hex(nc2[0])} len4 {nc2[2]!r} prev@{hex(np2[0])} {np2[1]!r} prev==CDSProw={'yes' if np2==(0xb7696,NCDSP_TEXT) else 'no'} gap={hex(gap_n)}({gap_n}B)")
    # Task5 \Device\SUBSYS_CDSP census (containing CS)
    dd = [(s,t) for s,e,t in U if DEVCDSP_TEXT in t]
    assert dd == [(0xb7696,NCDSP_TEXT)] and len(dd) == 1, "DeviceSUBSYS_CDSP-containing x1 exact plainly actual (run text leading-n)"
    assert (0xb7696,NCDSP_TEXT) in dd, "@0xb7696 membership yes"
    print(f"TASK5 DeviceSUBSYS_CDSP-CS x{len(dd)} @b7696-membership={'yes' if (0xb7696,NCDSP_TEXT) in dd else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-143)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("spssrst144", d[0xb75a0:0xb75c0]), ("subcl144", d[0xbdfe4:0xbee60]), ("cdsp144", d[0xb7696:0xb76c0])]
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
    print(f"FUZZ-DONE seed=0xCC cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane144)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; SpssRestartEnabled no drift; CDSProw next=CDSP gap42; SubClast next=None gap=n/a; "
              f"NextOfCDSP@b76c0 CDSP gap42 prev=CDSProw yes (same row); DeviceSUBSYS_CDSPx1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
