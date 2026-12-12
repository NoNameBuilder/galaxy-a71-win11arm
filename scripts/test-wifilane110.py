#!/usr/bin/env python3
"""WIFILANE110 harness: _UID row FULL + version-number row + NextOfUID row + _UID census (stdlib only).

Basis quoted: scripts/test-wifilane109.py imported (lane109) for FILES, uruns (maximal UTF16>=4 runs),
mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated: neighbors = adjacent uruns file-order
(whole-file U-run order); idx0 no prev. Gaps = start-offset arithmetic (startdiff basis).
Note: NextOfUID@0xb71f0 (DeviceType) is next row of Task2 (recheck same row). No audit doc. Binaries read-only.

Task6 fuzz: Random(0xAA), 12 cases cycling slices [0xb71b8,0xb71f0), [0xb9d56,0xb9d90),
[0xb71e0,0xb7220) of base, mut_region kinds i%7, scratch tmp/phase-wifilane110/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane110"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane109 = _load("test_wifilane109", "test-wifilane109.py")
lane10 = lane109.lane10
uruns, mut_region, classifier_sanity = lane109.uruns, lane109.mut_region, lane109.classifier_sanity
FILES, BS = lane109.FILES, lane109.BS
VERDICT = "WIFILANE110-UID1-VERNUM110-FUZZ12-0VIOL"
UID110_NEIGH = ((0xb71b8,"SurpriseRemovePD"),(0xb71f0,"DeviceType"))
VER110_NEIGH = ((0xb9d56,"FileVersion"),(0xb9d92,"InternalName"))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xAA, 12, 2.0, 45.0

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
    # Task1 SurpriseRemovePD recheck
    _i, _p, sc, _n = neigh(U, 0xb71b8)
    assert (sc[0],sc[1],sc[2]) == (0xb71b8,0xb71d8,"SurpriseRemovePD") and len(sc[2]) == 16, "SurpriseRemovePD == lane109 (drift headline)"
    print(f"TASK1 SurpriseRemovePD @{hex(sc[0])} len{len(sc[2])} MATCH")
    # Task2 _UID row FULL
    ui, up, uc, un = neigh(U, 0xb71e0)
    assert (uc[0],uc[1],uc[2]) == (0xb71e0,0xb71e8,"_UID") and len(uc[2]) == 4, "_UID row text/len4 exact (drift headline)"
    assert (up, un) == UID110_NEIGH, "_UID prev/next exact (whole-file U-run order)"
    assert up == (0xb71b8,"SurpriseRemovePD"), "_UID prev==SurpriseRemovePD@0xb71b8 yes exact"
    assert len(un[1]) <= 60, "_UID next <=60c"
    gap_u = un[0] - 0xb71e0
    assert gap_u == 0x10 == 16, "gap _UID-next 0x10(16B) exact"
    print(f"TASK2 _UID {uc[2]!r} len4 prev@{hex(up[0])} {up[1]!r} prev==SurpriseRemovePD={'yes' if up==(0xb71b8,'SurpriseRemovePD') else 'no'} "
          f"next@{hex(un[0])} {un[1][:60]!r} gap={hex(gap_u)}({gap_u}B)")
    # Task3 version-number row
    vi, vp, vc, vn = neigh(U, 0xb9d70)
    assert (vc[0],vc[1],vc[2]) == (0xb9d70,0xb9d8a,"1.0.1020.0000") and len(vc[2]) == 13, "VersionNumber row text/len13 exact (drift headline)"
    assert (vp, vn) == VER110_NEIGH, "VersionNumber prev/next exact"
    assert vp == (0xb9d56,"FileVersion"), "VersionNumber prev==FileVersion@0xb9d56 yes exact"
    assert len(vn[1]) <= 60, "VersionNumber next <=60c"
    gap_v = vn[0] - 0xb9d70
    assert gap_v == 0x22 == 34, "gap VersionNumber-next 0x22(34B) exact"
    print(f"TASK3 VersionNumber {vc[2]!r} len13 prev@{hex(vp[0])} {vp[1]!r} prev==FileVersion={'yes' if vp==(0xb9d56,'FileVersion') else 'no'} "
          f"next@{hex(vn[0])} {vn[1][:60]!r} gap={hex(gap_v)}({gap_v}B)")
    # Task4 Next-of-_UID row (same row @0xb71f0, re-derived via DeviceType neighbours)
    di, dp2, dc2, dn2 = neigh(U, 0xb71f0)
    assert dp2 == (0xb71e0,"_UID"), "NextOfUID prev==_UID@0xb71e0 plainly actual (same row as Task2 next)"
    assert (dc2[0],dc2[1],dc2[2]) == (0xb71f0,0xb7204,"DeviceType") and len(dc2[2]) == 10, "NextOfUID row @0xb71f0 text/len10 exact"
    assert dn2 == (0xb7208,"_ADR"), "DeviceType next==_ADR (basis)"
    assert len(dc2[2]) <= 60, "NextOfUID text <=60c"
    gap_d = 0xb71f0 - 0xb71e0
    assert gap_d == 0x10 == 16, "gap NextOfUID-_UID 0x10(16B) exact"
    print(f"TASK4 NextOfUID @{hex(dc2[0])} len10 {dc2[2]!r} prev@{hex(dp2[0])} {dp2[1]!r} prev==_UID={'yes' if dp2==(0xb71e0,'_UID') else 'no'} gap={hex(gap_d)}({gap_d}B)")
    # Task5 _UID census (containing CS)
    uu = [(s,t) for s,e,t in U if "_UID" in t]
    assert uu == [(0xb71e0,"_UID")] and len(uu) == 1, "_UID-containing x1 exact plainly actual"
    assert (0xb71e0,"_UID") in uu, "@0xb71e0 membership yes"
    print(f"TASK5 _UID-CS x{len(uu)} @b71e0-membership={'yes' if (0xb71e0,'_UID') in uu else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-109)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("uid110", d[0xb71b8:0xb71f0]), ("vernum110", d[0xb9d56:0xb9d90]), ("nextuid", d[0xb71e0:0xb7220])]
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
    print(f"FUZZ-DONE seed=0xAA cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane110)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; SurpriseRemovePD no drift; _UID next=DeviceType gap16; VersionNumber next=InternalName gap34; "
              f"NextOfUID@b71f0 DeviceType gap16 prev=_UID yes (same row); _UIDx1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
