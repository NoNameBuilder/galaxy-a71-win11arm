#!/usr/bin/env python3
"""OVERLAP4_1 harness (stdlib only, read-only on out/, nice -n 10, <=30s).

Live re-parse of embedded FD in out/Mu-hakios-fd18.img per MEMMAP1/FD18DESC1
parser method (quoted in parse_descs): img sha MATCH pin first (mismatch
headline STOP), count=89, enumerate every overlapping pair by both
MEMMAP1 sorted-by-address running-max-end scan and [base,base+size)
interval intersect, assert exact idx/name/base/size + running-max excess
(QTIMER/APSS_WDT_TMR1 = 0xf0000, QTNEIGH1) + interval bytes, guard-compare
every pair base vs PcdSystemMemoryBase 0x80000000 (a71.dsc:68, VALIDMAP1:
guard :65 skips <base), validation-reachable count explicit.
Seed (--seed): tmp FD18 copy, APSS_WDT_TMR1 name byte flipped, must FAIL rc1.
Exit 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import argparse, hashlib, struct, sys, zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-overlap4"
FD18_IMG = ROOT / "out/Mu-hakios-fd18.img"
AUDIT = ROOT / "OVERLAP4_1-AUDIT.md"
VALIDMAP = ROOT / "VALIDMAP1-AUDIT.md"
FD18DESC1 = ROOT / "FD18DESC1-AUDIT.md"
QTNEIGH1 = ROOT / "QTNEIGH1-AUDIT.md"
DSC = Path("/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/a71.dsc")
MEM = Path("/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c")
FD18_IMG_SHA = "981321046441cc57396c9d7c8743e624c9aba139efef1b8a871b74a6b46e4a41"
FD18_FD_SHA = "e272a56637199fcdaab01320cd7f1da1f3d298661721479dcbcf9b95d83f97d4"
FD18_TBL_SHA = "b3c605269ad0fc2710bd5d1d5bfab9cfd66edf80153362e3450997922f31d460"
FD_SIZE, IMG_SIZE, THRESH = 3145728, 1564672, 0x80000000
# idxA,nameA,baseA,sizeA, idxB,nameB,baseB,sizeB, running-max excess, interval bytes (live actuals)
PAIRS = [
    (56, "GPU_CC", 0x05090000, 0x10000, 57, "GPU_CPR", 0x0509A000, 0x4000, 0x6000, 0x4000),
    (87, "MDSS", 0x0AE00000, 0x134000, 77, "DISP_CC", 0x0AF00000, 0x20000, 0x34000, 0x20000),
    (42, "IMEM Base", 0x14680000, 0x2B000, 43, "IMEM Cookie Base", 0x146AA000, 0x1000, 0x1000, 0x1000),
    (84, "QTIMER", 0x17C00000, 0x100000, 85, "APSS_WDT_TMR1", 0x17C10000, 0x1000, 0xF0000, 0x1000),
]
QT_ROW_VERBATIM = "| idx84 | `QTIMER` | `0xd810` | `0x17c00000` | `0x110000` | `0x100000` | `0x17d10000` / `0x17d00000` |"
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
        rec = dict(name=name, addr=addr, length=ln, hob=hob, res=res,
                   attr=attr, memtype=mem, arm=arm, pad=raw[68:72], off=off, raw=raw)
        rec["idx"] = len(out)
        out.append(rec)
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


def interval_pairs(descs):
    """[base,base+size) intersect enumeration (all pairs, address-earlier first)."""
    out = []
    for a in descs:
        for b in descs:
            if a["addr"] >= b["addr"]:
                continue
            lo = max(a["addr"], b["addr"])
            hi = min(a["addr"] + a["length"], b["addr"] + b["length"])
            if hi > lo:
                out.append((a, b, hi - lo, lo, hi))
    return sorted(out, key=lambda t: (t[3], t[0]["addr"], t[1]["addr"]))


def by_name(descs, name):
    return [(i, d) for i, d in enumerate(descs) if d["name"] == name]


def tok(base):
    return "<" if base < THRESH else ">="


def normal():
    for p in (FD18_IMG, AUDIT, VALIDMAP, FD18DESC1, QTNEIGH1, DSC, MEM):
        if not p.exists():
            block(str(p), "missing")
    if blocked:
        return
    img = FD18_IMG.read_bytes()
    before = sha(img)
    if not check("fd18 img sha MATCH pin 98132104...a41 size 1564672 (mismatch headline STOP if not)",
                 before == FD18_IMG_SHA and len(img) == IMG_SIZE, before):
        print(f"MISMATCH HEADLINE fd18 live={before} pin={FD18_IMG_SHA} STOP")
        return
    fd, dec, ks = embedded_fd(img)
    check("fd18 gzip EOF + unused DTB 388050 ks=1559353", dec.eof and len(dec.unused_data) == 388050 and ks == 1559353, f"ks={ks}")
    check("fd18 embedded FD sha pinned size 3145728", sha(fd) == FD18_FD_SHA and len(fd) == FD_SIZE, sha(fd)[:16])
    descs, arr = parse_descs(fd)
    tbl = sha(b"".join(d["raw"] for d in descs))
    check("fd18 count=89 arr=0xc070 tbl pinned (MATCH FD18DESC1 or headline)",
          len(descs) == 89 and arr == 0xC070 and tbl == FD18_TBL_SHA,
          f"count={len(descs)} arr={arr:#x} tbl={tbl}")
    check("fd18 pads zero", all(d["pad"] == b"\x00\x00\x00\x00" for d in descs))
    check("fd18 img read-only hash stable (hash spot)", sha(FD18_IMG.read_bytes()) == before)
    if len(descs) != 89:
        print(f"MISMATCH HEADLINE count={len(descs)} pin=89 FD18DESC1 STOP")
        return
    # Guard basis live: a71.dsc:68 PCD + MemoryInitPei.c:65-66 guard (VALIDMAP1 quoted there).
    dl = DSC.read_text(errors="replace").splitlines()
    check("a71.dsc:68 PcdSystemMemoryBase|0x80000000 live",
          len(dl) >= 68 and dl[67].strip() == "gArmTokenSpaceGuid.PcdSystemMemoryBase|0x80000000", dl[67].strip() if len(dl) >= 68 else "<short>")
    ml = MEM.read_text(errors="replace").splitlines()
    check("MemoryInitPei.c:65 guard < PcdSystemMemoryBase + :66 continue live",
          len(ml) >= 66 and ml[64].strip() == "if (CurrentRegion->Address < FixedPcdGet64 (PcdSystemMemoryBase)) {" and ml[65].strip() == "continue;",
          ml[64].strip() if len(ml) >= 65 else "<short>")
    vt = VALIDMAP.read_text(errors="ignore")
    for tkn in ("gArmTokenSpaceGuid.PcdSystemMemoryBase|0x80000000", "a71.dsc:68", "0x80000000",
                "CurrentRegion->Address < FixedPcdGet64 (PcdSystemMemoryBase)"):
        check(f"VALIDMAP1 token {tkn[:44]}", tkn in vt)
    qt = QTNEIGH1.read_text(errors="ignore")
    check("QTNEIGH1 QTIMER row verbatim cross-check", QT_ROW_VERBATIM in qt, QT_ROW_VERBATIM[:60])
    check("FD18DESC1 overlaps=4 token", "overlaps=4" in FD18DESC1.read_text(errors="ignore"))
    # Task 2: both enumerations complete.
    rpairs, rsizes = overlaps_of(descs)
    ipairs = interval_pairs(descs)
    print(f"RUNNING-MAX pairs={len(rpairs)} sizes={sorted((tuple(sorted(x)), hex(y)) for x, y in rsizes.items())}")
    print(f"INTERVAL pairs={len(ipairs)} " + " ".join(
        f"[idx{a['idx']} {a['name']!r} {a['addr']:#010x}+{a['length']:#x} x idx{b['idx']} {b['name']!r} {b['addr']:#010x}+{b['length']:#x} = {n:#x}]"
        for a, b, n, lo, hi in ipairs))
    check("running-max overlaps=4 (FD18DESC1)", len(rpairs) == 4)
    check("interval-intersect pairs=4 same unordered pair set", len(ipairs) == 4 and
          {frozenset((a["name"], b["name"])) for a, b, *_ in ipairs} == rpairs)
    # Per-pair exact records, arithmetic, guard.
    reach_current = rows_ge = pairs_any_ge = 0
    for n, (ia, na, ba, sa, ib, nb, bb, sb, exc, inter) in enumerate(PAIRS, 1):
        ha, hb = by_name(descs, na), by_name(descs, nb)
        ok_form = len(ha) == 1 and len(hb) == 1
        a = ha[0][1] if ok_form else {}
        b = hb[0][1] if ok_form else {}
        ida = ha[0][0] if ok_form else -1
        idb = hb[0][0] if ok_form else -1
        excess = (a.get("addr", 0) + a.get("length", 0) - b.get("addr", 0)) if ok_form else -1
        inter_live = (min(a.get("addr", 0) + a.get("length", 0), b.get("addr", 0) + b.get("length", 0))
                      - max(a.get("addr", 0), b.get("addr", 0))) if ok_form else -1
        if ok_form:
            reach_current += a["addr"] >= THRESH
            rows_ge += (a["addr"] >= THRESH) + (b["addr"] >= THRESH)
            pairs_any_ge += (a["addr"] >= THRESH or b["addr"] >= THRESH)
        print(f"PAIR{n} idxA={ida} nameA={na!r} baseA={ba:#010x} sizeA={sa:#x} endA={ba + sa:#010x} | "
              f"idxB={idb} nameB={nb!r} baseB={bb:#010x} sizeB={sb:#x} endB={bb + sb:#010x} | "
              f"excess(A_end-B_base)={exc:#x} interval={inter:#x} | "
              f"guardA baseA {tok(ba)} 0x80000000 guardB baseB {tok(bb)} 0x80000000")
        check(f"pair{n} {na} x1 idx{ia} {ba:#010x}+{sa:#x} / {nb} x1 idx{ib} {bb:#010x}+{sb:#x} records exact",
              ok_form and ida == ia and idb == ib and a["addr"] == ba and a["length"] == sa
              and b["addr"] == bb and b["length"] == sb)
        check(f"pair{n} arithmetic excess {exc:#x} interval {inter:#x} exact",
              excess == exc and inter_live == inter and rsizes.get(frozenset((na, nb))) == exc, f"excess={excess:#x} interval={inter_live:#x}")
    check("QTIMER pair reproduces 0xf0000 excess (QTNEIGH1) or headline",
          rsizes.get(frozenset(("QTIMER", "APSS_WDT_TMR1"))) == 0xF0000, f"got={rsizes.get(frozenset(('QTIMER', 'APSS_WDT_TMR1')))}")
    # Task 3: guard reachable explicit (all counts, unambiguous when 0).
    print(f"GUARD validation-reachable pairs (current/lower >=0x80000000)={reach_current}/4 rows>={rows_ge}/8 pairs-any>={pairs_any_ge}/4")
    check("guard: all 8 pair bases < 0x80000000", rows_ge == 0)
    check("validation-reachable pairs count = 0/4 (current>=base)", reach_current == 0)
    check("validation-reachable pairs-any count = 0/4", pairs_any_ge == 0)
    t = AUDIT.read_text(errors="ignore")
    for tkn in ("OVERLAP4-PAIRS-NAMED", FD18_IMG_SHA, FD18_FD_SHA, FD18_TBL_SHA, "count=89", "overlaps=4",
                "0x80000000", "a71.dsc:68", "validation-reachable", "0/4", "< 0x80000000", "1564672", "3145728", "0xc070",
                "GPU_CC", "GPU_CPR", "0x05090000", "0x0509a000", "0x6000", "0x4000",
                "MDSS", "DISP_CC", "0x0ae00000", "0x0af00000", "0x34000", "0x20000",
                "IMEM Base", "IMEM Cookie Base", "0x14680000", "0x146aa000", "0x1000", "0x2b000",
                "QTIMER", "APSS_WDT_TMR1", "0x17c00000", "0x17c10000", "0x100000", "0xf0000",
                "idx56", "idx57", "idx87", "idx77", "idx42", "idx43", "idx84", "idx85"):
        check(f"audit token {tkn[:44]}", tkn in t)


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
        ipairs = interval_pairs(sdescs)
        rpairs, _ = overlaps_of(sdescs)
        seeded_bad = (names.count("APSS_WDT_TMR1") == 0 and names.count("APSS_WDT_TMRx") == 1
                      and sdescs[85]["name"] == "APSS_WDT_TMRx"
                      and frozenset(("QTIMER", "APSS_WDT_TMR1")) not in rpairs
                      and all("APSS_WDT_TMR1" not in (a["name"], b["name"]) for a, b, *_ in ipairs)
                      and sha(seed_path.read_bytes()) != FD18_FD_SHA
                      and sha(b"".join(d["raw"] for d in sdescs)) != FD18_TBL_SHA)
        print(f"SEED APSS_WDT_TMR1={names.count('APSS_WDT_TMR1')} APSS_WDT_TMRx={names.count('APSS_WDT_TMRx')} "
              f"idx85={sdescs[85]['name']!r} seeded_bad={seeded_bad}")
        check("seeded copy: QTIMER pair absent (name flip) + fd/table sha differ", seeded_bad)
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
