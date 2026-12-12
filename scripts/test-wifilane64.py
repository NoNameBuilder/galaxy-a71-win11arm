#!/usr/bin/env python3
"""WIFILANE64 harness: AMSS row + PsGetVersion row + &SUBSYS_ row + AMSS census (stdlib only).

Basis quoted: scripts/test-wifilane63.py imported (lane63) for FILES, uruns (maximal UTF16>=4
runs), mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated: neighbors = adjacent
uruns file-order (U-run order); idx0 no prev. No audit doc. Binaries read-only.

Task6 fuzz: Random(0x64), 12 cases cycling slices [0x46960,0x469a0), [0xb7770,0xb77b0),
[0xb72a0,0xb72c0) of base, mut_region kinds i%7, scratch tmp/phase-wifilane64/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane64"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane63 = _load("test_wifilane63", "test-wifilane63.py")
lane10 = lane63.lane10
uruns, mut_region, classifier_sanity = lane63.uruns, lane63.mut_region, lane63.classifier_sanity
FILES, BS = lane63.FILES, lane63.BS
VERDICT = "WIFILANE64-AMSS3-PSGETVER-FUZZ12-0VIOL"
AMSS_NEIGH = ((0x42486,"V_#Wa"),(0x46988,"AMSS_MPTM"))
PSGET_NEIGH = ((0xb7738,"CdspRestartEnabled"),(0xb77a8,"WmiTraceMessage"))
SUBSYS_NEIGH = ((0xb7290,"&DEV_"),(0xb72b8,"&REV_"))
AMSS_OFFS = [0x36ac8,0x46978,0xb7018]
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x64, 12, 2.0, 45.0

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
    # Task1 run42486 recheck
    _i, _p, rc, _n = neigh(U, 0x42486)
    assert (rc[0],rc[1],rc[2]) == (0x42486,0x42490,"V_#Wa") and len(rc[2]) == 5, "run42486 == lane63 (drift headline)"
    print(f"TASK1 run42486 @{hex(rc[0])} len{len(rc[2])} MATCH")
    # Task2 AMSS row
    ai, ap, ac, an = neigh(U, 0x46978)
    assert (ac[0],ac[1],ac[2]) == (0x46978,0x46980,"AMSS") and len(ac[2]) == 4, "AMSS row text/len4 exact (drift headline)"
    assert (ap, an) == AMSS_NEIGH, "AMSS prev/next exact (U-run order)"
    assert ap == (0x42486,"V_#Wa"), "AMSS prev==run42486 yes exact"
    assert len(an[1]) <= 60, "AMSS next <=60c"
    gap_a = an[0] - 0x46978
    assert gap_a == 0x10 == 16, "gap AMSS-next 0x10(16B) exact"
    print(f"TASK2 AMSS {ac[2]!r} len4 prev@{hex(ap[0])} {ap[1]!r} prev==run42486={'yes' if ap==(0x42486,'V_#Wa') else 'no'} "
          f"next@{hex(an[0])} {an[1][:60]!r} gap={hex(gap_a)}({gap_a}B)")
    # Task3 PsGetVersion row
    pi, pp, pc, pn = neigh(U, 0xb7788)
    assert (pc[0],pc[1],pc[2]) == (0xb7788,0xb77a0,"PsGetVersion") and len(pc[2]) == 12, "PsGetVersion row text/len12 exact (drift headline)"
    assert (pp, pn) == PSGET_NEIGH, "PsGetVersion prev/next exact"
    assert pp == (0xb7738,"CdspRestartEnabled"), "PsGetVersion prev==CdspRestart@0xb7738 yes exact"
    assert len(pn[1]) <= 60, "PsGetVersion next <=60c"
    gap_p = pn[0] - 0xb7788
    assert gap_p == 0x20 == 32, "gap PsGetVersion-next 0x20(32B) exact"
    print(f"TASK3 PsGetVersion {pc[2]!r} len12 prev@{hex(pp[0])} {pp[1]!r} prev==CdspRestart={'yes' if pp==(0xb7738,'CdspRestartEnabled') else 'no'} "
          f"next@{hex(pn[0])} {pn[1][:60]!r} gap={hex(gap_p)}({gap_p}B)")
    # Task4 &SUBSYS_ row
    si, sp, sc, sn = neigh(U, 0xb72a0)
    assert (sc[0],sc[1],sc[2]) == (0xb72a0,0xb72b0,"&SUBSYS_") and len(sc[2]) == 8, "&SUBSYS_ row @0xb72a0 text/len8 exact"
    assert (sp, sn) == SUBSYS_NEIGH, "&SUBSYS_ prev/next exact"
    assert sn == (0xb72b8,"&REV_"), "&SUBSYS_ next==&REV_@0xb72b8 yes exact"
    assert len(sp[1]) <= 60, "&SUBSYS_ prev <=60c"
    gap_s = 0xb72b8 - 0xb72a0
    assert gap_s == 0x18 == 24, "gap REV-SUBSYS 0x18(24B) exact"
    print(f"TASK4 SUBSYSprev @{hex(sc[0])} len8 {sc[2]!r} prev@{hex(sp[0])} {sp[1][:60]!r} "
          f"next@{hex(sn[0])} {sn[1]!r} next==REV={'yes' if sn==(0xb72b8,'&REV_') else 'no'} gap={hex(gap_s)}({gap_s}B)")
    # Task5 AMSS exact census
    am = [(s,t) for s,e,t in U if t == "AMSS"]
    assert [s for s,_t in am] == AMSS_OFFS and len(am) == 3, "AMSS-exact x3 offsets exact plainly actual (46978+36ac8 tokens)"
    print(f"TASK5 AMSSexact x{len(am)} offsets={[hex(s) for s,_ in am]}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-63)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("amss", d[0x46960:0x469a0]), ("psget", d[0xb7770:0xb77b0]), ("subsys", d[0xb72a0:0xb72c0])]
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
    print(f"FUZZ-DONE seed=0x64 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane64)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; run42486 no drift; AMSS next=AMSSMPTM gap16; PsGet next=WmiTrace gap32; "
              f"SUBSYSprev@b72a0 gap24 next=REV yes; AMSSx3; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
