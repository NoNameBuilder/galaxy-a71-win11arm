#!/usr/bin/env python3
"""BOOTLANE2 harness: live img/FD sha+size, FD string census, FV/FFS module
sizes (parser pattern reused from scripts/test-fd2bin1.py:81-131), timer
source lines. Stdlib only. --seed flips TimerFreq byte in scratch FD copy."""
import argparse, hashlib, lzma, pathlib, shutil, struct, sys, uuid, zlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-bootlane2"
AUDIT = ROOT / "BOOTLANE2-AUDIT.md"
STRINGS = [b"ArmArchTimerLib.c", b"TimerFreq", b"DXE Heap", b"DXE Heap Upper",
           b"DRAM Above Kernel", b"DRAM Above Payload"]
FV_GUID = uuid.UUID("9E21FD93-9C72-4C15-8C4B-E77F1DB2D792")
SEC_GUID = "9AFFB503-E643-4141-8B90-17E8588B1D35"
# tag, img, img_size, img_sha, fd_sha, inner_ffscount, SEC_FFS, SEC_TE, DXE_FFS, DXE_PE, DISP_FFS, DISP_PE, DISP_DEPEX
IMGS = [
 ("orig", "out/Mu-hakios-orig.img", 1488896, "82aad9fb61a666f9bed2690724eaacd032bdd5ae4c9c18706e9c2db8dfb07188", "b908c66581218b2f500acc383b9b5a4d24cb557e60a9db745a8bd97f1ceec721", 92, 360376, 360104, 189488, 189440, 323770, 323584, 126),
 ("fd2", "out/Mu-a71-boot-bisect.img", 1517568, "c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82", "0c30ac8a31ef3a4b5460fd7c67fec76bea1ac57c1745c0d3abbe377d40a0c82f", 94, 495544, 495272, 214576, 214528, 323806, 323584, 162),
 ("fd16", "out/Mu-a71-boot16-fd16.img", 1564672, "daf48e92b02f971b05ef127f0d384d13c80e126b0bbb2a70f33b186bc7dc398a", "1b12a6d27987ad483dff83df5a90605fbdcc35f3ae3d22e5251b506e6e6fe36d", 97, 499640, 499368, 216112, 216064, 323806, 323584, 162),
 ("fd17", "out/Mu-hakios-fd17.img", 1564672, "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56", "1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c", 97, 499640, 499368, 216112, 216064, 323770, 323584, 126),
 ("fd18", "out/Mu-hakios-fd18.img", 1564672, "981321046441cc57396c9d7c8743e624c9aba139efef1b8a871b74a6b46e4a41", "e272a56637199fcdaab01320cd7f1da1f3d298661721479dcbcf9b95d83f97d4", 97, 499640, 499368, 216112, 216064, 323770, 323584, 126),
]
# FD-scope census: count, first3 offsets (hex)
CENSUS_HEAD = [0x9510, 0xa10a, 0xb340]; CENSUS_HEAD_K = [0xb148]
CENSUS_FD2_HEAP = [0xa810, 0xb432, 0xc340]
CENSUS_LATE_HEAP = [0xa810, 0xb432, 0xc850]
CENSUS_LATE_K = [0xc148, 0xc1d8, 0xc2b0]; CENSUS_LATE_P = [0xc460, 0xc4f0]
CENSUS = {
 "orig": {b"ArmArchTimerLib.c": (0, []), b"TimerFreq": (0, []), b"DXE Heap": (3, CENSUS_HEAD), b"DXE Heap Upper": (0, []), b"DRAM Above Kernel": (1, CENSUS_HEAD_K), b"DRAM Above Payload": (1, [0xb1d8])},
 "fd2": {b"ArmArchTimerLib.c": (1, [0xaa78]), b"TimerFreq": (1, [0xac40]), b"DXE Heap": (3, CENSUS_FD2_HEAP), b"DXE Heap Upper": (0, []), b"DRAM Above Kernel": (1, [0xc148]), b"DRAM Above Payload": (1, [0xc1d8])},
 "fd16": {b"ArmArchTimerLib.c": (1, [0xaa78]), b"TimerFreq": (1, [0xac40]), b"DXE Heap": (3, CENSUS_LATE_HEAP), b"DXE Heap Upper": (0, []), b"DRAM Above Kernel": (5, CENSUS_LATE_K), b"DRAM Above Payload": (2, CENSUS_LATE_P)},
 "fd17": {b"ArmArchTimerLib.c": (1, [0xaa78]), b"TimerFreq": (1, [0xac40]), b"DXE Heap": (3, CENSUS_LATE_HEAP), b"DXE Heap Upper": (0, []), b"DRAM Above Kernel": (5, CENSUS_LATE_K), b"DRAM Above Payload": (2, CENSUS_LATE_P)},
 "fd18": {b"ArmArchTimerLib.c": (1, [0xaa78]), b"TimerFreq": (1, [0xac40]), b"DXE Heap": (3, CENSUS_LATE_HEAP), b"DXE Heap Upper": (0, []), b"DRAM Above Kernel": (5, CENSUS_LATE_K), b"DRAM Above Payload": (2, CENSUS_LATE_P)},
}
fails = []
def check(label, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + label + (f" :: {detail}" if detail else ""))
    if not ok: fails.append(label)
def sha(b): return hashlib.sha256(b).hexdigest()
def census(data):
    out = {}
    for s in STRINGS:
        offs, i = [], 0
        while len(offs) < 3:
            j = data.find(s, i)
            if j < 0: break
            offs.append(j); i = j + 1
        out[s] = (data.count(s), offs)
    return out
def a8(x): return (x + 7) & ~7
def fv_start(blob, base):
    fvlen, = struct.unpack_from("<Q", blob, base + 0x20)
    hlen, = struct.unpack_from("<H", blob, base + 0x30)
    ext, = struct.unpack_from("<H", blob, base + 0x34)
    if ext: return fvlen, a8(base + ext + struct.unpack_from("<I", blob, base + ext + 16)[0])
    return fvlen, a8(base + hlen)
def walk(blob, base):
    fvlen, start = fv_start(blob, base); rows, p, end = [], start, base + fvlen
    while p + 24 <= end:
        g = blob[p:p + 16]
        if g in (b"\xff" * 16, b"\x00" * 16): break
        size = int.from_bytes(blob[p + 0x14:p + 0x17], "little")
        if size < 24 or p + size > end: break
        name, secs, q = "", [], p + 24
        while q + 4 <= p + size:
            ss = int.from_bytes(blob[q:q + 3], "little"); st = blob[q + 3]
            if ss < 4 or q + ss > p + size: break
            pl = blob[q + 4:q + ss]; secs.append((st, pl))
            if st == 0x15: name = pl.decode("utf-16-le", "replace").rstrip("\x00")
            q = (q + ss + 3) & ~3
        rows.append(dict(guid=str(uuid.UUID(bytes_le=g)).upper(), type=blob[p + 0x12], size=size, name=name, secs=secs))
        p = a8(p + size)
    return rows
def inner_of(fd):
    i = fd.find(FV_GUID.bytes_le); sec = i + 24
    size = int.from_bytes(fd[sec:sec + 3], "little"); doff, = struct.unpack_from("<H", fd, sec + 20)
    return lzma.LZMADecompressor(format=lzma.FORMAT_ALONE).decompress(fd[sec + doff:sec + size])
def embedded_fd(img):
    ks = struct.unpack_from("<I", img, 8)[0]
    return zlib.decompressobj(31).decompress(img[2048:2048 + ks])[464:]

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true"); args = ap.parse_args()
    fds = {}
    for tag, rel, isz, isha, fsha, ninner, secffs, secte, dxeffs, dxepe, dispffs, disppe, dispdep in IMGS:
        p = ROOT / rel
        if not p.exists():
            check(f"{tag} img exists {rel}", False, "MISSING-IMG"); continue
        img = p.read_bytes(); fd = embedded_fd(img); fds[tag] = fd
        check(f"{tag} img size+sha MATCH", len(img) == isz and sha(img) == isha, f"{len(img)} {sha(img)[:12]}")
        check(f"{tag} FD size+sha MATCH", len(fd) == 3145728 and sha(fd) == fsha, sha(fd)[:12])
        rawc = census(img)
        check(f"{tag} raw-img census all 0 (gzip)", all(v[0] == 0 for v in rawc.values()))
        c = census(fd)
        for s in STRINGS:
            exp = CENSUS[tag][s]
            check(f"{tag} FD census {s.decode()}", c[s] == exp, f"count={c[s][0]} first3={[hex(x) for x in c[s][1]]}")
        outer = walk(fd, 0); inner = walk(inner_of(fd), 8)
        check(f"{tag} outer=2 SEC guid/type", len(outer) == 2 and outer[0]["guid"] == SEC_GUID and outer[0]["type"] == 0x03)
        te = [len(pl) for st, pl in outer[0]["secs"] if st == 0x12]
        check(f"{tag} SEC FFS/TE sizes", outer[0]["size"] == secffs and te == [secte], f"FFS={outer[0]['size']} TE={te}")
        check(f"{tag} inner FFS count", len(inner) == ninner, str(len(inner)))
        dxe = next(r for r in inner if r["type"] == 0x05)
        dxepe_v = [len(pl) for st, pl in dxe["secs"] if st == 0x10]
        check(f"{tag} DxeCore FFS/PE sizes", dxe["size"] == dxeffs and dxepe_v == [dxepe], f"FFS={dxe['size']} PE={dxepe_v}")
        disp = next(r for r in inner if r["name"] == "DisplayDxe")
        dpe = [len(pl) for st, pl in disp["secs"] if st == 0x10]
        ddep = [len(pl) for st, pl in disp["secs"] if st == 0x13]
        check(f"{tag} DisplayDxe FFS/PE/DEPEX sizes", disp["size"] == dispffs and dpe == [disppe] and ddep == [dispdep], f"FFS={disp['size']} PE={dpe} DEPEX={ddep}")
    # timer source chain (live, read-only)
    at = (ROOT.parent / "a71/uefi/Mu_Basecore/MdePkg/Library/ArmLib/AArch64/AArch64ArchTimerSupport.S").read_text(errors="replace").splitlines()
    check("ArchTimerSupport :47-48", at[46].strip() == "ASM_FUNC(ArmReadCntFrq)" and at[47].strip().startswith("mrs") and "cntfrq_el0" in at[47], f"{at[46]!r} {at[47]!r}")
    tl = (ROOT.parent / "a71/uefi/Mu_Basecore/ArmPkg/Library/ArmArchTimerLib/ArmArchTimerLib.c").read_text(errors="replace").splitlines()
    check("ArmArchTimerLib :32 assign", "TimerFreq = ArmGenericTimerGetTimerFreq ();" in tl[31], tl[31])
    check("ArmArchTimerLib :34 assert", tl[33].strip() == "ASSERT (TimerFreq != 0);", tl[33])
    ph = ROOT / "patches/el3-cnt-enable.patch"
    pl = ph.read_text().splitlines()
    check("el3 patch target header", pl[0].endswith("PlatformHelper.S") and pl[1].endswith("PlatformHelper.S"))
    check("el3 patch :19-22 msr cntfrq", len(pl) > 21 and pl[18].strip() == "+  mrs   x0, cntfrq_el0" and pl[20].strip() == "+  ldr   x0, =19200000" and pl[21].strip() == "+  msr   cntfrq_el0, x0", f"{pl[18]!r} {pl[20]!r} {pl[21]!r}" if len(pl) > 21 else "short")
    stubp = ROOT.parent / "a71/uefi/Silicon/Qualcomm/MooreaPkg/Library/PlatformSecLib/AArch64/PlatformHelper.S"
    stub = stubp.read_text(errors="replace")
    check("pristine PlatformHelper stub (no cntfrq)", "PlatformAssemblyInitialize" in stub and "Nothing to do Here." in stub and "cntfrq_el0" not in stub)
    # audit tokens (actual governs: tokens must equal computed where reused)
    if AUDIT.exists():
        a = AUDIT.read_text(errors="replace")
        for tok in ["BOOTLANE2-CENSUS-NAMED", "MISSING-IMG=none", "981321046441cc57396c9d7c8743e624c9aba139efef1b8a871b74a6b46e4a41",
                    "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56", "daf48e92b02f971b05ef127f0d384d13c80e126b0bbb2a70f33b186bc7dc398a",
                    "19200000", "cntfrq_el0", "ArmArchTimerLib.c:34"]:
            check(f"audit token {tok[:40]}", tok in a)
    else:
        check("audit exists", False, "missing")
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed = bytearray(fds["fd17"]); off = seed.find(b"TimerFreq"); seed[off] = ord("X")
        sp = SCRATCH / "seed-fd17.fd"; sp.write_bytes(bytes(seed))
        sc = census(sp.read_bytes())
        # seeded copy must FAIL the pinned fd17 census
        check("SEED fd17 TimerFreq census flipped", sc[b"TimerFreq"] == CENSUS["fd17"][b"TimerFreq"],
              f"seeded count={sc[b'TimerFreq'][0]} expect-fail")
        shutil.rmtree(SCRATCH, ignore_errors=True)
    print("RESULT " + ("FAIL" if fails else "PASS") + f" ({len(fails)} fails)")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())
