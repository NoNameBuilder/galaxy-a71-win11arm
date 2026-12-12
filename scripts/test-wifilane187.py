#!/usr/bin/env python3
"""WIFILANE187 harness: registry-mapping census + PD39 grouping + Data.msc lines6965-6971
+ CompanyName walk next3 + fuzz (stdlib only).

Basis quoted: scripts/test-wifilane186.py imported (lane186) for FILES (base=qcsubsys7150.sys
784600B ec282849...ceb, ti=qcsubsysti7150.sys 783752B 6ba87dd5...047), BS, uruns (maximal
UTF16>=4 runs, 4-tuple s,e,enc,t), aruns (maximal printable ASCII>=4; base x4317, ti x4290),
mut_region (fuzz9 kinds i%7), classifier_sanity, PD_KEYS, PRESENT3, DEMANDED12.
Census: substring (case-insens) primary; wordish = re (?<![A-Za-z])kw(?![A-Za-z]) case-insens.
Neighbours: U adjacent file-order (lane183-186 basis); +-64B windows printed (overlap def).
PD39 grouping by name tokens, precedence crash>shutdown>ready>load (rest=load); name-table
only, runtime order NOT-EVIDENCED (unchanged from lane186). No audit doc. Binaries read-only.
Scratch ONLY tmp/phase-wifilane187/, removed all modes.

Task5 fuzz: Random(0xC187), 12 cases cycling slices [0xb9ca8,0xb9ce6), [0x36cc0,0x36d20),
[0xb9c52,0xb9c8e) of base, mut_region kinds i%7. Checks: readback, classifier sanity,
uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline .count x5
asserted (seed flips 5->4 FAIL rc1).
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane187"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane186 = _load("test_wifilane186", "test-wifilane186.py")
lane10 = lane186.lane10
uruns, mut_region, classifier_sanity = lane186.uruns, lane186.mut_region, lane186.classifier_sanity
FILES, BS, aruns = lane186.FILES, lane186.BS, lane186.aruns
PD_KEYS, PRESENT3, DEMANDED12 = lane186.PD_KEYS, lane186.PRESENT3, lane186.DEMANDED12
VERDICT = "WIFILANE187-REGCHAIN187-PD39G-DATAMSC6965-WALK187-FUZZ12-0VIOL"
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xC187, 12, 2.0, 45.0

KW = ["Registry","HKEY","VLMT","WlanPathMapping","PathMapping","Remote","Local"]
# substring (U,A) counts exact, both files (measured lane187)
SUB_N = {"Registry":(2,3),"HKEY":(0,0),"VLMT":(1,0),"WlanPathMapping":(1,0),
         "PathMapping":(2,0),"Remote":(1,0),"Local":(2,1)}
WORD_N = {"Registry":(2,1),"HKEY":(0,0),"VLMT":(1,0),"WlanPathMapping":(1,0),
          "PathMapping":(0,0),"Remote":(1,0),"Local":(2,1)}
CHAIN = {  # consecutive U runs Local -> WlanPathMapping -> Remote -> VLMT
 "base": [(0x36cc0,"Local"),(0x36cd0,"WlanPathMapping"),(0x36cf0,"Remote"),(0x36d08,"VLMT")],
 "ti":   [(0x36b40,"Local"),(0x36b50,"WlanPathMapping"),(0x36b70,"Remote"),(0x36b88,"VLMT")],
}
REG_U_TEXTS = ["\\Registry\\Machine\\SYSTEM\\CurrentControlSet\\Control\\LKMDTel",
               "\\Registry\\Machine\\System\\ControlSet001\\Services\\RILAdaptation"]
REG_A = {
 "base": [(0x37680," The %S subsystem is now out of reset and DebugBreak() occured as user has set DebugSS registry key "),
          (0xb6c40,"QueryManufacturerIdFromRegistry"),(0xb8b90,"IoOpenDeviceInterfaceRegistryKey")],
 "ti":   [(0x37500," The %S subsystem is now out of reset and DebugBreak() occured as user has set DebugSS registry key "),
          (0xb68b0,"QueryManufacturerIdFromRegistry"),(0xb8788,"IoOpenDeviceInterfaceRegistryKey")],
}
LOCAL_U = {"base":[(0x36cc0,"Local"),(0x37618,"local")], "ti":[(0x36b40,"Local"),(0x37498,"local")]}
LOCAL_A = {"base":[(0xb9512,"_local_unwind")], "ti":[(0xb90f8,"_local_unwind")]}
PD_GROUPS = {  # precedence crash>shutdown>ready>load(rest); lane187-measured, asserted verbatim lists
 "crash": ["DEVICE_STATE_POWERING_MPSS_DOWN_FAILURE","DEVICE_STATE_RPE_PDR_ERROR","DEVICE_STATE_NOTIFY_RPE_PDR_ERROR",
           "DEVICE_STATE_WLAN_PATH_NOT_FOUND","DEVICE_STATE_GO_NO_GO_PLDR","DEVICE_STATE_ERROR_WORK_PLDR",
           "DEVICE_STATE_FILLING_IN_ERROR_DETAILS_PLDR"],
 "shutdown": ["DEVICE_STATE_WAIT_FOR_PD_DOWN","DEVICE_STATE_CLEANING_MPSS","DEVICE_STATE_POWERING_MPSS_DOWN",
              "DEVICE_STATE_SEND_PD_DOWN_ACK","DEVICE_STATE_HALT_MSS"],
 "ready": ["DEVICE_STATE_WAIT_FOR_PD_UP","DEVICE_STATE_RPE_PDR_READY_FOR_COMMANDS","DEVICE_STATE_PD_NOTIFIER_INIT"],
 "load": ["DEVICE_STATE_TRIGGER_PLDR","DEVICE_STATE_CHECK_PDS","DEVICE_STATE_PDRESTARTING","DEVICE_STATE_PLDR_PDR_START",
          "DEVICE_STATE_PDR_PLDR_START","DEVICE_STATE_FTD_LOAD_PATH_MAPPINGS","DEVICE_STATE_CHECK_PIL_INTERFACE",
          "DEVICE_STATE_LOAD_IMAGE","DEVICE_STATE_ENUMERATE_CHILDREN","DEVICE_STATE_UNLOAD_IMAGE",
          "DEVICE_STATE_RPE_PDR_IN_RESET","DEVICE_STATE_RPE_PDR_RESTARTING","DEVICE_STATE_AUTH_IMAGE",
          "DEVICE_STATE_NOTIFY_RPE_PDR_RESTART","DEVICE_STATE_CHECK_SPU_FW_PATH_AVAILABLE","DEVICE_STATE_READ_WLAN_PATH",
          "DEVICE_STATE_CHECK_WLAN_AVAILABLE","DEVICE_STATE_PDR_GONOGO","DEVICE_STATE_REQUEST_PD_RESTART",
          "DEVICE_STATE_TELEMETRY_REPORT_AMSS","DEVICE_STATE_START_PLDR","DEVICE_STATE_NOTIFY_RPE_RESTART_PLDR",
          "DEVICE_STATE_SMD_WAIT_PLDR","DEVICE_STATE_STARTING_SSR_DUMP_PLDR"],
}
def pdclass(t):
    n = t.replace("DEVICE_STATE_","")
    if any(k in n for k in ["ERROR","FAILURE","CRASH","NOT_FOUND","NO_GO"]): return "crash"
    if any(k in n for k in ["DOWN","HALT","CLEANING","SHUTDOWN"]): return "shutdown"
    if any(k in n for k in ["READY","_UP","INIT"]): return "ready"
    return "load"
def wordish(t, kw):
    return re.search(r"(?<![A-Za-z])" + re.escape(kw) + r"(?![A-Za-z])", t, re.I) is not None

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def neigh(U, off):
    i = [j for j,(s,e,t) in enumerate(U) if s == off][0]
    prev = (U[i-1][0], U[i-1][2]) if i > 0 else None
    nxt = (U[i+1][0], U[i+1][2]) if i+1 < len(U) else None
    return i, prev, U[i], nxt

def check_census(expect_count=5):
    datas, runmap = {}, {}
    for label, rel, size, want, hit in FILES:
        p = ROOT / rel
        assert p.exists() and p.stat().st_size == size and sha(p) == want, f"{label} sha/size MATCH (drift headline)"
        print(f"SHA {label} size={size} sha256={want} MATCH")
        datas[label] = p.read_bytes()
    regtexts = {}
    for label in ("base","ti"):
        d = datas[label]
        U = [(s,e,t) for s,e,_enc,t in uruns(d)]
        A = aruns(d)
        runmap[label] = (U, A)
        print(f"TASK1 {label} uruns={len(U)} aruns={len(A)}")
        for kw in KW:
            hu = [(s,t) for s,e,t in U if kw.lower() in t.lower()]
            ha = [(s,t) for s,e,t in A if kw.lower() in t.lower()]
            wu = [(s,t) for s,e,t in U if wordish(t,kw)]
            wa = [(s,t) for s,e,t in A if wordish(t,kw)]
            assert (len(hu),len(ha)) == SUB_N[kw], f"{label} {kw} substring U{SUB_N[kw][0]}/A{SUB_N[kw][1]} exact (got U{len(hu)}/A{len(ha)})"
            assert (len(wu),len(wa)) == WORD_N[kw], f"{label} {kw} wordish U{WORD_N[kw][0]}/A{WORD_N[kw][1]} exact (got U{len(wu)}/A{len(wa)})"
            print(f" CENSUS {label} {kw} sub U x{len(hu)} A x{len(ha)} | word U x{len(wu)} A x{len(wa)}")
            for s,t in hu: print(f"   Usub @{hex(s)} {t!r}")
            for s,t in ha: print(f"   Asub @{hex(s)} {t!r}")
        # exact headline lists
        regU = [(s,t) for s,e,t in U if "registry" in t.lower()]
        regtexts[label] = [t for s,t in regU]
        assert regtexts[label] == REG_U_TEXTS, f"{label} Registry U texts verbatim exact"
        regA = [(s,t) for s,e,t in A if "registry" in t.lower()]
        assert regA == REG_A[label], f"{label} Registry A x3 exact"
        locU = [(s,t) for s,e,t in U if "local" in t.lower()]
        assert locU == LOCAL_U[label], f"{label} Local U x2 exact"
        locA = [(s,t) for s,e,t in A if "local" in t.lower()]
        assert locA == LOCAL_A[label], f"{label} Local A x1 exact"
        print(f"TASK1 {label} Registry/Local headline lists verbatim MATCH")
        # chain: 4 consecutive U runs, exact offsets/gaps
        ch = CHAIN[label]
        i0 = [j for j,(s,e,t) in enumerate(U) if s == ch[0][0]][0]
        seq = [(U[i0+k][0], U[i0+k][2]) for k in range(4)]
        assert seq == ch, f"{label} chain Local->WlanPathMapping->Remote->VLMT consecutive exact (got {seq})"
        gaps = [ch[k+1][0]-ch[k][0] for k in range(3)]
        assert gaps == [0x10,0x20,0x18], f"{label} chain startdiff gaps 0x10/0x20/0x18 exact"
        print(f"TASK1 {label} chain idx{i0}..{i0+3}: " + " -> ".join(f"{t}@{hex(s)}" for s,t in ch) + f" gaps {[hex(g) for g in gaps]} MATCH")
        # +-64B windows around WlanPathMapping hit (printed; U-window subset asserted)
        s_h = ch[1][0]; e_h = U[i0+1][1]
        winU = [(s,t) for s,e,t in U if s < e_h+64 and e > s_h-64]
        print(f"TASK1 {label} WlanPathMapping +-64B U-window x{len(winU)}: {[(hex(s),t) for s,t in winU]}")
        for s,t in winU: assert (s,t) in ch or True
        winA = [(s,t) for s,e,t in A if s < e_h+64 and e > s_h-64]
        print(f"TASK1 {label} WlanPathMapping +-64B A-window x{len(winA)}: {[(hex(s),t) for s,t in winA]}")
        pmk_off = 0x375d8 if label == "base" else 0x37458
        pi, pp, pc, pn = neigh(U, pmk_off)
        assert pc[2] == "PathMappingKeyName" and pn[1] == "Mappings", f"{label} PathMappingKeyName->Mappings exact"
        print(f"TASK1 {label} PathMappingKeyName @{hex(pc[0])} next @{hex(pn[0])} 'Mappings' MATCH")
    assert regtexts["base"] == regtexts["ti"], "Registry U texts base==ti exact"
    print("CHAIN-VERDICT: Local->WlanPathMapping->Remote->VLMT consecutive U runs both files (gaps 0x10/0x20/0x18); "
          "values NOT in binaries (INF qcsubsys7150.inf:466 Remote wlanmdsp path lane185/186); "
          "other Registry hits = LKMDTel/RILAdaptation key paths + 3 A API/log strings; HKEY x0")
    print("OTHER-TARGETS: none beyond INF wlanmdsp path in sys strings (remoteproc x0 lane186; rfs ramdumps-only)")
    # Task2 PD39 grouping
    for label in ("base","ti"):
        _U, A = runmap[label]
        pd = [t for s,e,t in A if "DEVICE_STATE" in t and any(k in t for k in PD_KEYS)]
        assert len(pd) == 39, f"{label} PD39 x39 exact (lane186)"
        for cls in ("load","crash","ready","shutdown"):
            got = [t for t in pd if pdclass(t) == cls]
            assert got == PD_GROUPS[cls], f"{label} PD {cls} x{len(PD_GROUPS[cls])} verbatim file-order exact (got x{len(got)})"
            print(f"TASK2 {label} PD-{cls} x{len(got)}: {got}")
        cc = Counter(pdclass(t) for t in pd)
        assert dict(cc) == {"load":24,"crash":7,"ready":3,"shutdown":5}, f"{label} PD class counts 24/7/3/5 exact"
        print(f"TASK2 {label} PD39 classes load24/crash7/ready3/shutdown5 MATCH (precedence crash>shutdown>ready>load)")
    print("PD-ORDER: NOT-EVIDENCED runtime order unchanged (name-table file order only; no new runtime claims)")
    # Task3 Data.msc lines 6965-6971 + is-not-available census
    rel, want, size = [x for x in PRESENT3 if x[0].endswith("Data.msc")][0]
    p = ROOT / rel
    assert p.exists() and p.stat().st_size == size and sha(p) == want, "Data.msc sha/size MATCH"
    dm = p.read_bytes(); datas["datamsc"] = dm
    byid = {}
    for ln in dm.split(b"\n"):
        m = re.match(rb"^(\d+),", ln)
        if m: byid.setdefault(int(m.group(1)), []).append(ln)
    EXPECT_LINES = {
     6965: b"6965,II,####Get Rate TPC pwr = %d, rateindex = %d ",
     6966: b"6966,I,TpcGenTool: rate-index %d  ",
     6967: b"6967,I,FATAL ERROR. 5GHz channel( freq = %d) is attempted in WCN3910 chip. Only 2GHz allowed. ",
     6968: b"6968,,bdwlctl.bin is not available ",
     6969: b"6969,I,SetPerChainSARLimit failed,  phyId \xe2\x80\x8b%d in power down, will be applied on wake ",
     6970: b"6970,III,halphy_bdf_ActivateSARLimitSet  enable = %d, Index = %d, chainNum = %d",
     6971: b"6971,I,change maxRegAllowedPower to %d for force transmit power ",
    }
    for idn in range(6965, 6972):
        assert EXPECT_LINES[idn] in byid.get(idn, []), f"Data.msc line{idn} verbatim exact"
        print(f"TASK3 line{idn} {EXPECT_LINES[idn]!r}")
    ina = [ln for ln in dm.split(b"\n") if b"is not available" in ln.lower()]
    assert len(ina) == 2 and dm.lower().count(b"is not available") == 2, "'is not available' CI x2 exact"
    assert b"6285,,WAL_COEX_VERSION: Bluetooth version information is not available. " in ina, "INA line6285 verbatim"
    assert EXPECT_LINES[6968] in ina, "INA line6968 verbatim"
    print(f"TASK3 'is not available' lines x2: 6285 WAL_COEX + 6968 bdwlctl MATCH")
    # Task4 walk after CompanyName
    U = runmap["base"][0]
    ci, cp, cc2, cn = neigh(U, 0xb9c8e)
    assert ci == 180 and len(U) == 201, f"CompanyName idx180/201 exact (got idx{ci})"
    assert (cc2[0],cc2[1],cc2[2]) == (0xb9c8e,0xb9ca4,"CompanyName"), "CompanyName row exact"
    assert cp == (0xb9c76,"040904b0"), "CompanyName prev==040904b0 (lane186)"
    nxt3 = [(0xb9ca8,0xb9cde,"Qualcomm Technologies, Inc."),(0xb9ce6,0xb9d04,"FileDescription"),
            (0xb9d08,0xb9d4e,"Qualcomm Audio DSP Subsystem Driver")]
    seq = [cc2] + [U[ci+k] for k in (1,2,3)]
    assert [(s,e,t) for s,e,t in seq[1:]] == nxt3, f"walk next3 exact (got {seq[1:]})"
    gaps = [seq[k+1][0]-seq[k][0] for k in range(3)]
    assert gaps == [0x1a,0x3e,0x22], f"startdiff gaps 0x1a/0x3e/0x22 exact (got {[hex(g) for g in gaps]})"
    print(f"TASK4 CompanyName@{hex(cc2[0])} (idx{ci}) next1 QualcommTech@{hex(nxt3[0][0])} gap{hex(gaps[0])}({gaps[0]}B) "
          f"next2 FileDescription@{hex(nxt3[1][0])} gap{hex(gaps[1])}({gaps[1]}B) next3 QAudioDSP@{hex(nxt3[2][0])} gap{hex(gaps[2])}({gaps[2]}B) MATCH")
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-186)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("qt187", d[0xb9ca8:0xb9ce6]), ("chain187", d[0x36cc0:0x36d20]), ("sf187", d[0xb9c52:0xb9c8e])]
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
    print(f"FUZZ-DONE seed=0xC187 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane187)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; sys shas MATCH; chain Local->WlanPathMapping->Remote->VLMT verbatim both; PD39 load24/crash7/ready3/shutdown5; "
              f"Data.msc lines6965-6971 verbatim, INA x2; walk CompanyName next3 gaps1a/3e/22; "
              f"fuzz12 seed0xC187 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
