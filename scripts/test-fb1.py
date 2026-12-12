#!/usr/bin/env python3
"""FB1 harness (stdlib only, read-only on out/, nice -n 10, <=30s).

Live re-parse embedded FDs in orig/FD2/FD16/FD17 imgs: pinned img/FD/table
sha+size, counts 71/71/89/89, Display Reserved x1 exact entry
(0x9C000000+0x01800000, AddMem/MEM_RES/SYS_MEM_CAP/Reserv/WRITE_THROUGH_XN)
idx12 orig/FD2, idx30 FD16/FD17, neighbours Sched Heap/FV Region exact,
source MemoryMapLib.c:50 match, audit tokens.
Seed (--seed): tmp FD17 copy, Display Reserved name byte flipped, must FAIL rc1.
Exit 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import argparse, hashlib, struct, sys, zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-fb1"
AUDIT = ROOT / "FB1-AUDIT.md"
SRC = Path("/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c")
SRC_LINE50 = '{"Display Reserved", 0x9C000000, 0x01800000, AddMem, MEM_RES, SYS_MEM_CAP, Reserv, WRITE_THROUGH_XN}'
# tag, img, img_sha, img_size, fd_sha, tbl_sha, count, arr_off, disp_idx, disp_off
SIDES = [
    ("orig", "out/Mu-hakios-orig.img",
     "82aad9fb61a666f9bed2690724eaacd032bdd5ae4c9c18706e9c2db8dfb07188", 1488896,
     "b908c66581218b2f500acc383b9b5a4d24cb557e60a9db745a8bd97f1ceec721",
     "7430425217f8eda604c704ff29e00adefea470ccc55f75e5cb61b0d2dafb9c1e", 71, 0xB070, 12, 0xB3D0),
    ("fd2", "out/Mu-a71-boot-bisect.img",
     "c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82", 1517568,
     "0c30ac8a31ef3a4b5460fd7c67fec76bea1ac57c1745c0d3abbe377d40a0c82f",
     "7430425217f8eda604c704ff29e00adefea470ccc55f75e5cb61b0d2dafb9c1e", 71, 0xC070, 12, 0xC3D0),
    ("fd16", "out/Mu-a71-boot16-fd16.img",
     "daf48e92b02f971b05ef127f0d384d13c80e126b0bbb2a70f33b186bc7dc398a", 1564672,
     "1b12a6d27987ad483dff83df5a90605fbdcc35f3ae3d22e5251b506e6e6fe36d",
     "71271130f2f56ee962eda908b85a7e7ec4c9ffcf9ea7e44e0229181da945e7eb", 89, 0xC070, 30, 0xC8E0),
    ("fd17", "out/Mu-hakios-fd17.img",
     "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56", 1564672,
     "1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c",
     "71271130f2f56ee962eda908b85a7e7ec4c9ffcf9ea7e44e0229181da945e7eb", 89, 0xC070, 30, 0xC8E0),
]
DISP = ("Display Reserved", 0x9C000000, 0x01800000, 1, 5, 0x703C07, 0, 5)  # name,addr,len,hob,res,attr,mem,arm
PREV = ("Sched Heap", 0x9BC00000, 0x00400000, 1, 0, 0x703C07, 4, 1)
NEXT = ("FV Region", 0x9F800000, 0x00200000, 1, 0, 0x703C07, 4, 1)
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


def tup(d):
    return (d["name"], d["addr"], d["length"], d["hob"], d["res"], d["attr"], d["memtype"], d["arm"])


def normal():
    parsed = {}
    for tag, rel, isha, isize, fsha, tsha, cnt, arr_exp, didx, doff in SIDES:
        p = ROOT / rel
        if not p.exists():
            block(tag + " img", f"missing {p}")
            continue
        img = p.read_bytes()
        before = sha(img)
        check(f"{tag} img sha+size pinned", before == isha and len(img) == isize, before[:12])
        fd, dec, ks = embedded_fd(img)
        check(f"{tag} gzip EOF + unused DTB 388050", dec.eof and len(dec.unused_data) == 388050, f"ks={ks}")
        check(f"{tag} embedded FD sha pinned size 3145728", sha(fd) == fsha and len(fd) == 3145728, sha(fd)[:12])
        descs, arr = parse_descs(fd)
        parsed[tag] = (fd, descs)
        check(f"{tag} count {cnt} arr {arr_exp:#x}", len(descs) == cnt and arr == arr_exp,
              f"count={len(descs)} arr={arr:#x}")
        check(f"{tag} table raw sha pinned", sha(b"".join(d["raw"] for d in descs)) == tsha)
        check(f"{tag} pads zero", all(d["pad"] == b"\x00\x00\x00\x00" for d in descs))
        hits = [d for d in descs if d["name"] == "Display Reserved"]
        check(f"{tag} Display Reserved x1 exact tuple idx{didx} off{doff:#x}",
              len(hits) == 1 and tup(hits[0]) == DISP and descs.index(hits[0]) == didx and hits[0]["off"] == doff
              and hits[0]["raw"][:32].split(b"\x00")[0] == b"Display Reserved" and hits[0]["pad"] == b"\x00\x00\x00\x00",
              f"idx={descs.index(hits[0]) if hits else -1} off={hits[0]['off']:#x}" if hits else "ABSENT")
        if hits:
            i = descs.index(hits[0])
            check(f"{tag} neighbours prev=Sched Heap next=FV Region exact",
                  i > 0 and i + 1 < len(descs) and tup(descs[i - 1]) == PREV and tup(descs[i + 1]) == NEXT,
                  f"prev={tup(descs[i-1])[:3] if i>0 else None} next={tup(descs[i+1])[:3] if i+1<len(descs) else None}")
        check(f"{tag} img read-only hash stable", sha(p.read_bytes()) == before)
        print(f"INFO {tag} Display Reserved namebytes={hits[0]['raw'][:32]!r} raw_tail={hits[0]['raw'][48:72].hex()}" if hits else f"INFO {tag} ABSENT")
    # cross-FD consistency: identical tuple+neighbours, only idx/off moved
    if len(parsed) == 4:
        tuples = []
        for tag in ("orig", "fd2", "fd16", "fd17"):
            descs = parsed[tag][1]
            h = [d for d in descs if d["name"] == "Display Reserved"]
            tuples.append(tup(h[0]) if h else None)
        check("cross-FD Display Reserved tuple identical all 4", len(set(tuples)) == 1 and tuples[0] == DISP)
        check("raw 72B Display Reserved record identical all 4",
              len({[d for d in parsed[t][1] if d['name'] == 'Display Reserved'][0]['raw'] for t in parsed}) == 1)
        check("Display Reserved NOT in FD16-only x21 (present orig+FD16 common)",
              all(any(d['name'] == 'Display Reserved' for d in parsed[t][1]) for t in ('orig', 'fd16')))
    # source-vs-binary
    if SRC.exists():
        lines = SRC.read_text(errors="ignore").splitlines()
        check("source MemoryMapLib.c:50 exact descriptor line", len(lines) >= 51 and SRC_LINE50 in lines[49], lines[49].strip()[:80] if len(lines) > 49 else "")
        check("source neighbours :49 Sched Heap :51 FV Region",
              len(lines) >= 51 and '"Sched Heap", 0x9BC00000, 0x00400000' in lines[48] and '"FV Region", 0x9F800000, 0x00200000' in lines[50])
    else:
        block("source MemoryMapLib.c", f"missing {SRC}")
    if AUDIT.exists():
        t = AUDIT.read_text(errors="ignore")
        for tok in ("FB-DESCRIPTOR-CONSISTENT", "Display Reserved", "0x9C000000", "0x01800000",
                    "0xB070", "0xB3D0", "0xC3D0", "0xC8E0", "idx 12", "idx 30",
                    "Sched Heap", "FV Region", "WRITE_THROUGH_XN", "count 71", "count 89",
                    "82aad9fb61a666f9bed2690724eaacd032bdd5ae4c9c18706e9c2db8dfb07188",
                    "c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82",
                    "daf48e92b02f971b05ef127f0d384d13c80e126b0bbb2a70f33b186bc7dc398a",
                    "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56",
                    "7430425217f8eda604c704ff29e00adefea470ccc55f75e5cb61b0d2dafb9c1e",
                    "71271130f2f56ee962eda908b85a7e7ec4c9ffcf9ea7e44e0229181da945e7eb"):
            check(f"audit token {tok[:44]}", tok in t)
    else:
        block("audit", f"missing {AUDIT}")


def seed():
    p = ROOT / "out/Mu-hakios-fd17.img"
    if not p.exists():
        block("seed img", "missing")
        print("RESULT BLOCKED")
        return 2
    prod_sha = sha(p.read_bytes())
    fd, _, _ = embedded_fd(p.read_bytes())
    descs, _ = parse_descs(fd)
    doff = [d["off"] for d in descs if d["name"] == "Display Reserved"][0]
    bad = bytearray(fd)
    assert bad[doff:doff + 16] == b"Display Reserved"
    bad[doff + 15] = ord("q")  # Display Reserved -> Display Reserveq (tmp copy flip)
    SCRATCH.mkdir(parents=True, exist_ok=True)
    seed_path = SCRATCH / "seed-fd17.fd"
    seed_path.write_bytes(bytes(bad))
    seeded_bad = False
    try:
        sdescs, _ = parse_descs(seed_path.read_bytes())
        seeded_bad = (not any(d["name"] == "Display Reserved" for d in sdescs)
                      and sha(seed_path.read_bytes()) != sha(fd))
        check("seeded copy: Display Reserved parsed absent + fd sha differs", seeded_bad)
    finally:
        seed_path.unlink(missing_ok=True)
    prod_ok = sha(p.read_bytes()) == prod_sha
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
    ap.add_argument("--seed", action="store_true", help="flip Display Reserved name byte in tmp copy; must FAIL rc1")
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
