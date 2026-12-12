#!/usr/bin/env python3
"""DEPEX1 harness (stdlib): live re-grep both trees for the 2 publisher-less
DisplayDxe DEPEX GUIDs, APRIORI-bypass pins in both FDs, audit tokens.
--seed flips one GUID char in a tmp copy of DEPEX1-AUDIT.md -> FAIL rc1."""
import hashlib, lzma, os, re, struct, subprocess, sys, uuid, zlib
from pathlib import Path

PROJ = Path("/home/signalss/galaxy-a71-win11arm")
AUDIT = PROJ / "DEPEX1-AUDIT.md"
FD2BIN1 = PROJ / "FD2BIN1-AUDIT.md"
SCRATCH = PROJ / "tmp/phase-depex1"
G1 = "A966CC4F-EE6C-424D-A762-8ED3B5A4A501"
G2 = "47861DFF-556F-4269-9B28-062EC3ECB30D"
GUIDS = [G1, G2]
EXT = {".inf", ".dec", ".fdf", ".dsc", ".inc", ".c", ".h", ".cpp", ".hpp", ".depex"}
ROOTS = [("/home/signalss/a71/hakios-devices/a71/uefi", 102),
         ("/home/signalss/a71/uefi", 11282)]
FIXED126 = "c0ddd232d91c06b28271166b6bb19cf313a94d89e9d3c74718abfbe73c342672"
STOCK162 = "1160a8a2f29f1ca18fa4b8384384536925bac48301e59f7235e43b0aff451b62"
APRIORI = "FC510EE7-FFDC-11D4-BD41-0080C73C8881"
DDGUID = "4138022F-06C7-4F79-9C94-7E33B511A4E7"
FV_GUID = uuid.UUID("9E21FD93-9C72-4C15-8C4B-E77F1DB2D792")

fails = []
def check(label, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + label + ((" | " + detail) if detail else ""))
    if not ok: fails.append(label)
def sha(b): return hashlib.sha256(b).hexdigest()
def a8(x): return (x + 7) & ~7

def grep_root(root):
    files, hits = 0, {g: 0 for g in GUIDS}
    for dp, dn, fn in os.walk(root):
        dn[:] = [d for d in dn if d not in (".git", "Build", ".pytest_cache")]
        for f in fn:
            if os.path.splitext(f)[1].lower() not in EXT: continue
            files += 1
            try: data = open(os.path.join(dp, f), "rb").read()
            except OSError: continue
            low = data.lower()
            for g in GUIDS:
                if g.lower().encode() in low or ("{" + g.lower() + "}").encode() in low \
                   or g.lower()[:8].encode() in low or uuid.UUID(g).bytes_le in data:
                    hits[g] += 1
    return files, hits

def embedded_fd(img):
    ks, = struct.unpack_from("<I", img, 8)
    plain = zlib.decompressobj(31).decompress(img[2048:2048 + ks])
    return plain[464:]

def inner_of(fd):
    i = fd.find(FV_GUID.bytes_le); sec = i + 24
    size = int.from_bytes(fd[sec:sec + 3], "little")
    doff, = struct.unpack_from("<H", fd, sec + 20)
    return lzma.LZMADecompressor(format=lzma.FORMAT_ALONE).decompress(fd[sec + doff:sec + size])

def walk(blob, base=8):
    fvlen, = struct.unpack_from("<Q", blob, base + 0x20)
    ext, = struct.unpack_from("<H", blob, base + 0x34)
    hlen, = struct.unpack_from("<H", blob, base + 0x30)
    p = a8(base + ext + struct.unpack_from("<I", blob, base + ext + 16)[0]) if ext else a8(base + hlen)
    rows = []
    while p + 24 <= base + fvlen:
        g = blob[p:p + 16]
        if g in (b"\xff" * 16, b"\x00" * 16): break
        size = int.from_bytes(blob[p + 0x14:p + 0x17], "little")
        if size < 24 or p + size > fvlen: break
        secs, q = [], p + 24
        while q + 4 <= p + size:
            ss = int.from_bytes(blob[q:q + 3], "little"); st = blob[q + 3]
            if ss < 4 or q + ss > p + size: break
            secs.append((st, blob[q + 4:q + ss])); q = (q + ss + 3) & ~3
        rows.append(dict(guid=str(uuid.UUID(bytes_le=g)).upper(), size=size, secs=secs))
        p = a8(p + size)
    return rows

def main():
    seed_mode = "--seed" in sys.argv
    audit_path = AUDIT
    if seed_mode:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed = SCRATCH / "seed-AUDIT.md"
        seed.write_bytes(AUDIT.read_bytes().replace(G1.encode(), b"B" + G1.encode()[1:]))
        audit_path = seed
        print(f"SEED flipped GUID token in {seed}")
    # 1. live producer re-grep (actual counts vs audit pins)
    for root, exp_files in ROOTS:
        files, hits = grep_root(root)
        check(f"producer grep {root}: files={exp_files}, 0 hits/GUID",
              files == exp_files and all(v == 0 for v in hits.values()),
              f"actual files={files} hits={hits}")
    # live DisplayDxe.depex both trees = fixed 126 form
    for root, _ in ROOTS:
        d = Path(root) / "Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.depex"
        b = d.read_bytes()
        check(f"live depex 126B fixed {d.parent.parent.parent.name}: {d}",
              len(b) == 126 and sha(b) == FIXED126
              and all(uuid.UUID(g).bytes_le not in b for g in GUIDS), sha(b)[:12])
    # 2. git stock vs fixed depex (hakios-devices e35986c8)
    def gitshow(ref):
        return subprocess.run(["git", "-C", "/home/signalss/a71/hakios-devices",
                               "show", ref], capture_output=True).stdout
    stock = gitshow("e35986c8^:a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.depex")
    fixed = gitshow("e35986c8:a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.depex")
    check("stock depex 162B contains both GUIDs",
          len(stock) == 162 and sha(stock) == STOCK162
          and all(uuid.UUID(g).bytes_le in stock for g in GUIDS), sha(stock)[:12])
    check("fixed depex 126B contains neither GUID",
          len(fixed) == 126 and sha(fixed) == FIXED126
          and all(uuid.UUID(g).bytes_le not in fixed for g in GUIDS), sha(fixed)[:12])
    # 3. DxeCore DEPEX + APRIORI code tokens (Mu_Basecore feed)
    dep = Path("/home/signalss/a71/uefi/Mu_Basecore/MdeModulePkg/Core/Dxe/Dispatcher/Dependency.c").read_text(errors="replace")
    disp = Path("/home/signalss/a71/uefi/Mu_Basecore/MdeModulePkg/Core/Dxe/Dispatcher/Dispatcher.c").read_text(errors="replace")
    apr = Path("/home/signalss/a71/uefi/Mu_Basecore/MdePkg/Include/Guid/Apriori.h").read_text(errors="replace")
    check("PUSH->CoreLocateProtocol FALSE semantics",
          "case EFI_DEP_PUSH:" in dep and "CoreLocateProtocol (&DriverGuid, NULL, &Interface)" in dep
          and "PUSH GUID(%g) = FALSE" in dep)
    check("APRIORI schedules regardless of dependency grammar",
          "schedule regardless of the dependency grammar" in " ".join(apr.split())
          and "DriverEntry->Dependent = FALSE;" in disp
          and "DriverEntry->Scheduled = TRUE;" in disp
          and "RESULT = TRUE (Apriori)" in disp)
    # 4. APRIORI file + DisplayDxe DEPEX contents in both FD images
    for label, imgp, exp_dd in [("orig", PROJ / "out/Mu-hakios-orig.img", False),
                                ("fd2", PROJ / "out/Mu-a71-boot-bisect.img", True)]:
        rows = walk(inner_of(embedded_fd(imgp.read_bytes())))
        ap = [r for r in rows if r["guid"] == APRIORI]
        ok_ap = len(ap) == 1 and ap[0]["size"] == 1164
        dd_in = False
        if ap:
            for st, pl in ap[0]["secs"]:
                if st == 0x19:
                    gs = [str(uuid.UUID(bytes_le=pl[i:i + 16])).upper()
                          for i in range(0, len(pl) - 15, 16)]
                    dd_in = DDGUID in gs and len(gs) == 71
        dd = [r for r in rows if r["guid"] == DDGUID]
        dep_guids = []
        for r in dd:
            for st, pl in r["secs"]:
                if st == 0x13:
                    i = 0
                    while i < len(pl):
                        if pl[i] == 0x08: break
                        if pl[i] == 0x02 and i + 17 <= len(pl):
                            dep_guids.append(str(uuid.UUID(bytes_le=pl[i + 1:i + 17])).upper()); i += 17; continue
                        i += 1
        check(f"{label}: APRIORI 1164B present, DisplayDxe listed, DEPEX GUIDs {'has' if exp_dd else 'lacks'} both",
              ok_ap and dd_in and len(dd) == 1
              and all((g in dep_guids) == exp_dd for g in GUIDS),
              f"apriori={len(ap)} dd_in={dd_in} depex_n={len(dep_guids)}")
    # 5. audit tokens (FD2BIN1 baseline + this audit; seed flips G1 -> FAIL)
    check("FD2BIN1 baseline tokens",
          all(t in FD2BIN1.read_text() for t in [G1, G2, "126->162", "PE identical"]))
    atxt = audit_path.read_text()
    for tok in [G1, G2, "DEPEX-ATTRIBUTED", "NO-PRODUCER-IN-SCOPE",
                "NO-DISPATCH-EFFECT-APRIORI-BYPASS", "PREEXISTING-UNPUBLISHED",
                "102", "11282", "regardless of the dependency grammar", "e35986c8"]:
        check(f"audit token {tok[:40]!r}", tok in atxt)
    if seed_mode:
        seed.unlink(missing_ok=True)
        try: SCRATCH.rmdir()
        except OSError: pass
        check("production audit untouched by seed", G1.encode() in AUDIT.read_bytes())
    if fails:
        print(f"RESULT FAIL ({len(fails)}): {fails}"); return 1
    print("RESULT PASS"); return 0

if __name__ == "__main__":
    sys.exit(main())
