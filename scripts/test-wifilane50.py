#!/usr/bin/env python3
"""WIFILANE50 harness: PathMappingKeyName row + ScssImagePath + QSM row + DosDevices census (stdlib only).

Basis quoted: scripts/test-wifilane49.py imported (lane49) for FILES, DD_TEXT/QSM_TEXT, uruns
(maximal UTF16>=4 runs), mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated:
neighbors = adjacent uruns file-order (U-run order); idx0 no prev. No audit doc. Binaries read-only.

Task6 fuzz: Random(0x50), 12 cases cycling slices [0x37130,0x37170), [0x375c0,0x37610),
[0xb7470,0xb7500) of base, mut_region kinds i%7, scratch tmp/phase-wifilane50/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane50"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane49 = _load("test_wifilane49", "test-wifilane49.py")
lane10 = lane49.lane10
uruns, mut_region, classifier_sanity = lane49.uruns, lane49.mut_region, lane49.classifier_sanity
FILES, BS, DD_TEXT, QSM_TEXT = lane49.FILES, lane49.BS, lane49.DD_TEXT, lane49.QSM_TEXT
VERDICT = "WIFILANE50-PATHMAPKEY-DOSDEV3-FUZZ12-0VIOL"
PMK_NEIGH = ((0x37140,DD_TEXT),(0x37600,"Mappings"))
SCSSIMG_NEIGH = ((0xb7450,"SCSS"),(0xb7488,"ScssRestartEnabled"))
QSM_NEIGH = ((0xb74b0,"Parameters"),(0xb74e0,BS+"DosDevices"+BS+"QSM"))
DD_OFFS = [0x37140,0xb6fe8,0xb74e0]
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x50, 12, 2.0, 45.0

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
    # Task1 DosDevices recheck
    _i, _p, dc, _n = neigh(U, 0x37140)
    assert (dc[0],dc[1],dc[2]) == (0x37140,0x37158,DD_TEXT) and len(dc[2]) == 12, "DosDevices == lane49 (drift headline)"
    print(f"TASK1 DosDevices @{hex(dc[0])} len{len(dc[2])} MATCH")
    # Task2 PathMappingKeyName row
    pi, pp, pc, pn = neigh(U, 0x375d8)
    assert (pc[0],pc[1],pc[2]) == (0x375d8,0x375fc,"PathMappingKeyName") and len(pc[2]) == 18, "PathMappingKeyName row text/len18 exact (drift headline)"
    assert (pp, pn) == PMK_NEIGH, "PathMappingKeyName prev/next exact (U-run order)"
    assert pp == (0x37140,DD_TEXT), "PMK prev==DosDevices@0x37140 yes exact"
    assert len(pn[1]) <= 60, "PMK next <=60c"
    gap_p = pn[0] - 0x375d8
    assert gap_p == 0x28 == 40, "gap PMK-next 0x28(40B) exact"
    print(f"TASK2 PathMappingKeyName {pc[2]!r} len18 prev@{hex(pp[0])} {pp[1]!r} prev==DosDevices={'yes' if pp==(0x37140,DD_TEXT) else 'no'} "
          f"next@{hex(pn[0])} {pn[1][:60]!r} gap={hex(gap_p)}({gap_p}B)")
    # Task3 ScssImagePath row
    si, sp, sc, sn = neigh(U, 0xb7468)
    assert (sc[0],sc[1],sc[2]) == (0xb7468,0xb7482,"ScssImagePath") and len(sc[2]) == 13, "ScssImagePath row @0xb7468 text/len13 exact"
    assert (sp, sn) == SCSSIMG_NEIGH, "ScssImagePath prev/next exact"
    assert sn == (0xb7488,"ScssRestartEnabled"), "ScssImage next==ScssRestart@0xb7488 yes exact"
    assert len(sp[1]) <= 60, "ScssImage prev <=60c"
    gap_s = 0xb7488 - 0xb7468
    assert gap_s == 0x20 == 32, "gap ScssRestart-ScssImage 0x20(32B) exact"
    print(f"TASK3 ScssImagePath @{hex(sc[0])} len13 {sc[2]!r} prev@{hex(sp[0])} {sp[1][:60]!r} "
          f"next@{hex(sn[0])} {sn[1]!r} next==ScssRestart={'yes' if sn==(0xb7488,'ScssRestartEnabled') else 'no'} gap={hex(gap_s)}({gap_s}B)")
    # Task4 QSM row
    qi, qp, qc, qn = neigh(U, 0xb74c8)
    assert (qc[0],qc[1],qc[2]) == (0xb74c8,0xb74de,QSM_TEXT) and len(qc[2]) == 11, "QSM row text/len11 exact (drift headline)"
    assert (qp, qn) == QSM_NEIGH, "QSM prev/next exact"
    assert qp == (0xb74b0,"Parameters"), "QSM prev==Parameters2@0xb74b0 yes exact"
    assert len(qn[1]) <= 60, "QSM next <=60c"
    gap_q = qn[0] - 0xb74c8
    assert gap_q == 0x18 == 24, "gap QSM-next 0x18(24B) exact"
    print(f"TASK4 QSM {qc[2]!r} len11 prev@{hex(qp[0])} {qp[1]!r} prev==Param2={'yes' if qp==(0xb74b0,'Parameters') else 'no'} "
          f"next@{hex(qn[0])} {qn[1][:60]!r} gap={hex(gap_q)}({gap_q}B)")
    # Task5 DosDevices census
    dd = [(s,t) for s,e,t in U if DD_TEXT in t]
    assert [s for s,_t in dd] == DD_OFFS and len(dd) == 3, "DosDevices-containing x3 offsets exact plainly actual (>=1 candidate)"
    assert (0x37140,DD_TEXT) in dd, "@0x37140 membership yes"
    print(f"TASK5 DosDevices-CS x{len(dd)} offsets={[hex(s) for s,_ in dd]} @37140-membership={'yes' if (0x37140,DD_TEXT) in dd else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-49)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("dosdev", d[0x37130:0x37170]), ("pmk", d[0x375c0:0x37610]), ("qsm", d[0xb7470:0xb7500])]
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
    print(f"FUZZ-DONE seed=0x50 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane50)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; DosDev no drift; PMK next=Mappings gap40; ScssImg@b7468 gap32 next=ScssRestart yes; "
              f"QSM next=DosDevQSM gap24; DosDevx3; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
