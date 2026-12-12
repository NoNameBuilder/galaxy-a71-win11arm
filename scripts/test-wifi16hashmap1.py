#!/usr/bin/env python3
"""WIFI16HASHMAP1 harness: qcsubsys7150.inf wlan_pd/hashmapping lines (stdlib only)."""
import hashlib, pathlib, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "WIFI16HASHMAP1-AUDIT.md"
TMP = ROOT / "tmp" / "phase-wifi16hashmap1"
INF = ("vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf", 41340,
       "e1f7c4035c8b4cf99abf53dee4f94765f2d99b93be6053b4ef232863827c26ab")
SECTIONS = [(13, "Version"), (22, "DestinationDirs"), (25, "SourceDisksNames"),
 (28, "SourceDisksFiles"), (32, "ControlFlags"), (39, "Manufacturer"),
 (42, "WDTFSOCDeviceCategory"), (45, "Standard.NTARM64.10.0...16299"),
 (64, "Standard.NTARM64.10.0...18912"), (83, "SUBSYS_TI_Device.NT"),
 (88, "SUBSYS_TI_Device.NT.HW"), (91, "SUBSYS_Device.NT"), (96, "SUBSYS_Device.NT.HW"),
 (99, "SUBSYS_TI_Device_ADSP.NT"), (104, "SUBSYS_TI_Device_ADSP.NT.HW"),
 (107, "SUBSYS_Device_ADSP.NT"), (112, "SUBSYS_Device_ADSP.NT.HW"),
 (116, "SUBSYS_TI_Device.NT.Services"), (119, "SUBSYS_Device.NT.Services"),
 (122, "SUBSYS_TI_Device_ADSP.NT.Services"), (125, "SUBSYS_Device_ADSP.NT.Services"),
 (128, "SUBSYS_Device_AMSS_MSM.NT"), (133, "SUBSYS_Device_AMSS_MSM.NT.HW"),
 (136, "SUBSYS_Device_AMSS_MSM_MQBI.NT"), (141, "SUBSYS_Device_AMSS_MSM_MQBI.NT.HW"),
 (144, "SUBSYS_Device_AMSS_APQ_A.NT"), (149, "SUBSYS_Device_AMSS_APQ_A.NT.HW"),
 (152, "SUBSYS_TI_Device_AMSS_MPTM.NT"), (155, "SUBSYS_TI_Device_AMSS_MPTM.NT.HW"),
 (158, "SUBSYS_Device_AMSS_MPTM.NT"), (161, "SUBSYS_Device_AMSS_MPTM.NT.HW"),
 (165, "SUBSYS_Device_AMSS_MSM.NT.Services"), (168, "SUBSYS_Device_AMSS_MSM_MQBI.NT.Services"),
 (171, "SUBSYS_Device_AMSS_APQ_A.NT.Services"), (174, "SUBSYS_TI_Device_AMSS_MPTM.NT.Services"),
 (177, "SUBSYS_Device_AMSS_MPTM.NT.Services"), (180, "SUBSYSACL"), (183, "Drivers_Dir"),
 (188, "AMSS_PDInfo"), (193, "AMSS_Children_MSM"), (250, "AMSS_Children_MSM_MQBI"),
 (291, "AMSS_Children_APQ_A"), (304, "ADSP_PDInfo"), (309, "ADSP_Children"),
 (368, "SUBSYSReg"), (402, "SUBSYSReg_AMSS_COMMON"), (417, "SUBSYSReg_AMSS_MSM"),
 (420, "SUBSYSReg_AMSS_APQ_A"), (424, "SUBSYSReg_AMSS_MPTM"), (435, "SUBSYS_TI_Service_Inst"),
 (442, "SUBSYS_Service_Inst"), (450, "SUBSYSINST"), (460, "SUBSYS_Device.NT.Wdf"),
 (462, "SUBSYS_wdfsect"), (465, "WLAN_Hashmapping"), (474, "Strings")]
TOK = {
 "wlan_pd": ([190, 191, 203, 231, 260, 280, 301, 506, 507], 10),
 "modem": ([54, 73, 381, 405, 425, 432, 489, 491, 507], 9),
 "rfs": ([466], 1),
 "hashmapping": ([134, 142, 150, 465], 4),
 "WlanPathMapping": ([466], 1),
 "remote": ([466], 1),
 "local": ([475, 485], 2),
 "msm/modem": ([507], 1),
 "wlanmdsp": ([466], 1),
}
STAR = ";" + "*" * 123
FAMILY = {
 54: ';Modem Configurations',
 73: ';Modem Configurations',
 134: 'AddReg = SUBSYSACL, AMSS_Children_MSM, WLAN_Hashmapping, AMSS_PDInfo',
 142: 'AddReg = SUBSYSACL, AMSS_Children_MSM_MQBI, WLAN_Hashmapping, AMSS_PDInfo',
 150: 'AddReg = SUBSYSACL, AMSS_Children_APQ_A, WLAN_Hashmapping, AMSS_PDInfo',
 190: 'HKR, PDInfo\\0, "PDName", %REG_SZ%,    %WLAN_PD_NAME%',
 191: 'HKR, PDInfo\\0, "GUID",   %REG_SZ%,    %GUID_WLAN_PD%',
 203: 'HKR, Desktop\\0, "SurpriseRemovePD", %REG_SZ%,    %GUID_WLAN_PD%',
 231: 'HKR, Mobile\\0, "SurpriseRemovePD", %REG_SZ%,    %GUID_WLAN_PD%',
 260: 'HKR, Desktop\\0, "SurpriseRemovePD", %REG_SZ%,    %GUID_WLAN_PD%',
 280: 'HKR, Mobile\\0, "SurpriseRemovePD", %REG_SZ%,    %GUID_WLAN_PD%',
 301: 'HKR, Desktop\\0, "SurpriseRemovePD", %REG_SZ%,    %GUID_WLAN_PD%',
 381: ';SHUT--Flag to enable modem shutdown (1 is enabled, 0 is disabled)',
 405: ';SHUT--Flag to enable modem shutdown (1 is enabled, 0 is disabled)',
 425: ';VLMT--Mappings for Modem Proc from performance percentage to thermal mitigation level',
 432: 'HKR, AMSS_MPTM, "QMIDeviceName", %REG_SZ%, "modem"',
 465: '[WLAN_Hashmapping]',
 466: r'HKR, WlanPathMapping, Remote, %REG_SZ%, \rfs\msm\mpss\readonly\firmware\image\wlanmdsp.mbn',
 468: STAR,
 469: ';    DONOT DELETE THE EMPTY PLACEHOLDERS BELOW. THEY WILL BE AUTOPOPULATED DURING BUILD TIME',
 470: STAR,
 489: 'AMSS.DeviceDesc           = "Snapdragon (TM) X15 LTE Modem"',
 491: 'AMSSMPThermal.DeviceDesc  = "Qualcomm(R) Modem Limiting Thermal Device"',
 506: 'GUID_WLAN_PD  = "{AAC57310-BE12-4727-8523-76C215D1EC39}"',
 507: 'WLAN_PD_NAME  = "msm/modem/wlan_pd"',
}
SECTION_OF = {54: "Standard.NTARM64.10.0...16299", 73: "Standard.NTARM64.10.0...18912",
 134: "SUBSYS_Device_AMSS_MSM.NT.HW", 142: "SUBSYS_Device_AMSS_MSM_MQBI.NT.HW",
 150: "SUBSYS_Device_AMSS_APQ_A.NT.HW", 190: "AMSS_PDInfo", 191: "AMSS_PDInfo",
 203: "AMSS_Children_MSM", 231: "AMSS_Children_MSM", 260: "AMSS_Children_MSM_MQBI",
 280: "AMSS_Children_MSM_MQBI", 301: "AMSS_Children_APQ_A", 381: "SUBSYSReg",
 405: "SUBSYSReg_AMSS_COMMON", 425: "SUBSYSReg_AMSS_MPTM", 432: "SUBSYSReg_AMSS_MPTM",
 465: "WLAN_Hashmapping", 466: "WLAN_Hashmapping", 468: "WLAN_Hashmapping",
 469: "WLAN_Hashmapping", 470: "WLAN_Hashmapping", 489: "Strings", 491: "Strings",
 506: "Strings", 507: "Strings"}
REMOTE = r"\rfs\msm\mpss\readonly\firmware\image\wlanmdsp.mbn"

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def check_live():
    rel, size, want = INF
    p = ROOT / rel
    assert p.exists() and p.stat().st_size == size and sha(p) == want, "INF size/sha pin"
    data = p.read_bytes()
    assert data[:2] == b"\xff\xfe", "INF UTF-16LE BOM"
    lines = data.decode("utf-16le").splitlines()
    assert len(lines) == 509, "INF lines x509"
    secs = []
    for i, l in enumerate(lines, 1):
        s = l.strip()
        if s.startswith("[") and "]" in s:
            secs.append((i, s[1:s.index("]")]))
    assert secs == SECTIONS and len(secs) == 56, f"sections x56 exact got {len(secs)}"
    for tok, (nums, occ) in TOK.items():
        hits = [i + 1 for i, l in enumerate(lines) if tok.lower() in l.lower()]
        o = sum(l.lower().count(tok.lower()) for l in lines)
        assert hits == nums and o == occ, f"token {tok!r} lines={nums} occ={occ} got {hits}/{o}"
    union = sorted({i for i, l in enumerate(lines, 1)
                    if any(t in l.lower() for t in ("wlan_pd", "modem", "rfs", "hashmapping"))})
    assert union == [n for n in FAMILY if n not in (468, 469, 470)] and len(union) == 22, f"family union x22 got {union}"
    inspan = [i for i in range(465, 474) if lines[i - 1].strip()]
    assert inspan == [465, 466, 468, 469, 470], f"WLAN_Hashmapping span nonblank got {inspan}"
    cur, owner = None, {}
    for i, l in enumerate(lines, 1):
        s = l.strip()
        if s.startswith("[") and "]" in s:
            cur = s[1:s.index("]")]
        owner[i] = cur
    assert len(FAMILY) == 25, "family quoted x25"
    for n, want_line in FAMILY.items():
        assert lines[n - 1] == want_line, f"family line :{n}"
        assert owner[n] == SECTION_OF[n], f"section of :{n} got {owner[n]}"
    # section 3 split asserts (live lines only)
    p466 = [x.strip() for x in lines[465].split(",")]
    assert p466 == ["HKR", "WlanPathMapping", "Remote", "%REG_SZ%", REMOTE], f":466 split {p466}"
    p190 = [x.strip() for x in lines[189].split(",")]
    assert p190 == ["HKR", r"PDInfo\0", '"PDName"', "%REG_SZ%", "%WLAN_PD_NAME%"], f":190 split {p190}"
    k, v = lines[506].split("=", 1)
    assert k.strip() == "WLAN_PD_NAME" and v.strip() == '"msm/modem/wlan_pd"', ":507 split PD pair"
    k134, v134 = lines[133].split("=", 1)
    assert k134.strip() == "AddReg" and "WLAN_Hashmapping" in v134 and "AMSS_PDInfo" in v134, ":134 AddReg tail"
    p432 = [x.strip() for x in lines[431].split(",")]
    assert p432[-1] == '"modem"' and '"QMIDeviceName"' in p432, ":432 modem is QMIDeviceName value"
    assert not any(l.strip().startswith("HKR, WlanPathMapping, Local") for l in lines), "no Local value-name row"
    print("live OK: INF MATCH 41340 e1f7c403...; sections x56; tokens wlan_pd 9L/10o modem 9/9 rfs 1/1 hashmapping 4/4; family union x22 +span =25 exact; :466 Remote dest exact")

TOKENS = ["WIFI16HASHMAP-LINES-NAMED",
 "e1f7c4035c8b4cf99abf53dee4f94765f2d99b93be6053b4ef232863827c26ab",
 "vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf",
 "msm/modem/wlan_pd", "WlanPathMapping",
 r"HKR, WlanPathMapping, Remote, %REG_SZ%, \rfs\msm\mpss\readonly\firmware\image\wlanmdsp.mbn",
 r"\rfs\msm\mpss\readonly\firmware\image\wlanmdsp.mbn",
 'WLAN_PD_NAME  = "msm/modem/wlan_pd"',
 "[WLAN_Hashmapping]", "56 sections", "465:[WLAN_Hashmapping]", "474:[Strings]"]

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
            copy = TMP / "WIFI16HASHMAP1-AUDIT-seed.md"
            copy.write_text(AUDIT.read_text(errors="replace").replace("msm/modem/wlan_pd", "msm/modem/wlan_zz"))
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
