#!/usr/bin/env python3
"""WIFILANE127 harness: hex64 row FULL + SubC-last recheck + NextOfHex row + hexprefix census (stdlib only).

Basis quoted: scripts/test-wifilane126.py imported (lane126) for FILES, uruns (maximal UTF16>=4 runs),
mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated: neighbors = adjacent uruns file-order
(whole-file U-run order); idx0 no prev, last idx no next. Gaps = start-offset arithmetic (startdiff basis).
Note: NextOfHex@0xb7400 (RPEC) is next row of Task2 (recheck same row). No audit doc. Binaries read-only.

Task6 fuzz: Random(0xBB), 12 cases cycling slices [0xb7330,0xb7378), [0xbdfe4,0xbee60),
[0xb7378,0xb73a8) of base, mut_region kinds i%7, scratch tmp/phase-wifilane127/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane127"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane126 = _load("test_wifilane126", "test-wifilane126.py")
lane10 = lane126.lane10
uruns, mut_region, classifier_sanity = lane126.uruns, lane126.mut_region, lane126.classifier_sanity
FILES, BS = lane126.FILES, lane126.BS
VERDICT = "WIFILANE127-HEX64-1-SUBCLAST127-FUZZ12-0VIOL"
HEX64_TEXT = "ca742bc3f7d8f262d70fb51c5bd97a035d724834c895d700dfbd97eaa952139f"
HEX127_NEIGH = ((0xb7330,"PDName"),(0xb7400,"RPEC"))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xBB, 12, 2.0, 45.0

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
    # Task1 PDName recheck
    _i, _p, pc, _n = neigh(U, 0xb7330)
    assert (pc[0],pc[1],pc[2]) == (0xb7330,0xb733c,"PDName") and len(pc[2]) == 6, "PDName == lane126 (drift headline)"
    print(f"TASK1 PDName @{hex(pc[0])} len{len(pc[2])} MATCH")
    # Task2 hex64 row FULL
    hi, hp, hc, hn = neigh(U, 0xb7378)
    assert (hc[0],hc[1],hc[2]) == (0xb7378,0xb73f8,HEX64_TEXT) and len(hc[2]) == 64, "hex64 row text/len64 exact (drift headline, lane126 token)"
    assert (hp, hn) == HEX127_NEIGH, "hex64 prev/next exact (whole-file U-run order)"
    assert hp == (0xb7330,"PDName"), "hex64 prev==PDName@0xb7330 yes exact"
    assert len(hn[1]) <= 60, "hex64 next <=60c"
    gap_h = hn[0] - 0xb7378
    assert gap_h == 0x88 == 136, "gap hex64-next 0x88(136B) exact"
    print(f"TASK2 hex64 {hc[2]!r} len64 agree=yes prev@{hex(hp[0])} {hp[1]!r} prev==PDName={'yes' if hp==(0xb7330,'PDName') else 'no'} "
          f"next@{hex(hn[0])} {hn[1][:60]!r} gap={hex(gap_h)}({gap_h}B)")
    # Task3 SubC-last recheck (lane126 token actuals)
    si, sp, sc, sn = neigh(U, 0xbee60)
    assert si == len(U)-1 == 200 and len(U) == 201, "SubC-last idx200/201 numbers only (lane125-126 basis)"
    assert (sc[0],sc[1],sc[2]) == (0xbee60,0xbee68,"SubC") and len(sc[2]) == 4, "SubC-last row text/len4 exact (lane126 token)"
    assert sp == (0xbdfe4,"Qualcomm In"), "SubC-last prev==QualcommIn@0xbdfe4 yes exact"
    assert sn is None, "SubC-last next=None plainly actual (last U-run); gap n/a"
    print(f"TASK3 SubC-last {sc[2]!r} len4 prev@{hex(sp[0])} {sp[1]!r} prev==QualcommIn={'yes' if sp==(0xbdfe4,'Qualcomm In') else 'no'} "
          f"next=None (last idx{si}/201) gap=n/a MATCH")
    # Task4 Next-of-hex64 row (same row @0xb7400, re-derived via RPEC neighbours)
    ri, rp2, rc2, rn2 = neigh(U, 0xb7400)
    assert rp2 == (0xb7378,HEX64_TEXT), "NextOfHex prev==hex64@0xb7378 plainly actual (same row as Task2 next)"
    assert (rc2[0],rc2[1],rc2[2]) == (0xb7400,0xb7408,"RPEC") and len(rc2[2]) == 4, "NextOfHex row @0xb7400 text/len4 exact"
    assert rn2 == (0xb7410,"Interfaces"), "RPEC next==Interfaces (basis)"
    assert len(rc2[2]) <= 60, "NextOfHex text <=60c"
    gap_r = 0xb7400 - 0xb7378
    assert gap_r == 0x88 == 136, "gap NextOfHex-hex64 0x88(136B) exact"
    print(f"TASK4 NextOfHex @{hex(rc2[0])} len4 {rc2[2]!r} prev@{hex(rp2[0])} prev==hex64={'yes' if rp2==(0xb7378,HEX64_TEXT) else 'no'} gap={hex(gap_r)}({gap_r}B)")
    # Task5 hex64-prefix census (containing CS)
    hh = [(s,t) for s,e,t in U if "ca742bc3f7d8f262" in t]
    assert hh == [(0xb7378,HEX64_TEXT)] and len(hh) == 1, "hexprefix-containing x1 exact plainly actual"
    assert (0xb7378,HEX64_TEXT) in hh, "@0xb7378 membership yes"
    print(f"TASK5 hexprefix-CS x{len(hh)} @b7378-membership={'yes' if (0xb7378,HEX64_TEXT) in hh else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-126)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("hex127", d[0xb7330:0xb7378]), ("subcl127", d[0xbdfe4:0xbee60]), ("nexthex", d[0xb7378:0xb73a8])]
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
    print(f"FUZZ-DONE seed=0xBB cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane127)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; PDName no drift; hex64 agree next=RPEC gap136; SubClast next=None gap=n/a; "
              f"NextOfHex@b7400 RPEC gap136 prev=hex64 yes (same row); hexprefixx1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
