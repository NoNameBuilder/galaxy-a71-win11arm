#!/usr/bin/env python3
"""WIFI6INF1 harness: live INF CopyFiles/DestinationDirs re-parse (stdlib only)."""
import hashlib, pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "WIFI6INF1-AUDIT.md"
TMP = ROOT / "tmp" / "phase-wifi6inf1"

INFS = {
 "vendor/drivers/Drivers/WLAN/qcwlan7150.inf":
  (28484, "2749edfca75f481fd2851aaf9249c0cf703fb02efe4d1fc2e16b0040fdc591fe"),
 "vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf":
  (41340, "e1f7c4035c8b4cf99abf53dee4f94765f2d99b93be6053b4ef232863827c26ab"),
 "vendor/drivers/Extensions/HexagonLoader/qcpilEXT7150.inf":
  (4360, "5d7ddf99c18c01806873065518505d0d9755cc9883379fbd5274e4c102c4915a"),
 "vendor/drivers/Drivers/SOC/HexagonLoader/qcpil7150.inf":
  (12706, "e4bcfe880e71adaf6d1b76f69cf2a8eb26ef035ffc9ea6ee684d9fd5615ea8bc"),
}
SYS = ("vendor/drivers/Drivers/WLAN/qcwlan7150.sys", 2604808,
       "d0633f09a647274126d325a5b3d71d1ec248baa9f20fcf23c78f248a43cc3c16")

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def sections(lines):
    out, cur = {}, None
    for ln in lines:
        m = re.match(r"\[([^\]]+)\]", ln.strip())
        if m:
            cur = m.group(1); out.setdefault(cur, [])
        elif cur is not None:
            out[cur].append(ln)
    return out
def entries(sec, name):
    return [l.strip() for l in sec.get(name, []) if l.strip() and not l.strip().startswith(";")]

def check_live():
    texts = {}
    for rel, (size, want) in INFS.items():
        p = ROOT / rel
        assert p.exists(), f"missing INF {rel}"
        assert p.stat().st_size == size and sha(p) == want, f"INF hash/size {rel}"
        texts[rel] = p.read_bytes().decode("utf-16")
    qcw = texts["vendor/drivers/Drivers/WLAN/qcwlan7150.inf"]
    sub = texts["vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf"]
    ext = texts["vendor/drivers/Extensions/HexagonLoader/qcpilEXT7150.inf"]
    pil = texts["vendor/drivers/Drivers/SOC/HexagonLoader/qcpil7150.inf"]
    S = {k: sections(v.splitlines()) for k, v in texts.items()}
    q = "vendor/drivers/Drivers/WLAN/qcwlan7150.inf"
    s = "vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf"
    e = "vendor/drivers/Extensions/HexagonLoader/qcpilEXT7150.inf"
    p_ = "vendor/drivers/Drivers/SOC/HexagonLoader/qcpil7150.inf"
    # DestinationDirs mappings (exact dest tokens)
    assert entries(S[q], "DestinationDirs") == [
        "QcWlan.CopyFiles = 13", "bdwlanFiles      = 13", "WlanFWFiles      = 13"], "qcwlan DestinationDirs"
    assert entries(S[s], "DestinationDirs") == ["Drivers_Dir = 13"], "qcsubsys DestinationDirs"
    assert "DestinationDirs" not in S[e], "qcpilEXT must have no DestinationDirs"
    assert entries(S[p_], "DestinationDirs") == ["DefaultDestDir = 13"], "qcpil DestinationDirs"
    assert not any(l.startswith("Drivers_Dir") for l in entries(S[p_], "DestinationDirs")), "qcpil Drivers_Dir mapping implicit-only"
    # CopyFiles section entries (fw files .bin/.mbn/.ini/.msc)
    assert entries(S[q], "WlanFWFiles") == ["wlanmdsp.mbn"]
    assert entries(S[q], "bdwlanFiles") == ["data.msc", "bdwlan.bin"]
    assert entries(S[q], "QcWlan.CopyFiles") == ["qcwlan7150.sys,,, 2"]
    assert entries(S[s], "Drivers_Dir") == ["qcsubsys7150.sys", "qcsubsysti7150.sys"]
    assert entries(S[p_], "Drivers_Dir") == ["qcpil7150.sys", "QcSkExt7150.exe"]
    assert "CopyFiles" not in ext and ".bin" not in ext.lower() and ".mbn" not in ext.lower()
    # token counts (case-insensitive) per INF
    def cnt(t, tok): return len(re.findall(re.escape(tok), t, re.I))
    assert (cnt(qcw, "wlanmdsp.mbn"), cnt(sub, "wlanmdsp.mbn"), cnt(ext, "wlanmdsp.mbn"), cnt(pil, "wlanmdsp.mbn")) == (3, 1, 0, 0)
    assert (cnt(qcw, "bdwlan.bin"), cnt(qcw, "data.msc")) == (2, 2)
    for t in texts.values():
        assert cnt(t, "bdwlan30") == 0 and cnt(t, "regdb") == 0 and cnt(t, ".ini") == 0, "bdwlan30/regdb/.ini must be absent in all 4 INFs"
    # install directives + registry/service refs
    assert qcw.count("CopyFiles          = QcWlan.CopyFiles, bdwlanFiles,   WlanFWFiles") == 2
    assert sub.count("CopyFiles   = Drivers_Dir") == 7 and pil.count("CopyFiles   = Drivers_Dir") == 1
    assert "HKR,, Local,, %13%\\WLANMDSP.MBN" in qcw
    assert "HKR, WlanPathMapping, Remote, %REG_SZ%, \\rfs\\msm\\mpss\\readonly\\firmware\\image\\wlanmdsp.mbn" in sub
    assert sub.count("WLAN_Hashmapping") == 4  # 1 section header + 3 AddReg refs (:134/:142/:150)
    assert "ServiceBinary  = %13%\\qcwlan7150.sys" in qcw
    assert "SubsystemLoad\\WCNSS, MemoryReservation, %REG_DWORD%, 0x00180000" in ext
    # staged fw presence (actuals)
    w = ROOT / "vendor/drivers/Drivers/WLAN"
    assert (w / "WLANMDSP.MBN").stat().st_size == 3983056 and sha(w / "WLANMDSP.MBN") == "74a3040c1399b99abeed4b60e87af72682c3395f29fb1c2155e930d655bfcd8e"
    assert (w / "bdwlan.bin").stat().st_size == 26328 and sha(w / "bdwlan.bin") == "902d380c3a59f5af480d5e4f748a5b577dadcb99b602d27a54ddc88724fe8fd9"
    assert (w / "Data.msc").stat().st_size == 648168 and sha(w / "Data.msc") == "cb869f99c7fac713d4b271c4ca656f32338347e18c2668714523bf8a97578e5b"
    assert not (w / "bdwlan30.bin").exists() and not (w / "regdb.bin").exists() and not (w / "data.msc").exists()
    # sys literal spot-check (read-only)
    sp = ROOT / SYS[0]; assert sp.stat().st_size == SYS[1] and sha(sp) == SYS[2]
    b = sp.read_bytes().lower()
    assert b.count(rb"\systemroot\system32\drivers\bdwlan30.bin") == 1
    assert b.count(b"bdwlan.bin") == 0 and b.count(b"wlanmdsp") == 0 and b.count(b"regdb") == 0
    print("live INF parse OK: 4 INFs, dest13 fw entries=3 (wlanmdsp.mbn/bdwlan.bin/data.msc), bdwlan30/regdb/.ini=0")

TOKENS = ["WIFI6INF-DEST-NAMED",
 "QcWlan.CopyFiles = 13", "bdwlanFiles      = 13", "WlanFWFiles      = 13",
 "Drivers_Dir = 13", "DefaultDestDir = 13",
 "CopyFiles          = QcWlan.CopyFiles, bdwlanFiles,   WlanFWFiles",
 "HKR,, Local,, %13%\\WLANMDSP.MBN",
 "HKR, WlanPathMapping, Remote, %REG_SZ%, \\rfs\\msm\\mpss\\readonly\\firmware\\image\\wlanmdsp.mbn",
 "2749edfca75f481fd2851aaf9249c0cf703fb02efe4d1fc2e16b0040fdc591fe",
 "e1f7c4035c8b4cf99abf53dee4f94765f2d99b93be6053b4ef232863827c26ab",
 "5d7ddf99c18c01806873065518505d0d9755cc9883379fbd5274e4c102c4915a",
 "e4bcfe880e71adaf6d1b76f69cf2a8eb26ef035ffc9ea6ee684d9fd5615ea8bc",
 "\\SystemRoot\\System32\\DRIVERS\\bdwlan30.bin"]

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
            copy = TMP / "WIFI6INF1-AUDIT-seed.md"
            copy.write_text(AUDIT.read_text(errors="replace").replace("WlanFWFiles      = 13", "WlanFWFiles      = 99"))
            check_audit(copy)  # must FAIL
            print("FAIL unexpected: seed passed"); return 1
        check_audit(AUDIT)
        print("PASS tmp/phase-wifi6inf1 absent-after-removal-check" if not TMP.exists() else "PASS (scratch cleaned in finally)")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
