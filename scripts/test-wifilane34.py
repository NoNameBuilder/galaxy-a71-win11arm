#!/usr/bin/env python3
"""WIFILANE34 harness: VLMT row + V_#Wa row + Local/local indexes (stdlib only).

Basis quoted: scripts/test-wifilane33.py imported (lane33) for FILES, REMOTE_NEIGH (Remote
prev/next tokens), LOCALCAP_NEIGH, uruns (maximal UTF16>=4 runs; index basis = 0-based
file-order position in uruns list, lane33 quoted), mut_region (fuzz9 kinds),
classifier_sanity, BS. Method stated: censuses = uruns CS substring / exact-text.
Neighbors = adjacent uruns file-order. No audit doc. Binaries read-only.

Task6 fuzz: Random(0x34), 12 cases cycling slices [0x36c00,0x36d50) and [0x42400,0x42500)
of base, mut_region kinds i%7, scratch tmp/phase-wifilane34/. Checks: readback, classifier
sanity, uruns bound n*8<=len, Remote-count bounded, elapsed<=2s, wall<=45s. Baseline
Remote-containing count 1 asserted (seed flips 1->2 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane34"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane33 = _load("test_wifilane33", "test-wifilane33.py")
lane10 = lane33.lane10
uruns, mut_region, classifier_sanity = lane33.uruns, lane33.mut_region, lane33.classifier_sanity
FILES, BS = lane33.FILES, lane33.BS
VERDICT = "WIFILANE34-VLMT1-IDX22-44-FUZZ12-0VIOL"
VLMT_NEIGH = ((0x36cf0,"Remote"),(0x36d18,"QMIDeviceName"))
VWA_NEIGH = ((0x423ea,"2+U3-"),(0x46978,"AMSS"))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x34, 12, 2.0, 45.0

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def neigh_idx(U, off):
    i = [j for j,(s,e,t) in enumerate(U) if s == off][0]
    return i, (U[i-1][0], U[i-1][2]), U[i], (U[i+1][0], U[i+1][2])

def check_census(expect_remote=1):
    datas = {}
    for label, rel, size, want, hit in FILES:
        p = ROOT / rel
        assert p.exists() and p.stat().st_size == size and sha(p) == want, f"{label} sha/size MATCH (drift headline)"
        print(f"SHA {label} size={size} sha256={want} MATCH")
        datas[label] = p.read_bytes()
    d = datas["base"]
    U = [(s,e,t) for s,e,_enc,t in uruns(d)]
    # Task1 Local/local recheck
    cap = [(s,t) for s,e,t in U if t == "Local"]
    low = [(s,t) for s,e,t in U if t == "local"]
    assert cap == [(0x36cc0,"Local")] and low == [(0x37618,"local")], "Local/local exact offsets recheck (drift headline)"
    print(f"TASK1 Local-cap@{hex(cap[0][0])} local-low@{hex(low[0][0])} MATCH")
    # Task2 VLMT row
    vi, vp, vc, vn = neigh_idx(U, 0x36d08)
    assert (vc[0],vc[1],vc[2]) == (0x36d08,0x36d10,"VLMT") and len(vc[2]) == 4, "VLMT row text/len4 exact (drift headline)"
    assert (vp, vn) == VLMT_NEIGH, "VLMT prev/next exact"
    assert vp == (0x36cf0,"Remote"), "VLMT prev==Remote@0x36cf0 yes exact"
    assert len(vn[1]) <= 60, "VLMT next <=60c"
    gap_v = vn[0] - 0x36d08
    assert gap_v == 0x10 == 16, "gap VLMT-next 0x10(16B) exact"
    print(f"TASK2 VLMT {vc[2]!r} len4 prev@{hex(vp[0])} {vp[1]!r} prev==Remote={'yes' if vp==(0x36cf0,'Remote') else 'no'} "
          f"next@{hex(vn[0])} {vn[1][:60]!r} gap={hex(gap_v)}({gap_v}B)")
    # Task3 VLMT census
    vcont = [(s,t) for s,e,t in U if "VLMT" in t]
    vex = [(s,t) for s,e,t in U if t == "VLMT"]
    assert vcont == [(0x36d08,"VLMT")] and len(vcont) == 1, "VLMT-containing x1 exact (candidate confirmed)"
    assert vex == [(0x36d08,"VLMT")] and len(vex) == 1, "VLMT-exact x1 exact"
    print(f"TASK3 VLMT-containing x{len(vcont)} exact-x{len(vex)}:")
    for s,t in vcont[:3]: print(f"  VLMT {hex(s)} len={len(t)} {t!r}")
    # Task4 V_#Wa row
    wi, wp, wc, wn = neigh_idx(U, 0x42486)
    assert (wc[0],wc[1],wc[2]) == (0x42486,0x42490,"V_#Wa") and len(wc[2]) == 5, "V_#Wa row text/len5 exact (drift headline)"
    assert (wp, wn) == VWA_NEIGH, "V_#Wa prev/next exact"
    assert wp == (0x423ea,"2+U3-"), "V_#Wa prev==2+U3-@0x423ea yes exact"
    assert len(wn[1]) <= 60, "V_#Wa next <=60c"
    gap_w = wn[0] - 0x42486
    assert gap_w == 0x44f2 == 17650, "gap Vwa-next(AMSS) 0x44f2(17650B) exact"
    print(f"TASK4 V_#Wa {wc[2]!r} len5 prev@{hex(wp[0])} {wp[1]!r} prev==2U3={'yes' if wp==(0x423ea,'2+U3-') else 'no'} "
          f"next@{hex(wn[0])} {wn[1][:60]!r} gap={hex(gap_w)}({gap_w}B)")
    # Task5 Local indexes (0-based uruns file-order, lane33 basis)
    ic = [j for j,(s,e,t) in enumerate(U) if s == 0x36cc0][0]
    il = [j for j,(s,e,t) in enumerate(U) if s == 0x37618][0]
    assert (ic, il) == (22, 44), "Local-cap idx22 / local-low idx44 exact (lane33 candidates confirmed)"
    assert il - ic == 22, "index-diff 22 exact"
    odiff = 0x37618 - 0x36cc0
    assert odiff == 2392 == 0x958, "offset-diff 2392 exact (lane33 recheck)"
    print(f"TASK5 Local-cap idx={ic} local-low idx={il} index-diff={il-ic} offset-diff={odiff}B({hex(odiff)})")
    # baseline Remote count (fuzz target)
    rem = [(s,t) for s,e,t in U if "Remote" in t]
    assert len(rem) == expect_remote, f"Remote-containing x{expect_remote} (seed mutates this)"
    assert rem == [(0x36cf0,"Remote")], "Remote-containing x1 exact (lane33)"
    print(f"  REMOTE-BASELINE x{len(rem)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("remote", d[0x36c00:0x36d50]), ("vwa", d[0x42400:0x42500])]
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
            nrem = sum(1 for _s,_e,_enc,t in U if "Remote" in t)
            assert 0 <= nrem <= len(U), "Remote slice count bounded"
            el = time.monotonic() - t0; maxt = max(maxt, el)
            assert el <= CASE_MAX_S, f"elapsed {el:.3f}s <=2s"
            print(f"FUZZ case={i:02d} slice={sname} kind={lane10.fuzz9.REGION_KINDS[kind]} len={len(data)} uruns={len(U)} remote={nrem} elapsed={el:.3f}s OK")
        except AssertionError as ex:
            violations.append(f"case-{i:02d}({sname}): AssertionError: {ex}")
            print(f"FUZZ case={i:02d} slice={sname} VIOLATION {ex}")
        except Exception as ex:
            violations.append(f"case-{i:02d}({sname}): {type(ex).__name__}: {ex}")
            print(f"FUZZ case={i:02d} slice={sname} VIOLATION {type(ex).__name__}: {ex}")
    wall = time.monotonic() - t_start
    print(f"FUZZ-DONE seed=0x34 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
    for v in violations: print(f"  VIOLATION {v}")
    assert wall <= WALL_MAX_S, f"wall {wall:.3f}s <=45s"
    assert violations == [], f"fuzz violations x{len(violations)} must be 0"
    return wall, maxt

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed-expectation.txt").write_text(f"{VERDICT}\nmutated Remote count 1->2\n")
            check_census(expect_remote=2)  # must FAIL
            print("FAIL unexpected: seed passed"); return 1
        datas = check_census()
        wall, maxt = run_fuzz(datas)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane34)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; VLMT next=QMIDeviceName gap16; VLMT cont1/exact1; "
              f"Vwa next=AMSS gap17650; idx22/44 diff22 off2392; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
