#!/usr/bin/env python3
"""WIFILANE188 harness: version-island walk to LAST + VLMT/registry contexts + SubC x2 + fuzz (stdlib only).

Basis quoted: scripts/test-wifilane187.py imported (lane187) for FILES (base=qcsubsys7150.sys
784600B ec282849...ceb, ti=qcsubsysti7150.sys 783752B 6ba87dd5...047), BS, uruns (maximal
UTF16>=4 runs, 4-tuple s,e,enc,t), aruns (maximal printable ASCII>=4), mut_region (fuzz9 kinds
i%7), classifier_sanity. Walk = adjacent uruns file-order (lane183-187 basis); gaps = startdiff.
Windows = runs overlapping [hit_start-N, hit_end+N) (overlap def). No audit doc. Binaries
read-only. Scratch ONLY tmp/phase-wifilane188/, removed all modes.

Task4 fuzz: Random(0xC188), 12 cases cycling slices [0xb9ce6,0xb9d08), [0x36c88,0x36d88),
[0xbdb00,0xbdc00) of base, mut_region kinds i%7. Checks: readback, classifier sanity,
uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline .count x5
asserted (seed flips 5->4 FAIL rc1).
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane188"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane187 = _load("test_wifilane187", "test-wifilane187.py")
lane10 = lane187.lane10
uruns, mut_region, classifier_sanity = lane187.uruns, lane187.mut_region, lane187.classifier_sanity
FILES, BS, aruns = lane187.FILES, lane187.BS, lane187.aruns
VERDICT = "WIFILANE188-WALKAST19-VLMT188-SUBC2-FUZZ12-0VIOL"
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xC188, 12, 2.0, 45.0

# FileDescription idx182 -> LAST idx200 (19 runs, 0-based), (s,e,text) exact lane188-measured
WALK = [(0xb9ce6,0xb9d04,"FileDescription"),(0xb9d08,0xb9d4e,"Qualcomm Audio DSP Subsystem Driver"),
 (0xb9d56,0xb9d6c,"FileVersion"),(0xb9d70,0xb9d8a,"1.0.1020.0000"),(0xb9d92,0xb9daa,"InternalName"),
 (0xb9dac,0xb9dcc,"qcsubsys7180.sys"),(0xb9dd6,0xb9df2,"LegalCopyright"),
 (0xb9df4,0xb9e7a,"Copyright (C) 2013 Qualcomm Technologies, Inc. All rights reserved."),
 (0xb9e82,0xb9ea2,"OriginalFilename"),(0xb9ea4,0xb9ec4,"qcsubsys7180.sys"),(0xb9ece,0xb9ee4,"ProductName"),
 (0xb9ee8,0xb9f0e,"Qualcomm Snapdragon"),(0xb9f16,0xb9f32,"ProductVersion"),(0xb9f34,0xb9f4e,"1.0.1020.0000"),
 (0xb9f56,0xb9f6c,"VarFileInfo"),(0xb9f76,0xb9f8c,"Translation"),(0xbdb7a,0xbdb82,"SubC"),
 (0xbdfe4,0xbdffa,"Qualcomm In"),(0xbee60,0xbee68,"SubC")]
WALK_GAPS = [0x22,0x4e,0x1a,0x22,0x1a,0x2a,0x1e,0x8e,0x22,0x2a,0x1a,0x2e,0x1e,0x22,0x20,0x3c04,0x46a,0xe7c]
SENDPD1 = "[HLOS] Failure in SendPDRestartRequestMsg with qmi error: QMI_ERR_DISABLED_V01"
VLMT_WIN_U = {
 "base": [(0x36c68,"WaitForVolStartupAppComplete"),(0x36ca8,"FirmwareID"),(0x36cc0,"Local"),
          (0x36cd0,"WlanPathMapping"),(0x36cf0,"Remote"),(0x36d08,"VLMT"),(0x36d18,"QMIDeviceName"),
          (0x36d40,"NumChildren")],
 "ti":   [(0x36ae8,"WaitForVolStartupAppComplete"),(0x36b28,"FirmwareID"),(0x36b40,"Local"),
          (0x36b50,"WlanPathMapping"),(0x36b70,"Remote"),(0x36b88,"VLMT"),(0x36b98,"QMIDeviceName"),
          (0x36bc0,"NumChildren")],
}
VLMT_WIN_A = {
 "base": [(0x36d00,"NULL"),(0x36d58,"msm/modem/wlan_pd"),(0x36d70,SENDPD1)],
 "ti":   [(0x36b80,"NULL"),(0x36bd8,"msm/modem/wlan_pd"),(0x36bf0,SENDPD1)],
}
CHAIN_OFF = {"base":{"Local":0x36cc0,"WlanPathMapping":0x36cd0,"Remote":0x36cf0,"VLMT":0x36d08},
             "ti":{"Local":0x36b40,"WlanPathMapping":0x36b50,"Remote":0x36b70,"VLMT":0x36b88}}
REG_OFF = {"base":{"LKMDTel":0xb68b0,"RILAdaptation":0xb70f8}, "ti":{"LKMDTel":0xb6520,"RILAdaptation":0xb6d68}}
REG_WIN_U = {
 "base": {"LKMDTel":[(0xb6888,"MaxReportSizeInMB"),(0xb68b0,"\\Registry\\Machine\\SYSTEM\\CurrentControlSet\\Control\\LKMDTel")],
          "RILAdaptation":[(0xb70d0,"Buffers"),(0xb70f8,"\\Registry\\Machine\\System\\ControlSet001\\Services\\RILAdaptation"),
                           (0xb7178,"ChildRemoval"),(0xb7198,"SupriseRemoval"),(0xb71b8,"SurpriseRemovePD")]},
 "ti":   {"LKMDTel":[(0xb64f8,"MaxReportSizeInMB"),(0xb6520,"\\Registry\\Machine\\SYSTEM\\CurrentControlSet\\Control\\LKMDTel")],
          "RILAdaptation":[(0xb6d40,"Buffers"),(0xb6d68,"\\Registry\\Machine\\System\\ControlSet001\\Services\\RILAdaptation"),
                           (0xb6de8,"ChildRemoval"),(0xb6e08,"SupriseRemoval"),(0xb6e28,"SurpriseRemovePD")]},
}
REG_WIN_A = {
 "base": {"LKMDTel":[(0xb6858,"LKMDTEL: ZwOpenKey failed with scode 0x%x"),
                     (0xb6928,"LKMDTEL: Secondary size updated. Max Report Size = %d, Max Secondary Data Size = %d"),
                     (0xb6980,"LKMDTEL: LkmdTelpWriteDumpFile: WerLiveKernelOpenDumpFile failed, status 0x%X")],
          "RILAdaptation":[(0xb7090,"ssr:modem:before_shutdown"),(0xb70b0,"ssr:modem:before_powerup"),
                           (0xb70e0,"LoadBufferConfig")]},
 "ti":   {"LKMDTel":[(0xb64c8,"LKMDTEL: ZwOpenKey failed with scode 0x%x"),
                     (0xb6598,"LKMDTEL: Secondary size updated. Max Report Size = %d, Max Secondary Data Size = %d"),
                     (0xb65f0,"LKMDTEL: LkmdTelpWriteDumpFile: WerLiveKernelOpenDumpFile failed, status 0x%X")],
          "RILAdaptation":[(0xb6d00,"ssr:modem:before_shutdown"),(0xb6d20,"ssr:modem:before_powerup"),
                           (0xb6d50,"LoadBufferConfig")]},
}
SUBC = {"base":[(0xbdb7a,"SubC"),(0xbee60,"SubC")], "ti":[(0xbdcbf,"SubC"),(0xbebe2,"SubC")]}

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def neigh(U, off):
    i = [j for j,(s,e,t) in enumerate(U) if s == off][0]
    prev = (U[i-1][0], U[i-1][2]) if i > 0 else None
    nxt = (U[i+1][0], U[i+1][2]) if i+1 < len(U) else None
    return i, prev, U[i], nxt
def overlap(runs, s, e, n):
    return [(a,t) for a,b,t in runs if a < e+n and b > s-n]

def check_census(expect_count=5):
    datas, runmap = {}, {}
    for label, rel, size, want, hit in FILES:
        p = ROOT / rel
        assert p.exists() and p.stat().st_size == size and sha(p) == want, f"{label} sha/size MATCH (drift headline)"
        print(f"SHA {label} size={size} sha256={want} MATCH")
        datas[label] = p.read_bytes()
        runmap[label] = ([(s,e,t) for s,e,_enc,t in uruns(datas[label])], aruns(datas[label]))
    U, A = runmap["base"]
    # Task1 version-island walk FileDescription -> LAST
    i0 = [j for j,(s,e,t) in enumerate(U) if s == 0xb9ce6][0]
    assert i0 == 182 and len(U) == 201 and len(U)-i0 == 19, f"FileDescription idx182, remaining x19 exact (idx{i0}, total {len(U)})"
    tail = U[i0:]
    assert tail == WALK, "walk FileDescription->LAST x19 (s,e,text) exact verbatim"
    gaps = [tail[k+1][0]-tail[k][0] for k in range(len(tail)-1)]
    assert gaps == WALK_GAPS, f"walk startdiff gaps x18 exact (got {[hex(g) for g in gaps]})"
    for k,(s,e,t) in enumerate(tail):
        g = hex(gaps[k-1]) if k > 0 else "-"
        print(f" WALK idx{i0+k} @{hex(s)}..{hex(e)} len{len(t)} gap={g} {t!r}")
    li, lp, lc, ln = neigh(U, 0xbee60)
    assert li == len(U)-1 == 200 and ln is None, "LAST idx200/201 next=None recheck exact"
    assert lc == (0xbee60,0xbee68,"SubC") and lp == (0xbdfe4,"Qualcomm In"), "LAST SubC row/prev exact (lane183-187 basis)"
    print(f"TASK1 walk complete x19 idx182..200 LAST SubC@{hex(lc[0])} next=None MATCH (Translation->SubC gap0x3c04 island break)")
    # Task3 SubC x2 islands (both files, U containing CI)
    for label in ("base","ti"):
        UU, _AA = runmap[label]
        hits = [(s,t) for s,e,t in UU if "subc" in t.lower()]
        assert hits == SUBC[label], f"{label} SubC-containing U x2 exact (got {hits})"
        for s,t in hits: assert t == "SubC" and len(t) == 4, f"{label} SubC exact text/len4"
        print(f"TASK3 {label} SubC x2 exact {[hex(s) for s,t in hits]} MATCH (restart-island tokens)")
    si, sp, sc, sn = neigh(U, 0xbdb7a)
    assert sp == (0xb9f76,"Translation") and sn == (0xbdfe4,"Qualcomm In"), "first SubC island prev/next exact"
    print(f"TASK3 base first-SubC idx{si} prev Translation@{hex(sp[0])} next QualcommIn@{hex(sn[0])} MATCH")
    # Task2 VLMT +-128 + ti mapping offsets + LKMDTel/RIL +-96
    for label in ("base","ti"):
        UU, AA = runmap[label]
        vo = CHAIN_OFF[label]["VLMT"]
        ve = [e for s,e,t in UU if s == vo][0]
        winU = overlap(UU, vo, ve, 128); winA = overlap(AA, vo, ve, 128)
        assert winU == VLMT_WIN_U[label], f"{label} VLMT +-128B U-window x8 exact (got x{len(winU)})"
        assert winA == VLMT_WIN_A[label], f"{label} VLMT +-128B A-window x3 exact (got x{len(winA)})"
        vi, vp, vc, vn = neigh(UU, vo)
        assert vi == 25 and vc[2] == "VLMT" and vp[1] == "Remote" and vn[1] == "QMIDeviceName", f"{label} VLMT idx25 prev/next exact"
        print(f"TASK2 {label} VLMT@{hex(vo)} idx25 Uwindow128 x8 {[(hex(s),t) for s,t in winU]} MATCH")
        print(f"TASK2 {label} VLMT Awindow128 x3 {[(hex(s),t) for s,t in winA]} MATCH")
        for name in ("LKMDTel","RILAdaptation"):
            off = REG_OFF[label][name]
            e2 = [e for s,e,t in UU if s == off][0]
            wu = overlap(UU, off, e2, 96); wa = overlap(AA, off, e2, 96)
            assert wu == REG_WIN_U[label][name], f"{label} {name} +-96B U-window exact (got x{len(wu)})"
            assert wa == REG_WIN_A[label][name], f"{label} {name} +-96B A-window exact (got x{len(wa)})"
            print(f"TASK2 {label} {name}@{hex(off)} Uwindow96 x{len(wu)} Awindow96 x{len(wa)} MATCH")
            for s,t in wu: print(f"   REG-U @{hex(s)} {t!r}")
            for s,t in wa: print(f"   REG-A @{hex(s)} {t!r}")
        for kw, boff in CHAIN_OFF[label].items():
            hh = [(s,t) for s,e,t in UU if t == kw]
            assert hh == [(boff,kw)], f"{label} exact-run {kw} x1 @{hex(boff)} exact"
    deltas = {kw: CHAIN_OFF["base"][kw]-CHAIN_OFF["ti"][kw] for kw in CHAIN_OFF["base"]}
    assert set(deltas.values()) == {0x180}, f"mapping chain uniform base-ti delta 0x180 exact (got {deltas})"
    print(f"TASK2 ti mapping offsets vs base: uniform delta 0x180 {deltas} MATCH "
          f"(Local {hex(CHAIN_OFF['ti']['Local'])}, WlanPathMapping {hex(CHAIN_OFF['ti']['WlanPathMapping'])}, "
          f"Remote {hex(CHAIN_OFF['ti']['Remote'])}, VLMT {hex(CHAIN_OFF['ti']['VLMT'])})")
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-187)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("walk188", d[0xb9ce6:0xb9d08]), ("vlmt188", d[0x36c88:0x36d88]), ("subc188", d[0xbdb00:0xbdc00])]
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
    print(f"FUZZ-DONE seed=0xC188 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane188)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; sys shas MATCH; walk FileDescription->LAST x19 verbatim gaps exact, LAST SubC@bee60 next=None; "
              f"VLMT windows verbatim both (ti delta 0x180 uniform); SubC x2 both files; "
              f"fuzz12 seed0xC188 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
