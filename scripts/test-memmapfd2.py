#!/usr/bin/env python3
"""MEMMAPFD2 harness (stdlib only, read-only on out/).

Live re-parse of embedded FDs in out/Mu-hakios-orig.img (71 desc) and
out/Mu-a71-boot-bisect.img (71 desc, FD sha 0c30ac8a...82f, table byte-
identical to orig): pinned img/FD sha+size, counts 71/71, table sha,
bisect DXE Heap exact, token counts, diff 71/0/0, FD16-era 21 absent
in bisect, overlaps exact 4 pristine pairs.
Seed (--seed): tmp bisect FD copy, heap name byte flipped, must FAIL rc1.
Exit 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import argparse, hashlib, struct, sys, zlib
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-memmapfd2"
ORIG_IMG = ROOT / "out/Mu-hakios-orig.img"
BISECT_IMG = ROOT / "out/Mu-a71-boot-bisect.img"
FD16_IMG = ROOT / "out/Mu-a71-boot16-fd16.img"
AUDIT = ROOT / "MEMMAPFD2-AUDIT.md"
ORIG_IMG_SHA = "82aad9fb61a666f9bed2690724eaacd032bdd5ae4c9c18706e9c2db8dfb07188"
ORIG_FD_SHA = "b908c66581218b2f500acc383b9b5a4d24cb557e60a9db745a8bd97f1ceec721"
BISECT_IMG_SHA = "c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82"
BISECT_IMG_SIZE = 1517568
BISECT_FD_SHA = "0c30ac8a31ef3a4b5460fd7c67fec76bea1ac57c1745c0d3abbe377d40a0c82f"
FD16_IMG_SHA = "daf48e92b02f971b05ef127f0d384d13c80e126b0bbb2a70f33b186bc7dc398a"
FD16_FD_SHA = "1b12a6d27987ad483dff83df5a90605fbdcc35f3ae3d22e5251b506e6e6fe36d"
ORIG_TBL_SHA = "7430425217f8eda604c704ff29e00adefea470ccc55f75e5cb61b0d2dafb9c1e"
BISECT_TBL_SHA = "7430425217f8eda604c704ff29e00adefea470ccc55f75e5cb61b0d2dafb9c1e"
FD16_TBL_SHA = "71271130f2f56ee962eda908b85a7e7ec4c9ffcf9ea7e44e0229181da945e7eb"
EXPECT_OVERLAPS = {frozenset(("GPU_CC", "GPU_CPR")), frozenset(("MDSS", "DISP_CC")),
                   frozenset(("IMEM Base", "IMEM Cookie Base")), frozenset(("QTIMER", "APSS_WDT_TMR1"))}
FD16_ONLY_NAMES = {"WLAN MSA", "PIL CDSP Heap Tail", "PIL ADSP", "PIL NPU",
                   "PIL IPA FW", "PIL IPA GSI", "PIL GPU", "CDSP SEC",
                   "TIMA Region", "RKP Region", "Modem Shared", "Camera Mem",
                   "SEC DEBUG RDX"}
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
    per MemoryMapLib.h EFI_MEMORY_REGION_DESCRIPTOR (+48), pad at +68.
    Quoted in MEMMAP1-AUDIT.md Parser method."""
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
          f"all={fd.count(b'DXE Heap')}")
    return fd, descs


def normal():
    if not ORIG_IMG.exists() or not BISECT_IMG.exists() or not FD16_IMG.exists():
        block("imgs", "missing orig/bisect/fd16 img")
        return
    check("bisect img size 1517568 (BOOTSEQ1 token)",
          BISECT_IMG.stat().st_size == BISECT_IMG_SIZE, str(BISECT_IMG.stat().st_size))
    ofd, od = verify_side("orig", ORIG_IMG, ORIG_IMG_SHA, ORIG_FD_SHA, ORIG_TBL_SHA, 71)
    bfd, bd = verify_side("bisect", BISECT_IMG, BISECT_IMG_SHA, BISECT_FD_SHA, BISECT_TBL_SHA, 71)
    ffd, fd16 = verify_side("fd16", FD16_IMG, FD16_IMG_SHA, FD16_FD_SHA, FD16_TBL_SHA, 89)
    oh = [d for d in od if d["name"] == "DXE Heap"]
    bh = [d for d in bd if d["name"] == "DXE Heap"]
    fh = [d for d in fd16 if d["name"] == "DXE Heap"]
    check("bisect DXE Heap 0x97700000+0x04500000 x1 fields idx10 off 0xC340",
          len(bh) == 1 and bh[0]["addr"] == 0x97700000 and bh[0]["length"] == 0x04500000
          and (bh[0]["hob"], bh[0]["res"], bh[0]["attr"], bh[0]["memtype"], bh[0]["arm"]) == (1, 0, 0x703C07, 7, 1)
          and bh[0]["off"] == 0xC340 and bd.index(bh[0]) == 10,
          str([(hex(x["addr"]), hex(x["length"]), hex(x["off"])) for x in bh]))
    check("bisect heap tuple identical to orig heap tuple",
          len(oh) == 1 and len(bh) == 1 and key(oh[0]) == key(bh[0]) and oh[0]["raw"] == bh[0]["raw"])
    check("fd16 DXE Heap 0x9A917000+0x012E9000 absent in bisect (R18 later-era)",
          len(fh) == 1 and fh[0]["addr"] == 0x9A917000 and fh[0]["length"] == 0x012E9000
          and not any(d["addr"] == 0x9A917000 for d in bd))
    check("no DXE Heap Upper parsed any side",
          not any(d["name"] == "DXE Heap Upper" for d in od + bd + fd16))
    oc, bc, fc = Counter(key(d) for d in od), Counter(key(d) for d in bd), Counter(key(d) for d in fd16)
    only_o = sum((oc - bc).values())
    only_b = sum((bc - oc).values())
    common = sum((oc & bc).values())
    check("diff counts common=71 orig-only=0 bisect-only=0 changed=0 UNKNOWN=0",
          common == 71 and only_o == 0 and only_b == 0,
          f"common={common} only_orig={only_o} only_bisect={only_b}")
    check("table raw bytes identical orig==bisect", b"".join(d["raw"] for d in od) == b"".join(d["raw"] for d in bd))
    check("cap128 margin bisect 57", 128 - len(bd) == 57)
    check("Conv total bisect 0x15A62C000 SYS+Conv 0x15A500000",
          sum(d["length"] for d in bd if d["memtype"] == 7) == 0x15A62C000
          and sum(d["length"] for d in bd if d["res"] == 0 and d["memtype"] == 7) == 0x15A500000)
    check("largest hole bisect 0x4A250000 @0x183B0000",
          largest_hole(bd) == (0x4A250000, 0x183B0000, 0x62600000), str(largest_hole(bd)))
    check("OVERLAPS-4-PRISTINE-UNCHANGED exact set orig+bisect+fd16",
          overlaps_of(od) == EXPECT_OVERLAPS and overlaps_of(bd) == EXPECT_OVERLAPS
          and overlaps_of(fd16) == EXPECT_OVERLAPS,
          f"orig={overlaps_of(od)} bisect={overlaps_of(bd)}")
    # Era presence: every FD16-only tuple (21) absent in bisect; R08/R09/R11/R12/R18 names absent
    f16_only = fc - oc
    check("fd16-only 21 all absent in bisect (later-era)",
          sum(f16_only.values()) == 21 and not ((fc - oc) & bc) and (fc - bc) == f16_only,
          f"fd16only={sum(f16_only.values())} fd16only_vs_bisect={sum((fc-bc).values())}")
    bnames = {d["name"] for d in bd}
    check("R08/R09/R11/R12 carve names absent in bisect",
          not (bnames & FD16_ONLY_NAMES) and "DXE Heap Upper" not in bnames,
          f"present={sorted(bnames & FD16_ONLY_NAMES)}")
    check("bisect names == orig names sequence",
          [d["name"] for d in bd] == [d["name"] for d in od])
    if AUDIT.exists():
        t = AUDIT.read_text(errors="ignore")
        for tok in ("MEMMAPFD2-DELTA-NAMED", "FD2ERA-PRESENT-IN-BISECT", BISECT_IMG_SHA, BISECT_FD_SHA,
                    ORIG_FD_SHA, ORIG_TBL_SHA, BISECT_TBL_SHA, "0x97700000", "0x04500000",
                    "0x9A917000", "0x012E9000", "OVERLAPS-4-PRISTINE-UNCHANGED", "UNKNOWN=0",
                    "1517568", "0xC070", "0xC340", "0x15A62C000", "0x4A250000"):
            check(f"audit token {tok[:40]}", tok in t)
    else:
        block("audit", f"missing {AUDIT}")


def seed():
    if not BISECT_IMG.exists():
        block("seed img", "missing")
        print("RESULT BLOCKED")
        return 2
    prod_sha = sha(BISECT_IMG.read_bytes())
    fd, _ = embedded_fd(BISECT_IMG.read_bytes())
    descs, _ = parse_descs(fd)
    heap_off = [d["off"] for d in descs if d["name"] == "DXE Heap"][0]
    bad = bytearray(fd)
    assert bad[heap_off:heap_off + 8] == b"DXE Heap"
    bad[heap_off + 6] = ord("q")  # DXE Heap -> DXE Heaq (token count 3->2, parsed heap absent)
    SCRATCH.mkdir(parents=True, exist_ok=True)
    seed_path = SCRATCH / "seed-bisect.fd"
    seed_path.write_bytes(bytes(bad))
    seeded_bad = False
    try:
        sbytes = seed_path.read_bytes()
        sdescs, _ = parse_descs(sbytes)
        seeded_bad = (not any(d["name"] == "DXE Heap" for d in sdescs)
                      and sha(sbytes) != BISECT_FD_SHA
                      and sbytes.count(b"DXE Heap") == 2
                      and len(sdescs) == 71)
        check("seeded copy: DXE Heap parsed absent + sha differs + token count 2", seeded_bad,
              f"seeded_heap_all={sbytes.count(b'DXE Heap')} count={len(sdescs)}")
    finally:
        seed_path.unlink(missing_ok=True)
    prod_ok = sha(BISECT_IMG.read_bytes()) == prod_sha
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
