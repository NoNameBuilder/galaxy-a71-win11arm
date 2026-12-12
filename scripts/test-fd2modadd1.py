#!/usr/bin/env python3
"""FD2MODADD1 harness (stdlib only, read-only on out/).

Live re-extraction per FD2BIN1 method (quoted in FD2MODADD1-AUDIT.md):
Android boot header v1, kernel size at img+8, kernel at offset 2048,
gzip via zlib.decompressobj(31) to gzip EOF; plain = 464 B BootShim +
3145728 B FD; inner FV = LZMA FORMAT_ALONE decompress of FV_IMAGE
(9E21FD93-9C72-4C15-8C4B-E77F1DB2D792) GUID_DEFINED section; FFS walk
per PiFirmwareVolume.h/PiFirmwareFile.h (walk logic reused from
scripts/test-fd2bin1.py). Asserts pinned img/FD/inner shas, inner
counts 92/94, only-FD2 = {AcpiTables,AcpiTableDxe,AcpiPlatform},
only-orig = {HakiShim}, per-module FFS/PE/DEPEX sizes+shas, APRIORI
71 identical (added/orig-only GUIDs absent), XHCI pair absent both.
--seed: flips a byte inside AcpiPlatform PE in a tmp copy of FD2
inner FV (tmp/phase-fd2modadd1/seed-inner.bin, removed by harness);
pinned FFS sha must mismatch -> FAIL rc1. Exit 0/1/2.
"""
import argparse, hashlib, lzma, struct, sys, uuid, zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-fd2modadd1"
ORIG_IMG = ROOT / "out/Mu-hakios-orig.img"
FD2_IMG = ROOT / "out/Mu-a71-boot-bisect.img"
AUDIT = ROOT / "FD2MODADD1-AUDIT.md"
ORIG_IMG_SHA = "82aad9fb61a666f9bed2690724eaacd032bdd5ae4c9c18706e9c2db8dfb07188"
ORIG_FD_SHA = "b908c66581218b2f500acc383b9b5a4d24cb557e60a9db745a8bd97f1ceec721"
FD2_IMG_SHA = "c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82"
FD2_FD_SHA = "0c30ac8a31ef3a4b5460fd7c67fec76bea1ac57c1745c0d3abbe377d40a0c82f"
ORIG_INNER_SHA = "665ba6c76afb058b9873327ed6807b12a854fe709ed69b763b651ae4e0b1d8a6"
FD2_INNER_SHA = "3e985b629a2aff01d41cb6fcb30763cd94b0eced5303856bf83137314f517c9c"
FV_GUID = uuid.UUID("9E21FD93-9C72-4C15-8C4B-E77F1DB2D792")
APRIORI_GUID = "FC510EE7-FFDC-11D4-BD41-0080C73C8881"
APRIORI_FFS_SHA = "405231cc2c7fa5e7bd43dfe9f54d6c7baf4e89ec986efe46d266fac45db61e28"
XHCI_GUIDS = {"BEB12BEE-F6E1-11E1-9FB8-6C626DE4AEB1", "B7F50E91-A759-412C-ADE4-DCD03E7F7C28"}
# guid: (name, type, ffs_size, ffs_sha256, pe_len, pe_sha256, depex_len, depex_sha256, depex_guids)
FD2_ONLY = {
 "9622E42C-8E38-4A08-9E8F-54F784652F6B": ("AcpiTableDxe", 0x07, 96338, "28c5c04f4d5d1571c9cd084adf457155878b7381ff536aaa1de377081a3ab0b6", 96256, "9a74611fc74ba00baa86ffabea9f944671d557f4b3aee099d142d1861da05711", 18, "0022af439073edb110be200c19f758b076f4c818405aa7254cbe64cf48498a99", ["13A3F0F6-264A-3EF0-F2E0-DEC512342F34"]),
 "CB933912-DF8F-4305-B1F9-7B44FA11395C": ("AcpiPlatform", 0x07, 71778, "44b04cb5e6b5f9492ea15ffd08e674216d31ddb6801f708502186c82960ff7ed", 71680, "d6a541cb8f23b2eb2bd3f6142379459a4eeb48c1714dc93213cc7c4e4c3b4d9a", 36, "616d136f42a097c5ac0b2cc8e187e832011ad6433b07da03c9e6e6729bb7e9cc", ["FFE06BDD-6107-46A6-7BB2-5A9C7EC5275C", "13A3F0F6-264A-3EF0-F2E0-DEC512342F34"]),
 "7E374E25-8E01-4FEE-87F2-390C23C606CD": ("AcpiTables", 0x02, 15310, "1e8067edecd47348efc42d96205fc25799c3011232649da3f2e87ea0229ea065", 0, "", 0, "", []),
}
ORIG_ONLY = {
 "64478724-56DA-44F8-A2D8-0ADCE48D4F4D": ("HakiShim", 0x09, 55348, "77b28ec8b9fc27aba70136ba27ff35e940bfabeb59672f7e1aa2647e76aea122", 55296, "89a57af6cc24a405196deea56e6eb7a607ddb45802925ff728ee71bf85333c45", 0, "", []),
}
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


def side(tag, path, img_sha, fd_sha, inner_sha, exp_n):
    img = path.read_bytes()
    check(f"{tag} img sha pinned", sha(img) == img_sha, sha(img)[:12])
    plain, fd, dec = embedded(img)
    check(f"{tag} FD sha+size pinned", len(fd) == 3145728 and sha(fd) == fd_sha)
    inn = inner_of(fd)
    check(f"{tag} inner len+sha pinned", sha(inn) == inner_sha, sha(inn)[:12])
    rows = walk(inn, 8)
    check(f"{tag} inner count={exp_n}", len(rows) == exp_n, str(len(rows)))
    return inn, rows


def check_mod(tag, row, exp):
    name, typ, size, ffs_sha, pe_len, pe_sha, dep_len, dep_sha, dep_guids = exp
    pe = next((d for s, o, d in row["secs"] if s == 0x10), b"")
    dep = next((d for s, o, d in row["secs"] if s == 0x13), b"")
    ok = (row["name"] == name and row["type"] == typ and row["size"] == size
          and sha(row["raw"]) == ffs_sha and len(pe) == pe_len
          and (sha(pe) == pe_sha if pe_len else pe_sha == "")
          and len(dep) == dep_len
          and (sha(dep) == dep_sha if dep_len else dep_sha == "")
          and depex_guids(dep) == dep_guids)
    check(f"{tag} {name} name/type/size/FFSsha/PE/DEPEX pinned", ok,
          f"type={hex(row['type'])} size={row['size']} ffs={sha(row['raw'])[:12]} pe={len(pe)} dep={len(dep)} depGuids={depex_guids(dep)}")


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
    o_inn, o_rows = side("orig", ORIG_IMG, ORIG_IMG_SHA, ORIG_FD_SHA, ORIG_INNER_SHA, 92)
    f_inn, f_rows = side("fd2", FD2_IMG, FD2_IMG_SHA, FD2_FD_SHA, FD2_INNER_SHA, 94)
    om = {r["guid"]: r for r in o_rows}
    fm = {r["guid"]: r for r in f_rows}
    check("only-FD2 GUID set = {AcpiTables,AcpiTableDxe,AcpiPlatform} (3)",
          set(fm) - set(om) == set(FD2_ONLY), str(sorted(set(fm) - set(om))))
    check("only-orig GUID set = {HakiShim} (1)", set(om) - set(fm) == set(ORIG_ONLY),
          str(sorted(set(om) - set(fm))))
    check("net +2 = gross +3/-1, common=91",
          len(f_rows) - len(o_rows) == 2 and len(set(om) & set(fm)) == 91)
    for g, exp in FD2_ONLY.items():
        check_mod("fd2-only", fm[g], exp)
    for g, exp in ORIG_ONLY.items():
        check_mod("orig-only", om[g], exp)
    heap = {n: fm[g]["raw"].count(b"DXE Heap\x00") for g, (n, *_rest) in FD2_ONLY.items()}
    check("R01 signature DXE Heap count AcpiTableDxe/AcpiPlatform=1 AcpiTables=0",
          heap == {"AcpiTableDxe": 1, "AcpiPlatform": 1, "AcpiTables": 0}, str(heap))
    check("HakiShim orig DXE Heap=0", om["64478724-56DA-44F8-A2D8-0ADCE48D4F4D"]["raw"].count(b"DXE Heap\x00") == 0)
    # APRIORI (APRIORI1 method): single RAW section, 16 B GUID chunks
    aps = []
    for tag, rows in (("orig", o_rows), ("fd2", f_rows)):
        a = next(r for r in rows if r["guid"] == APRIORI_GUID)
        raw = next(d for s, o, d in a["secs"] if s == 0x19)
        lst = [str(uuid.UUID(bytes_le=raw[i:i + 16])).upper() for i in range(0, len(raw), 16)]
        aps.append(lst)
        absent = all(g not in lst for g in list(FD2_ONLY) + list(ORIG_ONLY))
        check(f"{tag} APRIORI 71 pinned, added/orig-only GUIDs absent (MODULE-ONLY/not-scheduled)",
              len(lst) == 71 and sha(a["raw"]) == APRIORI_FFS_SHA and absent)
    check("APRIORI orig==FD2 identical list", aps[0] == aps[1])
    # XHCI pair distinct: absent both sides (XHCI1-AUDIT)
    for tag, rows in (("orig", o_rows), ("fd2", f_rows)):
        present = {r["guid"] for r in rows} & XHCI_GUIDS
        names = [r["name"] for r in rows if "Xhci" in r["name"]]
        check(f"{tag} XHCI pair absent (distinct from +2 net)", not present and not names,
              f"guids={sorted(present)} names={names}")
    if AUDIT.exists():
        txt = AUDIT.read_text(errors="replace")
        toks = ("FD2MODADD-NAMED", "AcpiTableDxe", "AcpiPlatform", "AcpiTables",
                "HakiShim", "9622E42C-8E38-4A08-9E8F-54F784652F6B",
                "CB933912-DF8F-4305-B1F9-7B44FA11395C",
                "7E374E25-8E01-4FEE-87F2-390C23C606CD",
                "64478724-56DA-44F8-A2D8-0ADCE48D4F4D")
        check("audit tokens present", all(t in txt for t in toks))
    else:
        print("SKIP  audit tokens (FD2MODADD1-AUDIT.md not written yet)")
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "seed-inner.bin"
        tampered = bytearray(f_inn)
        rows_t = walk(bytes(tampered), 8)
        r = next(x for x in rows_t if x["name"] == "AcpiPlatform")
        pe_off = next(o for s, o, d in r["secs"] if s == 0x10)
        tampered[pe_off] ^= 0xFF
        seed_path.write_bytes(bytes(tampered))
        print(f"SEED  flipped byte at inner off {pe_off:#x} in {seed_path}")
        trows = walk(seed_path.read_bytes(), 8)
        tr = next(x for x in trows if x["guid"] == "CB933912-DF8F-4305-B1F9-7B44FA11395C")
        bad = sha(tr["raw"]) != FD2_ONLY["CB933912-DF8F-4305-B1F9-7B44FA11395C"][3]
        check("AcpiPlatform FFS sha pinned (seed copy)", not bad, sha(tr["raw"])[:12])
        seed_path.unlink(missing_ok=True)
        try:
            SCRATCH.rmdir()
        except OSError:
            pass
        check("production fd2 img untouched by seed", sha(FD2_IMG.read_bytes()) == FD2_IMG_SHA)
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
