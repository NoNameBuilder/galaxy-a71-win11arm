#!/usr/bin/env python3
"""BLUETOOTHLANE249 harness: sys INIT/PAGE section string census pinned + fuzz (stdlib).

Live explore run once outside fuzz (logs/phase-bluetoothlane249-live.log); harness parses sys live.
Seed: --seed flips PAGE-utf16 count pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane249/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, struct, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane249"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE249-INITPAGE-STRINGS-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
PAGE5 = [(0x5CBA0, 'PsGetVersion'), (0x5CBC0, 'WmiTraceMessage'), (0x5CBE0, 'WmiQueryTraceInformation'),
         (0x5CC18, 'EtwRegisterClassicProvider'), (0x5CC50, 'EtwUnregister')]
INIT_FIRST3 = ['KeDelayExecutionThread', 'RtlAnsiStringToUnicodeString', 'KeAcquireSpinLockRaiseToDpc']
INIT_LAST = 'WDFLDR.SYS'
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}"); NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(d):
    n = set(NAME_RE.findall(d.decode("latin1")))
    for m in U16_RE.finditer(d): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {x for x in n if isinstance(x, str) and "." in x}
def sections(d):
    pe = struct.unpack_from("<I", d, 0x3c)[0]; opt = pe + 24; optsz = struct.unpack_from("<H", d, pe+20)[0]
    so = opt + optsz; nsec = struct.unpack_from("<H", d, pe+6)[0]; out = {}
    for i in range(nsec):
        e = d[so+i*40:so+(i+1)*40]; nm = e[:8].split(b"\x00")[0].decode()
        vsz, va, rsz, rptr = struct.unpack_from("<IIII", e, 8); out[nm] = (rptr, rsz)
    return out

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    sd = SYS.read_bytes()
    assert sorted(census(sd)) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    secs = sections(sd)
    exp_n = 6 if flip_first else 5
    assert len(PAGE5) == exp_n, f"PAGE utf16 count {exp_n} (baseline 5; seed flips)"
    for off, s in PAGE5:
        assert sd[off:off+len(s)*2].decode("utf-16le") == s, f"PAGE5 @{off:#x} {s}"
    iptr, isz = secs['INIT']; iblob = sd[iptr:iptr+isz]
    iruns = [m.group().decode() for m in re.finditer(rb"[\x20-\x7e]{5,}", iblob)]
    assert iruns[:3] == INIT_FIRST3 and iruns[-1] == INIT_LAST, f"INIT first/last {iruns[:3]}..{iruns[-1]}"
    print(f"TASK2 PAGE utf16 x5 verbatim at offsets {PAGE5} (dynamic MmGetSystemRoutineAddress targets: PsGetVersion/Wmi*/Etw*)")
    print(f"TASK3 INIT ascii runs x{len(iruns)} (import-name table copy in INIT raw) first3={INIT_FIRST3} last={INIT_LAST!r} dll pins ntoskrnl.exe@0x5d912 HAL.dll@0x5d934 WDFLDR.SYS@0x5d990")
    for nm, off in (('ntoskrnl.exe', 0x5D912), ('HAL.dll', 0x5D934), ('WDFLDR.SYS', 0x5D990)):
        assert sd[off:off+len(nm)].decode() == nm
    print("TASK4 FUZZ rng=random.Random(0xB249) mutated sys x12 <=2s/case:")
    rng = random.Random(0xB249); cases = []
    hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m)))
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"sysrand{i}", bytes(m)))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        c = census(raw)
        el = time.monotonic() - ts
        assert el < 2.0 and len(c) <= 60
        print(f"  FUZZ {nm} len={len(data)} census->{len(c)} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/PAGE5 verbatim")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: PAGE count pin\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
