#!/usr/bin/env python3
"""FINGERPRINTLANE31 harness: QcTrEE7150.inf service-install vs SYS (no edit).
Pins INF verbatim: PnpLockDown=1 L23, AddService QcTrEE/SPSVCINST_ASSOCSERVICE,
ServiceType1 StartType0 ErrorControl1 ServiceBinary %13%\\QcTrEE7150.sys,
Dependencies WindowsTrustedRT,WindowsTrustedRTProxy,fastfat, LoadOrderGroup
Extended Base; OSDependencies x14 blocks (Rpmb x11/TzApps x8/TzSk x1 refs).
SYS UTF16: WindowsTrustedRT x1, Proxy/fastfat x0 plainly (OS SCM deps).
No proven discrepancy -> no INF edit. Fuzz Random(0xF131) mutated scratch
INF copies <=2s/case, baseline verbatim. Seed --seed flips StartType 0->1 -> FAIL rc1.
Scratch tmp/phase-fingerprintlane31/ only, removed all modes. No compiling."""
import hashlib, pathlib, random, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp/phase-fingerprintlane31"
BASE = ROOT / "vendor/drivers/Drivers/SOC/TrEE"
VERDICT = "FINGERPRINTLANE31-INF-SERVICEINSTALL-OSDEPS14-NOEDIT"

def uc(b, s): return b.lower().count(s.lower().encode("utf-16le"))

def check_live(flip=False):
    inf_b = (BASE/"QcTrEE7150.inf").read_bytes()
    inf = inf_b.decode("utf-16"); lines = inf.splitlines()
    assert lines[22].strip() == "PnpLockDown = 1", lines[22]
    assert lines[73].strip() == "AddService = QcTrEE, %SPSVCINST_ASSOCSERVICE%, QcTrEE_Service_Inst"
    assert lines[77].strip().startswith("ServiceType") and "= 1" in lines[77]
    exp_start = "1" if flip else "0"
    assert lines[78].strip().startswith("StartType") and f"= {exp_start}" in lines[78], (lines[78], "seed flips StartType to 1")
    assert "= 1" in lines[79] and "SERVICE_ERROR_NORMAL" in lines[79]
    assert lines[80].strip() == r"ServiceBinary  = %13%\QcTrEE7150.sys", lines[80]
    assert lines[81].strip() == "Dependencies   = WindowsTrustedRT, WindowsTrustedRTProxy, fastfat", lines[81]
    assert lines[82].strip() == "LoadOrderGroup = Extended Base", lines[82]
    print("TASK1 INF service-install verbatim L23/L74/L78-83: PnpLockDown1, AddService assoc, Type1 Start0 Err1 Binary%13% Dependencies triple LoadOrderGroup Extended Base")
    assert inf.count("OSDependencies") == 14
    assert inf.count("%RpmbOsService%") == 11 and inf.count("%TzAppsOsService%") == 8 and inf.count("%TzSkOsService%") == 1
    bio = [l for l in lines if "BiometricService.RegKey" in l and "OSDependencies" in l]
    assert len(bio) == 1 and "%RpmbOsService%" in bio[0] and "%TzAppsOsService%" in bio[0], bio
    print("TASK1 OSDependencies x14 verbatim refs Rpmb x11 TzApps x8 TzSk x1; Biometric block Rpmb+TzApps verbatim (lane18 unchanged)")
    sysb = (BASE/"QcTrEE7150.sys").read_bytes()
    assert uc(sysb, "WindowsTrustedRT") == 1 and uc(sysb, "WindowsTrustedRTProxy") == 0 and uc(sysb, "fastfat") == 0
    print("TASK1 SYS tokens verbatim: WindowsTrustedRT UTF16LE x1; WindowsTrustedRTProxy/fastfat x0 plainly = OS SCM services, not SYS strings, no discrepancy proven -> NO INF EDIT")
    print("TASK2 FUZZ rng=random.Random(0xF131) mutated scratch INF copies x12 (6 trunc+6 flip), <=2s/case:")
    TMP.mkdir(parents=True, exist_ok=True)
    (TMP/"base.inf").write_bytes(inf_b)
    def cnt(bb):
        t = bb.decode("utf-16", errors="ignore")
        return t.count("OSDependencies"), t.count("PnpLockDown")
    assert cnt(inf_b) == (14, 1), cnt(inf_b)
    print(f"  BASELINE verbatim INF OSDependencies x14 PnpLockDown x1 sha={hashlib.sha256(inf_b).hexdigest()[:8]}")
    rng = random.Random(0xF131); cases = []
    for i in range(6): cases.append((f"trunc{i}", inf_b[:rng.randrange(1024, len(inf_b))]))
    for i in range(6):
        mm = bytearray(inf_b)
        for _ in range(rng.randrange(1, 6)): mm[rng.randrange(len(mm))] ^= rng.randrange(1, 256)
        cases.append((f"flip{i}", bytes(mm)))
    assert len(cases) == 12
    t0 = time.monotonic()
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.inf"; cp.write_bytes(data); ts = time.monotonic()
        c = cnt(cp.read_bytes()); el = time.monotonic() - ts
        assert el < 2.0 and c[0] <= 20 and c[1] <= 3, f"fuzz {nm} bounded {c}"
        print(f"  FUZZ {nm} osdeps->{c[0]} lockdown->{c[1]} (base(14,1)) ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline verbatim above")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    try:
        if "--seed" in sys.argv:
            TMP.mkdir(parents=True, exist_ok=True); (TMP/"seed.txt").write_text("mutated: StartType expectation 0->1\n")
            check_live(flip=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
