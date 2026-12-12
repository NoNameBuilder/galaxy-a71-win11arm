#!/usr/bin/env python3
"""WIFILANE83 harness: SUBSYSADSP row + EventData row + AMSSStatsDev row + census (stdlib only).

Basis quoted: scripts/test-wifilane82.py imported (lane82) for FILES, DEVADSP_TEXT/DOSAMSS_TEXT, uruns
(maximal UTF16>=4 runs), mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated:
neighbors = adjacent uruns file-order (whole-file U-run order); idx0 no prev. Gaps = start-offset
arithmetic (startdiff basis). No audit doc. Binaries read-only.

Task6 fuzz: Random(0x83), 12 cases cycling slices [0xb6ca0,0xb6cd0), [0xb98d0,0xb9900),
[0xb6fc0,0xb6fe8) of base, mut_region kinds i%7, scratch tmp/phase-wifilane83/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane83"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane82 = _load("test_wifilane82", "test-wifilane82.py")
lane10 = lane82.lane10
uruns, mut_region, classifier_sanity = lane82.uruns, lane82.mut_region, lane82.classifier_sanity
FILES, BS, DEVADSP_TEXT, DOSAMSS_TEXT = lane82.FILES, lane82.BS, lane82.DEVADSP_TEXT, lane82.DOSAMSS_TEXT
VERDICT = "WIFILANE83-SUBSYSADSP1-EVENTDATA-FUZZ12-0VIOL"
DEVAMSS_TEXT = BS + "Device" + BS + "AMSSStats"
SUBADSP_NEIGH = ((0xb6c30,"MANU"),(0xb6d30,"AdspImagePath"))
EVDATA_NEIGH = ((0xb989c,"System"),(0xb990f,"Data"))
DEVAMSS_NEIGH = ((0xb6fa0,"LPMEnabled"),(0xb6fe8,DOSAMSS_TEXT))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x83, 12, 2.0, 45.0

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
    # Task1 MANU recheck
    _i, _p, mc, _n = neigh(U, 0xb6c30)
    assert (mc[0],mc[1],mc[2]) == (0xb6c30,0xb6c38,"MANU") and len(mc[2]) == 4, "MANU == lane82 (drift headline)"
    print(f"TASK1 MANU @{hex(mc[0])} len{len(mc[2])} MATCH")
    # Task2 SUBSYS_ADSP row
    si, sp, sc, sn = neigh(U, 0xb6cc0)
    assert (sc[0],sc[1],sc[2]) == (0xb6cc0,0xb6ce6,DEVADSP_TEXT) and len(sc[2]) == 19, "SUBSYSADSP row text/len19 exact (drift headline)"
    assert (sp, sn) == SUBADSP_NEIGH, "SUBSYSADSP prev/next exact (whole-file U-run order)"
    assert sp == (0xb6c30,"MANU"), "SUBSYSADSP prev==MANU@0xb6c30 yes exact"
    assert len(sn[1]) <= 60, "SUBSYSADSP next <=60c"
    gap_s = sn[0] - 0xb6cc0
    assert gap_s == 0x70 == 112, "gap SUBSYSADSP-next 0x70(112B) exact"
    print(f"TASK2 SUBSYSADSP {sc[2]!r} len19 prev@{hex(sp[0])} {sp[1]!r} prev==MANU={'yes' if sp==(0xb6c30,'MANU') else 'no'} "
          f"next@{hex(sn[0])} {sn[1][:60]!r} gap={hex(gap_s)}({gap_s}B)")
    # Task3 EventData row
    ei, ep, ec, en = neigh(U, 0xb98ef)
    assert (ec[0],ec[1],ec[2]) == (0xb98ef,0xb9901,"EventData") and len(ec[2]) == 9, "EventData row text/len9 exact (drift headline)"
    assert (ep, en) == EVDATA_NEIGH, "EventData prev/next exact"
    assert ep == (0xb989c,"System"), "EventData prev==System2@0xb989c yes exact"
    assert len(en[1]) <= 60, "EventData next <=60c"
    gap_e = en[0] - 0xb98ef
    assert gap_e == 0x20 == 32, "gap EventData-next 0x20(32B) exact"
    print(f"TASK3 EventData {ec[2]!r} len9 prev@{hex(ep[0])} {ep[1]!r} prev==System2={'yes' if ep==(0xb989c,'System') else 'no'} "
          f"next@{hex(en[0])} {en[1][:60]!r} gap={hex(gap_e)}({gap_e}B)")
    # Task4 AMSSStatsDev row
    ai, ap, ac, an = neigh(U, 0xb6fc0)
    assert (ac[0],ac[1],ac[2]) == (0xb6fc0,0xb6fe2,DEVAMSS_TEXT) and len(ac[2]) == 17, "AMSSStatsDev row @0xb6fc0 text/len17 exact"
    assert (ap, an) == DEVAMSS_NEIGH, "AMSSStatsDev prev/next exact"
    assert an == (0xb6fe8,DOSAMSS_TEXT), "AMSSStatsDev next==DosDevicesAMSSStats@0xb6fe8 yes exact"
    assert len(ap[1]) <= 60, "AMSSStatsDev prev <=60c"
    gap_a = 0xb6fe8 - 0xb6fc0
    assert gap_a == 0x28 == 40, "gap DosDevAMSSStats-DevAMSSStats 0x28(40B) exact"
    print(f"TASK4 DevAMSSStats @{hex(ac[0])} len17 {ac[2]!r} prev@{hex(ap[0])} {ap[1][:60]!r} "
          f"next@{hex(an[0])} {an[1][:60]!r} next==DosDev={'yes' if an==(0xb6fe8,DOSAMSS_TEXT) else 'no'} gap={hex(gap_a)}({gap_a}B)")
    # Task5 SUBSYS_ADSP census
    sa = [(s,t) for s,e,t in U if "SUBSYS_ADSP" in t]
    assert sa == [(0xb6cc0,DEVADSP_TEXT)] and len(sa) == 1, "SUBSYSADSP-containing x1 exact plainly actual"
    assert (0xb6cc0,DEVADSP_TEXT) in sa, "@0xb6cc0 membership yes"
    print(f"TASK5 SUBSYSADSP-CS x{len(sa)} @b6cc0-membership={'yes' if (0xb6cc0,DEVADSP_TEXT) in sa else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-82)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("subsysadsp", d[0xb6ca0:0xb6cd0]), ("eventdata", d[0xb98d0:0xb9900]), ("devamssstats", d[0xb6fc0:0xb6fe8])]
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
    print(f"FUZZ-DONE seed=0x83 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane83)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; MANU no drift; SUBSYSADSP next=AdspImagePath gap112; EventData next=Data gap32; "
              f"DevAMSSStats@b6fc0 gap40 next=DosDevAMSSStats yes; SUBSYSADSPx1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
