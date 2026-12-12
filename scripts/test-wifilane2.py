#!/usr/bin/env python3
"""WIFILANE2 harness: PIL loader chain + archive hunt re-extract (stdlib only)."""
import collections, hashlib, os, pathlib, re, shutil, sys, tarfile, zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "WIFILANE2-AUDIT.md"
TMP = ROOT / "tmp" / "phase-wifilane2"
QM = "vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf"
PIL = "vendor/drivers/Drivers/SOC/HexagonLoader/qcpil7150.inf"
WLAN = "vendor/drivers/Drivers/WLAN/qcwlan7150.inf"
SYS_REL = "vendor/drivers/Drivers/WLAN/qcwlan7150.sys"
SYS_SHA = "d0633f09a647274126d325a5b3d71d1ec248baa9f20fcf23c78f248a43cc3c16"
INF_PINS = [
    (QM, 41340, "e1f7c4035c8b4cf99abf53dee4f94765f2d99b93be6053b4ef232863827c26ab", 509, 56),
    (PIL, 12706, "e4bcfe880e71adaf6d1b76f69cf2a8eb26ef035ffc9ea6ee684d9fd5615ea8bc", 148, 19),
    (WLAN, 28484, "2749edfca75f481fd2851aaf9249c0cf703fb02efe4d1fc2e16b0040fdc591fe", 344, 40),
]
REMOTE = r"HKR, WlanPathMapping, Remote, %REG_SZ%, \rfs\msm\mpss\readonly\firmware\image\wlanmdsp.mbn"
PIL_GUID_ROW = 'GUID_DEVINTERFACE_PIL_TZ  = "{E2EB84C1-4068-4994-A48F-F3AC0D38DC29}"'
SECTIONS_SUBSYS = [(13,"[Version]"),(22,"[DestinationDirs]"),(25,"[SourceDisksNames]"),(28,"[SourceDisksFiles]"),(32,"[ControlFlags]"),(39,"[Manufacturer]"),(42,"[WDTFSOCDeviceCategory]"),(45,"[Standard.NTARM64.10.0...16299]"),(64,"[Standard.NTARM64.10.0...18912]"),(83,"[SUBSYS_TI_Device.NT]"),(88,"[SUBSYS_TI_Device.NT.HW]"),(91,"[SUBSYS_Device.NT]"),(96,"[SUBSYS_Device.NT.HW]"),(99,"[SUBSYS_TI_Device_ADSP.NT]"),(104,"[SUBSYS_TI_Device_ADSP.NT.HW]"),(107,"[SUBSYS_Device_ADSP.NT]"),(112,"[SUBSYS_Device_ADSP.NT.HW]"),(116,"[SUBSYS_TI_Device.NT.Services]"),(119,"[SUBSYS_Device.NT.Services]"),(122,"[SUBSYS_TI_Device_ADSP.NT.Services]"),(125,"[SUBSYS_Device_ADSP.NT.Services]"),(128,"[SUBSYS_Device_AMSS_MSM.NT]"),(133,"[SUBSYS_Device_AMSS_MSM.NT.HW]"),(136,"[SUBSYS_Device_AMSS_MSM_MQBI.NT]"),(141,"[SUBSYS_Device_AMSS_MSM_MQBI.NT.HW]"),(144,"[SUBSYS_Device_AMSS_APQ_A.NT]"),(149,"[SUBSYS_Device_AMSS_APQ_A.NT.HW]"),(152,"[SUBSYS_TI_Device_AMSS_MPTM.NT]"),(155,"[SUBSYS_TI_Device_AMSS_MPTM.NT.HW]"),(158,"[SUBSYS_Device_AMSS_MPTM.NT]"),(161,"[SUBSYS_Device_AMSS_MPTM.NT.HW]"),(165,"[SUBSYS_Device_AMSS_MSM.NT.Services]"),(168,"[SUBSYS_Device_AMSS_MSM_MQBI.NT.Services]"),(171,"[SUBSYS_Device_AMSS_APQ_A.NT.Services]"),(174,"[SUBSYS_TI_Device_AMSS_MPTM.NT.Services]"),(177,"[SUBSYS_Device_AMSS_MPTM.NT.Services]"),(180,"[SUBSYSACL]"),(183,"[Drivers_Dir]"),(188,"[AMSS_PDInfo]"),(193,"[AMSS_Children_MSM]"),(250,"[AMSS_Children_MSM_MQBI]"),(291,"[AMSS_Children_APQ_A]"),(304,"[ADSP_PDInfo]"),(309,"[ADSP_Children]"),(368,"[SUBSYSReg]"),(402,"[SUBSYSReg_AMSS_COMMON]"),(417,"[SUBSYSReg_AMSS_MSM]"),(420,"[SUBSYSReg_AMSS_APQ_A]"),(424,"[SUBSYSReg_AMSS_MPTM]"),(435,"[SUBSYS_TI_Service_Inst]"),(442,"[SUBSYS_Service_Inst]"),(450,"[SUBSYSINST]"),(460,"[SUBSYS_Device.NT.Wdf]"),(462,"[SUBSYS_wdfsect]"),(465,"[WLAN_Hashmapping]"),(474,"[Strings]")]
SECTIONS_PIL = [(13,"[Version]"),(22,"[DestinationDirs]"),(26,"[SourceDisksNames]"),(29,"[SourceDisksFiles]"),(33,"[ControlFlags]"),(40,"[Manufacturer]"),(43,"[QC.NTARM64.10.0...16299]"),(46,"[PIL_Device.NT]"),(50,"[PIL_Device.NT.HW]"),(53,"[PILACL]"),(56,"[Drivers_Dir]"),(61,"[WDTFSOCDeviceCategory]"),(66,"[SubsysReg_common]"),(98,"[SubsysReg_7150]"),(118,"[PIL_Device.NT.Services]"),(122,"[PIL_Service_Inst]"),(132,"[PIL_Device.NT.Wdf]"),(134,"[PIL_wdfsect]"),(137,"[Strings]")]
CENTERS = [0x1f7870, 0x1f78a0, 0x1f78d8, 0x1f7908]
PATHS = [r"\SystemRoot\System32\drivers\qca61x4.bin", r"\SystemRoot\System32\drivers\fakeBoardData_AR6320.bin",
         r"\SystemRoot\System32\DRIVERS\qwlan30.bin", r"\SystemRoot\System32\DRIVERS\bdwlan30.bin"]
WIN_RUNS = [  # (offset, text) union, 10 runs
    (0x1f77d8, "%s: Cached board data file found! Buffer = %p, Len = %d"),
    (0x1f7818, "%s: no Board data file defined"),
    (0x1f7838, "BoarddataFileName registry exist failed,  get from DPP"),
    (0x1f7870, PATHS[0]), (0x1f78a0, PATHS[1]), (0x1f78d8, PATHS[2]), (0x1f7908, PATHS[3]),
    (0x1f7938, "%s: Eeprom memory allocation failed"),
    (0x1f7960, "%s: BMI operation failed: %d"),
    (0x1f7980, "Board extended Data download address: 0x%x"),
]
WIN_VERBS = [collections.Counter({"%s":2,"%p":1,"%d":1}), collections.Counter({"%s":2}),
             collections.Counter({"%s":2,"%d":1}), collections.Counter({"%s":2,"%d":1,"%x":1})]
NAMES12 = ["bdwlctl.bin","codeswap.bin","otp.bin","otp_AR9888v1.bin","otp_AR9888v2.bin",
           "otp_AR6320.bin","utf_4100016c.bin","utf.bin","qca61x4.bin",
           "fakeBoardData_AR6320.bin","qwlan30.bin","bdwlan30.bin"]
SCOPES = [
 ("/home/signalss/galaxy-a71-win11arm", ()), ("/home/signalss/a71-mainline", ()),
 ("/home/signalss/a71/uefi", ("Build", ".git")), ("/home/signalss/a71/hakios", ()),
 ("/home/signalss/a71/hakios-devices", ()), ("/home/signalss/a71/artifacts", ()),
 ("/home/signalss/a71/UniXNU", ()), ("/home/signalss/a71/UniXNU-sweet", ()),
 ("/home/signalss/a71/xnu-12377-hakios", ()), ("/home/signalss/a71/xnu-12377-hakios-deps", ()),
]
CLASSES = ("zip","tar","tar.gz","tgz","7z","lz4")
PINS_SCOPE = {
 "/home/signalss/galaxy-a71-win11arm": (0,0,0,0,0,0),
 "/home/signalss/a71-mainline": (0,0,0,0,0,25),
 "/home/signalss/a71/uefi": (0,0,0,0,0,0),
 "/home/signalss/a71/hakios": (0,0,0,0,0,0),
 "/home/signalss/a71/hakios-devices": (0,0,0,0,0,0),
 "/home/signalss/a71/artifacts": (0,1,0,0,0,0),
 "/home/signalss/a71/UniXNU": (6,2,0,0,0,0),
 "/home/signalss/a71/UniXNU-sweet": (0,0,0,0,0,0),
 "/home/signalss/a71/xnu-12377-hakios": (0,0,0,0,0,0),
 "/home/signalss/a71/xnu-12377-hakios-deps": (0,0,0,0,0,0),
}
ENTRIES = {  # full path -> member count (name-listing only, 0 B extracted)
 "/home/signalss/a71/artifacts/android/dt.tar": 22700,
 "/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb/BaseTools/Source/C/BrotliCompress/brotli/js/test_data.tar": 19,
 "/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb/MdeModulePkg/Library/BrotliCustomDecompressLib/brotli/js/test_data.tar": 19,
 "/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb/BaseTools/Source/C/BrotliCompress/brotli/java/org/brotli/integration/fuzz_data.zip": 59,
 "/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb/BaseTools/Source/C/BrotliCompress/brotli/java/org/brotli/integration/test_corpus.zip": 18,
 "/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb/BaseTools/Source/C/BrotliCompress/brotli/java/org/brotli/integration/test_data.zip": 19,
 "/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb/MdeModulePkg/Library/BrotliCustomDecompressLib/brotli/java/org/brotli/integration/fuzz_data.zip": 59,
 "/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb/MdeModulePkg/Library/BrotliCustomDecompressLib/brotli/java/org/brotli/integration/test_corpus.zip": 18,
 "/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb/MdeModulePkg/Library/BrotliCustomDecompressLib/brotli/java/org/brotli/integration/test_data.zip": 19,
}
BS = chr(92)
SEGMENTS = [BS+"rfs"+BS, "msm", "mpss", "readonly", BS+"firmware"+BS, BS+"image"+BS, "wlanmdsp"]

def sha(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
def inf_lines(rel): return (ROOT/rel).read_bytes().decode("utf-16").splitlines()
def sections(lines): return [(i+1,l.strip()) for i,l in enumerate(lines) if l.strip().startswith("[")]
def svc_rows(lines):
    return [(i+1,l) for i,l in enumerate(lines) if l.startswith(("AddService","ServiceBinary","StartType"))]

def check_inf():
    for rel,size,want,nlines,nsec in INF_PINS:
        p = ROOT/rel
        assert p.stat().st_size == size and sha(p) == want, f"INF pin {rel}"
        ls = inf_lines(rel)
        assert len(ls) == nlines and len(sections(ls)) == nsec, f"INF lines/sections {rel}"
    s = inf_lines(QM)
    assert sections(s) == SECTIONS_SUBSYS, "qcsubsys sections x56"
    pil = inf_lines(PIL)
    assert sections(pil) == SECTIONS_PIL, "qcpil sections x19"
    exp_sub = [(117,"AddService = qcsubsys, %SPSVCINST_ASSOCSERVICE%, SUBSYS_TI_Service_Inst"),
               (120,"AddService = qcsubsys, %SPSVCINST_ASSOCSERVICE%, SUBSYS_Service_Inst"),
               (123,"AddService = qcsubsys, %SPSVCINST_ASSOCSERVICE%, SUBSYS_TI_Service_Inst"),
               (126,"AddService = qcsubsys, %SPSVCINST_ASSOCSERVICE%, SUBSYS_Service_Inst"),
               (166,"AddService = qcsubsys, %SPSVCINST_ASSOCSERVICE%, SUBSYS_TI_Service_Inst"),
               (169,"AddService = qcsubsys, %SPSVCINST_ASSOCSERVICE%, SUBSYS_Service_Inst"),
               (172,"AddService = qcsubsys, %SPSVCINST_ASSOCSERVICE%, SUBSYS_Service_Inst"),
               (175,"AddService = qcsubsys, %SPSVCINST_ASSOCSERVICE%, SUBSYS_TI_Service_Inst"),
               (178,"AddService = qcsubsys, %SPSVCINST_ASSOCSERVICE%, SUBSYS_Service_Inst"),
               (438,"StartType     = 3               ; SERVICE_DEMAND_START (3) SERVICE_SYSTEM_START (1)"),
               (440,r"ServiceBinary = %13%\qcsubsysti7150.sys"),
               (445,"StartType     = 3               ; SERVICE_DEMAND_START (3) SERVICE_SYSTEM_START (1)"),
               (447,r"ServiceBinary = %13%\qcsubsys7150.sys")]
    assert svc_rows(s) == exp_sub, "qcsubsys svc rows x13"
    assert svc_rows(pil) == [(119,"AddService = qcPILC, %SPSVCINST_ASSOCSERVICE%, PIL_Service_Inst"),
                             (125,"StartType      = 3               ; SERVICE_DEMAND_START(3)"),
                             (129,r"ServiceBinary  = %13%\qcpil7150.sys")], "qcpil svc rows"
    assert s[464] == "[WLAN_Hashmapping]" and s[465] == REMOTE, ":465-466 Remote"
    assert [c.strip() for c in s[465].split(",")] == ["HKR","WlanPathMapping","Remote","%REG_SZ%",r"\rfs\msm\mpss\readonly\firmware\image\wlanmdsp.mbn"], ":466 split"
    assert sum(1 for l in s if "WlanPathMapping" in l) == 1 and sum(1 for l in s if ", Remote" in l) == 1, "Remote/WlanPathMapping x1"
    for ln in (134,142,150): assert "WLAN_Hashmapping" in s[ln-1], f"AddReg referrer :{ln}"
    # Local key token x0: comma-split stripped components (HKR lines) + =-split
    for l in s:
        comps = [c.strip().strip('"') for c in l.replace("="," , ").split(",")]
        assert "Local" not in comps, "Local key token x0 in qcsubsys"
    for ln, frag in [(374,"%GUID_DEVINTERFACE_PIL_TZ%"),(377,"%GUID_DEVINTERFACE_PIL_TZ%"),
                     (380,"0\\SPSS"),(404,"%GUID_DEVINTERFACE_PIL_TZ%"),(500,PIL_GUID_ROW)]:
        assert s[ln-1] == frag or frag in s[ln-1], f"PIL_TZ row :{ln}"
    assert s[499] == PIL_GUID_ROW, ":500 GUID def"
    assert all("qcPILC" not in l for l in s), "qcsubsys no PIL service"
    # qcpil PIL rows
    assert pil[8] == ";    Installs the Peripheral Image Loader (PIL) driver.", "qcpil :9"
    assert pil[43] == r"%PIL.DeviceDesc% = PIL_Device, ACPI\QCOM14DF", "qcpil :44"
    assert pil[50] == "Addreg = PILACL, SubsysReg_common, SubsysReg_7150", "qcpil :51"
    assert "Subsystem image Memory" in pil[63], "qcpil :64"
    assert r'"async secure %13%\QcSkExt7150.exe"' in pil[66], "qcpil :67 PlatformExecute"
    assert pil[99] == "HKR, PilConfig, CryptoClockAddress,    %REG_DWORD%, 0", "qcpil :100"
    assert pil[100] == "HKR, PilConfig, CryptoClockEnableMask, %REG_DWORD%, 0", "qcpil :101"
    assert pil[101] == "HKR, PilConfig, DisableMasterMPU,      %REG_DWORD%, 0", "qcpil :102"
    assert pil[102] == "HKR, PilConfig, HypProtectionEnabled,  %REG_DWORD%, 1", "qcpil :103"
    assert pil[106] == "HKR, PGCM, BaseAddress, %REG_DWORD%, 0x8D000000", "qcpil :107"
    assert pil[111] == r"HKR, IMEM, Offset,      %REG_DWORD%, 0x94C", "qcpil :112"
    assert all("WlanPathMapping" not in l and ", Remote" not in l for l in pil), "qcpil Remote x0"
    low = "\n".join(pil).lower()
    assert "wcnss" not in low and "subsystemload" not in low and "mpss" not in low, "qcpil wcnss/subsysload/mpss x0"
    # qcwlan compact service
    q = inf_lines(WLAN)
    assert svc_rows(q) == [(57,"AddService = qcwlan, 2, QcWlan.Service, QcWlan.EventLog"),
                           (78,"AddService = qcwlan, 2, QcWlan.Service, QcWlan.EventLog"),
                           (163,"StartType      = 3 ;%SERVICE_DEMAND_START%"),
                           (165,r"ServiceBinary  = %13%\qcwlan7150.sys")], "qcwlan svc rows"
    assert q[159:166] == ["[QcWlan.Service]","DisplayName    = %QcWlan.Service.DispName%",
        "ServiceType    = 1 ;%SERVICE_KERNEL_DRIVER%","StartType      = 3 ;%SERVICE_DEMAND_START%",
        "ErrorControl   = 1 ;%SERVICE_ERROR_NORMAL%",r"ServiceBinary  = %13%\qcwlan7150.sys",
        "LoadOrderGroup = NDIS"], "qcwlan [QcWlan.Service] :160-166"
    assert q[96] == r"HKR,, Local,, %13%\WLANMDSP.MBN", "qcwlan :97 Local"
    for ls_ in (s,pil,q): assert not any(l.startswith("Dependencies") for l in ls_), "Dependencies x0"
    print("INF OK: pins MATCH x3; sections 56+19 exact; svc rows 13+3+4 exact; Remote x1 :466; PIL rows; Local x0 qcsubsys")

def check_driver():
    p = ROOT/SYS_REL; data = p.read_bytes()
    assert len(data) == 2604808 and sha(p) == SYS_SHA, "sys pin MATCH"
    aruns = [(m.start(), m.group().decode()) for m in re.finditer(rb"[\x20-\x7e]{4,}", data)]
    uruns = [(m.start(), m.group().decode("utf-16le")) for m in re.finditer(rb"(?:[\x20-\x7e]\x00){4,}", data)]
    union = {}
    for c, want_verbs in zip(CENTERS, WIN_VERBS):
        w = [(o,t) for o,t in aruns if c-160 <= o <= c+160]
        assert len(w) == 7, f"window {c:#x} 7 runs"
        verbs = collections.Counter()
        for _,t in w: verbs.update(re.findall(r"%[-+ #0]*\d*(?:\.\d+)?(?:ll|l|hh|h)?[diouxXeEfFgGaAcspn%]", t))
        assert verbs == want_verbs, f"window {c:#x} verbs {dict(verbs)}"
        assert "%ls" not in verbs, f"window {c:#x} %ls x0"
        for o,t in w: union[o] = t
        assert [u for u,_ in uruns if c-160 <= u <= c+160] == [], f"window {c:#x} UTF16 x0"
    assert sorted(union.items()) == WIN_RUNS, "union 10 runs exact"
    for run, off in zip(PATHS, CENTERS):
        assert data.count(run.encode()) == 1 and data.find(run.encode()) == off, f"path {run}"
        assert "%" not in run, "path run has no format verb"
    # remote segments: in INF :466, absent in windows + sys-wide
    remote_val = REMOTE.rsplit(", ",1)[-1]
    for seg in SEGMENTS:
        assert seg.lower() in remote_val.lower(), f"segment in :466 {seg!r}"
        assert all(seg.lower() not in t.lower() for t in union.values()), f"segment x0 windows {seg!r}"
        assert data.lower().count(seg.lower().encode()) == 0, f"segment sys-wide A x0 {seg!r}"
        assert data.lower().count(seg.lower().encode("utf-16le")) == 0, f"segment sys-wide U x0 {seg!r}"
    assert data.lower().count(b"WlanPathMapping".lower()) == 0, "WlanPathMapping sys x0"
    print("driver OK: sys MATCH; windows 7x4, union 10 exact; %ls x0 per window; paths literal x1; remote segments INF-only")

def cls_of(name):
    lf = name.lower()
    for suf, cl in ((".tar.gz","tar.gz"),(".tgz","tgz"),(".zip","zip"),(".tar","tar"),(".7z","7z"),(".lz4","lz4")):
        if lf.endswith(suf): return cl
    return None

def check_archives():
    per, arch = {}, []
    for root, excl in SCOPES:
        c = collections.Counter()
        for dp, dns, fns in os.walk(root):
            if excl and dp == root: dns[:] = [d for d in dns if d not in excl]
            for f in fns:
                cl = cls_of(f)
                if cl:
                    c[cl] += 1
                    if cl != "lz4": arch.append((cl, os.path.join(dp,f)))
        per[root] = tuple(c[k] for k in CLASSES)
    assert per == PINS_SCOPE, f"per-scope census drift: {per}"
    assert dict(zip(CLASSES, tuple(sum(PINS_SCOPE[r][i] for r in PINS_SCOPE) for i in range(6)))) == {"zip":6,"tar":3,"tar.gz":0,"tgz":0,"7z":0,"lz4":25}, "totals"
    got_entries, hits, stems = {}, {n:[] for n in NAMES12}, {"wlfw":[],"otp_":[]}
    for cl, path in arch:
        assert cl in ("zip","tar"), f"unexpected listable class {cl}"
        assert os.path.getsize(path) <= 500*1024*1024, "SKIP-GT500MB would trigger"
        cnt = 0
        def note(name):
            base = name.replace("\\","/").rsplit("/",1)[-1].lower()
            for n in NAMES12:
                if base == n.lower(): hits[n].append((path,name))
            for st in stems:
                if st in base: stems[st].append((path,name))
        if cl == "zip":
            with zipfile.ZipFile(path) as z:
                for zi in z.infolist(): cnt += 1; note(zi.filename)
        else:
            with tarfile.open(path, "r:*") as tf:
                for m in tf: cnt += 1; note(m.name)
        got_entries[path] = cnt
    assert got_entries == ENTRIES, f"entries drift: {got_entries}"
    assert sum(v for k,v in got_entries.items() if k.endswith(".zip")) == 192, "zip entries 192"
    assert sum(v for k,v in got_entries.items() if k.endswith(".tar")) == 22738, "tar entries 22738"
    assert all(not v for v in hits.values()), f"12-name hits { {k:v for k,v in hits.items() if v} }"
    assert all(not v for v in stems.values()), f"stem hits {stems}"
    print("archives OK: census zip=6 tar=3 tar.gz=0 tgz=0 7z=0 lz4=25; entries zip=192 tar=22738; 12 names + wlfw/otp_ ZERO; 0B extracted")

TOKENS = ["WIFILANE2-CHAIN-EVIDENCED-REMOTE-INF-ONLY", SYS_SHA,
 "e1f7c4035c8b4cf99abf53dee4f94765f2d99b93be6053b4ef232863827c26ab",
 "e4bcfe880e71adaf6d1b76f69cf2a8eb26ef035ffc9ea6ee684d9fd5615ea8bc",
 "2749edfca75f481fd2851aaf9249c0cf703fb02efe4d1fc2e16b0040fdc591fe",
 REMOTE, PIL_GUID_ROW, r"\SystemRoot\System32\DRIVERS\bdwlan30.bin",
 r"\SystemRoot\System32\drivers\qca61x4.bin", "%s: no Board data file defined",
 "BoarddataFileName registry exist failed,  get from DPP", "zip=192", "tar=22738",
 "CONTENTS-UNSEARCHED", "296125", "0x1f7870", "0x1f7908",
 r"HKR,, Local,, %13%\WLANMDSP.MBN", "[WLAN_Hashmapping]", "PlatformExecute"] + NAMES12 + ["wlfw", "otp_"]

def check_audit(path):
    t = path.read_text(errors="replace")
    for tok in TOKENS: assert tok in t, f"audit token missing: {tok!r}"

def main():
    seed = "--seed" in sys.argv
    try:
        check_inf(); check_driver(); check_archives()
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            copy = TMP / "WIFILANE2-AUDIT-seed.md"
            copy.write_text(AUDIT.read_text(errors="replace").replace(
                "WIFILANE2-CHAIN-EVIDENCED-REMOTE-INF-ONLY", "WIFILANE2-ZZZZZZZ-CHAIN-EVIDENCED-REMOTE-INF-ONLY"))
            check_audit(copy)
            print("FAIL unexpected: seed passed"); return 1
        assert not TMP.exists(), "scratch absent pre-PASS"
        check_audit(AUDIT)
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
