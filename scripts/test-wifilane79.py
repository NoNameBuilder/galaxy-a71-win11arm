#!/usr/bin/env python3
"""WIFILANE79 harness: tAUDIO row + Error row + BinaryPath row + AUDIO census (stdlib only).

Basis quoted: scripts/test-wifilane78.py imported (lane78) for FILES, LKMDTEL_TEXT, uruns
(maximal UTF16>=4 runs), mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated:
neighbors = adjacent uruns file-order (U-run order, whole-file); idx0 no prev. Gaps = start-offset
arithmetic (startdiff basis). No audit doc. Binaries read-only.

Task6 fuzz: Random(0x79), 12 cases cycling slices [0xb6b80,0xb6bb0), [0xb97b0,0xb97d0),
[0xb70a0,0xb70d0) of base, mut_region kinds i%7, scratch tmp/phase-wifilane79/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane79"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane78 = _load("test_wifilane78", "test-wifilane78.py")
lane10 = lane78.lane10
uruns, mut_region, classifier_sanity = lane78.uruns, lane78.mut_region, lane78.classifier_sanity
FILES, BS, LKMDTEL_TEXT = lane78.FILES, lane78.BS, lane78.LKMDTEL_TEXT
VERDICT = "WIFILANE79-TAUDIO1-ERROR-FUZZ12-0VIOL"
TAUDIO_TEXT = "tAUDIO.PROVISION"
TAUD_NEIGH = ((0xb68b0,LKMDTEL_TEXT),(0xb6bc0,"QCOM"))
ERR_NEIGH = ((0xb97ac,"Info"),(0xb97d4,"Information"))
BINPATH_NEIGH = ((0xb7028,"Resources"),(0xb70d0,"Buffers"))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x79, 12, 2.0, 45.0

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
    # Task1 RegistryMachine recheck
    _i, _p, rc, _n = neigh(U, 0xb68b0)
    assert (rc[0],rc[1],rc[2]) == (0xb68b0,0xb6924,LKMDTEL_TEXT) and len(rc[2]) == 58, "RegistryMachine == lane78 (drift headline)"
    print(f"TASK1 RegistryMachine @{hex(rc[0])} len{len(rc[2])} MATCH")
    # Task2 tAUDIO row
    ti, tp, tc, tn = neigh(U, 0xb6b9e)
    assert (tc[0],tc[1],tc[2]) == (0xb6b9e,0xb6bbe,TAUDIO_TEXT) and len(tc[2]) == 16, "tAUDIO row text/len16 exact (drift headline)"
    assert (tp, tn) == TAUD_NEIGH, "tAUDIO prev/next exact (whole-file U-run order)"
    assert tp == (0xb68b0,LKMDTEL_TEXT), "tAUDIO prev==RegistryMachine@0xb68b0 yes exact"
    assert len(tn[1]) <= 60, "tAUDIO next <=60c"
    gap_t = tn[0] - 0xb6b9e
    assert gap_t == 0x22 == 34, "gap tAUDIO-next 0x22(34B) exact"
    print(f"TASK2 tAUDIO {tc[2]!r} len16 prev@{hex(tp[0])} {tp[1]!r} prev==RegistryMachine={'yes' if tp==(0xb68b0,LKMDTEL_TEXT) else 'no'} "
          f"next@{hex(tn[0])} {tn[1][:60]!r} gap={hex(gap_t)}({gap_t}B)")
    # Task3 Error row
    ei, ep, ec, en = neigh(U, 0xb97c0)
    assert (ec[0],ec[1],ec[2]) == (0xb97c0,0xb97ca,"Error") and len(ec[2]) == 5, "Error row text/len5 exact (drift headline)"
    assert (ep, en) == ERR_NEIGH, "Error prev/next exact"
    assert ep == (0xb97ac,"Info"), "Error prev==Info@0xb97ac yes exact"
    assert len(en[1]) <= 60, "Error next <=60c"
    gap_e = en[0] - 0xb97c0
    assert gap_e == 0x14 == 20, "gap Error-next 0x14(20B) exact"
    print(f"TASK3 Error {ec[2]!r} len5 prev@{hex(ep[0])} {ep[1]!r} prev==Info={'yes' if ep==(0xb97ac,'Info') else 'no'} "
          f"next@{hex(en[0])} {en[1][:60]!r} gap={hex(gap_e)}({gap_e}B)")
    # Task4 BinaryPath row
    bi, bp, bc, bn = neigh(U, 0xb7040)
    assert (bc[0],bc[1],bc[2]) == (0xb7040,0xb7054,"BinaryPath") and len(bc[2]) == 10, "BinaryPath row @0xb7040 text/len10 exact"
    assert (bp, bn) == BINPATH_NEIGH, "BinaryPath prev/next exact"
    assert bn == (0xb70d0,"Buffers"), "BinaryPath next==Buffers@0xb70d0 yes exact"
    assert len(bp[1]) <= 60, "BinaryPath prev <=60c"
    gap_b = 0xb70d0 - 0xb7040
    assert gap_b == 0x90 == 144, "gap Buffers-BinaryPath 0x90(144B) exact"
    print(f"TASK4 BinaryPath @{hex(bc[0])} len10 {bc[2]!r} prev@{hex(bp[0])} {bp[1][:60]!r} "
          f"next@{hex(bn[0])} {bn[1]!r} next==Buffers={'yes' if bn==(0xb70d0,'Buffers') else 'no'} gap={hex(gap_b)}({gap_b}B)")
    # Task5 AUDIO.PROVISION census
    au = [(s,t) for s,e,t in U if "AUDIO.PROVISION" in t]
    assert au == [(0xb6b9e,TAUDIO_TEXT)] and len(au) == 1, "AUDIO-containing x1 exact (candidate x1 confirmed)"
    assert (0xb6b9e,TAUDIO_TEXT) in au, "@0xb6b9e membership yes"
    print(f"TASK5 AUDIO-CS x{len(au)} @b6b9e-membership={'yes' if (0xb6b9e,TAUDIO_TEXT) in au else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-78)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("taudio", d[0xb6b80:0xb6bb0]), ("error", d[0xb97b0:0xb97d0]), ("binpath", d[0xb70a0:0xb70d0])]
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
    print(f"FUZZ-DONE seed=0x79 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane79)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; RegistryMachine no drift; tAUDIO next=QCOM gap34; Error next=Information gap20; "
              f"BinaryPath@b7040 gap144 next=Buffers yes; AUDIOx1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
