#!/usr/bin/env python3
"""BLUETOOTHLANE237 harness: sys import-name census pinned + fuzz (stdlib).

Live explore run once outside fuzz (logs/phase-bluetoothlane237-live.log); harness parses
sys imports live. Seed: --seed flips ntoskrnl-count pin 90->91 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane237/ only, removed all modes. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, struct, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane237"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE237-IMPORTS95-WDF-ZW-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
NTOS = ['ZwWriteFile','KeReleaseSpinLock','_snprintf_s','KeSetEvent','strncmp','RtlInitAnsiString','KeClearEvent','strnlen',
        'KeWaitForSingleObject','DbgPrint','ZwClose','ExpInterlockedPopEntrySList','ObfDereferenceObject',
        'ExpInterlockedPushEntrySList','PsCreateSystemThread','KeInitializeSpinLock','ExQueryDepthSList','ObReferenceObjectByHandle',
        'KeInitializeEvent','PsTerminateSystemThread','RtlCopyUnicodeString','wcsstr','KeInitializeMutex','KeReleaseMutex',
        '_vsnwprintf','IoQueryFullDriverPath','ExDeleteNPagedLookasideList','_wsplitpath_s','RtlInitUnicodeString',
        'ExInitializeNPagedLookasideList','MmGetSystemRoutineAddress','IoWMIRegistrationControl','IofCompleteRequest',
        'ExEventObjectType','ZwQueryInformationFile','RtlCompareMemory','__C_specific_handler','MmAllocatePagesForMdlEx',
        'KeReadStateEvent','RtlWriteRegistryValue','KeBugCheck','RtlAppendUnicodeToString','RtlRandomEx','MmGetPhysicalAddress',
        'strcpy_s','IoUnregisterPlugPlayNotificationEx','IoRegisterPlugPlayNotification','RtlIsNtDdiVersionAvailable',
        'MmFreePagesFromMdl','ExFreePoolWithTag','MmUnmapLockedPages','MmMapLockedPagesSpecifyCache','IoGetDeviceInterfaces',
        'memmove_s','wcsncpy_s','KeWaitForMultipleObjects','MmFreeContiguousMemory','MmAllocateContiguousMemorySpecifyCache',
        'KeResetEvent','KeGetCurrentThread','KeSetPriorityThread','RtlTimeToTimeFields','_vsnprintf_s','ExSystemTimeToLocalTime',
        'ZwQueryKey','ZwQueryValueKey','ZwOpenKey','ExAllocatePoolWithTag','wcsncmp','EtwWriteTransfer','IoAllocateWorkItem',
        'IoUnregisterPlugPlayNotification','IoFreeIrp','IoGetDeviceObjectPointer','EtwUnregister','ObfReferenceObject',
        'IoAllocateIrp','IoFreeWorkItem','EtwRegister','IofCallDriver','IoQueueWorkItem','ExFreePool','KeQuerySystemTimePrecise',
        'RtlFreeUnicodeString','ZwCreateFile','memcpy_s','KeAcquireSpinLockRaiseToDpc','RtlAnsiStringToUnicodeString',
        'ZwReadFile','KeDelayExecutionThread']
HAL = ['KeGetCurrentIrql']
WDF = ['WdfVersionBind', 'WdfVersionUnbind', 'WdfVersionUnbindClass', 'WdfVersionBindClass']
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}"); NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(d):
    n = set(NAME_RE.findall(d.decode("latin1")))
    for m in U16_RE.finditer(d): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {x for x in n if isinstance(x, str) and "." in x}
def parse_imports(d):
    if d[:2] != b"MZ": raise ValueError("no MZ")
    pe = struct.unpack_from("<I", d, 0x3c)[0]
    if d[pe:pe+4] != b"PE\x00\x00": raise ValueError("no PE")
    optsz = struct.unpack_from("<H", d, pe+20)[0]; nsec = struct.unpack_from("<H", d, pe+6)[0]
    opt = pe + 24; secs = []; so = opt + optsz
    for i in range(nsec):
        e = d[so+i*40:so+(i+1)*40]
        vsz, va, rsz, rptr = struct.unpack_from("<IIII", e, 8)
        secs.append((va, vsz, rptr, rsz))
    def o2(rva):
        for va, vsz, rptr, rsz in secs:
            if va <= rva < va + max(vsz, rsz): return rptr + (rva - va)
        raise ValueError("rva")
    imp = struct.unpack_from("<I", d, opt+112+8)[0]; off = o2(imp); out = {}
    while True:
        oft, _, _, nrva, ft = struct.unpack_from("<IIIII", d, off)
        if oft == 0 and nrva == 0 and ft == 0: break
        no = o2(nrva); dll = d[no:d.index(b"\x00", no)].decode()
        to = o2(oft or ft); names = []
        while True:
            v = struct.unpack_from("<Q", d, to)[0]
            if v == 0: break
            if v & (1 << 63): names.append(f"ORD{v & 0xffff}")
            else:
                ho = o2(v & 0x7fffffff); names.append(d[ho+2:d.index(b"\x00", ho+2)].decode())
            to += 8
        out[dll] = names; off += 20
    return out

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    sd = SYS.read_bytes()
    assert sorted(census(sd)) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    imp = parse_imports(sd)
    exp_n = 91 if flip_first else 90
    assert len(imp['ntoskrnl.exe']) == exp_n, f"ntoskrnl imports {exp_n} (baseline 90; seed flips)"
    assert imp['ntoskrnl.exe'] == NTOS and imp['HAL.dll'] == HAL and imp['WDFLDR.SYS'] == WDF
    print(f"TASK2 imports verbatim ntoskrnl.exe x{len(NTOS)} HAL.dll {HAL} WDFLDR.SYS {WDF} total={len(NTOS)+1+4}")
    print("TASK3 notable: ZwCreateFile/ZwReadFile/ZwWriteFile (kernel file IO to firmware), EtwRegister/Unregister/WriteTransfer, IoWMIRegistrationControl, MmAllocateContiguousMemorySpecifyCache, WDF version bind x4; no SerCx/UART imports (WDF class via BindClass)")
    print("TASK4 FUZZ rng=random.Random(0xB237) mutated sys x12 <=2s/case (census + import parse):")
    rng = random.Random(0xB237); cases = []
    hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), rng.choice(["census", "imports"])))
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"sysrand-flip{i}", bytes(m), "imports" if i % 2 else "census"))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        if kind == "census": c = census(raw)
        else:
            try: c = parse_imports(raw)
            except Exception: c = {}
        el = time.monotonic() - ts
        assert el < 2.0 and len(c) <= 200
        print(f"  FUZZ {nm} len={len(data)} kind={kind} census->{len(c)} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/imports95 verbatim")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: ntoskrnl pin 90->91\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
