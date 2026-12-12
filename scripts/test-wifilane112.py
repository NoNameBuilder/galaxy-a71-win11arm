#!/usr/bin/env python3
"""WIFILANE112 harness: _ADR row FULL + qcsubsys7180.sys row + NextOfADR row + _ADR census (stdlib only).

Basis quoted: scripts/test-wifilane111.py imported (lane111) for FILES, uruns (maximal UTF16>=4 runs),
mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated: neighbors = adjacent uruns file-order
(whole-file U-run order); idx0 no prev. Gaps = start-offset arithmetic (startdiff basis).
Note: NextOfADR@0xb7218 (WaitForD0Entry) is next row of Task2 (recheck same row). No audit doc. Binaries read-only.

Task6 fuzz: Random(0xAC), 12 cases cycling slices [0xb71f0,0xb7230), [0xb9d92,0xb9dc0),
[0xb7208,0xb7250) of base, mut_region kinds i%7, scratch tmp/phase-wifilane112/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane112"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane111 = _load("test_wifilane111", "test-wifilane111.py")
lane10 = lane111.lane10
uruns, mut_region, classifier_sanity = lane111.uruns, lane111.mut_region, lane111.classifier_sanity
FILES, BS = lane111.FILES, lane111.BS
VERDICT = "WIFILANE112-ADR1-SYS7180-FUZZ12-0VIOL"
ADR112_NEIGH = ((0xb71f0,"DeviceType"),(0xb7218,"WaitForD0Entry"))
SYS112_NEIGH = ((0xb9d92,"InternalName"),(0xb9dd6,"LegalCopyright"))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xAC, 12, 2.0, 45.0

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
    # Task1 DeviceType recheck
    _i, _p, dc, _n = neigh(U, 0xb71f0)
    assert (dc[0],dc[1],dc[2]) == (0xb71f0,0xb7204,"DeviceType") and len(dc[2]) == 10, "DeviceType == lane111 (drift headline)"
    print(f"TASK1 DeviceType @{hex(dc[0])} len{len(dc[2])} MATCH")
    # Task2 _ADR row FULL
    ai, ap, ac, an = neigh(U, 0xb7208)
    assert (ac[0],ac[1],ac[2]) == (0xb7208,0xb7210,"_ADR") and len(ac[2]) == 4, "_ADR row text/len4 exact (drift headline)"
    assert (ap, an) == ADR112_NEIGH, "_ADR prev/next exact (whole-file U-run order)"
    assert ap == (0xb71f0,"DeviceType"), "_ADR prev==DeviceType@0xb71f0 yes exact"
    assert len(an[1]) <= 60, "_ADR next <=60c"
    gap_a = an[0] - 0xb7208
    assert gap_a == 0x10 == 16, "gap _ADR-next 0x10(16B) exact"
    print(f"TASK2 _ADR {ac[2]!r} len4 prev@{hex(ap[0])} {ap[1]!r} prev==DeviceType={'yes' if ap==(0xb71f0,'DeviceType') else 'no'} "
          f"next@{hex(an[0])} {an[1][:60]!r} gap={hex(gap_a)}({gap_a}B)")
    # Task3 qcsubsys7180.sys row
    si, sp, sc, sn = neigh(U, 0xb9dac)
    assert (sc[0],sc[1],sc[2]) == (0xb9dac,0xb9dcc,"qcsubsys7180.sys") and len(sc[2]) == 16, "qcsubsys7180.sys row text/len16 exact (drift headline)"
    assert (sp, sn) == SYS112_NEIGH, "qcsubsys7180.sys prev/next exact"
    assert sp == (0xb9d92,"InternalName"), "qcsubsys7180.sys prev==InternalName@0xb9d92 yes exact"
    assert len(sn[1]) <= 60, "qcsubsys7180.sys next <=60c"
    gap_s = sn[0] - 0xb9dac
    assert gap_s == 0x2a == 42, "gap qcsubsys7180.sys-next 0x2a(42B) exact"
    print(f"TASK3 qcsubsys7180.sys {sc[2]!r} len16 prev@{hex(sp[0])} {sp[1]!r} prev==InternalName={'yes' if sp==(0xb9d92,'InternalName') else 'no'} "
          f"next@{hex(sn[0])} {sn[1][:60]!r} gap={hex(gap_s)}({gap_s}B)")
    # Task4 Next-of-_ADR row (same row @0xb7218, re-derived via WaitForD0Entry neighbours)
    wi, wp2, wc2, wn2 = neigh(U, 0xb7218)
    assert wp2 == (0xb7208,"_ADR"), "NextOfADR prev==_ADR@0xb7208 plainly actual (same row as Task2 next)"
    assert (wc2[0],wc2[1],wc2[2]) == (0xb7218,0xb7234,"WaitForD0Entry") and len(wc2[2]) == 14, "NextOfADR row @0xb7218 text/len14 exact"
    assert wn2 == (0xb7238,"_HID"), "WaitForD0Entry next==_HID (basis)"
    assert len(wc2[2]) <= 60, "NextOfADR text <=60c"
    gap_w = 0xb7218 - 0xb7208
    assert gap_w == 0x10 == 16, "gap NextOfADR-_ADR 0x10(16B) exact"
    print(f"TASK4 NextOfADR @{hex(wc2[0])} len14 {wc2[2]!r} prev@{hex(wp2[0])} {wp2[1]!r} prev==_ADR={'yes' if wp2==(0xb7208,'_ADR') else 'no'} gap={hex(gap_w)}({gap_w}B)")
    # Task5 _ADR census (containing CS)
    aa = [(s,t) for s,e,t in U if "_ADR" in t]
    assert aa == [(0xb7208,"_ADR")] and len(aa) == 1, "_ADR-containing x1 exact plainly actual"
    assert (0xb7208,"_ADR") in aa, "@0xb7208 membership yes"
    print(f"TASK5 _ADR-CS x{len(aa)} @b7208-membership={'yes' if (0xb7208,'_ADR') in aa else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-111)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("adr112", d[0xb71f0:0xb7230]), ("sys7180", d[0xb9d92:0xb9dc0]), ("nextadr", d[0xb7208:0xb7250])]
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
    print(f"FUZZ-DONE seed=0xAC cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane112)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; DeviceType no drift; _ADR next=WaitForD0Entry gap16; qcsubsys7180.sys next=LegalCopyright gap42; "
              f"NextOfADR@b7218 WaitForD0Entry gap16 prev=_ADR yes (same row); _ADRx1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
