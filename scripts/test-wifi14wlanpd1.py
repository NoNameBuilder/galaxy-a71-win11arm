#!/usr/bin/env python3
"""WIFI14WLANPD1 harness: qcsubsys7150 wlan_pd deep window (stdlib only)."""
import hashlib, pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "WIFI14WLANPD1-AUDIT.md"
TMP = ROOT / "tmp" / "phase-wifi14wlanpd1"
SYS = ("vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.sys", 784600,
       "ec282849a4fced122f8ec006db1871e88d2ce9b9ac763602a65be2efcd358ceb")
INF = ("vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf", 41340,
       "e1f7c4035c8b4cf99abf53dee4f94765f2d99b93be6053b4ef232863827c26ab")
WA, WB = 0x36bd0, 0x37158  # 0x36cd0-256 .. 0x36d58+1024
# (start, end_excl, kind, text, primary_class) — file order
WIN = [
 (0x36c10,0x36c4c,"U",r"C:\Windows\System32\qcdsp2.MBN","path"),
 (0x36c50,0x36c64,"U","Parameters","other"),
 (0x36c68,0x36ca0,"U","WaitForVolStartupAppComplete","other"),
 (0x36ca8,0x36cbc,"U","FirmwareID","other"),
 (0x36cc0,0x36cca,"U","Local","other"),
 (0x36cd0,0x36cee,"U","WlanPathMapping","wlan-reg"),
 (0x36cf0,0x36cfc,"U","Remote","other"),
 (0x36d00,0x36d04,"A","NULL","other"),
 (0x36d08,0x36d10,"U","VLMT","other"),
 (0x36d18,0x36d32,"U","QMIDeviceName","other"),
 (0x36d40,0x36d56,"U","NumChildren","other"),
 (0x36d58,0x36d69,"A","msm/modem/wlan_pd","path"),
 (0x36d70,0x36dbe,"A","[HLOS] Failure in SendPDRestartRequestMsg with qmi error: QMI_ERR_DISABLED_V01","other"),
 (0x36dc0,0x36e00,"A","[HLOS] Failure in SendPDRestartRequestMsg with qmi error: (0x%X)","format"),
 (0x36e08,0x36e15,"A","WLAN_PD_CRASH","PD"),
 (0x36e18,0x36e4c,"U","pd_dump_wlan_process.*.elf","PD"),
 (0x36e50,0x36eb0,"U",r"\DriverData\QUALCOMM\TFTP\rfs\msm\mpss\ramdumps" + "\\","path"),
 (0x36eb8,0x36eec,"U","pd_dump_wlan_process.count","PD"),
 (0x36ef0,0x36efe,"A","Audio_PD_CRASH","PD"),
 (0x36f00,0x36f24,"U","pd_dump*audio*.elf","PD"),
 (0x36f28,0x36f88,"U",r"\DriverData\QUALCOMM\TFTP\rfs\msm\adsp\ramdumps" + "\\","path"),
 (0x36f90,0x36fc6,"U","pd_dump_audio_process.count","PD"),
 (0x36fc8,0x36fd8,"A","Charger_PD_CRASH","PD"),
 (0x36fe0,0x37008,"U","pd_dump*charger*.elf","PD"),
 (0x37010,0x3704a,"U","pd_dump_charger_process.count","PD"),
 (0x37050,0x3705f,"A","Sensor_PD_CRASH","PD"),
 (0x3705e,0x37086,"U","Hpd_dump*sensor*.elf","PD"),
 (0x37088,0x370c0,"U","pd_dump_sensor_process.count","PD"),
 (0x370c8,0x370d0,"U","QCPD","PD"),
 (0x370d8,0x370e0,"U","8998","other"),
 (0x370e8,0x3713c,"U","pd_dump_M8998AAAAAAAAQ1234_AUDIO.pbn.count","PD"),
 (0x37140,0x37158,"U",r"\DosDevices" + "\\","path"),
]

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
    infp = pin(INF, "qcsubsys7150.inf")
    data = sysp.read_bytes(); A = aruns(data); U = uruns(data); ALL = sorted(A + U)
    # relocation (actuals)
    assert data.count(b"msm/modem/wlan_pd") == 1 and data.find(b"msm/modem/wlan_pd") == 0x36d58, "msm/modem/wlan_pd x1 @0x36d58"
    assert data.count("WlanPathMapping".encode("utf-16le")) == 1 and data.find("WlanPathMapping".encode("utf-16le")) == 0x36cd0, "WlanPathMapping U x1 @0x36cd0"
    assert data.count(b"WlanPathMapping") == 0, "WlanPathMapping ASCII x0"
    assert sum(1 for *_, s in ALL if "wlan_pd" in s.lower()) == 2, "wlan_pd CI runs x2 binary-wide"
    assert sum(1 for *_, s in ALL if "wlanmdsp" in s.lower()) == 0, "wlanmdsp runs x0"
    assert WA == 0x36cd0 - 256 and WB == 0x36d58 + 1024, "window = request range, no adjustment"
    win = [r for r in ALL if WA <= r[0] <= WB]
    want = [(s, e, k, t) for s, e, k, t, _ in WIN]
    assert win == want and len(WIN) == 32, "deep window 32 runs exact [0x36bd0,0x37158]"
    from collections import Counter
    assert Counter(c for *_, c in WIN) == Counter({"path":5, "PD":14, "wlan-reg":1, "format":1, "other":11}), "class counts 5/14/1/1/11"
    # edges
    assert [r for r in ALL if r[0] == 0x36bc8] == [(0x36bc8,0x36c08,"U",r"C:\Windows\System32\qcdsp1v2.MBN")], "pre-window edge overlap @0x36bc8"
    assert 0x36bc8 < WA < 0x36c08, "edge run overlaps window start (excluded by start rule)"
    nxt = next(r for r in ALL if r[0] > WB)
    assert nxt[0] == 0x37160 and "%s" in nxt[3], "next run @0x37160 past end, %s-bearing"
    # §3: slash fragments, formats, extensions (derived from live window runs)
    slash = [(hex(s), k, t) for s, e, k, t in win if "/" in t or "\\" in t]
    assert slash == [("0x36c10","U",r"C:\Windows\System32\qcdsp2.MBN"),
                     ("0x36d58","A","msm/modem/wlan_pd"),
                     ("0x36e50","U",r"\DriverData\QUALCOMM\TFTP\rfs\msm\mpss\ramdumps" + "\\"),
                     ("0x36f28","U",r"\DriverData\QUALCOMM\TFTP\rfs\msm\adsp\ramdumps" + "\\"),
                     ("0x37140","U",r"\DosDevices" + "\\")], "slash fragments x5 exact"
    assert sum(1 for *_, t in win if "%s" in t) == 0 and sum(1 for *_, t in win if "%d" in t) == 0, "%s/%d x0 in window"
    assert [(hex(s), t) for s, e, k, t in win if "%X" in t] == [("0x36dc0","[HLOS] Failure in SendPDRestartRequestMsg with qmi error: (0x%X)")], "sole %X @0x36dc0"
    for ext, n in [(".mbn",1), (".elf",4), (".img",0), (".so",0)]:
        assert sum(t.lower().count(ext) for *_, t in win) == n, f"ext {ext} x{n} in window (run-text CI)"
    # fragment has no filename/ext/format stitch of its own
    frag = next(t for s, e, k, t in win if s == 0x36d58)
    assert frag == "msm/modem/wlan_pd" and "%" not in frag and "." not in frag, "fragment bare: no %, no ext"
    # INF :466 Remote value (outside sys) supplies full path
    sl = infp.read_bytes().decode("utf-16le").splitlines()
    assert sl[465].strip() == r"HKR, WlanPathMapping, Remote, %REG_SZ%, \rfs\msm\mpss\readonly\firmware\image\wlanmdsp.mbn", "INF :466 Remote line"
    print("live OK: sys MATCH 784600 ec282849...; wlan_pd x1 @0x36d58, WlanPathMapping U x1 @0x36cd0; window 32 runs; slash x5; %s/%d x0; ext .mbn1/.elf4/.img0/.so0")

TOKENS = ["WIFI14WLANPD-PATHFRAGMENTS-NAMED",
 "ec282849a4fced122f8ec006db1871e88d2ce9b9ac763602a65be2efcd358ceb",
 "vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.sys",
 "msm/modem/wlan_pd", "WlanPathMapping", "0x36d58", "0x36cd0",
 r"C:\Windows\System32\qcdsp2.MBN",
 r"\DriverData\QUALCOMM\TFTP\rfs\msm\mpss\ramdumps" + "\\",
 r"\DosDevices" + "\\",
 r"HKR, WlanPathMapping, Remote, %REG_SZ%, \rfs\msm\mpss\readonly\firmware\image\wlanmdsp.mbn",
 "[0x36bd0, 0x37158]"]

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
            copy = TMP / "WIFI14WLANPD1-AUDIT-seed.md"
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
