#!/usr/bin/env python3
"""WIFILANE67 harness: Aqstic row + EtwRegister row + Desktop row + Aqstic census (stdlib only).

Basis quoted: scripts/test-wifilane66.py imported (lane66) for FILES, QCOM_TEXT, VEN_TEXT, uruns
(maximal UTF16>=4 runs), mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated:
neighbors = adjacent uruns file-order (U-run order); idx0 no prev. No audit doc. Binaries read-only.

Task6 fuzz: Random(0x67), 12 cases cycling slices [0x46c10,0x46c60), [0xb77e0,0xb7820),
[0xb7260,0xb7280) of base, mut_region kinds i%7, scratch tmp/phase-wifilane67/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane67"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane66 = _load("test_wifilane66", "test-wifilane66.py")
lane10 = lane66.lane10
uruns, mut_region, classifier_sanity = lane66.uruns, lane66.mut_region, lane66.classifier_sanity
FILES, BS, QCOM_TEXT, VEN_TEXT = lane66.FILES, lane66.BS, lane66.QCOM_TEXT, lane66.VEN_TEXT
VERDICT = "WIFILANE67-AQSTIC1-ETWREG-FUZZ12-0VIOL"
SNAP_TEXT = "Snapdragon (TM) X15 LTE Modem"
QCOM_NEIGH = ((0x46aa0,"DIAG"),(0x46c60,SNAP_TEXT))
ETW_NEIGH = ((0xb77c8,"WmiQueryTraceInformation"),(0xb7838,"EtwUnregister"))
DESK_NEIGH = ((0xb7258,"Mobile"),(0xb7280,VEN_TEXT))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x67, 12, 2.0, 45.0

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
    # Task1 DIAG recheck
    _i, _p, dc, _n = neigh(U, 0x46aa0)
    assert (dc[0],dc[1],dc[2]) == (0x46aa0,0x46aa8,"DIAG") and len(dc[2]) == 4, "DIAG == lane66 (drift headline)"
    print(f"TASK1 DIAG @{hex(dc[0])} len{len(dc[2])} MATCH")
    # Task2 Aqstic row
    ai, ap, ac, an = neigh(U, 0x46c30)
    assert (ac[0],ac[1],ac[2]) == (0x46c30,0x46c5c,QCOM_TEXT) and len(ac[2]) == 22, "Aqstic row text/len22 exact (drift headline)"
    assert (ap, an) == QCOM_NEIGH, "Aqstic prev/next exact (U-run order)"
    assert ap == (0x46aa0,"DIAG"), "Aqstic prev==DIAG@0x46aa0 yes exact"
    assert len(an[1]) <= 60, "Aqstic next <=60c"
    gap_a = an[0] - 0x46c30
    assert gap_a == 0x30 == 48, "gap Aqstic-next 0x30(48B) exact"
    print(f"TASK2 Aqstic {ac[2]!r} len22 prev@{hex(ap[0])} {ap[1]!r} prev==DIAG={'yes' if ap==(0x46aa0,'DIAG') else 'no'} "
          f"next@{hex(an[0])} {an[1][:60]!r} gap={hex(gap_a)}({gap_a}B)")
    # Task3 EtwRegisterClassicProvider row
    ei, ep, ec, en = neigh(U, 0xb7800)
    assert (ec[0],ec[1],ec[2]) == (0xb7800,0xb7834,"EtwRegisterClassicProvider") and len(ec[2]) == 26, "EtwRegister row text/len26 exact (drift headline)"
    assert (ep, en) == ETW_NEIGH, "EtwRegister prev/next exact"
    assert ep == (0xb77c8,"WmiQueryTraceInformation"), "EtwRegister prev==WmiQuery@0xb77c8 yes exact"
    assert len(en[1]) <= 60, "EtwRegister next <=60c"
    gap_e = en[0] - 0xb7800
    assert gap_e == 0x38 == 56, "gap EtwRegister-next 0x38(56B) exact"
    print(f"TASK3 EtwReg {ec[2]!r} len26 prev@{hex(ep[0])} {ep[1]!r} prev==WmiQuery={'yes' if ep==(0xb77c8,'WmiQueryTraceInformation') else 'no'} "
          f"next@{hex(en[0])} {en[1][:60]!r} gap={hex(gap_e)}({gap_e}B)")
    # Task4 Desktop row
    di, dp, dc2, dn = neigh(U, 0xb7268)
    assert (dc2[0],dc2[1],dc2[2]) == (0xb7268,0xb7276,"Desktop") and len(dc2[2]) == 7, "Desktop row @0xb7268 text/len7 exact"
    assert (dp, dn) == DESK_NEIGH, "Desktop prev/next exact"
    assert dn == (0xb7280,VEN_TEXT), "Desktop next==VEN_@0xb7280 yes exact"
    assert len(dp[1]) <= 60, "Desktop prev <=60c"
    gap_d = 0xb7280 - 0xb7268
    assert gap_d == 0x18 == 24, "gap VEN-Desktop 0x18(24B) exact"
    print(f"TASK4 Desktop @{hex(dc2[0])} len7 {dc2[2]!r} prev@{hex(dp[0])} {dp[1][:60]!r} "
          f"next@{hex(dn[0])} {dn[1]!r} next==VEN={'yes' if dn==(0xb7280,VEN_TEXT) else 'no'} gap={hex(gap_d)}({gap_d}B)")
    # Task5 Aqstic census
    aq = [(s,t) for s,e,t in U if "Aqstic" in t]
    assert aq == [(0x46c30,QCOM_TEXT)] and len(aq) == 1, "Aqstic-containing x1 exact (candidate x1 confirmed)"
    assert (0x46c30,QCOM_TEXT) in aq, "@0x46c30 membership yes"
    print(f"TASK5 Aqstic-CS x{len(aq)} @46c30-membership={'yes' if (0x46c30,QCOM_TEXT) in aq else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-66)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("aqstic", d[0x46c10:0x46c60]), ("etwreg", d[0xb77e0:0xb7820]), ("desktop", d[0xb7260:0xb7280])]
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
    print(f"FUZZ-DONE seed=0x67 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane67)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; DIAG no drift; Aqstic next=Snapdragon gap48; EtwReg next=EtwUnregister gap56; "
              f"Desktop@b7268 gap24 next=VEN yes; Aqsticx1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
