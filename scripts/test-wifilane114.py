#!/usr/bin/env python3
"""WIFILANE114 harness: _HID row FULL + Copyright row + NextOfHID row + _HID census (stdlib only).

Basis quoted: scripts/test-wifilane113.py imported (lane113) for FILES, COPYRIGHT_TEXT, uruns
(maximal UTF16>=4 runs), mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated:
neighbors = adjacent uruns file-order (whole-file U-run order); idx0 no prev. Gaps = start-offset
arithmetic (startdiff basis). Note: NextOfHID@0xb7258 (Mobile) is next row of Task2 (recheck same row).
No audit doc. Binaries read-only.

Task6 fuzz: Random(0xAE), 12 cases cycling slices [0xb7218,0xb7248), [0xb9dd6,0xb9e30),
[0xb7238,0xb7280) of base, mut_region kinds i%7, scratch tmp/phase-wifilane114/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane114"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane113 = _load("test_wifilane113", "test-wifilane113.py")
lane10 = lane113.lane10
uruns, mut_region, classifier_sanity = lane113.uruns, lane113.mut_region, lane113.classifier_sanity
FILES, BS, COPYRIGHT_TEXT = lane113.FILES, lane113.BS, lane113.COPYRIGHT_TEXT
VERDICT = "WIFILANE114-HID1-COPYRIGHT114-FUZZ12-0VIOL"
HID114_NEIGH = ((0xb7218,"WaitForD0Entry"),(0xb7258,"Mobile"))
COPY114_NEIGH = ((0xb9dd6,"LegalCopyright"),(0xb9e82,"OriginalFilename"))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xAE, 12, 2.0, 45.0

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
    # Task1 WaitForD0Entry recheck
    _i, _p, wc, _n = neigh(U, 0xb7218)
    assert (wc[0],wc[1],wc[2]) == (0xb7218,0xb7234,"WaitForD0Entry") and len(wc[2]) == 14, "WaitForD0Entry == lane113 (drift headline)"
    print(f"TASK1 WaitForD0Entry @{hex(wc[0])} len{len(wc[2])} MATCH")
    # Task2 _HID row FULL
    hi, hp, hc, hn = neigh(U, 0xb7238)
    assert (hc[0],hc[1],hc[2]) == (0xb7238,0xb7240,"_HID") and len(hc[2]) == 4, "_HID row text/len4 exact (drift headline)"
    assert (hp, hn) == HID114_NEIGH, "_HID prev/next exact (whole-file U-run order)"
    assert hp == (0xb7218,"WaitForD0Entry"), "_HID prev==WaitForD0Entry@0xb7218 yes exact"
    assert len(hn[1]) <= 60, "_HID next <=60c"
    gap_h = hn[0] - 0xb7238
    assert gap_h == 0x20 == 32, "gap _HID-next 0x20(32B) exact"
    print(f"TASK2 _HID {hc[2]!r} len4 prev@{hex(hp[0])} {hp[1]!r} prev==WaitForD0Entry={'yes' if hp==(0xb7218,'WaitForD0Entry') else 'no'} "
          f"next@{hex(hn[0])} {hn[1][:60]!r} gap={hex(gap_h)}({gap_h}B)")
    # Task3 Copyright row
    ci, cp, cc, cn = neigh(U, 0xb9df4)
    assert (cc[0],cc[1],cc[2]) == (0xb9df4,0xb9e7a,COPYRIGHT_TEXT) and len(cc[2]) == 67, "Copyright row text/len67 exact (drift headline)"
    assert (cp, cn) == COPY114_NEIGH, "Copyright prev/next exact"
    assert cp == (0xb9dd6,"LegalCopyright"), "Copyright prev==LegalCopyright@0xb9dd6 yes exact"
    assert len(cn[1]) <= 60, "Copyright next <=60c"
    gap_c = cn[0] - 0xb9df4
    assert gap_c == 0x8e == 142, "gap Copyright-next 0x8e(142B) exact"
    print(f"TASK3 Copyright {cc[2][:60]!r} len67 prev@{hex(cp[0])} {cp[1]!r} prev==LegalCopyright={'yes' if cp==(0xb9dd6,'LegalCopyright') else 'no'} "
          f"next@{hex(cn[0])} {cn[1][:60]!r} gap={hex(gap_c)}({gap_c}B)")
    # Task4 Next-of-_HID row (same row @0xb7258, re-derived via Mobile neighbours)
    mi, mp2, mc2, mn2 = neigh(U, 0xb7258)
    assert mp2 == (0xb7238,"_HID"), "NextOfHID prev==_HID@0xb7238 plainly actual (same row as Task2 next)"
    assert (mc2[0],mc2[1],mc2[2]) == (0xb7258,0xb7264,"Mobile") and len(mc2[2]) == 6, "NextOfHID row @0xb7258 text/len6 exact"
    assert mn2 == (0xb7268,"Desktop"), "Mobile next==Desktop (basis)"
    assert len(mc2[2]) <= 60, "NextOfHID text <=60c"
    gap_m = 0xb7258 - 0xb7238
    assert gap_m == 0x20 == 32, "gap NextOfHID-_HID 0x20(32B) exact"
    print(f"TASK4 NextOfHID @{hex(mc2[0])} len6 {mc2[2]!r} prev@{hex(mp2[0])} {mp2[1]!r} prev==_HID={'yes' if mp2==(0xb7238,'_HID') else 'no'} gap={hex(gap_m)}({gap_m}B)")
    # Task5 _HID census (containing CS)
    hh = [(s,t) for s,e,t in U if "_HID" in t]
    assert hh == [(0xb7238,"_HID")] and len(hh) == 1, "_HID-containing x1 exact plainly actual"
    assert (0xb7238,"_HID") in hh, "@0xb7238 membership yes"
    print(f"TASK5 _HID-CS x{len(hh)} @b7238-membership={'yes' if (0xb7238,'_HID') in hh else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-113)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("hid114", d[0xb7218:0xb7248]), ("copyright114", d[0xb9dd6:0xb9e30]), ("nexthid", d[0xb7238:0xb7280])]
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
    print(f"FUZZ-DONE seed=0xAE cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane114)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; WaitForD0Entry no drift; _HID next=Mobile gap32; Copyright next=OriginalFilename gap142; "
              f"NextOfHID@b7258 Mobile gap32 prev=_HID yes (same row); _HIDx1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
