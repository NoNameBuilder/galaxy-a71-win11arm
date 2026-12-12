#!/usr/bin/env python3
"""WIFI18STAGE1 harness: consolidated wifi firmware staging map (stdlib only)."""
import hashlib, pathlib, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "WIFI18STAGE1-AUDIT.md"
TMP = ROOT / "tmp" / "phase-wifi18stage1"
WLAN = "vendor/drivers/Drivers/WLAN"
ROWS = [
 (f"{WLAN}/WLANMDSP.MBN", 3983056, "74a3040c1399b99abeed4b60e87af72682c3395f29fb1c2155e930d655bfcd8e"),
 (f"{WLAN}/bdwlan.bin", 26328, "902d380c3a59f5af480d5e4f748a5b577dadcb99b602d27a54ddc88724fe8fd9"),
 (f"{WLAN}/Data.msc", 648168, "cb869f99c7fac713d4b271c4ca656f32338347e18c2668714523bf8a97578e5b"),
]
ANCHORS = ROWS + [
 (f"{WLAN}/qcwlan7150.inf", 28484, "2749edfca75f481fd2851aaf9249c0cf703fb02efe4d1fc2e16b0040fdc591fe"),
 ("vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf", 41340,
  "e1f7c4035c8b4cf99abf53dee4f94765f2d99b93be6053b4ef232863827c26ab"),
 (f"{WLAN}/qcwlan7150.sys", 2604808, "d0633f09a647274126d325a5b3d71d1ec248baa9f20fcf23c78f248a43cc3c16"),
 ("vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.sys", 784600,
  "ec282849a4fced122f8ec006db1871e88d2ce9b9ac763602a65be2efcd358ceb"),
]
ABSENT = [f"{WLAN}/bdwlan30.bin", f"{WLAN}/regdb.bin", f"{WLAN}/data.msc"]
REMOTE = r"HKR, WlanPathMapping, Remote, %REG_SZ%, \rfs\msm\mpss\readonly\firmware\image\wlanmdsp.mbn"
SYSLIT = br"\SystemRoot\System32\DRIVERS\bdwlan30.bin"
PD = b"msm/modem/wlan_pd"

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def check_live():
    for rel, size, want in ANCHORS:
        p = ROOT / rel
        assert p.exists() and p.stat().st_size == size and sha(p) == want, f"pin {rel}"
    for rel in ABSENT:
        assert not (ROOT / rel).exists(), f"absent {rel}"
    q = (ROOT / f"{WLAN}/qcwlan7150.inf").read_bytes().decode("utf-16le").splitlines()
    assert q[46] == "CopyFiles          = QcWlan.CopyFiles, bdwlanFiles,   WlanFWFiles", ":47 CopyFiles"
    assert q[71] == q[46], ":72 CopyFiles"
    assert q[96] == r"HKR,, Local,, %13%\WLANMDSP.MBN", ":97 Local"
    assert q[135] == "QcWlan.CopyFiles = 13" and q[136] == "bdwlanFiles      = 13" \
        and q[137] == "WlanFWFiles      = 13", ":136-138 DestinationDirs"
    assert q[144] == "wlanmdsp.mbn" and q[149] == "data.msc" and q[150] == "bdwlan.bin", ":145/:150/:151 entries"
    assert "bdwlan30" not in (ROOT / f"{WLAN}/qcwlan7150.inf").read_bytes().decode("utf-16le").lower(), "q cwlan bdwlan30 x0"
    s_lines = (ROOT / "vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf") \
        .read_bytes().decode("utf-16le").splitlines()
    assert s_lines[464] == "[WLAN_Hashmapping]" and s_lines[465] == REMOTE, ":465-466 Hashmapping"
    toks = [t.strip().strip('"') for l in s_lines for t in l.replace("=", ",").split(",")]
    assert toks.count("Local") == 0 and toks.count("Remote") == 1, "qcsubsys Local x0 Remote x1"
    sysb = (ROOT / f"{WLAN}/qcwlan7150.sys").read_bytes()
    assert sysb.count(SYSLIT) == 1 and sysb.find(SYSLIT) == 0x1f7908, "sys bdwlan30 literal x1 @0x1f7908"
    sub = (ROOT / "vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.sys").read_bytes()
    assert sub.count(PD) == 1 and sub.find(PD) == 0x36d58, "wlan_pd frag x1 @0x36d58"
    print("live OK: rows 1/2/5 MATCH; anchors x4 MATCH; bdwlan30/regdb/lowercase-data.msc absent; "
          "DIRID13 :137-138 + Local :97 + Remote :466 exact; syslit x1 @0x1f7908; wlan_pd x1 @0x36d58")

TOKENS = ["WIFI18STAGE-MAP-NAMED",
 "74a3040c1399b99abeed4b60e87af72682c3395f29fb1c2155e930d655bfcd8e",
 "902d380c3a59f5af480d5e4f748a5b577dadcb99b602d27a54ddc88724fe8fd9",
 "cb869f99c7fac713d4b271c4ca656f32338347e18c2668714523bf8a97578e5b",
 "2749edfca75f481fd2851aaf9249c0cf703fb02efe4d1fc2e16b0040fdc591fe",
 "e1f7c4035c8b4cf99abf53dee4f94765f2d99b93be6053b4ef232863827c26ab",
 "d0633f09a647274126d325a5b3d71d1ec248baa9f20fcf23c78f248a43cc3c16",
 "ec282849a4fced122f8ec006db1871e88d2ce9b9ac763602a65be2efcd358ceb",
 r"\SystemRoot\System32\DRIVERS\bdwlan30.bin", r"\rfs\msm\mpss\readonly\firmware\image\wlanmdsp.mbn",
 "msm/modem/wlan_pd", "NOT-ON-DISK", "264393", "bdwlan30.bin",
 "WlanFWFiles      = 13", "bdwlanFiles      = 13", r"HKR,, Local,, %13%\WLANMDSP.MBN",
 "vendor/drivers/Drivers/WLAN/WLANMDSP.MBN", "vendor/drivers/Drivers/WLAN/Data.msc", "UNPROVEN-PIL"]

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
            copy = TMP / "WIFI18STAGE1-AUDIT-seed.md"
            copy.write_text(AUDIT.read_text(errors="replace").replace("bdwlan30.bin", "bdwlan30.zzz"))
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
