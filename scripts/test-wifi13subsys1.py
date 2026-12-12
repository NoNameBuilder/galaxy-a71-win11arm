#!/usr/bin/env python3
"""WIFI13SUBSYS1 harness: qcsubsys7150 caller census (stdlib only)."""
import hashlib, pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "WIFI13SUBSYS1-AUDIT.md"
TMP = ROOT / "tmp" / "phase-wifi13subsys1"
SYS = ("vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.sys", 784600,
       "ec282849a4fced122f8ec006db1871e88d2ce9b9ac763602a65be2efcd358ceb")
SUBINF = ("vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf", 41340,
          "e1f7c4035c8b4cf99abf53dee4f94765f2d99b93be6053b4ef232863827c26ab")
PILINF = ("vendor/drivers/Drivers/SOC/HexagonLoader/qcpil7150.inf", 12706,
          "e4bcfe880e71adaf6d1b76f69cf2a8eb26ef035ffc9ea6ee684d9fd5615ea8bc")
# (start, end_excl, kind, text)
WINA = [
 (0x36cf0,0x36cfc,"U","Remote"),
 (0x36d00,0x36d04,"A","NULL"),
 (0x36d08,0x36d10,"U","VLMT"),
 (0x36d18,0x36d32,"U","QMIDeviceName"),
 (0x36d40,0x36d56,"U","NumChildren"),
 (0x36d58,0x36d69,"A","msm/modem/wlan_pd"),
 (0x36d70,0x36dbe,"A","[HLOS] Failure in SendPDRestartRequestMsg with qmi error: QMI_ERR_DISABLED_V01"),
 (0x36dc0,0x36e00,"A","[HLOS] Failure in SendPDRestartRequestMsg with qmi error: (0x%X)"),
]
WINB = [
 (0x48170,0x4819a,"A","DEVICE_STATE_CLEANUP_SUPERVISION_TIMER_ERR"),
 (0x481a0,0x481c8,"A","DEVICE_STATE_CLEANUP_POST_INIT_TIMER_ERR"),
 (0x481d0,0x481e8,"A","DEVICE_STATE_WCNSS_VOTES"),
 (0x481f0,0x4820b,"A","DEVICE_STATE_WCNSS_VOTES_P0"),
 (0x48210,0x48233,"A","DEVICE_STATE_WAIT_FOR_SMP2P_PWR_RDY"),
 (0x48238,0x4825b,"A","DEVICE_STATE_WAIT_FOR_SMP2P_ERR_RDY"),
]
WINC = [
 (0x36e08,0x36e15,"A","WLAN_PD_CRASH"),
 (0x36e18,0x36e4c,"U","pd_dump_wlan_process.*.elf"),
 (0x36e50,0x36eb0,"U",r"\DriverData\QUALCOMM\TFTP\rfs\msm\mpss\ramdumps" + "\\"),
 (0x36eb8,0x36eec,"U","pd_dump_wlan_process.count"),
]
COUNTS = {  # token CI -> (A runs, U runs)
 "wcnss": (3,0), "modem": (10,3), "mpss": (3,1), "adsp": (9,7),
 "image": (17,4), "%s": (70,0), "share": (0,0), "subsystem": (12,8),
 "PIL": (1,1), "wlanmdsp": (0,0), "for image": (0,0),
 "wlan": (10,3), "wlan_pd": (2,0), ".mbn": (0,4),
}

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def aruns(data):
    pat = rb"[" + bytes([0x20]) + rb"-" + bytes([0x7e]) + rb"]{4,}"
    return [(m.start(), m.end(), "A", m.group().decode()) for m in re.finditer(pat, data)]
def uruns(data):
    pat = rb"(?:[" + bytes([0x20]) + rb"-" + bytes([0x7e]) + rb"]" + bytes([0]) + rb"){4,}"
    return [(m.start(), m.end(), "U", m.group().decode("utf-16le")) for m in re.finditer(pat, data)]
def pin(spec, label):
    rel, size, want = spec
    p = ROOT / rel
    assert p.exists() and p.stat().st_size == size and sha(p) == want, f"{label} size/sha pin"
    return p

def check_live():
    sysp = pin(SYS, "qcsubsys7150.sys")
    subp = pin(SUBINF, "qcsubsys7150.inf")
    pilp = pin(PILINF, "qcpil7150.inf")
    data = sysp.read_bytes(); A = aruns(data); U = uruns(data); ALL = sorted(A + U)
    assert len(A) == 4317 and len(U) == 201, "string counts 4317 A / 201 U"
    for tok, (wa, wu) in COUNTS.items():
        ga = sum(1 for *_, s in A if tok.lower() in s.lower())
        gu = sum(1 for *_, s in U if tok.lower() in s.lower())
        assert (ga, gu) == (wa, wu), f"token {tok!r} counts A{ga}/U{gu} want A{wa}/U{wu}"
    assert sum(1 for *_, s in A if "%s" in s) == 65, "exact %s runs x65 (CI x70 incl %S)"
    assert data.count(b"%s") == 114 and data.count(b"%S") == 6, "exact %s bytes 114, %S bytes 6"
    def first(runs, tok):
        return next(o for o, _, _, s in runs if tok.lower() in s.lower())
    assert first(A, "modem") == 0x36d58, "first modem A @0x36d58"
    assert first(A, "wcnss") == 0x481d0, "first wcnss A @0x481d0"
    assert first(A, "mpss") == 0x47388 and first(U, "mpss") == 0x36e50, "first mpss A 0x47388 / U 0x36e50"
    assert first(U, "wlan") == 0x36cd0, "first wlan U @0x36cd0 (WlanPathMapping)"
    # windows: runs whose start in [center-128, center+128], A+U combined
    def win(center):
        return [r for r in ALL if center - 128 <= r[0] <= center + 128]
    assert win(0x36d58) == WINA and len(WINA) == 8, "Win A modem @0x36d58 = 8 runs exact"
    assert win(0x481d0) == WINB and len(WINB) == 6, "Win B wcnss @0x481d0 = 6 runs exact"
    assert win(0x36e50) == WINC and len(WINC) == 4, "Win C mpss U @0x36e50 = 4 runs exact"
    assert len(WINA) + len(WINB) + len(WINC) == 18, "windows total 18 runs (<=25)"
    edge = [r for r in ALL if r[0] == 0x36cd0]
    assert edge == [(0x36cd0, 0x36cee, "U", "WlanPathMapping")], "Win A edge run @0x36cd0"
    assert edge[0][0] == 0x36d58 - 128 - 8, "edge run starts 8B before Win A start (start rule)"
    # no share/for-image/wlanmdsp window exists; bare names x0; exact PIL hits
    assert data.lower().count(b"share") == 0 and data.lower().count(b"for image") == 0, "share/for-image bytes x0"
    assert data.lower().count(b"wlanmdsp") == 0, "wlanmdsp bytes x0"
    for name in ("WCNSS", "MODEM", "MPSS"):
        assert all(s != name for *_, s in A + U), f"bare {name} run x0"
    assert [(hex(o), s) for o, _, _, s in A if "PIL" in s.upper()] == \
        [("0x47580", "DEVICE_STATE_CHECK_PIL_INTERFACE")], "sole PIL A hit @0x47580"
    assert [(hex(o), s) for o, _, _, s in U if "PIL" in s.upper()] == \
        [("0xb7538", r"\Device\PIL")], "sole PIL U hit @0xb7538"
    # INF cross-check
    sl = subp.read_bytes().decode("utf-16le").splitlines()
    pl = pilp.read_bytes().decode("utf-16le").splitlines()
    st = subp.read_bytes().decode("utf-16le"); pt = pilp.read_bytes().decode("utf-16le")
    assert st.count("AddService") == 9 and pt.count("AddService") == 1, "AddService x9 subsys / x1 pil"
    assert st.count("Dependencies") == 0 and pt.count("Dependencies") == 0, "Dependencies x0 both INFs"
    assert st.count("qcPILC") == 0, "qcPILC x0 in qcsubsys INF (no INF bind to qcpil svc)"
    assert sl[116].strip() == "AddService = qcsubsys, %SPSVCINST_ASSOCSERVICE%, SUBSYS_TI_Service_Inst", "subsys INF :117 TI AddService"
    assert sl[119].strip() == "AddService = qcsubsys, %SPSVCINST_ASSOCSERVICE%, SUBSYS_Service_Inst", "subsys INF :120 AddService"
    assert sl[439].strip() == r"ServiceBinary = %13%\qcsubsysti7150.sys", "subsys INF :440 ServiceBinary TI"
    assert sl[446].strip() == r"ServiceBinary = %13%\qcsubsys7150.sys", "subsys INF :447 ServiceBinary"
    assert "StartType" in sl[437] and sl[437].strip().startswith("StartType"), "subsys INF :438 StartType"
    assert sl[465].strip() == r"HKR, WlanPathMapping, Remote, %REG_SZ%, \rfs\msm\mpss\readonly\firmware\image\wlanmdsp.mbn", "subsys INF :466 Remote line"
    assert pl[118].strip() == "AddService = qcPILC, %SPSVCINST_ASSOCSERVICE%, PIL_Service_Inst", "pil INF :119 AddService"
    assert pl[124].strip().startswith("StartType") and pl[126].strip().startswith("LoadOrderGroup = Base"), "pil INF :125 StartType / :127 LoadOrderGroup"
    assert pl[127].strip().startswith("Tag") and "1" in pl[127], "pil INF :128 Tag=1"
    assert pl[128].strip() == r"ServiceBinary  = %13%\qcpil7150.sys", "pil INF :129 ServiceBinary"
    print("live OK: sys MATCH 784600 ec282849...; counts (wcnss3/0 modem10/3 mpss3/1 share0/0 PIL1/1); windows 18 runs; INF no-bind (Dependencies x0)")

TOKENS = ["WIFI13SUBSYS-CALLER-EVIDENCED",
 "ec282849a4fced122f8ec006db1871e88d2ce9b9ac763602a65be2efcd358ceb",
 "e1f7c4035c8b4cf99abf53dee4f94765f2d99b93be6053b4ef232863827c26ab",
 "e4bcfe880e71adaf6d1b76f69cf2a8eb26ef035ffc9ea6ee684d9fd5615ea8bc",
 "vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.sys",
 "vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf",
 "vendor/drivers/Drivers/SOC/HexagonLoader/qcpil7150.inf",
 "msm/modem/wlan_pd", "WlanPathMapping", "DEVICE_STATE_WCNSS_VOTES",
 "DEVICE_STATE_CHECK_PIL_INTERFACE", r"\Device\PIL",
 r"ServiceBinary = %13%\qcsubsys7150.sys",
 r"HKR, WlanPathMapping, Remote, %REG_SZ%, \rfs\msm\mpss\readonly\firmware\image\wlanmdsp.mbn",
 "0x36d58", "0x481d0", "0x36e50"]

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
            copy = TMP / "WIFI13SUBSYS1-AUDIT-seed.md"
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
