#!/usr/bin/env python3
"""WIFILANE186 harness: DEVICE_STATE census + PD neighbours + path-mapping targets
+ Data.msc bdwlctl context + VS_VERSION_INFO walk next3 + fuzz (stdlib only).

Basis quoted: scripts/test-wifilane185.py imported (lane185) for FILES (base=qcsubsys7150.sys
784600B ec282849...ceb, ti=qcsubsysti7150.sys 783752B 6ba87dd5...047), BS, uruns (maximal
UTF16>=4 runs, 4-tuple s,e,enc,t), mut_region (fuzz9 kinds i%7), classifier_sanity, aruns
(maximal printable ASCII>=4; base x4317, ti x4290), PRESENT3 (Data.msc sha/size), DEMANDED12.
Neighbour windows: A-runs overlapping [hit_start-96, hit_end+96) (overlap def); FTD window
[hit-160, hit_end+160) start-in-window. U neighbours: adjacent uruns file-order (lane183-185
basis); gaps = startdiff. String census only: runtime sequence NOT-EVIDENCED beyond name-table
file order. No audit doc. Binaries read-only. Scratch ONLY tmp/phase-wifilane186/.

Task5 fuzz: Random(0xC186), 12 cases cycling slices [0xb9bf6,0xb9c52), [0xb9b3c,0xb9bf6),
[0x47508,0x475e0) of base, mut_region kinds i%7. Checks: readback, classifier sanity,
uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline .count x5
asserted (seed flips 5->4 FAIL rc1).
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane186"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane185 = _load("test_wifilane185", "test-wifilane185.py")
lane10 = lane185.lane10
uruns, mut_region, classifier_sanity = lane185.uruns, lane185.mut_region, lane185.classifier_sanity
FILES, BS, aruns, PRESENT3, DEMANDED12 = lane185.FILES, lane185.BS, lane185.aruns, lane185.PRESENT3, lane185.DEMANDED12
VERDICT = "WIFILANE186-DSTATE151-PDNEIGH186-DATAMSC6968-WALK186-FUZZ12-0VIOL"
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xC186, 12, 2.0, 45.0

# exact token offsets per file
TOK = {
 "base": {"wlanpath":0x36cd0, "msm":0x36d58, "crash":0x36e08,
          "ftd_load":0x47558, "ftd_loaded":0x48b20, "merged":(0x46fe7,"eDEVICE_STATE_WAIT_FOR_SMP2P_BOTH"),
          "local":(224448,"Local"), "remote":(224496,"Remote"), "vlmt":(224520,"VLMT"),
          "pmk":0x375d8},
 "ti":   {"wlanpath":0x36b50, "msm":0x36bd8, "crash":0x36c88,
          "ftd_load":0x472e8, "ftd_loaded":0x488b0, "merged":(0x46d77,"eDEVICE_STATE_WAIT_FOR_SMP2P_BOTH"),
          "local":(224064,"Local"), "remote":(224112,"Remote"), "vlmt":(224136,"VLMT"),
          "pmk":0x37458},
}
HEAD_STATE = {  # (text, base_off, ti_off) headline DEVICE_STATE tokens
 "DEVICE_STATE_FTD_LOAD_PATH_MAPPINGS":(0x47558,0x472e8),
 "DEVICE_STATE_CHECK_PIL_INTERFACE":(0x47580,0x47310),
 "DEVICE_STATE_LOAD_IMAGE":(0x475a8,0x47338),
 "DEVICE_STATE_ENUMERATE_CHILDREN":(0x475c0,0x47350),
 "DEVICE_STATE_UNLOAD_IMAGE":(0x475e0,0x47370),
 "DEVICE_STATE_AUTH_IMAGE":(0x477e8,0x47578),
 "DEVICE_STATE_READ_WLAN_PATH":(0x47ad8,0x47868),
 "DEVICE_STATE_WLAN_PATH_NOT_FOUND":(0x47af8,0x47888),
 "DEVICE_STATE_CHECK_WLAN_AVAILABLE":(0x47b20,0x478b0),
 "DEVICE_STATE_CHECK_SPU_FW_PATH_AVAILABLE":(0x47a70,0x47800),
 "DEVICE_STATE_PD_NOTIFIER_INIT":(0x479c0,0x47750),
 "DEVICE_STATE_REQUEST_PD_RESTART":(0x47c58,0x479e8),
 "DEVICE_STATE_WAIT_FOR_PD_UP":(0x47128,0x46eb8),
 "DEVICE_STATE_WAIT_FOR_PD_DOWN":(0x47078,0x46e08),
 "DEVICE_STATE_HALT_MSS":(0x480a0,0x47e30),
 "DEVICE_STATE_POWERING_MPSS_DOWN":(0x47430,0x471c0),
}
PD_KEYS = ["_PD","PIL","WLAN","FTD","LOAD_IMAGE","AUTH_IMAGE","SPU_FW","ENUMERATE","MSS","MPSS","PLDR","PDR"]
SENDPD1 = "[HLOS] Failure in SendPDRestartRequestMsg with qmi error: QMI_ERR_DISABLED_V01"
SENDPD2 = "[HLOS] Failure in SendPDRestartRequestMsg with qmi error: (0x%X)"
NEIGH_MSM = {  # overlap window [s-96,e+96): (off,text) exact, file order
 "base": [(0x36d00,"NULL"),(0x36d58,"msm/modem/wlan_pd"),(0x36d70,SENDPD1),(0x36dc0,SENDPD2)],
 "ti":   [(0x36b80,"NULL"),(0x36bd8,"msm/modem/wlan_pd"),(0x36bf0,SENDPD1),(0x36c40,SENDPD2)],
}
NEIGH_CRASH = {
 "base": [(0x36d70,SENDPD1),(0x36dc0,SENDPD2),(0x36e08,"WLAN_PD_CRASH")],
 "ti":   [(0x36bf0,SENDPD1),(0x36c40,SENDPD2),(0x36c88,"WLAN_PD_CRASH")],
}
FTD_WIN = {  # A-runs start-in [hit-160, hit_end+160) around DEVICE_STATE_FTD_LOAD_PATH_MAPPINGS
 "base": [(0x474d8,"DEVICE_STATE_ENTRY"),(0x474f0,"DEVICE_STATE_EXIT"),
          (0x47508,"DEVICE_STATE_CHECK_INTERFACES"),(0x47528,"DEVICE_STATE_CHECK_RPEN_CONNECTION_STATUS"),
          (0x47558,"DEVICE_STATE_FTD_LOAD_PATH_MAPPINGS"),(0x47580,"DEVICE_STATE_CHECK_PIL_INTERFACE"),
          (0x475a8,"DEVICE_STATE_LOAD_IMAGE"),(0x475c0,"DEVICE_STATE_ENUMERATE_CHILDREN"),
          (0x475e0,"DEVICE_STATE_UNLOAD_IMAGE"),(0x47600,"DEVICE_STATE_RPE_IN_RESET")],
 "ti":   [(0x47268,"DEVICE_STATE_ENTRY"),(0x47280,"DEVICE_STATE_EXIT"),
          (0x47298,"DEVICE_STATE_CHECK_INTERFACES"),(0x472b8,"DEVICE_STATE_CHECK_RPEN_CONNECTION_STATUS"),
          (0x472e8,"DEVICE_STATE_FTD_LOAD_PATH_MAPPINGS"),(0x47310,"DEVICE_STATE_CHECK_PIL_INTERFACE"),
          (0x47338,"DEVICE_STATE_LOAD_IMAGE"),(0x47350,"DEVICE_STATE_ENUMERATE_CHILDREN"),
          (0x47370,"DEVICE_STATE_UNLOAD_IMAGE"),(0x47390,"DEVICE_STATE_RPE_IN_RESET")],
}
RFS_U = {
 "base": [(0x36e50,"\\DriverData\\QUALCOMM\\TFTP\\rfs\\msm\\mpss\\ramdumps\\"),
          (0x36f28,"\\DriverData\\QUALCOMM\\TFTP\\rfs\\msm\\adsp\\ramdumps\\")],
 "ti":   [(0x36cd0,"\\DriverData\\QUALCOMM\\TFTP\\rfs\\msm\\mpss\\ramdumps\\"),
          (0x36da8,"\\DriverData\\QUALCOMM\\TFTP\\rfs\\msm\\adsp\\ramdumps\\")],
}

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def neigh(U, off):
    i = [j for j,(s,e,t) in enumerate(U) if s == off][0]
    prev = (U[i-1][0], U[i-1][2]) if i > 0 else None
    nxt = (U[i+1][0], U[i+1][2]) if i+1 < len(U) else None
    return i, prev, U[i], nxt

def check_census(expect_count=5):
    datas, runmap, statesets = {}, {}, {}
    for label, rel, size, want, hit in FILES:
        p = ROOT / rel
        assert p.exists() and p.stat().st_size == size and sha(p) == want, f"{label} sha/size MATCH (drift headline)"
        print(f"SHA {label} size={size} sha256={want} MATCH")
        datas[label] = p.read_bytes()
    for label in ("base","ti"):
        d = datas[label]; T = TOK[label]
        U = [(s,e,t) for s,e,_enc,t in uruns(d)]
        A = aruns(d)
        runmap[label] = (U, A)
        # Task1a WlanPathMapping + DEVICE_STATE census
        hu = [(s,t) for s,e,t in U if "wlanpathmapping" in t.lower()]
        ha = [(s,t) for s,e,t in A if "wlanpathmapping" in t.lower()]
        assert hu == [(T["wlanpath"],"WlanPathMapping")] and ha == [], f"{label} WlanPathMapping U x1 exact/A0"
        print(f"TASK1 {label} WlanPathMapping U x1 @{hex(hu[0][0])} A x0")
        dsA = [(s,t) for s,e,t in A if "DEVICE_STATE" in t]
        dsU = [(s,t) for s,e,t in U if "DEVICE_STATE" in t]
        assert len(dsA) == 151 and len({t for s,t in dsA}) == 151 and dsU == [], f"{label} DEVICE_STATE A-runs x151 distinct x151 U x0 exact (got A{len(dsA)})"
        assert dsA[0] == T["merged"], f"{label} merged first run {T['merged']} exact (got {dsA[0]})"
        statesets[label] = {t for s,t in dsA}
        print(f"TASK1 {label} DEVICE_STATE A-runs x{len(dsA)} distinct x151 U x0; first {dsA[0]!r} @{hex(dsA[0][0])}")
        for s,t in dsA: print(f"   DS A @{hex(s)} {t!r}")
        offmap = {t:s for s,t in dsA}
        for txt,(bo,to) in HEAD_STATE.items():
            want = bo if label == "base" else to
            assert offmap[txt] == want, f"{label} {txt} @{hex(want)} exact"
        print(f"TASK1 {label} headline DEVICE_STATE x{len(HEAD_STATE)} offsets verbatim MATCH")
        pd = [(s,t) for s,t in dsA if any(k in t for k in PD_KEYS)]
        assert len(pd) == 39, f"{label} PD-relevant DEVICE_STATE x39 exact (got x{len(pd)})"
        print(f"TASK1 {label} PD-relevant subset x39 (keys {PD_KEYS})")
        for s,t in pd: print(f"   PD A @{hex(s)} {t!r}")
        # FTD tokens A x1 each
        for txt, off in [("DEVICE_STATE_FTD_LOAD_PATH_MAPPINGS",T["ftd_load"]),("DEVICE_EVENT_FTD_LOADED_PATH_MAPPINGS",T["ftd_loaded"])]:
            hh = [(s,t) for s,e,t in A if txt in t]
            assert hh == [(off,txt)], f"{label} {txt} A x1 @{hex(off)} exact"
            print(f"TASK1 {label} {txt} A x1 @{hex(off)}")
        # Task1b msm/modem/wlan_pd + WLAN_PD_CRASH +-96 neighbours (overlap def)
        for keytxt, off, expect in [("msm/modem/wlan_pd",T["msm"],NEIGH_MSM[label]),("WLAN_PD_CRASH",T["crash"],NEIGH_CRASH[label])]:
            hh = [(s,t) for s,e,t in A if keytxt in t]
            assert (len(hh), hh[0][0]) == (1, off), f"{label} {keytxt} A x1 @{hex(off)} exact"
            e = [e2 for s2,e2,t2 in A if s2 == off][0]
            win = [(s,t) for s,e2,t in A if s < e+96 and e2 > off-96]
            assert win == expect, f"{label} {keytxt} +-96 neighbours x{len(expect)} exact (got {win})"
            print(f"TASK1 {label} {keytxt} A x1 @{hex(off)} +-96B neighbours x{len(win)}:")
            for s,t in win: print(f"   NEIGH A @{hex(s)} {t!r}")
    assert statesets["base"] == statesets["ti"], "DEVICE_STATE distinct sets base==ti exact (x151 identical)"
    print("TASK1 DEVICE_STATE sets base==ti x151 identical MATCH")
    print("PDVERDICT: PD load sequence evidenced statically ONLY as DEVICE_STATE name-table file order "
          "(FTD_LOAD->CHECK_PIL->LOAD_IMAGE adjacency @0x47558/0x47580/0x475a8 base) + token presence; "
          "runtime order/xrefs NOT-EVIDENCED by strings (no disassembly run)")
    # Task2 path-mapping targets
    for label in ("base","ti"):
        U, A = runmap[label]; T = TOK[label]
        winA = lambda ent: ent
        s0 = T["ftd_load"]; e0 = [e for s,e,t in A if s == s0][0]
        win = [(s,t) for s,e,t in A if s0-160 <= s < e0+160]
        assert win == FTD_WIN[label], f"{label} FTD+-160 window x10 exact (got x{len(win)})"
        print(f"TASK2 {label} FTD_LOAD_PATH_MAPPINGS +-160B A-runs x{len(win)} (DEVICE_STATE names only, no path strings):")
        for s,t in win: print(f"   FTDWIN A @{hex(s)} {t!r}")
        assert not any("remoteproc" in t.lower() for s,e,t in A), f"{label} A remoteproc x0"
        assert not any("remoteproc" in t.lower() for s,e,t in U), f"{label} U remoteproc x0"
        rfsU = [(s,t) for s,e,t in U if "rfs" in t.lower()]
        assert rfsU == RFS_U[label], f"{label} rfs U x2 exact (ramdumps only)"
        print(f"TASK2 {label} remoteproc x0 both enc; rfs U x2 ramdumps-only @{hex(rfsU[0][0])}/@{hex(rfsU[1][0])} MATCH")
        _i, lp, lc, ln = neigh(U, T["wlanpath"])
        assert lc[2] == "WlanPathMapping" and lp == T["local"] and ln == T["remote"], f"{label} WlanPathMapping U prev/next Local/Remote exact"
        ri, rp, rc, rn = neigh(U, T["remote"][0])
        assert rc[2] == "Remote" and rp == (T["wlanpath"],"WlanPathMapping") and rn == T["vlmt"], f"{label} Remote U prev/next exact"
        print(f"TASK2 {label} U Local@{hex(lp[0])} -> WlanPathMapping@{hex(lc[0])} -> Remote@{hex(ln[0])} -> VLMT@{hex(rn[0])} MATCH (registry names; values INF-only)")
        pi, pp, pc, pn = neigh(U, T["pmk"])
        assert pc[2] == "PathMappingKeyName" and pp[1] == "\\DosDevices\\" and pn == (pc[1]+4,"Mappings"), f"{label} PathMappingKeyName neighbours exact"
        print(f"TASK2 {label} PathMappingKeyName @{hex(pc[0])} prev {pp[1]!r} next {pn[1]!r} MATCH")
    print("TARGETS: no remoteproc/rfs firmware target in binaries beyond ramdumps paths; "
          "only mapping tokens = WlanPathMapping/Local/Remote/PathMappingKeyName/Mappings + FTD state names; wlanmdsp Remote value INF-only (lane185)")
    # Task3 Data.msc bdwlctl context
    rel, want, size = [x for x in PRESENT3 if x[0].endswith("Data.msc")][0]
    p = ROOT / rel
    assert p.exists() and p.stat().st_size == size and sha(p) == want, "Data.msc sha/size MATCH"
    dm = p.read_bytes(); datas["datamsc"] = dm
    assert dm[:18] == b"VERSION:841122739\n", "Data.msc head VERSION:841122739 exact"
    i = dm.find(b"bdwlctl.bin")
    assert i == 0x848a4, f"bdwlctl.bin @0x848a4 exact (got @{hex(i)})"
    ctx = dm[i-128:i+160]
    print(f"TASK3 Data.msc bdwlctl.bin @{hex(i)} ctx[-128,+160)={ctx!r}")
    ls = dm.rfind(b"\n", 0, i-128); le = dm.find(b"\n", i+160)
    lines = dm[ls+1:le].split(b"\n")
    assert b"6968,,bdwlctl.bin is not available " in lines, "line 6968,,bdwlctl.bin-not-available exact"
    assert any(l.startswith(b"6969,I,SetPerChainSARLimit failed") for l in lines), "prev line 6969 exact prefix"
    assert any(l.startswith(b"6967,I,FATAL ERROR. 5GHz channel") for l in lines), "next line 6967 exact prefix"
    print(f"TASK3 lines x{len(lines)}: 6969 prev / 6968 target / 6967 next (numbered debug-string table, id[,flags],text lines) MATCH")
    for n in DEMANDED12:
        c = dm.lower().count(n.lower().encode())
        want_n = 1 if n == "bdwlctl.bin" else 0
        assert c == want_n, f"Data.msc {n} substring x{want_n} exact (got x{c})"
    for tok in [b".bin",b".elf",b".mbn",b".msc",b".mdt"]:
        c = len(re.findall(re.escape(tok), dm, re.I))
        assert c == (1 if tok == b".bin" else 0), f"Data.msc {tok} x{c} exact"
    print(f"TASK3 other-.bin census: .bin(CI) x1 (bdwlctl only), .elf/.mbn/.msc/.mdt x0; demanded12 substrings: bdwlctl.bin x1, other11 x0 MATCH")
    # Task4 walk after VS_VERSION_INFO (base U): next3 + gaps (startdiff basis)
    U = runmap["base"][0]
    vi, vp, vc, vn = neigh(U, 0xb9bf6)
    assert vi == 177 and len(U) == 201, f"VS_VERSION_INFO idx177/201 exact (got idx{vi}/{len(U)})"
    assert (vc[0],vc[1],vc[2]) == (0xb9bf6,0xb9c14,"VS_VERSION_INFO"), "VS_VERSION_INFO row exact"
    assert vp == (0xb9b3c,"win:Informational"), "VS prev==win:Informational (lane185 frontier)"
    nxt3 = [(0xb9c52,0xb9c6e,"StringFileInfo"),(0xb9c76,0xb9c86,"040904b0"),(0xb9c8e,0xb9ca4,"CompanyName")]
    seq = [vc] + [U[vi+k] for k in (1,2,3)]
    assert [(s,e,t) for s,e,t in seq[1:]] == nxt3, f"next3 exact (got {seq[1:]})"
    gaps = [seq[k+1][0]-seq[k][0] for k in range(3)]
    assert gaps == [0x5c,0x24,0x18], f"startdiff gaps 0x5c/0x24/0x18 exact (got {[hex(g) for g in gaps]})"
    print(f"TASK4 VS_VERSION_INFO@{hex(vc[0])} (idx{vi}) next1 StringFileInfo@{hex(nxt3[0][0])} gap{hex(gaps[0])}({gaps[0]}B) "
          f"next2 '040904b0'@{hex(nxt3[1][0])} gap{hex(gaps[1])}({gaps[1]}B) next3 CompanyName@{hex(nxt3[2][0])} gap{hex(gaps[2])}({gaps[2]}B) MATCH")
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-185)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("vswalk186", d[0xb9bf6:0xb9c52]), ("wininfo186", d[0xb9b3c:0xb9bf6]), ("ftd186", d[0x47508:0x475e0])]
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
    print(f"FUZZ-DONE seed=0xC186 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane186)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; sys shas MATCH; DEVICE_STATE A151 distinct-identical both, WlanPathMapping/msm/crash neighbours verbatim; "
              f"no remoteproc/rfs-fw target in binaries; Data.msc line6968 bdwlctl only .bin; "
              f"VS next3 StringFileInfo@b9c52/040904b0@b9c76/CompanyName@b9c8e gaps 5c/24/18; "
              f"fuzz12 seed0xC186 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
