#!/usr/bin/env python3
"""WIFILANE109 harness: SurpriseRemovePD row FULL + FileVersion row + NextOfSurprise row + census (stdlib only).

Basis quoted: scripts/test-wifilane108.py imported (lane108-artifact) for FILES, uruns (maximal UTF16>=4 runs),
mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated: neighbors = adjacent uruns file-order
(whole-file U-run order); idx0 no prev. Gaps = start-offset arithmetic (startdiff basis).
Note: NextOfSurprise@0xb71e0 (_UID) is next row of Task2 (recheck same row). No audit doc. Binaries read-only.

Task6 fuzz: Random(0xA9), 12 cases cycling slices [0xb7198,0xb71c8), [0xb9d08,0xb9d80),
[0xb71b8,0xb71f0) of base, mut_region kinds i%7, scratch tmp/phase-wifilane109/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane109"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane108 = _load("test_wifilane108", "test-wifilane108.py")
lane10 = lane108.lane10
uruns, mut_region, classifier_sanity = lane108.uruns, lane108.mut_region, lane108.classifier_sanity
FILES, BS = lane108.FILES, lane108.BS
AUDIODSP_TEXT = lane108.AUDIODSP_TEXT
VERDICT = "WIFILANE109-SURPRISEPD1-FILEVER109-FUZZ12-0VIOL"
SRP109_NEIGH = ((0xb7198,"SupriseRemoval"),(0xb71e0,"_UID"))
FV109_NEIGH = ((0xb9d08,AUDIODSP_TEXT),(0xb9d70,"1.0.1020.0000"))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xA9, 12, 2.0, 45.0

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
    # Task1 SupriseRemoval(SIC) recheck (lane108-artifact basis)
    _i, _p, sc, _n = neigh(U, 0xb7198)
    assert (sc[0],sc[1],sc[2]) == (0xb7198,0xb71b4,"SupriseRemoval") and len(sc[2]) == 14, "SupriseRemoval == lane108-artifact (drift headline)"
    print(f"TASK1 SupriseRemoval @{hex(sc[0])} len{len(sc[2])} MATCH")
    # Task2 SurpriseRemovePD row FULL
    si, sp, sc2, sn = neigh(U, 0xb71b8)
    assert (sc2[0],sc2[1],sc2[2]) == (0xb71b8,0xb71d8,"SurpriseRemovePD") and len(sc2[2]) == 16, "SurpriseRemovePD row text/len16 exact (drift headline)"
    assert (sp, sn) == SRP109_NEIGH, "SurpriseRemovePD prev/next exact (whole-file U-run order)"
    assert sp == (0xb7198,"SupriseRemoval"), "SurpriseRemovePD prev==SupriseRemoval@0xb7198 yes exact"
    assert len(sn[1]) <= 60, "SurpriseRemovePD next <=60c"
    gap_s = sn[0] - 0xb71b8
    assert gap_s == 0x28 == 40, "gap SurpriseRemovePD-next 0x28(40B) exact"
    print(f"TASK2 SurpriseRemovePD {sc2[2]!r} len16 prev@{hex(sp[0])} {sp[1]!r} prev==SupriseRemoval={'yes' if sp==(0xb7198,'SupriseRemoval') else 'no'} "
          f"next@{hex(sn[0])} {sn[1][:60]!r} gap={hex(gap_s)}({gap_s}B)")
    # Task3 FileVersion row
    fi, fp, fc, fn = neigh(U, 0xb9d56)
    assert (fc[0],fc[1],fc[2]) == (0xb9d56,0xb9d6c,"FileVersion") and len(fc[2]) == 11, "FileVersion row text/len11 exact (drift headline)"
    assert (fp, fn) == FV109_NEIGH, "FileVersion prev/next exact"
    assert fp == (0xb9d08,AUDIODSP_TEXT), "FileVersion prev==AudioDSP@0xb9d08 yes exact"
    assert len(fn[1]) <= 60, "FileVersion next <=60c"
    gap_f = fn[0] - 0xb9d56
    assert gap_f == 0x1a == 26, "gap FileVersion-next 0x1a(26B) exact"
    print(f"TASK3 FileVersion {fc[2]!r} len11 prev@{hex(fp[0])} {fp[1]!r} prev==AudioDSP={'yes' if fp==(0xb9d08,AUDIODSP_TEXT) else 'no'} "
          f"next@{hex(fn[0])} {fn[1][:60]!r} gap={hex(gap_f)}({gap_f}B)")
    # Task4 Next-of-SurpriseRemovePD row (same row @0xb71e0, re-derived via _UID neighbours)
    ui, up2, uc3, un2 = neigh(U, 0xb71e0)
    assert up2 == (0xb71b8,"SurpriseRemovePD"), "NextOfSurprise prev==SurpriseRemovePD@0xb71b8 plainly actual (same row as Task2 next)"
    assert (uc3[0],uc3[1],uc3[2]) == (0xb71e0,0xb71e8,"_UID") and len(uc3[2]) == 4, "NextOfSurprise row @0xb71e0 text/len4 exact"
    assert un2 == (0xb71f0,"DeviceType"), "_UID next==DeviceType (basis)"
    assert len(uc3[2]) <= 60, "NextOfSurprise text <=60c"
    gap_u = 0xb71e0 - 0xb71b8
    assert gap_u == 0x28 == 40, "gap NextOfSurprise-SurpriseRemovePD 0x28(40B) exact"
    print(f"TASK4 NextOfSurprise @{hex(uc3[0])} len4 {uc3[2]!r} prev@{hex(up2[0])} {up2[1]!r} prev==SurpriseRemovePD={'yes' if up2==(0xb71b8,'SurpriseRemovePD') else 'no'} gap={hex(gap_u)}({gap_u}B)")
    # Task5 SurpriseRemovePD census (substring CS; lane108-artifact x1 recheck)
    sr = [(s,t) for s,e,t in U if "SurpriseRemovePD" in t]
    assert sr == [(0xb71b8,"SurpriseRemovePD")] and len(sr) == 1, "SurpriseRemovePD-containing x1 exact plainly actual (lane108 x1 recheck)"
    assert (0xb71b8,"SurpriseRemovePD") in sr, "@0xb71b8 membership yes"
    print(f"TASK5 SurpriseRemovePD-CS x{len(sr)} @b71b8-membership={'yes' if (0xb71b8,'SurpriseRemovePD') in sr else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-108-artifact)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("surprisepd109", d[0xb7198:0xb71c8]), ("filever109", d[0xb9d08:0xb9d80]), ("nextsurprise", d[0xb71b8:0xb71f0])]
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
    print(f"FUZZ-DONE seed=0xA9 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane109)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; SupriseRemoval no drift; SurpriseRemovePD next=_UID gap40; FileVersion next=1.0.1020.0000 gap26; "
              f"NextOfSurprise@b71e0 _UID gap40 prev=SurpriseRemovePD yes (same row); SurpriseRemovePDx1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
