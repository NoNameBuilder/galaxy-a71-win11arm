#!/usr/bin/env python3
"""WIFILANE63 harness: run@0x42486 + CdspRestart row + &REV_ row + census (stdlib only).

Basis quoted: scripts/test-wifilane62.py imported (lane62) for FILES, QCCDSP_TEXT, uruns (maximal
UTF16>=4 runs), mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated: neighbors =
adjacent uruns file-order (U-run order); idx0 no prev. No audit doc. Binaries read-only.

Task6 fuzz: Random(0x63), 12 cases cycling slices [0x42470,0x424b0), [0xb7720,0xb7760),
[0xb72b0,0xb72e0) of base, mut_region kinds i%7, scratch tmp/phase-wifilane63/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane63"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane62 = _load("test_wifilane62", "test-wifilane62.py")
lane10 = lane62.lane10
uruns, mut_region, classifier_sanity = lane62.uruns, lane62.mut_region, lane62.classifier_sanity
FILES, BS, QCCDSP_TEXT = lane62.FILES, lane62.BS, lane62.QCCDSP_TEXT
VERDICT = "WIFILANE63-RUN42486-CDSPRST1-FUZZ12-0VIOL"
RUN63_NEIGH = ((0x423ea,"2+U3-"),(0x46978,"AMSS"))
CDSPRST_NEIGH = ((0xb7718,"CdspImagePath"),(0xb7788,"PsGetVersion"))
REV_NEIGH = ((0xb72a0,"&SUBSYS_"),(0xb72c8,"AMSS Bus 0"))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x63, 12, 2.0, 45.0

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
    # Task1 run423ea recheck
    _i, _p, rc, _n = neigh(U, 0x423ea)
    assert (rc[0],rc[1],rc[2]) == (0x423ea,0x423f4,"2+U3-") and len(rc[2]) == 5, "run423ea == lane62 (drift headline)"
    print(f"TASK1 run423ea @{hex(rc[0])} len{len(rc[2])} MATCH")
    # Task2 run@0x42486
    ri, rp, rc2, rn = neigh(U, 0x42486)
    assert (rc2[0],rc2[1],rc2[2]) == (0x42486,0x42490,"V_#Wa") and len(rc2[2]) == 5, "run V_#Wa text/len5 exact (lane62 next-token, drift headline)"
    assert (rp, rn) == RUN63_NEIGH, "run42486 prev/next exact (U-run order)"
    assert rp == (0x423ea,"2+U3-"), "run42486 prev==run423ea yes exact"
    assert len(rn[1]) <= 60, "run42486 next <=60c"
    gap_r = rn[0] - 0x42486
    assert gap_r == 0x44f2 == 17650, "gap run42486-next 0x44f2(17650B) exact"
    print(f"TASK2 run {rc2[2]!r} len5 prev@{hex(rp[0])} {rp[1]!r} prev==run423ea={'yes' if rp==(0x423ea,'2+U3-') else 'no'} "
          f"next@{hex(rn[0])} {rn[1][:60]!r} gap={hex(gap_r)}({gap_r}B)")
    # Task3 CdspRestartEnabled row
    ci, cp, cc, cn = neigh(U, 0xb7738)
    assert (cc[0],cc[1],cc[2]) == (0xb7738,0xb775c,"CdspRestartEnabled") and len(cc[2]) == 18, "CdspRestart row text/len18 exact (drift headline)"
    assert (cp, cn) == CDSPRST_NEIGH, "CdspRestart prev/next exact"
    assert cp == (0xb7718,"CdspImagePath"), "CdspRestart prev==CdspImagePath@0xb7718 yes exact"
    assert len(cn[1]) <= 60, "CdspRestart next <=60c"
    gap_c = cn[0] - 0xb7738
    assert gap_c == 0x50 == 80, "gap CdspRestart-next 0x50(80B) exact"
    print(f"TASK3 CdspRestart {cc[2]!r} len18 prev@{hex(cp[0])} {cp[1]!r} prev==CdspImg={'yes' if cp==(0xb7718,'CdspImagePath') else 'no'} "
          f"next@{hex(cn[0])} {cn[1][:60]!r} gap={hex(gap_c)}({gap_c}B)")
    # Task4 &REV_ row
    ri2, rp2, rc3, rn2 = neigh(U, 0xb72b8)
    assert (rc3[0],rc3[1],rc3[2]) == (0xb72b8,0xb72c2,"&REV_") and len(rc3[2]) == 5, "&REV_ row @0xb72b8 text/len5 exact"
    assert (rp2, rn2) == REV_NEIGH, "&REV_ prev/next exact"
    assert rn2 == (0xb72c8,"AMSS Bus 0"), "&REV_ next==AMSSBus0@0xb72c8 yes exact"
    assert len(rp2[1]) <= 60, "&REV_ prev <=60c"
    gap_v = 0xb72c8 - 0xb72b8
    assert gap_v == 0x10 == 16, "gap AMSSBus-REV 0x10(16B) exact"
    print(f"TASK4 REV @{hex(rc3[0])} len5 {rc3[2]!r} prev@{hex(rp2[0])} {rp2[1][:60]!r} "
          f"next@{hex(rn2[0])} {rn2[1]!r} next==AMSSBus={'yes' if rn2==(0xb72c8,'AMSS Bus 0') else 'no'} gap={hex(gap_v)}({gap_v}B)")
    # Task5 CdspRestartEnabled census
    cr = [(s,t) for s,e,t in U if "CdspRestartEnabled" in t]
    assert cr == [(0xb7738,"CdspRestartEnabled")] and len(cr) == 1, "CdspRestartEnabled-containing x1 exact (candidate x1 confirmed)"
    assert (0xb7738,"CdspRestartEnabled") in cr, "@0xb7738 membership yes"
    print(f"TASK5 CdspRestart-CS x{len(cr)} @b7738-membership={'yes' if (0xb7738,'CdspRestartEnabled') in cr else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-62)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("run42486", d[0x42470:0x424b0]), ("cdsprst", d[0xb7720:0xb7760]), ("rev", d[0xb72b0:0xb72e0])]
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
    print(f"FUZZ-DONE seed=0x63 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane63)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; run423ea no drift; run42486 next=AMSS gap17650; CdspRst next=PsGetVersion gap80; "
              f"REV@b72b8 gap16 next=AMSSBus yes; CdspRstx1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
