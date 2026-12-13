#!/usr/bin/env python3
"""FINGERPRINTLANE7 harness: QcTrEE7150.sys PE header/imports/version-resource +
QcTrEE7150.cat PKCS7 catalog census (member names, OSAtt, HWID qcom0576 mismatch).
Stdlib struct/re PE parse. Fuzz Random(0xF107) mutated scratch SYS+CAT <=2s/case,
baseline verbatim. Seed --seed flips import-DLL expectation 3->4 -> FAIL rc1.
Scratch tmp/phase-fingerprint7/ only, removed all modes. No audit doc."""
import hashlib, pathlib, random, re, shutil, struct, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp/phase-fingerprint7"
SYS = ROOT / "vendor/drivers/Drivers/SOC/TrEE/QcTrEE7150.sys"
CAT = ROOT / "vendor/drivers/Drivers/SOC/TrEE/QcTrEE7150.cat"
VERDICT = "FINGERPRINTLANE7-PE-ARM64-IMPORTS3-CAT-HWID-QCOM0576-MISMATCH-FUZZ12"
SYS_SHA, SYS_SIZE = "12a5fdbd28f68aa8f801db4a90a56b21446008570b6b95410f5bb7eb611e4ded", 194336
SECTIONS = [("TREE_ASM",0x1000,0xd8,0x400,0x200),("TREE_CAC",0x2000,0xc0,0x600,0x200),
 (".text",0x3000,0x25b4b,0x800,0x25c00),(".rdata",0x29000,0x1950,0x26400,0x1a00),
 (".data",0x2b000,0x1460,0x27e00,0x800),(".pdata",0x2d000,0x7c8,0x28600,0x800),
 ( "PAGE",0x2e000,0x66c,0x28e00,0x800),("INIT",0x2f000,0x8f6,0x29600,0xa00),
 (".rsrc",0x30000,0x408,0x2a000,0x600),(".reloc",0x31000,0x1ac,0x2a600,0x200)]
IMPORTS = ["ntoskrnl.exe", "HAL.dll", "WDFLDR.SYS"]
CAT_MEMBERS = {"hdcpsrm.mbn":2,"rtic.mbn":2,"hdcp1.mbn":2,"qctree8150.sys":2,"fingerpr.mbn":2,"hdcp2p2.mbn":2,"qctree8150.inf":2}

def sha(b): return hashlib.sha256(b).hexdigest()
def parse_pe(b):
    eo = struct.unpack_from("<I", b, 0x3c)[0]
    assert b[eo:eo+4] == b"PE\0\0"
    mach, nsec, ts, _, _, optsz, chars = struct.unpack_from("<HHIIIHH", b, eo+4)
    opt = eo+24; magic = struct.unpack_from("<H", b, opt)[0]
    dd = opt + (112 if magic == 0x20b else 96)
    imp_rva = struct.unpack_from("<I", b, dd+8)[0]
    secs = []
    so = opt+optsz
    for i in range(nsec):
        nm = b[so+i*40:so+i*40+8].rstrip(b"\0").decode(errors="replace")
        vs, va, rs, rp = struct.unpack_from("<IIII", b, so+i*40+8)
        secs.append((nm, va, vs, rp, rs))
    def r2o(rva):
        for nm, va, vs, rp, rs in secs:
            if va <= rva < va+max(vs, rs): return rp+(rva-va)
    dlls = []; off = r2o(imp_rva); i = 0
    while True:
        oft, _, _, nrva, ft = struct.unpack_from("<IIIII", b, off+i*20)
        if oft == nrva == ft == 0: break
        no = r2o(nrva); dlls.append(b[no:b.index(b"\0", no)].decode()); i += 1
    return mach, nsec, ts, chars, secs, dlls
def cat_runs(b):
    return [m.group().decode("utf-16le", errors="ignore") for m in re.finditer(rb"(?:[ -~]\x00){4,}", b)]

def check_live(flip=False):
    sb = SYS.read_bytes(); cb = CAT.read_bytes()
    assert len(sb) == SYS_SIZE and sha(sb) == SYS_SHA
    mach, nsec, ts, chars, secs, dlls = parse_pe(sb)
    assert (mach, nsec, ts) == (0xAA64, 10, 1750649340), (hex(mach), nsec, ts)
    assert secs == SECTIONS, secs
    exp_i = 4 if flip else 3
    assert len(dlls) == exp_i and dlls == IMPORTS, f"imports {dlls} baseline3 (seed flips)"
    print(f"TASK1 SYS PE ARM64(0xAA64) nsec10 ts1750649340(2025-06-23Z) sections verbatim {[(n,hex(v)) for n,v,_,_,_ in SECTIONS]}")
    print(f"TASK1 IMPORTS x3 verbatim {IMPORTS} (ntoskrnl/HAL/WDFLDR only; no WinBio/bio dll plainly)")
    rsrc = sb[0x2a000:0x2a600].decode("utf-16le", errors="ignore")
    for s in ["Qualcomm Technologies, Inc.", "Qualcomm Trusted Execution Environment", "1.0.2160.0000", "QcTrEE8180.sys", "VS_VERSION_INFO"]:
        assert s in rsrc, s
    print("TASK1 VERSION verbatim: CompanyName=Qualcomm Technologies, Inc. | FileDescription=Qualcomm Trusted Execution Environment | File/ProductVersion=1.0.2160.0000 (=INF DriverVer) | InternalName/OriginalFilename=QcTrEE8180.sys (8180 name mismatch vs file 7150, plainly)")
    assert len(cb) == 11036 and cb[:4].hex() == "30822b18", (len(cb), cb[:4].hex())
    S = cat_runs(cb); C = Counter(S)
    for k, v in CAT_MEMBERS.items(): assert C[k] == v, (k, C[k])
    assert C["OSAtt"] == 14 and C["2:6.3,2:10.0"] == 14 and C["HWID"] == 1 and C["acpi\\qcom0576"] == 1, C
    assert C["_v63_ARM,_v100_ARM64_RS3"] == 1
    print(f"TASK2 CAT PKCS7(S SEQUENCE 11036B head 30822b18) U-run census: members x2 each {CAT_MEMBERS}; OSAtt x14 '2:6.3,2:10.0' x14; '_v63_ARM,_v100_ARM64_RS3' x1; HWID=acpi\\qcom0576 x1 plainly (CAT HWID qcom0576 != INF ACPI\\QCOM1476 - mismatch plainly flagged, lane4 merged9 uses QCOM1476)")
    print("TASK2 CAT member-name mismatch plainly: cat names qctree8150.sys/.inf (8150) vs on-disk QcTrEE7150.sys/.inf (7150); fingerpr.mbn x2 in CAT")
    d = CAT.parent
    for p in sorted(d.iterdir()):
        if p.is_file():
            assert cb.count(hashlib.sha256(p.read_bytes()).digest()) == 0, p.name
    print("TASK2 plain sha256(file) digests x0 for all 8 TrEE-dir files inside CAT plainly (catalog hash is over SPC/attribute-encoded content, not raw file bytes - not a validity verdict)")
    print("TASK3 FUZZ rng=random.Random(0xF107) mutated scratch SYS+CAT x12 (3 trunc+3 flip each), <=2s/case:")
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(0xF107); cases = []
    for nm, data in [("sys", sb), ("cat", cb)]:
        for i in range(3): cases.append((f"{nm}-trunc{i}", data[:rng.randrange(512, len(data))]))
        for i in range(3):
            m = bytearray(data)
            for _ in range(rng.randrange(1, 5)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
            cases.append((f"{nm}-flip{i}", bytes(m)))
    assert len(cases) == 12
    print(f"  BASELINE verbatim imports3 sections10 cat-members7x2 HWID-qcom0576x1 sha={SYS_SHA[:8]}")
    t0 = time.monotonic()
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.bin"; cp.write_bytes(data); ts2 = time.monotonic()
        try:
            if nm.startswith("sys"): c = len(parse_pe(cp.read_bytes())[5])
            else: c = sum(1 for s in cat_runs(cp.read_bytes()) if s == "fingerpr.mbn")
        except Exception:
            c = -1
        el = time.monotonic() - ts2
        assert el < 2.0, f"fuzz {nm} slow"
        print(f"  FUZZ {nm} len={len(data)} count->{c} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline verbatim above")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    try:
        if "--seed" in sys.argv:
            TMP.mkdir(parents=True, exist_ok=True); (TMP/"seed.txt").write_text("mutated: import expectation 3->4\n")
            check_live(flip=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
