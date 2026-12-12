#!/usr/bin/env python3
"""WIFILANE4 harness: qcsubsys/qcpil registry-consumer windows (stdlib only)."""
import hashlib, pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "WIFILANE4-AUDIT.md"
TMP = ROOT / "tmp" / "phase-wifilane4"
SYS = {
 "qcsubsys7150.sys": ("vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.sys", 784600,
        "ec282849a4fced122f8ec006db1871e88d2ce9b9ac763602a65be2efcd358ceb", 4317, 201),
 "qcpil7150.sys": ("vendor/drivers/Drivers/SOC/HexagonLoader/qcpil7150.sys", 180496,
        "5d760a69765b459e544e9744bfc1fb173ba9a72e3eb147b543636a6408b50826", 1325, 67),
 "qcwlan7150.sys": ("vendor/drivers/Drivers/WLAN/qcwlan7150.sys", 2604808,
        "d0633f09a647274126d325a5b3d71d1ec248baa9f20fcf23c78f248a43cc3c16", 20446, 613),
}
SUBINF = ("vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf", 41340,
          "e1f7c4035c8b4cf99abf53dee4f94765f2d99b93be6053b4ef232863827c26ab")
WLANINF = ("vendor/drivers/Drivers/WLAN/qcwlan7150.inf", 28484,
           "2749edfca75f481fd2851aaf9249c0cf703fb02efe4d1fc2e16b0040fdc591fe")
T1_QUOTED_SUB = [  # qcsubsys Zw +-512, <=20 total
 (0xb6858,0xb6881,"A","LKMDTEL: ZwOpenKey failed with scode 0x%x"),
 (0xb6888,0xb68aa,"U","MaxReportSizeInMB"),
 (0xb68b0,0xb6924,"U",r"\Registry\Machine\SYSTEM\CurrentControlSet\Control\LKMDTel"),
 (0xb89fc,0xb8a06,"A","ZwOpenFile"),
 (0xb8a24,0xb8a2b,"A","ZwClose"),
 (0xb8b90,0xb8bb0,"A","IoOpenDeviceInterfaceRegistryKey"),
 (0xb8bc4,0xb8bd3,"A","ZwQueryValueKey"),
 (0xb8bf8,0xb8c0b,"A","ZwEnumerateValueKey"),
 (0xb9388,0xb9393,"A","ZwWriteFile"),
 (0xb944a,0xb945c,"A","ExAcquireFastMutex"),
 (0xb9460,0xb9469,"A","ZwOpenKey"),
 (0xb946c,0xb948a,"A","KeCapturePersistentThreadState"),
]
T2_QUOTED_SUB = [  # qcsubsys Parameters U +-256, <=15 total
 (0x36bc8,0x36c08,"U",r"C:\Windows\System32\qcdsp1v2.MBN"),
 (0x36c50,0x36c64,"U","Parameters"),
 (0x36c68,0x36ca0,"U","WaitForVolStartupAppComplete"),
 (0x36ca8,0x36cbc,"U","FirmwareID"),
 (0x36cc0,0x36cca,"U","Local"),
 (0x36cd0,0x36cee,"U","WlanPathMapping"),
 (0x36cf0,0x36cfc,"U","Remote"),
 (0xb7410,0xb7424,"U","Interfaces"),
 (0xb7428,0xb744e,"U",r"\Device\SUBSYS_SCSS"),
 (0xb7468,0xb7482,"U","ScssImagePath"),
 (0xb7488,0xb74ac,"U","ScssRestartEnabled"),
 (0xb74b0,0xb74c4,"U","Parameters"),
 (0xb74c8,0xb74de,"U",r"\Device\QSM"),
 (0xb7538,0xb754e,"U",r"\Device\PIL"),
 (0xb75a0,0xb75c4,"U","SpssRestartEnabled"),
]
T3_QUOTED_SUB = [  # qcsubsys ramdumps +-512 @0x36e82, full window <=25
 (0x36ca8,0x36cbc,"U","FirmwareID"),
 (0x36cc0,0x36cca,"U","Local"),
 (0x36cd0,0x36cee,"U","WlanPathMapping"),
 (0x36cf0,0x36cfc,"U","Remote"),
 (0x36d00,0x36d04,"A","NULL"),
 (0x36d08,0x36d10,"U","VLMT"),
 (0x36d18,0x36d32,"U","QMIDeviceName"),
 (0x36d40,0x36d56,"U","NumChildren"),
 (0x36d58,0x36d69,"A","msm/modem/wlan_pd"),
 (0x36d70,0x36dbe,"A","[HLOS] Failure in SendPDRestartRequestMsg with qmi error: QMI_ERR_DISABLED_V01"),
 (0x36dc0,0x36e00,"A","[HLOS] Failure in SendPDRestartRequestMsg with qmi error: (0x%X)"),
 (0x36e08,0x36e15,"A","WLAN_PD_CRASH"),
 (0x36e18,0x36e4c,"U","pd_dump_wlan_process.*.elf"),
 (0x36e50,0x36eb0,"U",r"\DriverData\QUALCOMM\TFTP\rfs\msm\mpss\ramdumps" + "\\"),
 (0x36eb8,0x36eec,"U","pd_dump_wlan_process.count"),
 (0x36ef0,0x36efe,"A","Audio_PD_CRASH"),
 (0x36f00,0x36f24,"U","pd_dump*audio*.elf"),
 (0x36f28,0x36f88,"U",r"\DriverData\QUALCOMM\TFTP\rfs\msm\adsp\ramdumps" + "\\"),
 (0x36f90,0x36fc6,"U","pd_dump_audio_process.count"),
 (0x36fc8,0x36fd8,"A","Charger_PD_CRASH"),
 (0x36fe0,0x37008,"U","pd_dump*charger*.elf"),
 (0x37010,0x3704a,"U","pd_dump_charger_process.count"),
 (0x37050,0x3705f,"A","Sensor_PD_CRASH"),
 (0x3705e,0x37086,"U","Hpd_dump*sensor*.elf"),
]
T4_QUOTED_PIL = [  # qcpil Zw +-256, <=12 total
 (0x2667c,0x26694,"A","IoWMIRegistrationControl"),
 (0x266ac,0x266b6,"A","ZwQueryKey"),
 (0x266f0,0x266fe,"A","ZwEnumerateKey"),
 (0x26740,0x26747,"A","ZwClose"),
 (0x26756,0x2675f,"A","ZwOpenKey"),
 (0x26762,0x26776,"A","MmGetPhysicalAddress"),
 (0x268be,0x268c6,"A","_stricmp"),
 (0x268ca,0x268d9,"A","ZwQueryValueKey"),
 (0x268dc,0x268ee,"A","MmFreePagesFromMdl"),
 (0x26944,0x26950,"A","ntoskrnl.exe"),
]
RIL_RUN = (0xb70f8,0xb7172,"U",r"\Registry\Machine\System\ControlSet001\Services\RILAdaptation")

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def aruns(data):
    pat = rb"[" + bytes([0x20]) + rb"-" + bytes([0x7e]) + rb"]{4,}"
    return [(m.start(), m.end(), "A", m.group().decode()) for m in re.finditer(pat, data)]
def uruns(data):
    pat = rb"(?:[" + bytes([0x20]) + rb"-" + bytes([0x7e]) + rb"]" + bytes([0]) + rb"){4,}"
    return [(m.start(), m.end(), "U", m.group().decode("utf-16le")) for m in re.finditer(pat, data)]
def byte_hits(data, token):
    out = {}
    low = data.lower()
    for enc, pat in (("A", token.encode()), ("U", token.encode("utf-16le"))):
        hits = []; i = 0; needle = pat.lower()
        while True:
            j = low.find(needle, i)
            if j < 0: break
            hits.append(j); i = j + 1
        out[enc] = hits
    return out

def check_live():
    datas = {}; allruns = {}
    for name, (rel, size, want, na, nu) in SYS.items():
        p = ROOT / rel
        assert p.exists() and p.stat().st_size == size and sha(p) == want, f"{name} size/sha pin MATCH WIFILANE3"
        datas[name] = p.read_bytes()
        A = aruns(datas[name]); U = uruns(datas[name])
        assert (len(A), len(U)) == (na, nu), f"{name} run totals A{na}/U{nu}"
        allruns[name] = sorted(A + U)
    sub, pil, wlan = "qcsubsys7150.sys", "qcpil7150.sys", "qcwlan7150.sys"
    # INF pins + lines
    for rel, size, want in (SUBINF, WLANINF):
        ip = ROOT / rel
        assert ip.stat().st_size == size and sha(ip) == want, f"{rel} size/sha pin"
    sl = (ROOT / SUBINF[0]).read_bytes().decode("utf-16le").splitlines()
    assert sl[464].strip() == "[WLAN_Hashmapping]", "qcsubsys INF :465"
    assert sl[465].strip() == r"HKR, WlanPathMapping, Remote, %REG_SZ%, \rfs\msm\mpss\readonly\firmware\image\wlanmdsp.mbn", "qcsubsys INF :466"
    wl = (ROOT / WLANINF[0]).read_bytes().decode("utf-16le").splitlines()
    assert wl[96].strip() == r"HKR,, Local,, %13%\WLANMDSP.MBN", "qcwlan INF :97 Local"
    # census hit pins
    assert byte_hits(datas[sub], "ZwOpenKey") == {"A": [0xb6861, 0xb9460], "U": []}, "qcsubsys ZwOpenKey hits"
    assert byte_hits(datas[sub], "ZwQueryValueKey") == {"A": [0xb8bc4], "U": []}, "qcsubsys ZwQueryValueKey hits"
    assert byte_hits(datas[pil], "ZwOpenKey") == {"A": [0x26756], "U": []}, "qcpil ZwOpenKey hits"
    assert byte_hits(datas[pil], "ZwQueryValueKey") == {"A": [0x268ca], "U": []}, "qcpil ZwQueryValueKey hits"
    for tok in ("ZwOpenKey", "ZwQueryValueKey"):
        assert byte_hits(datas[wlan], tok) == {"A": [], "U": []}, f"qcwlan {tok} x0"
    assert byte_hits(datas[sub], "Parameters")["U"] == [0x36c50, 0xb74b0], "qcsubsys Parameters U x2"
    assert byte_hits(datas[pil], "Parameters") == {"A": [], "U": []}, "qcpil Parameters x0"
    assert byte_hits(datas[wlan], "Parameters")["U"] == [0x198c08], "qcwlan Parameters U x1"
    assert byte_hits(datas[sub], r"\Registry\Machine") == {"A": [], "U": [0xb68b0, 0xb70f8]}, "qcsubsys \\Registry\\Machine U x2"
    for fn in (pil, wlan):
        assert byte_hits(datas[fn], r"\Registry\Machine") == {"A": [], "U": []}, f"{fn} \\Registry\\Machine x0"
    assert byte_hits(datas[sub], r"\rfs\msm\mpss")["U"] == [0x36e82], "qcsubsys rfs-msm-mpss @0x36e82"
    for fn in SYS:
        assert byte_hits(datas[fn], r"\rfs\msm\mpss")["A"] == [] or fn == sub, f"{fn} rfs A pin"
        assert byte_hits(datas[fn], "wlanmdsp") == {"A": [], "U": []}, f"{fn} wlanmdsp x0"
        assert byte_hits(datas[fn], r"\readonly") == {"A": [], "U": []}, f"{fn} \\readonly x0"
        assert byte_hits(datas[fn], r"\firmware") == {"A": [], "U": []}, f"{fn} \\firmware x0"
    assert byte_hits(datas[pil], r"\rfs\msm\mpss") == {"A": [], "U": []}, "qcpil rfs-msm-mpss x0"
    assert byte_hits(datas[wlan], r"\rfs\msm\mpss") == {"A": [], "U": []}, "qcwlan rfs-msm-mpss x0"
    assert byte_hits(datas[sub], r"\image") == {"A": [], "U": []}, "qcsubsys \\image x0"
    assert byte_hits(datas[wlan], r"\image") == {"A": [], "U": []}, "qcwlan \\image x0"
    assert byte_hits(datas[pil], r"\image")["A"] == [0x1a710, 0x1afb0], "qcpil \\image source substrings"
    assert byte_hits(datas[sub], "WlanPathMapping") == {"A": [], "U": [0x36cd0]}, "qcsubsys WlanPathMapping U x1"
    for fn in (pil, wlan):
        assert byte_hits(datas[fn], "WlanPathMapping") == {"A": [], "U": []}, f"{fn} WlanPathMapping x0"
    assert RIL_RUN in allruns[sub], "RILAdaptation run exists (unquoted, outside Zw windows)"
    # whole-run mapping names
    for fn in SYS:
        wholes = {(s.lower(), k) for _, _, k, s in allruns[fn]}
        if fn == sub:
            assert ("wlanpathmapping", "U") in wholes and ("remote", "U") in wholes and ("local", "U") in wholes and ("parameters", "U") in wholes, "qcsubsys whole U names"
        elif fn == pil:
            assert all((t, k) not in wholes for t in ("wlanpathmapping", "remote", "local", "parameters") for k in ("A", "U")), "qcpil no whole mapping/Parameters names"
        else:
            assert all((t, k) not in wholes for t in ("wlanpathmapping", "remote", "local") for k in ("A", "U")), "qcwlan no whole mapping names"
    def win(name, c, half):
        return [r for r in allruns[name] if c - half <= r[0] <= c + half]
    def has(runs, needle):  # CI substring over run texts
        n = needle.lower()
        return [r for r in runs if n in r[3].lower()]
    # ---- Task 1: qcsubsys Zw +-512
    t1 = {c: win(sub, c, 512) for c in (0xb6861, 0xb9460, 0xb8bc4)}
    assert (len(t1[0xb6861]), len(t1[0xb9460]), len(t1[0xb8bc4])) == (11, 35, 49), "T1 window counts 11/35/49"
    assert len(sorted({r for v in t1.values() for r in v})) == 95, "T1 union x95"
    logw = t1[0xb6861]
    assert has(logw, r"\Registry") == [T1_QUOTED_SUB[2]], "T1 log window sole \\Registry run = LKMDTel"
    assert has(logw, "parameters") == [], "T1 log window no Parameters run"
    for c in (0xb9460, 0xb8bc4):
        assert has(t1[c], r"\Registry") == [], f"T1 import window @{hex(c)} zero \\Registry path runs"
        assert has(t1[c], "parameters") == [] and has(t1[c], "wlanpathmapping") == [], f"T1 import window @{hex(c)} zero Parameters/mapping runs"
    assert not any(c - 512 <= RIL_RUN[0] <= c + 512 for c in t1), "RILAdaptation @0xb70f8 outside all T1 windows"
    assert 0xb70f8 - 0xb6861 == 0x897, "RILAdaptation distance from ZwOpenKey log hit"
    for r in T1_QUOTED_SUB: assert r in allruns[sub], f"T1 quoted {hex(r[0])}"
    assert len(T1_QUOTED_SUB) == 12 and len(T1_QUOTED_SUB) <= 20, "T1 quoted <=20"
    dists = [abs(c - 0x36cd0) for c in (0xb6861, 0xb8bc4, 0xb9460)]
    assert dists == [0x7fb91, 0x81ef4, 0x82790], f"T1 Zw-to-WlanPathMapping distances {dists}"
    # ---- Task 2: Parameters U +-256
    t2 = {c: win(sub, c, 256) for c in (0x36c50, 0xb74b0)}
    assert (len(t2[0x36c50]), len(t2[0xb74b0])) == (14, 18), "T2 window counts 14/18"
    assert len(sorted({r for v in t2.values() for r in v})) == 32, "T2 union x32"
    assert has(t2[0xb74b0], "wlanpathmapping") == [] and has(t2[0xb74b0], "wlan") == [], "T2 second window no WLAN runs"
    assert {(r[3].lower(), r[2]) for r in t2[0xb74b0]}.isdisjoint({("local", "U"), ("remote", "U"), ("wlanpathmapping", "U")}), "T2 second window no Local/Remote/WlanPathMapping whole runs"
    assert {r[3] for r in t2[0x36c50]} >= {"Local", "WlanPathMapping", "Remote"}, "T2 first window mapping names present"
    for r in T2_QUOTED_SUB: assert r in allruns[sub], f"T2 quoted {hex(r[0])}"
    assert len(T2_QUOTED_SUB) == 15 and len(T2_QUOTED_SUB) <= 15, "T2 quoted <=15"
    # ---- Task 3: ramdumps +-512 @0x36e82, full list
    t3 = win(sub, 0x36e82, 512)
    assert len(t3) == 24, "T3 window count x24"
    assert T3_QUOTED_SUB == t3, "T3 quoted == full window list exact"
    assert len(T3_QUOTED_SUB) <= 25, "T3 quoted <=25"
    span = {r[0]: r for r in T3_QUOTED_SUB}
    mpss = span[0x36e50][3]; adsp = span[0x36f28][3]
    assert mpss.index(r"\rfs") == 25 and mpss.index(r"\msm") == 29 and mpss.index(r"\mpss") == 33, "mpss in-run chars 25/29/33"
    assert adsp.index(r"\rfs") == 25 and adsp.index(r"\msm") == 29 and adsp.index(r"\adsp") == 33, "adsp in-run chars 25/29/33"
    assert "ramdumps" in mpss.lower() and "readonly" not in mpss.lower(), "mpss ramdumps tail, no readonly"
    assert (0x36c50, 0x36c64, "U", "Parameters") in allruns[sub] and (0x36c50, 0x36c64, "U", "Parameters") not in t3, "T3 left edge exclusion Parameters @0x36c50"
    assert any(r[0] == 0x37088 for r in allruns[sub]) and not any(r[0] == 0x37088 for r in t3), "T3 right edge exclusion sensor count @0x37088"
    # ---- Task 4: qcpil Zw +-256
    t4 = {c: win(pil, c, 256) for c in (0x26756, 0x268ca)}
    assert (len(t4[0x26756]), len(t4[0x268ca])) == (22, 24), "T4 window counts 22/24"
    u4 = sorted({r for v in t4.values() for r in v})
    assert len(u4) == 41, "T4 union x41"
    for needle in (r"\registry", "parameters", "wlanpathmapping", "wlanmdsp", r"\rfs"):
        assert has(u4, needle) == [], f"T4 union window zero {needle!r} runs (generic-import-only)"
    for r in T4_QUOTED_PIL: assert r in allruns[pil], f"T4 quoted {hex(r[0])}"
    assert len(T4_QUOTED_PIL) == 10 and len(T4_QUOTED_PIL) <= 12, "T4 quoted <=12"
    print("live OK: 3 sys MATCH WIFILANE3; T1 LKMDTel-only-open (import windows pathless); T2 names @0x36c50 vs SCSS @0xb74b0; T3 ramdump table x24; T4 qcpil import-only; Remote INF-only")

TOKENS = ["WIFILANE4-ZW-WINDOWS-LKMDTEL-ONLY-REMOTE-INF-ONLY",
 "ec282849a4fced122f8ec006db1871e88d2ce9b9ac763602a65be2efcd358ceb",
 "5d760a69765b459e544e9744bfc1fb173ba9a72e3eb147b543636a6408b50826",
 "d0633f09a647274126d325a5b3d71d1ec248baa9f20fcf23c78f248a43cc3c16",
 "e1f7c4035c8b4cf99abf53dee4f94765f2d99b93be6053b4ef232863827c26ab",
 "2749edfca75f481fd2851aaf9249c0cf703fb02efe4d1fc2e16b0040fdc591fe",
 r"HKR, WlanPathMapping, Remote, %REG_SZ%, \rfs\msm\mpss\readonly\firmware\image\wlanmdsp.mbn",
 r"HKR,, Local,, %13%\WLANMDSP.MBN",
 r"\Registry\Machine\SYSTEM\CurrentControlSet\Control\LKMDTel",
 r"\Registry\Machine\System\ControlSet001\Services\RILAdaptation",
 r"\DriverData\QUALCOMM\TFTP\rfs\msm\mpss\ramdumps" + "\\",
 r"\DriverData\QUALCOMM\TFTP\rfs\msm\adsp\ramdumps" + "\\",
 "WlanPathMapping", "ZwOpenKey", "ZwQueryValueKey", "MaxReportSizeInMB",
 "0xb68b0", "0xb70f8", "0x36cd0", "0x36e82", "0x36c50", "0xb74b0", "0x26756", "0x268ca",
 "≤20", "≤15", "≤25", "≤12"]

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
            copy = TMP / "WIFILANE4-AUDIT-seed.md"
            copy.write_text(AUDIT.read_text(errors="replace").replace(
                "WIFILANE4-ZW-WINDOWS-LKMDTEL-ONLY-REMOTE-INF-ONLY", "WIFILANE4-ZZZZZZZ-ZW-WINDOWS-LKMDTEL-ONLY-REMOTE-INF-ONLY"))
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
