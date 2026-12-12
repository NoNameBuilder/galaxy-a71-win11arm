#!/usr/bin/env python3
"""WIFILANE101 harness: AMSS row FULL + VS_VERSION_INFO row + NextOfAMSS row + AMSSexact census (stdlib only).

Basis quoted: scripts/test-wifilane100.py imported (lane100) for FILES, DOSAMSS_TEXT, uruns
(maximal UTF16>=4 runs), mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated:
neighbors = adjacent uruns file-order (whole-file U-run order); idx0 no prev. Gaps = start-offset
arithmetic (startdiff basis). Note: NextOfAMSS@0xb7028 (Resources) is next row of Task2 (recheck same row).
No audit doc. Binaries read-only.

Task6 fuzz: Random(0xA1), 12 cases cycling slices [0xb6fe8,0xb7028), [0xb9b3c,0xb9c06),
[0xb7018,0xb7028) of base, mut_region kinds i%7, scratch tmp/phase-wifilane101/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane101"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane100 = _load("test_wifilane100", "test-wifilane100.py")
lane10 = lane100.lane10
uruns, mut_region, classifier_sanity = lane100.uruns, lane100.mut_region, lane100.classifier_sanity
FILES, BS, DOSAMSS_TEXT = lane100.FILES, lane100.BS, lane100.DOSAMSS_TEXT
VERDICT = "WIFILANE101-AMSS3-VSVER101-FUZZ12-0VIOL"
AMSS101_NEIGH = ((0xb6fe8,DOSAMSS_TEXT),(0xb7028,"Resources"))
VS101_NEIGH = ((0xb9b3c,"win:Informational"),(0xb9c52,"StringFileInfo"))
AMSS_OFFS = [0x36ac8,0x46978,0xb7018]
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xA1, 12, 2.0, 45.0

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
    # Task1 DosDevicesAMSSStats recheck
    _i, _p, dc, _n = neigh(U, 0xb6fe8)
    assert (dc[0],dc[1],dc[2]) == (0xb6fe8,0xb7012,DOSAMSS_TEXT) and len(dc[2]) == 21, "DosDevicesAMSSStats == lane100 (drift headline)"
    print(f"TASK1 DosDevicesAMSSStats @{hex(dc[0])} len{len(dc[2])} MATCH")
    # Task2 AMSS row FULL
    ai, ap, ac, an = neigh(U, 0xb7018)
    assert (ac[0],ac[1],ac[2]) == (0xb7018,0xb7020,"AMSS") and len(ac[2]) == 4, "AMSS row text/len4 exact (drift headline)"
    assert (ap, an) == AMSS101_NEIGH, "AMSS prev/next exact (whole-file U-run order)"
    assert ap == (0xb6fe8,DOSAMSS_TEXT), "AMSS prev==DosDevicesAMSSStats@0xb6fe8 yes exact"
    assert len(an[1]) <= 60, "AMSS next <=60c"
    gap_a = an[0] - 0xb7018
    assert gap_a == 0x10 == 16, "gap AMSS-next 0x10(16B) exact"
    print(f"TASK2 AMSS {ac[2]!r} len4 prev@{hex(ap[0])} {ap[1]!r} prev==DosDevicesAMSSStats={'yes' if ap==(0xb6fe8,DOSAMSS_TEXT) else 'no'} "
          f"next@{hex(an[0])} {an[1][:60]!r} gap={hex(gap_a)}({gap_a}B)")
    # Task3 VS_VERSION_INFO row
    vi, vp, vc, vn = neigh(U, 0xb9bf6)
    assert (vc[0],vc[1],vc[2]) == (0xb9bf6,0xb9c14,"VS_VERSION_INFO") and len(vc[2]) == 15, "VS_VERSION_INFO row text/len15 exact (drift headline)"
    assert (vp, vn) == VS101_NEIGH, "VS_VERSION_INFO prev/next exact"
    assert vp == (0xb9b3c,"win:Informational"), "VS_VERSION_INFO prev==winInformational@0xb9b3c yes exact"
    assert len(vn[1]) <= 60, "VS_VERSION_INFO next <=60c"
    gap_v = vn[0] - 0xb9bf6
    assert gap_v == 0x5c == 92, "gap VS_VERSION_INFO-next 0x5c(92B) exact"
    print(f"TASK3 VS_VERSION_INFO {vc[2]!r} len15 prev@{hex(vp[0])} {vp[1]!r} prev==winInformational={'yes' if vp==(0xb9b3c,'win:Informational') else 'no'} "
          f"next@{hex(vn[0])} {vn[1][:60]!r} gap={hex(gap_v)}({gap_v}B)")
    # Task4 Next-of-AMSS row (same row @0xb7028, re-derived via Resources neighbours)
    ri, rp2, rc2, rn2 = neigh(U, 0xb7028)
    assert rp2 == (0xb7018,"AMSS"), "NextOfAMSS prev==AMSS@0xb7018 plainly actual (same row as Task2 next)"
    assert (rc2[0],rc2[1],rc2[2]) == (0xb7028,0xb703a,"Resources") and len(rc2[2]) == 9, "NextOfAMSS row @0xb7028 text/len9 exact"
    assert rn2 == (0xb7040,"BinaryPath"), "Resources next==BinaryPath (basis)"
    assert len(rc2[2]) <= 60, "NextOfAMSS text <=60c"
    gap_r = 0xb7028 - 0xb7018
    assert gap_r == 0x10 == 16, "gap NextOfAMSS-AMSS 0x10(16B) exact"
    print(f"TASK4 NextOfAMSS @{hex(rc2[0])} len9 {rc2[2]!r} prev@{hex(rp2[0])} {rp2[1]!r} prev==AMSS={'yes' if rp2==(0xb7018,'AMSS') else 'no'} gap={hex(gap_r)}({gap_r}B)")
    # Task5 AMSS exact-row census (exactly equal CS)
    aa = [(s,t) for s,e,t in U if t == "AMSS"]
    assert [s for s,_t in aa] == AMSS_OFFS and len(aa) == 3, "AMSS-exact x3 exact plainly actual (@0x36ac8,@0x46978,@0xb7018)"
    assert (0xb7018,"AMSS") in aa, "@0xb7018 membership yes"
    print(f"TASK5 AMSSexact-CS x{len(aa)} offsets={[hex(s) for s,_ in aa]} @b7018-membership={'yes' if (0xb7018,'AMSS') in aa else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-100)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("amss101", d[0xb6fe8:0xb7028]), ("vsver101", d[0xb9b3c:0xb9c06]), ("nextamss", d[0xb7018:0xb7028])]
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
    print(f"FUZZ-DONE seed=0xA1 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane101)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; DosDevicesAMSSStats no drift; AMSS next=Resources gap16; VS_VERSION_INFO next=StringFileInfo gap92; "
              f"NextOfAMSS@b7028 Resources gap16 prev=AMSS yes (same row); AMSSexactx3; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
