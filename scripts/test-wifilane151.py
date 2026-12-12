#!/usr/bin/env python3
"""WIFILANE151 harness: WmiQueryTraceInformation row FULL + SubC-last + NextOfWmiQuery + census (stdlib only).

Basis quoted: scripts/test-wifilane150.py imported (lane150) for FILES, BS, uruns (maximal UTF16>=4 runs),
mut_region (fuzz9 kinds), classifier_sanity. Method stated: neighbors = adjacent uruns file-order
(whole-file U-run order); idx0 no prev, last idx no next. Gaps = start-offset arithmetic (startdiff basis).
Note: NextOfWmiQuery@0xb7800 (EtwRegisterClassicProvider) is next row of Task2 (recheck same row). No audit doc. Binaries read-only.

Task6 fuzz: Random(0xD3), 12 cases cycling slices [0xb77a8,0xb77c8), [0xbdfe4,0xbee60),
[0xb77c8,0xb77f8) of base, mut_region kinds i%7, scratch tmp/phase-wifilane151/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane151"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane150 = _load("test_wifilane150", "test-wifilane150.py")
lane10 = lane150.lane10
uruns, mut_region, classifier_sanity = lane150.uruns, lane150.mut_region, lane150.classifier_sanity
FILES, BS = lane150.FILES, lane150.BS
VERDICT = "WIFILANE151-WMIQUERY151-SUBCLAST151-FUZZ12-0VIOL"
WQ151_NEIGH = ((0xb77a8,"WmiTraceMessage"),(0xb7800,"EtwRegisterClassicProvider"))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xD3, 12, 2.0, 45.0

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
    # Task1 WmiTraceMessage recheck
    _i, _p, wc, _n = neigh(U, 0xb77a8)
    assert (wc[0],wc[1],wc[2]) == (0xb77a8,0xb77c6,"WmiTraceMessage") and len(wc[2]) == 15, "WmiTraceMessage == lane150 (drift headline)"
    print(f"TASK1 WmiTraceMessage @{hex(wc[0])} len{len(wc[2])} MATCH")
    # Task2 WmiQueryTraceInformation row FULL
    qi, qp, qc, qn = neigh(U, 0xb77c8)
    assert (qc[0],qc[1],qc[2]) == (0xb77c8,0xb77f8,"WmiQueryTraceInformation") and len(qc[2]) == 24, "WmiQueryTraceInformation row text/len24 exact (drift headline)"
    assert (qp, qn) == WQ151_NEIGH, "WmiQueryTraceInformation prev/next exact (whole-file U-run order)"
    assert qp == (0xb77a8,"WmiTraceMessage"), "WmiQueryTraceInformation prev==WmiTraceMessage@0xb77a8 yes exact"
    assert len(qn[1]) <= 60, "WmiQueryTraceInformation next <=60c"
    gap_q = qn[0] - 0xb77c8
    assert gap_q == 0x38 == 56, "gap WmiQueryTraceInformation-next 0x38(56B) exact"
    print(f"TASK2 WmiQueryTraceInformation {qc[2]!r} len24 prev@{hex(qp[0])} {qp[1]!r} prev==WmiTraceMessage={'yes' if qp==(0xb77a8,'WmiTraceMessage') else 'no'} "
          f"next@{hex(qn[0])} {qn[1][:60]!r} gap={hex(gap_q)}({gap_q}B)")
    # Task3 SubC-last recheck (lane150 token actuals)
    si, sp, sc, sn = neigh(U, 0xbee60)
    assert si == len(U)-1 == 200 and len(U) == 201, "SubC-last idx200/201 numbers only (lane125-150 basis)"
    assert (sc[0],sc[1],sc[2]) == (0xbee60,0xbee68,"SubC") and len(sc[2]) == 4, "SubC-last row text/len4 exact (lane150 token)"
    assert sp == (0xbdfe4,"Qualcomm In"), "SubC-last prev==QualcommIn@0xbdfe4 yes exact"
    assert sn is None, "SubC-last next=None plainly actual (last U-run); gap n/a"
    print(f"TASK3 SubC-last {sc[2]!r} len4 prev@{hex(sp[0])} {sp[1]!r} prev==QualcommIn={'yes' if sp==(0xbdfe4,'Qualcomm In') else 'no'} "
          f"next=None (last idx{si}/201) gap=n/a MATCH")
    # Task4 Next-of-WmiQueryTraceInformation row (same row @0xb7800, re-derived via EtwRegisterClassicProvider neighbours)
    ei, ep2, ec2, en2 = neigh(U, 0xb7800)
    assert ep2 == (0xb77c8,"WmiQueryTraceInformation"), "NextOfWmiQuery prev==WmiQueryTraceInformation@0xb77c8 plainly actual (same row as Task2 next)"
    assert (ec2[0],ec2[1],ec2[2]) == (0xb7800,0xb7834,"EtwRegisterClassicProvider") and len(ec2[2]) == 26, "NextOfWmiQuery row @0xb7800 text/len26 exact"
    assert en2 == (0xb7838,"EtwUnregister"), "EtwRegisterClassicProvider next==EtwUnregister (basis)"
    assert len(ec2[2]) <= 60, "NextOfWmiQuery text <=60c"
    gap_e = 0xb7800 - 0xb77c8
    assert gap_e == 0x38 == 56, "gap NextOfWmiQuery-WmiQueryTraceInformation 0x38(56B) exact"
    print(f"TASK4 NextOfWmiQuery @{hex(ec2[0])} len26 {ec2[2]!r} prev@{hex(ep2[0])} {ep2[1]!r} prev==WmiQuery={'yes' if ep2==(0xb77c8,'WmiQueryTraceInformation') else 'no'} gap={hex(gap_e)}({gap_e}B)")
    # Task5 WmiQueryTraceInformation census (containing CS)
    qq = [(s,t) for s,e,t in U if "WmiQueryTraceInformation" in t]
    assert qq == [(0xb77c8,"WmiQueryTraceInformation")] and len(qq) == 1, "WmiQueryTraceInformation-containing x1 exact plainly actual"
    assert (0xb77c8,"WmiQueryTraceInformation") in qq, "@0xb77c8 membership yes"
    print(f"TASK5 WmiQuery-CS x{len(qq)} @b77c8-membership={'yes' if (0xb77c8,'WmiQueryTraceInformation') in qq else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-150)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("wmiquery151", d[0xb77a8:0xb77c8]), ("subcl151", d[0xbdfe4:0xbee60]), ("nextwmiquery", d[0xb77c8:0xb77f8])]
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
    print(f"FUZZ-DONE seed=0xD3 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane151)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; WmiTraceMessage no drift; WmiQueryTraceInformation next=EtwRegisterClassicProvider gap56; SubClast next=None gap=n/a; "
              f"NextOfWmiQuery@b7800 EtwRegisterClassicProvider gap56 prev=WmiQuery yes (same row); WmiQueryx1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
