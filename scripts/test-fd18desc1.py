#!/usr/bin/env python3
"""FD18DESC1 harness (stdlib only, read-only on out/, nice -n 10, <=30s).

Live re-parse of embedded FDs in out/Mu-hakios-fd18.img (pin from
FD18BUILD1) and out/Mu-hakios-fd17.img (pin from FD17DESC1) per
MEMMAP1/FD17DESC1 parser method (quoted below): pinned img/FD sha+size,
count=89, FD18 table sha, diff common=83 only_fd18=6 only_fd17=6
changed-range=1 renamed=5, FD18 dup census distinct=89 (D3 names x1),
DXE Heap idx28 0x9a917000+0x12e9000 both, QTIMER len change, overlaps=4.
Seed (--seed): tmp FD18 copy, Kernel 2 name byte flipped, must FAIL rc1.
Exit 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import argparse, hashlib, struct, sys, zlib
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-fd18desc1"
FD18_IMG = ROOT / "out/Mu-hakios-fd18.img"
FD17_IMG = ROOT / "out/Mu-hakios-fd17.img"
AUDIT = ROOT / "FD18DESC1-AUDIT.md"
BUILD_AUDIT = ROOT / "FD18BUILD1-AUDIT.md"
FD18_IMG_SHA = "981321046441cc57396c9d7c8743e624c9aba139efef1b8a871b74a6b46e4a41"
FD18_FD_SHA = "e272a56637199fcdaab01320cd7f1da1f3d298661721479dcbcf9b95d83f97d4"
FD18_TBL_SHA = "b3c605269ad0fc2710bd5d1d5bfab9cfd66edf80153362e3450997922f31d460"
FD17_IMG_SHA = "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56"
FD17_FD_SHA = "1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c"
FD17_TBL_SHA = "71271130f2f56ee962eda908b85a7e7ec4c9ffcf9ea7e44e0229181da945e7eb"
FD_SIZE = 3145728
IMG_SIZE = 1564672
DIFF_IDX = [5, 8, 10, 12, 16, 84]
RENAMED = [  # idx, addr, len, fd17 name -> fd18 name (D3)
    (5, 0xA4C00000, 0x0B500000, "DRAM Above Kernel", "DRAM Above Kernel 2"),
    (8, 0xB0400000, 0x09C00000, "DRAM Above Kernel", "DRAM Above Kernel 3"),
    (10, 0xC0000000, 0x02000000, "DRAM Above Kernel", "DRAM Above Kernel 4"),
    (12, 0xE7800000, 0x08800000, "DRAM Above Kernel", "DRAM Above Kernel 5"),
    (16, 0x105900000, 0xF7200000, "DRAM Above Payload", "DRAM Above Payload 2"),
]
EXPECT_OV_SIZES = {frozenset(("GPU_CC", "GPU_CPR")): 0x6000, frozenset(("MDSS", "DISP_CC")): 0x34000,
                   frozenset(("IMEM Base", "IMEM Cookie Base")): 0x1000,
                   frozenset(("QTIMER", "APSS_WDT_TMR1")): 0xF0000}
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
    """MEMMAP1/FD17DESC1 parser method (quoted): find b"SEC DEBUG/LOG\\x00",
    stride 0x48=72 B records: name[32] NUL-terminated ASCII, <QQ
    Address/Length at +32/+40, stop on empty name or zero length; five
    <I at +48 (HobOption, ResourceType, ResourceAttribute, MemoryType,
    ArmAttributes) + 4 B zero pad at +68."""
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
    """MEMMAP1 method: sorted-by-address running-max-end scan."""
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


def verify_side(tag, path, img_sha, fd_sha, tbl_sha, ks_exp):
    img = path.read_bytes()
    before = sha(img)
    check(f"{tag} img sha pinned size 1564672", before == img_sha and len(img) == IMG_SIZE, before[:12])
    fd, dec, ks = embedded_fd(img)
    check(f"{tag} gzip EOF + unused DTB 388050 ks={ks_exp}",
          dec.eof and len(dec.unused_data) == 388050 and ks == ks_exp, f"ks={ks}")
    check(f"{tag} embedded FD sha pinned size 3145728", sha(fd) == fd_sha and len(fd) == FD_SIZE, sha(fd)[:16])
    descs, arr = parse_descs(fd)
    tbl = sha(b"".join(d["raw"] for d in descs))
    check(f"{tag} count=89 arr=0xc070 tbl pinned", len(descs) == 89 and arr == 0xC070 and tbl == tbl_sha,
          f"count={len(descs)} arr={arr:#x} tbl={tbl}")
    check(f"{tag} pads zero", all(d["pad"] == b"\x00\x00\x00\x00" for d in descs))
    check(f"{tag} img read-only hash stable", sha(path.read_bytes()) == before)
    return descs


def heap_exact(descs):
    h = [(i, d) for i, d in enumerate(descs) if d["name"] == "DXE Heap"]
    return (len(h) == 1 and h[0][0] == 28 and h[0][1]["off"] == 0xC850
            and h[0][1]["addr"] == 0x9A917000 and h[0][1]["length"] == 0x012E9000
            and (h[0][1]["hob"], h[0][1]["res"], h[0][1]["attr"], h[0][1]["memtype"], h[0][1]["arm"])
            == (1, 0, 0x703C07, 7, 1))


def normal():
    for p in (FD18_IMG, FD17_IMG, AUDIT, BUILD_AUDIT):
        if not p.exists():
            block(str(p), "missing")
    if blocked:
        return
    d18 = verify_side("fd18", FD18_IMG, FD18_IMG_SHA, FD18_FD_SHA, FD18_TBL_SHA, 1559353)
    d17 = verify_side("fd17", FD17_IMG, FD17_IMG_SHA, FD17_FD_SHA, FD17_TBL_SHA, 1559184)
    check("fd18 DXE Heap idx28 off0xc850 0x9a917000+0x12e9000 fields", heap_exact(d18))
    check("fd17 DXE Heap idx28 off0xc850 0x9a917000+0x12e9000 fields", heap_exact(d17))
    check("heap identical fd18==fd17", [key(d) for d in d18 if d["name"] == "DXE Heap"]
          == [key(d) for d in d17 if d["name"] == "DXE Heap"])
    # Task 2: duplicate census FD18 (D3 names per D3FD17CHECK1).
    c18n = Counter(d["name"] for d in d18)
    c17n = Counter(d["name"] for d in d17)
    print(f"FD18 FREQ distinct={len(c18n)} total={sum(c18n.values())} "
          f"Kernel={c18n.get('DRAM Above Kernel',0)} Kernel2={c18n.get('DRAM Above Kernel 2',0)} "
          f"Kernel3={c18n.get('DRAM Above Kernel 3',0)} Kernel4={c18n.get('DRAM Above Kernel 4',0)} "
          f"Kernel5={c18n.get('DRAM Above Kernel 5',0)} Payload={c18n.get('DRAM Above Payload',0)} "
          f"Payload2={c18n.get('DRAM Above Payload 2',0)}")
    print(f"FD17 FREQ distinct={len(c17n)} Kernel={c17n.get('DRAM Above Kernel',0)} "
          f"Payload={c17n.get('DRAM Above Payload',0)} (D3FD17CHECK1 pins)")
    check("fd18 duplicates gone distinct=89 no name >1", len(c18n) == 89 and max(c18n.values()) == 1)
    want18 = {"DRAM Above Kernel": 1, "DRAM Above Kernel 2": 1, "DRAM Above Kernel 3": 1,
              "DRAM Above Kernel 4": 1, "DRAM Above Kernel 5": 1,
              "DRAM Above Payload": 1, "DRAM Above Payload 2": 1}
    check("fd18 D3 names x1 each bare+2..5/Payload2", all(c18n.get(k) == v for k, v in want18.items()),
          str({k: c18n.get(k, 0) for k in want18}))
    check("fd17 D3 duplicates present Kernel x5 Payload x2 distinct=84",
          c17n["DRAM Above Kernel"] == 5 and c17n["DRAM Above Payload"] == 2 and len(c17n) == 84)
    for idx, addr, ln, old, new in RENAMED:
        d_new, d_old = d18[idx], d17[idx]
        print(f"RENAMED idx={idx} base={addr:#x} len={ln:#x} fd17={old!r} fd18={new!r}")
        check(f"renamed idx{idx} {new!r} same addr/len/fields",
              d_new["name"] == new and d_old["name"] == old and d_new["addr"] == addr and d_new["length"] == ln
              and key(d_new)[3:] == key(d_old)[3:] and d_new["off"] == d_old["off"])
    # QTIMER changed-range (D4).
    q18, q17 = d18[84], d17[84]
    print(f"QTIMER fd18 idx84 off={q18['off']:#x} {q18['addr']:#x}+{q18['length']:#x} "
          f"fd17 {q17['addr']:#x}+{q17['length']:#x}")
    check("QTIMER changed-range idx84 0x17c00000 len 0x110000->0x100000 same fields",
          q18["name"] == q17["name"] == "QTIMER" and q18["addr"] == q17["addr"] == 0x17C00000
          and q17["length"] == 0x110000 and q18["length"] == 0x100000 and key(q18)[3:] == key(q17)[3:])
    # Task 2: tuple-multiset diff.
    c18, c17 = Counter(key(d) for d in d18), Counter(key(d) for d in d17)
    common = sum((c18 & c17).values()); only18 = sum((c18 - c17).values()); only17 = sum((c17 - c18).values())
    print(f"DIFF common={common} only_fd18={only18} only_fd17={only17}")
    for kk in sorted((c18 - c17).elements()):
        print(f"ONLY-FD18 {kk[0]!r} {kk[1]:#x}+{kk[2]:#x} hob={kk[3]} res={kk[4]} attr={kk[5]:#x} mem={kk[6]} arm={kk[7]}")
    for kk in sorted((c17 - c18).elements()):
        print(f"ONLY-FD17 {kk[0]!r} {kk[1]:#x}+{kk[2]:#x} hob={kk[3]} res={kk[4]} attr={kk[5]:#x} mem={kk[6]} arm={kk[7]}")
    check("diff common=83 only_fd18=6 only_fd17=6", common == 83 and only18 == 6 and only17 == 6)
    # changed-range = same name+addr, len/fields differ; renamed = same addr+len, name differs.
    changed = [d17[i] for i in range(89) if d17[i]["name"] == d18[i]["name"] and d17[i]["addr"] == d18[i]["addr"]
               and key(d17[i]) != key(d18[i])]
    renamed_n = [i for i in range(89) if d17[i]["addr"] == d18[i]["addr"] and d17[i]["length"] == d18[i]["length"]
                 and d17[i]["name"] != d18[i]["name"]]
    check("changed-range=1 renamed=5", len(changed) == 1 and changed[0]["name"] == "QTIMER" and len(renamed_n) == 5,
          f"changed={[d['name'] for d in changed]} renamed_idx={renamed_n}")
    diff_idx = [i for i in range(89) if d18[i]["raw"] != d17[i]["raw"]]
    check("positional diff idx [5,8,10,12,16,84] other 83 raw identical in order",
          diff_idx == DIFF_IDX, f"diff_idx={diff_idx}")
    # Task 3: overlaps (count only in verdict; sizes asserted live).
    p18, s18 = overlaps_of(d18); p17, s17 = overlaps_of(d17)
    print(f"OVERLAPS fd18 count={len(p18)} fd17 count={len(p17)} sizes_fd18="
          f"{sorted((tuple(sorted(x)), hex(y)) for x, y in s18.items())}")
    check("overlaps=4 both, fd18 size set exact (QTIMER 0xf0000)",
          len(p18) == 4 and len(p17) == 4 and s18 == EXPECT_OV_SIZES
          and s17[frozenset(("QTIMER", "APSS_WDT_TMR1"))] == 0x100000)
    # G5 relation tokens (FD18BUILD1 verbatim detail must be in this audit).
    bt = BUILD_AUDIT.read_text(errors="ignore")
    check("FD18BUILD1 G5 FAIL verbatim pin present",
          "G5 checker 77/0/42 rc0: FAIL counts (actual 16/0/255 patched, 16/0/247 baseline" in bt)
    t = AUDIT.read_text(errors="ignore")
    for tok in ("FD18DESC-DIFF-NAMED", FD18_IMG_SHA, FD18_FD_SHA, FD18_TBL_SHA,
                FD17_IMG_SHA, FD17_FD_SHA, FD17_TBL_SHA, "count=89", "common=83",
                "only_fd18=6", "only_fd17=6", "changed-range=1", "renamed=5",
                "distinct=89", "0x9a917000", "0x12e9000", "idx28", "0xc850",
                "overlaps=4", "16/0/255", "0x100000", "0x110000", "0xf0000",
                "DRAM Above Kernel 2", "DRAM Above Payload 2", "1564672", "3145728"):
        check(f"audit token {tok[:44]}", tok in t)


def seed():
    if not FD18_IMG.exists():
        block("seed img", "missing")
        print("RESULT BLOCKED")
        return 2
    prod_sha = sha(FD18_IMG.read_bytes())
    fd, _, _ = embedded_fd(FD18_IMG.read_bytes())
    descs, _ = parse_descs(fd)
    seg2 = [d for d in descs if d["name"] == "DRAM Above Kernel 2"][0]
    bad = bytearray(fd)
    assert bad[seg2["off"]:seg2["off"] + 19] == b"DRAM Above Kernel 2"
    bad[seg2["off"] + 18] = ord("x")  # ...Kernel 2 -> ...Kernel x (tmp copy only)
    SCRATCH.mkdir(parents=True, exist_ok=True)
    seed_path = SCRATCH / "seed-fd18.fd"
    seed_path.write_bytes(bytes(bad))
    seeded_bad = False
    try:
        sdescs, _ = parse_descs(seed_path.read_bytes())
        scounts = Counter(d["name"] for d in sdescs)
        seeded_bad = (scounts.get("DRAM Above Kernel 2", 0) == 0
                      and scounts.get("DRAM Above Kernel x", 0) == 1
                      and sha(seed_path.read_bytes()) != FD18_FD_SHA
                      and sha(b"".join(d["raw"] for d in sdescs)) != FD18_TBL_SHA)
        print(f"SEED Kernel2={scounts.get('DRAM Above Kernel 2',0)} Kernelx={scounts.get('DRAM Above Kernel x',0)} seeded_bad={seeded_bad}")
        check("seeded copy: Kernel 2 absent + fd/table sha differ", seeded_bad)
    finally:
        seed_path.unlink(missing_ok=True)
    prod_ok = sha(FD18_IMG.read_bytes()) == prod_sha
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
    ap.add_argument("--seed", action="store_true", help="flip Kernel 2 name byte in tmp copy; must FAIL rc1")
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
