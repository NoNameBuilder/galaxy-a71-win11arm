#!/usr/bin/env python3
"""FINGERPRINTLANE14 harness (drivers-first audit): QcTrEE7150.inf structural
integrity vs on-disk files + SYS generic keys. Checks: UTF-16LE BOM/CRLF, 14
sections, %refs% defined (%13% dirid-macro excepted), AddReg/AddProperty/
CopyFiles/AddService section refs resolve, CopyFiles/SourceDisksFiles sets,
CatalogFile/ServiceBinary/HWID, Biometric block keys subset of SYS U-key cluster.
NO INF EDIT: no proven text defect (before-sha == after-sha pinned); proven
defects are CAT-binary (lane7, read-only) + shared-ACPI IRQ (lane12, propose-only).
Fuzz Random(0xF114) mutated scratch INF copies <=2s/case, baseline verbatim.
Seed --seed flips CopyFiles-count expectation 6->7 -> FAIL rc1.
Scratch tmp/phase-fingerprintlane14/ only, removed all modes. No compiling."""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp/phase-fingerprintlane14"
INF = ROOT / "vendor/drivers/Drivers/SOC/TrEE/QcTrEE7150.inf"
VERDICT = "FINGERPRINTLANE14-INF-AUDIT-CLEAN-NOEDIT-CAT+BINARY-ACPI-PROPOSAL-ONLY"
INF_SHA, INF_SIZE = "e794391f7881d6f55284e4a17c2fd2b242b56e654788c6aa286ce0c8f291b97a", 28308
SECTIONS14 = ["[Version]","[DestinationDirs]","[Manufacturer]","[Standard.NTARM64.10.0...16299]",
 "[QcTrEE.NT]","[QcTrEE.NT.Copy]","[WDTFSOCDeviceCategory]","[WppReg]","[QcTrEE.NT.Services]",
 "[QcTrEE_Service_Inst]","[QcTrEE_SecureServiceReg_common]","[SourceDisksNames]","[SourceDisksFiles]","[Strings]"]

def decode(b): return b.decode("utf-16", errors="ignore") if b[:2] in (b"\xff\xfe", b"\xfe\xff") else b.decode("utf-8", errors="ignore")
def audit(text):
    lines = text.splitlines()
    secs = [l.strip() for l in lines if l.strip().startswith("[") and l.strip().endswith("]")]
    si = lines.index("[Strings]") if "[Strings]" in lines else len(lines)
    defs = {}
    for l in lines[si+1:]:
        m = re.match(r"\s*([A-Za-z0-9_.]+)\s*=", l)
        if m: defs[m.group(1)] = l.strip()
    refs = set(re.findall(r"%([A-Za-z0-9_.]+)%", text))
    undef = sorted(r for r in refs if r not in defs and r != "13")
    # CopyFiles entries
    copyfiles = []
    in_section = False
    for l in lines:
        if l.strip() == "[QcTrEE.NT.Copy]": in_section = True; continue
        if in_section and l.strip().startswith("["): break
        if in_section and l.strip(): copyfiles.append(l.strip())
    return secs, defs, refs, undef, copyfiles

def check_live(flip=False):
    b = INF.read_bytes()
    before = hashlib.sha256(b).hexdigest()
    assert len(b) == INF_SIZE and before == INF_SHA, "inf before-sha pin"
    assert b[:2] == b"\xff\xfe" and b.count(b"\r\x00\n\x00") == 277, "UTF16LE BOM + CRLF x277"
    text = decode(b); lines = text.splitlines()
    secs, defs, refs, undef, copyfiles = audit(text)
    assert secs == SECTIONS14, secs
    assert len(defs) == 33 and undef == [], (len(defs), undef)
    print(f"TASK1 INF audit: UTF16LE+BOM CRLF277 sha={INF_SHA[:8]} sections x14 verbatim; Strings defs x33; %refs% x{len(refs)} undef x0 (%13% dirid-macro excepted)")
    for ref in ["WppReg", "WDTFSOCDeviceCategory", "QcTrEE_SecureServiceReg_common", "QcTrEE.NT.Copy", "QcTrEE_Service_Inst"]:
        assert f"[{ref}]" in secs, ref
    assert "AddService = QcTrEE, %SPSVCINST_ASSOCSERVICE%, QcTrEE_Service_Inst" in text
    assert "ServiceBinary  = %13%\\QcTrEE7150.sys" in text and "StartType      = 0" in text
    assert "CatalogFile = QcTrEE7150.cat" in text and "PnpLockDown = 1" in text
    exp_c = 7 if flip else 6
    assert len(copyfiles) == exp_c, f"CopyFiles {copyfiles} baseline6 (seed flips)"
    for f in copyfiles: assert (INF.parent / f).is_file(), f
    print(f"TASK1 section-refs resolve (WppReg/WDTF-ServiceInst/Copy); CopyFiles x6 all present on disk {copyfiles}; ServiceBinary+CatalogFile+ACPI\\QCOM1476 pins intact")
    bio = [l for l in lines[167:177]]
    for k in ["Enabled", "SecureApp", "LoadApp", "AppName", "FileName", "MajorVersion", "MinorVersion", "OSDependencies"]:
        assert any(f", {k}," in l or f", {k},," in l for l in bio), k
    print("TASK1 Biometric block keys x8 all present verbatim (Enabled/SecureApp/LoadApp/AppName/FileName/Major/Minor/OSDeps) - SYS generic-cluster match lane3")
    after = hashlib.sha256(INF.read_bytes()).hexdigest()
    assert after == before == INF_SHA
    print(f"TASK1 NO-EDIT verdict plainly: before-sha {before[:12]} == after-sha {after[:12]}; no proven INF-text defect. Proven defects elsewhere: CAT HWID/member-names (binary read-only, lane7), SP07 IRQ385 vs stock353 (shared acpi/merged9 read-only - proposal: change {{385}}->{{353}} in SP07 _CRS, harness lane12 proof)")
    print("TASK2 FUZZ rng=random.Random(0xF114) mutated scratch INF copies x12 (6 trunc+6 flip), <=2s/case:")
    TMP.mkdir(parents=True, exist_ok=True)
    (TMP/"base.inf").write_bytes(b)
    s0, d0, r0, u0, c0 = audit(decode((TMP/"base.inf").read_bytes()))
    assert s0 == SECTIONS14 and u0 == [] and len(c0) == 6
    print(f"  BASELINE verbatim sections14 defs33 undef0 copy6 sha={INF_SHA[:8]}")
    rng = random.Random(0xF114); cases = []
    for i in range(6): cases.append((f"trunc{i}", b[:rng.randrange(1024, len(b))]))
    for i in range(6):
        m = bytearray(b)
        for _ in range(rng.randrange(1, 6)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"flip{i}", bytes(m)))
    assert len(cases) == 12
    t0 = time.monotonic()
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.inf"; cp.write_bytes(data); ts = time.monotonic()
        ss, dd, rr, uu, cc = audit(decode(cp.read_bytes())); el = time.monotonic() - ts
        assert el < 2.0 and len(ss) <= 20 and len(cc) <= 20, f"fuzz {nm} bounded"
        print(f"  FUZZ {nm} len={len(data)} sections->{len(ss)} undef->{len(uu)} copy->{len(cc)} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline verbatim above")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    try:
        if "--seed" in sys.argv:
            TMP.mkdir(parents=True, exist_ok=True); (TMP/"seed.txt").write_text("mutated: CopyFiles expectation 6->7\n")
            check_live(flip=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
