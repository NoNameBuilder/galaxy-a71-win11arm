#!/usr/bin/env python3
"""WIFILANE5 harness: qcsubsys PD path table + WlanPathMapping INF blocks (stdlib only)."""
import hashlib, pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "docs" / "audits" / "wifi" / "WIFILANE5-AUDIT.md"
TMP = ROOT / "tmp" / "phase-wifilane5"
SYS = {
 "qcsubsys7150.sys": ("vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.sys", 784600,
        "ec282849a4fced122f8ec006db1871e88d2ce9b9ac763602a65be2efcd358ceb", 4317, 201, 139),
 "qcpil7150.sys": ("vendor/drivers/Drivers/SOC/HexagonLoader/qcpil7150.sys", 180496,
        "5d760a69765b459e544e9744bfc1fb173ba9a72e3eb147b543636a6408b50826", 1325, 67, 48),
 "qcwlan7150.sys": ("vendor/drivers/Drivers/WLAN/qcwlan7150.sys", 2604808,
        "d0633f09a647274126d325a5b3d71d1ec248baa9f20fcf23c78f248a43cc3c16", 20446, 613, 576),
}
INFS = {
 "qcsubsys7150.inf": ("vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf", 41340,
        "e1f7c4035c8b4cf99abf53dee4f94765f2d99b93be6053b4ef232863827c26ab", 509),
 "qcpil7150.inf": ("vendor/drivers/Drivers/SOC/HexagonLoader/qcpil7150.inf", 12706,
        "e4bcfe880e71adaf6d1b76f69cf2a8eb26ef035ffc9ea6ee684d9fd5615ea8bc", 148),
 "qcwlan7150.inf": ("vendor/drivers/Drivers/WLAN/qcwlan7150.inf", 28484,
        "2749edfca75f481fd2851aaf9249c0cf703fb02efe4d1fc2e16b0040fdc591fe", 344),
}
TOKS = ("qualcomm", "rfs", "msm", "mpss", "adsp", "wlan")
REMOTE_LINE = r"HKR, WlanPathMapping, Remote, %REG_SZ%, \rfs\msm\mpss\readonly\firmware\image\wlanmdsp.mbn"
LOCAL_LINE = r"HKR,, Local,, %13%\WLANMDSP.MBN"
STAR = ";" + "*" * 123
DASH = ";" + "-" * 77
SUB25 = [
 (0x36cd0,0x36cee,"WlanPathMapping"),
 (0x36e18,0x36e4c,"pd_dump_wlan_process.*.elf"),
 (0x36e50,0x36eb0,r"\DriverData\QUALCOMM\TFTP\rfs\msm\mpss\ramdumps" + "\\"),
 (0x36eb8,0x36eec,"pd_dump_wlan_process.count"),
 (0x36f28,0x36f88,r"\DriverData\QUALCOMM\TFTP\rfs\msm\adsp\ramdumps" + "\\"),
 (0x46c30,0x46c5c,"Qualcomm(R) Aqstic(TM)"),
 (0x46ca0,0x46ce2,"Qualcomm(R) System Manager Device"),
 (0x46cf0,0x46d42,"Qualcomm(R) Modem Limiting Thermal Device"),
 (0x46d50,0x46dac,"Qualcomm Combined Subsystem Driver Test Device"),
 (0x46db0,0x46df4,"Qualcomm(R) Service Manager Device"),
 (0x46e00,0x46e4a,"Qualcomm Sensors Subsystem Bus Device"),
 (0x46e50,0x46e9e,"Qualcomm(R) Subsystem Dependency Device"),
 (0x46ea0,0x46ede,"Qualcomm(R) Hexagon(TM) 692 DSP"),
 (0x46ee0,0x46f34,"Qualcomm Secure Processor Subsystem Device"),
 (0xb6cc0,0xb6ce6,r"\Device\SUBSYS_ADSP"),
 (0xb6d30,0xb6d4a,"AdspImagePath"),
 (0xb6d50,0xb6d74,"AdspRestartEnabled"),
 (0xb6db8,0xb6dd6,"AdspLicensePath"),
 (0xb6e78,0xb6eb6,r"\SystemRoot\system32\qcadsp.mbn"),
 (0xb9a84,0xb9ac8,"Qualcomm Combined Subsystem Driver"),
 (0xb9ca8,0xb9cde,"Qualcomm Technologies, Inc."),
 (0xb9d08,0xb9d4e,"Qualcomm Audio DSP Subsystem Driver"),
 (0xb9df4,0xb9e7a,"Copyright (C) 2013 Qualcomm Technologies, Inc. All rights reserved."),
 (0xb9ee8,0xb9f0e,"Qualcomm Snapdragon"),
 (0xbdfe4,0xbdffa,"Qualcomm In"),
]
PIL5 = [
 (0x26d18,0x26d4e,"Qualcomm Technologies, Inc."),
 (0x26d78,0x26dba,"Qualcomm(R) System Manager Device"),
 (0x26e58,0x26ede,"Copyright (C) 2013 Qualcomm Technologies, Inc. All rights reserved."),
 (0x26f44,0x26f6a,"Qualcomm Snapdragon"),
 (0x2a822,0x2a838,"Qualcomm In"),
]
WLAN22 = [
 (0x1c8268,0x1c82c0,r"\BaseNamedObjects\Global\EVENT_QCWLAN_NOTIFY"),
 (0x1cd8f0,0x1cd91a,"WLAN_PMICXO.PROVISION"),
 (0x1cde40,0x1cde6a,"WLAN_CLPC.PROVISION%s"),
 (0x1cdf18,0x1cdf32,"%sbdwlanu.b%s"),
 (0x1cdf38,0x1cdf50,"%sbdwlan.b%s"),
 (0x1d2428,0x1d2454,"WLAN_SAR2CFG.PROVISION"),
 (0x1deaf0,0x1deb14,"Rome11WlanSysSleep"),
 (0x1dfaf0,0x1dfb14,"WlanLocationClient"),
 (0x1dfb18,0x1dfb44,"WlanLocationServerTest"),
 (0x1dfbf0,0x1dfc06,"QmuxWlanLib"),
 (0x1dfe58,0x1dfe7c,"BugCheckOnWlanInit"),
 (0x1e3218,0x1e3246,"SetWlanLowRssiThreshold"),
 (0x1e3640,0x1e3652,"rfsEnable"),
 (0x1f7288,0x1f72a4,"WLAN.PROVISION"),
 (0x1f73e0,0x1f7406,"WLAN_CLPC.PROVISION"),
 (0x274118,0x27414e,"Qualcomm Technologies, Inc."),
 (0x274178,0x2741c0,"Qualcomm(R) Wi-Fi B/G/N/AC (2x2) Svc"),
 (0x274220,0x27423c,"qcwlan8180.sys"),
 (0x274264,0x2742ea,"Copyright (C) 2013 Qualcomm Technologies, Inc. All rights reserved."),
 (0x274314,0x274330,"qcwlan8180.sys"),
 (0x274354,0x27437a,"Qualcomm Snapdragon"),
 (0x27a613,0x27a629,"Qualcomm In"),
]
LKMDTEL12 = [
 (0xb6778,0xb67b2,"A","LKMDTEL: WerLiveKernelCreateReport failed with status 0x%X"),
 (0xb67b8,0xb67fc,"A","LKMDTEL: WerPolicy is WerLiveKernelPolicyNoDump, no dump is allowed."),
 (0xb6800,0xb6830,"A","LKMDTEL: WerLiveCancelReport failed, status 0x%X"),
 (0xb6838,0xb684f,"A","LKMDTEL: Invalid params"),
 (0xb6858,0xb6881,"A","LKMDTEL: ZwOpenKey failed with scode 0x%x"),
 (0xb6888,0xb68aa,"U","MaxReportSizeInMB"),
 (0xb68b0,0xb6924,"U",r"\Registry\Machine\SYSTEM\CurrentControlSet\Control\LKMDTel"),
 (0xb6928,0xb697b,"A","LKMDTEL: Secondary size updated. Max Report Size = %d, Max Secondary Data Size = %d"),
 (0xb6980,0xb69cd,"A","LKMDTEL: LkmdTelpWriteDumpFile: WerLiveKernelOpenDumpFile failed, status 0x%X"),
 (0xb69d0,0xb6a17,"A","LKMDTEL: LkmdTelSubmitReport: LkmdTelpWriteDumpFile failed, status 0x%X"),
 (0xb6a20,0xb6a6b,"A","LKMDTEL: LkmdTelSubmitReport: WerLiveKernelSubmitReport failed, status 0x%X"),
 (0xb6a70,0xb6abb,"A","LKMDTEL: LkmdTelSubmitReport: WerLiveKernelCancelReport failed, status 0x%X"),
]
WLAN_REMAINDER_OFFSETS = [0x274118,0x274178,0x274220,0x274264,0x274314,0x274354,0x27a613]

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def aruns(data, n=4):
    pat = rb"[\x20-\x7e]{%d,}" % n
    return [(m.start(), m.end(), "A", m.group().decode()) for m in re.finditer(pat, data)]
def uruns(data, n=4):
    pat = rb"(?:[\x20-\x7e]\x00){%d,}" % n
    return [(m.start(), m.end(), "U", m.group().decode("utf-16le")) for m in re.finditer(pat, data)]
def byte_hits(data, token):
    out = {}; low = data.lower()
    for enc, pat in (("A", token.encode()), ("U", token.encode("utf-16le"))):
        hits = []; i = 0; needle = pat.lower()
        while True:
            j = low.find(needle, i)
            if j < 0: break
            hits.append(j); i = j + 1
        out[enc] = hits
    return out
def ucensus(data):
    filt = [(s, e, t) for s, e, _, t in uruns(data, 8) if any(k in t.lower() for k in TOKS)]
    return filt
def grep(lines, token):
    n = token.lower()
    return [(i, l) for i, l in enumerate(lines, 1) if n in l.lower()]

def check_live():
    datas = {}; allruns = {}
    for name, (rel, size, want, na, nu, nu8) in SYS.items():
        p = ROOT / rel
        assert p.exists() and p.stat().st_size == size and sha(p) == want, f"{name} size/sha pin MATCH WIFILANE4"
        datas[name] = p.read_bytes()
        A = aruns(datas[name]); U = uruns(datas[name]); U8 = uruns(datas[name], 8)
        assert (len(A), len(U), len(U8)) == (na, nu, nu8), f"{name} run totals A{na}/U{nu}/U8{nu8}"
        allruns[name] = sorted(A + U)
    sub, pil, wlan = "qcsubsys7150.sys", "qcpil7150.sys", "qcwlan7150.sys"
    # -- Task 1: qcsubsys UTF16 census x25
    fc = ucensus(datas[sub])
    assert fc == SUB25, "qcsubsys UTF16 census x25 exact"
    assert len(fc) == 25 and len(fc) <= 40 and len({t for _, _, t in fc}) == 25, "qcsubsys census 25 distinct <=40"
    for tok, want in (("qualcomm", 17), ("rfs", 2), ("msm", 2), ("mpss", 1), ("adsp", 6), ("wlan", 3)):
        assert sum(1 for _, _, t in fc if tok in t.lower()) == want, f"qcsubsys token {tok} x{want}"
    assert [s for s, _, _ in fc] == sorted(s for s, _, _ in fc), "qcsubsys census offset-sorted"
    # PD/subsystem subset rows 1-5 + 15-19 (indices 0-4, 14-18)
    subset = fc[:5] + fc[14:19]
    assert [t for _, _, t in subset] == [SUB25[i][2] for i in (0,1,2,3,4,14,15,16,17,18)], "PD subset x10 order"
    assert sum(1 for _, _, t in fc) - 10 == 15, "non-path Qualcomm strings x15"
    # -- Task 1b: LKMDTel +-512 window x12 == quoted
    win = [r for r in allruns[sub] if 0xb68b0 - 512 <= r[0] <= 0xb68b0 + 512]
    assert len(win) == 12 and len(win) <= 15, "LKMDTel window x12 <=15"
    assert win == LKMDTEL12, "LKMDTel quoted == full window exact"
    assert [r for r in win if r"\registry" in r[3].lower()] == [LKMDTEL12[6]], "LKMDTel window sole Registry run"
    assert byte_hits(datas[sub], r"\Registry\Machine") == {"A": [], "U": [0xb68b0, 0xb70f8]}, "qcsubsys RegistryMachine U x2 file-wide"
    # -- Task 4 (check early): qcpil x5, qcwlan x22/21
    fp = ucensus(datas[pil])
    assert fp == PIL5 and len(fp) <= 15, "qcpil UTF16 census x5 exact"
    for tok in ("rfs", "msm", "mpss", "adsp", "wlan"):
        assert sum(1 for _, _, t in fp if tok in t.lower()) == 0, f"qcpil token {tok} x0"
    fw = ucensus(datas[wlan])
    assert fw == WLAN22, "qcwlan UTF16 census x22 exact"
    assert len(fw) == 22 and len({t for _, _, t in fw}) == 21, "qcwlan 22 runs / 21 distinct"
    assert fw[:15] == WLAN22[:15], "qcwlan quoted first-15 exact"
    assert [s for s, _, _ in fw[15:]] == WLAN_REMAINDER_OFFSETS, "qcwlan remainder x7 offsets"
    assert sum(1 for _, _, t in fw if "qualcomm" in t.lower()) == 5, "qcwlan qualcomm x5"
    assert sum(1 for _, _, t in fw if "wlan" in t.lower()) == 16, "qcwlan wlan x16"
    assert sum(1 for _, _, t in fw if "rfs" in t.lower()) == 1 and fw[12][2] == "rfsEnable", "qcwlan rfs only rfsEnable"
    for tok in ("msm", "mpss", "adsp"):
        assert sum(1 for _, _, t in fw if tok in t.lower()) == 0, f"qcwlan token {tok} x0"
    assert [t for _, _, t in fw].count("qcwlan8180.sys") == 2, "qcwlan8180.sys dup exact x2"
    # -- Task 3: segments in qcsubsys + joined x0 all 3
    assert byte_hits(datas[sub], r"\rfs") == {"A": [], "U": [0x36e82, 0x36f5a]}, "qcsubsys \\rfs U x2"
    assert byte_hits(datas[sub], r"\msm") == {"A": [], "U": [0x36e8a, 0x36f62]}, "qcsubsys \\msm U x2"
    assert byte_hits(datas[sub], r"\mpss") == {"A": [], "U": [0x36e92]}, "qcsubsys \\mpss U x1"
    for tok in (r"\readonly", r"\firmware", r"\image", r"\wlanmdsp.mbn", "wlanmdsp", r"\WLANMDSP.MBN", "%13%"):
        assert byte_hits(datas[sub], tok) == {"A": [], "U": []}, f"qcsubsys {tok} ABSENT x0"
    joined_remote = r"\rfs\msm\mpss\readonly\firmware\image\wlanmdsp.mbn"
    joined_local = r"%13%\WLANMDSP.MBN"
    for fn in SYS:
        assert byte_hits(datas[fn], joined_remote) == {"A": [], "U": []}, f"{fn} joined Remote x0 A+U"
        assert byte_hits(datas[fn], joined_local) == {"A": [], "U": []}, f"{fn} joined Local x0 A+U"
        assert byte_hits(datas[fn], "wlanmdsp") == {"A": [], "U": []}, f"{fn} wlanmdsp x0"
    assert byte_hits(datas[pil], r"\rfs") == {"A": [], "U": []} and byte_hits(datas[wlan], r"\rfs") == {"A": [], "U": []}, "qcpil/qcwlan \\rfs x0"
    # -- Task 2: INFs
    lines = {}
    for name, (rel, size, want, nlines) in INFS.items():
        ip = ROOT / rel
        assert ip.stat().st_size == size and sha(ip) == want, f"{name} size/sha pin"
        ls = ip.read_bytes().decode("utf-16le").splitlines()
        assert len(ls) == nlines, f"{name} lines x{nlines}"
        lines[name] = ls
    sl = lines["qcsubsys7150.inf"]; wl_ = lines["qcwlan7150.inf"]; pl = lines["qcpil7150.inf"]
    # whole [WLAN_Hashmapping] section :465-473 exact
    assert sl[464:473] == ["[WLAN_Hashmapping]", REMOTE_LINE, "", STAR,
        ";    DONOT DELETE THE EMPTY PLACEHOLDERS BELOW. THEY WILL BE AUTOPOPULATED DURING BUILD TIME",
        STAR, "", "", ""], "qcsubsys INF section :465-473 exact"
    assert sl[473].strip() == "[Strings]", "qcsubsys INF next header :474"
    assert grep(sl, "Remote") == [(466, REMOTE_LINE)], "qcsubsys Remote x1 :466"
    assert grep(sl, "WlanPathMapping") == [(466, REMOTE_LINE)], "qcsubsys WlanPathMapping x1"
    assert grep(sl, "Local") == [(475, "; non localizable"), (485, "; localizable")], "qcsubsys Local substring x2 comments only"
    assert grep(sl, "%13%") == [(440, r"ServiceBinary = %13%\qcsubsysti7150.sys"),
                                  (447, r"ServiceBinary = %13%\qcsubsys7150.sys")], "qcsubsys %13% x2 ServiceBinary"
    assert grep(sl, "wlan_hashmapping") == [(134, "AddReg = SUBSYSACL, AMSS_Children_MSM, WLAN_Hashmapping, AMSS_PDInfo"),
        (142, "AddReg = SUBSYSACL, AMSS_Children_MSM_MQBI, WLAN_Hashmapping, AMSS_PDInfo"),
        (150, "AddReg = SUBSYSACL, AMSS_Children_APQ_A, WLAN_Hashmapping, AMSS_PDInfo"),
        (465, "[WLAN_Hashmapping]")], "qcsubsys WLAN_Hashmapping referrers + header"
    # qcwlan context :93-102 exact
    assert wl_[92:102] == ["[QcWlan.I.addPath]", "AddReg = QcWlan.addPath.AddReg", "",
        "[QcWlan.addPath.AddReg]", LOCAL_LINE, "", DASH,
        "; Wireless Local Area Network Adaptor Common", DASH, "[QcWlan.Reg]"], "qcwlan context :93-102 exact"
    assert grep(wl_, "Local") == [(97, LOCAL_LINE),
        (100, "; Wireless Local Area Network Adaptor Common"),
        (325, "; Localizable Strings")], "qcwlan Local substring x3"
    assert grep(wl_, "%13%") == [(97, LOCAL_LINE),
        (165, r"ServiceBinary  = %13%\qcwlan7150.sys")], "qcwlan %13% x2"
    assert grep(wl_, "wlanmdsp") == [(97, LOCAL_LINE),
        (121, "wlanmdsp.mbn = 1,"), (145, "wlanmdsp.mbn")], "qcwlan wlanmdsp x3"
    assert grep(wl_, "WlanPathMapping") == [] and grep(wl_, "Remote") == [], "qcwlan mapping/Remote x0"
    # qcpil path-mapping x0
    for tok in ("WlanPathMapping", "Remote", "rfs", "msm", "mpss", "adsp", "wlanmdsp", "firmware", "readonly"):
        assert grep(pl, tok) == [], f"qcpil INF {tok} x0"
    assert grep(pl, "Local") == [(138, ";Localizable Strings"), (144, ";Non-localizable Strings")], "qcpil Local x2 comments"
    p13 = grep(pl, "%13%")
    assert [i for i, _ in p13] == [67, 129], "qcpil %13% lines :67/:129"
    assert "PlatformExecute" in p13[0][1] and r"%13%\QcSkExt7150.exe" in p13[0][1], "qcpil :67 PlatformExecute line"
    assert p13[1] == (129, r"ServiceBinary  = %13%\qcpil7150.sys"), "qcpil :129 ServiceBinary line"
    print("live OK: 3 sys MATCH WIFILANE4; qcsubsys UTF16 x25 (PD subset x10, 2 ramdumps); LKMDTel window x12 sole path; INF Remote x1/Local field x0 qcsubsys, Local x1 qcwlan, qcpil mapping x0; segments 1-3 ramdumps-only, joined x0 all3; qcpil x5 / qcwlan x22 no path token")

TOKENS = ["WIFILANE5-PDTABLE-2RAMDUMPS-JOINED-INF-ONLY",
 "ec282849a4fced122f8ec006db1871e88d2ce9b9ac763602a65be2efcd358ceb",
 "5d760a69765b459e544e9744bfc1fb173ba9a72e3eb147b543636a6408b50826",
 "d0633f09a647274126d325a5b3d71d1ec248baa9f20fcf23c78f248a43cc3c16",
 "e1f7c4035c8b4cf99abf53dee4f94765f2d99b93be6053b4ef232863827c26ab",
 "e4bcfe880e71adaf6d1b76f69cf2a8eb26ef035ffc9ea6ee684d9fd5615ea8bc",
 "2749edfca75f481fd2851aaf9249c0cf703fb02efe4d1fc2e16b0040fdc591fe",
 REMOTE_LINE, LOCAL_LINE, STAR, DASH,
 r"\Registry\Machine\SYSTEM\CurrentControlSet\Control\LKMDTel",
 r"\DriverData\QUALCOMM\TFTP\rfs\msm\mpss\ramdumps" + "\\",
 r"\DriverData\QUALCOMM\TFTP\rfs\msm\adsp\ramdumps" + "\\",
 r"ServiceBinary  = %13%\qcpil7150.sys",
 "WlanPathMapping", "pd_dump_wlan_process.count", "rfsEnable", "qcwlan8180.sys",
 "0xb68b0", "0x36e50", "0x36f28", "0x36e82", "0x274220",
 "×25", "×22", "×21", "≤40", "≤15"]

def check_audit(path):
    t = path.read_text(errors="replace")
    for tok in TOKENS:
        assert tok in t, f"audit token missing: {tok!r}"

def main():
    seed = "--seed" in sys.argv
    try:
        check_live()
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            copy = TMP / "WIFILANE5-AUDIT-seed.md"
            copy.write_text(AUDIT.read_text(errors="replace").replace(
                "WIFILANE5-PDTABLE-2RAMDUMPS-JOINED-INF-ONLY", "WIFILANE5-ZZZZZZZ-PDTABLE-2RAMDUMPS-JOINED-INF-ONLY"))
            check_audit(copy)  # must FAIL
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
