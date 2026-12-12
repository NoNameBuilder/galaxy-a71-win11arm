#!/usr/bin/env python3
"""WIFILANE36 harness: NumChildren row+census + AMSS_MPTM row + AMSS-containing (stdlib only).

Basis quoted: scripts/test-wifilane35.py imported (lane35) for FILES, uruns (maximal UTF16>=4
runs), mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated: censuses = uruns CS
substring; neighbors = adjacent uruns file-order (U-run order). No audit doc. Binaries read-only.

Task6 fuzz: Random(0x36), 12 cases cycling slices [0x36d00,0x36e00) and [0x46900,0x46a00)
of base, mut_region kinds i%7, scratch tmp/phase-wifilane36/. Checks: readback, classifier
sanity, uruns bound n*8<=len, QMI-count bounded, elapsed<=2s, wall<=45s. Baseline
QMI-containing count 1 asserted (seed flips 1->2 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane36"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane35 = _load("test_wifilane35", "test-wifilane35.py")
lane10 = lane35.lane10
uruns, mut_region, classifier_sanity = lane35.uruns, lane35.mut_region, lane35.classifier_sanity
FILES, BS = lane35.FILES, lane35.BS
VERDICT = "WIFILANE36-NUMCHILD1-AMSSCONT9-FUZZ12-0VIOL"
NUM_NEIGH = ((0x36d18,"QMIDeviceName"),(0x36e18,"pd_dump_wlan_process.*.elf"))
MPTM_NEIGH = ((0x46978,"AMSS"),(0x46aa0,"DIAG"))
AMSS_CONT = [(0x36ac8,"AMSS"),(0x36ae8,"AMSSIgnoreWdogEnabled"),(0x46978,"AMSS"),(0x46988,"AMSS_MPTM"),
 (0xb6fc0,BS+"Device"+BS+"AMSSStats"),(0xb6fe8,BS+"DosDevices"+BS+"AMSSStats"),(0xb7018,"AMSS"),
 (0xb72c8,"AMSS Bus 0"),(0xb72e0,"AMSS_Child%02u")]
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x36, 12, 2.0, 45.0

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def neigh(U, off):
    i = [j for j,(s,e,t) in enumerate(U) if s == off][0]
    return (U[i-1][0], U[i-1][2]), U[i], (U[i+1][0], U[i+1][2])

def check_census(expect_qmi=1):
    datas = {}
    for label, rel, size, want, hit in FILES:
        p = ROOT / rel
        assert p.exists() and p.stat().st_size == size and sha(p) == want, f"{label} sha/size MATCH (drift headline)"
        print(f"SHA {label} size={size} sha256={want} MATCH")
        datas[label] = p.read_bytes()
    d = datas["base"]
    U = [(s,e,t) for s,e,_enc,t in uruns(d)]
    # Task1 QMIDeviceName recheck
    _p, qc, _n = neigh(U, 0x36d18)
    assert (qc[0],qc[1],qc[2]) == (0x36d18,0x36d32,"QMIDeviceName") and len(qc[2]) == 13, "QMIDeviceName == lane35 (drift headline)"
    print(f"TASK1 QMIDeviceName @{hex(qc[0])} len{len(qc[2])} MATCH")
    # Task2 NumChildren row
    np_, nc, nn = neigh(U, 0x36d40)
    assert (nc[0],nc[1],nc[2]) == (0x36d40,0x36d56,"NumChildren") and len(nc[2]) == 11, "NumChildren row text/len11 exact (drift headline)"
    assert (np_, nn) == NUM_NEIGH, "NumChildren prev/next exact"
    assert np_ == (0x36d18,"QMIDeviceName"), "NumChildren prev==QMIDeviceName@0x36d18 yes exact"
    assert len(nn[1]) <= 60, "NumChildren next <=60c"
    gap_n = nn[0] - 0x36d40
    assert gap_n == 0xd8 == 216, "gap NumChildren-next 0xd8(216B) exact"
    print(f"TASK2 NumChildren {nc[2]!r} len11 prev@{hex(np_[0])} {np_[1]!r} prev==QMI={'yes' if np_==(0x36d18,'QMIDeviceName') else 'no'} "
          f"next@{hex(nn[0])} {nn[1][:60]!r} gap={hex(gap_n)}({gap_n}B)")
    # Task3 NumChildren/Children census
    ncc = [(s,t) for s,e,t in U if "NumChildren" in t]
    ch = [(s,t) for s,e,t in U if "Children" in t]
    assert ncc == [(0x36d40,"NumChildren")] and len(ncc) == 1, "NumChildren-containing x1 exact (candidate confirmed)"
    assert ch == [(0x36d40,"NumChildren")] and len(ch) == 1, "Children-containing x1 exact plainly"
    print(f"TASK3 NumChildren x{len(ncc)} Children-containing x{len(ch)}:")
    for s,t in ncc[:3]: print(f"  NUMCHILD {hex(s)} len={len(t)} {t!r}")
    # Task4 AMSS_MPTM row
    mp, mc, mn = neigh(U, 0x46988)
    assert (mc[0],mc[1],mc[2]) == (0x46988,0x4699a,"AMSS_MPTM") and len(mc[2]) == 9, "AMSS_MPTM row text/len9 exact (drift headline)"
    assert (mp, mn) == MPTM_NEIGH, "AMSS_MPTM prev/next exact (U-run order)"
    assert mp == (0x46978,"AMSS"), "AMSS_MPTM prev==AMSS@0x46978 yes exact"
    assert len(mn[1]) <= 60, "AMSS_MPTM next <=60c"
    gap_m = mn[0] - 0x46988
    assert gap_m == 0x118 == 280, "gap MPTM-next 0x118(280B) exact"
    print(f"TASK4 AMSS_MPTM {mc[2]!r} len9 prev@{hex(mp[0])} {mp[1]!r} prev==AMSS={'yes' if mp==(0x46978,'AMSS') else 'no'} "
          f"next@{hex(mn[0])} {mn[1][:60]!r} gap={hex(gap_m)}({gap_m}B)")
    # Task5 AMSS-containing census
    ac = [(s,t) for s,e,t in U if "AMSS" in t]
    assert ac == AMSS_CONT and len(ac) == 9, "AMSS-containing x9 exact plainly (expect>=4 actual 9)"
    aex = [s for s,t in ac if t == "AMSS"]
    assert aex == [0x36ac8,0x46978,0xb7018] and len(aex) == 3, "AMSS-exact subset x3 of containing x9 (numbers only)"
    print(f"TASK5 AMSS-containing x{len(ac)} (exact-subset x{len(aex)} { [hex(s) for s in aex] }) texts<=6:")
    for s,t in ac[:6]: print(f"  AMSSCONT {hex(s)} len={len(t)} {t!r}")
    print(f"  AMSSCONT-UNQUOTED offsets={[hex(s) for s,_ in ac[6:]]} (cap6)")
    # baseline QMI count
    qq = [(s,t) for s,e,t in U if "QMI" in t]
    assert len(qq) == expect_qmi, f"QMI-containing x{expect_qmi} (seed mutates this)"
    assert qq == [(0x36d18,"QMIDeviceName")], "QMI-containing x1 exact (lane35)"
    print(f"  QMI-BASELINE x{len(qq)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("qmi", d[0x36d00:0x36e00]), ("mptm", d[0x46900:0x46a00])]
    for i in range(N_FUZZ):
        sname, orig = slices[i % 2]; kind = i % 7; t0 = time.monotonic()
        try:
            mutated = mut_region(orig, rng, kind)
            path = TMP / f"fuzz-case-{i:02d}.bin"; path.write_bytes(mutated)
            data = path.read_bytes()
            assert data == mutated, "scratch readback == mutated copy"
            classifier_sanity(data)
            U = uruns(data)
            assert len(U)*8 <= len(data), "uruns count bounded n*8<=len"
            nq = sum(1 for _s,_e,_enc,t in U if "QMI" in t)
            assert 0 <= nq <= len(U), "QMI slice count bounded"
            el = time.monotonic() - t0; maxt = max(maxt, el)
            assert el <= CASE_MAX_S, f"elapsed {el:.3f}s <=2s"
            print(f"FUZZ case={i:02d} slice={sname} kind={lane10.fuzz9.REGION_KINDS[kind]} len={len(data)} uruns={len(U)} qmi={nq} elapsed={el:.3f}s OK")
        except AssertionError as ex:
            violations.append(f"case-{i:02d}({sname}): AssertionError: {ex}")
            print(f"FUZZ case={i:02d} slice={sname} VIOLATION {ex}")
        except Exception as ex:
            violations.append(f"case-{i:02d}({sname}): {type(ex).__name__}: {ex}")
            print(f"FUZZ case={i:02d} slice={sname} VIOLATION {type(ex).__name__}: {ex}")
    wall = time.monotonic() - t_start
    print(f"FUZZ-DONE seed=0x36 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
    for v in violations: print(f"  VIOLATION {v}")
    assert wall <= WALL_MAX_S, f"wall {wall:.3f}s <=45s"
    assert violations == [], f"fuzz violations x{len(violations)} must be 0"
    return wall, maxt

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed-expectation.txt").write_text(f"{VERDICT}\nmutated QMI count 1->2\n")
            check_census(expect_qmi=2)  # must FAIL
            print("FAIL unexpected: seed passed"); return 1
        datas = check_census()
        wall, maxt = run_fuzz(datas)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane36)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; QMI no drift; NumChild next=pd_dump_wlan gap216; Num1/Child1; "
              f"MPTM next=DIAG gap280; AMSScont9/exact3; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
