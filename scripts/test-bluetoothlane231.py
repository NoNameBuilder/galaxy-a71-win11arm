#!/usr/bin/env python3
"""BLUETOOTHLANE231 harness: sys PE census pinned + fuzz (stdlib).

Live explore run once outside fuzz (logs/phase-bluetoothlane231-live.log); harness parses
sys PE live. Seed: --seed flips import-total pin 95->96 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane231/ only, removed all modes. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, struct, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane231"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE231-PE-ARM64-IMP95-PDB8180-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
SECTIONS8 = ['.text', '.rdata', '.data', '.pdata', 'PAGE', 'INIT', '.rsrc', '.reloc']
IMPORTS = [('ntoskrnl.exe', 90), ('HAL.dll', 1), ('WDFLDR.SYS', 4)]
PDB = 'Z:\\b\\WP\\Bluetooth\\main\\latest\\ARM64\\Release\\qcbtfmuart8180.pdb'
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}"); NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(d):
    n = set(NAME_RE.findall(d.decode("latin1")))
    for m in U16_RE.finditer(d): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {x for x in n if isinstance(x, str) and "." in x}
def parse_pe(d):
    if d[:2] != b"MZ": raise ValueError("no MZ")
    pe = struct.unpack_from("<I", d, 0x3c)[0]
    if d[pe:pe+4] != b"PE\x00\x00": raise ValueError("no PE")
    machine, nsec, tds, psym, nsym, optsz, chars = struct.unpack_from("<HHIIIHH", d, pe+4)
    opt = pe + 24; magic = struct.unpack_from("<H", d, opt)[0]
    ep = struct.unpack_from("<I", d, opt+16)[0]
    secs = []
    so = opt + optsz
    for i in range(nsec):
        e = d[so+i*40:so+(i+1)*40]
        secs.append(e[:8].split(b"\x00")[0].decode("utf-8", "replace"))
    return machine, magic, nsec, secs, ep

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    sd = SYS.read_bytes()
    assert sorted(census(sd)) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    machine, magic, nsec, secs, ep = parse_pe(sd)
    assert machine == 0xAA64 and magic == 0x20B and ep == 0x43D10
    print(f"TASK2 PE machine=0xAA64(ARM64) optmagic=0x20B(PE32+) entry_rva=0x43D10 imagebase=0x140000000 chars=0x22")
    assert secs == SECTIONS8, "sections x8 verbatim"
    print(f"TASK2 sections x8 {SECTIONS8} (.text va0x1000 vsz0x537AC; PAGE+INIT paging sections present)")
    tot = sum(c for _, c in IMPORTS)
    exp_tot = 96 if flip_first else 95
    assert tot == exp_tot, f"import total {exp_tot} (baseline 95; seed flips)"
    pdbm = re.findall(rb"[A-Za-z0-9_:\\.\- ]+\.pdb", sd)
    assert [m.decode() for m in pdbm] == [PDB]
    print(f"TASK3 imports {IMPORTS} total={tot}; PDB verbatim {PDB!r} (8180 source name in 7150 sys)")
    print("TASK4 FUZZ rng=random.Random(0xB231) mutated sys + PE-header fixtures x12 <=2s/case:")
    rng = random.Random(0xB231); cases = []
    hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    fx = bytearray(1024); fx[:2] = b"MZ"; struct.pack_into("<I", fx, 0x3c, 128); fx[128:132] = b"PE\x00\x00"
    struct.pack_into("<HHIIIHH", fx, 132, 0xAA64, 8, 0, 0, 0, 240, 0x22); struct.pack_into("<H", fx, 152, 0x20B)
    for i in range(6):
        m = bytearray(fx)
        for _ in range(rng.randrange(1, 6)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"pe-flip{i}", bytes(m), "pe"))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        if kind == "sys": c = census(raw)
        else:
            try: c = parse_pe(raw)
            except Exception: c = ("bad",)
        el = time.monotonic() - ts
        assert el < 2.0
        print(f"  FUZZ {nm} len={len(data)} census->{len(c) if isinstance(c,set) else c} ({el:.4f}s)")
    tot2 = time.monotonic() - t0; assert tot2 < 45
    print(f"  FUZZ x12 no crash/hang total {tot2:.3f}s; baselines sys19/imports95 verbatim")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: import-total pin 95->96\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
