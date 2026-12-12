#!/usr/bin/env python3
"""WIFILANE3 harness: WlanPathMapping reader census (stdlib only)."""
import hashlib, pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "WIFILANE3-AUDIT.md"
TMP = ROOT / "tmp" / "phase-wifilane3"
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
REG_TOKENS = ["RtlQueryRegistryValues","RtlReadRegistryValues","ZwOpenKey",
              "ZwQueryValueKey","RegOpenKey","RegQueryValue","Parameters"]
# CI byte counts (A,U)
REG_COUNTS = {
 "qcsubsys7150.sys": [(0,0),(0,0),(2,0),(1,0),(0,0),(0,0),(1,2)],
 "qcpil7150.sys":    [(0,0),(0,0),(1,0),(1,0),(0,0),(0,0),(0,0)],
 "qcwlan7150.sys":   [(0,0),(0,0),(0,0),(0,0),(0,0),(0,0),(50,1)],
}
REG_HITS = {  # exact small lists (qcwlan Parameters A: count+pins below)
 ("qcsubsys7150.sys","ZwOpenKey"): ([0xb6861,0xb9460],[]),
 ("qcsubsys7150.sys","ZwQueryValueKey"): ([0xb8bc4],[]),
 ("qcsubsys7150.sys","Parameters"): ([0xb6e6a],[0x36c50,0xb74b0]),
 ("qcpil7150.sys","ZwOpenKey"): ([0x26756],[]),
 ("qcpil7150.sys","ZwQueryValueKey"): ([0x268ca],[]),
 ("qcwlan7150.sys","Parameters"): (None,[0x198c08]),
}
PATH_COUNTS = {  # token -> {file: (A,U)}
 "WlanPathMapping": {"qcsubsys7150.sys":(0,1),"qcpil7150.sys":(0,0),"qcwlan7150.sys":(0,0)},
 "wlan_pd": {"qcsubsys7150.sys":(2,0),"qcpil7150.sys":(0,0),"qcwlan7150.sys":(0,0)},
 r"\rfs\msm\mpss": {"qcsubsys7150.sys":(0,1),"qcpil7150.sys":(0,0),"qcwlan7150.sys":(0,0)},
 r"\rfs": {"qcsubsys7150.sys":(0,2),"qcpil7150.sys":(0,0),"qcwlan7150.sys":(0,0)},
 r"\msm": {"qcsubsys7150.sys":(0,2),"qcpil7150.sys":(0,0),"qcwlan7150.sys":(0,0)},
 r"\mpss": {"qcsubsys7150.sys":(0,1),"qcpil7150.sys":(0,0),"qcwlan7150.sys":(0,0)},
 "msm/modem/wlan_pd": {"qcsubsys7150.sys":(1,0),"qcpil7150.sys":(0,0),"qcwlan7150.sys":(0,0)},
 "wlanmdsp": {"qcsubsys7150.sys":(0,0),"qcpil7150.sys":(0,0),"qcwlan7150.sys":(0,0)},
 r"\readonly": {"qcsubsys7150.sys":(0,0),"qcpil7150.sys":(0,0),"qcwlan7150.sys":(0,0)},
 r"\firmware": {"qcsubsys7150.sys":(0,0),"qcpil7150.sys":(0,0),"qcwlan7150.sys":(0,0)},
 r"\image": {"qcsubsys7150.sys":(0,0),"qcpil7150.sys":(2,0),"qcwlan7150.sys":(0,0)},
}
REG_QUOTED_SUB = [
 (0x36c50,0x36c64,"U","Parameters"),
 (0x36cc0,0x36cca,"U","Local"),
 (0x36cd0,0x36cee,"U","WlanPathMapping"),
 (0xb6858,0xb6881,"A","LKMDTEL: ZwOpenKey failed with scode 0x%x"),
 (0xb68b0,0xb6924,"U",r"\Registry\Machine\SYSTEM\CurrentControlSet\Control\LKMDTel"),
 (0xb6e60,0xb6e74,"A","LoadDriverParameters"),
 (0xb6e78,0xb6eb6,"U",r"\SystemRoot\system32\qcadsp.mbn"),
 (0xb7468,0xb7482,"U","ScssImagePath"),
 (0xb74b0,0xb74c4,"U","Parameters"),
 (0xb8b90,0xb8bb0,"A","IoOpenDeviceInterfaceRegistryKey"),
 (0xb8bc4,0xb8bd3,"A","ZwQueryValueKey"),
 (0xb9460,0xb9469,"A","ZwOpenKey"),
]
REG_QUOTED_PIL = [
 (0x266f0,0x266fe,"A","ZwEnumerateKey"),
 (0x2674a,0x26753,"A","memmove_s"),
 (0x26756,0x2675f,"A","ZwOpenKey"),
 (0x26762,0x26776,"A","MmGetPhysicalAddress"),
 (0x268be,0x268c6,"A","_stricmp"),
 (0x268ca,0x268d9,"A","ZwQueryValueKey"),
 (0x268dc,0x268ee,"A","MmFreePagesFromMdl"),
]
REG_QUOTED_WLAN = [
 (0x198bb0,0x198bcb,"A","MpReadRegistryConfiguration"),
 (0x198bd0,0x198bff,"A","%s, Open registry failed, used default configs."),
 (0x198c08,0x198c1c,"U","Parameters"),
 (0x198c20,0x198c38,"U","AsfPrintCtrl"),
 (0x1f6528,0x1f654f,"A","%s: scn->FWFileName add default PATH %s"),
 (0x1f6558,0x1f6582,"A","%s: scn->FWFileName path+nameFromRegKey %s"),
 (0x1f6588,0x1f65b9,"A","%s: len=%d pMpRegParameters->BoardDataFilePath %s"),
 (0x1f65c0,0x1f65f1,"A","%s: len=%d pMpRegParameters->BoardDataFileName %s"),
 (0x1f65f8,0x1f6623,"A","%s: len=%d pMpRegParameters->MacLocation %s"),
]
PATH_QUOTED_SUB = [
 (0x36c50,0x36c64,"U","Parameters"),
 (0x36c68,0x36ca0,"U","WaitForVolStartupAppComplete"),
 (0x36ca8,0x36cbc,"U","FirmwareID"),
 (0x36cc0,0x36cca,"U","Local"),
 (0x36cd0,0x36cee,"U","WlanPathMapping"),
 (0x36cf0,0x36cfc,"U","Remote"),
 (0x36d18,0x36d32,"U","QMIDeviceName"),
 (0x36d40,0x36d56,"U","NumChildren"),
 (0x36d58,0x36d69,"A","msm/modem/wlan_pd"),
 (0x36d70,0x36dbe,"A","[HLOS] Failure in SendPDRestartRequestMsg with qmi error: QMI_ERR_DISABLED_V01"),
 (0x36dc0,0x36e00,"A","[HLOS] Failure in SendPDRestartRequestMsg with qmi error: (0x%X)"),
 (0x36e08,0x36e15,"A","WLAN_PD_CRASH"),
 (0x36e18,0x36e4c,"U","pd_dump_wlan_process.*.elf"),
 (0x36e50,0x36eb0,"U",r"\DriverData\QUALCOMM\TFTP\rfs\msm\mpss\ramdumps" + "\\"),
]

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
        assert p.exists() and p.stat().st_size == size and sha(p) == want, f"{name} size/sha pin"
        datas[name] = p.read_bytes()
        A = aruns(datas[name]); U = uruns(datas[name])
        assert (len(A), len(U)) == (na, nu), f"{name} run totals A{na}/U{nu}"
        allruns[name] = sorted(A + U)
    # INF pin + :466
    rel, size, want = SUBINF; ip = ROOT / rel
    assert ip.stat().st_size == size and sha(ip) == want, "qcsubsys INF size/sha pin"
    sl = ip.read_bytes().decode("utf-16le").splitlines()
    assert sl[464].strip() == "[WLAN_Hashmapping]", "INF :465 section"
    assert sl[465].strip() == r"HKR, WlanPathMapping, Remote, %REG_SZ%, \rfs\msm\mpss\readonly\firmware\image\wlanmdsp.mbn", "INF :466 Remote line"
    # registry census
    for name in SYS:
        for tok, (wa, wu) in zip(REG_TOKENS, REG_COUNTS[name]):
            h = byte_hits(datas[name], tok)
            assert (len(h["A"]), len(h["U"])) == (wa, wu), f"{name} {tok!r} CI A{len(h['A'])}/U{len(h['U'])} want {wa}/{wu}"
        for (fn, tok), (ha, hu) in REG_HITS.items():
            if fn != name: continue
            h = byte_hits(datas[name], tok)
            if ha is not None: assert h["A"] == ha, f"{name} {tok!r} A hits exact"
            assert h["U"] == hu, f"{name} {tok!r} U hits exact"
    hw = byte_hits(datas["qcwlan7150.sys"], "Parameters")["A"]
    assert len(hw) == 50 and all(x in hw for x in (0x1f6599, 0x1f65d1, 0x1f6609)), "qcwlan Parameters A x50 incl pMpRegParameters x3"
    assert byte_hits(datas["qcwlan7150.sys"], "pMpRegParameters")["A"] == [0x1f6593, 0x1f65cb, 0x1f6603], "pMpRegParameters x3"
    for name in SYS:
        assert byte_hits(datas[name], "RtlQueryRegistryValuesEx") == {"A": [], "U": []}, f"{name} RtlQueryRegistryValuesEx x0"
        assert byte_hits(datas[name], r"\Parameters") == {"A": [], "U": []}, f"{name} backslash-Parameters x0"
    assert byte_hits(datas["qcsubsys7150.sys"], "ZwEnumerateValueKey")["A"] == [0xb8bf8], "qcsubsys ZwEnumerateValueKey clarifier"
    # path census
    for tok, per in PATH_COUNTS.items():
        for name, (wa, wu) in per.items():
            h = byte_hits(datas[name], tok)
            assert (len(h["A"]), len(h["U"])) == (wa, wu), f"path {tok!r} {name} CI {wa}/{wu}"
    assert byte_hits(datas["qcsubsys7150.sys"], "wlan_pd")["A"] == [0x36d62, 0x36e08], "wlan_pd byte offsets"
    assert byte_hits(datas["qcsubsys7150.sys"], r"\rfs\msm\mpss")["U"] == [0x36e82], "rfs-msm-mpss byte offset"
    assert byte_hits(datas["qcpil7150.sys"], r"\image")["A"] == [0x1a710, 0x1afb0], "qcpil backslash-image source paths"
    # whole-run name pins
    for name in SYS:
        wholes = {(s.lower(), k) for _, _, k, s in allruns[name]}
        if name == "qcsubsys7150.sys":
            assert ("wlanpathmapping", "U") in wholes and ("remote", "U") in wholes and ("local", "U") in wholes, "qcsubsys whole U names"
        else:
            assert all((t, k) not in wholes for t in ("wlanpathmapping", "remote", "local") for k in ("A", "U")), f"{name} no whole mapping names"
    # registry windows: per-hit counts (start rule +-128) + quoted exact
    def win(name, c, half=128):
        return [r for r in allruns[name] if c - half <= r[0] <= c + half]
    sub = "qcsubsys7150.sys"
    for c, wn in [(0xb6861,5),(0xb9460,12),(0xb8bc4,11),(0xb6e6a,6),(0x36c50,6),(0xb74b0,9)]:
        assert len(win(sub, c)) == wn, f"qcsubsys reg window @{hex(c)} x{wn}"
    for r in REG_QUOTED_SUB: assert r in allruns[sub], f"qcsubsys reg quoted {hex(r[0])}"
    assert len(REG_QUOTED_SUB) == 12, "reg quoted qcsubsys <=12"
    pil = "qcpil7150.sys"
    for c in (0x26756, 0x268ca):
        assert len(win(pil, c)) == 12, f"qcpil reg window @{hex(c)} x12"
    for r in REG_QUOTED_PIL: assert r in allruns[pil], f"qcpil reg quoted {hex(r[0])}"
    assert len(REG_QUOTED_PIL) == 7, "reg quoted qcpil <=12"
    wlan = "qcwlan7150.sys"
    assert len(win(wlan, 0x198c08)) == 7, "qcwlan Parameters-U window x7"
    wunion = sorted({r for c in (0x1f6599, 0x1f65d1, 0x1f6609) for r in win(wlan, c)})
    assert len(wunion) == 9, "qcwlan pMpRegParameters window union x9"
    for r in REG_QUOTED_WLAN: assert r in allruns[wlan], f"qcwlan reg quoted {hex(r[0])}"
    assert len(REG_QUOTED_WLAN) == 9, "reg quoted qcwlan <=12"
    # path windows qcsubsys (+-160, run-start rule)
    wc = {c: win(sub, c, 160) for c in (0x36cd0, 0x36d58, 0x36e50)}
    assert (len(wc[0x36cd0]), len(wc[0x36d58]), len(wc[0x36e50])) == (12, 10, 6), "path window counts 12/10/6"
    assert len(sorted({r for v in wc.values() for r in v})) == 18, "path window union x18"
    for r in PATH_QUOTED_SUB: assert r in allruns[sub], f"path quoted {hex(r[0])}"
    assert len(PATH_QUOTED_SUB) == 14 and len(PATH_QUOTED_SUB) <= 15, "path quoted <=15/file"
    assert [(hex(r[0]), r[2]) for r in allruns[pil] if "wlanpathmapping" in r[3].lower() or "wlan_pd" in r[3].lower()] == [], "qcpil no path runs"
    assert [(hex(r[0]), r[2]) for r in allruns[wlan] if "wlanpathmapping" in r[3].lower() or "wlan_pd" in r[3].lower()] == [], "qcwlan no path runs"
    # assembly gaps (end -> next start)
    span = {r[0]: r for r in PATH_QUOTED_SUB}
    seq = [0x36c50, 0x36cc0, 0x36cd0, 0x36cf0, 0x36d58, 0x36e08, 0x36e50]
    gaps = [span[b][0] - span[a][1] for a, b in zip(seq, seq[1:])]
    assert gaps == [0x5c, 0x6, 0x2, 0x5c, 0x9f, 0x3b], f"assembly gaps {gaps}"
    ram = span[0x36e50][3]
    assert ram.index(r"\rfs") == 25 and ram.index(r"\msm") == 29 and ram.index(r"\mpss") == 33, "in-run fragment chars 25/29/33"
    assert ram.index("ramdumps") == 39 and "readonly" not in ram.lower(), "ramdumps tail, no readonly"
    print("live OK: 3 sys MATCH; reg tokens Zw-only in subsys/pil, x0 wlan; path fragments qcsubsys-only; :466 INF-only value")

TOKENS = ["WIFILANE3-NAMES-IN-SYS-VALUE-INF-ONLY",
 "ec282849a4fced122f8ec006db1871e88d2ce9b9ac763602a65be2efcd358ceb",
 "5d760a69765b459e544e9744bfc1fb173ba9a72e3eb147b543636a6408b50826",
 "d0633f09a647274126d325a5b3d71d1ec248baa9f20fcf23c78f248a43cc3c16",
 "e1f7c4035c8b4cf99abf53dee4f94765f2d99b93be6053b4ef232863827c26ab",
 r"HKR, WlanPathMapping, Remote, %REG_SZ%, \rfs\msm\mpss\readonly\firmware\image\wlanmdsp.mbn",
 "WlanPathMapping", "msm/modem/wlan_pd", r"\rfs\msm\mpss\ramdumps",
 "ZwOpenKey", "ZwQueryValueKey", "MpReadRegistryConfiguration",
 "0x36cd0", "0x36e82", "0xb9460", "0x198c08", "0x1f6599",
 "≤15/file", "≤12/file"]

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
            copy = TMP / "WIFILANE3-AUDIT-seed.md"
            copy.write_text(AUDIT.read_text(errors="replace").replace(
                "WIFILANE3-NAMES-IN-SYS-VALUE-INF-ONLY", "WIFILANE3-ZZZZZZZ-NAMES-IN-SYS-VALUE-INF-ONLY"))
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
