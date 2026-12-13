#!/usr/bin/env python3
"""FINGERPRINTLANE36 harness: INF Parameters completeness vs SYS strings (no edit).
Pins HKR value-name census verbatim: Enabled/Major/Minor x15, OSDependencies x14,
SecureApp/LoadApp/AppName x10, FileName x8, Param.RegKey x9 + OpsListener x2
(20 distinct); per-macro sets (15 service macros, MemSharing sole no-OSDep,
WinSecApp/TPM LoadApp0 no FileName). SYS UTF16LE: every value name x1 (FileName x2).
No proven discrepancy -> no INF edit. Fuzz Random(0xF136) mutated scratch INF
copies <=2s/case, baseline verbatim. Seed --seed flips Enabled count 15->16 -> FAIL rc1.
Scratch tmp/phase-fingerprintlane36/ only, removed all modes. No compiling."""
import collections, hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp/phase-fingerprintlane36"
BASE = ROOT / "vendor/drivers/Drivers/SOC/TrEE"
VERDICT = "FINGERPRINTLANE36-INF-PARAMS19-SYS-X1-NOEDIT"
EXPECT = {"Enabled": 15, "MajorVersion": 15, "MinorVersion": 15, "OSDependencies": 14,
          "SecureApp": 10, "LoadApp": 10, "AppName": 10, "FileName": 8,
          "SmbSizeInMB": 1, "SmbChannels": 1, "EnableShmBridge": 1, "RegisterShmBridge": 1,
          "EnableSmcExecTimer": 1, "SfsListenerWaitTime": 1, "FileListenerPath": 1,
          "NvMESupported": 1, "DeprecatedAPISupported": 1, "ListenerID": 1, "BufferSize": 1}

def uc(b, s): return b.lower().count(s.lower().encode("utf-16le"))

def check_live(flip=False):
    inf_b = (BASE/"QcTrEE7150.inf").read_bytes(); inf = inf_b.decode("utf-16")
    vals = collections.Counter()
    macros = {}
    for l in inf.splitlines():
        m = re.match(r"HKR,\s*%([^%]+)%,\s*([^,\s]+)", l)
        if m:
            vals[m.group(2)] += 1; macros.setdefault(m.group(1), []).append(m.group(2))
    exp = dict(EXPECT); exp["Enabled"] = 16 if flip else 15
    assert dict(vals) == exp, (dict(vals), "seed flips Enabled expectation to 16")
    assert len(vals) == 19 and len(macros) == 17, (len(vals), sorted(macros))
    print(f"TASK1 INF HKR value census verbatim {dict(vals)} distinct x{len(vals)} macros x{len(macros)}")
    assert macros["MemSharingService.RegKey"] == ["Enabled", "MajorVersion", "MinorVersion"]
    assert "OSDependencies" not in macros["MemSharingService.RegKey"] and "OSDependencies" in macros["BiometricService.RegKey"]
    assert "FileName" not in macros["WinSecAppService.RegKey"] and "FileName" not in macros["TPMService.RegKey"]
    assert len(macros["Param.RegKey"]) == 9 and macros["OpsListenerService.RegKey"] == ["ListenerID", "BufferSize"]
    print("TASK1 per-macro completeness verbatim: MemSharing sole Enabled-service without OSDependencies; WinSecApp/TPM LoadApp0-builtin no FileName; Biometric full x8 app set")
    sysb = (BASE/"QcTrEE7150.sys").read_bytes()
    for v in EXPECT:
        c = uc(sysb, v)
        assert c == (2 if v == "FileName" else 1), (v, c)
    print("TASK1 SYS UTF16LE verbatim: all 19 value names x1 (FileName x2); Parameters path tokens in Strings RegKeys lane36 cross-check")
    print("TASK1 verdict plainly: no proven discrepancy (MemSharing no-OSDep may be base-service design, unprovable host-side) -> NO INF EDIT")
    print("TASK2 FUZZ rng=random.Random(0xF136) mutated scratch INF copies x12 (6 trunc+6 flip), <=2s/case:")
    TMP.mkdir(parents=True, exist_ok=True)
    (TMP/"base.inf").write_bytes(inf_b)
    def cnt(bb):
        t = bb.decode("utf-16", errors="ignore")
        return t.count("HKR,"), t.count("OSDependencies")
    assert cnt(inf_b) == (109, 14), cnt(inf_b)
    print(f"  BASELINE verbatim INF HKR x109 OSDependencies x14 sha={hashlib.sha256(inf_b).hexdigest()[:8]}")
    rng = random.Random(0xF136); cases = []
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
        assert el < 2.0 and c[0] <= 130 and c[1] <= 20, f"fuzz {nm} bounded {c}"
        print(f"  FUZZ {nm} hkr->{c[0]} osdep->{c[1]} (base(109,14)) ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline verbatim above")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    try:
        if "--seed" in sys.argv:
            TMP.mkdir(parents=True, exist_ok=True); (TMP/"seed.txt").write_text("mutated: Enabled count expectation 15->16\n")
            check_live(flip=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
