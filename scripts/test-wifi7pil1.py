#!/usr/bin/env python3
"""WIFI7PIL1 harness: live INF service + binary strings/window re-extract (stdlib only)."""
import hashlib, pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "WIFI7PIL1-AUDIT.md"
TMP = ROOT / "tmp" / "phase-wifi7pil1"

INFS = {
 "vendor/drivers/Drivers/SOC/HexagonLoader/qcpil7150.inf":
  (12706, "e4bcfe880e71adaf6d1b76f69cf2a8eb26ef035ffc9ea6ee684d9fd5615ea8bc"),
 "vendor/drivers/Extensions/HexagonLoader/qcpilEXT7150.inf":
  (4360, "5d7ddf99c18c01806873065518505d0d9755cc9883379fbd5274e4c102c4915a"),
 "vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf":
  (41340, "e1f7c4035c8b4cf99abf53dee4f94765f2d99b93be6053b4ef232863827c26ab"),
}
SYS = ("vendor/drivers/Drivers/SOC/HexagonLoader/qcpil7150.sys", 180496,
       "5d760a69765b459e544e9744bfc1fb173ba9a72e3eb147b543636a6408b50826")
EXE = ("vendor/drivers/Drivers/SOC/HexagonLoader/QcSkExt7150.exe", 151800,
       "6a0a2d71d19da0a5d9c8ce76b97ec792bc2980bc18ff5945e31b6a54a24d1b81")

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def strings(data):
    out = []
    for m in re.finditer(rb"[\x20-\x7e]{4,}", data):
        out.append((m.start(), "A", m.group().decode()))
    for m in re.finditer(rb"(?:[\x20-\x7e]\x00){4,}", data):
        out.append((m.start(), "U", m.group().decode("utf-16le")))
    return sorted(out)
def hits(ss, tok):
    return [x for x in ss if tok.lower() in x[2].lower()]
def window(ss, center):
    return [(hex(o), e, s) for o, e, s in ss if center - 128 <= o <= center + 128]

def check_live():
    texts = {}
    for rel, (size, want) in INFS.items():
        p = ROOT / rel
        assert p.exists(), f"missing INF {rel}"
        assert p.stat().st_size == size and sha(p) == want, f"INF hash/size {rel}"
        texts[rel] = p.read_bytes().decode("utf-16")
    pil = texts["vendor/drivers/Drivers/SOC/HexagonLoader/qcpil7150.inf"]
    ext = texts["vendor/drivers/Extensions/HexagonLoader/qcpilEXT7150.inf"]
    sub = texts["vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf"]
    # qcpil7150.inf PIL service (exact quoted lines)
    for line in ["AddService = qcPILC, %SPSVCINST_ASSOCSERVICE%, PIL_Service_Inst",
                 "DisplayName    = %PIL.SVCDESC%",
                 "ServiceType    = 1               ; SERVICE_KERNEL_DRIVER",
                 "StartType      = 3               ; SERVICE_DEMAND_START(3)",
                 "ErrorControl   = 1               ; SERVICE_ERROR_NORMAL",
                 "LoadOrderGroup = Base            ; First of all driver groups to load",
                 'Tag            = 1               ; First to load within the "Base" driver group',
                 "ServiceBinary  = %13%\\qcpil7150.sys"]:
        assert pil.count(line) == 1, f"qcpil line x1: {line!r}"
    assert "Dependencies" not in pil and "Dependencies" not in ext and "Dependencies" not in sub
    # qcpilEXT7150.inf: registry-extension only, no service/copy
    for tok in ["AddService", "ServiceBinary", "StartType", "CopyFiles"]:
        assert tok not in ext, f"EXT must lack {tok}"
    assert ext.count("HKR, SubsystemLoad\\WCNSS,  MemoryAlignment, %REG_DWORD%, 0x00100000") == 1
    assert ext.count("HKR, SubsystemLoad\\WCNSS, MemoryReservation, %REG_DWORD%, 0x00180000") == 1
    # qcsubsys7150.inf: subsys services only, no PIL service entry
    assert "qcPILC" not in sub and "PIL_Service_Inst" not in sub
    for line in ["ServiceBinary = %13%\\qcsubsysti7150.sys",
                 "ServiceBinary = %13%\\qcsubsys7150.sys",
                 "StartType     = 3               ; SERVICE_DEMAND_START (3) SERVICE_SYSTEM_START (1)"]:
        assert sub.count(line) == (2 if line.startswith("StartType") else 1), f"qcsubsys line: {line!r}"
    assert sub.count("AddService = qcsubsys, %SPSVCINST_ASSOCSERVICE%, SUBSYS_TI_Service_Inst") == 4
    assert sub.count("AddService = qcsubsys, %SPSVCINST_ASSOCSERVICE%, SUBSYS_Service_Inst") == 5
    # binaries: size+sha (read-only spot, before=after by harness design)
    for rel, size, want in [SYS, EXE]:
        p = ROOT / rel
        assert p.exists() and p.stat().st_size == size and sha(p) == want, f"bin hash/size {rel}"
    # no distinct qcpilEXT binary in Extensions dir
    extdir = ROOT / "vendor/drivers/Extensions/HexagonLoader"
    assert sorted(x.name for x in extdir.iterdir()) == ["qcpilEXT7150.inf", "qcpilext7150.cat"], "EXT dir listing"
    for name in ["qcpilEXT7150.sys", "qcpilext7150.sys", "QcSkExt7150.exe"]:
        assert not (extdir / name).exists(), f"EXT binary must be absent: {name}"
    # strings census (CI substring over extracted A+U strings >=4, WIFI4SYS1 method)
    ss_sys = strings((ROOT / SYS[0]).read_bytes())
    ss_exe = strings((ROOT / EXE[0]).read_bytes())
    assert len(ss_sys) == 1392 and len(ss_exe) == 1294, "string counts"
    for tok, want_sys, want_exe in [("PIL", 21, 62), ("VedPil", 0, 0), (".mbn", 0, 0),
                                    ("WLANMDSP", 0, 0), ("wlanmdsp", 0, 0),
                                    ("TZ", 5, 38), ("SCM", 0, 1), ("WCNSS", 1, 0)]:
        assert len(hits(ss_sys, tok)) == want_sys, f"sys {tok} count"
        assert len(hits(ss_exe, tok)) == want_exe, f"exe {tok} count"
    # exact offsets (matched string start)
    def has(ss, off, enc, s):
        assert (off, enc, s) in ss, f"missing string @{off:#x} {s!r}"
    has(ss_sys, 0x25f18, "A", "PIL-TZ Interface published")
    has(ss_sys, 0x25e68, "U", "SubsystemLoad")
    has(ss_sys, 0x1cfb8, "A", "WCNSS")
    has(ss_sys, 0x1ac00, "A", "%s: Error: Request to unlock subsystem memory, TZ processor ID: %d failed with status 0x%X for image %s")
    has(ss_sys, 0x1bb80, "U", "PILConfig")
    has(ss_exe, 0x11c18, "A", "INFO: Received SMC TZ_PIL_INIT_ID.")
    has(ss_exe, 0x117a0, "A", "%s: ERROR: First SMC to SKExtension is not memory donate SMC from SCM driver.")
    has(ss_exe, 0x18198, "A", "pil_init_image_api_ns")
    # +-128B windows (string-start offsets in [center-128, center+128])
    assert window(ss_sys, 0x25f18) == [
        (hex(0x25ed0), "A", "PIL: Received GUID_TREE_SK_INTERFACE interface removal notification"),
        (hex(0x25f18), "A", "PIL-TZ Interface published"),
        (hex(0x25f38), "A", "Tree Io-Target open failed, PIL-TZ Interface revoked."),
        (hex(0x25f70), "A", "PIL-TZ Interface revoked.")], "sys PIL-TZ window"
    assert window(ss_sys, 0x1cfb8) == [
        (hex(0x1cf98), "A", "MODEM"), (hex(0x1cfa8), "A", "ADSP"),
        (hex(0x1cfb8), "A", "WCNSS"), (hex(0x1cfc8), "A", "VENUS"),
        (hex(0x1cfd8), "A", "SLPI"), (hex(0x1cfe8), "A", "GFXSUC"),
        (hex(0x1d008), "A", "CDSP"), (hex(0x1d018), "A", "SPSS")], "sys WCNSS window"
    assert window(ss_exe, 0x11c18) == [
        (hex(0x11bd0), "A", "INFO: HYP_MEM_PROTECT_ASSIGN (0x%llx) successfully completed in SKExt."),
        (hex(0x11c18), "A", "INFO: Received SMC TZ_PIL_INIT_ID."),
        (hex(0x11c40), "A", "INFO: SMC Id TZ_PIL_INIT_ID(0x%llx) successfully completed in SKExt."),
        (hex(0x11c90), "A", "ERROR: SMC Id TZ_PIL_INIT_ID(0x%llx) failed with error code 0x%x.")], "exe TZ_PIL window"
    # SCM exe hit is NOT within +-128B of nearest PIL string (0x11c18): delta 0x478
    assert 0x11c18 - 0x117a0 == 0x478
    near = [o for o, e, s in ss_exe if "scm" in s.lower() and any(abs(o - p) <= 128 for p, _, t in ss_exe if "pil" in t.lower())]
    assert near == [], "exe SCM must not sit in a PIL +-128 window"
    print("live OK: INF service lines exact, Dependencies=0 x3; sys strings=1392 PIL=21 VedPil/.mbn/wlanmdsp=0; exe strings=1294 PIL=62 SCMx1@0x117a0 not-in-PIL-window; EXT binary MISSING")

TOKENS = ["WIFI7PIL-NO-LITERAL",
 "AddService = qcPILC, %SPSVCINST_ASSOCSERVICE%, PIL_Service_Inst",
 "ServiceBinary  = %13%\\qcpil7150.sys",
 "LoadOrderGroup = Base            ; First of all driver groups to load",
 "StartType      = 3               ; SERVICE_DEMAND_START(3)",
 "HKR, SubsystemLoad\\WCNSS, MemoryReservation, %REG_DWORD%, 0x00180000",
 "ServiceBinary = %13%\\qcsubsys7150.sys",
 "e4bcfe880e71adaf6d1b76f69cf2a8eb26ef035ffc9ea6ee684d9fd5615ea8bc",
 "5d7ddf99c18c01806873065518505d0d9755cc9883379fbd5274e4c102c4915a",
 "e1f7c4035c8b4cf99abf53dee4f94765f2d99b93be6053b4ef232863827c26ab",
 "5d760a69765b459e544e9744bfc1fb173ba9a72e3eb147b543636a6408b50826",
 "6a0a2d71d19da0a5d9c8ce76b97ec792bc2980bc18ff5945e31b6a54a24d1b81",
 "PIL-TZ Interface published",
 "%s: Error: Request to unlock subsystem memory, TZ processor ID: %d failed with status 0x%X for image %s",
 "INFO: Received SMC TZ_PIL_INIT_ID.",
 "FRAGMENT-OR-FORMAT"]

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
            copy = TMP / "WIFI7PIL1-AUDIT-seed.md"
            copy.write_text(AUDIT.read_text(errors="replace").replace(
                "ServiceBinary  = %13%\\qcpil7150.sys", "ServiceBinary  = %13%\\qcpil7150.sss"))
            check_audit(copy)  # must FAIL
            print("FAIL unexpected: seed passed"); return 1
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
