#!/usr/bin/env python3
"""CHANGEDESC1 harness (stdlib only, read-only on out/, nice -n 10, <=30s).

Live re-parse of embedded FDs in out/Mu-hakios-fd18.img and
out/Mu-hakios-fd17.img per MEMMAP1/FD18DESC1 parser method (quoted below):
pinned img sha MATCH first, counts 89=89, common=83 only_fd18=6
only_fd17=6 changed-range=1 renamed=5, changed row idx84 QTIMER
0x17c00000 len 0x110000->0x100000, heap idx28 identical, overlaps=4.
Seed (--seed): tmp FD18 copy, QTIMER name byte flipped, must FAIL rc1.
Exit 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import argparse, hashlib, struct, sys, zlib
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-changedesc1"
FD18_IMG = ROOT / "out/Mu-hakios-fd18.img"
FD17_IMG = ROOT / "out/Mu-hakios-fd17.img"
AUDIT = ROOT / "CHANGEDESC1-AUDIT.md"
D4_PATCH = ROOT / "patches/silicbug1-d4-qtimer-skipdebug.patch"
D2_PATCH = ROOT / "patches/silicbug1-d2-framebuffer-zero.patch"
D3_PATCH = ROOT / "patches/silicbug1-d3-dram-unique.patch"
FD18_IMG_SHA = "981321046441cc57396c9d7c8743e624c9aba139efef1b8a871b74a6b46e4a41"
FD18_FD_SHA = "e272a56637199fcdaab01320cd7f1da1f3d298661721479dcbcf9b95d83f97d4"
FD18_TBL_SHA = "b3c605269ad0fc2710bd5d1d5bfab9cfd66edf80153362e3450997922f31d460"
FD17_IMG_SHA = "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56"
FD17_FD_SHA = "1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c"
FD17_TBL_SHA = "71271130f2f56ee962eda908b85a7e7ec4c9ffcf9ea7e44e0229181da945e7eb"
FD_SIZE, IMG_SIZE = 3145728, 1564672
RENAMED_IDX = [5, 8, 10, 12, 16]
# idx, addr, len, fd17 name, fd18 name (D3 renames, same addr/len/fields)
RENAMED = [
    (5, 0xA4C00000, 0x0B500000, "DRAM Above Kernel", "DRAM Above Kernel 2"),
    (8, 0xB0400000, 0x09C00000, "DRAM Above Kernel", "DRAM Above Kernel 3"),
    (10, 0xC0000000, 0x02000000, "DRAM Above Kernel", "DRAM Above Kernel 4"),
    (12, 0xE7800000, 0x08800000, "DRAM Above Kernel", "DRAM Above Kernel 5"),
    (16, 0x105900000, 0xF7200000, "DRAM Above Payload", "DRAM Above Payload 2"),
]
Q_IDX, Q_ADDR, Q_LEN17, Q_LEN18 = 84, 0x17C00000, 0x110000, 0x100000
EXPECT_OV_SIZES = {frozenset(("GPU_CC", "GPU_CPR")): 0x6000, frozenset(("MDSS", "DISP_CC")): 0x34000,
                   frozenset(("IMEM Base", "IMEM Cookie Base")): 0x1000,
                   frozenset(("QTIMER", "APSS_WDT_TMR1")): 0xF0000}
fails, blocked = [], False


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
    ok = check(f"{tag} img sha MATCH pin size 1564672 (mismatch headline STOP if not)",
               before == img_sha and len(img) == IMG_SIZE, before)
    if not ok:
        print(f"MISMATCH HEADLINE {tag} live={before} pin={img_sha}")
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
    for p in (FD18_IMG, FD17_IMG, AUDIT, D4_PATCH, D2_PATCH, D3_PATCH):
        if not p.exists():
            block(str(p), "missing")
    if blocked:
        return
    d18 = verify_side("fd18", FD18_IMG, FD18_IMG_SHA, FD18_FD_SHA, FD18_TBL_SHA, 1559353)
    d17 = verify_side("fd17", FD17_IMG, FD17_IMG_SHA, FD17_FD_SHA, FD17_TBL_SHA, 1559184)
    check("heap identical idx28 0x9a917000+0x12e9000 both exact",
          heap_exact(d18) and heap_exact(d17)
          and [key(d) for d in d18 if d["name"] == "DXE Heap"] == [key(d) for d in d17 if d["name"] == "DXE Heap"])
    # Task 2: single changed-range row (same name+addr, len/fields differ).
    changed = [i for i in range(89) if d17[i]["name"] == d18[i]["name"] and d17[i]["addr"] == d18[i]["addr"]
               and key(d17[i]) != key(d18[i])]
    q17, q18 = d17[Q_IDX], d18[Q_IDX]
    print(f"CHANGED idx={Q_IDX} name={q18['name']!r} off17={q17['off']:#x} off18={q18['off']:#x} "
          f"fd17 {q17['addr']:#x}+{q17['length']:#x} fd18 {q18['addr']:#x}+{q18['length']:#x} "
          f"delta_len={q18['length']-q17['length']:#x} fields17={key(q17)[3:]} fields18={key(q18)[3:]}")
    check("changed-range=1 exactly idx84 QTIMER same name/addr/fields, len diff only",
          changed == [Q_IDX] and q17["name"] == q18["name"] == "QTIMER"
          and q17["addr"] == q18["addr"] == Q_ADDR and key(q17)[3:] == key(q18)[3:]
          and (q17["hob"], q17["res"], q17["attr"], q17["memtype"], q17["arm"]) == (2, 1, 0x400, 11, 6),
          f"changed_idx={changed}")
    check("QTIMER exact fd17 0x17c00000+0x110000 fd18 0x17c00000+0x100000 delta -0x10000",
          (q17["addr"], q17["length"]) == (Q_ADDR, Q_LEN17) and (q18["addr"], q18["length"]) == (Q_ADDR, Q_LEN18)
          and q18["length"] - q17["length"] == -0x10000)
    # Task 2 attribution: name QTIMER -> D4 patch header/-/+ lines; D2 negative.
    d4 = D4_PATCH.read_text(errors="ignore")
    d2 = D2_PATCH.read_text(errors="ignore")
    d3 = D3_PATCH.read_text(errors="ignore")
    for tok in ("D4 -- skipped-overlap DEBUG + QTIMER coarse-entry shrink",
                "QTIMER length 0x00110000 -> 0x00100000",
                '-  {"QTIMER", 0x17C00000, 0x00110000', '+  {"QTIMER", 0x17C00000, 0x00100000'):
        check(f"D4 patch token {tok[:48]}", tok in d4)
    check("D2 patch is ClearFrameBuffer Sec.c fix, no QTIMER descriptor target",
          "ClearFrameBuffer" in d2 and "QTIMER" not in d2)
    check("changed name QTIMER matches D4 target, not D2 (Display Reserved/Sec.c)",
          q18["name"] == "QTIMER" and "QTIMER" in d4.splitlines()[0])
    for tok in ('{"DRAM Above Kernel 2", 0xA4C00000, 0x0B500000', '{"DRAM Above Kernel 3", 0xB0400000, 0x09C00000',
                '{"DRAM Above Kernel 4", 0xC0000000, 0x02000000', '{"DRAM Above Kernel 5", 0xE7800000, 0x08800000',
                '{"DRAM Above Payload 2", 0x105900000, 0xF7200000'):
        check(f"D3 patch +line {tok[:44]}", tok in d3)
    # Task 3: tuple-multiset diff + positional only-lists (idx order).
    c18, c17 = Counter(key(d) for d in d18), Counter(key(d) for d in d17)
    common = sum((c18 & c17).values()); only18n = sum((c18 - c17).values()); only17n = sum((c17 - c18).values())
    print(f"DIFF common={common} only_fd18={only18n} only_fd17={only17n}")
    print(f"ONLY-FD18 positional: {[(i, d18[i]['name'], hex(d18[i]['addr']), hex(d18[i]['length'])) for i in range(89) if d18[i]['raw'] != d17[i]['raw']]}")
    print(f"ONLY-FD17 positional: {[(i, d17[i]['name'], hex(d17[i]['addr']), hex(d17[i]['length'])) for i in range(89) if d18[i]['raw'] != d17[i]['raw']]}")
    check("diff common=83 only_fd18=6 only_fd17=6", common == 83 and only18n == 6 and only17n == 6)
    exp18 = [(i, nm, a, l) for i, a, l, _o, nm in RENAMED] + [(Q_IDX, "QTIMER", Q_ADDR, Q_LEN18)]
    exp17 = [(i, o, a, l) for i, a, l, o, _n in RENAMED] + [(Q_IDX, "QTIMER", Q_ADDR, Q_LEN17)]
    got18 = [(i, d18[i]["name"], d18[i]["addr"], d18[i]["length"]) for i in range(89) if d18[i]["raw"] != d17[i]["raw"]]
    got17 = [(i, d17[i]["name"], d17[i]["addr"], d17[i]["length"]) for i in range(89) if d18[i]["raw"] != d17[i]["raw"]]
    check("only_fd18 positional list exact = 5 D3 new names + QTIMER(0x100000)", got18 == exp18, str(got18))
    check("only_fd17 positional list exact = 4x bare Kernel + bare Payload + QTIMER(0x110000)", got17 == exp17, str(got17))
    check("only lists == tuple-multiset diff elements (positional tuples)",
          sorted((nm, a, l) for _i, nm, a, l in got18) == sorted(k[:3] for k in (c18 - c17).elements())
          and sorted((nm, a, l) for _i, nm, a, l in got17) == sorted(k[:3] for k in (c17 - c18).elements()))
    # Renamed=5 reconciliation arithmetic + distinct-name method distortion.
    renamed_n = [i for i in range(89) if d17[i]["addr"] == d18[i]["addr"] and d17[i]["length"] == d18[i]["length"]
                 and d17[i]["name"] != d18[i]["name"]]
    check("renamed=5 idx [5,8,10,12,16] same addr/len/fields", renamed_n == RENAMED_IDX,
          f"renamed_idx={renamed_n}")
    for idx, addr, ln, old, new in RENAMED:
        check(f"renamed idx{idx} {old!r}->{new!r} same addr/len/fields",
              d17[idx]["name"] == old and d18[idx]["name"] == new and d17[idx]["addr"] == d18[idx]["addr"] == addr
              and d17[idx]["length"] == d18[idx]["length"] == ln and key(d17[idx])[3:] == key(d18[idx])[3:])
    check("arithmetic 83 common + 5 renamed pairs + 1 changed pair = 89 positional",
          common == 83 and len(renamed_n) == 5 and len(changed) == 1 and common + 5 + 1 == 89)
    check("only arithmetic: only18=5renamed-new+1QTIMER-newlen; only17=4Kernelbare+1Payloadbare+1QTIMER-oldlen; new/removed ranges=0",
          only18n == 5 + 1 and only17n == 4 + 1 + 1)
    c18n, c17n = Counter(d["name"] for d in d18), Counter(d["name"] for d in d17)
    only18_names = Counter(nm for _i, nm, _a, _l in got18)
    only17_names = Counter(nm for _i, nm, _a, _l in got17)
    print(f"DISTINCT only18_names={dict(only18_names)} distinct={len(only18_names)} "
          f"only17_names={dict(only17_names)} distinct={len(only17_names)} "
          f"fd17_census Kernel={c17n.get('DRAM Above Kernel',0)} Payload={c17n.get('DRAM Above Payload',0)} distinct={len(c17n)} "
          f"fd18_census distinct={len(c18n)} max={max(c18n.values())}")
    check("distinct-name method: only18 distinct names=6, only17 distinct names=3 (Kernel x4 tuples collapse)",
          len(only18_names) == 6 and len(only17_names) == 3
          and only17_names == Counter({"DRAM Above Kernel": 4, "DRAM Above Payload": 1, "QTIMER": 1}))
    check("census fd17 Kernel x5 Payload x2 distinct=84; fd18 distinct=89 D3/new names x1 each",
          c17n["DRAM Above Kernel"] == 5 and c17n["DRAM Above Payload"] == 2 and len(c17n) == 84
          and len(c18n) == 89 and max(c18n.values()) == 1
          and all(c18n.get(nm) == 1 for nm in ("DRAM Above Kernel", "DRAM Above Kernel 2", "DRAM Above Kernel 3",
                                                "DRAM Above Kernel 4", "DRAM Above Kernel 5",
                                                "DRAM Above Payload", "DRAM Above Payload 2")))
    diff_idx = [i for i in range(89) if d18[i]["raw"] != d17[i]["raw"]]
    check("positional diff idx [5,8,10,12,16,84]", diff_idx == [5, 8, 10, 12, 16, 84], f"diff_idx={diff_idx}")
    p18, s18 = overlaps_of(d18); p17, s17 = overlaps_of(d17)
    print(f"OVERLAPS fd18={len(p18)} fd17={len(p17)} fd18_sizes={sorted((tuple(sorted(x)), hex(y)) for x, y in s18.items())}")
    check("overlaps=4 both, fd18 sizes exact QTIMER pair 0xf0000 fd17 0x100000",
          len(p18) == 4 and len(p17) == 4 and s18 == EXPECT_OV_SIZES
          and s17[frozenset(("QTIMER", "APSS_WDT_TMR1"))] == 0x100000)
    t = AUDIT.read_text(errors="ignore")
    for tok in ("CHANGEDESC-NAMED", FD18_IMG_SHA, FD17_IMG_SHA, "idx84", "QTIMER",
                "0x17c00000", "0x110000", "0x100000", "delta", "-0x10000",
                "common=83", "only_fd18=6", "only_fd17=6", "changed-range=1", "renamed=5",
                "DRAM Above Kernel 2", "DRAM Above Kernel 3", "DRAM Above Kernel 4",
                "DRAM Above Kernel 5", "DRAM Above Payload 2",
                "0xa4c00000", "0xb0400000", "0xc0000000", "0xe7800000", "0x105900000",
                "idx28", "0x9a917000", "0x12e9000", "overlaps=4", "distinct=89", "distinct=84",
                "0xf0000", "silicbug1-d4-qtimer-skipdebug.patch", "silicbug1-d2-framebuffer-zero.patch",
                "ClearFrameBuffer", "1564672", "3145728"):
        check(f"audit token {tok[:44]}", tok in t)


def seed():
    if not FD18_IMG.exists():
        block("seed img", "missing")
        print("RESULT BLOCKED")
        return 2
    prod_before = sha(FD18_IMG.read_bytes())
    fd, _, _ = embedded_fd(FD18_IMG.read_bytes())
    descs, _ = parse_descs(fd)
    q = [d for d in descs if d["name"] == "QTIMER"][0]
    bad = bytearray(fd)
    assert bad[q["off"]:q["off"] + 6] == b"QTIMER"
    bad[q["off"] + 5] = ord("x")  # QTIMER -> QTIMEx (tmp copy only)
    SCRATCH.mkdir(parents=True, exist_ok=True)
    seed_path = SCRATCH / "seed-fd18.fd"
    seed_path.write_bytes(bytes(bad))
    seeded_bad = False
    try:
        sdescs, _ = parse_descs(seed_path.read_bytes())
        scounts = Counter(d["name"] for d in sdescs)
        seeded_bad = (scounts.get("QTIMER", 0) == 0 and scounts.get("QTIMEx", 0) == 1
                      and sha(seed_path.read_bytes()) != FD18_FD_SHA
                      and sha(b"".join(d["raw"] for d in sdescs)) != FD18_TBL_SHA)
        print(f"SEED QTIMER={scounts.get('QTIMER',0)} QTIMEx={scounts.get('QTIMEx',0)} seeded_bad={seeded_bad}")
        check("seeded copy: QTIMER absent + fd/table sha differ", seeded_bad)
    finally:
        seed_path.unlink(missing_ok=True)
    prod_ok = sha(FD18_IMG.read_bytes()) == prod_before == FD18_IMG_SHA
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
    ap.add_argument("--seed", action="store_true", help="flip QTIMER name byte in tmp copy; must FAIL rc1")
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
