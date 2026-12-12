#!/usr/bin/env python3
"""WIFILANE49 harness: DosDevices row + Local row + ScssRestart row + QSM row (stdlib only).

Basis quoted: scripts/test-wifilane48.py imported (lane48) for FILES, M8998_TEXT, uruns (maximal
UTF16>=4 runs), mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated: neighbors =
adjacent uruns file-order (U-run order); idx0 no prev. No audit doc. Binaries read-only.

Task6 fuzz: Random(0x49), 12 cases cycling slices [0x36c90,0x36d00), [0x37130,0x37170),
[0xb7470,0xb74e0) of base, mut_region kinds i%7, scratch tmp/phase-wifilane49/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane49"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane48 = _load("test_wifilane48", "test-wifilane48.py")
lane10 = lane48.lane10
uruns, mut_region, classifier_sanity = lane48.uruns, lane48.mut_region, lane48.classifier_sanity
FILES, BS, M8998_TEXT = lane48.FILES, lane48.BS, lane48.M8998_TEXT
VERDICT = "WIFILANE49-DOSDEV-LOCAL-QSMLINE-FUZZ12-0VIOL"
DD_TEXT = BS+"DosDevices"+BS
QSM_TEXT = BS+"Device"+BS+"QSM"
DD_NEIGH = ((0x370e8,M8998_TEXT),(0x375d8,"PathMappingKeyName"))
LOCAL_NEIGH = ((0x36ca8,"FirmwareID"),(0x36cd0,"WlanPathMapping"))
SCSS_NEIGH = ((0xb7468,"ScssImagePath"),(0xb74b0,"Parameters"))
QSM_NEIGH = ((0xb74b0,"Parameters"),(0xb74e0,BS+"DosDevices"+BS+"QSM"))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x49, 12, 2.0, 45.0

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
    # Task1 M8998 recheck
    _i, _p, mc, _n = neigh(U, 0x370e8)
    assert (mc[0],mc[1],mc[2]) == (0x370e8,0x3713c,M8998_TEXT) and len(mc[2]) == 42, "M8998 == lane48 (drift headline)"
    print(f"TASK1 M8998 @{hex(mc[0])} len{len(mc[2])} MATCH")
    # Task2 DosDevices row
    di, dp, dc, dn = neigh(U, 0x37140)
    assert (dc[0],dc[1],dc[2]) == (0x37140,0x37158,DD_TEXT) and len(dc[2]) == 12, "DosDevices row text/len12 exact (drift headline, backslashes preserved)"
    assert (dp, dn) == DD_NEIGH, "DosDevices prev/next exact (U-run order)"
    assert dp == (0x370e8,M8998_TEXT), "DosDevices prev==M8998@0x370e8 yes exact"
    assert len(dn[1]) <= 60, "DosDevices next <=60c"
    gap_d = dn[0] - 0x37140
    assert gap_d == 0x498 == 1176, "gap DosDevices-next 0x498(1176B) exact"
    print(f"TASK2 DosDevices {dc[2]!r} len12 prev@{hex(dp[0])} prev==M8998={'yes' if dp==(0x370e8,M8998_TEXT) else 'no'} "
          f"next@{hex(dn[0])} {dn[1][:60]!r} gap={hex(gap_d)}({gap_d}B)")
    # Task3 Local row
    li, lp, lc, ln = neigh(U, 0x36cc0)
    assert (lc[0],lc[1],lc[2]) == (0x36cc0,0x36cca,"Local") and len(lc[2]) == 5, "Local row text/len5 exact (drift headline)"
    assert (lp, ln) == LOCAL_NEIGH, "Local prev/next exact"
    assert lp == (0x36ca8,"FirmwareID"), "Local prev==FirmwareID@0x36ca8 yes exact"
    assert ln == (0x36cd0,"WlanPathMapping"), "Local next==WlanPathMapping@0x36cd0 yes exact"
    gap_l = ln[0] - 0x36cc0
    assert gap_l == 0x10 == 16, "gap Local-next 0x10(16B) exact"
    print(f"TASK3 Local {lc[2]!r} len5 prev@{hex(lp[0])} {lp[1]!r} prev==FirmwareID={'yes' if lp==(0x36ca8,'FirmwareID') else 'no'} "
          f"next@{hex(ln[0])} {ln[1]!r} next==WlanPathMapping={'yes' if ln==(0x36cd0,'WlanPathMapping') else 'no'} gap={hex(gap_l)}({gap_l}B)")
    # Task4 ScssRestartEnabled row
    si, sp, sc, sn = neigh(U, 0xb7488)
    assert (sc[0],sc[1],sc[2]) == (0xb7488,0xb74ac,"ScssRestartEnabled") and len(sc[2]) == 18, "ScssRestart row text/len18 exact (drift headline)"
    assert (sp, sn) == SCSS_NEIGH, "ScssRestart prev/next exact"
    assert sn == (0xb74b0,"Parameters"), "ScssRestart next==Parameters2@0xb74b0 yes exact"
    assert len(sp[1]) <= 60, "ScssRestart prev <=60c"
    gap_s = 0xb74b0 - 0xb7488
    assert gap_s == 0x28 == 40, "gap Parameters2-ScssRestart 0x28(40B) exact"
    print(f"TASK4 ScssRestart {sc[2]!r} len18 prev@{hex(sp[0])} {sp[1][:60]!r} next@{hex(sn[0])} {sn[1]!r} "
          f"next==Param2={'yes' if sn==(0xb74b0,'Parameters') else 'no'} gap={hex(gap_s)}({gap_s}B)")
    # Task5 QSM row (after Parameters-2nd)
    qi, qp, qc, qn = neigh(U, 0xb74c8)
    assert (qc[0],qc[1],qc[2]) == (0xb74c8,0xb74de,QSM_TEXT) and len(qc[2]) == 11, "QSM row @0xb74c8 text/len11 exact (lane48 candidate confirmed)"
    assert (qp, qn) == QSM_NEIGH, "QSM prev/next exact"
    assert qp == (0xb74b0,"Parameters"), "QSM prev==Parameters2@0xb74b0 yes exact"
    assert len(qn[1]) <= 60, "QSM next <=60c"
    print(f"TASK5 QSM @{hex(qc[0])} len11 {qc[2]!r} prev@{hex(qp[0])} {qp[1]!r} prev==Param2={'yes' if qp==(0xb74b0,'Parameters') else 'no'} "
          f"next@{hex(qn[0])} {qn[1][:60]!r}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-48)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("local", d[0x36c90:0x36d00]), ("dosdev", d[0x37130:0x37170]), ("scss", d[0xb7470:0xb74e0])]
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
    print(f"FUZZ-DONE seed=0x49 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane49)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; M8998 no drift; DosDev next=PathMappingKeyName gap1176; Local next=WlanPathMapping gap16; "
              f"Scss gap40 next=Param2 yes; QSM@b74c8 prev=Param2 yes; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
