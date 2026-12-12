#!/usr/bin/env python3
"""WIFILANE81 harness: ADSP row + System row + AMSSPrev row + ADSP census (stdlib only).

Basis quoted: scripts/test-wifilane80.py imported (lane80) for FILES, uruns (maximal UTF16>=4 runs),
mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated: neighbors = adjacent uruns file-order
(whole-file U-run order); idx0 no prev. Gaps = start-offset arithmetic (startdiff basis). No audit doc.
Binaries read-only.

Task6 fuzz: Random(0x81), 12 cases cycling slices [0xb6c00,0xb6c30), [0xb97d4,0xb9800),
[0xb7000,0xb7028) of base, mut_region kinds i%7, scratch tmp/phase-wifilane81/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane81"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane80 = _load("test_wifilane80", "test-wifilane80.py")
lane10 = lane80.lane10
uruns, mut_region, classifier_sanity = lane80.uruns, lane80.mut_region, lane80.classifier_sanity
FILES, BS = lane80.FILES, lane80.BS
VERDICT = "WIFILANE81-ADSP2-SYSTEM-FUZZ12-0VIOL"
DOSAMSS_TEXT = BS + "DosDevices" + BS + "AMSSStats"
ADSP_NEIGH = ((0xb6bc0,"QCOM"),(0xb6c30,"MANU"))
SYS_NEIGH = ((0xb97d4,"Information"),(0xb989c,"System"))
AMSS81_NEIGH = ((0xb6fe8,DOSAMSS_TEXT),(0xb7028,"Resources"))
ADSP_OFFS = [0xb6c20,0xb6cc0]
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x81, 12, 2.0, 45.0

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
    # Task1 QCOM recheck
    _i, _p, qc, _n = neigh(U, 0xb6bc0)
    assert (qc[0],qc[1],qc[2]) == (0xb6bc0,0xb6bc8,"QCOM") and len(qc[2]) == 4, "QCOM == lane80 (drift headline)"
    print(f"TASK1 QCOM @{hex(qc[0])} len{len(qc[2])} MATCH")
    # Task2 ADSP row
    ai, ap, ac, an = neigh(U, 0xb6c20)
    assert (ac[0],ac[1],ac[2]) == (0xb6c20,0xb6c28,"ADSP") and len(ac[2]) == 4, "ADSP row text/len4 exact (drift headline)"
    assert (ap, an) == ADSP_NEIGH, "ADSP prev/next exact (whole-file U-run order)"
    assert ap == (0xb6bc0,"QCOM"), "ADSP prev==QCOM@0xb6bc0 yes exact"
    assert len(an[1]) <= 60, "ADSP next <=60c"
    gap_a = an[0] - 0xb6c20
    assert gap_a == 0x10 == 16, "gap ADSP-next 0x10(16B) exact"
    print(f"TASK2 ADSP {ac[2]!r} len4 prev@{hex(ap[0])} {ap[1]!r} prev==QCOM={'yes' if ap==(0xb6bc0,'QCOM') else 'no'} "
          f"next@{hex(an[0])} {an[1][:60]!r} gap={hex(gap_a)}({gap_a}B)")
    # Task3 System row
    si, sp, sc, sn = neigh(U, 0xb97f4)
    assert (sc[0],sc[1],sc[2]) == (0xb97f4,0xb9800,"System") and len(sc[2]) == 6, "System row text/len6 exact (drift headline)"
    assert (sp, sn) == SYS_NEIGH, "System prev/next exact"
    assert sp == (0xb97d4,"Information"), "System prev==Information@0xb97d4 yes exact"
    assert len(sn[1]) <= 60, "System next <=60c"
    gap_s = sn[0] - 0xb97f4
    assert gap_s == 0xa8 == 168, "gap System-next 0xa8(168B) exact"
    print(f"TASK3 System {sc[2]!r} len6 prev@{hex(sp[0])} {sp[1]!r} prev==Information={'yes' if sp==(0xb97d4,'Information') else 'no'} "
          f"next@{hex(sn[0])} {sn[1][:60]!r} gap={hex(gap_s)}({gap_s}B)")
    # Task4 AMSSPrev row
    mi, mp, mc, mn = neigh(U, 0xb7018)
    assert (mc[0],mc[1],mc[2]) == (0xb7018,0xb7020,"AMSS") and len(mc[2]) == 4, "AMSSPrev row @0xb7018 text/len4 exact"
    assert (mp, mn) == AMSS81_NEIGH, "AMSSPrev prev/next exact"
    assert mn == (0xb7028,"Resources"), "AMSSPrev next==Resources@0xb7028 yes exact"
    assert len(mp[1]) <= 60, "AMSSPrev prev <=60c"
    gap_m = 0xb7028 - 0xb7018
    assert gap_m == 0x10 == 16, "gap Resources-AMSS 0x10(16B) exact"
    print(f"TASK4 AMSSPrev @{hex(mc[0])} len4 {mc[2]!r} prev@{hex(mp[0])} {mp[1][:60]!r} "
          f"next@{hex(mn[0])} {mn[1]!r} next==Resources={'yes' if mn==(0xb7028,'Resources') else 'no'} gap={hex(gap_m)}({gap_m}B)")
    # Task5 ADSP census
    ad = [(s,t) for s,e,t in U if "ADSP" in t]
    assert [s for s,_t in ad] == ADSP_OFFS and len(ad) == 2, "ADSP-containing x2 exact plainly actual"
    assert (0xb6c20,"ADSP") in ad, "@0xb6c20 membership yes"
    print(f"TASK5 ADSP-CS x{len(ad)} offsets={[hex(s) for s,_ in ad]} @b6c20-membership={'yes' if (0xb6c20,'ADSP') in ad else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-80)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("adsp", d[0xb6c00:0xb6c30]), ("system", d[0xb97d4:0xb9800]), ("amssprev", d[0xb7000:0xb7028])]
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
    print(f"FUZZ-DONE seed=0x81 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane81)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; QCOM no drift; ADSP next=MANU gap16; System next=System2 gap168; "
              f"AMSSPrev@b7018 gap16 next=Resources yes; ADSPx2; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
