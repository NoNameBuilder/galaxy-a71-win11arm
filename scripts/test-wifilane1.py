#!/usr/bin/env python3
"""WIFILANE1 harness: wifi firmware demand-vs-supply reconciliation (stdlib only)."""
import hashlib, os, pathlib, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "WIFILANE1-AUDIT.md"
TMP = ROOT / "tmp" / "phase-wifilane"
WLAN = "vendor/drivers/Drivers/WLAN"
QM = "vendor/drivers/Drivers/Subsystems/CombinedSubsystem"
SYS_REL = f"{WLAN}/qcwlan7150.sys"
SYS_SHA = "d0633f09a647274126d325a5b3d71d1ec248baa9f20fcf23c78f248a43cc3c16"
INF_PINS = [
    (f"{WLAN}/qcwlan7150.inf", 28484, "2749edfca75f481fd2851aaf9249c0cf703fb02efe4d1fc2e16b0040fdc591fe"),
    (f"{QM}/qcsubsys7150.inf", 41340, "e1f7c4035c8b4cf99abf53dee4f94765f2d99b93be6053b4ef232863827c26ab"),
]
FOUND = [
    ("wlanmdsp.mbn", f"{WLAN}/WLANMDSP.MBN", 3983056, "74a3040c1399b99abeed4b60e87af72682c3395f29fb1c2155e930d655bfcd8e"),
    ("bdwlan.bin", f"{WLAN}/bdwlan.bin", 26328, "902d380c3a59f5af480d5e4f748a5b577dadcb99b602d27a54ddc88724fe8fd9"),
    ("Data.msc", f"{WLAN}/Data.msc", 648168, "cb869f99c7fac713d4b271c4ca656f32338347e18c2668714523bf8a97578e5b"),
]
BIN12 = ["bdwlctl.bin", "codeswap.bin", "otp.bin", "otp_AR9888v1.bin", "otp_AR9888v2.bin",
         "otp_AR6320.bin", "utf_4100016c.bin", "utf.bin", "qca61x4.bin",
         "fakeBoardData_AR6320.bin", "qwlan30.bin", "bdwlan30.bin"]
BIN_EXP = [  # (name, name_start, dot, full_run_or_None)
    ("bdwlctl.bin", 0x1df8b8, 0x1df8bf, None),
    ("codeswap.bin", 0x1f74d0, 0x1f74d8, None),
    ("otp.bin", 0x1f7630, 0x1f7633, None),
    ("otp_AR9888v1.bin", 0x1f7638, 0x1f7644, None),
    ("otp_AR9888v2.bin", 0x1f7650, 0x1f765c, None),
    ("otp_AR6320.bin", 0x1f7668, 0x1f7672, None),
    ("utf_4100016c.bin", 0x1f7710, 0x1f771c, None),
    ("utf.bin", 0x1f7728, 0x1f772b, None),
    ("qca61x4.bin", 0x1f788d, 0x1f7894, r"\SystemRoot\System32\drivers\qca61x4.bin"),
    ("fakeBoardData_AR6320.bin", 0x1f78bd, 0x1f78d1, r"\SystemRoot\System32\drivers\fakeBoardData_AR6320.bin"),
    ("qwlan30.bin", 0x1f78f5, 0x1f78fc, r"\SystemRoot\System32\DRIVERS\qwlan30.bin"),
    ("bdwlan30.bin", 0x1f7925, 0x1f792d, r"\SystemRoot\System32\DRIVERS\bdwlan30.bin"),
]
TOKS = {  # token: (ascii_offsets, utf16_offsets)
    "FWFileName": ([0x1f6531, 0x1f6561], [0x1df870]),
    "DBFileName": ([0x1f66e1, 0x1f6711], [0x1df948]),
    "BoardDataFileName": ([0x1f65dd, 0x1f7838], [0x1df8c8]),
    "BoardDataFilePath": ([0x1f65a5], [0x1df8f0]),
    "BoardDataCtlFileName": ([], [0x1df888]),
    "MacLocation": ([0x1f6615, 0x1f6664, 0x1f668c], [0x1df930]),
    "wlanmdsp": ([], []),
}
INF4 = [f"{WLAN}/qcwlan7150.inf", f"{QM}/qcsubsys7150.inf",
        "vendor/drivers/Extensions/HexagonLoader/qcpilEXT7150.inf",
        "vendor/drivers/Drivers/SOC/HexagonLoader/qcpil7150.inf"]
DIRS4 = [WLAN, QM, "vendor/drivers/Extensions/HexagonLoader",
         "vendor/drivers/Drivers/SOC/HexagonLoader"]
REMOTE = r"HKR, WlanPathMapping, Remote, %REG_SZ%, \rfs\msm\mpss\readonly\firmware\image\wlanmdsp.mbn"
FNAME_CHARS = set(b"abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_.-%")

def sha(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()

def find_ci(data, needle):
    d, n, out, i = data.lower(), needle.lower(), [], 0
    while True:
        j = d.find(n, i)
        if j < 0: return out
        out.append(j); i = j + 1

def name_ascii(data, dot, ext):
    s = dot
    while s > 0 and data[s-1] in FNAME_CHARS and dot - s < 64: s -= 1
    return data[s:dot+len(ext)].decode("ascii", "replace"), s

def name_utf16(data, dot, ext):
    s = dot
    while s >= 2 and dot - s < 128:
        c = data[s-2:s]
        if c[1] == 0 and 32 <= c[0] <= 126 and c[0] in FNAME_CHARS: s -= 2
        else: break
    return data[s:dot+2*len(ext)].decode("utf-16le", "replace"), s

def full_ascii(data, start):
    s = start
    while s > 0 and 32 <= data[s-1] <= 126: s -= 1
    e = start
    while e < len(data) and 32 <= data[e] <= 126: e += 1
    return data[s:e].decode("ascii", "replace")

def check_driver():
    p = ROOT / SYS_REL; data = p.read_bytes()
    assert len(data) == 2604808 and sha(p) == SYS_SHA, "sys pin MATCH"
    # .bin ASCII exact extraction
    dots = find_ci(data, b".bin")
    assert dots == [e[2] for e in BIN_EXP], ".bin ASCII dots"
    for (name, start, dot, full), d in zip(BIN_EXP, dots):
        got, gs = name_ascii(data, d, ".bin")
        assert (got, gs) == (name, start), f".bin name {name}"
        if full: assert full_ascii(data, start) == full, f"full run {name}"
    # .bin UTF-16LE format pattern
    dots = find_ci(data, ".bin".encode("utf-16le"))
    assert dots == [0x1cdc9e], ".bin UTF16 dots"
    got, gs = name_utf16(data, dots[0], ".bin")
    assert (got, gs) == ("%swlfw_cal_%02d.bin", 0x1cdc80), "wlfw format name"
    # .mbn x0 both; .dat false positives are .data runs; .msc census
    assert find_ci(data, b".mbn") == [] and find_ci(data, ".mbn".encode("utf-16le")) == [], ".mbn x0"
    dots = find_ci(data, b".dat")
    assert dots == [0x250, 0x224c7c] and find_ci(data, ".dat".encode("utf-16le")) == [], ".dat dots"
    assert full_ascii(data, 0x250) == "H.data" and full_ascii(data, 0x224c7c) == ".data", ".dat=.data runs"
    dots = find_ci(data, b".msc")
    assert dots == [0x1df964, 0x206418], ".msc ASCII dots"
    assert [name_ascii(data, d, ".msc") for d in dots] == [("data.msc", 0x1df960), ("Data.msc", 0x206414)], ".msc names"
    dots = find_ci(data, ".msc".encode("utf-16le"))
    assert dots == [0x206084] and name_utf16(data, dots[0], ".msc") == ("%sData.msc", 0x206078), "%sData.msc"
    # hardcoded paths + patterns + bare prefix
    for run, off in [(r"\SystemRoot\System32\drivers\qca61x4.bin", 0x1f7870),
                     (r"\SystemRoot\System32\drivers\fakeBoardData_AR6320.bin", 0x1f78a0),
                     (r"\SystemRoot\System32\DRIVERS\qwlan30.bin", 0x1f78d8),
                     (r"\SystemRoot\System32\DRIVERS\bdwlan30.bin", 0x1f7908)]:
        b = run.encode()
        assert data.count(b) == 1 and data.find(b) == off, f"hardcoded {run}"
    for pat, off in [("%sbdwlanu.b%s", 0x1cdf18), ("%sbdwlan.b%s", 0x1cdf38),
                     ("%sData.msc", 0x206078), ("%swlfw_cal_%02d.bin", 0x1cdc80)]:
        b = pat.encode("utf-16le")
        assert find_ci(data, b) == [off], f"pattern {pat}"
    e = data.find(b"\x00", 0x1f6508)
    assert data[0x1f6508:e].decode() == r"\SystemRoot\System32\drivers\\".rstrip("\\") + "\\", "bare prefix @0x1f6508"
    # config token census exact
    for tok, (ea, eu) in TOKS.items():
        assert find_ci(data, tok.encode()) == ea, f"{tok} ASCII"
        assert find_ci(data, tok.encode("utf-16le")) == eu, f"{tok} UTF16"
    for run in [b"%s: scn->FWFileName add default PATH %s", b"%s: scn->FWFileName path+nameFromRegKey %s",
                b"%s: scn->DBFileName add default PATH %s", b"%s: scn->DBFileName path+nameFromRegKey %s",
                b"BoarddataFileName registry exist failed,  get from DPP"]:
        assert data.count(run) == 1, f"log run {run[:30]}"
    print("driver OK: sys MATCH; .bin 12+1 exact; .mbn x0; .dat=.data x2; .msc 2+1; "
          "hardcoded x4; patterns x4; bare prefix @0x1f6508; FW/DB/BoardData census exact")

def inf_lines(rel): return (ROOT / rel).read_bytes().decode("utf-16").splitlines()

def check_inf():
    for rel, size, want in INF_PINS:
        p = ROOT / rel
        assert p.stat().st_size == size and sha(p) == want, f"INF pin {rel}"
    q = inf_lines(INF_PINS[0][0])
    assert len(q) == 344, "qcwlan lines"
    assert q[46] == "CopyFiles          = QcWlan.CopyFiles, bdwlanFiles,   WlanFWFiles" == q[71], ":47/:72"
    assert q[96] == r"HKR,, Local,, %13%\WLANMDSP.MBN", ":97 Local"
    assert q[120] == "wlanmdsp.mbn = 1," and q[123] == "data.msc   = 1," and q[124] == "bdwlan.bin = 1,", ":121/:124/:125"
    assert q[135] == "QcWlan.CopyFiles = 13" and q[136] == "bdwlanFiles      = 13" \
        and q[137] == "WlanFWFiles      = 13", ":136-138 DIRID13"
    assert q[140] == "qcwlan7150.sys,,, 2" and q[144] == "wlanmdsp.mbn" \
        and q[149] == "data.msc" and q[150] == "bdwlan.bin", ":141/:145/:150/:151"
    assert q[56] == q[77] == "AddService = qcwlan, 2, QcWlan.Service, QcWlan.EventLog", ":57/:78"
    assert q[164] == r"ServiceBinary  = %13%\qcwlan7150.sys", ":165"
    fw = [i+1 for i, l in enumerate(q) if any(x in l.lower() for x in (".bin", ".mbn", ".dat", ".msc"))]
    assert fw == [97, 121, 124, 125, 145, 150, 151], "qcwlan fw-class lines complete"
    s = inf_lines(INF_PINS[1][0])
    assert len(s) == 509, "qcsubsys lines"
    assert s[22] == "Drivers_Dir = 13", ":23"
    assert s[28] == "qcsubsys7150.sys   = 1" and s[29] == "qcsubsysti7150.sys = 1", ":29-30"
    assert [i+1 for i, l in enumerate(s) if l == "CopyFiles   = Drivers_Dir"] == [84, 92, 100, 108, 129, 137, 145], "CopyFiles x7"
    assert s[183] == "qcsubsys7150.sys" and s[184] == "qcsubsysti7150.sys", ":184-185"
    assert s[133] == "AddReg = SUBSYSACL, AMSS_Children_MSM, WLAN_Hashmapping, AMSS_PDInfo", ":134"
    assert s[189] == r'HKR, PDInfo\0, "PDName", %REG_SZ%,    %WLAN_PD_NAME%', ":190"
    assert s[439] == r"ServiceBinary = %13%\qcsubsysti7150.sys" and s[446] == r"ServiceBinary = %13%\qcsubsys7150.sys", ":440/:447"
    assert s[460] == "KmdfService = qcsubsys, SUBSYS_wdfsect", ":461"
    assert s[464] == "[WLAN_Hashmapping]" and s[465] == REMOTE, ":465-466"
    assert s[505] == 'GUID_WLAN_PD  = "{AAC57310-BE12-4727-8523-76C215D1EC39}"' \
        and s[506] == 'WLAN_PD_NAME  = "msm/modem/wlan_pd"', ":506-507"
    assert sum(1 for l in s if l.startswith("AddService = qcsubsys")) == 9, "qcsubsys AddService x9"
    assert [i+1 for i, l in enumerate(s) if any(x in l.lower() for x in (".bin", ".mbn", ".dat", ".msc"))] == [466], "qcsubsys fw lines=[466]"
    pil = inf_lines(INF4[3])
    assert pil[29] == "qcpil7150.sys   = 1" and pil[118] == "AddService = qcPILC, %SPSVCINST_ASSOCSERVICE%, PIL_Service_Inst" \
        and pil[128] == r"ServiceBinary  = %13%\qcpil7150.sys", "qcpil context :30/:119/:129"
    # 12 literal names + wlfw stem x0 in all 4 scope INFs (WLANBININF1 basis)
    for rel in INF4:
        t = (ROOT / rel).read_bytes().decode("utf-16").lower()
        for n in BIN12 + ["wlfw_cal"]:
            assert t.count(n.lower()) == 0, f"{rel} x0 {n}"
    print("INF OK: pins MATCH; qcwlan fw lines [97,121,124,125,145,150,151]; DIRID13 x3+x1; "
          "qcsubsys fw=[466] Remote; AddService qcsubsys x9/qcwlan x2; 12 names x0 in 4 INFs")

def check_disk():
    files = []
    counts = []
    for d in DIRS4:
        fs = sorted(p.relative_to(ROOT).as_posix() for p in (ROOT / d).rglob("*") if p.is_file())
        counts.append(len(fs)); files += fs
    assert counts == [6, 4, 2, 4] and len(files) == 16, f"4-dir counts {counts}"
    by_name = {}
    for rel in files: by_name.setdefault(pathlib.PurePosixPath(rel).name.lower(), []).append(rel)
    for n in BIN12 + ["%swlfw_cal_%02d.bin"]:
        assert by_name.get(n.lower(), []) == [], f"missing x0 in 16: {n}"
    for name, rel, size, want in FOUND:
        p = ROOT / rel
        assert by_name.get(name.lower()) == [rel] and p.stat().st_size == size and sha(p) == want, f"found {name}"
    # project-wide name walk (excl .git): missing stay x0; archives x0 by suffix/name
    missing = {n.lower() for n in BIN12 + ["%swlfw_cal_%02d.bin", "regdb.bin"]}
    arch_exts = (".zip", ".tar", ".lz4", ".tgz", ".7z", ".gz")
    hits, arch = [], 0
    for dp, dn, fn in os.walk(ROOT):
        if ".git" in dn: dn.remove(".git")
        for f in fn:
            if f.lower() in missing: hits.append(os.path.join(dp, f))
            if any(x in f.lower() for x in arch_exts): arch += 1
    assert hits == [], f"project-wide missing hits {hits}"
    assert arch == 0, f"archive-like names {arch}"
    # Data.msc head (3 lines, line3 trailing space kept)
    dm = (ROOT / FOUND[2][1]).read_bytes().decode("ascii", "replace").splitlines()
    assert dm[:3] == ["VERSION:841122739", "",
                      "5,IIII,COEX_MWS_ANT_DIVERSITY: chnmsk completed Rx:0x%x, Tx:0x%x, Cal:%d, ReqId:%d "], "Data.msc head3"
    print("disk OK: scopes 6+4+2+4=16 exact; 12+format x0/16 and x0 project; "
          "3 FOUND staged sha/size MATCH; archives x0; Data.msc head3 debug-text MATCH")

TOKENS = ["WIFILANE1-RECONCILED", SYS_SHA,
    "2749edfca75f481fd2851aaf9249c0cf703fb02efe4d1fc2e16b0040fdc591fe",
    "e1f7c4035c8b4cf99abf53dee4f94765f2d99b93be6053b4ef232863827c26ab",
    "74a3040c1399b99abeed4b60e87af72682c3395f29fb1c2155e930d655bfcd8e",
    "902d380c3a59f5af480d5e4f748a5b577dadcb99b602d27a54ddc88724fe8fd9",
    "cb869f99c7fac713d4b271c4ca656f32338347e18c2668714523bf8a97578e5b",
    r"\SystemRoot\System32\DRIVERS\bdwlan30.bin", r"\SystemRoot\System32\drivers\qca61x4.bin",
    REMOTE, "%swlfw_cal_%02d.bin", "%sbdwlan.b%s", "%sData.msc", "FORMAT-ONLY",
    "MISSING", "UNSEARCHED", "32692", "debug-text", "VERSION:841122739",
    "vendor/drivers/Drivers/WLAN/WLANMDSP.MBN", "vendor/drivers/Drivers/WLAN/Data.msc",
    "HKR,, Local,, %13%\\WLANMDSP.MBN", "bdwlanFiles      = 13", "Drivers_Dir = 13"] + BIN12

def check_audit(path):
    t = path.read_text(errors="replace")
    for tok in TOKENS:
        assert tok in t, f"audit token missing: {tok!r}"

def main():
    seed = "--seed" in sys.argv
    try:
        check_driver(); check_inf(); check_disk()
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            copy = TMP / "WIFILANE1-AUDIT-seed.md"
            copy.write_text(AUDIT.read_text(errors="replace").replace("WIFILANE1-RECONCILED", "WIFILANE1-ZZZZZZZ-RECONCILED"))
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
