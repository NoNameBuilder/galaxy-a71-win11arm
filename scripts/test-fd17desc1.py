#!/usr/bin/env python3
"""FD17DESC1 harness (stdlib only, read-only on out/, nice -n 10, <=30s).

Live re-parse of embedded FDs in out/Mu-hakios-fd17.img and
out/Mu-a71-boot16-fd16.img (+ orig for inherited R-attribution):
pinned img/FD sha+size, descriptor count 89 (FD17+FD16) / 71 (orig),
canonical table sha, DXE Heap 0x9A917000+0x012E9000 x1, diff
FD17-vs-FD16 common=89 only_FD17=0 only_FD16=0 changed=0 UNKNOWN=0,
FD17-vs-orig common=68 only_FD17=21 only_ORIG=3 (MEMMAP1 R-rows),
exact overlap set (4 pristine pairs), audit tokens.
Seed (--seed): tmp FD17 copy, heap name byte flipped, must FAIL rc1.
Exit 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import argparse, hashlib, struct, sys, zlib
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-fd17desc1"
FD17_IMG = ROOT / "out/Mu-hakios-fd17.img"
FD16_IMG = ROOT / "out/Mu-a71-boot16-fd16.img"
ORIG_IMG = ROOT / "out/Mu-hakios-orig.img"
AUDIT = ROOT / "FD17DESC1-AUDIT.md"
FD17_IMG_SHA = "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56"
FD17_IMG_SIZE = 1564672
FD17_FD_SHA = "1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c"
FD16_IMG_SHA = "daf48e92b02f971b05ef127f0d384d13c80e126b0bbb2a70f33b186bc7dc398a"
FD16_FD_SHA = "1b12a6d27987ad483dff83df5a90605fbdcc35f3ae3d22e5251b506e6e6fe36d"
ORIG_IMG_SHA = "82aad9fb61a666f9bed2690724eaacd032bdd5ae4c9c18706e9c2db8dfb07188"
ORIG_FD_SHA = "b908c66581218b2f500acc383b9b5a4d24cb557e60a9db745a8bd97f1ceec721"
TBL_SHA = "71271130f2f56ee962eda908b85a7e7ec4c9ffcf9ea7e44e0229181da945e7eb"
ORIG_TBL_SHA = "7430425217f8eda604c704ff29e00adefea470ccc55f75e5cb61b0d2dafb9c1e"
FD_SIZE = 3145728
EXPECT_OVERLAPS = {frozenset(("GPU_CC", "GPU_CPR")), frozenset(("MDSS", "DISP_CC")),
                   frozenset(("IMEM Base", "IMEM Cookie Base")), frozenset(("QTIMER", "APSS_WDT_TMR1"))}
EXPECT_OV_SIZES = {frozenset(("GPU_CC", "GPU_CPR")): 0x6000, frozenset(("MDSS", "DISP_CC")): 0x34000,
                   frozenset(("IMEM Base", "IMEM Cookie Base")): 0x1000,
                   frozenset(("QTIMER", "APSS_WDT_TMR1")): 0x100000}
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
    return plain[464:], d, ks


def parse_descs(d):
    """MEMMAP1 parser method: find b"SEC DEBUG/LOG\\x00", stride 0x48=72 B,
    name[32] NUL-terminated ASCII, <QQ Address/Length at +32/+40, stop on
    empty name or zero length; five <I at +48 (HobOption, ResourceType,
    ResourceAttribute, MemoryType, ArmAttributes) + 4 B pad at +68."""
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
    pairs, sizes, run_end, run_name = set(), {}, -1, None
    for d in srt:
        if d["addr"] < run_end:
            fs = frozenset((run_name, d["name"]))
            pairs.add(fs)
            sizes[fs] = run_end - d["addr"]
        if d["addr"] + d["length"] > run_end:
            run_end, run_name = d["addr"] + d["length"], d["name"]
    return pairs, sizes


def key(d):
    return (d["name"], d["addr"], d["length"], d["hob"], d["res"], d["attr"], d["memtype"], d["arm"])


def verify_side(tag, img_path, img_sha, fd_sha, tbl_sha, count, arr_exp, img_size=None):
    img = img_path.read_bytes()
    before = sha(img)
    check(f"{tag} img sha pinned", before == img_sha, before[:12])
    if img_size is not None:
        check(f"{tag} img size {img_size}", len(img) == img_size, str(len(img)))
    fd, dec, ks = embedded_fd(img)
    check(f"{tag} gzip EOF + unused DTB 388050", dec.eof and len(dec.unused_data) == 388050, f"ks={ks}")
    check(f"{tag} embedded FD sha pinned size 3145728", sha(fd) == fd_sha and len(fd) == FD_SIZE, sha(fd)[:12])
    descs, arr = parse_descs(fd)
    check(f"{tag} descriptor count {count} arr {arr_exp:#x}", len(descs) == count and arr == arr_exp,
          f"count={len(descs)} arr={arr:#x}")
    check(f"{tag} table raw sha pinned", sha(b"".join(d["raw"] for d in descs)) == tbl_sha,
          sha(b"".join(d["raw"] for d in descs))[:12])
    check(f"{tag} pads zero", all(d["pad"] == b"\x00\x00\x00\x00" for d in descs))
    check(f"{tag} tokens DXE Heap=3 Heap0=2 Upper=0",
          fd.count(b"DXE Heap") == 3 and fd.count(b"DXE Heap\x00") == 2 and fd.count(b"DXE Heap Upper") == 0,
          f"all={fd.count(b'DXE Heap')} heap0={fd.count(b'DXE Heap' + bytes([0]))}")
    check(f"{tag} img read-only hash stable", sha(img_path.read_bytes()) == before)
    return fd, descs


def heap_exact(descs):
    h = [d for d in descs if d["name"] == "DXE Heap"]
    return (len(h) == 1 and h[0]["addr"] == 0x9A917000 and h[0]["length"] == 0x012E9000
            and (h[0]["hob"], h[0]["res"], h[0]["attr"], h[0]["memtype"], h[0]["arm"]) == (1, 0, 0x703C07, 7, 1)
            and h[0]["off"] == 0xC850 and descs.index(h[0]) == 28)


def normal():
    for p, n in ((FD17_IMG, "fd17"), (FD16_IMG, "fd16"), (ORIG_IMG, "orig")):
        if not p.exists():
            block(n + " img", f"missing {p}")
    if blocked:
        return
    f17fd, d17 = verify_side("fd17", FD17_IMG, FD17_IMG_SHA, FD17_FD_SHA, TBL_SHA, 89, 0xC070, FD17_IMG_SIZE)
    f16fd, d16 = verify_side("fd16", FD16_IMG, FD16_IMG_SHA, FD16_FD_SHA, TBL_SHA, 89, 0xC070)
    _, od = verify_side("orig", ORIG_IMG, ORIG_IMG_SHA, ORIG_FD_SHA, ORIG_TBL_SHA, 71, 0xB070)
    check("fd17 DXE Heap 0x9A917000+0x012E9000 x1 idx28 off0xC850 fields", heap_exact(d17))
    check("fd16 DXE Heap 0x9A917000+0x012E9000 x1 idx28 off0xC850 fields", heap_exact(d16))
    check("no DXE Heap Upper parsed fd17/fd16", not any(d["name"] == "DXE Heap Upper" for d in d17 + d16))
    check("fd17 WLAN MSA parsed x1", sum(1 for d in d17 if d["name"] == "WLAN MSA") == 1)
    c17, c16, co = Counter(key(d) for d in d17), Counter(key(d) for d in d16), Counter(key(d) for d in od)
    common = sum((c17 & c16).values()); only17 = sum((c17 - c16).values()); only16 = sum((c16 - c17).values())
    check("diff fd17-vs-fd16 common=89 only_fd17=0 only_fd16=0 changed=0 UNKNOWN=0",
          common == 89 and only17 == 0 and only16 == 0, f"common={common} only_fd17={only17} only_fd16={only16}")
    check("fd17-vs-fd16 order+raw bytes identical",
          [key(d) for d in d17] == [key(d) for d in d16] and [d["raw"] for d in d17] == [d["raw"] for d in d16])
    check("fd17-vs-fd16 table sha identical pinned", sha(b"".join(d["raw"] for d in d17)) == TBL_SHA
          and sha(b"".join(d["raw"] for d in d16)) == TBL_SHA)
    common_o = sum((c17 & co).values()); only17_o = sum((c17 - co).values()); only_o = sum((co - c17).values())
    check("diff fd17-vs-orig common=68 only_fd17=21 only_orig=3 (MEMMAP1 R-rows)",
          common_o == 68 and only17_o == 21 and only_o == 3,
          f"common={common_o} only_fd17={only17_o} only_orig={only_o}")
    check("cap128 margin 39 both fd17/fd16", 128 - len(d17) == 39 and 128 - len(d16) == 39)
    check("Conv totals fd17/fd16 0x125415000",
          sum(d["length"] for d in d17 if d["memtype"] == 7) == 0x125415000
          and sum(d["length"] for d in d16 if d["memtype"] == 7) == 0x125415000)
    p17, s17 = overlaps_of(d17); p16, s16 = overlaps_of(d16)
    check("OVERLAPS-4-PRISTINE-UNCHANGED exact set+sizes both sides",
          p17 == EXPECT_OVERLAPS and p16 == EXPECT_OVERLAPS and s17 == EXPECT_OV_SIZES and s16 == EXPECT_OV_SIZES,
          f"fd17={sorted((tuple(sorted(x)), hex(y)) for x, y in s17.items())}")
    if AUDIT.exists():
        t = AUDIT.read_text(errors="ignore")
        for tok in ("FD17DESC-IDENTICAL-FD16", FD17_IMG_SHA, FD17_FD_SHA, FD16_FD_SHA, FD16_IMG_SHA,
                    TBL_SHA, ORIG_TBL_SHA, "0x9A917000", "0x012E9000", "0xC070", "0xC850",
                    "OVERLAPS-4-PRISTINE-UNCHANGED", "UNKNOWN=0", "common=89", "only_fd17=0", "only_fd16=0",
                    "R08=1", "R09=3", "R11=3", "R12=13", "R18=1", "count 89", "1564672", "3145728"):
            check(f"audit token {tok[:44]}", tok in t)
    else:
        block("audit", f"missing {AUDIT}")


def seed():
    if not FD17_IMG.exists():
        block("seed img", "missing")
        print("RESULT BLOCKED")
        return 2
    prod_sha = sha(FD17_IMG.read_bytes())
    fd, _, _ = embedded_fd(FD17_IMG.read_bytes())
    descs, _ = parse_descs(fd)
    heap_off = [d["off"] for d in descs if d["name"] == "DXE Heap"][0]
    bad = bytearray(fd)
    assert bad[heap_off:heap_off + 8] == b"DXE Heap"
    bad[heap_off + 6] = ord("q")  # DXE Heap -> DXE Heaq (token flipped in tmp copy)
    SCRATCH.mkdir(parents=True, exist_ok=True)
    seed_path = SCRATCH / "seed-fd17.fd"
    seed_path.write_bytes(bytes(bad))
    seeded_bad = False
    try:
        sdescs, _ = parse_descs(seed_path.read_bytes())
        seeded_bad = (not any(d["name"] == "DXE Heap" for d in sdescs)
                      and sha(seed_path.read_bytes()) != FD17_FD_SHA
                      and sha(b"".join(d["raw"] for d in sdescs)) != TBL_SHA)
        check("seeded copy: DXE Heap parsed absent + fd/table sha differ", seeded_bad)
    finally:
        seed_path.unlink(missing_ok=True)
    prod_ok = sha(FD17_IMG.read_bytes()) == prod_sha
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
