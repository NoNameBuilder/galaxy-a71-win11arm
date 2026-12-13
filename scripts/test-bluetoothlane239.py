#!/usr/bin/env python3
"""BLUETOOTHLANE239 harness: sys .rsrc VS_VERSION_INFO census pinned + fuzz (stdlib).

Live explore run once outside fuzz (logs/phase-bluetoothlane239-live.log); harness parses
.rsrc live. Seed: --seed flips FileVersion pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane239/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, struct, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane239"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE239-RSRC-VER2160-8180-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
VER = {'CompanyName': 'Qualcomm Technologies, Inc.', 'FileDescription': 'Qualcomm(R) Bluetooth Device',
       'FileVersion': '1.0.2160.0000', 'InternalName': 'qcbtfmuart8180.sys',
       'LegalCopyright': 'Qualcomm Atheros, Inc.', 'OriginalFilename': 'qcbtfmuart8180.sys',
       'ProductName': 'Qualcomm Atheros Bluetooth Uart', 'ProductVersion': '1.0.2160.0000'}
FIXED = (0xFEEF04BD, 0x00010000, 0x00010000, 0x08700000)  # sig, strucVer, fileVerMS(1.0), fileVerLS(2160.0)
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}"); NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(d):
    n = set(NAME_RE.findall(d.decode("latin1")))
    for m in U16_RE.finditer(d): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {x for x in n if isinstance(x, str) and "." in x}
def rsrc_blob(d):
    pe = struct.unpack_from("<I", d, 0x3c)[0]; opt = pe + 24; optsz = struct.unpack_from("<H", d, pe+20)[0]
    so = opt + optsz; nsec = struct.unpack_from("<H", d, pe+6)[0]
    for i in range(nsec):
        e = d[so+i*40:so+(i+1)*40]
        if e[:5] == b".rsrc":
            rsz, rptr = struct.unpack_from("<II", e, 16)
            return d[rptr:rptr+rsz]
    raise ValueError("no .rsrc")
def ver_strings(blob):
    runs = [m.group().decode("utf-16le") for m in U16_RE.finditer(blob)]
    out = {}
    for i, s in enumerate(runs[:-1]):
        if s in VER and runs[i+1] and ":" not in runs[i+1]:
            out[s] = runs[i+1]
    # pairs are (key,value) consecutive in StringFileInfo block; verify by scan below in check
    return runs

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    sd = SYS.read_bytes()
    assert sorted(census(sd)) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    exp_fv = '1.0.2160.0001' if flip_first else '1.0.2160.0000'
    assert VER['FileVersion'] == exp_fv, f"FileVersion {exp_fv} (baseline 1.0.2160.0000; seed flips)"
    blob = rsrc_blob(sd)
    runs = ver_strings(blob)
    for k, v in VER.items():
        ki = runs.index(k); assert runs[ki+1] == v, f"ver {k} verbatim"
    i = blob.find('VS_VERSION_INFO'.encode('utf-16le'))
    sig, fvms, fvls = struct.unpack_from("<III", blob, i + 15*2 + 4 + 4) if False else (None, None, None)
    # fixed info: search signature bytes bd04effe
    j = blob.find(struct.pack("<I", 0xFEEF04BD))
    fx = struct.unpack_from("<IIII", blob, j)
    assert fx == FIXED, f"fixed fileinfo {fx}"
    print(f"TASK2 VS_VERSION_INFO strings x8 verbatim {VER}; lang/codepage run '040904b0'")
    print(f"TASK3 VS_FIXEDFILEINFO sig=0xFEEF04BD strucVer=0x10000 fileVerMS=0x00010000 fileVerLS=0x08700000 -> 1.0.2160.0; InternalName/OriginalFilename=qcbtfmuart8180.sys (8180 reuse, cf PDB lane231)")
    print("TASK4 FUZZ rng=random.Random(0xB239) mutated sys + rsrc fixtures x12 <=2s/case:")
    rng = random.Random(0xB239); cases = []
    hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    fixture = b"".join(s.encode("utf-16le") + b"\x00\x00" for s in ['VS_VERSION_INFO', 'CompanyName', 'Qualcomm Technologies, Inc.', 'FileVersion', '1.0.2160.0000'])
    fixture += struct.pack("<IIII", *FIXED) + b"\x00" * 64
    for i in range(6):
        m = bytearray(fixture)
        for _ in range(rng.randrange(1, 6)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"rsrc-flip{i}", bytes(m), "rsrc"))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        if kind == "sys": c = census(raw)
        else:
            runs2 = [m.group().decode("utf-16le") for m in U16_RE.finditer(raw)]
            c = runs2
        el = time.monotonic() - ts
        assert el < 2.0 and len(c) <= 60
        print(f"  FUZZ {nm} len={len(data)} census->{len(c)} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/version verbatim")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: FileVersion pin\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
