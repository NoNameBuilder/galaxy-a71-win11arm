#!/usr/bin/env python3
"""DATAMSCREF1 harness: Data.msc refs in staged wifi INF/sys (stdlib only)."""
import hashlib, pathlib, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "DATAMSCREF1-AUDIT.md"
TMP = ROOT / "tmp" / "phase-datamscref1"
DIRS = ["vendor/drivers/Drivers/WLAN",
        "vendor/drivers/Drivers/Subsystems/CombinedSubsystem",
        "vendor/drivers/Extensions/HexagonLoader",
        "vendor/drivers/Drivers/SOC/HexagonLoader"]
# rel -> (ascii, utf16le) live actuals
COUNTS = {
 "vendor/drivers/Drivers/WLAN/qcwlan7150.inf": (0,2),
 "vendor/drivers/Drivers/WLAN/qcwlan7150.sys": (2,1),
 "vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf": (0,0),
 "vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.sys": (0,0),
 "vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsysti7150.sys": (0,0),
 "vendor/drivers/Extensions/HexagonLoader/qcpilEXT7150.inf": (0,0),
 "vendor/drivers/Drivers/SOC/HexagonLoader/qcpil7150.inf": (0,0),
 "vendor/drivers/Drivers/SOC/HexagonLoader/qcpil7150.sys": (0,0),
}
DM = "vendor/drivers/Drivers/WLAN/Data.msc"
DM_SHA = "cb869f99c7fac713d4b271c4ca656f32338347e18c2668714523bf8a97578e5b"
PA, PU = b"data.msc", "data.msc".encode("utf-16le")

def offsets(b, pat):
    lb, lp, out, i = b.lower(), pat.lower(), [], 0
    while (j := lb.find(lp, i)) >= 0:
        out.append(j); i = j + 1
    return out

def check_live():
    files = []
    for d in DIRS:
        files += [p for p in (ROOT/d).rglob("*")
                  if p.is_file() and p.suffix.lower() in (".inf", ".sys")]
    rels = sorted(str(p.relative_to(ROOT)) for p in files)
    assert rels == sorted(COUNTS), f"scope {rels}"
    assert len(rels) == 8, "scope count 8"
    for rel, (ea, eu) in COUNTS.items():
        b = (ROOT/rel).read_bytes()
        a, u = b.lower().count(PA), b.lower().count(PU)
        assert (a, u) == (ea, eu), f"{rel} ascii={a} utf16={u} != {(ea,eu)}"
    # INF verbatim lines (UTF-16LE, 1-based)
    lines = (ROOT/"vendor/drivers/Drivers/WLAN/qcwlan7150.inf").read_bytes().decode("utf-16").splitlines()
    assert lines[123] == "data.msc   = 1,", f"L124 {lines[123]!r}"
    assert lines[136] == "bdwlanFiles      = 13", f"L137 {lines[136]!r}"
    assert lines[149] == "data.msc", f"L150 {lines[149]!r}"
    # sys offsets + window substrings
    sb = (ROOT/"vendor/drivers/Drivers/WLAN/qcwlan7150.sys").read_bytes()
    assert offsets(sb, PA) == [0x1df960, 0x206414], "sys ascii offsets"
    assert offsets(sb, PU) == [0x20607c], "sys utf16 offsets"
    assert b"Data.msc Version" in sb[0x206414-64:0x206414+72], "sys win @0x206414"
    assert "DBFileName".encode("utf-16le") in sb[0x1df960-64:0x1df960+72], "sys win @0x1df960"
    assert "%sData.msc".encode("utf-16le") in sb[0x20607c-64:0x20607c+72], "sys win @0x20607c"
    # self-reference control
    db = (ROOT/DM).read_bytes()
    assert len(db) == 648168 and hashlib.sha256(db).hexdigest() == DM_SHA, "Data.msc size/sha"
    assert db.lower().count(PA) == 0 and db.lower().count(PU) == 0, "self-count x0/x0"
    print("live OK: scope 8 files; qcwlan7150.inf ascii0 utf16x2 total2; "
          "qcwlan7150.sys ascii2 utf16x1 total3 @0x1df960,0x206414,0x20607c; other 6 x0; "
          "INF L124/L137/L150 exact; Data.msc 648168 sha MATCH self x0/x0")

AUDIT_TOKENS = ["DATAMSCREF-REFS-NAMED", DM_SHA, DM, "648168",
 "vendor/drivers/Drivers/WLAN/qcwlan7150.inf:124", "data.msc   = 1,",
 "vendor/drivers/Drivers/WLAN/qcwlan7150.inf:150",
 "vendor/drivers/Drivers/WLAN/qcwlan7150.inf:137", "bdwlanFiles      = 13",
 "0x1df960", "0x206414", "0x20607c", "Data.msc Version",
 "2749edfca75f481fd2851aaf9249c0cf703fb02efe4d1fc2e16b0040fdc591fe",
 "d0633f09a647274126d325a5b3d71d1ec248baa9f20fcf23c78f248a43cc3c16"]

def check_audit(path):
    t = path.read_text(errors="replace")
    for tok in AUDIT_TOKENS:
        assert tok in t, f"audit token missing: {tok!r}"

def main():
    seed = "--seed" in sys.argv
    try:
        check_live()
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP/"DATAMSCREF1-AUDIT-seed.md").write_text(
                AUDIT.read_text(errors="replace").replace(
                    "DATAMSCREF-REFS-NAMED", "DATAMSCREF-ZZZZZZZ-NAMED"))
            check_audit(TMP/"DATAMSCREF1-AUDIT-seed.md")  # must FAIL
            print("FAIL unexpected: seed passed"); return 1
        assert not TMP.exists(), "scratch absent pre-PASS"
        check_audit(AUDIT)
        print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
