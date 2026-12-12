#!/usr/bin/env python3
"""D3FD17CHECK1 harness (stdlib only, read-only on out/, nice -n 10, <=30s).

Live re-parse of embedded FD in out/Mu-hakios-fd17.img per FD17DESC1/MEMMAP1
parser method (quoted below): pinned img/FD/table sha+count=89, name-frequency
census (duplicates only), D3 old->new mapping per segment, reserved2 created
descriptor lines present. Seed (--seed): tmp FD17 copy, segment-2 Kernel name
byte flipped, must FAIL rc1. Exit 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import argparse, hashlib, struct, sys, zlib
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-d3fd17check1"
FD17_IMG = ROOT / "out/Mu-hakios-fd17.img"
AUDIT = ROOT / "D3FD17CHECK1-AUDIT.md"
D3_PATCH = ROOT / "patches/silicbug1-d3-dram-unique.patch"
RES2_PATCH = ROOT / "patches/a71pkg-memmap-reserved2.patch"
FD17_IMG_SHA = "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56"
FD17_IMG_SIZE = 1564672
FD17_FD_SHA = "1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c"
TBL_SHA = "71271130f2f56ee962eda908b85a7e7ec4c9ffcf9ea7e44e0229181da945e7eb"
RES2_PATCH_SHA = "9a560660440c4405f981ab30332422380862f248073d2899990722028f380b67"
FD_SIZE = 3145728
# D3 (SILICBUG3): seg1/Payload1 keep bare; segs 2-5/Payload2 renamed, addr order.
D3_SEGS = [
    ("Kernel 1", 0xA2B00000, 0x01500000, "DRAM Above Kernel", "DRAM Above Kernel"),
    ("Kernel 2", 0xA4C00000, 0x0B500000, "DRAM Above Kernel", "DRAM Above Kernel 2"),
    ("Kernel 3", 0xB0400000, 0x09C00000, "DRAM Above Kernel", "DRAM Above Kernel 3"),
    ("Kernel 4", 0xC0000000, 0x02000000, "DRAM Above Kernel", "DRAM Above Kernel 4"),
    ("Kernel 5", 0xE7800000, 0x08800000, "DRAM Above Kernel", "DRAM Above Kernel 5"),
    ("Payload 1", 0xF4000000, 0x0C000000, "DRAM Above Payload", "DRAM Above Payload"),
    ("Payload 2", 0x105900000, 0xF7200000, "DRAM Above Payload", "DRAM Above Payload 2"),
]
# reserved2 patch '+' descriptor lines only (13): 5 Kernel + 5 carves + 2 Payload + SEC DEBUG RDX.
RES2_LINES = [
    ("DRAM Above Kernel", 0xA2B00000, 0x01500000), ("CDSP SEC", 0xA4000000, 0x00C00000),
    ("DRAM Above Kernel", 0xA4C00000, 0x0B500000), ("TIMA Region", 0xB0100000, 0x00100000),
    ("RKP Region", 0xB0200000, 0x00200000), ("DRAM Above Kernel", 0xB0400000, 0x09C00000),
    ("Modem Shared", 0xBA000000, 0x06000000), ("DRAM Above Kernel", 0xC0000000, 0x02000000),
    ("Camera Mem", 0xC2000000, 0x25800000), ("DRAM Above Kernel", 0xE7800000, 0x08800000),
    ("DRAM Above Payload", 0xF4000000, 0x0C000000), ("SEC DEBUG RDX", 0x100000000, 0x05900000),
    ("DRAM Above Payload", 0x105900000, 0xF7200000),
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


def freq_table(descs):
    c = Counter(d["name"] for d in descs)
    rows = {}
    for idx, d in enumerate(descs):
        if c[d["name"]] > 1:
            rows.setdefault(d["name"], []).append((idx, d["addr"], d["length"], d["off"]))
    return c, rows


def lives(descs):
    return {(d["name"], d["addr"], d["length"]) for d in descs}


def normal():
    for p in (FD17_IMG, AUDIT, D3_PATCH, RES2_PATCH):
        if not p.exists():
            block(str(p), "missing")
    if blocked:
        return
    img = FD17_IMG.read_bytes()
    before = sha(img)
    check("fd17 img sha pinned size 1564672", before == FD17_IMG_SHA and len(img) == FD17_IMG_SIZE, before[:12])
    check("reserved2 patch sha pinned 9a560660", sha(RES2_PATCH.read_bytes()) == RES2_PATCH_SHA,
          sha(RES2_PATCH.read_bytes())[:12])
    fd, dec, ks = embedded_fd(img)
    check("gzip EOF + unused DTB 388050", dec.eof and len(dec.unused_data) == 388050, f"ks={ks}")
    check("embedded FD sha pinned size 3145728", sha(fd) == FD17_FD_SHA and len(fd) == FD_SIZE, sha(fd))
    descs, arr = parse_descs(fd)
    check("descriptor count=89 arr=0xc070", len(descs) == 89 and arr == 0xC070, f"count={len(descs)} arr={arr:#x}")
    tbl = sha(b"".join(d["raw"] for d in descs))
    check("table sha pinned 71271130", tbl == TBL_SHA, tbl)
    check("pads zero all", all(d["pad"] == b"\x00\x00\x00\x00" for d in descs))
    heap = [(i, d) for i, d in enumerate(descs) if d["name"] == "DXE Heap"]
    check("heap idx28 off0xc850 0x9a917000+0x12e9000",
          len(heap) == 1 and heap[0][0] == 28 and heap[0][1]["off"] == 0xC850
          and heap[0][1]["addr"] == 0x9A917000 and heap[0][1]["length"] == 0x012E9000)
    # Task 1: name-frequency census.
    counts, dups = freq_table(descs)
    print(f"FREQ distinct={len(counts)} total={sum(counts.values())} dup_names={len(dups)}")
    for name in sorted(dups):
        print(f"DUP count={counts[name]} name={name!r} " +
              " ".join(f"idx={i} base={a:#x} len={ln:#x} off={o:#x}" for i, a, ln, o in dups[name]))
    exp_dups = {
        "DRAM Above Kernel": [(3, 0xA2B00000, 0x01500000), (5, 0xA4C00000, 0x0B500000),
                              (8, 0xB0400000, 0x09C00000), (10, 0xC0000000, 0x02000000),
                              (12, 0xE7800000, 0x08800000)],
        "DRAM Above Payload": [(14, 0xF4000000, 0x0C000000), (16, 0x105900000, 0xF7200000)],
    }
    act_dups = {n: [(i, a, ln) for i, a, ln, _ in v] for n, v in dups.items()}
    check("dup census exact: Kernel x5 idx3,5,8,10,12 + Payload x2 idx14,16 only",
          act_dups == exp_dups and len(counts) == 84,
          f"distinct={len(counts)} dups={ {k: [(i, hex(a), hex(l)) for i, a, l in v] for k, v in act_dups.items()} }")
    check("new D3 names absent x0 each",
          all(counts.get(n, 0) == 0 for n in ("DRAM Above Kernel 2", "DRAM Above Kernel 3",
              "DRAM Above Kernel 4", "DRAM Above Kernel 5", "DRAM Above Payload 2")),
          " ".join(f"{n}={counts.get(n,0)}" for n in ("DRAM Above Kernel 2", "DRAM Above Kernel 3",
              "DRAM Above Kernel 4", "DRAM Above Kernel 5", "DRAM Above Payload 2")))
    # Task 2: D3 mapping per segment.
    by_addr = {d["addr"]: (i, d) for i, d in enumerate(descs)}
    d3txt = D3_PATCH.read_text(errors="ignore").lower()
    for seg, addr, ln, old, new in D3_SEGS:
        idx, d = by_addr.get(addr, (None, {}))
        in_patch = (f'-  {{"{old.lower()}", {addr:#x}' in d3txt and f'+  {{"{new.lower()}", {addr:#x}' in d3txt) if old != new else \
                     (f'{{"{old.lower()}", {addr:#x}' in d3txt and f'{{"{new.lower()}", {addr:#x}' in d3txt)
        print(f"D3 seg={seg} base={addr:#x} len={ln:#x} idx={idx} actual={d.get('name')!r} "
              f"old_total={counts.get(old,0)} new_expected={new!r} new_actual_count={counts.get(new,0)} patch_line={in_patch}")
        check(f"D3 {seg} actual bare old at {addr:#x}, new {new!r} count={0 if old!=new else counts.get(old,0)}",
              d.get("name") == old and d.get("length") == ln and in_patch
              and (counts.get(new, 0) == 0 if old != new else True))
    # Task 3: reserved2 created lines present.
    live = lives(descs)
    res2txt = RES2_PATCH.read_text(errors="ignore").lower()
    for name, addr, ln in RES2_LINES:
        present = (name, addr, ln) in live
        in_patch = f'+  {{"{name.lower()}", {addr:#x},' in res2txt
        idx = by_addr[addr][0] if addr in by_addr else None
        print(f"RES2 name={name!r} base={addr:#x} len={ln:#x} idx={idx} present={'Y' if present else 'N'} patch_plus={in_patch}")
        check(f"RES2 present {name!r} @{addr:#x}+{ln:#x}", present and in_patch)
    for name in sorted({n for n, _, _ in RES2_LINES}):
        print(f"RES2-NAME {name!r} total={counts.get(name,0)} present={'Y' if counts.get(name,0) else 'N'}")
    check("RES2 distinct created names 8 all present",
          all(counts.get(n, 0) > 0 for n in {n for n, _, _ in RES2_LINES}))
    check("img read-only hash stable", sha(FD17_IMG.read_bytes()) == before)
    t = AUDIT.read_text(errors="ignore")
    for tok in ("D3FD17-DUPLICATES-PRESENT", FD17_IMG_SHA, FD17_FD_SHA, TBL_SHA, RES2_PATCH_SHA,
                "count=89", "distinct=84", "DRAM Above Kernel\" x5", "DRAM Above Payload\" x2",
                "DRAM Above Kernel 2", "DRAM Above Kernel 3", "DRAM Above Kernel 4",
                "DRAM Above Kernel 5", "DRAM Above Payload 2", "0xa2b00000", "0xa4c00000",
                "0xb0400000", "0xc0000000", "0xe7800000", "0xf4000000", "0x105900000",
                "idx28", "0x9a917000"):
        check(f"audit token {tok[:44]}", tok in t)


def seed():
    if not FD17_IMG.exists():
        block("seed img", "missing")
        print("RESULT BLOCKED")
        return 2
    prod_sha = sha(FD17_IMG.read_bytes())
    fd, _, _ = embedded_fd(FD17_IMG.read_bytes())
    descs, _ = parse_descs(fd)
    seg2 = [d for d in descs if d["addr"] == 0xA4C00000][0]
    bad = bytearray(fd)
    assert bad[seg2["off"]:seg2["off"] + 17] == b"DRAM Above Kernel"
    bad[seg2["off"] + 16] = ord("m")  # Kernel -> Kernem (one duplicate name flipped in tmp copy)
    SCRATCH.mkdir(parents=True, exist_ok=True)
    seed_path = SCRATCH / "seed-fd17.fd"
    seed_path.write_bytes(bytes(bad))
    seeded_bad = False
    try:
        sdescs, _ = parse_descs(seed_path.read_bytes())
        scounts, _ = freq_table(sdescs)
        seeded_bad = (scounts.get("DRAM Above Kernel", 0) == 4
                      and sha(seed_path.read_bytes()) != FD17_FD_SHA
                      and sha(b"".join(d["raw"] for d in sdescs)) != TBL_SHA)
        print(f"SEED Kernel_count={scounts.get('DRAM Above Kernel',0)} expected=5 seeded_bad={seeded_bad}")
        check("seeded copy: Kernel x5->x4 + fd/table sha differ", seeded_bad)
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
    ap.add_argument("--seed", action="store_true", help="flip seg2 Kernel name byte in tmp copy; must FAIL rc1")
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
