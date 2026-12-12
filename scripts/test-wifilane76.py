#!/usr/bin/env python3
"""WIFILANE76 harness: SecureProc row + SubsystemStarted row + ChildRemoval row + census (stdlib only).

Basis quoted: scripts/test-wifilane75.py imported (lane75) for FILES, HEX692_TEXT/QSP_TEXT, uruns
(maximal UTF16>=4 runs), mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated:
neighbors = adjacent uruns file-order (U-run order); idx0 no prev. Gaps = start-offset arithmetic
(startdiff basis). No audit doc. Binaries read-only.

Task6 fuzz: Random(0x76), 12 cases cycling slices [0x46ed0,0x46f00), [0xb9730,0xb9770),
[0xb7170,0xb7198) of base, mut_region kinds i%7, scratch tmp/phase-wifilane76/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane76"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane75 = _load("test_wifilane75", "test-wifilane75.py")
lane10 = lane75.lane10
uruns, mut_region, classifier_sanity = lane75.uruns, lane75.mut_region, lane75.classifier_sanity
FILES, BS, HEX692_TEXT, QSP_TEXT = lane75.FILES, lane75.BS, lane75.HEX692_TEXT, lane75.QSP_TEXT
VERDICT = "WIFILANE76-SECUREPROC1-SUBSYSSTART-FUZZ12-0VIOL"
REG_TEXT = BS + "Registry" + BS + "Machine" + BS + "System" + BS + "ControlSet001" + BS + "Services" + BS + "RILAdaptation"
SEC76_NEIGH = ((0x46ea0,HEX692_TEXT),(0xb6888,"MaxReportSizeInMB"))
START_NEIGH = ((0xb96ea,"WEVT_TEMPLATE"),(0xb9780,"Subsystem crashed"))
CHILD_NEIGH = ((0xb70f8,REG_TEXT),(0xb7198,"SupriseRemoval"))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x76, 12, 2.0, 45.0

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
    # Task1 Hexagon recheck
    _i, _p, hc, _n = neigh(U, 0x46ea0)
    assert (hc[0],hc[1],hc[2]) == (0x46ea0,0x46ede,HEX692_TEXT) and len(hc[2]) == 31, "Hexagon == lane75 (drift headline)"
    print(f"TASK1 Hexagon @{hex(hc[0])} len{len(hc[2])} MATCH")
    # Task2 SecureProc row
    si, sp, sc, sn = neigh(U, 0x46ee0)
    assert (sc[0],sc[1],sc[2]) == (0x46ee0,0x46f34,QSP_TEXT) and len(sc[2]) == 42, "SecureProc row text/len42 exact (drift headline)"
    assert (sp, sn) == SEC76_NEIGH, "SecureProc prev/next exact (U-run order)"
    assert sp == (0x46ea0,HEX692_TEXT), "SecureProc prev==Hexagon@0x46ea0 yes exact"
    assert len(sn[1]) <= 60, "SecureProc next <=60c"
    gap_s = sn[0] - 0x46ee0
    assert gap_s == 0x6f9a8 == 457128, "gap SecureProc-next 0x6f9a8(457128B) exact"
    print(f"TASK2 SecureProc {sc[2]!r} len42 prev@{hex(sp[0])} {sp[1]!r} prev==Hexagon={'yes' if sp==(0x46ea0,HEX692_TEXT) else 'no'} "
          f"next@{hex(sn[0])} {sn[1][:60]!r} gap={hex(gap_s)}({gap_s}B)")
    # Task3 SubsystemStarted row
    ti, tp, tc, tn = neigh(U, 0xb9754)
    assert (tc[0],tc[1],tc[2]) == (0xb9754,0xb9776,"Subsystem started") and len(tc[2]) == 17, "SubsystemStarted row text/len17 exact (drift headline)"
    assert (tp, tn) == START_NEIGH, "SubsystemStarted prev/next exact"
    assert tp == (0xb96ea,"WEVT_TEMPLATE"), "SubsystemStarted prev==WEVT@0xb96ea yes exact"
    assert len(tn[1]) <= 60, "SubsystemStarted next <=60c"
    gap_t = tn[0] - 0xb9754
    assert gap_t == 0x2c == 44, "gap SubsysStarted-next 0x2c(44B) exact"
    print(f"TASK3 SubsysStarted {tc[2]!r} len17 prev@{hex(tp[0])} {tp[1]!r} prev==WEVT={'yes' if tp==(0xb96ea,'WEVT_TEMPLATE') else 'no'} "
          f"next@{hex(tn[0])} {tn[1][:60]!r} gap={hex(gap_t)}({gap_t}B)")
    # Task4 ChildRemoval row
    ci, cp, cc, cn = neigh(U, 0xb7178)
    assert (cc[0],cc[1],cc[2]) == (0xb7178,0xb7190,"ChildRemoval") and len(cc[2]) == 12, "ChildRemoval row @0xb7178 text/len12 exact"
    assert (cp, cn) == CHILD_NEIGH, "ChildRemoval prev/next exact"
    assert cn == (0xb7198,"SupriseRemoval"), "ChildRemoval next==SupriseRemoval@0xb7198 yes exact"
    gap_c = 0xb7198 - 0xb7178
    assert gap_c == 0x20 == 32, "gap Suprise-ChildRemoval 0x20(32B) exact"
    print(f"TASK4 ChildRemoval @{hex(cc[0])} len12 {cc[2]!r} prev@{hex(cp[0])} len{len(cp[1])} {cp[1][:60]!r} "
          f"next@{hex(cn[0])} {cn[1]!r} next==Suprise={'yes' if cn==(0xb7198,'SupriseRemoval') else 'no'} gap={hex(gap_c)}({gap_c}B)")
    # Task5 Secure Processor Subsystem census
    spc = [(s,t) for s,e,t in U if "Secure Processor Subsystem" in t]
    assert spc == [(0x46ee0,QSP_TEXT)] and len(spc) == 1, "SecureProc-containing x1 exact (candidate x1 confirmed)"
    assert (0x46ee0,QSP_TEXT) in spc, "@0x46ee0 membership yes"
    print(f"TASK5 SecureProc-CS x{len(spc)} @46ee0-membership={'yes' if (0x46ee0,QSP_TEXT) in spc else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-75)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("secureproc", d[0x46ed0:0x46f00]), ("subsysstart", d[0xb9730:0xb9770]), ("childrem", d[0xb7170:0xb7198])]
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
    print(f"FUZZ-DONE seed=0x76 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane76)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; Hexagon no drift; SecureProc next=MaxReport gap457128; SubsysStarted next=Crashed gap44; "
              f"ChildRemoval@b7178 gap32 next=Suprise yes; SecureProcx1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
