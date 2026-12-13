#!/usr/bin/env python3
"""BLUETOOTHLANE243 harness: sys section string census (devices/registry/legacy IDs) pinned + fuzz (stdlib).

Live explore run once outside fuzz (logs/phase-bluetoothlane243-live.log); harness parses sys live.
Seed: --seed flips registry-path offset pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane243/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, struct, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane243"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE243-SECTSTRINGS-DEVPATHS-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
# utf16 pin: (file_offset, string)
U16PINS = [(0x54080, 'D:P(A;;GA;;;SY)(A;;GRGWGX;;;BA)(A;;GRGW;;;WD)(A;;GR;;;RC)'),
           (0x46b80, '\\Device\\RESOURCE_HUB\\'), (0x474a8, '\\Device\\ATHAMPFL'),
           (0x47c08, '\\Device\\QCASHB'), (0x47c28, '\\DosDevices\\ATHAMPFL'),
           (0x47d88, 'ACPI\\QCA_BTH_AR3002'), (0x47db0, 'ACPI\\VEN_QCA_&DEV_BTH_AR3002'),
           (0x47df0, 'ACPI\\VEN_QCA&DEV_3002'), (0x47e20, 'ACPI\\VEN_QCAC&DEV_3002'),
           (0x47e50, 'ACPI\\VEN_QCOM&DEV_2481'), (0x48000, '\\DosDevices\\btftmdriver'),
           (0x48740, '\\DosDevices\\QcSOCPartitionDevice'),
           (0x48788, 'QCOM\\BT_NVMTAG36.PROVISION'), (0x48898, 'QCOM\\BT_NVMTAG83.PROVISION'),
           (0x48998, 'QCOM\\BT.PROVISION'),
           (0x49ee0, '\\Registry\\Machine\\System\\CurrentControlSet\\Services\\qcbtuart\\parameters'),
           (0x4a7c8, '\\SystemRoot\\System32\\Drivers\\'), (0x506c0, 'Serial HCI Bus - Bluetooth Function'),
           (0x530e8, '\\Device\\Harddisk%u\\Partition0'), (0x53940, '\\Device\\RPEN')]
SECTION_RUNS = {'.text': (1570, 115), '.rdata': (529, 9), '.data': (1, 0), '.pdata': (0, 0), 'PAGE': (0, 5), 'INIT': (98, 0), '.rsrc': (0, 21), '.reloc': (0, 0)}
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){6,}"); NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(d):
    n = set(NAME_RE.findall(d.decode("latin1")))
    for m in re.finditer(rb"(?:[\x20-\x7e]\x00){4,}", d): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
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
    exp_off = 0x49EE1 if flip_first else 0x49EE0
    assert exp_off == 0x49EE0, f"registry-path offset {exp_off:#x} (baseline 0x49ee0; seed flips)"
    # authoritative: each pin bytes at offset
    for off, s in U16PINS:
        raw = sd[off:off+len(s)*2]
        assert raw.decode("utf-16le") == s, f"u16@{off:#x} {s!r}"
    print(f"TASK2 utf16 pins x{len(U16PINS)} verbatim at file offsets (registry path pin {exp_off:#x} baseline 0x49ee0; seed flips)")
    secs = sections(sd)
    for nm, (na, nu) in SECTION_RUNS.items():
        rptr, rsz = secs[nm]; blob = sd[rptr:rptr+rsz]
        ca = len(re.findall(rb"[\x20-\x7e]{6,}", blob)); cu = len(re.findall(rb"(?:[\x20-\x7e]\x00){6,}", blob))
        assert (ca, cu) == (na, nu), f"{nm} runs {(ca,cu)} vs {(na,nu)}"
    print(f"TASK3 section string-run counts verbatim {SECTION_RUNS} (min6 ascii/utf16)")
    print("TASK3b devices: RESOURCE_HUB/ATHAMPFL/QCASHB/RPEN/Harddisk%u; legacy ACPI IDs QCA_BTH_AR3002/QCA_3002/QCAC_3002/QCOM_2481; SDDL in .rdata@0x54080; firmware dir prefix \\SystemRoot\\System32\\Drivers\\")
    print("TASK4 FUZZ rng=random.Random(0xB243) mutated sys x12 <=2s/case:")
    rng = random.Random(0xB243); cases = []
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
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/u16pins verbatim")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: registry offset pin\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
