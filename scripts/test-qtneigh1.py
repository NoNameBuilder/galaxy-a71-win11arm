#!/usr/bin/env python3
"""QTNEIGH1 harness (stdlib only, read-only on out/, nice -n 10, <=30s).

Live re-parse of embedded FDs in out/Mu-hakios-fd18.img and
out/Mu-hakios-fd17.img per MEMMAP1/FD18DESC1 parser method (quoted):
pinned img sha MATCH first, counts 89/89, neighbour rows idx82-86
exact both FDs, QTIMER idx84 re-verify, name-verified APSS_WDT_TMR1
base, QTIMER-end minus WDT-base excess 0x100000 (FD17) -> 0xf0000
(FD18), overlap-pair count 4/4 (sorted-by-address running-max-end).
Seed (--seed): tmp FD18 copy, APSS_WDT_TMR1 name byte flipped at
idx85, must FAIL rc1. Exit 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import argparse, hashlib, struct, sys, zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-qtneigh1"
FD18_IMG = ROOT / "out/Mu-hakios-fd18.img"
FD17_IMG = ROOT / "out/Mu-hakios-fd17.img"
AUDIT = ROOT / "QTNEIGH1-AUDIT.md"
FD18_IMG_SHA = "981321046441cc57396c9d7c8743e624c9aba139efef1b8a871b74a6b46e4a41"
FD18_FD_SHA = "e272a56637199fcdaab01320cd7f1da1f3d298661721479dcbcf9b95d83f97d4"
FD18_TBL_SHA = "b3c605269ad0fc2710bd5d1d5bfab9cfd66edf80153362e3450997922f31d460"
FD17_IMG_SHA = "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56"
FD17_FD_SHA = "1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c"
FD17_TBL_SHA = "71271130f2f56ee962eda908b85a7e7ec4c9ffcf9ea7e44e0229181da945e7eb"
FD_SIZE, IMG_SIZE = 3145728, 1564672
FIELDS = (2, 1, 0x400, 11, 6)
# idx, name, addr, len17, len18, FD off (actuals, live re-parse)
ROWS = [
    (82, "APSS_GIC500_GICD", 0x17A00000, 0x10000, 0x10000, 0xD780),
    (83, "APSS_GIC500_GICR", 0x17A60000, 0x100000, 0x100000, 0xD7C8),
    (84, "QTIMER", 0x17C00000, 0x110000, 0x100000, 0xD810),
    (85, "APSS_WDT_TMR1", 0x17C10000, 0x1000, 0x1000, 0xD858),
    (86, "APSS_ACTPM_WRAP", 0x18300000, 0x0B0000, 0x0B0000, 0xD8A0),
]
EXPECT_OV17 = {frozenset(("GPU_CC", "GPU_CPR")): 0x6000, frozenset(("MDSS", "DISP_CC")): 0x34000,
               frozenset(("IMEM Base", "IMEM Cookie Base")): 0x1000,
               frozenset(("QTIMER", "APSS_WDT_TMR1")): 0x100000}
EXPECT_OV18 = dict(EXPECT_OV17)
EXPECT_OV18[frozenset(("QTIMER", "APSS_WDT_TMR1"))] = 0xF0000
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
        out[-1]["fields"] = (hob, res, attr, mem, arm)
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


def row_exact(d, idx, name, addr, ln, off):
    return (d["name"], d["addr"], d["length"], d["fields"], d["off"], d["pad"]) == \
           (name, addr, ln, FIELDS, off, b"\x00\x00\x00\x00")


def normal():
    for p in (FD18_IMG, FD17_IMG, AUDIT):
        if not p.exists():
            block(str(p), "missing")
    if blocked:
        return
    d18 = verify_side("fd18", FD18_IMG, FD18_IMG_SHA, FD18_FD_SHA, FD18_TBL_SHA, 1559353)
    d17 = verify_side("fd17", FD17_IMG, FD17_IMG_SHA, FD17_FD_SHA, FD17_TBL_SHA, 1559184)
    check("desc counts MATCH FD18DESC1 89/89", len(d18) == 89 and len(d17) == 89,
          f"fd18={len(d18)} fd17={len(d17)}")
    # Task 2: neighbour rows idx82-86 per FD, exact.
    for side, descs, li in (("fd17", d17, 3), ("fd18", d18, 4)):
        for r in ROWS:
            idx, name, addr, l17, l18, off = r
            ln = (l17, l18)[li - 3]
            d = descs[idx] if idx < len(descs) else {}
            print(f"ROW {side} idx{idx} off={d.get('off', -1):#x} {d.get('name')!r} "
                  f"addr={d.get('addr', 0):#x} len={d.get('length', 0):#x} fields={d.get('fields')} "
                  f"end={d.get('addr', 0) + d.get('length', 0):#x}")
            check(f"{side} idx{idx} {name} addr={addr:#x} len={ln:#x} fields=(2,1,0x400,11,6) off={off:#x} pad0",
                  bool(d) and row_exact(d, idx, name, addr, ln, off))
    # QTIMER re-verify idx84 both (name-anchored too: exactly one each).
    for side, descs, ln in (("fd17", d17, 0x110000), ("fd18", d18, 0x100000)):
        q = [(i, d) for i, d in enumerate(descs) if d["name"] == "QTIMER"]
        check(f"{side} QTIMER exactly x1 at idx84 0x17c00000+{ln:#x} fields (2,1,0x400,11,6)",
              len(q) == 1 and q[0][0] == 84 and row_exact(q[0][1], 84, "QTIMER", 0x17C00000, ln, 0xD810),
              f"hits={[(i, hex(d['addr']), hex(d['length'])) for i, d in q]}")
    # Task 3: name-verified APSS_WDT_TMR1 (not assumed idx85), then arithmetic.
    excess = {}
    for side, descs, ln, exp_excess, exp_end in (
            ("fd17", d17, 0x110000, 0x100000, 0x17D10000),
            ("fd18", d18, 0x100000, 0xF0000, 0x17D00000)):
        w = [(i, d) for i, d in enumerate(descs) if d["name"] == "APSS_WDT_TMR1"]
        q = descs[84]
        check(f"{side} APSS_WDT_TMR1 name-verified exactly x1 at idx85 base 0x17c10000 len 0x1000",
              len(w) == 1 and w[0][0] == 85
              and row_exact(w[0][1], 85, "APSS_WDT_TMR1", 0x17C10000, 0x1000, 0xD858),
              f"hits={[(i, hex(d['addr']), hex(d['length'])) for i, d in w]}")
        if len(w) != 1:
            continue
        wdt = w[0][1]
        q_end = q["addr"] + q["length"]
        excess[side] = q_end - wdt["addr"]  # running-max excess: QTIMER end - WDT base
        inter = min(q_end, wdt["addr"] + wdt["length"]) - max(q["addr"], wdt["addr"])
        print(f"ARITH {side} QTIMER end={q_end:#x} WDT base={wdt['addr']:#x} "
              f"excess(end-base)={excess[side]:#x} interval_overlap={inter:#x} "
              f"qtimer_len={q['length']:#x} wdt_end={wdt['addr'] + wdt['length']:#x}")
        check(f"{side} QTIMER end {exp_end:#x} excess vs WDT base {exp_excess:#x} (WDT wholly inside QTIMER)",
              q_end == exp_end and excess[side] == exp_excess and inter == 0x1000)
    check("excess FD17 0x100000 -> FD18 0xf0000 delta -0x10000",
          excess.get("fd17") == 0x100000 and excess.get("fd18") == 0xF0000
          and excess["fd18"] - excess["fd17"] == -0x10000, str(excess))
    p18, s18 = overlaps_of(d18)
    p17, s17 = overlaps_of(d17)
    print(f"OVERLAPS fd18={len(p18)} fd17={len(p17)} "
          f"fd18_sizes={sorted((tuple(sorted(x)), hex(y)) for x, y in s18.items())} "
          f"fd17_sizes={sorted((tuple(sorted(x)), hex(y)) for x, y in s17.items())}")
    check("overlap-pair count total 4/4 exact sizes (FD18DESC1 running-max method)",
          len(p18) == 4 and len(p17) == 4 and s18 == EXPECT_OV18 and s17 == EXPECT_OV17)
    t = AUDIT.read_text(errors="ignore")
    for tok in ("QTNEIGH-ROWS-NAMED", FD18_IMG_SHA, FD17_IMG_SHA, FD18_FD_SHA, FD17_FD_SHA,
                "count=89", "APSS_GIC500_GICD", "APSS_GIC500_GICR", "APSS_WDT_TMR1", "APSS_ACTPM_WRAP",
                "QTIMER", "idx82", "idx83", "idx84", "idx85", "idx86",
                "0x17a00000", "0x17a60000", "0x17c00000", "0x17c10000", "0x18300000",
                "0x110000", "0x100000", "0x10000", "0xb0000", "(2, 1, 0x400, 11, 6)",
                "0x17d10000", "0x17d00000", "0xf0000", "overlaps=4", "1564672", "3145728",
                "0xd780", "0xd7c8", "0xd810", "0xd858", "0xd8a0"):
        check(f"audit token {tok[:44]}", tok in t)


def seed():
    if not FD18_IMG.exists():
        block("seed img", "missing")
        print("RESULT BLOCKED")
        return 2
    prod_before = sha(FD18_IMG.read_bytes())
    fd, _, _ = embedded_fd(FD18_IMG.read_bytes())
    descs, _ = parse_descs(fd)
    w = [d for d in descs if d["name"] == "APSS_WDT_TMR1"][0]
    bad = bytearray(fd)
    assert bad[w["off"]:w["off"] + 13] == b"APSS_WDT_TMR1"
    bad[w["off"] + 12] = ord("x")  # APSS_WDT_TMR1 -> APSS_WDT_TMRx (tmp copy only)
    SCRATCH.mkdir(parents=True, exist_ok=True)
    seed_path = SCRATCH / "seed-fd18.fd"
    seed_path.write_bytes(bytes(bad))
    seeded_bad = False
    try:
        sdescs, _ = parse_descs(seed_path.read_bytes())
        names = [d["name"] for d in sdescs]
        seeded_bad = (names.count("APSS_WDT_TMR1") == 0 and names.count("APSS_WDT_TMRx") == 1
                      and sdescs[85]["name"] == "APSS_WDT_TMRx"
                      and sha(seed_path.read_bytes()) != FD18_FD_SHA
                      and sha(b"".join(d["raw"] for d in sdescs)) != FD18_TBL_SHA)
        print(f"SEED APSS_WDT_TMR1={names.count('APSS_WDT_TMR1')} APSS_WDT_TMRx={names.count('APSS_WDT_TMRx')} "
              f"idx85={sdescs[85]['name']!r} seeded_bad={seeded_bad}")
        check("seeded copy: name-verified APSS_WDT_TMR1 absent at idx85 + fd/table sha differ", seeded_bad)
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
    ap.add_argument("--seed", action="store_true", help="flip APSS_WDT_TMR1 name byte in tmp copy; must FAIL rc1")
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
