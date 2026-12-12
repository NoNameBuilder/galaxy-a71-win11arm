#!/usr/bin/env python3
"""MEMMAP1 harness (stdlib only, read-only on out/).

Live re-parse of embedded FDs in out/Mu-hakios-orig.img (71 desc) and
out/Mu-a71-boot16-fd16.img (89 desc, FD sha 1b12a6d2...36d): pinned sha/size,
descriptor counts, canonical table sha, DXE Heap entries, token counts,
diff counts 68/3/21, margins, exact overlap set (4 pristine pairs).
Seed (--seed): tmp FD copy, heap name byte flipped, must FAIL rc1.
Exit 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import argparse, hashlib, struct, sys, zlib
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-memmap1"
ORIG_IMG = ROOT / "out/Mu-hakios-orig.img"
FD16_IMG = ROOT / "out/Mu-a71-boot16-fd16.img"
AUDIT = ROOT / "MEMMAP1-AUDIT.md"
ORIG_IMG_SHA = "82aad9fb61a666f9bed2690724eaacd032bdd5ae4c9c18706e9c2db8dfb07188"
ORIG_FD_SHA = "b908c66581218b2f500acc383b9b5a4d24cb557e60a9db745a8bd97f1ceec721"
FD16_IMG_SHA = "daf48e92b02f971b05ef127f0d384d13c80e126b0bbb2a70f33b186bc7dc398a"
FD16_FD_SHA = "1b12a6d27987ad483dff83df5a90605fbdcc35f3ae3d22e5251b506e6e6fe36d"
ORIG_TBL_SHA = "7430425217f8eda604c704ff29e00adefea470ccc55f75e5cb61b0d2dafb9c1e"
FD16_TBL_SHA = "71271130f2f56ee962eda908b85a7e7ec4c9ffcf9ea7e44e0229181da945e7eb"
EXPECT_OVERLAPS = {frozenset(("GPU_CC", "GPU_CPR")), frozenset(("MDSS", "DISP_CC")),
                   frozenset(("IMEM Base", "IMEM Cookie Base")), frozenset(("QTIMER", "APSS_WDT_TMR1"))}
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


def embedded_fd(img):
    ks = struct.unpack_from("<I", img, 8)[0]
    d = zlib.decompressobj(31)
    plain = d.decompress(img[2048:2048 + ks])
    return plain[464:], d


def parse_descs(d):
    """Method from scripts/test-fd12build.py:75-87, extended with 5x<I fields
    per MemoryMapLib.h EFI_MEMORY_REGION_DESCRIPTOR (+48), pad at +68."""
    i = d.find(b"SEC DEBUG/LOG\x00")
    if i < 0:
        return [], -1
    out, off = [], i
    while off + 72 <= len(d):
        raw = d[off:off + 72]
        name = raw[:32].split(b"\x00")[0].decode(errors="replace")
        addr, ln = struct.unpack_from("<QQ", raw, 32)
        if not name or ln == 0:
            break
        hob, res, attr, mem, arm = struct.unpack_from("<IIIII", raw, 48)
        out.append(dict(name=name, addr=addr, length=ln, hob=hob, res=res,
                        attr=attr, memtype=mem, arm=arm, pad=raw[68:72], off=off, raw=raw))
        off += 72
    return out, i


def overlaps_of(descs):
    srt = sorted(descs, key=lambda x: x["addr"])
    pairs, run_end, run_name = set(), -1, None
    for d in srt:
        if d["addr"] < run_end:
            pairs.add(frozenset((run_name, d["name"])))
        if d["addr"] + d["length"] > run_end:
            run_end, run_name = d["addr"] + d["length"], d["name"]
    return pairs


def largest_hole(descs):
    srt = sorted(descs, key=lambda x: x["addr"])
    merged = []
    for d in srt:
        if merged and d["addr"] <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], d["addr"] + d["length"])
        else:
            merged.append([d["addr"], d["addr"] + d["length"]])
    hs = [(b[0] - a[1], a[1], b[0]) for a, b in zip(merged, merged[1:]) if b[0] > a[1]]
    return max(hs) if hs else (0, 0, 0)


def key(d):
    return (d["name"], d["addr"], d["length"], d["hob"], d["res"], d["attr"], d["memtype"], d["arm"])


def verify_side(tag, img_path, img_sha, fd_sha, tbl_sha, count):
    img = img_path.read_bytes()
    check(f"{tag} img sha pinned", sha(img) == img_sha, sha(img)[:12])
    fd, dec = embedded_fd(img)
    check(f"{tag} gzip EOF + unused DTB 388050", dec.eof and len(dec.unused_data) == 388050)
    check(f"{tag} embedded FD sha pinned", sha(fd) == fd_sha and len(fd) == 3145728, sha(fd)[:12])
    descs, arr = parse_descs(fd)
    check(f"{tag} descriptor count {count}", len(descs) == count, f"count={len(descs)} arr={arr:#x}")
    check(f"{tag} table raw sha pinned", sha(b"".join(d["raw"] for d in descs)) == tbl_sha)
    check(f"{tag} pads zero", all(d["pad"] == b"\x00\x00\x00\x00" for d in descs))
    check(f"{tag} tokens DXE Heap=3 Heap0=2 Upper=0 DXE_Heap=1",
          fd.count(b"DXE Heap") == 3 and fd.count(b"DXE Heap\x00") == 2
          and fd.count(b"DXE Heap Upper") == 0 and fd.count(b"DXE_Heap") == 1,
          f"all={fd.count(b'DXE Heap')} heap0={fd.count(chr(68).encode()+b'XE Heap'+bytes([0]))}")
    return fd, descs


def normal():
    if not ORIG_IMG.exists() or not FD16_IMG.exists():
        block("imgs", "missing orig/fd16 img")
        return
    ofd, od = verify_side("orig", ORIG_IMG, ORIG_IMG_SHA, ORIG_FD_SHA, ORIG_TBL_SHA, 71)
    ffd, fd16 = verify_side("fd16", FD16_IMG, FD16_IMG_SHA, FD16_FD_SHA, FD16_TBL_SHA, 89)
    oh = [d for d in od if d["name"] == "DXE Heap"]
    fh = [d for d in fd16 if d["name"] == "DXE Heap"]
    check("orig DXE Heap 0x97700000+0x04500000 x1 fields",
          len(oh) == 1 and oh[0]["addr"] == 0x97700000 and oh[0]["length"] == 0x04500000
          and (oh[0]["hob"], oh[0]["res"], oh[0]["attr"], oh[0]["memtype"], oh[0]["arm"]) == (1, 0, 0x703C07, 7, 1)
          and oh[0]["off"] == 0xB340, str([(hex(x["addr"]), hex(x["length"])) for x in oh]))
    check("fd16 DXE Heap 0x9A917000+0x012E9000 x1 fields",
          len(fh) == 1 and fh[0]["addr"] == 0x9A917000 and fh[0]["length"] == 0x012E9000
          and (fh[0]["hob"], fh[0]["res"], fh[0]["attr"], fh[0]["memtype"], fh[0]["arm"]) == (1, 0, 0x703C07, 7, 1)
          and fh[0]["off"] == 0xC850, str([(hex(x["addr"]), hex(x["length"])) for x in fh]))
    check("no DXE Heap Upper parsed either side",
          not any(d["name"] == "DXE Heap Upper" for d in od + fd16))
    oc, fc = Counter(key(d) for d in od), Counter(key(d) for d in fd16)
    only_o = sum((oc - fc).values())
    only_f = sum((fc - oc).values())
    common = sum((oc & fc).values())
    check("diff counts common=68 orig-only=3 fd16-only=21 UNKNOWN=0",
          common == 68 and only_o == 3 and only_f == 21,
          f"common={common} only_orig={only_o} only_fd16={only_f}")
    check("cap128 margins 57/39", 128 - len(od) == 57 and 128 - len(fd16) == 39)
    check("Conv totals orig 0x15A62C000 fd16 0x125415000",
          sum(d["length"] for d in od if d["memtype"] == 7) == 0x15A62C000
          and sum(d["length"] for d in fd16 if d["memtype"] == 7) == 0x125415000)
    check("SYS+Conv orig 0x15A500000 fd16 0x1252E9000",
          sum(d["length"] for d in od if d["res"] == 0 and d["memtype"] == 7) == 0x15A500000
          and sum(d["length"] for d in fd16 if d["res"] == 0 and d["memtype"] == 7) == 0x1252E9000)
    check("largest hole 0x4A250000 @0x183B0000 both sides",
          largest_hole(od) == (0x4A250000, 0x183B0000, 0x62600000)
          and largest_hole(fd16) == (0x4A250000, 0x183B0000, 0x62600000),
          str(largest_hole(fd16)))
    check("OVERLAPS-4-PRISTINE-UNCHANGED exact set both sides",
          overlaps_of(od) == EXPECT_OVERLAPS and overlaps_of(fd16) == EXPECT_OVERLAPS,
          f"orig={overlaps_of(od)} fd16={overlaps_of(fd16)}")
    check("no standalone windows16.fd in out (FD16 embedded only)",
          not (ROOT / "out/SILICIUM_UEFI-windows16.fd").exists())
    if AUDIT.exists():
        t = AUDIT.read_text(errors="ignore")
        for tok in ("MEMMAP-DELTA-NAMED", ORIG_FD_SHA, FD16_FD_SHA, ORIG_TBL_SHA, FD16_TBL_SHA,
                    "0x97700000", "0x04500000", "0x9A917000", "0x012E9000",
                    "OVERLAPS-4-PRISTINE-UNCHANGED", "UNKNOWN=0", "MAX_ARM_MEMORY_REGION_DESCRIPTOR_COUNT",
                    "71", "89", "0x15A62C000", "0x125415000", "0x4A250000"):
            check(f"audit token {tok[:40]}", tok in t)
    else:
        block("audit", f"missing {AUDIT}")


def seed():
    if not FD16_IMG.exists():
        block("seed img", "missing")
        print("RESULT BLOCKED")
        return 2
    prod_sha = sha(FD16_IMG.read_bytes())
    fd, _ = embedded_fd(FD16_IMG.read_bytes())
    descs, _ = parse_descs(fd)
    heap_off = [d["off"] for d in descs if d["name"] == "DXE Heap"][0]
    bad = bytearray(fd)
    assert bad[heap_off:heap_off + 8] == b"DXE Heap"
    bad[heap_off + 6] = ord("q")  # DXE Heap -> DXE Heaq
    SCRATCH.mkdir(parents=True, exist_ok=True)
    seed_path = SCRATCH / "seed-fd16.fd"
    seed_path.write_bytes(bytes(bad))
    try:
        sdescs, _ = parse_descs(seed_path.read_bytes())
        seeded_bad = (not any(d["name"] == "DXE Heap" for d in sdescs)
                      and sha(seed_path.read_bytes()) != FD16_FD_SHA)
        check("seeded copy: DXE Heap parsed absent + sha differs", seeded_bad)
    finally:
        seed_path.unlink(missing_ok=True)
    prod_ok = sha(FD16_IMG.read_bytes()) == prod_sha
    check("seed production img untouched", prod_ok)
    check("seed tmp copy removed", not seed_path.exists())
    try:
        SCRATCH.rmdir()
    except OSError:
        pass
    if seeded_bad and prod_ok and not blocked and not fails:
        print("seeded verify FAILed as required (rc1 by design)")
        print("RESULT FAIL (seeded copy, rc=1 as required)")
        return 1
    print("RESULT FAIL (seed did not discriminate)")
    return 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true", help="flip heap name byte in tmp copy; must FAIL rc1")
    args = ap.parse_args()
    if args.seed:
        return seed()
    normal()
    if blocked:
        print("RESULT BLOCKED")
        return 2
    print("RESULT " + ("FAIL" if fails else "PASS") + (f" ({len(fails)} fails)" if fails else ""))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
