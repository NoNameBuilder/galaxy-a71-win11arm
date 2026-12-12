#!/usr/bin/env python3
"""WIFILANE115 harness: Mobile row FULL + OriginalFilename row + NextOfMobile row + Mobile census (stdlib only).

Basis quoted: scripts/test-wifilane114.py imported (lane114) for FILES, COPYRIGHT_TEXT, uruns
(maximal UTF16>=4 runs), mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated:
neighbors = adjacent uruns file-order (whole-file U-run order); idx0 no prev. Gaps = start-offset
arithmetic (startdiff basis). Note: NextOfMobile@0xb7268 (Desktop) is next row of Task2 (recheck same row).
No audit doc. Binaries read-only.

Task6 fuzz: Random(0xAF), 12 cases cycling slices [0xb7238,0xb7258), [0xb9df4,0xb9ea2),
[0xb7258,0xb7288) of base, mut_region kinds i%7, scratch tmp/phase-wifilane115/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane115"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane114 = _load("test_wifilane114", "test-wifilane114.py")
lane10 = lane114.lane10
uruns, mut_region, classifier_sanity = lane114.uruns, lane114.mut_region, lane114.classifier_sanity
FILES, BS, COPYRIGHT_TEXT = lane114.FILES, lane114.BS, lane114.COPYRIGHT_TEXT
VERDICT = "WIFILANE115-MOBILE1-ORIGFN115-FUZZ12-0VIOL"
MOB115_NEIGH = ((0xb7238,"_HID"),(0xb7268,"Desktop"))
OF115_NEIGH = ((0xb9df4,COPYRIGHT_TEXT),(0xb9ea4,"qcsubsys7180.sys"))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xAF, 12, 2.0, 45.0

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
    # Task1 _HID recheck
    _i, _p, hc, _n = neigh(U, 0xb7238)
    assert (hc[0],hc[1],hc[2]) == (0xb7238,0xb7240,"_HID") and len(hc[2]) == 4, "_HID == lane114 (drift headline)"
    print(f"TASK1 _HID @{hex(hc[0])} len{len(hc[2])} MATCH")
    # Task2 Mobile row FULL
    mi, mp, mc, mn = neigh(U, 0xb7258)
    assert (mc[0],mc[1],mc[2]) == (0xb7258,0xb7264,"Mobile") and len(mc[2]) == 6, "Mobile row text/len6 exact (drift headline)"
    assert (mp, mn) == MOB115_NEIGH, "Mobile prev/next exact (whole-file U-run order)"
    assert mp == (0xb7238,"_HID"), "Mobile prev==_HID@0xb7238 yes exact"
    assert len(mn[1]) <= 60, "Mobile next <=60c"
    gap_m = mn[0] - 0xb7258
    assert gap_m == 0x10 == 16, "gap Mobile-next 0x10(16B) exact"
    print(f"TASK2 Mobile {mc[2]!r} len6 prev@{hex(mp[0])} {mp[1]!r} prev==_HID={'yes' if mp==(0xb7238,'_HID') else 'no'} "
          f"next@{hex(mn[0])} {mn[1][:60]!r} gap={hex(gap_m)}({gap_m}B)")
    # Task3 OriginalFilename row
    oi, op, oc, on = neigh(U, 0xb9e82)
    assert (oc[0],oc[1],oc[2]) == (0xb9e82,0xb9ea2,"OriginalFilename") and len(oc[2]) == 16, "OriginalFilename row text/len16 exact (drift headline)"
    assert (op, on) == OF115_NEIGH, "OriginalFilename prev/next exact"
    assert op == (0xb9df4,COPYRIGHT_TEXT), "OriginalFilename prev==Copyright@0xb9df4 yes exact"
    assert len(on[1]) <= 60, "OriginalFilename next <=60c"
    gap_o = on[0] - 0xb9e82
    assert gap_o == 0x22 == 34, "gap OriginalFilename-next 0x22(34B) exact"
    print(f"TASK3 OriginalFilename {oc[2]!r} len16 prev@{hex(op[0])} {op[1][:60]!r} prev==Copyright={'yes' if op==(0xb9df4,COPYRIGHT_TEXT) else 'no'} "
          f"next@{hex(on[0])} {on[1][:60]!r} gap={hex(gap_o)}({gap_o}B)")
    # Task4 Next-of-Mobile row (same row @0xb7268, re-derived via Desktop neighbours)
    di, dp2, dc2, dn2 = neigh(U, 0xb7268)
    assert dp2 == (0xb7258,"Mobile"), "NextOfMobile prev==Mobile@0xb7258 plainly actual (same row as Task2 next)"
    assert (dc2[0],dc2[1],dc2[2]) == (0xb7268,0xb7276,"Desktop") and len(dc2[2]) == 7, "NextOfMobile row @0xb7268 text/len7 exact"
    assert dn2 == (0xb7280,BS+"VEN_"), "Desktop next==\\VEN_ (basis)"
    assert len(dc2[2]) <= 60, "NextOfMobile text <=60c"
    gap_d = 0xb7268 - 0xb7258
    assert gap_d == 0x10 == 16, "gap NextOfMobile-Mobile 0x10(16B) exact"
    print(f"TASK4 NextOfMobile @{hex(dc2[0])} len7 {dc2[2]!r} prev@{hex(dp2[0])} {dp2[1]!r} prev==Mobile={'yes' if dp2==(0xb7258,'Mobile') else 'no'} gap={hex(gap_d)}({gap_d}B)")
    # Task5 Mobile census (containing CS)
    mm = [(s,t) for s,e,t in U if "Mobile" in t]
    assert mm == [(0xb7258,"Mobile")] and len(mm) == 1, "Mobile-containing x1 exact (candidate x1 confirmed)"
    assert (0xb7258,"Mobile") in mm, "@0xb7258 membership yes"
    print(f"TASK5 Mobile-CS x{len(mm)} @b7258-membership={'yes' if (0xb7258,'Mobile') in mm else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-114)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("mobile115", d[0xb7238:0xb7258]), ("origfn115", d[0xb9df4:0xb9ea2]), ("nextmobile", d[0xb7258:0xb7288])]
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
    print(f"FUZZ-DONE seed=0xAF cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane115)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; _HID no drift; Mobile next=Desktop gap16; OriginalFilename next=qcsubsys7180.sys gap34; "
              f"NextOfMobile@b7268 Desktop gap16 prev=Mobile yes (same row); Mobilex1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
