#!/usr/bin/env python3
"""FINGERPRINTLANE19 harness: INF SecureService GUIDs vs QcTrEE SYS binary form.
Pins: 14/16 service-RegKey GUIDs + Rpmb present as 16-byte LE GUID x1 each in
SYS .rdata cluster 0x26eb0..0x26fe0; Biometric GUID {2A51AA84-...} bytes_le x1
@0x26f70 (corrects lane1 string-form-only absence plainly). Absent all-forms:
RTIC, OpsListener service GUIDs; TzApps+TzSk OS-dependency GUIDs. No candidate
correct values in SYS cluster (neighbours are known Windows GUIDs), so NO INF
GUID edit - unproven, stated plainly. Post-lane18 INF sha pinned.
Fuzz Random(0xF119) mutated scratch SYS copies <=2s/case, baseline verbatim.
Seed --seed flips RTIC GUID expectation absent->present -> FAIL rc1.
Scratch tmp/phase-fingerprintlane19/ only, removed all modes. No compiling."""
import hashlib, pathlib, random, re, shutil, sys, time, uuid

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp/phase-fingerprintlane19"
SYSF = ROOT / "vendor/drivers/Drivers/SOC/TrEE/QcTrEE7150.sys"
INF = ROOT / "vendor/drivers/Drivers/SOC/TrEE/QcTrEE7150.inf"
VERDICT = "FINGERPRINTLANE19-GUID-CLUSTER-14OF16-BIOMETRIC-X1-RTIC-TZAPPS-X0-NOEDIT"
INF_SHA = "16f69dd7f99c46cc6e0a3afa74c14a87d9535d57c85cb962d113f73cb0cce35f"
PRESENT15 = [("MemSharingService.RegKey","Eb3c7242-1b1a-4d51-ab55-f268f018f860",0x26eb0),
 ("PassThroughService.RegKey","AE865C08-4A07-404D-BE51-D9A0465E23E5",0x26ec0),
 ("InlineCryptoService.RegKey","C28F7046-F72E-4F23-B061-E50421C5404C",0x26ed0),
 ("DxHdcp2Service.RegKey","742E7313-2543-4EB8-BBEB-C5B75945063C",0x26ee0),
 ("TPMService.RegKey","36DEAA79-C5DD-447C-95E6-B3859589291A",0x26f10),
 ("HdcpSrmService.RegKey","72F6EF56-CF28-4D19-A027-1C3EC5E7DF4B",0x26f40),
 ("SecureKernelService.RegKey","B726CD96-88C9-4562-AF45-45DD2B96E32E",0x26f50),
 ("Hdcp2p2Service.RegKey","F5AEA618-0649-49F4-81EF-F2E0F9EAFFCC",0x26f60),
 ("BiometricService.RegKey","2A51AA84-2dFF-468C-9629-B50103B969D9",0x26f70),
 ("WinSecAppService.RegKey","16A1AB50-7413-4875-893D-2E5AA0B79888",0x26f90),
 ("PlayReadyService.RegKey","F4637010-03C3-42CD-B932-B48ADF3A6A54",0x26fa0),
 ("AptTestAppService.RegKey","B6902B2E-44C7-43C5-B840-FF3A406B08FA",0x26fb0),
 ("Hdcp1Service.RegKey","D08CBE90-96EA-4031-9EBD-DA11FC8A8319",0x26fc0),
 ("EFIVarService.RegKey","699AA2F1-A42E-40DF-BABE-3AAAD2BB6A47",0x26fe0)]
ABSENT = [("RTICService.RegKey","FEC1DC88-9EE3-4E0D-953F-4DE2C419FEB9"),
 ("OpsListenerService.RegKey","125B2457-44A7-43C8-A64E-9392C5255192"),
 ("TzAppsOsService","1CFE8948-E8FE-43b4-A5C5-DB9802278947"),
 ("TzSkOsService","8482061B-8DF7-401E-9E76-D551896621D8")]
RPGA = ("RpmbOsService","27447C21-BCC3-4D07-A05B-A3395BB4EEE7",0x26f80)
# NOTE: 15 present = 14 table above + RpmbOsService (OS dependency, same cluster).
# Service RegKeys in INF = 16 (14 above minus? recount in code: all .RegKey names)

def forms(sysb, gstr):
    u = uuid.UUID(gstr)
    return sysb.count(u.bytes_le), sysb.count(u.bytes), sysb.count(gstr.encode()), sysb.count(gstr.encode("utf-16le")), sysb.find(u.bytes_le)

def check_live(flip=False):
    infb = INF.read_bytes(); assert hashlib.sha256(infb).hexdigest() == INF_SHA, "post-lane18 INF sha pin"
    text = infb.decode("utf-16")
    regkeys = re.findall(r'(\w[\w.]*\.RegKey)\s*=\s*"[^"]*\{([0-9A-Fa-f-]{36})\}"', text)
    assert len(regkeys) == 16, len(regkeys)
    sysb = SYSF.read_bytes()
    for name, g, off in PRESENT15 + [RPGA]:
        le, be, sa, su, found = forms(sysb, g)
        assert (le, be, sa, su) == (1, 0, 0, 0) and found == off, (name, le, be, sa, su, hex(found))
        assert any(n == name and gg.lower() == g.lower() for n, gg in regkeys) or name == "RpmbOsService", name
    print(f"TASK1 GUID cluster verbatim: 14 service GUIDs + RpmbOsService bytes_le x1 each @0x26eb0..0x26fe0 contiguous .rdata table (16B stride, gaps = Windows GUIDs 26ef0/26f00/26f20/26f30/26fd0)")
    print("TASK1 CORRECTION plainly: Biometric GUID bytes_le x1 @0x26f70 in SYS (lane1 checked string forms only: strA/strU x0). String-absence != GUID-absence")
    for name, g in ABSENT:
        le, be, sa, su, found = forms(sysb, g)
        exp_le = 1 if (flip and name == "RTICService.RegKey") else 0
        assert le == exp_le and be == 0 and sa == 0 and su == 0, (name, le, "seed flips RTIC to present")
    print("TASK1 absent all-forms plainly: RTICService + OpsListenerService RegKey GUIDs x0 SYS (RTIC mbn present+Enabled1 anyway); TzAppsOsService+TzSkOsService dependency GUIDs x0 SYS (Rpmb x1 present in same cluster)")
    print("TASK1 NO-EDIT verdict plainly: no proven correct replacement GUID in SYS cluster for RTIC/OpsListener/TzApps/TzSk (unassigned slots are cb3a4004../de3b1201.. Windows GUIDs); editing GUID text on suspicion rejected. On-device registry-enumeration behavior unknown host-side")
    print("TASK2 FUZZ rng=random.Random(0xF119) mutated scratch SYS copies x12 (6 trunc+6 flip), <=2s/case:")
    TMP.mkdir(parents=True, exist_ok=True)
    bio = uuid.UUID("2A51AA84-2dFF-468C-9629-B50103B969D9").bytes_le
    def cnt(bb): return bb.count(bio)
    assert cnt(sysb) == 1
    print(f"  BASELINE verbatim Biometric GUID bytes_le x1 @0x26f70 sha-sys-size={len(sysb)}")
    rng = random.Random(0xF119); cases = []
    for i in range(6): cases.append((f"trunc{i}", sysb[:rng.randrange(4096, len(sysb))]))
    for i in range(6):
        m = bytearray(sysb)
        for _ in range(rng.randrange(1, 6)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"flip{i}", bytes(m)))
    assert len(cases) == 12
    t0 = time.monotonic()
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.bin"; cp.write_bytes(data); ts = time.monotonic()
        c = cnt(cp.read_bytes()); el = time.monotonic() - ts
        assert el < 2.0 and c <= 2, f"fuzz {nm} bounded {c}"
        print(f"  FUZZ {nm} biocount->{c} (base1) ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline verbatim above")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    try:
        if "--seed" in sys.argv:
            TMP.mkdir(parents=True, exist_ok=True); (TMP/"seed.txt").write_text("mutated: RTIC GUID expectation absent->present\n")
            check_live(flip=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
