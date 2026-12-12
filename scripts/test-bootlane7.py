#!/usr/bin/env python3
"""BOOTLANE7 harness (stdlib only, read-only, nice -n 10, <=90s).

Provenance census for DisplayDxe DEPEX extra GUID pair in FD2/FD16 (162B)
vs FD17/FD18 (126B):
  G1=A966CC4F-EE6C-424D-A762-8ED3B5A4A501
  G2=47861DFF-556F-4269-9B28-062EC3ECB30D
LE method: canonical GUID encoding, uuid.UUID(s).bytes_le (first three
fields little-endian, rest as-is). Raw whole-image census is done first;
images hold the FV LZMA-compressed inside gzip boot image, so raw x0 is
expected even when present semantically. Inner-FV census therefore uses
parser basis embedded/fv_start/walk/inner_of from
scripts/test-displaylane6.py (same pattern as scripts/test-fd2bin1.py),
cross-checking the LE patterns land in FD2 DisplayDxe DEPEX section 0x13.
Text scopes (extensions .dec/.inf/.dsc/.h/.c/.asl/.dsl, skip .git/Build):
  (a) hakios clone tree, located by a71Pkg dir:
      /home/signalss/a71/hakios-devices/a71/uefi/Platforms/Samsung/a71Pkg
      -> root /home/signalss/a71/hakios-devices/a71/uefi
  (b) /home/signalss/a71/uefi
  (c) /home/signalss/a71/uefi/Mu_Basecore (subset of (b), scanned once via (b))
--seed: write G1/G2 text into scratch copy; seeded census must FAIL rc1.
Scratch tmp/phase-bootlane7/ removed in finally, verified absent every run.
"""
import argparse
import hashlib
import lzma
import pathlib
import shutil
import struct
import sys
import uuid
import zlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-bootlane7"
FD17_IMG = ROOT / "out/Mu-hakios-fd17.img"
FD2_IMG = ROOT / "out/Mu-a71-boot-bisect.img"
A71PKG = pathlib.Path("/home/signalss/a71/hakios-devices/a71/uefi/Platforms/Samsung/a71Pkg")
HAKIOS = A71PKG.parents[2]
UEFI = pathlib.Path("/home/signalss/a71/uefi")
MU = UEFI / "Mu_Basecore"

G1 = "A966CC4F-EE6C-424D-A762-8ED3B5A4A501"
G2 = "47861DFF-556F-4269-9B28-062EC3ECB30D"
GUIDS = (G1, G2)
PAT = {g: uuid.UUID(g).bytes_le for g in GUIDS}
EXTS = {".dec", ".inf", ".dsc", ".h", ".c", ".asl", ".dsl"}
FD17_SHA = "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56"
FD17_SIZE = 1564672
FD2_SHA = "c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82"
FD2_SIZE = 1517568
FD2_FD_SHA = "0c30ac8a31ef3a4b5460fd7c67fec76bea1ac57c1745c0d3abbe377d40a0c82f"
FD17_FD_SHA = "1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c"
FD17_INNER_SHA = "060d51b06c20b12bed205ba3976d169ab075401fdbfc6031da4d8016b21bcfbc"
APRIORI_GUID = "FC510EE7-FFDC-11D4-BD41-0080C73C8881"
DISPLAY_GUID = "4138022F-06C7-4F79-9C94-7E33B511A4E7"
FV_GUID = uuid.UUID("9E21FD93-9C72-4C15-8C4B-E77F1DB2D792")
VERDICT = "BOOTLANE7-NO-PRODUCER-WIDE-SCOPE-PAIR"
fails = []


def sha(b):
    return hashlib.sha256(b).hexdigest()


def ck(cond, msg):
    print(("ok   " if cond else "FAIL ") + msg)
    if not cond:
        fails.append(msg)
    return cond


def find_all(b, pat):
    out, i = [], 0
    while True:
        j = b.find(pat, i)
        if j < 0:
            return out
        out.append(j)
        i = j + 1


# parser basis: scripts/test-displaylane6.py embedded/fv_start/walk/inner_of
def a8(x):
    return (x + 7) & ~7


def embedded(img):
    ks = struct.unpack_from("<I", img, 8)[0]
    d = zlib.decompressobj(31)
    plain = d.decompress(img[2048:2048 + ks])
    return plain, plain[464:], d


def fv_start(blob, base):
    fvlen, = struct.unpack_from("<Q", blob, base + 0x20)
    hlen, = struct.unpack_from("<H", blob, base + 0x30)
    ext, = struct.unpack_from("<H", blob, base + 0x34)
    if ext:
        return fvlen, a8(base + ext + struct.unpack_from("<I", blob, base + ext + 16)[0])
    return fvlen, a8(base + hlen)


def walk(blob, base):
    fvlen, start = fv_start(blob, base)
    rows, p, end = [], start, base + fvlen
    while p + 24 <= end:
        g = blob[p:p + 16]
        if g in (b"\xff" * 16, b"\x00" * 16):
            break
        size = int.from_bytes(blob[p + 0x14:p + 0x17], "little")
        if size < 24 or p + size > end:
            break
        name, secs, q = "", [], p + 24
        while q + 4 <= p + size:
            ss = int.from_bytes(blob[q:q + 3], "little")
            st = blob[q + 3]
            if ss < 4 or q + ss > p + size:
                break
            pl = blob[q + 4:q + ss]
            secs.append((st, q + 4, pl))
            if st == 0x15:
                name = pl.decode("utf-16-le", "replace").rstrip("\x00")
            q = (q + ss + 3) & ~3
        rows.append(dict(off=p, guid=str(uuid.UUID(bytes_le=g)).upper(),
                         type=blob[p + 0x12], size=size, name=name, secs=secs,
                         raw=blob[p:p + size]))
        p = a8(p + size)
    return rows


def inner_of(fd):
    i = fd.find(FV_GUID.bytes_le)
    sec = i + 24
    size = int.from_bytes(fd[sec:sec + 3], "little")
    doff, = struct.unpack_from("<H", fd, sec + 20)
    return lzma.LZMADecompressor(format=lzma.FORMAT_ALONE).decompress(fd[sec + doff:sec + size])


def collect_files(root):
    out = []
    for p in sorted(root.rglob("*")):
        if not p.is_file() or p.suffix.lower() not in EXTS:
            continue
        parts = set(p.relative_to(root).parts)
        if ".git" in parts or "Build" in parts:
            continue
        out.append(p)
    return out


def scan_files(files):
    """Return {guid: [(path, lineno, line_verbatim_stripped)]}.
    Variants covered: upper/lower (case-folded), braced (substring inside
    braces), hyphenated and brace-less/hyphen-less (no-hyphen needle)."""
    hits = {g: [] for g in GUIDS}
    needles = {g: (g.lower(), g.lower().replace("-", "")) for g in GUIDS}
    for p in files:
        text = p.read_text(errors="ignore")
        low = text.lower()
        if not any(n in low for pair in needles.values() for n in pair):
            continue
        for i, line in enumerate(text.splitlines(), 1):
            ll = line.lower()
            for g in GUIDS:
                if needles[g][0] in ll or needles[g][1] in ll:
                    hits[g].append((str(p), i, line.strip()))
    return hits


def print_hits(label, hits):
    for g in GUIDS:
        print(f"TEXT {label} {g} hits={len(hits[g])}")
        for path, ln, line in hits[g][:20]:
            print(f"  {path}:{ln}: {line}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true")
    args = ap.parse_args()
    shutil.rmtree(SCRATCH, ignore_errors=True)
    try:
        # ---- locate by find-equivalent, quote scopes ----
        print(f"find FD17 img: {FD17_IMG} exists={FD17_IMG.exists()}")
        print(f"find FD2 img: {FD2_IMG} exists={FD2_IMG.exists()}")
        print(f"find a71Pkg (hakios clone): {A71PKG} exists={A71PKG.exists()}")
        ck(FD17_IMG.exists() and FD2_IMG.exists() and A71PKG.exists(), "located FD17/FD2/a71Pkg")
        ck(str(HAKIOS) == "/home/signalss/a71/hakios-devices/a71/uefi", f"hakios root={HAKIOS}")
        print(f"LE method: uuid.bytes_le first3 LE rest as-is G1={PAT[G1].hex()} G2={PAT[G2].hex()}")
        ck(PAT[G1].hex() == "4fcc66a96cee4d42a7628ed3b5a4a501", "G1 bytes_le 4fcc66a9...")
        ck(PAT[G2].hex() == "ff1d86476f5569429b28062ec3ecb30d", "G2 bytes_le ff1d8647...")

        # ---- task1: image shas + raw census, then inner cross-check ----
        imgs = {}
        for label, path, size, want_sha, want_fd_sha in [
                ("FD17", FD17_IMG, FD17_SIZE, FD17_SHA, FD17_FD_SHA),
                ("FD2", FD2_IMG, FD2_SIZE, FD2_SHA, FD2_FD_SHA)]:
            b = path.read_bytes()
            got = sha(b)
            match = (len(b) == size and got == want_sha)
            print(f"IMG {label} path={path} size={len(b)} sha={got} expect_prefix={want_sha[:8]}..{want_sha[-2:]} {'MATCH' if match else 'DRIFT-MISMATCH'}")
            ck(match, f"{label} img size/sha {size} {want_sha[:8]}")
            imgs[label] = b
            for g in GUIDS:
                offs = find_all(b, PAT[g])
                print(f"RAW {label} {g} count={len(offs)} offsets={offs[:20]}")
            ck(find_all(b, PAT[G1]) == [] and find_all(b, PAT[G2]) == [],
               f"{label} raw-image G1/G2 x0 (compressed FV; inner census below is semantic)")
            _, fd, dec = embedded(b)
            ck(sha(fd) == want_fd_sha and dec.eof, f"{label} FD sha {want_fd_sha[:8]} gzipEOF={dec.eof}")
            imgs[label + "_fd"] = fd

        inn17 = inner_of(imgs["FD17_fd"])
        ck(len(inn17) == 9232392 and sha(inn17) == FD17_INNER_SHA, "FD17 inner sha/size 060d51b0/9232392")
        rows17 = walk(inn17, 8)
        ck(len(rows17) == 97, f"FD17 inner FFS count={len(rows17)} expect97")
        inn2 = inner_of(imgs["FD2_fd"])
        rows2 = walk(inn2, 8)
        ck(len(rows2) == 94, f"FD2 inner FFS count={len(rows2)} expect94")
        print(f"INNER sizes FD17={len(inn17)} FD2={len(inn2)}")

        for label, inn, rows in (("FD17", inn17, rows17), ("FD2", inn2, rows2)):
            for g in GUIDS:
                offs = find_all(inn, PAT[g])
                print(f"INNER {label} {g} count={len(offs)} offsets={offs[:20]}")
                mods = {}
                for r in rows:
                    h = find_all(r["raw"], PAT[g])
                    if h:
                        mods[r["name"]] = [r["off"] + x for x in h]
                print(f"INNER-MODULES {label} {g} {mods}")
                if label == "FD17":
                    ck(offs == [] and mods == {}, f"FD17 inner {g} x0 count0 modules0")
                else:
                    ck(len(offs) == 1 and list(mods) == ["DisplayDxe"], f"FD2 inner {g} x1 DisplayDxe-only")
        ck(find_all(inn2, PAT[G1]) == [4182329], "FD2 inner G1 offsets [4182329]")
        ck(find_all(inn2, PAT[G2]) == [4182346], "FD2 inner G2 offsets [4182346]")
        ck(find_all(inn17, PAT[G1]) == [] and find_all(inn17, PAT[G2]) == [], "FD17 inner G1/G2 []")

        # DisplayDxe DEPEX section detail (LE cross-check in FD2)
        by2 = {r["name"]: r for r in rows2 if r["name"]}
        by17 = {r["name"]: r for r in rows17 if r["name"]}
        d2, d17 = by2["DisplayDxe"], by17["DisplayDxe"]
        depex2 = [d for s, o, d in d2["secs"] if s == 0x13][0]
        depex17 = [d for s, o, d in d17["secs"] if s == 0x13][0]
        print(f"DisplayDxe FD2 guid={d2['guid']} off={d2['off']} size={d2['size']} DEPEX len={len(depex2)} G1@payload{find_all(depex2,PAT[G1])} G2@payload{find_all(depex2,PAT[G2])}")
        print(f"DisplayDxe FD17 guid={d17['guid']} off={d17['off']} size={d17['size']} DEPEX len={len(depex17)} G1@payload{find_all(depex17,PAT[G1])} G2@payload{find_all(depex17,PAT[G2])}")
        ck(d2["guid"] == DISPLAY_GUID and len(depex2) == 162 and find_all(depex2, PAT[G1]) == [69] and find_all(depex2, PAT[G2]) == [86],
           "FD2 DisplayDxe DEPEX162 G1payload69 G2payload86 (LE cross-check)")
        ck(d17["guid"] == DISPLAY_GUID and len(depex17) == 126 and find_all(depex17, PAT[G1]) == [] and find_all(depex17, PAT[G2]) == [],
           "FD17 DisplayDxe DEPEX126 G1/G2 x0")

        # ---- task4: APRIORI FFS re-verify (FD17 primary, FD2 too) ----
        for label, rows, exp_off, exp_size in (("FD17", rows17, 128, 1196), ("FD2", rows2, 128, 1164)):
            ap = [r for r in rows if r["guid"] == APRIORI_GUID]
            ck(len(ap) == 1, f"{label} APRIORI FFS x1 guid {APRIORI_GUID}")
            r = ap[0]
            print(f"APRIORI {label} guid={r['guid']} type={hex(r['type'])} off={r['off']} size={r['size']} secs={[(hex(s), len(d)) for s,o,d in r['secs']]} G1={find_all(r['raw'],PAT[G1])} G2={find_all(r['raw'],PAT[G2])}")
            ck(r["off"] == exp_off and r["size"] == exp_size and r["type"] == 0x02
               and find_all(r["raw"], PAT[G1]) == [] and find_all(r["raw"], PAT[G2]) == [],
               f"{label} APRIORI raw G1/G2 x0 (raw-image x0 already covers; inner FFS explicit)")
        print("APRIORI note: FD17 raw-image count 0 already covers APRIORI bytes; inner FFS above is explicit offset evidence.")

        # ---- task2: text census scopes ----
        hak_files = collect_files(HAKIOS)
        uefi_files = collect_files(UEFI)
        mu_files = [p for p in uefi_files if p.is_relative_to(MU)]
        print(f"SCOPE a hakios root={HAKIOS} a71Pkg={A71PKG} files={len(hak_files)} method=rglob exts={sorted(EXTS)} skip=.git,Build")
        print(f"SCOPE b uefi root={UEFI} files={len(uefi_files)} method=rglob exts={sorted(EXTS)} skip=.git,Build")
        print(f"SCOPE c Mu_Basecore root={MU} files={len(mu_files)} method=subset-of-b exts={sorted(EXTS)} skip=.git,Build distinct={MU.exists() and MU != UEFI}")
        ck(len(hak_files) == 60, f"scope a file count 60 got={len(hak_files)}")
        ck(len(uefi_files) == 10777, f"scope b file count 10777 got={len(uefi_files)}")
        ck(len(mu_files) == 6052, f"scope c file count 6052 got={len(mu_files)}")
        hak_hits = scan_files(hak_files)
        uefi_hits = scan_files(uefi_files)
        mu_hits = {g: [h for h in uefi_hits[g] if pathlib.PurePath(h[0]).is_relative_to(MU)] for g in GUIDS}
        print_hits("a-hakios", hak_hits)
        print_hits("b-uefi", uefi_hits)
        print_hits("c-Mu_Basecore(subset-b)", mu_hits)
        for label, hh, exp in (("a-hakios", hak_hits, 60), ("b-uefi", uefi_hits, 10777), ("c-Mu_Basecore", mu_hits, 6052)):
            for g in GUIDS:
                ck(hh[g] == [], f"TEXT {label} {g} hits x0 (files={exp})")

        # ---- task3: producer candidates ----
        all_hits = hak_hits[G1] + hak_hits[G2] + uefi_hits[G1] + uefi_hits[G2]
        import re
        symbols = sorted({tok for _, _, line in all_hits for tok in re.findall(r"[A-Za-z_][A-Za-z0-9_]*", line)
                          if "Guid" in tok or "Protocol" in tok})
        producers = []
        if symbols:
            infs = [p for p in hak_files + uefi_files if p.suffix.lower() == ".inf"]
            for sym in symbols:
                for p in infs:
                    for i, line in enumerate(p.read_text(errors="ignore").splitlines(), 1):
                        if sym in line and ("PRODUCES" in line or "PROTOCOL" in line or "Protocol" in line):
                            producers.append((sym, str(p), i, line.strip()))
        print(f"PRODUCER symbols={symbols} producers={producers}")
        if not symbols:
            print("PRODUCER table: x0 symbols from x0 hits; .inf PRODUCES/PROTOCOL grep x0 (vacuous, no symbol)")
        ck(symbols == [] and producers == [], "producer candidates x0 -> NO-PRODUCER-WIDE-SCOPE per GUID")
        for g in GUIDS:
            print(f"VERDICT {g} NO-PRODUCER-WIDE-SCOPE")
        print(f"VERDICT={VERDICT}")

        # ---- seed ----
        if args.seed:
            SCRATCH.mkdir(parents=True, exist_ok=True)
            sp = SCRATCH / "seed-guids.txt"
            sp.write_text(f"{G1}\n{{ {G2.lower()} }}\n")
            seeded = scan_files([sp])
            print(f"SEED wrote {sp} seeded_hits={seeded}")
            ck(not seeded[G1] and not seeded[G2], "seeded G1/G2 text x0 (must FAIL)")
            ck(sha(FD17_IMG.read_bytes()) == FD17_SHA, "production FD17 img untouched by seed")
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
        absent = not SCRATCH.exists()
        print(f"scratch {SCRATCH} absent={absent}")
        if not absent:
            fails.append("scratch not absent")
    if fails:
        print(f"RESULT FAIL ({len(fails)} failures)")
        return 1
    print("RESULT PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
