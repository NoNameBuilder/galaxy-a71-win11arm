#!/usr/bin/env python3
"""FD17DEPEX1 harness (stdlib, read-only out/trees): live re-extract
both FDs (FD17BIN1 method), assert DisplayDxe DEPEX 126B/7 vs 162B/9,
exact GUID sets, PE identical, producer re-grep of only-FD16 pair
(DEPEX1 method), DEPEX1 APRIORI-bypass tokens, audit tokens.
--seed flips one GUID char in tmp copy of audit -> FAIL rc1.
Exit 0 PASS, 1 FAIL, 2 BLOCKED."""
import hashlib, lzma, os, struct, sys, uuid, zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-fd17depex1"
AUDIT = ROOT / "FD17DEPEX1-AUDIT.md"
DEPEX1 = ROOT / "DEPEX1-AUDIT.md"
FV_GUID = uuid.UUID("9E21FD93-9C72-4C15-8C4B-E77F1DB2D792")
DD = "4138022F-06C7-4F79-9C94-7E33B511A4E7"
PE_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
DEP17_SHA = "c0ddd232d91c06b28271166b6bb19cf313a94d89e9d3c74718abfbe73c342672"
DEP16_SHA = "1160a8a2f29f1ca18fa4b8384384536925bac48301e59f7235e43b0aff451b62"
G1 = "A966CC4F-EE6C-424D-A762-8ED3B5A4A501"
G2 = "47861DFF-556F-4269-9B28-062EC3ECB30D"
COMMON7 = ["157A5C45-21B2-43C5-BA7C-822FEE5FE599", "B0760469-970C-487A-A4B5-28DB7B45CEF1",
           "5BEF7C41-A560-435B-835B-3C3EBF2BD151", "C1BFF82D-6C92-48FB-8355-C7FB4218A4EA",
           "AD9AEC18-7BF0-4809-9E96-3012309F3DF7", "B27AE8B1-3E10-4D07-AB5C-EB9A6DC6FA8F",
           "241AFAE6-885F-4F6C-A7EA-C28EAB79C3E5"]
FD17_GUIDS = COMMON7[:4] + COMMON7[4:]
FD16_GUIDS = COMMON7[:4] + [G1, G2] + COMMON7[4:]
EXT = {".inf", ".dec", ".fdf", ".dsc", ".inc", ".c", ".h", ".cpp", ".hpp", ".depex"}
ROOTS = [("/home/signalss/a71/hakios-devices/a71/uefi", 102),
         ("/home/signalss/a71/uefi", 11282)]
fails = []


def sha(b):
    return hashlib.sha256(b).hexdigest()


def check(label, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {label}" + (f"  {detail}" if detail else ""))
    if not ok:
        fails.append(label)
    return ok


def a8(x):
    return (x + 7) & ~7


def embedded(img_path):
    img = img_path.read_bytes()
    ks, = struct.unpack_from("<I", img, 8)
    plain = zlib.decompressobj(31).decompress(img[2048:2048 + ks])
    return img, plain[464:]


def inner_of(fd):
    i = fd.find(FV_GUID.bytes_le)
    sec = i + 24
    size = int.from_bytes(fd[sec:sec + 3], "little")
    doff, = struct.unpack_from("<H", fd, sec + 20)
    return lzma.LZMADecompressor(format=lzma.FORMAT_ALONE).decompress(fd[sec + doff:sec + size])


def walk(blob, base=8):
    fvlen, = struct.unpack_from("<Q", blob, base + 0x20)
    hlen, = struct.unpack_from("<H", blob, base + 0x30)
    ext, = struct.unpack_from("<H", blob, base + 0x34)
    p = a8(base + ext + struct.unpack_from("<I", blob, base + ext + 16)[0]) if ext else a8(base + hlen)
    rows = []
    while p + 24 <= base + fvlen:
        g = blob[p:p + 16]
        if g in (b"\xff" * 16, b"\x00" * 16):
            break
        size = int.from_bytes(blob[p + 0x14:p + 0x17], "little")
        if size < 24 or p + size > base + fvlen:
            break
        secs, q = [], p + 24
        while q + 4 <= p + size:
            ss = int.from_bytes(blob[q:q + 3], "little")
            st = blob[q + 3]
            if ss < 4 or q + ss > p + size:
                break
            secs.append((st, blob[q + 4:q + ss]))
            q = (q + ss + 3) & ~3
        rows.append(dict(guid=str(uuid.UUID(bytes_le=g)).upper(), type=blob[p + 0x12],
                         size=size, secs=secs))
        p = a8(p + size)
    return rows


def depex_guids(b):
    out, i = [], 0
    while i < len(b):
        if b[i] == 0x08:
            break
        if b[i] == 0x02 and i + 17 <= len(b):
            out.append(str(uuid.UUID(bytes_le=b[i + 1:i + 17])).upper())
            i += 17
            continue
        i += 1
    return out


def side(tag, img_path, fd_sha, ffs_size, dep_len, dep_sha, exp_guids):
    img, fd = embedded(img_path)
    check(f"{tag} img size 1564672 + FD sha pinned", len(img) == 1564672 and sha(fd) == fd_sha,
          sha(fd)[:12])
    rows = walk(inner_of(fd))
    dd = [r for r in rows if r["guid"] == DD]
    check(f"{tag} DisplayDxe unique type0x07 FFS {ffs_size}", len(dd) == 1
          and dd[0]["type"] == 0x07 and dd[0]["size"] == ffs_size,
          str([(r["type"], r["size"]) for r in dd]))
    pe = next(d for s, d in dd[0]["secs"] if s == 0x10)
    dep = next(d for s, d in dd[0]["secs"] if s == 0x13)
    check(f"{tag} PE 323584 sha pinned", len(pe) == 323584 and sha(pe) == PE_SHA)
    check(f"{tag} DEPEX {dep_len}B sha pinned", len(dep) == dep_len and sha(dep) == dep_sha,
          sha(dep)[:12])
    guids = depex_guids(dep)
    check(f"{tag} DEPEX GUIDs count={len(exp_guids)} exact ordered set",
          guids == exp_guids, f"n={len(guids)}")
    return pe, set(guids)


def grep_root(root):
    files, hits = 0, {G1: 0, G2: 0}
    for dp, dn, fn in os.walk(root):
        dn[:] = [d for d in dn if d not in (".git", "Build", ".pytest_cache")]
        for f in fn:
            if os.path.splitext(f)[1].lower() not in EXT:
                continue
            files += 1
            try:
                data = open(os.path.join(dp, f), "rb").read()
            except OSError:
                continue
            low = data.lower()
            for g in (G1, G2):
                if (g.lower().encode() in low or ("{" + g.lower() + "}").encode() in low
                        or g.lower()[:8].encode() in low or uuid.UUID(g).bytes_le in data):
                    hits[g] += 1
    bfiles, bhits = 0, {G1: 0, G2: 0}
    broot = os.path.join(root, "Binaries")
    for dp, dn, fn in os.walk(broot):
        for f in fn:
            if os.path.splitext(f)[1].lower() not in (".efi", ".depex"):
                continue
            bfiles += 1
            data = open(os.path.join(dp, f), "rb").read()
            for g in (G1, G2):
                if uuid.UUID(g).bytes_le in data:
                    bhits[g] += 1
    return files, hits, bfiles, bhits


def main():
    seed_mode = "--seed" in sys.argv
    audit_path = AUDIT
    seed = None
    if seed_mode:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed = SCRATCH / "seed-AUDIT.md"
        seed.write_bytes(AUDIT.read_bytes().replace(G1.encode(), b"B" + G1.encode()[1:]))
        audit_path = seed
        print(f"SEED flipped GUID token in {seed}")
    for p in (ROOT / "out/Mu-hakios-fd17.img", ROOT / "out/Mu-a71-boot16-fd16.img",
              AUDIT, DEPEX1):
        if not p.exists():
            print(f"BLOCKED missing {p}")
            print("RESULT BLOCKED")
            return 2
    pe17, set17 = side("fd17", ROOT / "out/Mu-hakios-fd17.img",
                       "1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c",
                       323770, 126, DEP17_SHA, FD17_GUIDS)
    pe16, set16 = side("fd16", ROOT / "out/Mu-a71-boot16-fd16.img",
                       "1b12a6d27987ad483dff83df5a90605fbdcc35f3ae3d22e5251b506e6e6fe36d",
                       323806, 162, DEP16_SHA, FD16_GUIDS)
    check("PE identical both", pe17 == pe16)
    check("only-FD17 empty / only-FD16 pair / common 7",
          set17 - set16 == set() and set16 - set17 == {G1, G2}
          and set17 & set16 == set(COMMON7) and len(set17) == 7 and len(set16) == 9,
          f"only17={sorted(set17 - set16)} only16={sorted(set16 - set17)}")
    for root, exp_files in ROOTS:
        files, hits, bfiles, bhits = grep_root(root)
        check(f"producer {root}: text files={exp_files} 0 hits, Binaries 80 0 hits",
              files == exp_files and all(v == 0 for v in hits.values())
              and bfiles == 80 and all(v == 0 for v in bhits.values()),
              f"files={files} hits={hits} binfiles={bfiles} bhits={bhits}")
        d = Path(root) / "Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.depex"
        b = d.read_bytes()
        check(f"live tree depex 126B fixed sha {root}", len(b) == 126 and sha(b) == DEP17_SHA)
    d1 = DEPEX1.read_text(errors="replace")
    check("DEPEX1 quoted-semantics tokens", all(t in d1 for t in (
        "NO-PRODUCER-IN-SCOPE", "NO-DISPATCH-EFFECT-APRIORI-BYPASS", "Dispatcher.c:1434",
        "DriverEntry->Dependent = FALSE;", "regardless of the dependency grammar",
        "FC510EE7-FFDC-11D4-BD41-0080C73C8881", "102", "11282")))
    atxt = audit_path.read_text(errors="replace")
    for tok in ("FD17DEPEX-DELTA-NAMED", G1, G2, "NO-PRODUCER-IN-SCOPE",
                "NO-DISPATCH-EFFECT-APRIORI-BYPASS", DEP17_SHA, DEP16_SHA, PE_SHA,
                "126", "162", "323770", "323806", "only-FD17", "only-FD16"):
        check(f"audit token {tok[:40]!r}", tok in atxt)
    if seed_mode:
        seed.unlink(missing_ok=True)
        try:
            SCRATCH.rmdir()
        except OSError:
            pass
        check("production audit untouched by seed", G1.encode() in AUDIT.read_bytes())
    if fails:
        print(f"RESULT FAIL ({len(fails)}): {fails}")
        return 1
    print("RESULT PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
