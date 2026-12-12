#!/usr/bin/env python3
"""WIFILANE19 harness: TFTP/pd_dump census + ramdumps +-512 neighborhood (stdlib only).

Basis quoted: scripts/test-wifilane18.py imported (lane18) for FILES (rel/size/sha/rfs-hit),
CONTAINING/CONTAINING_SPAN/WIN, uruns (UTF16>=4 maximal), maximal_urun, mut_region (fuzz9
kinds), classifier_sanity, BS. A-runs >=8: lane16 aruns6 (via lane18.lane17.lane16) filtered
len>=8 (maximal 0x20-0x7e basis). CI = case-insensitive substring (text.lower()); CS exact.
Ram512 window stated: uruns runs OVERLAPPING [hit-512,hit+512] byte interval (start<hi+512
and end>hi-512), offset-sorted; log first15/file verbatim, remaining 2/file offsets stated.
No audit doc. Binaries read-only.

Task5 fuzz: Random(0x19), 12 cases cycling [hit-512,hit+512] slices of both files, mut_region
kinds i%7, scratch tmp/phase-wifilane19/. Checks: readback, classifier sanity, uruns bound
n*8<=len, maximal_urun in-buffer when rfs pattern present, elapsed<=2s, wall<=45s. Baseline
containing-run texts asserted (seed flips expected text -> FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane19"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane18 = _load("test_wifilane18", "test-wifilane18.py")
lane17, lane16, lane10 = lane18.lane17, lane18.lane17.lane16, lane18.lane10
uruns, maximal_urun, mut_region, classifier_sanity = (
    lane18.uruns, lane18.maximal_urun, lane18.mut_region, lane18.classifier_sanity)
aruns6, BS = lane16.aruns6, lane18.BS
VERDICT = "WIFILANE19-TFTP3-PD9X2-RAM512X17-FUZZ12-0VIOL"
FILES = lane18.FILES
CONTAINING = lane18.CONTAINING
ADSP_PATH = BS+"DriverData"+BS+"QUALCOMM"+BS+"TFTP"+BS+"rfs"+BS+"msm"+BS+"adsp"+BS+"ramdumps"+BS
TFTP_U = {"base":[(0x36e50,CONTAINING),(0x36f28,ADSP_PATH),(0xb7968,"TFTP")],
          "ti":[(0x36cd0,CONTAINING),(0x36da8,ADSP_PATH),(0xb75d8,"TFTP")]}
PD_TEXTS = ["pd_dump_wlan_process.*.elf","pd_dump_wlan_process.count","pd_dump*audio*.elf",
 "pd_dump_audio_process.count","pd_dump*charger*.elf","pd_dump_charger_process.count",
 "Hpd_dump*sensor*.elf","pd_dump_sensor_process.count","pd_dump_M8998AAAAAAAAQ1234_AUDIO.pbn.count"]
PD_OFFS = {"base":[0x36e18,0x36eb8,0x36f00,0x36f90,0x36fe0,0x37010,0x3705e,0x37088,0x370e8],
           "ti":[0x36c98,0x36d38,0x36d80,0x36e10,0x36e60,0x36e90,0x36ede,0x36f08,0x36f68]}
RAM512 = {
 "base":[(0x36c68,0x36ca0,"WaitForVolStartupAppComplete"),(0x36ca8,0x36cbc,"FirmwareID"),
  (0x36cc0,0x36cca,"Local"),(0x36cd0,0x36cee,"WlanPathMapping"),(0x36cf0,0x36cfc,"Remote"),
  (0x36d08,0x36d10,"VLMT"),(0x36d18,0x36d32,"QMIDeviceName"),(0x36d40,0x36d56,"NumChildren"),
  (0x36e18,0x36e4c,"pd_dump_wlan_process.*.elf"),(0x36e50,0x36eb0,CONTAINING),
  (0x36eb8,0x36eec,"pd_dump_wlan_process.count"),(0x36f00,0x36f24,"pd_dump*audio*.elf"),
  (0x36f28,0x36f88,ADSP_PATH),(0x36f90,0x36fc6,"pd_dump_audio_process.count"),
  (0x36fe0,0x37008,"pd_dump*charger*.elf"),(0x37010,0x3704a,"pd_dump_charger_process.count"),
  (0x3705e,0x37086,"Hpd_dump*sensor*.elf")],
 "ti":[(0x36ae8,0x36b20,"WaitForVolStartupAppComplete"),(0x36b28,0x36b3c,"FirmwareID"),
  (0x36b40,0x36b4a,"Local"),(0x36b50,0x36b6e,"WlanPathMapping"),(0x36b70,0x36b7c,"Remote"),
  (0x36b88,0x36b90,"VLMT"),(0x36b98,0x36bb2,"QMIDeviceName"),(0x36bc0,0x36bd6,"NumChildren"),
  (0x36c98,0x36ccc,"pd_dump_wlan_process.*.elf"),(0x36cd0,0x36d30,CONTAINING),
  (0x36d38,0x36d6c,"pd_dump_wlan_process.count"),(0x36d80,0x36da4,"pd_dump*audio*.elf"),
  (0x36da8,0x36e08,ADSP_PATH),(0x36e10,0x36e46,"pd_dump_audio_process.count"),
  (0x36e60,0x36e88,"pd_dump*charger*.elf"),(0x36e90,0x36eca,"pd_dump_charger_process.count"),
  (0x36ede,0x36f06,"Hpd_dump*sensor*.elf")]}
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x19, 12, 2.0, 45.0

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def check_census(expect_containing=CONTAINING):
    datas = {}
    for label, rel, size, want, hit in FILES:
        p = ROOT / rel
        assert p.exists() and p.stat().st_size == size and sha(p) == want, f"{label} sha/size MATCH (drift headline)"
        print(f"SHA {label} size={size} sha256={want} MATCH")
        datas[label] = p.read_bytes()
    print("TASK1 containing runs (lane18 basis):")
    for label, rel, size, want, hit in FILES:
        d = datas[label]; U = [(s,e,t) for s,e,_enc,t in uruns(d)]
        idx = [i for i,(s,e,t) in enumerate(U) if s <= hit < e][0]
        cs, ce, ct = U[idx]
        assert (cs, ce) == lane18.CONTAINING_SPAN[label] and ct == expect_containing, f"{label} containing span/text exact"
        print(f"  CONTAINING {label} [{hex(cs)}..{hex(ce)}) {ct!r}")
    # Task2 TFTP
    print("TASK2 TFTP census (U>=4 CI, A>=8 CI):")
    for label, rel, size, want, hit in FILES:
        d = datas[label]
        U = [(s,e,t) for s,e,_enc,t in uruns(d)]
        A = [(s,e,t) for s,e,_enc,t in aruns6(d) if len(t) >= 8]
        tU = [(s,t) for s,e,t in U if "tftp" in t.lower()]
        tA = [(s,t) for s,e,t in A if "tftp" in t.lower()]
        assert tU == TFTP_U[label] and len(tU) == 3 and tA == [], f"{label} TFTP U x3 / A x0 exact"
        cl = {k: sum(k in t.lower() for _,t in tU) for k in ("ramdumps","rfs","qualcomm")}
        assert cl == {"ramdumps":2,"rfs":2,"qualcomm":2}, f"{label} TFTP class counts exact"
        print(f"  TFTP {label} U={len(tU)} A={len(tA)} class ramdumps={cl['ramdumps']} rfs={cl['rfs']} QUALCOMM={cl['qualcomm']}")
        for s,t in tU[:12]: print(f"    TFTP-U {label} {hex(s)} {t!r}")
    # Task3 pd_dump
    print("TASK3 pd_dump census (U CS+CI, A>=8 CS):")
    pd_sets = {}
    for label, rel, size, want, hit in FILES:
        d = datas[label]
        U = [(s,e,t) for s,e,_enc,t in uruns(d)]
        A = [(s,e,t) for s,e,_enc,t in aruns6(d) if len(t) >= 8]
        cs = [(s,t) for s,e,t in U if "pd_dump" in t]
        ci = [(s,t) for s,e,t in U if "pd_dump" in t.lower()]
        aa = [(s,t) for s,e,t in A if "pd_dump" in t]
        assert len(cs) == 9 and len(ci) == 9 and aa == [], f"{label} pd_dump U-CS9 U-CI9 A0 exact"
        assert [(s) for s,_t in cs] == PD_OFFS[label] and [t for _s,t in cs] == PD_TEXTS, f"{label} pd U offsets/texts exact"
        pd_sets[label] = {t for _s,t in cs}
        print(f"  PD {label} U-CS={len(cs)} U-CI={len(ci)} A-CS={len(aa)} first@{hex(cs[0][0])}")
        for s,t in cs[:15]: print(f"    PD-U {label} {hex(s)} {t!r}")
    shared = pd_sets["base"] & pd_sets["ti"]
    assert len(shared) == 9 and shared == set(PD_TEXTS), "pd U shared-exact-text set x9 (all) exact"
    print(f"  PD shared-exact-U-texts x{len(shared)} base-only={sorted(pd_sets['base']-pd_sets['ti'])} ti-only={sorted(pd_sets['ti']-pd_sets['base'])}")
    # Task4 ram512
    print("TASK4 ramdumps +-512 overlapping U-runs (first15/file quoted; 2/file unquoted stated):")
    for label, rel, size, want, hit in FILES:
        d = datas[label]
        U = [(s,e,t) for s,e,_enc,t in uruns(d)]
        win = [(s,e,t) for s,e,t in U if s < hit+512 and e > hit-512]
        assert win == RAM512[label] and len(win) == 17, f"{label} ram512 x17 exact"
        elf = sum("elf" in t for _,_,t in win); cnt = sum("count" in t for _,_,t in win)
        assert (elf, cnt) == (4,3), f"{label} ram512 elf4/count3 (CS) exact"
        print(f"  RAM512 {label} n={len(win)} elf={elf} count={cnt}")
        for s,e,t in win[:15]: print(f"    RAM512 {label} {hex(s)}..{hex(e)} {t!r}")
        print(f"    RAM512-UNQUOTED {label} offsets={[hex(s) for s,_,_ in win[15:]]} (cap15)")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    pat = (BS.join(["rfs","msm","mpss"])).encode("utf-16le")
    for i in range(N_FUZZ):
        label, rel, size, want, hit = FILES[i % 2]; kind = i % 7; t0 = time.monotonic()
        orig = datas[label][hit-512:hit+512]
        try:
            mutated = mut_region(orig, rng, kind)
            path = TMP / f"fuzz-case-{i:02d}.bin"; path.write_bytes(mutated)
            data = path.read_bytes()
            assert data == mutated, "scratch readback == mutated copy"
            classifier_sanity(data)
            U = uruns(data)
            assert len(U)*8 <= len(data), "uruns count bounded n*8<=len"
            sub = data.find(pat)
            if sub >= 0:
                s,e,t = maximal_urun(data, sub)
                assert 0 <= s <= sub < e <= len(data), "extracted containing run in-buffer"
            el = time.monotonic() - t0; maxt = max(maxt, el)
            assert el <= CASE_MAX_S, f"elapsed {el:.3f}s <=2s"
            print(f"FUZZ case={i:02d} file={label} kind={lane10.fuzz9.REGION_KINDS[kind]} len={len(data)} "
                  f"uruns={len(U)} rfs_sub={sub} elapsed={el:.3f}s OK")
        except AssertionError as ex:
            violations.append(f"case-{i:02d}({label}): AssertionError: {ex}")
            print(f"FUZZ case={i:02d} file={label} VIOLATION {ex}")
        except Exception as ex:
            violations.append(f"case-{i:02d}({label}): {type(ex).__name__}: {ex}")
            print(f"FUZZ case={i:02d} file={label} VIOLATION {type(ex).__name__}: {ex}")
    wall = time.monotonic() - t_start
    print(f"FUZZ-DONE seed=0x19 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
    for v in violations: print(f"  VIOLATION {v}")
    assert wall <= WALL_MAX_S, f"wall {wall:.3f}s <=45s"
    assert violations == [], f"fuzz violations x{len(violations)} must be 0"
    return wall, maxt

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed-expectation.txt").write_text(f"{VERDICT}\nmutated containing-run text\n")
            check_census(expect_containing="FLIPPED-TEXT")  # must FAIL
            print("FAIL unexpected: seed passed"); return 1
        datas = check_census()
        wall, maxt = run_fuzz(datas)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane19)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; containing identical both; TFTP U3/A0 class2/2/2 each; pd U9 shared9 A0; "
              f"ram512 17/17 elf4count3; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
