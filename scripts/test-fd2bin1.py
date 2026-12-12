#!/usr/bin/env python3
"""FD2BIN1 harness (stdlib only, read-only on out/).

Live re-extract + re-hash of embedded FDs in out/Mu-hakios-orig.img and
out/Mu-a71-boot-bisect.img; outer FV (2 FFS) + inner FV (LZMA) FFS walk
per PiFirmwareVolume.h / PiFirmwareFile.h (see FD2BIN1-AUDIT.md Parser
method); asserts pinned img/FD/inner/SEC-TE shas, 92 vs 94 inner modules
(1 orig-only / 3 FD2-only / 91 common / 42 changed / 49 unchanged),
DisplayDxe DEPEX 126->162B (+2 GUIDs), DXE Heap record counts 1 vs 42,
inner strings census, raw-FD 4KiB census, AcpiTables 9 payload shas,
SEC descriptor table identical (71 rec). Seed (--seed): flip DSDT sig
byte in a tmp copy of FD2 inner FV, payload sha must mismatch -> rc1.
Exit 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import argparse, hashlib, lzma, re, struct, sys, uuid, zlib
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-fd2bin1"
ORIG_IMG = ROOT / "out/Mu-hakios-orig.img"
FD2_IMG = ROOT / "out/Mu-a71-boot-bisect.img"
AUDIT = ROOT / "FD2BIN1-AUDIT.md"
ORIG_IMG_SHA = "82aad9fb61a666f9bed2690724eaacd032bdd5ae4c9c18706e9c2db8dfb07188"
ORIG_IMG_SIZE = 1488896
ORIG_FD_SHA = "b908c66581218b2f500acc383b9b5a4d24cb557e60a9db745a8bd97f1ceec721"
FD2_IMG_SHA = "c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82"
FD2_IMG_SIZE = 1517568
FD2_FD_SHA = "0c30ac8a31ef3a4b5460fd7c67fec76bea1ac57c1745c0d3abbe377d40a0c82f"
SHIM_SHA = "3346506092b16984854fcb17d74b91ce76384a5507597e07ae0cef2803ce4bfd"
ORIG_INNER_SHA = "665ba6c76afb058b9873327ed6807b12a854fe709ed69b763b651ae4e0b1d8a6"
FD2_INNER_SHA = "3e985b629a2aff01d41cb6fcb30763cd94b0eced5303856bf83137314f517c9c"
ORIG_TE_SHA = "1338b760ce238630626eeec5a069950c8a3d776842cdf18ceb3d648425124b42"
FD2_TE_SHA = "451d762c609ccec8b4b2564012723c7025723c7ce4d047331d349f5853eea5f7"
TBL_SHA = "7430425217f8eda604c704ff29e00adefea470ccc55f75e5cb61b0d2dafb9c1e"
FV_GUID = uuid.UUID("9E21FD93-9C72-4C15-8C4B-E77F1DB2D792")
SEC_GUID = "9AFFB503-E643-4141-8B90-17E8588B1D35"
HAKISHIM_GUID = "64478724-56DA-44F8-A2D8-0ADCE48D4F4D"
ACPI_TABLES_GUID = "7E374E25-8E01-4FEE-87F2-390C23C606CD"
ACPI_TABLE_DXE_GUID = "9622E42C-8E38-4A08-9E8F-54F784652F6B"
ACPI_PLATFORM_GUID = "CB933912-DF8F-4305-B1F9-7B44FA11395C"
DXECORE_GUID = "D6A2CB7F-6A18-4E2F-B43B-9920A733700A"
DISPLAYDXE_GUID = None  # resolved live by UI name
DEPEX_ADDED = {"A966CC4F-EE6C-424D-A762-8ED3B5A4A501", "47861DFF-556F-4269-9B28-062EC3ECB30D"}
PAYLOADS = [
    (b"SSDT", 61, "b388c764d05d5f964757f9397ea463e305d88688dd0fa0b4cc4f6ac58fe68079"),
    (b"DSDT", 11250, "10b8f8f5c6ffa6466dcc3da9c814fb17e7796a54969b201006d3bdd87b49648b"),
    (b"APIC", 724, "93bafa3b9318910ee53f4435bf9b01923cfb447484536a57b9bb8577ed774036"),
    (b"DBG2", 348, "91ec9472366047a6489a6209218826b5fe29e20e7284d37010cc817590bcee1b"),
    (b"FACP", 276, "e5e1cad2b6b350074ed9228e1ae0c7fdbd99fd27dc2f5fffb74e75740acec062"),
    (b"FACS", 64, "8a2f3c6d08a637005f7be37885075749128a34fb49e941a47c82848fcd15fdda"),
    (b"GTDT", 156, "723f7568abd1aa7e5e6e0f944210a3a65eb3c64a96c012f490ebff5a1def1b7a"),
    (b"IORT", 1921, "23de5c3c4bc10441e246313397348754b0e8bcd01e5876d7a42dac739c8f1ecc"),
    (b"PPTT", 414, "b95192141c85a8502f4ccfe1664fbef778ab9911e883a2a4e07bb66910269eba"),
]
fails = []
blocked = False


def sha(b):
    return hashlib.sha256(b).hexdigest()


def check(label, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {label}" + (f"  {detail}" if detail else ""))
    if not ok:
        fails.append(label)
    return ok


def block(label, detail=""):
    global blocked
    blocked = True
    print(f"BLOCKED  {label}  {detail}")


def a8(x):
    return (x + 7) & ~7


def embedded(img):
    ks = struct.unpack_from("<I", img, 8)[0]
    d = zlib.decompressobj(31)
    plain = d.decompress(img[2048:2048 + ks])
    return plain, plain[464:], d


def fv_start(blob, base):
    fvlen, = struct.unpack_from("<Q", blob, base + 0x20)
    hlen, = struct.unpack_from("<H", blob, base + 0x30)
    ext, = struct.unpack_from("<H", blob, base + 0x34)
    if ext:
        return fvlen, a8(base + ext + struct.unpack_from("<I", blob, base + ext + 16)[0])
    return fvlen, a8(base + hlen)


def walk(blob, base):
    fvlen, start = fv_start(blob, base)
    rows, p, end = [], start, base + fvlen
    while p + 24 <= end:
        g = blob[p:p + 16]
        if g in (b"\xff" * 16, b"\x00" * 16):
            break
        size = int.from_bytes(blob[p + 0x14:p + 0x17], "little")
        if size < 24 or p + size > end:
            break
        name, secs, q = "", [], p + 24
        while q + 4 <= p + size:
            ss = int.from_bytes(blob[q:q + 3], "little")
            st = blob[q + 3]
            if ss < 4 or q + ss > p + size:
                break
            pl = blob[q + 4:q + ss]
            secs.append((st, q + 4, pl))
            if st == 0x15:
                name = pl.decode("utf-16-le", "replace").rstrip("\x00")
            q = (q + ss + 3) & ~3
        rows.append(dict(off=p, guid=str(uuid.UUID(bytes_le=g)).upper(),
                         type=blob[p + 0x12], size=size, name=name, secs=secs,
                         raw=blob[p:p + size]))
        p = a8(p + size)
    return rows


def inner_of(fd):
    i = fd.find(FV_GUID.bytes_le)
    sec = i + 24
    size = int.from_bytes(fd[sec:sec + 3], "little")
    doff, = struct.unpack_from("<H", fd, sec + 20)
    return lzma.LZMADecompressor(format=lzma.FORMAT_ALONE).decompress(fd[sec + doff:sec + size])


def depex_guids(b):
    out, i = [], 0
    while i < len(b):
        op = b[i]
        if op == 0x08:
            break
        if op == 0x02 and i + 17 <= len(b):
            out.append(str(uuid.UUID(bytes_le=b[i + 1:i + 17])).upper())
            i += 17
            continue
        i += 1
    return out


def desc_table(fd):
    i = fd.find(b"SEC DEBUG/LOG\x00")
    if i < 0:
        return -1, b""
    out, off = [], i
    while off + 72 <= len(fd):
        raw = fd[off:off + 72]
        name = raw[:32].split(b"\x00")[0].decode(errors="replace")
        addr, ln = struct.unpack_from("<QQ", raw, 32)
        if not name or ln == 0:
            break
        out.append(raw)
        off += 72
    return i, b"".join(out)


def strs(b):
    return set(m.group().decode() for m in re.finditer(rb"[ -~]{8,}", b))


def payloads_of(inner_rows):
    r = next((x for x in inner_rows if x["guid"] == ACPI_TABLES_GUID), None)
    if not r:
        return []
    return [(d[:4], d) for s, o, d in r["secs"] if s == 0x19]


def side(tag, img_path, img_sha, img_size, fd_sha, inner_sha, te_sha, exp_count, exp_inner_len):
    img = img_path.read_bytes()
    check(f"{tag} img size+sha pinned", len(img) == img_size and sha(img) == img_sha,
          f"{len(img)} {sha(img)[:12]}")
    plain, fd, dec = embedded(img)
    check(f"{tag} BootShim sha pinned", sha(plain[:464]) == SHIM_SHA)
    check(f"{tag} gzip EOF + unused 388050", dec.eof and len(dec.unused_data) == 388050)
    check(f"{tag} FD sha+size pinned", len(fd) == 3145728 and sha(fd) == fd_sha, sha(fd)[:12])
    inn = inner_of(fd)
    check(f"{tag} inner FV len+sha pinned", len(inn) == exp_inner_len and sha(inn) == inner_sha,
          f"{len(inn)} {sha(inn)[:12]}")
    orows = walk(fd, 0)
    check(f"{tag} outer FFS count=2 SEC+FV_IMAGE",
          len(orows) == 2 and orows[0]["guid"] == SEC_GUID and orows[0]["type"] == 0x03
          and orows[1]["type"] == 0x0B, str([(r["guid"][:8], hex(r["type"]), r["size"]) for r in orows]))
    te = next(d for s, o, d in orows[0]["secs"] if s == 0x12)
    check(f"{tag} SEC TE sha pinned", sha(te) == te_sha, f"len={len(te)}")
    irows = walk(inn, 8)
    check(f"{tag} inner FFS count={exp_count}", len(irows) == exp_count, str(len(irows)))
    check(f"{tag} inner types no PEI/PEIM",
          set(r["type"] for r in irows) <= {0x02, 0x05, 0x07, 0x09},
          str({hex(k): v for k, v in Counter(r["type"] for r in irows).items()}))
    arr, tbl = desc_table(fd)
    check(f"{tag} desc table 71 rec sha pinned", sha(tbl) == TBL_SHA and len(tbl) == 71 * 72,
          f"off={arr:#x}" if arr >= 0 else "off=-1")
    return dict(fd=fd, inn=inn, orows=orows, irows=irows, te=te, tbl=tbl)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true")
    args = ap.parse_args()
    for p in (ORIG_IMG, FD2_IMG):
        if not p.exists():
            block(f"missing {p}")
    if blocked:
        print("RESULT BLOCKED")
        return 2
    o = side("orig", ORIG_IMG, ORIG_IMG_SHA, ORIG_IMG_SIZE, ORIG_FD_SHA,
             ORIG_INNER_SHA, ORIG_TE_SHA, 92, 6664200)
    f = side("fd2", FD2_IMG, FD2_IMG_SHA, FD2_IMG_SIZE, FD2_FD_SHA,
             FD2_INNER_SHA, FD2_TE_SHA, 94, 8896520)
    om = {r["guid"]: r for r in o["irows"]}
    fm = {r["guid"]: r for r in f["irows"]}
    check("orig-only GUIDs = {HakiShim}", set(om) - set(fm) == {HAKISHIM_GUID},
          str(sorted(set(om) - set(fm))))
    check("fd2-only GUIDs = {AcpiTables,AcpiTableDxe,AcpiPlatform}",
          set(fm) - set(om) == {ACPI_TABLES_GUID, ACPI_TABLE_DXE_GUID, ACPI_PLATFORM_GUID},
          str(sorted(set(fm) - set(om))))
    common = set(om) & set(fm)
    changed = [g for g in common if om[g]["raw"] != fm[g]["raw"]]
    check("common=91 changed=42 unchanged=49", len(common) == 91 and len(changed) == 42
          and len(common) - len(changed) == 49, f"common={len(common)} changed={len(changed)}")
    check("HakiShim orig-only type 0x09 size 55348",
          om[HAKISHIM_GUID]["type"] == 0x09 and om[HAKISHIM_GUID]["size"] == 55348
          and om[HAKISHIM_GUID]["name"] == "HakiShim")
    dc_o, dc_f = om[DXECORE_GUID], fm[DXECORE_GUID]
    check("DxeCore type 0x05 sizes 189488->214576 changed",
          dc_o["type"] == 0x05 and dc_o["size"] == 189488 and dc_f["size"] == 214576
          and dc_o["raw"] != dc_f["raw"])
    dd_o = next(r for r in o["irows"] if r["name"] == "DisplayDxe")
    dd_f = next(r for r in f["irows"] if r["name"] == "DisplayDxe")
    pe_o = next(d for s, oo, d in dd_o["secs"] if s == 0x10)
    pe_f = next(d for s, oo, d in dd_f["secs"] if s == 0x10)
    dep_o = next(d for s, oo, d in dd_o["secs"] if s == 0x13)
    dep_f = next(d for s, oo, d in dd_f["secs"] if s == 0x13)
    check("DisplayDxe PE identical, DEPEX 126->162 (+2 GUIDs)",
          pe_o == pe_f and len(dep_o) == 126 and len(dep_f) == 162
          and set(depex_guids(dep_f)) - set(depex_guids(dep_o)) == DEPEX_ADDED
          and not (set(depex_guids(dep_o)) - set(depex_guids(dep_f))),
          f"pe_same={pe_o == pe_f} dep {len(dep_o)}->{len(dep_f)}")
    check("DXE Heap record count inner orig=1 fd2=42",
          o["inn"].count(b"DXE Heap\x00") == 1 and f["inn"].count(b"DXE Heap\x00") == 42,
          f"{o['inn'].count(b'DXE Heap' + bytes(1))}/{f['inn'].count(b'DXE Heap' + bytes(1))}")
    check("ArmArchTimerLib.c in SEC TE orig=0 fd2>=1",
          o["te"].count(b"ArmArchTimerLib.c") == 0 and f["te"].count(b"ArmArchTimerLib.c") >= 1)
    check("SEC TE desc table byte-identical", o["tbl"] == f["tbl"] and len(o["tbl"]) == 71 * 72)
    so, sf = strs(o["inn"]), strs(f["inn"])
    check("inner strings census 10370/10586 only102/318 common10268",
          len(so) == 10370 and len(sf) == 10586 and len(so - sf) == 102
          and len(sf - so) == 318 and len(so & sf) == 10268,
          f"{len(so)}/{len(sf)} only {len(so - sf)}/{len(sf - so)} common {len(so & sf)}")
    nb = 768
    db = sum(1 for i in range(nb) if o["fd"][i * 4096:(i + 1) * 4096] != f["fd"][i * 4096:(i + 1) * 4096])
    dby = sum(a != b for a, b in zip(o["fd"], f["fd"]))
    check("raw FD 4KiB census 768 blocks 388 diff 1269813 bytes",
          db == 388 and dby == 1269813, f"diffblocks={db} diffbytes={dby}")
    pls = payloads_of(f["irows"])
    ok = len(pls) == len(PAYLOADS) and all(sig == ps and len(d) == ln and sha(d) == ps2
                                           for (sig, d), (ps, ln, ps2) in zip(pls, PAYLOADS))
    check("AcpiTables 9 RAW payloads sig/size/sha pinned (no CSRT/MCFG)", ok,
          str([(s.decode(errors="replace"), len(d)) for s, d in pls]))
    check("orig has no AcpiTables module", not payloads_of(o["irows"]))
    if AUDIT.exists():
        txt = AUDIT.read_text(errors="replace")
        check("audit tokens present", all(t in txt for t in
              ("FD2BIN-DELTA-NAMED", ORIG_FD_SHA, FD2_FD_SHA, "388", "42", "1269813")))
    else:
        print("SKIP  audit tokens (FD2BIN1-AUDIT.md not written yet)")
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "seed-inner.bin"
        tampered = bytearray(f["inn"])
        pl = payloads_of(f["irows"])
        dsdt_off = None
        rows_f = walk(bytes(tampered), 8)
        r = next(x for x in rows_f if x["guid"] == ACPI_TABLES_GUID)
        for s, oo, d in r["secs"]:
            if s == 0x19 and d[:4] == b"DSDT":
                dsdt_off = oo
        tampered[dsdt_off] ^= 0xFF
        seed_path.write_bytes(bytes(tampered))
        print(f"SEED  flipped byte at inner off {dsdt_off:#x} in {seed_path}")
        trows = walk(seed_path.read_bytes(), 8)
        tpls = payloads_of(trows)
        dsdt = tpls[1][1]  # RAW order SSDT,DSDT,...; sig byte flipped, match by index
        bad = sha(dsdt) != PAYLOADS[1][2]
        check("DSDT payload sha pinned (seed copy)", not bad, sha(dsdt)[:12])
        seed_path.unlink(missing_ok=True)
        try:
            SCRATCH.rmdir()
        except OSError:
            pass
        img2 = FD2_IMG.read_bytes()
        check("production fd2 img untouched by seed", sha(img2) == FD2_IMG_SHA)
    if blocked:
        print("RESULT BLOCKED")
        return 2
    if fails:
        print(f"RESULT FAIL ({len(fails)}): {fails}")
        return 1
    print("RESULT PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
