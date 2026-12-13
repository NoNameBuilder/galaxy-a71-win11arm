#!/usr/bin/env python3
"""FINGERPRINTLANE43 harness: QcTrEE7150.sys PE import census (read-only).
Parses PE32+ import directory live (RVA->section offset). Pins verbatim:
import RVA 0x2f208 size80; ntoskrnl.exe x50 names (set in code, order in
file), HAL.dll [KeGetCurrentIrql], WDFLDR.SYS x4 WdfVersion*; total 55.
Fuzz Random(0xF143) mutated scratch SYS copies <=2s/case, baseline verbatim.
Seed --seed flips ntoskrnl import count expectation 50->51 -> FAIL rc1.
Scratch tmp/phase-fingerprintlane43/ only, removed all modes. No compiling."""
import pathlib, random, shutil, struct, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp/phase-fingerprintlane43"
SYS = ROOT / "vendor/drivers/Drivers/SOC/TrEE/QcTrEE7150.sys"
VERDICT = "FINGERPRINTLANE43-SYS-IMPORTS55-NTOS50-HAL1-WDF4"
NTOS = ['RtlInitUnicodeString', 'ZwWriteFile', 'ZwQueryDirectoryFile', 'RtlInitAnsiString', 'ZwSetInformationFile',
 'ZwDeleteFile', 'ExAllocatePoolWithTag', 'ExFreePoolWithTag', 'ZwQueryInformationFile', 'ZwClose', 'ZwOpenFile',
 'RtlUnicodeStringToAnsiString', 'KeSetSystemAffinityThreadEx', 'KeRevertToUserAffinityThreadEx', 'RtlRandomEx',
 'MmGetPhysicalAddress', 'MmAllocateContiguousNodeMemory', 'MmFreeContiguousMemory', 'MmUnmapIoSpace', 'KeSetEvent',
 'ZwCreateFile', 'IoRegisterPlugPlayNotification', 'MmMapIoSpaceEx', 'KeInitializeEvent', 'KeWaitForSingleObject',
 'KeResetEvent', 'MmCopyMemory', '_vsnwprintf', 'DbgPrintEx', 'IoGetDriverDirectory', 'KeQuerySystemTimePrecise',
 'ExSystemTimeToLocalTime', 'KeInsertQueueDpc', 'KeInitializeDpc', 'IoReportInterruptActive', 'IoConnectInterruptEx',
 'MmGetSystemRoutineAddress', 'IoReportInterruptInactive', 'IoWMIRegistrationControl', 'KeGetCurrentThread', 'strcmp',
 'RtlAppendUnicodeToString', 'ZwReadFile', 'RtlCopyUnicodeString', 'RtlAnsiStringToUnicodeString', 'ZwEnumerateKey',
 'memcpy_s', 'IoUnregisterPlugPlayNotificationEx', 'RtlGUIDFromString', 'wcscmp']
WDF = ['WdfVersionBind', 'WdfVersionUnbind', 'WdfVersionBindClass', 'WdfVersionUnbindClass']

def imports(b):
    pe = struct.unpack_from("<I", b, 0x3C)[0]
    optsz = struct.unpack_from("<H", b, pe+20)[0]; nsec = struct.unpack_from("<H", b, pe+6)[0]
    imp_rva, imp_sz = struct.unpack_from("<II", b, pe+24+112+8)
    secs = []
    soff = pe + 24 + optsz
    for i in range(nsec):
        o = soff + i*40; vs, va, rs, rp = struct.unpack_from("<IIII", b, o+8); secs.append((va, vs, rp, rs))
    def r2o(r):
        for va, vs, rp, rs in secs:
            if va <= r < va + max(vs, rs): return rp + (r - va)
        return None
    out = {}; o = r2o(imp_rva)
    while True:
        oft, _ts, _fwd, nr, ft = struct.unpack_from("<IIIII", b, o)
        if not nr: break
        no = r2o(nr); dll = b[no:b.find(b"\x00", no)].decode(); th = r2o(oft or ft); ns = []
        while True:
            v, = struct.unpack_from("<Q", b, th)
            if not v: break
            assert not (v >> 63), "ordinal import unexpected"
            hn = r2o(v & 0x7FFFFFFF); ns.append(b[hn+2:b.find(b"\x00", hn+2)].decode()); th += 8
        out[dll] = ns; o += 20
    return imp_rva, imp_sz, out

def check_live(flip=False):
    b = SYS.read_bytes()
    rva, sz, imp = imports(b)
    assert rva == 0x2F208 and sz == 80, (hex(rva), sz)
    exp_n = 51 if flip else 50
    assert len(imp.get("ntoskrnl.exe", [])) == exp_n and imp["ntoskrnl.exe"] == NTOS, (len(imp.get("ntoskrnl.exe", [])), "seed flips ntoskrnl count to 51")
    assert imp["HAL.dll"] == ["KeGetCurrentIrql"] and imp["WDFLDR.SYS"] == WDF
    assert set(imp) == {"ntoskrnl.exe", "HAL.dll", "WDFLDR.SYS"}
    total = sum(len(v) for v in imp.values())
    print(f"TASK1 SYS imports verbatim: RVA0x2f208 sz80; ntoskrnl.exe x50 {NTOS[:3]}...; HAL.dll [KeGetCurrentIrql]; WDFLDR.SYS x4 {WDF}; total {total}")
    print("TASK1 plainly: driver is WDF-bound (WdfVersionBind family) + MmMapIoSpaceEx/IoConnectInterruptEx HAL-facing; no WinBio/WDF biometric class imports (lane37 consistent)")
    print("TASK2 FUZZ rng=random.Random(0xF143) mutated scratch SYS copies x12 (6 trunc+6 flip), <=2s/case:")
    TMP.mkdir(parents=True, exist_ok=True)
    def cnt(bb): return bb.count(b"ntoskrnl.exe"), bb.count(b"WdfVersionBind")
    assert cnt(b) == (1, 2), cnt(b)
    print("  BASELINE verbatim SYS ntoskrnl.exe x1 WdfVersionBind-substring x2")
    rng = random.Random(0xF143); cases = []
    for i in range(6): cases.append((f"trunc{i}", b[:rng.randrange(65536, len(b))]))
    for i in range(6):
        mm = bytearray(b)
        for _ in range(rng.randrange(1, 6)): mm[rng.randrange(len(mm))] ^= rng.randrange(1, 256)
        cases.append((f"flip{i}", bytes(mm)))
    assert len(cases) == 12
    t0 = time.monotonic()
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.bin"; cp.write_bytes(data); ts = time.monotonic()
        c = cnt(cp.read_bytes()); el = time.monotonic() - ts
        assert el < 2.0 and c[0] <= 3 and c[1] <= 6, f"fuzz {nm} bounded {c}"
        print(f"  FUZZ {nm} len={len(data)} ntos->{c[0]} wdfbind->{c[1]} (base(1,2)) ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline verbatim above")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    try:
        if "--seed" in sys.argv:
            TMP.mkdir(parents=True, exist_ok=True); (TMP/"seed.txt").write_text("mutated: ntoskrnl import count expectation 50->51\n")
            check_live(flip=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
