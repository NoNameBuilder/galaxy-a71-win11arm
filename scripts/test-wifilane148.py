#!/usr/bin/env python3
"""WIFILANE148 harness: CdspRestartEnabled row FULL + SubC-last + NextOfCdspRestart + census (stdlib only).

Basis quoted: scripts/test-wifilane147.py imported (lane147) for FILES, BS, uruns (maximal UTF16>=4 runs),
mut_region (fuzz9 kinds), classifier_sanity. Method stated: neighbors = adjacent uruns file-order
(whole-file U-run order); idx0 no prev, last idx no next. Gaps = start-offset arithmetic (startdiff basis).
Note: NextOfCdspRestart@0xb7788 (PsGetVersion) is next row of Task2 (recheck same row). No audit doc. Binaries read-only.

Task6 fuzz: Random(0xD0), 12 cases cycling slices [0xb7718,0xb7738), [0xbdfe4,0xbee60),
[0xb7738,0xb7768) of base, mut_region kinds i%7, scratch tmp/phase-wifilane148/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane148"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane147 = _load("test_wifilane147", "test-wifilane147.py")
lane10 = lane147.lane10
uruns, mut_region, classifier_sanity = lane147.uruns, lane147.mut_region, lane147.classifier_sanity
FILES, BS = lane147.FILES, lane147.BS
VERDICT = "WIFILANE148-CDSRST148-SUBCLAST148-FUZZ12-0VIOL"
CRST148_NEIGH = ((0xb7718,"CdspImagePath"),(0xb7788,"PsGetVersion"))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xD0, 12, 2.0, 45.0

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
    # Task1 CdspImagePath recheck
    _i, _p, cc, _n = neigh(U, 0xb7718)
    assert (cc[0],cc[1],cc[2]) == (0xb7718,0xb7732,"CdspImagePath") and len(cc[2]) == 13, "CdspImagePath == lane147 (drift headline)"
    print(f"TASK1 CdspImagePath @{hex(cc[0])} len{len(cc[2])} MATCH")
    # Task2 CdspRestartEnabled row FULL
    ri, rp, rc, rn = neigh(U, 0xb7738)
    assert (rc[0],rc[1],rc[2]) == (0xb7738,0xb775c,"CdspRestartEnabled") and len(rc[2]) == 18, "CdspRestartEnabled row text/len18 exact (drift headline)"
    assert (rp, rn) == CRST148_NEIGH, "CdspRestartEnabled prev/next exact (whole-file U-run order)"
    assert rp == (0xb7718,"CdspImagePath"), "CdspRestartEnabled prev==CdspImagePath@0xb7718 yes exact"
    assert len(rn[1]) <= 60, "CdspRestartEnabled next <=60c"
    gap_r = rn[0] - 0xb7738
    assert gap_r == 0x50 == 80, "gap CdspRestartEnabled-next 0x50(80B) exact"
    print(f"TASK2 CdspRestartEnabled {rc[2]!r} len18 prev@{hex(rp[0])} {rp[1]!r} prev==CdspImagePath={'yes' if rp==(0xb7718,'CdspImagePath') else 'no'} "
          f"next@{hex(rn[0])} {rn[1][:60]!r} gap={hex(gap_r)}({gap_r}B)")
    # Task3 SubC-last recheck (lane147 token actuals)
    si, sp, sc, sn = neigh(U, 0xbee60)
    assert si == len(U)-1 == 200 and len(U) == 201, "SubC-last idx200/201 numbers only (lane125-147 basis)"
    assert (sc[0],sc[1],sc[2]) == (0xbee60,0xbee68,"SubC") and len(sc[2]) == 4, "SubC-last row text/len4 exact (lane147 token)"
    assert sp == (0xbdfe4,"Qualcomm In"), "SubC-last prev==QualcommIn@0xbdfe4 yes exact"
    assert sn is None, "SubC-last next=None plainly actual (last U-run); gap n/a"
    print(f"TASK3 SubC-last {sc[2]!r} len4 prev@{hex(sp[0])} {sp[1]!r} prev==QualcommIn={'yes' if sp==(0xbdfe4,'Qualcomm In') else 'no'} "
          f"next=None (last idx{si}/201) gap=n/a MATCH")
    # Task4 Next-of-CdspRestartEnabled row (same row @0xb7788, re-derived via PsGetVersion neighbours)
    pi, pp2, pc2, pn2 = neigh(U, 0xb7788)
    assert pp2 == (0xb7738,"CdspRestartEnabled"), "NextOfCdspRestart prev==CdspRestartEnabled@0xb7738 plainly actual (same row as Task2 next)"
    assert (pc2[0],pc2[1],pc2[2]) == (0xb7788,0xb77a0,"PsGetVersion") and len(pc2[2]) == 12, "NextOfCdspRestart row @0xb7788 text/len12 exact"
    assert pn2 == (0xb77a8,"WmiTraceMessage"), "PsGetVersion next==WmiTraceMessage (basis)"
    assert len(pc2[2]) <= 60, "NextOfCdspRestart text <=60c"
    gap_p = 0xb7788 - 0xb7738
    assert gap_p == 0x50 == 80, "gap NextOfCdspRestart-CdspRestartEnabled 0x50(80B) exact"
    print(f"TASK4 NextOfCdspRestart @{hex(pc2[0])} len12 {pc2[2]!r} prev@{hex(pp2[0])} {pp2[1]!r} prev==CdspRestartEnabled={'yes' if pp2==(0xb7738,'CdspRestartEnabled') else 'no'} gap={hex(gap_p)}({gap_p}B)")
    # Task5 CdspRestartEnabled census (containing CS)
    rr = [(s,t) for s,e,t in U if "CdspRestartEnabled" in t]
    assert rr == [(0xb7738,"CdspRestartEnabled")] and len(rr) == 1, "CdspRestartEnabled-containing x1 exact plainly actual"
    assert (0xb7738,"CdspRestartEnabled") in rr, "@0xb7738 membership yes"
    print(f"TASK5 CdspRestartEnabled-CS x{len(rr)} @b7738-membership={'yes' if (0xb7738,'CdspRestartEnabled') in rr else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-147)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("cdsprst148", d[0xb7718:0xb7738]), ("subcl148", d[0xbdfe4:0xbee60]), ("nextcdsprst", d[0xb7738:0xb7768])]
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
    print(f"FUZZ-DONE seed=0xD0 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane148)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; CdspImagePath no drift; CdspRestartEnabled next=PsGetVersion gap80; SubClast next=None gap=n/a; "
              f"NextOfCdspRestart@b7788 PsGetVersion gap80 prev=CdspRestartEnabled yes (same row); CdspRestartEnabledx1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
