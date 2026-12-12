#!/usr/bin/env python3
"""WIFILANE22 harness: odd-two pd_dump texts detail (stdlib only).

Basis quoted: scripts/test-wifilane21.py imported (lane21) for FILES (rel/size/sha), PD_TEXTS,
PD_OFFS, uruns (maximal UTF16>=4 runs), prefix_form/subsystem_token, mut_region (fuzz9 kinds),
classifier_sanity. A-runs >=8: lane16 aruns6 via lane21.lane20.lane19.lane18.lane17.lane16,
len>=8 filter (maximal 0x20-0x7e). Neighbors = adjacent uruns in file order around the run.
No audit doc. Binaries read-only.

Task5 fuzz: Random(0x22), 12 cases on base pd-region slice [first_pd_start,last_pd_end),
mut_region kinds i%7, scratch tmp/phase-wifilane22/. Checks: readback, classifier sanity,
uruns bound n*8<=len, pd/other-prefix counts bounded, elapsed<=2s, wall<=45s. Baseline
other-prefix count 1 asserted (seed flips 1->2 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane22"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane21 = _load("test_wifilane21", "test-wifilane21.py")
lane20, lane10 = lane21.lane20, lane21.lane10
lane16 = lane21.lane20.lane19.lane18.lane17.lane16
uruns, mut_region, classifier_sanity = lane21.uruns, lane21.mut_region, lane21.classifier_sanity
prefix_form = lane21.prefix_form
aruns6 = lane16.aruns6
FILES, PD_TEXTS, PD_OFFS = lane21.FILES, lane21.PD_TEXTS, lane21.PD_OFFS
BS = chr(92)
VERDICT = "WIFILANE22-ODDTWO-M8998X1-FUZZ12-0VIOL"
HTEXT = "Hpd_dump*sensor*.elf"; MTEXT = "pd_dump_M8998AAAAAAAAQ1234_AUDIO.pbn.count"
H_ROW = (0x3705e, 0x37086); M_ROW = (0x370e8, 0x3713c)
H_NEIGH = ((0x37010,"pd_dump_charger_process.count"), (0x37088,"pd_dump_sensor_process.count"))
M_NEIGH = ((0x370d8,"8998"), (0x37140, BS+"DosDevices"+BS))
SENSOR_U = [(0x3705e,HTEXT),(0x37088,"pd_dump_sensor_process.count")]
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x22, 12, 2.0, 45.0

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def check_census(expect_other=1):
    datas = {}
    for label, rel, size, want, hit in FILES:
        p = ROOT / rel
        assert p.exists() and p.stat().st_size == size and sha(p) == want, f"{label} sha/size MATCH (drift headline)"
        print(f"SHA {label} size={size} sha256={want} MATCH")
        datas[label] = p.read_bytes()
    d = datas["base"]
    U = [(s,e,t) for s,e,_enc,t in uruns(d)]
    pd = [(s,t) for s,e,t in U if "pd_dump" in t]
    assert pd == list(zip(PD_OFFS["base"], PD_TEXTS)) and len(pd) == 9, "base pd9 exact (drift headline)"
    h_off, m_off = PD_OFFS["base"][6], PD_OFFS["base"][8]
    assert (h_off, HTEXT) in pd and (m_off, MTEXT) in pd, "odd-two rows present exact"
    assert len(HTEXT) <= 80 and len(MTEXT) <= 80, "odd texts <=80c"
    print(f"TASK1 odd-two FULL texts: H {hex(h_off)} len={len(HTEXT)} {HTEXT!r} | M {hex(m_off)} len={len(MTEXT)} {MTEXT!r}")
    # Task2 H detail
    idx = HTEXT.find("pd_dump")
    assert idx == 1 and HTEXT[idx-1] == "H", "H-row pd_dump index1 char-before H exact"
    pos = PD_OFFS["base"].index(h_off) + 1
    assert pos == 7, "H-row sorted-position in pd9 =7 exact"
    def neigh(off):
        i = [j for j,(s,e,t) in enumerate(U) if s == off][0]
        return (U[i-1][0], U[i-1][2]), (U[i][0], U[i][1], U[i][2]), (U[i+1][0], U[i+1][2])
    hp, hc, hn = neigh(h_off)
    assert hc == (H_ROW[0], H_ROW[1], HTEXT) and (hp, hn) == H_NEIGH, "H-row neighbors exact"
    print(f"TASK2 H-index={idx} char-before={HTEXT[idx-1]!r} pd9-position={pos}/9 "
          f"prev@{hex(hp[0])} {hp[1][:60]!r} next@{hex(hn[0])} {hn[1][:60]!r}")
    assert len(hp[1]) <= 60 and len(hn[1]) <= 60, "H neighbors <=60c"
    # Task3 M8998 census (base whole sys)
    mU = [(s,t) for s,e,t in U if "M8998" in t]
    A = [(s,e,t) for s,e,_enc,t in aruns6(d) if len(t) >= 8]
    mA = [(s,t) for s,e,t in A if "M8998" in t]
    assert mU == [(M_ROW[0], MTEXT)] and len(mU) == 1 and mA == [], "M8998 census U x1 / A x0 exact"
    mp, mc, mn = neigh(m_off)
    assert mc == (M_ROW[0], M_ROW[1], MTEXT) and (mp, mn) == M_NEIGH, "M-row neighbors exact"
    assert len(mp[1]) <= 60 and len(mn[1]) <= 60, "M neighbors <=60c"
    print(f"TASK3 M8998 U={len(mU)} A={len(mA)} text@{hex(mU[0][0])} {mU[0][1]!r}; "
          f"prev@{hex(mp[0])} {mp[1][:60]!r} next@{hex(mn[0])} {mn[1][:60]!r}")
    # Task4 sensor census (base whole sys)
    se = [(s,t) for s,e,t in U if "sensor" in t]
    seA = [(s,t) for s,e,t in A if "sensor" in t]
    assert se == SENSOR_U and len(se) == 2 and seA == [], "sensor U-CS x2 / A x0 exact"
    pd_sensor = [t for _s,t in pd if "sensor" in t]
    assert pd_sensor == [HTEXT, "pd_dump_sensor_process.count"] and len(pd_sensor) == 2, "pd9 sensor-token rows x2 exact"
    print(f"TASK4 sensor U-CS whole-base x{len(se)} A>=8 x{len(seA)}; pd9 sensor rows x{len(pd_sensor)}:")
    for s,t in se[:6]: print(f"  SENSOR {hex(s)} {t!r}")
    # other-prefix baseline (fuzz target)
    n_other = sum(1 for _s,t in pd if prefix_form(t) == "other")
    assert n_other == expect_other, f"other-prefix count x{expect_other} (seed mutates this)"
    assert n_other == 1, "other-prefix count x1 exact"
    print(f"  OTHER-PREFIX x{n_other} (H-row only)")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    lo = PD_OFFS["base"][0]; hi = PD_OFFS["base"][-1] + 2*len(PD_TEXTS[-1])
    orig_all = datas["base"][lo:hi]
    for i in range(N_FUZZ):
        kind = i % 7; t0 = time.monotonic()
        try:
            mutated = mut_region(orig_all, rng, kind)
            path = TMP / f"fuzz-case-{i:02d}.bin"; path.write_bytes(mutated)
            data = path.read_bytes()
            assert data == mutated, "scratch readback == mutated copy"
            classifier_sanity(data)
            U = uruns(data)
            assert len(U)*8 <= len(data), "uruns count bounded n*8<=len"
            pd_runs = [t for _s,_e,_enc,t in U if "pd_dump" in t]
            n_other = sum(1 for t in pd_runs if prefix_form(t) == "other")
            assert 0 <= len(pd_runs) <= len(U) and 0 <= n_other <= len(pd_runs), "pd/other counts bounded"
            el = time.monotonic() - t0; maxt = max(maxt, el)
            assert el <= CASE_MAX_S, f"elapsed {el:.3f}s <=2s"
            print(f"FUZZ case={i:02d} kind={lane10.fuzz9.REGION_KINDS[kind]} len={len(data)} uruns={len(U)} pd={len(pd_runs)} other={n_other} elapsed={el:.3f}s OK")
        except AssertionError as ex:
            violations.append(f"case-{i:02d}: AssertionError: {ex}")
            print(f"FUZZ case={i:02d} VIOLATION {ex}")
        except Exception as ex:
            violations.append(f"case-{i:02d}: {type(ex).__name__}: {ex}")
            print(f"FUZZ case={i:02d} VIOLATION {type(ex).__name__}: {ex}")
    wall = time.monotonic() - t_start
    print(f"FUZZ-DONE seed=0x22 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
    for v in violations: print(f"  VIOLATION {v}")
    assert wall <= WALL_MAX_S, f"wall {wall:.3f}s <=45s"
    assert violations == [], f"fuzz violations x{len(violations)} must be 0"
    return wall, maxt

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed-expectation.txt").write_text(f"{VERDICT}\nmutated other-prefix count 1->2\n")
            check_census(expect_other=2)  # must FAIL
            print("FAIL unexpected: seed passed"); return 1
        datas = check_census()
        wall, maxt = run_fuzz(datas)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane22)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; odd-two exact H@3705e/M@370e8; H idx1 pos7; M8998 U1/A0; sensor U2 pd-rows2; "
              f"fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
