#!/usr/bin/env python3
"""MEMMAPSPLIT1 harness (stdlib only, read-only on out/).

Live re-parse of embedded FDs in the three Step4 split images
(out/Mu-a71-boot-r08rev.img 88 desc, -r11rev.img 86, -r09rev.img 87)
plus FD16 reference (out/Mu-a71-boot16-fd16.img, 89 desc): pinned
img sha/size vs BOOTSEQ1 tokens, descriptor counts, canonical table
sha, DXE Heap entries exact, tuple diffs vs FD16 (removed/changed
sets), attribution counts R08=1/R11=3/R09=3, exact 4-pair overlap set.
Seed (--seed): tmp FD copy (r09rev), heap name byte flipped, must FAIL rc1.
Exit 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import argparse, hashlib, struct, sys, zlib
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-memmapsplits1"
FD16_IMG = ROOT / "out/Mu-a71-boot16-fd16.img"
AUDIT = ROOT / "MEMMAPSPLIT1-AUDIT.md"
IMGS = {
    "r08rev": (ROOT / "out/Mu-a71-boot-r08rev.img",
               "7518706f2aa0f37b9c621c200c73b690012f67a622a68dd500bfb5793f1868bb",
               "676167cc503ae2de423cfbf50302fa9979af5c93dbee4821c0c2d0b3e680a1a3",
               "e8f64df9ff0c284a45a21db46cad601f71d2c5fdc09b45d3d1ec7bdd581796cf", 88),
    "r11rev": (ROOT / "out/Mu-a71-boot-r11rev.img",
               "cacbb7ada8c5fc520590552e9ce1ca9a6bf5fc97223b200af189038e110aab4b",
               "001cf95bd2ed1cbc4c4d69ad8ae94a3b0e1aa736720daad37a90a4346d25753e",
               "958ccc58f5f1e3deed4adb161071b244e76e799652f5d4cd3bbd8072f1b35636", 86),
    "r09rev": (ROOT / "out/Mu-a71-boot-r09rev.img",
               "10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d",
               "36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa",
               "4d29ea46bf0941b4782baa29e1ff29429316b6d974b02735cf726d791d22497a", 87),
}
FD16_IMG_SHA = "daf48e92b02f971b05ef127f0d384d13c80e126b0bbb2a70f33b186bc7dc398a"
FD16_FD_SHA = "1b12a6d27987ad483dff83df5a90605fbdcc35f3ae3d22e5251b506e6e6fe36d"
FD16_TBL_SHA = "71271130f2f56ee962eda908b85a7e7ec4c9ffcf9ea7e44e0229181da945e7eb"
EXPECT_OVERLAPS = {frozenset(("GPU_CC", "GPU_CPR")), frozenset(("MDSS", "DISP_CC")),
                   frozenset(("IMEM Base", "IMEM Cookie Base")), frozenset(("QTIMER", "APSS_WDT_TMR1"))}
FIELDS = (1, 0, 0x703C07, 7, 1)   # AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN
RESERV = (1, 5, 0x703C07, 0, 1)   # AddMem, MEM_RESERVED, SYS_MEM_CAP, Reserv, WRITE_BACK_XN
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
    per MemoryMapLib.h EFI_MEMORY_REGION_DESCRIPTOR (+48), pad at +68
    (quoted in MEMMAP1-AUDIT.md Parser method)."""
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


def key(d):
    return (d["name"], d["addr"], d["length"], d["hob"], d["res"], d["attr"], d["memtype"], d["arm"])


def T(name, addr, ln, f):
    return (name, addr, ln) + f


# FD16 heap-cluster tuples (MEMMAP1-AUDIT.md) and live split tuples.
HEAP16 = T("DXE Heap", 0x9A917000, 0x012E9000, FIELDS)
ADSP16 = T("PIL ADSP", 0x97F00000, 0x02800000, RESERV)
WLAN = T("WLAN MSA", 0x9A700000, 0x00180000, RESERV)
CDSP16 = T("PIL CDSP Heap Tail", 0x97700000, 0x00800000, RESERV)
NPU16 = T("PIL NPU", 0x9A880000, 0x00080000, RESERV)
FW16 = T("PIL IPA FW", 0x9A900000, 0x00010000, RESERV)
GSI16 = T("PIL IPA GSI", 0x9A910000, 0x00005000, RESERV)
GPU16 = T("PIL GPU", 0x9A915000, 0x00002000, RESERV)
EXP_DIFF = {
    "r08rev": dict(common=87,
                   fd16_only={ADSP16, WLAN},
                   split_only={T("PIL ADSP", 0x97F00000, 0x02980000, RESERV)},
                   removed_names={"WLAN MSA"}, attr="R08=1"),
    "r11rev": dict(common=85,
                   fd16_only={HEAP16, FW16, GSI16, GPU16},
                   split_only={T("DXE Heap", 0x9A900000, 0x01300000, FIELDS)},
                   removed_names={"PIL IPA FW", "PIL IPA GSI", "PIL GPU"}, attr="R11=3"),
    "r09rev": dict(common=82,
                   fd16_only={HEAP16, CDSP16, ADSP16, NPU16, FW16, GSI16, GPU16},
                   split_only={T("DXE Heap", 0x97700000, 0x03000000, FIELDS),
                               T("DXE Heap Upper", 0x9A897000, 0x012F9000, FIELDS),
                               T("PIL IPA FW", 0x9A880000, 0x00010000, RESERV),
                               T("PIL IPA GSI", 0x9A890000, 0x00005000, RESERV),
                               T("PIL GPU", 0x9A895000, 0x00002000, RESERV)},
                   removed_names={"PIL CDSP Heap Tail", "PIL ADSP", "PIL NPU"}, attr="R09=3"),
}
EXP_HEAP = {
    "r08rev": [("DXE Heap", 0x9A917000, 0x012E9000, 0xC808, 27)],
    "r11rev": [("DXE Heap", 0x9A900000, 0x01300000, 0xC778, 25)],
    "r09rev": [("DXE Heap", 0x97700000, 0x03000000, 0xC658, 21),
               ("DXE Heap Upper", 0x9A897000, 0x012F9000, 0xC7C0, 26)],
}
EXP_TOKENS = {  # (DXE Heap substr, DXE Heap\0, DXE Heap Upper, DXE_Heap)
    "r08rev": (3, 2, 0, 1), "r11rev": (3, 2, 0, 1), "r09rev": (4, 2, 1, 1),
}


def verify_side(tag, path, img_sha, fd_sha, tbl_sha, count):
    img = path.read_bytes()
    check(f"{tag} img sha+size 1564672 MATCH pinned", sha(img) == img_sha and len(img) == 1564672, sha(img)[:12])
    fd, dec = embedded_fd(img)
    check(f"{tag} gzip EOF + unused DTB 388050", dec.eof and len(dec.unused_data) == 388050)
    check(f"{tag} embedded FD sha pinned len 3145728", sha(fd) == fd_sha and len(fd) == 3145728, sha(fd)[:12])
    descs, arr = parse_descs(fd)
    check(f"{tag} descriptor count {count}", len(descs) == count and arr == 0xC070,
          f"count={len(descs)} arr={arr:#x}")
    check(f"{tag} table raw sha pinned", sha(b"".join(d["raw"] for d in descs)) == tbl_sha)
    check(f"{tag} pads zero", all(d["pad"] == b"\x00\x00\x00\x00" for d in descs))
    e = EXP_TOKENS.get(tag, (3, 2, 0, 1))
    got = (fd.count(b"DXE Heap"), fd.count(b"DXE Heap\x00"), fd.count(b"DXE Heap Upper"), fd.count(b"DXE_Heap"))
    check(f"{tag} tokens Heap={e[0]} Heap0={e[1]} Upper={e[2]} DXE_Heap={e[3]}", got == e, str(got))
    check(f"{tag} OVERLAPS-4-PRISTINE exact set", overlaps_of(descs) == EXPECT_OVERLAPS, str(overlaps_of(descs)))
    return fd, descs


def normal():
    missing = [str(p) for _, (p, *_rest) in IMGS.items() if not p.exists()]
    if missing or not FD16_IMG.exists():
        for m in missing:
            print(f"MISSING {m}")
        block("imgs", "missing split/fd16 img")
        return
    sides = {"fd16": verify_side("fd16", FD16_IMG, FD16_IMG_SHA, FD16_FD_SHA, FD16_TBL_SHA, 89)}
    for tag, (p, isha, fsha, tsha, cnt) in IMGS.items():
        sides[tag] = verify_side(tag, p, isha, fsha, tsha, cnt)
    fd16c = Counter(key(d) for d in sides["fd16"][1])
    for tag in IMGS:
        descs = sides[tag][1]
        for nm, addr, ln, off, idx in EXP_HEAP[tag]:
            hits = [d for d in descs if d["name"] == nm]
            check(f"{tag} {nm} {addr:#x}+{ln:#x} x1 fields idx{idx}",
                  len(hits) == 1 and hits[0]["addr"] == addr and hits[0]["length"] == ln
                  and (hits[0]["hob"], hits[0]["res"], hits[0]["attr"], hits[0]["memtype"], hits[0]["arm"]) == FIELDS
                  and hits[0]["off"] == off and hits[0]["off"] == 0xC070 + idx * 72,
                  str([(hex(x["addr"]), hex(x["length"]), hex(x["off"])) for x in hits]))
        if tag != "r09rev":
            check(f"{tag} no DXE Heap Upper parsed", not any(d["name"] == "DXE Heap Upper" for d in descs))
        c = Counter(key(d) for d in descs)
        exp = EXP_DIFF[tag]
        only16, onlysplit = fd16c - c, c - fd16c
        check(f"{tag} diff common={exp['common']} fd-only={len(exp['fd16_only'])} split-only={len(exp['split_only'])}",
              sum((c & fd16c).values()) == exp["common"]
              and set(only16) == exp["fd16_only"] and sum(only16.values()) == len(exp["fd16_only"])
              and set(onlysplit) == exp["split_only"] and sum(onlysplit.values()) == len(exp["split_only"]),
              f"only16={sorted(set(only16))} onlysplit={sorted(set(onlysplit))}")
        removed = {k[0] for k in only16} - {k[0] for k in onlysplit}
        check(f"{tag} removed-outright names {exp['attr']} attribution",
              removed == exp["removed_names"] and len(removed) == len(exp["removed_names"]),
              f"removed={sorted(removed)}")
    check("cap128 margins fd16=39 r08=40 r11=42 r09=41",
          [128 - len(sides[t][1]) for t in ("fd16", "r08rev", "r11rev", "r09rev")] == [39, 40, 42, 41])
    if AUDIT.exists():
        t = AUDIT.read_text(errors="ignore")
        toks = ["MEMMAPSPLIT-NAMED", "OVERLAPS-4-PRISTINE-UNCHANGED",
                FD16_IMG_SHA, FD16_FD_SHA, FD16_TBL_SHA,
                IMGS["r08rev"][1], IMGS["r08rev"][2], IMGS["r08rev"][3],
                IMGS["r11rev"][1], IMGS["r11rev"][2], IMGS["r11rev"][3],
                IMGS["r09rev"][1], IMGS["r09rev"][2], IMGS["r09rev"][3],
                "0x9A917000", "0x012E9000", "0x9A900000", "0x01300000",
                "0x97700000", "0x03000000", "0x9A897000", "0x012F9000",
                "WLAN MSA", "PIL ADSP", "PIL IPA FW", "PIL IPA GSI", "PIL GPU",
                "PIL CDSP Heap Tail", "PIL NPU", "DXE Heap Upper",
                "R08=1", "R11=3", "R09=3", "MATCH"]
        for tok in toks:
            check(f"audit token {tok[:40]}", tok in t)
    else:
        block("audit", f"missing {AUDIT}")


def seed():
    path = IMGS["r09rev"][0]
    if not path.exists():
        print(f"MISSING {path}")
        block("seed img", "missing")
        print("RESULT BLOCKED")
        return 2
    prod_sha = sha(path.read_bytes())
    fd, _ = embedded_fd(path.read_bytes())
    descs, _ = parse_descs(fd)
    heap_off = [d["off"] for d in descs if d["name"] == "DXE Heap"][0]
    bad = bytearray(fd)
    assert bad[heap_off:heap_off + 8] == b"DXE Heap"
    bad[heap_off + 6] = ord("q")  # DXE Heap -> DXE Heaq
    SCRATCH.mkdir(parents=True, exist_ok=True)
    seed_path = SCRATCH / "seed-r09rev.fd"
    seed_path.write_bytes(bytes(bad))
    try:
        sdescs, _ = parse_descs(seed_path.read_bytes())
        seeded_bad = (not any(d["name"] == "DXE Heap" for d in sdescs)
                      and sha(seed_path.read_bytes()) != IMGS["r09rev"][2])
        check("seeded copy: DXE Heap parsed absent + sha differs", seeded_bad)
    finally:
        seed_path.unlink(missing_ok=True)
    prod_ok = sha(path.read_bytes()) == prod_sha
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
