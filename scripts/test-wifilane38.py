#!/usr/bin/env python3
"""WIFILANE38 harness: DriverData row + ramdumps/TFTP census + ModemLoadDelay/SHUT (stdlib only).

Basis quoted: scripts/test-wifilane37.py imported (lane37) for FILES, uruns (maximal UTF16>=4
runs), mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated: censuses = uruns CS
substring; neighbors = adjacent uruns file-order. No audit doc. Binaries read-only.

Task6 fuzz: Random(0x38), 12 cases cycling slices [0x36a00,0x36f00) and [0x46a00,0x46d00)
of base, mut_region kinds i%7, scratch tmp/phase-wifilane38/. Checks: readback, classifier
sanity, uruns bound n*8<=len, NumChildren-count bounded, elapsed<=2s, wall<=45s. Baseline
NumChildren count 1 asserted (seed flips 1->2 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane38"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane37 = _load("test_wifilane37", "test-wifilane37.py")
lane10 = lane37.lane10
uruns, mut_region, classifier_sanity = lane37.uruns, lane37.mut_region, lane37.classifier_sanity
FILES, BS = lane37.FILES, lane37.BS
VERDICT = "WIFILANE38-RAMDUMPS2-TFTP3-FUZZ12-0VIOL"
DD_TEXT = BS+"DriverData"+BS+"QUALCOMM"+BS+"TFTP"+BS+"rfs"+BS+"msm"+BS+"mpss"+BS+"ramdumps"+BS
ADSP_TEXT = BS+"DriverData"+BS+"QUALCOMM"+BS+"TFTP"+BS+"rfs"+BS+"msm"+BS+"adsp"+BS+"ramdumps"+BS
DD_NEIGH = ((0x36e18,"pd_dump_wlan_process.*.elf"),(0x36eb8,"pd_dump_wlan_process.count"))
MODEM_NEIGH = ((0x36a80,"ChildRemovalTimeout"),(0x36ac8,"AMSS"))
SHUT_NEIGH = ((0x36ac8,"AMSS"),(0x36ae8,"AMSSIgnoreWdogEnabled"))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x38, 12, 2.0, 45.0

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def neigh(U, off):
    i = [j for j,(s,e,t) in enumerate(U) if s == off][0]
    return (U[i-1][0], U[i-1][2]), U[i], (U[i+1][0], U[i+1][2])

def check_census(expect_num=1):
    datas = {}
    for label, rel, size, want, hit in FILES:
        p = ROOT / rel
        assert p.exists() and p.stat().st_size == size and sha(p) == want, f"{label} sha/size MATCH (drift headline)"
        print(f"SHA {label} size={size} sha256={want} MATCH")
        datas[label] = p.read_bytes()
    d = datas["base"]
    U = [(s,e,t) for s,e,_enc,t in uruns(d)]
    # Task1 pd_dump_wlan recheck
    _p, pc, _n = neigh(U, 0x36e18)
    assert (pc[0],pc[1],pc[2]) == (0x36e18,0x36e4c,"pd_dump_wlan_process.*.elf") and len(pc[2]) == 26, "pd_dump_wlan == lane37 (drift headline)"
    print(f"TASK1 pd_dump_wlan @{hex(pc[0])} len{len(pc[2])} MATCH")
    # Task2 DriverData row
    dp, dc, dn = neigh(U, 0x36e50)
    assert (dc[0],dc[1],dc[2]) == (0x36e50,0x36eb0,DD_TEXT) and len(dc[2]) == 48, "DriverData row text/len48 exact (drift headline)"
    assert (dp, dn) == DD_NEIGH, "DriverData prev/next exact"
    assert dp == (0x36e18,"pd_dump_wlan_process.*.elf"), "DriverData prev==pd@0x36e18 yes exact"
    assert len(dn[1]) <= 60, "DriverData next <=60c"
    gap_d = dn[0] - 0x36e50
    assert gap_d == 0x68 == 104, "gap DD-next 0x68(104B) exact"
    print(f"TASK2 DriverData {dc[2][:60]!r} len48 prev@{hex(dp[0])} {dp[1]!r} prev==pd={'yes' if dp==(0x36e18,'pd_dump_wlan_process.*.elf') else 'no'} "
          f"next@{hex(dn[0])} {dn[1][:60]!r} gap={hex(gap_d)}({gap_d}B)")
    # Task3 ramdumps/TFTP census
    ram = [(s,t) for s,e,t in U if "ramdumps" in t]
    tft = [(s,t) for s,e,t in U if "TFTP" in t]
    assert ram == [(0x36e50,DD_TEXT),(0x36f28,ADSP_TEXT)] and len(ram) == 2, "ramdumps x2 exact plainly (candidate x1 false)"
    assert tft == [(0x36e50,DD_TEXT),(0x36f28,ADSP_TEXT),(0xb7968,"TFTP")] and len(tft) == 3, "TFTP-containing x3 exact plainly"
    print(f"TASK3 ramdumps x{len(ram)} TFTP-containing x{len(tft)}:")
    for s,t in ram[:3]: print(f"  RAMDUMP {hex(s)} len={len(t)} {t!r}")
    for s,t in tft[:3]: print(f"  TFTP {hex(s)} len={len(t)} {t!r}")
    # Task4 ModemLoadDelay row
    mp, mc, mn = neigh(U, 0x36aa8)
    assert (mc[0],mc[1],mc[2]) == (0x36aa8,0x36ac4,"ModemLoadDelay") and len(mc[2]) == 14, "ModemLoadDelay row @0x36aa8 len14 exact"
    assert (mp, mn) == MODEM_NEIGH, "ModemLoadDelay prev/next exact"
    assert mn == (0x36ac8,"AMSS"), "ModemLoadDelay next==AMSS@0x36ac8 yes exact"
    assert len(mp[1]) <= 60, "ModemLoadDelay prev <=60c"
    print(f"TASK4 ModemLoadDelay @{hex(mc[0])} len{len(mc[2])} {mc[2]!r} prev@{hex(mp[0])} {mp[1][:60]!r} "
          f"next@{hex(mn[0])} {mn[1]!r} next==AMSS={'yes' if mn==(0x36ac8,'AMSS') else 'no'}")
    # Task5 SHUT row
    sp, sc, sn = neigh(U, 0x36ad8)
    assert (sc[0],sc[1],sc[2]) == (0x36ad8,0x36ae0,"SHUT") and len(sc[2]) == 4, "SHUT row text/len4 exact (drift headline)"
    assert (sp, sn) == SHUT_NEIGH, "SHUT prev/next exact"
    assert sp == (0x36ac8,"AMSS"), "SHUT prev==AMSS@0x36ac8 yes exact"
    assert len(sn[1]) <= 60, "SHUT next <=60c"
    gap_s = sn[0] - 0x36ad8
    assert gap_s == 0x10 == 16, "gap SHUT-next 0x10(16B) exact"
    print(f"TASK5 SHUT {sc[2]!r} len4 prev@{hex(sp[0])} {sp[1]!r} prev==AMSS={'yes' if sp==(0x36ac8,'AMSS') else 'no'} "
          f"next@{hex(sn[0])} {sn[1][:60]!r} gap={hex(gap_s)}({gap_s}B)")
    # baseline NumChildren count
    nc = [(s,t) for s,e,t in U if "NumChildren" in t]
    assert len(nc) == expect_num, f"NumChildren x{expect_num} (seed mutates this)"
    assert nc == [(0x36d40,"NumChildren")], "NumChildren x1 exact (lane36/37)"
    print(f"  NUMCHILDREN-BASELINE x{len(nc)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("main", d[0x36a00:0x36f00]), ("aqstic", d[0x46a00:0x46d00])]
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
            nn = sum(1 for _s,_e,_enc,t in U if "NumChildren" in t)
            assert 0 <= nn <= len(U), "NumChildren slice count bounded"
            el = time.monotonic() - t0; maxt = max(maxt, el)
            assert el <= CASE_MAX_S, f"elapsed {el:.3f}s <=2s"
            print(f"FUZZ case={i:02d} slice={sname} kind={lane10.fuzz9.REGION_KINDS[kind]} len={len(data)} uruns={len(U)} numchild={nn} elapsed={el:.3f}s OK")
        except AssertionError as ex:
            violations.append(f"case-{i:02d}({sname}): AssertionError: {ex}")
            print(f"FUZZ case={i:02d} slice={sname} VIOLATION {ex}")
        except Exception as ex:
            violations.append(f"case-{i:02d}({sname}): {type(ex).__name__}: {ex}")
            print(f"FUZZ case={i:02d} slice={sname} VIOLATION {type(ex).__name__}: {ex}")
    wall = time.monotonic() - t_start
    print(f"FUZZ-DONE seed=0x38 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
    for v in violations: print(f"  VIOLATION {v}")
    assert wall <= WALL_MAX_S, f"wall {wall:.3f}s <=45s"
    assert violations == [], f"fuzz violations x{len(violations)} must be 0"
    return wall, maxt

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed-expectation.txt").write_text(f"{VERDICT}\nmutated NumChildren count 1->2\n")
            check_census(expect_num=2)  # must FAIL
            print("FAIL unexpected: seed passed"); return 1
        datas = check_census()
        wall, maxt = run_fuzz(datas)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane38)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; pd no drift; DD next=pd_count gap104; ramdumps2/TFTP3; "
              f"Modem@36aa8 nextAMSS; SHUT next=AMSSIgnore gap16; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
