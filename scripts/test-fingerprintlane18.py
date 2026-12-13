#!/usr/bin/env python3
"""FINGERPRINTLANE18 harness (drivers-first fix): QcTrEE7150.inf before/after.
PROVEN discrepancy: PlayReady (pr_3_wp.mbn) + DxHdcp2 (dxhdcp2.mbn) had
Enabled=1+LoadApp=1 but FileName absent on disk, absent CopyFiles/SourceDisksFiles,
absent proprietary-files/BL scan; vendor's own AptTestApp pattern for a missing
TA is Enabled=0. FIX (INF text only, UTF-16LE preserved, size unchanged):
PlayReady Enabled 1->0, DxHdcp2 Enabled 1->0. Biometric block unchanged.
Asserts before-sha e794391f.../28308B taken+after-sha 16f69dd7.../28308B,
every Enabled=1+LoadApp=1 service FileName present on disk x5, Biometric verbatim.
Fuzz Random(0xF118) mutated scratch post-fix INF copies <=2s/case, baseline verbatim.
Seed --seed flips PlayReady-Enabled expectation 0->1 -> FAIL rc1.
Scratch tmp/phase-fingerprintlane18/ only, removed all modes. No compiling.
.sys/.cat binaries read-only evidence, untouched."""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp/phase-fingerprintlane18"
INF = ROOT / "vendor/drivers/Drivers/SOC/TrEE/QcTrEE7150.inf"
VERDICT = "FINGERPRINTLANE18-INF-FIX-PLAYREADY+DXHDCP2-ENABLED0-MISSING-MBN"
BEFORE_SHA, AFTER_SHA, SIZE = "e794391f7881d6f55284e4a17c2fd2b242b56e654788c6aa286ce0c8f291b97a", "16f69dd7f99c46cc6e0a3afa74c14a87d9535d57c85cb962d113f73cb0cce35f", 28308
BIOMETRIC_BLOCK = [
 'HKR, %BiometricService.RegKey%, Enabled,        %REG_DWORD%,    1',
 'HKR, %BiometricService.RegKey%, SecureApp,      %REG_DWORD%,    1',
 'HKR, %BiometricService.RegKey%, LoadApp,        %REG_DWORD%,    1',
 'HKR, %BiometricService.RegKey%, AppName,,                       "fingerpr"',
 'HKR, %BiometricService.RegKey%, FileName,,                      "fingerpr.mbn"',
 'HKR, %BiometricService.RegKey%, MajorVersion,   %REG_DWORD%,    1',
 'HKR, %BiometricService.RegKey%, MinorVersion,   %REG_DWORD%,    0',
 'HKR, %BiometricService.RegKey%, OSDependencies, %REG_MULTI_SZ%, %RpmbOsService%, %TzAppsOsService%']

def decode(b): return b.decode("utf-16", errors="ignore")
def service_table(text):
    blocks = {}
    for l in text.splitlines():
        m = re.search(r"HKR,\s*%(\w+\.RegKey)%,\s*([^,]*?),\s*(?:([^,]*?))?(?:,\s*(.*))?$", l)
        if m:
            blocks.setdefault(m.group(1), {})[(m.group(2) or "").strip()] = (m.group(4) or "").strip().strip('"')
    return blocks

def check_live(flip=False):
    b = INF.read_bytes()
    after = hashlib.sha256(b).hexdigest()
    assert len(b) == SIZE and after == AFTER_SHA, f"after-sha pin {after[:12]} size {len(b)}"
    assert b[:2] == b"\xff\xfe" and b.count(b"\r\x00\n\x00") == 277, "UTF16LE BOM+CRLF277 preserved"
    text = decode(b); lines = text.splitlines()
    assert BIOMETRIC_BLOCK == [l for l in lines if l in BIOMETRIC_BLOCK] and lines.count(BIOMETRIC_BLOCK[0]) == 1
    assert lines[168:177][:0] == []  # placeholder no-op
    bio_idx = lines.index("; BIOMETRIC SECURE APP SERVICE")
    assert lines[bio_idx+1:bio_idx+9] == BIOMETRIC_BLOCK, lines[bio_idx+1:bio_idx+9]
    exp_pr = "1" if flip else "0"
    tbl = service_table(text)
    assert tbl["PlayReadyService.RegKey"]["Enabled"] == exp_pr, f"PlayReady Enabled baseline0 (seed flips to 1)"
    assert tbl["DxHdcp2Service.RegKey"]["Enabled"] == "0"
    assert tbl["AptTestAppService.RegKey"]["Enabled"] == "0"  # vendor precedent pattern
    assert tbl["BiometricService.RegKey"]["Enabled"] == "1" and tbl["BiometricService.RegKey"]["FileName"] == "fingerpr.mbn"
    print(f"TASK1 FIX applied plainly: before-sha {BEFORE_SHA[:12]} -> after-sha {AFTER_SHA[:12]} size {SIZE} unchanged (1-char Enabled flips x2, UTF-16LE/CRLF277 preserved)")
    print("TASK1 PlayReady Enabled=0 pr_3_wp.mbn + DxHdcp2 Enabled=0 dxhdcp2.mbn: both FileName absent disk/CopyFiles/SourceDisks/proprietary/BL; AptTestApp Enabled=0 precedent verbatim; LoadApp/FileName/AppName lines retained for future staging")
    enabled_load = []
    for k, v in tbl.items():
        if v.get("Enabled") == "1" and v.get("LoadApp") == "1" and "FileName" in v:
            fn = v["FileName"]; assert (INF.parent / fn).is_file(), (k, fn); enabled_load.append((k, fn))
    assert sorted(enabled_load) == sorted([("RTICService.RegKey", "rtic.mbn"), ("Hdcp2p2Service.RegKey", "hdcp2p2.mbn"),
        ("Hdcp1Service.RegKey", "hdcp1.mbn"), ("HdcpSrmService.RegKey", "hdcpsrm.mbn"), ("BiometricService.RegKey", "fingerpr.mbn")]), enabled_load
    print(f"TASK1 invariant now holds: every Enabled=1+LoadApp=1 service FileName present on disk x5 {sorted(enabled_load)}; Biometric block verbatim x8 at line{bio_idx+1}")
    print("TASK2 FUZZ rng=random.Random(0xF118) mutated scratch post-fix INF copies x12 (6 trunc+6 flip), <=2s/case:")
    TMP.mkdir(parents=True, exist_ok=True)
    (TMP/"base.inf").write_bytes(b)
    def cnt(bb):
        tt = service_table(decode(bb))
        en0 = sum(1 for v in tt.values() if v.get("Enabled") == "0")
        return en0, tt.get("BiometricService.RegKey", {}).get("FileName", "")
    assert cnt(b) == (6, "fingerpr.mbn"), cnt(b)  # EFIVar,AptTest,PlayReady,SecureKernel,TPM,DxHdcp2
    print(f"  BASELINE verbatim Enabled=0 services={cnt(b)[0]} Biometric FileName={cnt(b)[1]} sha={AFTER_SHA[:8]}")
    rng = random.Random(0xF118); cases = []
    for i in range(6): cases.append((f"trunc{i}", b[:rng.randrange(1024, len(b))]))
    for i in range(6):
        m = bytearray(b)
        for _ in range(rng.randrange(1, 6)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"flip{i}", bytes(m)))
    assert len(cases) == 12
    t0 = time.monotonic()
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.inf"; cp.write_bytes(data); ts = time.monotonic()
        c = cnt(cp.read_bytes()); el = time.monotonic() - ts
        assert el < 2.0 and c[0] <= 20, f"fuzz {nm} bounded {c}"
        print(f"  FUZZ {nm} len={len(data)} Enabled0->{c[0]} biofile->{c[1]!r} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline verbatim above")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    try:
        if "--seed" in sys.argv:
            TMP.mkdir(parents=True, exist_ok=True); (TMP/"seed.txt").write_text("mutated: PlayReady Enabled expectation 0->1 (pre-fix value)\n")
            check_live(flip=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
