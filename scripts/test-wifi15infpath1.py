#!/usr/bin/env python3
"""WIFI15INFPATH1 harness: qcsubsys7150.inf path values (stdlib only)."""
import hashlib, pathlib, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "WIFI15INFPATH1-AUDIT.md"
TMP = ROOT / "tmp" / "phase-wifi15infpath1"
INF = ("vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf", 41340,
       "e1f7c4035c8b4cf99abf53dee4f94765f2d99b93be6053b4ef232863827c26ab")
# lines 440-490 exact (440-based, 51 lines, no adjustment)
L440_490 = [
 'ServiceBinary = %13%\\qcsubsysti7150.sys',
 'AddReg        = SUBSYSINST',
 '[SUBSYS_Service_Inst]',
 'DisplayName   = %SUBSYS.SVCDESC%',
 'ServiceType   = 1               ; SERVICE_KERNEL_DRIVER',
 'StartType     = 3               ; SERVICE_DEMAND_START (3) SERVICE_SYSTEM_START (1)',
 'ErrorControl  = 1               ; SERVICE_ERROR_NORMAL',
 'ServiceBinary = %13%\\qcsubsys7150.sys',
 'AddReg        = SUBSYSINST',
 '',
 '[SUBSYSINST]',
 'HKR, Parameters\\DIAG, "FreeReservedMemory",    %REG_DWORD%, 1',
 'HKR, Parameters,      "DogBiteRegDump",        %REG_DWORD%, 1',
 'HKR, Parameters,      "DebugSmp2pTimeout",     %REG_DWORD%, 1',
 'HKR, Parameters,      "ADSPRestartEnabled",    %REG_DWORD%, 0',
 'HKR, Parameters,      "AMSSRestartEnabled",    %REG_DWORD%, 1',
 'HKR, Parameters,      "CdspRestartEnabled",    %REG_DWORD%, 0',
 'HKR, Parameters,      "SpssRestartEnabled",    %REG_DWORD%, 0',
 'HKR, Parameters,      "AMSSIgnoreWdogEnabled", %REG_DWORD%, 1',
 '',
 '[SUBSYS_Device.NT.Wdf]',
 'KmdfService = qcsubsys, SUBSYS_wdfsect',
 '[SUBSYS_wdfsect]',
 'KmdfLibraryVersion = 1.25',
 '',
 '[WLAN_Hashmapping]',
 r'HKR, WlanPathMapping, Remote, %REG_SZ%, \rfs\msm\mpss\readonly\firmware\image\wlanmdsp.mbn',
 '',
 ';***************************************************************************************************************************',
 ';    DONOT DELETE THE EMPTY PLACEHOLDERS BELOW. THEY WILL BE AUTOPOPULATED DURING BUILD TIME',
 ';***************************************************************************************************************************',
 '',
 '',
 '',
 '[Strings]',
 '; non localizable',
 'REG_SZ                 = 0x00000000',
 'REG_DWORD              = 0x00010001',
 'REG_BINARY             = 0x00000001',
 'REG_MULTI_SZ           = 0x00010000',
 'SPSVCINST_ASSOCSERVICE = 0x00000002',
 'REG_QWORD              = 0x000B0001',
 'FASTRPC                = 1',
 'TFTP                   = 2',
 '',
 '; localizable',
 'QUALCOMM                  = "Qualcomm Technologies, Incorporated"',
 'DiskId1                   = "Qualcomm Combined Subsystem Driver Installation Disk"',
 'ADSP.DeviceDesc           = "Qualcomm(R) Aqstic(TM)"',
 'AMSS.DeviceDesc           = "Snapdragon (TM) X15 LTE Modem"',
 'AMSS_NM.DeviceDesc        = "Qualcomm(R) System Manager Device"',
]
# token -> (line#, occ) CI substring counts, live actuals
TOK = {
 "wlan_pd": ([190,191,203,231,260,280,301,506,507], 10),
 "msm/modem": ([507], 1),
 "rfs": ([466], 1),
 "DriverData": ([], 0),
 "WlanPathMapping": ([466], 1),
 "ramdumps": ([], 0),
 "wlanmdsp": ([466], 1),
 "WLAN_Hashmapping": ([134,142,150,465], 4),
}
EXTRA = {
 134: 'AddReg = SUBSYSACL, AMSS_Children_MSM, WLAN_Hashmapping, AMSS_PDInfo',
 142: 'AddReg = SUBSYSACL, AMSS_Children_MSM_MQBI, WLAN_Hashmapping, AMSS_PDInfo',
 150: 'AddReg = SUBSYSACL, AMSS_Children_APQ_A, WLAN_Hashmapping, AMSS_PDInfo',
 190: 'HKR, PDInfo\\0, "PDName", %REG_SZ%,    %WLAN_PD_NAME%',
 191: 'HKR, PDInfo\\0, "GUID",   %REG_SZ%,    %GUID_WLAN_PD%',
 506: 'GUID_WLAN_PD  = "{AAC57310-BE12-4727-8523-76C215D1EC39}"',
 507: 'WLAN_PD_NAME  = "msm/modem/wlan_pd"',
}
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def check_live():
    rel, size, want = INF
    p = ROOT / rel
    assert p.exists() and p.stat().st_size == size and sha(p) == want, "INF size/sha pin"
    data = p.read_bytes()
    assert data[:2] == b"\xff\xfe", "INF UTF-16LE BOM"
    lines = data.decode("utf-16le").splitlines()
    assert len(lines) == 509, "INF lines x509"
    assert lines[439:490] == L440_490 and len(L440_490) == 51, "lines 440-490 exact"
    assert lines[464] == "[WLAN_Hashmapping]" and lines[465] == L440_490[26], ":465/:466 block"
    assert lines[446] == 'ServiceBinary = %13%\\qcsubsys7150.sys', ":447 own ServiceBinary"
    for tok, (nums, occ) in TOK.items():
        hits = [i+1 for i, l in enumerate(lines) if tok.lower() in l.lower()]
        o = sum(l.lower().count(tok.lower()) for l in lines)
        assert hits == nums and o == occ, f"token {tok!r} lines={nums} occ={occ} got {hits}/{o}"
    for n, want_line in EXTRA.items():
        assert lines[n-1] == want_line, f"extra line :{n}"
    secs = [l.strip() for l in lines if l.strip().startswith("[")]
    assert len(secs) == 56 and "[WLAN_Hashmapping]" in secs and "[Strings]" in secs and "[AMSS_PDInfo]" in secs, "sections x56 incl WLAN_Hashmapping/Strings/AMSS_PDInfo"
    assert not any("DriverData" in l for l in lines), "DriverData ABSENT whole INF"
    assert not any("ramdumps" in l.lower() for l in lines), "ramdumps ABSENT whole INF"
    print("live OK: INF MATCH 41340 e1f7c403...; 440-490 exact; [WLAN_Hashmapping] :465/:466 Remote; tokens wlan_pd 9L/10o msm/modem 1/1 rfs 1/1 DriverData 0/0 WlanPathMapping 1/1 ramdumps 0/0 wlanmdsp 1/1")

TOKENS = ["WIFI15INFPATH-VALUES-NAMED",
 "e1f7c4035c8b4cf99abf53dee4f94765f2d99b93be6053b4ef232863827c26ab",
 "vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf",
 "msm/modem/wlan_pd", "WlanPathMapping",
 r"HKR, WlanPathMapping, Remote, %REG_SZ%, \rfs\msm\mpss\readonly\firmware\image\wlanmdsp.mbn",
 'WLAN_PD_NAME  = "msm/modem/wlan_pd"',
 "[WLAN_Hashmapping]", "DriverData", "ramdumps", "440-490"]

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
            copy = TMP / "WIFI15INFPATH1-AUDIT-seed.md"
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
