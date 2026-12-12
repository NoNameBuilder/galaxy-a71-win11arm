#!/usr/bin/env python3
"""WIFILANE107 harness: SupriseRemoval(SIC) row FULL + AudioDSP row + NextOfSuprise row + census (stdlib only).

Basis quoted: scripts/test-wifilane106.py imported (lane106) for FILES, REGPATH_TEXT, uruns
(maximal UTF16>=4 runs), mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated:
neighbors = adjacent uruns file-order (whole-file U-run order); idx0 no prev. Gaps = start-offset
arithmetic (startdiff basis). Note: NextOfSuprise@0xb71b8 (SurpriseRemovePD) is next row of Task2 (recheck same row).
No audit doc. Binaries read-only.

Task6 fuzz: Random(0xA7), 12 cases cycling slices [0xb7178,0xb71a8), [0xb9ce6,0xb9d40),
[0xb7198,0xb71c8) of base, mut_region kinds i%7, scratch tmp/phase-wifilane107/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane107"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane106 = _load("test_wifilane106", "test-wifilane106.py")
lane10 = lane106.lane10
uruns, mut_region, classifier_sanity = lane106.uruns, lane106.mut_region, lane106.classifier_sanity
FILES, BS, REGPATH_TEXT = lane106.FILES, lane106.BS, lane106.REGPATH_TEXT
AUDIODSP_TEXT = "Qualcomm Audio DSP Subsystem Driver"
VERDICT = "WIFILANE107-SUPRISE1-AUDIODSP107-FUZZ12-0VIOL"
SUP107_NEIGH = ((0xb7178,"ChildRemoval"),(0xb71b8,"SurpriseRemovePD"))
AD107_NEIGH = ((0xb9ce6,"FileDescription"),(0xb9d56,"FileVersion"))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xA7, 12, 2.0, 45.0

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
    # Task1 ChildRemoval recheck
    _i, _p, cc, _n = neigh(U, 0xb7178)
    assert (cc[0],cc[1],cc[2]) == (0xb7178,0xb7190,"ChildRemoval") and len(cc[2]) == 12, "ChildRemoval == lane106 (drift headline)"
    print(f"TASK1 ChildRemoval @{hex(cc[0])} len{len(cc[2])} MATCH")
    # Task2 SupriseRemoval(SIC) row FULL
    si, sp, sc, sn = neigh(U, 0xb7198)
    assert (sc[0],sc[1],sc[2]) == (0xb7198,0xb71b4,"SupriseRemoval") and len(sc[2]) == 14, "SupriseRemoval(SIC) row text/len14 exact (drift headline)"
    assert (sp, sn) == SUP107_NEIGH, "SupriseRemoval prev/next exact (whole-file U-run order)"
    assert sp == (0xb7178,"ChildRemoval"), "SupriseRemoval prev==ChildRemoval@0xb7178 yes exact"
    assert len(sn[1]) <= 60, "SupriseRemoval next <=60c"
    gap_s = sn[0] - 0xb7198
    assert gap_s == 0x20 == 32, "gap SupriseRemoval-next 0x20(32B) exact"
    print(f"TASK2 SupriseRemoval {sc[2]!r} len14 prev@{hex(sp[0])} {sp[1]!r} prev==ChildRemoval={'yes' if sp==(0xb7178,'ChildRemoval') else 'no'} "
          f"next@{hex(sn[0])} {sn[1][:60]!r} gap={hex(gap_s)}({gap_s}B)")
    # Task3 AudioDSP row
    ai, ap, ac, an = neigh(U, 0xb9d08)
    assert (ac[0],ac[1],ac[2]) == (0xb9d08,0xb9d4e,AUDIODSP_TEXT) and len(ac[2]) == 35, "AudioDSP row text/len35 exact (drift headline)"
    assert (ap, an) == AD107_NEIGH, "AudioDSP prev/next exact"
    assert ap == (0xb9ce6,"FileDescription"), "AudioDSP prev==FileDescription@0xb9ce6 yes exact"
    assert len(an[1]) <= 60, "AudioDSP next <=60c"
    gap_a = an[0] - 0xb9d08
    assert gap_a == 0x4e == 78, "gap AudioDSP-next 0x4e(78B) exact"
    print(f"TASK3 AudioDSP {ac[2]!r} len35 prev@{hex(ap[0])} {ap[1]!r} prev==FileDescription={'yes' if ap==(0xb9ce6,'FileDescription') else 'no'} "
          f"next@{hex(an[0])} {an[1][:60]!r} gap={hex(gap_a)}({gap_a}B)")
    # Task4 Next-of-SupriseRemoval row (same row @0xb71b8, re-derived via SurpriseRemovePD neighbours)
    ui, up2, uc2, un2 = neigh(U, 0xb71b8)
    assert up2 == (0xb7198,"SupriseRemoval"), "NextOfSuprise prev==SupriseRemoval@0xb7198 plainly actual (same row as Task2 next)"
    assert (uc2[0],uc2[1],uc2[2]) == (0xb71b8,0xb71d8,"SurpriseRemovePD") and len(uc2[2]) == 16, "NextOfSuprise row @0xb71b8 text/len16 exact"
    assert un2 == (0xb71e0,"_UID"), "SurpriseRemovePD next==_UID (basis)"
    assert len(uc2[2]) <= 60, "NextOfSuprise text <=60c"
    gap_u = 0xb71b8 - 0xb7198
    assert gap_u == 0x20 == 32, "gap NextOfSuprise-SupriseRemoval 0x20(32B) exact"
    print(f"TASK4 NextOfSuprise @{hex(uc2[0])} len16 {uc2[2]!r} prev@{hex(up2[0])} {up2[1]!r} prev==SupriseRemoval={'yes' if up2==(0xb7198,'SupriseRemoval') else 'no'} gap={hex(gap_u)}({gap_u}B)")
    # Task5 SupriseRemoval census (SIC spelling exact substring)
    sr = [(s,t) for s,e,t in U if "SupriseRemoval" in t]
    assert sr == [(0xb7198,"SupriseRemoval")] and len(sr) == 1, "SupriseRemoval-containing x1 exact plainly actual"
    assert (0xb7198,"SupriseRemoval") in sr, "@0xb7198 membership yes"
    print(f"TASK5 SupriseRemoval-CS x{len(sr)} @b7198-membership={'yes' if (0xb7198,'SupriseRemoval') in sr else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-106)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("suprise107", d[0xb7178:0xb71a8]), ("audiodsp107", d[0xb9ce6:0xb9d40]), ("nextsuprise", d[0xb7198:0xb71c8])]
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
    print(f"FUZZ-DONE seed=0xA7 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane107)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; ChildRemoval no drift; SupriseRemoval next=SurpriseRemovePD gap32; AudioDSP next=FileVersion gap78; "
              f"NextOfSuprise@b71b8 SurpriseRemovePD gap32 prev=SupriseRemoval yes (same row); SupriseRemovalx1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
