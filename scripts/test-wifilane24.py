#!/usr/bin/env python3
"""WIFILANE24 harness: far DosDevices rows + ti cross-check (stdlib only).

Basis quoted: scripts/test-wifilane23.py imported (lane23) for FILES (rel/size/sha), DOS_U
(base DosDevices x3 tokens), uruns (maximal UTF16>=4 runs), mut_region (fuzz9 kinds),
classifier_sanity. Method stated: maximal U-runs>=4 CS substring membership; neighbors =
adjacent uruns file-order; gap = row_start - prev_run_start (bytes). No audit doc.

Task5 fuzz: Random(0x24), 12 cases alternating far slice [0xb6f00,0xb7600) and pd slice
[0x36e18,0x37158) of base, mut_region kinds i%7, scratch tmp/phase-wifilane24/. Checks:
readback, classifier sanity, uruns bound n*8<=len, DosDevices-U count in slice bounded,
elapsed<=2s, wall<=45s. Baseline base DosDevices count3 asserted (seed flips 3->4 FAIL rc1).
Scratch removed all modes; normal asserts absent.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane24"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane23 = _load("test_wifilane23", "test-wifilane23.py")
lane10 = lane23.lane10
uruns, mut_region, classifier_sanity = lane23.uruns, lane23.mut_region, lane23.classifier_sanity
FILES, DOS_U, BS = lane23.FILES, lane23.DOS_U, lane23.BS
VERDICT = "WIFILANE24-FARDOS2-TIMATCH3-FUZZ12-0VIOL"
FAR_NEIGH = {0xb6fe8:((0xb6fc0,BS+"Device"+BS+"AMSSStats",40),(0xb7018,"AMSS")),
             0xb74e0:((0xb74c8,BS+"Device"+BS+"QSM",24),(0xb7500,"DHMS"))}
AMSS_U = [(0xb6fc0,BS+"Device"+BS+"AMSSStats"),(0xb6fe8,BS+"DosDevices"+BS+"AMSSStats")]
QSM_U = [(0xb74c8,BS+"Device"+BS+"QSM"),(0xb74e0,BS+"DosDevices"+BS+"QSM"),(0xb7550,"QSMG")]
TI_DOS = [(0x36fc0,0x36fd8,BS+"DosDevices"+BS),
 (0xb6c58,0xb6c82,BS+"DosDevices"+BS+"AMSSStats"),
 (0xb7150,0xb716e,BS+"DosDevices"+BS+"QSM")]
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x24, 12, 2.0, 45.0

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def check_census(expect_dos=3):
    datas = {}
    for label, rel, size, want, hit in FILES:
        p = ROOT / rel
        assert p.exists() and p.stat().st_size == size and sha(p) == want, f"{label} sha/size MATCH (drift headline)"
        print(f"SHA {label} size={size} sha256={want} MATCH")
        datas[label] = p.read_bytes()
    d = datas["base"]
    U = [(s,e,t) for s,e,_enc,t in uruns(d)]
    dd = [(s,e,t) for s,e,t in U if "DosDevices" in t]
    assert len(dd) == expect_dos, f"base DosDevices x{expect_dos} (seed mutates this)"
    assert dd == DOS_U, "base DosDevices x3 (offset,end,len,text) == lane23 tokens (drift headline)"
    print("TASK1 base DosDevices x3 recheck:")
    for s,e,t in dd: print(f"  DOS {hex(s)}..{hex(e)} len={len(t)} {t!r}")
    # Task2 far neighbors + gaps
    print("TASK2 far-row neighbors (prev/next file-order uruns, text[:60]):")
    for off in (0xb6fe8, 0xb74e0):
        i = [j for j,(s,e,t) in enumerate(U) if s == off][0]
        (poff, ptxt, gap), (noff, ntxt) = FAR_NEIGH[off]
        assert (U[i-1][0], U[i-1][2]) == (poff, ptxt) and (U[i+1][0], U[i+1][2]) == (noff, ntxt), f"@{hex(off)} neighbors exact"
        assert off - U[i-1][0] == gap, f"@{hex(off)} gap row_start-prev_start={gap} exact"
        assert len(ptxt) <= 60 and len(ntxt) <= 60, "neighbor texts <=60c"
        print(f"  FARDOS @{hex(off)} prev@{hex(poff)} {ptxt[:60]!r} gap={gap}B next@{hex(noff)} {ntxt[:60]!r}")
    # Task3 token censuses (base whole sys)
    amss = [(s,t) for s,e,t in U if "AMSSStats" in t]
    assert amss == AMSS_U and len(amss) == 2, "AMSSStats U-CS x2 actual exact (own Dos-row + Device-row)"
    qsm = [(s,t) for s,e,t in U if "QSM" in t]
    assert qsm == QSM_U and len(qsm) == 3, "QSM U-CS x3 actual exact"
    assert (0xb74e0, BS+"DosDevices"+BS+"QSM") in qsm, "QSM-row membership in QSM census yes"
    print(f"TASK3 AMSSStats U-CS x{len(amss)}: {[(hex(s),t) for s,t in amss]}")
    print(f"  QSM U-CS x{len(qsm)} (<=5 quoted):")
    for s,t in qsm[:5]: print(f"    QSM {hex(s)} {t!r}")
    print(f"  QSM-row @0xb74e0 membership={'yes' if (0xb74e0, BS+'DosDevices'+BS+'QSM') in qsm else 'no'}")
    # Task4 ti cross-check
    Ut = [(s,e,t) for s,e,_enc,t in uruns(datas["ti"])]
    tdd = [(s,e,t) for s,e,t in Ut if "DosDevices" in t]
    assert tdd == TI_DOS and len(tdd) == 3, "ti DosDevices U-CS x3 exact"
    ti_texts = {t: s for s,e,t in tdd}
    matched = [t for _s,_e,t in DOS_U if t in ti_texts]
    unmatched = [t for _s,_e,t in DOS_U if t not in ti_texts]
    assert len(matched) == 3 and unmatched == [], "ti matched 3/3 unmatched x0 exact"
    print(f"TASK4 ti DosDevices x{len(tdd)}; base-texts matched={len(matched)}/3 unmatched={unmatched}")
    for _s,_e,t in DOS_U:
        print(f"  TI-MATCH {t!r} ti_off={hex(ti_texts[t])}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("far", d[0xb6f00:0xb7600]), ("pd", d[0x36e18:0x37158])]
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
            nd = sum(1 for _s,_e,_enc,t in U if "DosDevices" in t)
            assert 0 <= nd <= len(U), "DosDevices slice count bounded"
            el = time.monotonic() - t0; maxt = max(maxt, el)
            assert el <= CASE_MAX_S, f"elapsed {el:.3f}s <=2s"
            print(f"FUZZ case={i:02d} slice={sname} kind={lane10.fuzz9.REGION_KINDS[kind]} len={len(data)} uruns={len(U)} dos={nd} elapsed={el:.3f}s OK")
        except AssertionError as ex:
            violations.append(f"case-{i:02d}({sname}): AssertionError: {ex}")
            print(f"FUZZ case={i:02d} slice={sname} VIOLATION {ex}")
        except Exception as ex:
            violations.append(f"case-{i:02d}({sname}): {type(ex).__name__}: {ex}")
            print(f"FUZZ case={i:02d} slice={sname} VIOLATION {type(ex).__name__}: {ex}")
    wall = time.monotonic() - t_start
    print(f"FUZZ-DONE seed=0x24 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
    for v in violations: print(f"  VIOLATION {v}")
    assert wall <= WALL_MAX_S, f"wall {wall:.3f}s <=45s"
    assert violations == [], f"fuzz violations x{len(violations)} must be 0"
    return wall, maxt

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed-expectation.txt").write_text(f"{VERDICT}\nmutated base DosDevices count 3->4\n")
            check_census(expect_dos=4)  # must FAIL
            print("FAIL unexpected: seed passed"); return 1
        datas = check_census()
        wall, maxt = run_fuzz(datas)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane24)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; Dos3 no drift; AMSS next='AMSS'@0xb7018 gap40; QSM next='DHMS' gap24; "
              f"AMSSx2 QSMx3; ti matched3/3; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
