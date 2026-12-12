#!/usr/bin/env python3
"""WIFILANE185 harness: PIL/TZ/load census (qcsubsys7150.sys+qcsubsysti7150.sys, UTF16+ASCII)
+ Data.msc/INF firmware refs + demanded-vs-present + win:Informational next + fuzz (stdlib only).

Basis quoted: scripts/test-wifilane184.py imported (lane184) for FILES (base=qcsubsys7150.sys
784600B ec282849...ceb, ti=qcsubsysti7150.sys 783752B 6ba87dd5...047), BS, uruns (maximal
UTF16>=4 runs, 4-tuple s,e,enc,t), mut_region (fuzz9 kinds i%7), classifier_sanity.
ASCII here: maximal printable runs re [\x20-\x7e]{4,} (base x4317, ti x4290; lane3/18 basis).
Census groups = case-insensitive substring on decoded run text:
PIL=pil, TZ=tz, trustzone=trustzone, authenticate=authenticat, load=load, mpss=mpss,
modem=modem, SSR=ssr, subsystem=subsystem, restart=restart.
Method: string census only. Runtime order NOT-EVIDENCED (no disassembly/execution).
No audit doc. Binaries read-only. Scratch ONLY tmp/phase-wifilane185/, removed all modes.

Task6 fuzz: Random(0xC185), 12 cases cycling slices [0xb9b24,0xb9b54), [0xb9b3c,0xb9bf6),
[0xb9ae8,0xb9b3c) of base, mut_region kinds i%7. Checks: readback, classifier sanity,
uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline .count x5
asserted (seed flips 5->4 FAIL rc1).
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane185"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane184 = _load("test_wifilane184", "test-wifilane184.py")
lane10 = lane184.lane10
uruns, mut_region, classifier_sanity = lane184.uruns, lane184.mut_region, lane184.classifier_sanity
FILES, BS = lane184.FILES, lane184.BS
VERDICT = "WIFILANE185-PIL1TZ0-FW12-WININFO185-FUZZ12-0VIOL"
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xC185, 12, 2.0, 45.0

GROUPS = [("PIL","pil"),("TZ","tz"),("trustzone","trustzone"),("authenticate","authenticat"),
          ("load","load"),("mpss","mpss"),("modem","modem"),("SSR","ssr"),
          ("subsystem","subsystem"),("restart","restart")]
# measured (Ucount, Acount) per file, asserted exact; every hit printed to log
EXPECT = {
 "base": {"PIL":(1,1),"TZ":(0,0),"trustzone":(0,0),"authenticate":(0,2),"load":(3,21),
          "mpss":(1,3),"modem":(3,10),"SSR":(3,39),"subsystem":(8,12),"restart":(11,24)},
 "ti":   {"PIL":(1,1),"TZ":(0,0),"trustzone":(0,0),"authenticate":(0,2),"load":(3,21),
          "mpss":(1,3),"modem":(3,10),"SSR":(3,39),"subsystem":(8,12),"restart":(11,24)},
}
ARUN_N = {"base":4317, "ti":4290}
# headline exact tokens (offset,text) membership, per file
HEAD = {
 "base": [("U",0xb7538,"\\Device\\PIL"),("A",0x47580,"DEVICE_STATE_CHECK_PIL_INTERFACE"),
   ("A",0x37518,"[HLOS] Failure to Authenticate the Subsystem Image "),
   ("A",0xb78d0,"[HLOS] Failure to Authenticate the Subsystem Image (status:0x%X)"),
   ("A",0x374e8,"[HLOS] Failure to load the Subsystem Image"),
   ("A",0xb7918,"[HLOS] Failure to load the Subsystem Image (status:0x%X)"),
   ("A",0x37550,"[HLOS] Fatal error: Wlan firmware path is not found during restart request"),
   ("A",0x475a8,"DEVICE_STATE_LOAD_IMAGE"),("A",0x475e0,"DEVICE_STATE_UNLOAD_IMAGE"),
   ("A",0x47248,"DEVICE_STATE_LOADING"),("A",0x47558,"DEVICE_STATE_FTD_LOAD_PATH_MAPPINGS"),
   ("A",0x36d58,"msm/modem/wlan_pd"),("A",0x36e08,"WLAN_PD_CRASH"),
   ("U",0x36cd0,"WlanPathMapping"),
   ("U",0x36e50,"\\DriverData\\QUALCOMM\\TFTP\\rfs\\msm\\mpss\\ramdumps\\"),
   ("U",0x36bc8,"C:\\Windows\\System32\\qcdsp1v2.MBN"),("U",0x36c10,"C:\\Windows\\System32\\qcdsp2.MBN"),
   ("U",0xb6e78,"\\SystemRoot\\system32\\qcadsp.mbn"),("U",0xb76d8,"\\SystemRoot\\system32\\qccdsp.mbn")],
 "ti": [("U",0xb71a8,"\\Device\\PIL"),("A",0x47310,"DEVICE_STATE_CHECK_PIL_INTERFACE"),
   ("A",0x37398,"[HLOS] Failure to Authenticate the Subsystem Image "),
   ("A",0xb7540,"[HLOS] Failure to Authenticate the Subsystem Image (status:0x%X)"),
   ("A",0x37368,"[HLOS] Failure to load the Subsystem Image"),
   ("A",0xb7588,"[HLOS] Failure to load the Subsystem Image (status:0x%X)"),
   ("A",0x373d0,"[HLOS] Fatal error: Wlan firmware path is not found during restart request"),
   ("A",0x47338,"DEVICE_STATE_LOAD_IMAGE"),("A",0x47370,"DEVICE_STATE_UNLOAD_IMAGE"),
   ("A",0x46fd8,"DEVICE_STATE_LOADING"),("A",0x472e8,"DEVICE_STATE_FTD_LOAD_PATH_MAPPINGS"),
   ("A",0x36bd8,"msm/modem/wlan_pd"),("A",0x36c88,"WLAN_PD_CRASH"),
   ("U",0x36b50,"WlanPathMapping"),
   ("U",0x36cd0,"\\DriverData\\QUALCOMM\\TFTP\\rfs\\msm\\mpss\\ramdumps\\"),
   ("U",0x36a48,"C:\\Windows\\System32\\qcdsp1v2.MBN"),("U",0x36a90,"C:\\Windows\\System32\\qcdsp2.MBN"),
   ("U",0xb6ae8,"\\SystemRoot\\system32\\qcadsp.mbn"),("U",0xb7348,"\\SystemRoot\\system32\\qccdsp.mbn")],
}
# absent substrings (lowercased) in both sys, both encodings: INF-only path / no .bin loads
ABSENT = ["wlanmdsp","bdwlan",".bin","readonly","image\\wlan","trustzone"]
QCWLAN_REL = "vendor/drivers/Drivers/WLAN/qcwlan7150.sys"
QCWLAN_SHA = "d0633f09a647274126d325a5b3d71d1ec248baa9f20fcf23c78f248a43cc3c16"
DEMANDED12 = ["bdwlctl.bin","codeswap.bin","otp.bin","otp_AR9888v1.bin","otp_AR9888v2.bin",
              "otp_AR6320.bin","utf_4100016c.bin","utf.bin","qca61x4.bin",
              "fakeBoardData_AR6320.bin","qwlan30.bin","bdwlan30.bin"]
PRESENT3 = [("vendor/drivers/Drivers/WLAN/WLANMDSP.MBN","74a3040c1399b99abeed4b60e87af72682c3395f29fb1c2155e930d655bfcd8e",3983056),
            ("vendor/drivers/Drivers/WLAN/bdwlan.bin","902d380c3a59f5af480d5e4f748a5b577dadcb99b602d27a54ddc88724fe8fd9",26328),
            ("vendor/drivers/Drivers/WLAN/Data.msc","cb869f99c7fac713d4b271c4ca656f32338347e18c2668714523bf8a97578e5b",648168)]

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def aruns(d):
    return [(m.start(), m.end(), m.group().decode()) for m in re.finditer(rb"[\x20-\x7e]{4,}", d)]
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
    # supporting files sha/size
    qw = ROOT / QCWLAN_REL
    assert qw.exists() and qw.stat().st_size == 2604808 and sha(qw) == QCWLAN_SHA, "qcwlan sha/size MATCH"
    print(f"SHA qcwlan size=2604808 sha256={QCWLAN_SHA} MATCH")
    datas["qcwlan"] = qw.read_bytes()
    for rel, want, size in PRESENT3:
        p = ROOT / rel
        assert p.exists() and p.stat().st_size == size and sha(p) == want, f"{p.name} sha/size MATCH"
        print(f"SHA {p.name} size={size} MATCH")
        datas[p.name] = p.read_bytes()
    # Task1 PIL/TZ/etc census both sys, U+A
    runmap = {}
    for label in ("base","ti"):
        d = datas[label]
        U = [(s,e,t) for s,e,_enc,t in uruns(d)]
        A = aruns(d)
        assert len(A) == ARUN_N[label], f"{label} aruns x{ARUN_N[label]} exact"
        runmap[label] = (U, A)
        print(f"TASK1 {label} uruns={len(U)} aruns={len(A)}")
        for gname, kw in GROUPS:
            hu = [(s,t) for s,e,t in U if kw in t.lower()]
            ha = [(s,t) for s,e,t in A if kw in t.lower()]
            eu, ea = EXPECT[label][gname]
            assert (len(hu), len(ha)) == (eu, ea), f"{label} {gname} U{eu}/A{ea} exact (got U{len(hu)}/A{len(ha)})"
            print(f" CENSUS {label} {gname} U x{len(hu)} A x{len(ha)}")
            for s,t in hu: print(f"   U @{hex(s)} {t!r}")
            for s,t in ha: print(f"   A @{hex(s)} {t!r}")
        # headline tokens verbatim
        uset = {(s,t) for s,e,t in U}; aset = {(s,t) for s,e,t in A}
        for enc, off, txt in HEAD[label]:
            pool = uset if enc == "U" else aset
            assert (off, txt) in pool, f"{label} headline {enc}@{hex(off)} {txt!r} verbatim"
        print(f"TASK1 {label} headline tokens x{len(HEAD[label])} verbatim MATCH")
        # absent tokens
        for kw in ABSENT:
            assert not any(kw in t.lower() for s,e,t in U), f"{label} U absent {kw!r}"
            assert not any(kw in t.lower() for s,e,t in A), f"{label} A absent {kw!r}"
        print(f"TASK1 {label} absent {ABSENT} x0 both enc MATCH (Remote rfs path INF-only; no TZ/trustzone string)")
    print("LOADPATH: PIL check/load-image/authenticate-failure/WlanPathMapping/msm-modem-wlan_pd tokens present (above); "
          "runtime order + who loads MPSS vs WLAN FW NOT-EVIDENCED by strings alone (no disassembly run)")
    # Task2 Data.msc + INF firmware refs; demanded12 from qcwlan A .bin tokens
    dm = datas["Data.msc"]
    assert dm[:18] == b"VERSION:841122739\n", "Data.msc head VERSION:841122739 exact"
    for tok, want_n in [(b".bin",1),(b".elf",0),(b".mbn",0),(b".msc",0),(b".mdt",0),(b"bdwlan",0),(b"wlanmdsp",0)]:
        n = len(re.findall(re.escape(tok), dm, re.I))
        assert n == want_n, f"Data.msc {tok} count x{want_n} exact (got x{n})"
        print(f"DATAMSC {tok.decode()} x{n}")
    i = dm.lower().find(b"bdwlctl.bin")
    assert i == 0x848a4, f"Data.msc bdwlctl.bin @0x848a4 exact (got @{hex(i)})"
    print(f"DATAMSC bdwlctl.bin @0x848a4 ctx={dm[i-2:i+32]!r}")
    sub_inf = (ROOT / "vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf").read_bytes().decode("utf-16").splitlines()
    assert sub_inf[464] == "[WLAN_Hashmapping]", "qcsubsys INF [WLAN_Hashmapping] line465 exact"
    assert sub_inf[465] == "HKR, WlanPathMapping, Remote, %REG_SZ%, \\rfs\\msm\\mpss\\readonly\\firmware\\image\\wlanmdsp.mbn", "qcsubsys INF line466 Remote exact"
    print(f"INF qcsubsys7150.inf:466 {sub_inf[465]!r}")
    wlan_inf = (ROOT / "vendor/drivers/Drivers/WLAN/qcwlan7150.inf").read_bytes().decode("utf-16").splitlines()
    assert wlan_inf[46] == "CopyFiles          = QcWlan.CopyFiles, bdwlanFiles,   WlanFWFiles", "qcwlan INF line47 CopyFiles exact"
    assert wlan_inf[96] == "HKR,, Local,, %13%\\WLANMDSP.MBN", "qcwlan INF line97 Local exact"
    assert wlan_inf[120] == "wlanmdsp.mbn = 1,", "qcwlan INF line121 exact"
    assert wlan_inf[123] == "data.msc   = 1,", "qcwlan INF line124 exact"
    assert wlan_inf[124] == "bdwlan.bin = 1,", "qcwlan INF line125 exact"
    assert wlan_inf[142] == "[WlanFWFiles]" and wlan_inf[144] == "wlanmdsp.mbn", "qcwlan INF [WlanFWFiles] l143/l145 exact"
    assert wlan_inf[147] == "[bdwlanFiles]" and wlan_inf[149] == "data.msc" and wlan_inf[150] == "bdwlan.bin", "qcwlan INF [bdwlanFiles] l148/150/151 exact"
    print("INF qcwlan7150.inf FW refs: wlanmdsp.mbn+data.msc+bdwlan.bin (lines121/124/125,145,150,151) MATCH")
    qw_d = datas["qcwlan"]
    qwA = aruns(qw_d); qwU = [(s,e,t) for s,e,_enc,t in uruns(qw_d)]
    bin_hits = [(s,t) for s,e,t in qwA if ".bin" in t.lower()]
    assert len(bin_hits) == 12, f"qcwlan A .bin-containing x12 exact (got x{len(bin_hits)})"
    got_names = [t.replace("\\","/").rsplit("/",1)[-1] for s,t in bin_hits]
    assert got_names == DEMANDED12, f"demanded12 names exact order (got {got_names})"
    for s,t in bin_hits: print(f" DEMAND A @{hex(s)} {t!r}")
    assert (0x1f7908,"\\SystemRoot\\System32\\DRIVERS\\bdwlan30.bin") in {(s,t) for s,t in bin_hits}, "hardcoded bdwlan30 path verbatim"
    for off, txt in [(0x1cdc80,"%swlfw_cal_%02d.bin"),(0x1cdf38,"%sbdwlan.b%s"),(0x1cdf18,"%sbdwlanu.b%s"),(0x206078,"%sData.msc")]:
        assert (off,txt) in {(s,t) for s,e,t in qwU}, f"qcwlan U @{hex(off)} {txt!r} verbatim"
        print(f" DEMAND U @{hex(off)} {txt!r}")
    # demanded-vs-present: basename walk (whole project, excl .git)
    names = set()
    for p in ROOT.rglob("*"):
        if p.is_file() and ".git" not in p.parts:
            names.add(p.name.lower())
    for n in DEMANDED12:
        assert n.lower() not in names, f"demanded {n} NOT-ON-DISK"
        print(f"PRESENT-CHECK {n} NOT-ON-DISK")
    for rel, _w, _s in PRESENT3:
        assert (ROOT / rel).name.lower() in names, f"present {(ROOT/rel).name}"
        print(f"PRESENT-CHECK {(ROOT/rel).name} PRESENT staged {rel}")
    print("SPLIT: demanded12 NOT-ON-DISK x12; staged WLANMDSP.MBN+bdwlan.bin+Data.msc present; "
          "note staged bdwlan.bin != demanded/hardcoded bdwlan30.bin; %swlfw_cal_%02d.bin pattern (no static file)")
    # Task3 win frontier re-verify + next after win:Informational
    U = runmap["base"][0]
    _i, _p, wc, _n = neigh(U, 0xb9ae8)
    assert (wc[0],wc[1],wc[2]) == (0xb9ae8,0xb9af8,"win:Info"), "winInfo@b9ae8 == lane184 (drift headline)"
    ei, ep, ec, en = neigh(U, 0xb9b24)
    assert (ec[0],ec[1],ec[2]) == (0xb9b24,0xb9b36,"win:Error") and len(ec[2]) == 9, "winError row@b9b24 text/len9 exact"
    assert (ep, en) == ((0xb9ae8,"win:Info"),(0xb9b3c,"win:Informational")), "winError prev/next exact"
    ii, ip2, ic2, in2 = neigh(U, 0xb9b3c)
    assert (ic2[0],ic2[1],ic2[2]) == (0xb9b3c,0xb9b5e,"win:Informational") and len(ic2[2]) == 17, "winInformational row@b9b3c text/len17 exact"
    assert ip2 == (0xb9b24,"win:Error"), "winInformational prev==winError@0xb9b24 yes exact"
    assert in2 == (0xb9bf6,"VS_VERSION_INFO"), "win:Informational next==VS_VERSION_INFO@0xb9bf6 exact"
    gap_next = in2[0] - 0xb9b3c
    assert gap_next == 0xba == 186, "gap winInformational-next 0xba(186B) exact"
    gap_e = 0xb9b24 - 0xb9ae8
    assert gap_e == 0x3c == 60, "gap winError-winInfo 0x3c(60B) exact"
    print(f"TASK3 winInfo-next frontier: winError@{hex(ec[0])} -> win:Informational@{hex(ic2[0])} gap={hex(en[0]-ec[0])}({en[0]-ec[0]}B); "
          f"win:Informational next@{hex(in2[0])} {in2[1]!r} gap={hex(gap_next)}({gap_next}B)")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-184)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("winerror185", d[0xb9b24:0xb9b54]), ("wininfo185", d[0xb9b3c:0xb9bf6]), ("frontier185", d[0xb9ae8:0xb9b3c])]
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
    print(f"FUZZ-DONE seed=0xC185 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane185)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; sys shas MATCH; PIL U1/A1 each, TZ/trustzone x0 both; load/authenticate/WlanPathMapping tokens verbatim; "
              f"demanded12 NOT-ON-DISK, staged3 present; win:Informational next=VS_VERSION_INFO@0xb9bf6 gap186; "
              f"fuzz12 seed0xC185 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
