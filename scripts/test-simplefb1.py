#!/usr/bin/env python3
"""SIMPLEFB1 harness: live re-grep asserts SIMPLEFB1-AUDIT.md actuals (stdlib only).
--seed flips SIMPLEFB-BRANCH-NAMED in a scratch copy of the audit -> FAIL rc1 (expected).
Scratch tmp/phase-simplefb1/ self-cleaned every run.
"""
import argparse, collections, hashlib, lzma, pathlib, shutil, struct, sys, uuid, zlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-simplefb1"
AUDIT = ROOT / "SIMPLEFB1-AUDIT.md"
CHECKS = []
PE_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"

def check(name, cond, detail=""):
    CHECKS.append((name, bool(cond), str(detail)))
    print(f"{'PASS' if cond else 'FAIL'} {name} {detail}".rstrip())

def sha(b): return hashlib.sha256(b).hexdigest()
def lines(p): return p.read_text(errors="replace").splitlines()
def has_line(p, needle): return any(needle in l for l in lines(p))
def line_no(p, needle):
    for i, l in enumerate(lines(p), 1):
        if needle in l: return i
    return None

def scope(base):
    exts = {".dsc", ".fdf", ".dec", ".inf", ".inc"}
    files = [p for p in base.rglob("*") if p.is_file() and p.suffix.lower() in exts
             and "Build" not in p.parts and "__pycache__" not in p.parts]
    agg = collections.Counter(); byext = {}
    toks = ["USE_CUSTOM_DISPLAY_DRIVER", "USE_CUSTOM", "DisplayDxe", "SimpleFbDxe",
            "PcdFrameBufferWidth", "PcdFrameBufferHeight", "PcdFrameBufferColorDepth",
            "PcdVideoHorizontalResolution", "PcdVideoVerticalResolution"]
    for ext in sorted(exts):
        ps = [p for p in files if p.suffix.lower() == ext]
        byext[ext] = (len(ps), {t: sum(p.read_bytes().count(t.encode()) for p in ps) for t in toks})
    for t in toks: agg[t] = sum(p.read_bytes().count(t.encode()) for p in files)
    return files, byext, agg

def a8(n): return (n + 7) & ~7
FV_GUID = uuid.UUID("9E21FD93-9C72-4C15-8C4B-E77F1DB2D792")
def inner_of(fd):
    i = fd.find(FV_GUID.bytes_le); sec = i + 24
    size = int.from_bytes(fd[sec:sec + 3], "little")
    doff, = struct.unpack_from("<H", fd, sec + 20)
    return lzma.LZMADecompressor(format=lzma.FORMAT_ALONE).decompress(fd[sec + doff:sec + size])
def fv_start(blob, base):
    fvlen, = struct.unpack_from("<Q", blob, base + 0x20)
    hlen, = struct.unpack_from("<H", blob, base + 0x30)
    ext, = struct.unpack_from("<H", blob, base + 0x34)
    if ext: return fvlen, a8(base + ext + struct.unpack_from("<I", blob, base + ext + 16)[0])
    return fvlen, a8(base + hlen)
def walk(blob, base):
    fvlen, start = fv_start(blob, base); rows = []; p = start; end = base + fvlen
    while p + 24 <= end:
        g = blob[p:p + 16]
        if g in (b"\xff" * 16, b"\x00" * 16): break
        size = int.from_bytes(blob[p + 0x14:p + 0x17], "little")
        if size < 24 or p + size > end: break
        name = ""; secs = []; q = p + 24
        while q + 4 <= p + size:
            ss = int.from_bytes(blob[q:q + 3], "little"); st = blob[q + 3]
            if ss < 4 or q + ss > p + size: break
            pl = blob[q + 4:q + ss]; secs.append((st, pl))
            if st == 0x15: name = pl.decode("utf-16-le", "replace").rstrip("\x00")
            q = (q + ss + 3) & ~3
        rows.append(dict(guid=str(uuid.UUID(bytes_le=g)).upper(), type=blob[p + 0x12], size=size, name=name, secs=secs))
        p = a8(p + size)
    return rows

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true"); args = ap.parse_args()
    audit_text = AUDIT.read_text(errors="replace") if AUDIT.exists() else ""
    if args.seed:
        seed = SCRATCH / "seed" / "SIMPLEFB1-AUDIT.md"; seed.parent.mkdir(parents=True, exist_ok=True)
        seed.write_text(audit_text.replace("SIMPLEFB-BRANCH-NAMED", "SIMPLEFB-SEEDFLIP"))
        audit_text = seed.read_text(errors="replace")
        print(f"SEED flipped SIMPLEFB-BRANCH-NAMED in {seed}")

    FEED = pathlib.Path("/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg")
    HAK = pathlib.Path("/home/signalss/a71/hakios/arch/arm64/boot/dts/a71/uefi/Platforms/Samsung/a71Pkg")
    bins = {"feed": pathlib.Path("/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe"),
            "hakios": pathlib.Path("/home/signalss/a71/hakios/arch/arm64/boot/dts/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe")}
    SFB = pathlib.Path("/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Drivers/SimpleFbDxe")

    for tag, base in [("feed", FEED), ("hakios", HAK)]:
        files, byext, agg = scope(base)
        check(f"{tag} scope 13 files ext counts", len(files) == 13 and
              byext[".dsc"][0] == 1 and byext[".fdf"][0] == 1 and byext[".dec"][0] == 1
              and byext[".inf"][0] == 7 and byext[".inc"][0] == 3, f"files={len(files)} { {k: v[0] for k, v in byext.items()} }")
        check(f"{tag} token totals USE=4 DisplayDxe=7 SimpleFbDxe=4", agg["USE_CUSTOM_DISPLAY_DRIVER"] == 4
              and agg["USE_CUSTOM"] == 4 and agg["DisplayDxe"] == 7 and agg["SimpleFbDxe"] == 4
              and agg["PcdFrameBufferWidth"] == 1 and agg["PcdFrameBufferHeight"] == 1
              and agg["PcdFrameBufferColorDepth"] == 1 and agg["PcdVideoHorizontalResolution"] == 1
              and agg["PcdVideoVerticalResolution"] == 1, dict(agg))
        check(f"{tag} per-ext USE/Display/SimpleFb", byext[".dsc"][1]["USE_CUSTOM_DISPLAY_DRIVER"] == 1
              and byext[".dsc"][1]["DisplayDxe"] == 2 and byext[".inc"][1]["USE_CUSTOM_DISPLAY_DRIVER"] == 3
              and byext[".inc"][1]["DisplayDxe"] == 5 and byext[".inc"][1]["SimpleFbDxe"] == 4
              and byext[".fdf"][1]["USE_CUSTOM_DISPLAY_DRIVER"] == 0 and byext[".dec"][1]["USE_CUSTOM_DISPLAY_DRIVER"] == 0
              and byext[".inf"][1]["USE_CUSTOM_DISPLAY_DRIVER"] == 0, byext)

    for tag, base in [("feed", FEED), ("hakios", HAK)]:
        dsc = base / "a71.dsc"
        check(f"{tag} a71.dsc:26 flag=1 at line 26", line_no(dsc, "USE_CUSTOM_DISPLAY_DRIVER") == 26
              and has_line(dsc, "USE_CUSTOM_DISPLAY_DRIVER      = 1")
              and lines(dsc)[15].strip() == "[Defines]")
        check(f"{tag} a71.dsc sibling PCDs 88-90/116-117", has_line(dsc, "gSiliciumPkgTokenSpaceGuid.PcdFrameBufferWidth|1080")
              and has_line(dsc, "gSiliciumPkgTokenSpaceGuid.PcdFrameBufferHeight|2400")
              and has_line(dsc, "gSiliciumPkgTokenSpaceGuid.PcdFrameBufferColorDepth|32")
              and has_line(dsc, "gEfiMdeModulePkgTokenSpaceGuid.PcdVideoHorizontalResolution|4096")
              and has_line(dsc, "gEfiMdeModulePkgTokenSpaceGuid.PcdVideoVerticalResolution|1080"))
        comp = lines(dsc)[144:]
        check(f"{tag} DSC [Components] no display module", lines(dsc)[144].strip() == "[Components]"
              and not any("DisplayDxe" in l or "SimpleFb" in l for l in comp))
        dxe = base / "Include/DXE.inc"; apr = base / "Include/APRIORI.inc"; fdf = base / "a71.fdf"
        check(f"{tag} DXE.inc branch 47/52/66-70", line_no(dxe, "!if $(USE_CUSTOM_DISPLAY_DRIVER) == 1") == 47
              and has_line(dxe, "INF Binaries/a71/QcomPkg/Drivers/CPRDxe/CPRDxe.inf")
              and has_line(dxe, "INF Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.inf")
              and has_line(dxe, "INF SiliciumPkg/Drivers/SimpleFbDxe/SimpleFbDxe.inf")
              and len([l for l in lines(dxe) if "!if $(USE_CUSTOM_DISPLAY_DRIVER) == 1" in l]) == 2
              and lines(dxe)[65].strip() == "!if $(USE_CUSTOM_DISPLAY_DRIVER) == 1"
              and lines(dxe)[67].strip() == "!else" and lines(dxe)[69].strip() == "!endif")
        check(f"{tag} APRIORI.inc branch 81-85", lines(apr)[80].strip() == "!if $(USE_CUSTOM_DISPLAY_DRIVER) == 1"
              and has_line(apr, "INF Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.inf")
              and has_line(apr, "INF SiliciumPkg/Drivers/SimpleFbDxe/SimpleFbDxe.inf")
              and lines(apr)[0].strip() == "APRIORI DXE {")
        check(f"{tag} a71.fdf includes 82-83", has_line(fdf, "!include Include/APRIORI.inc")
              and has_line(fdf, "!include Include/DXE.inc")
              and has_line(dsc, "FLASH_DEFINITION               = a71Pkg/a71.fdf")
              and not has_line(fdf, "USE_CUSTOM_DISPLAY_DRIVER"))
        check(f"{tag} a71.dec empty", (base / "a71.dec").stat().st_size == 0)

    check("feed==hakios dsc/fdf/DXE/APRIORI sha", all(sha((FEED / r).read_bytes()) == sha((HAK / r).read_bytes())
          for r in ["a71.dsc", "a71.fdf", "Include/DXE.inc", "Include/APRIORI.inc"]))

    for tag, d in bins.items():
        names = sorted(p.name for p in d.iterdir()) if d.exists() else []
        ch = [p for p in d.iterdir() if p.suffix.lower() in (".c", ".h")] if d.exists() else ["missing"]
        inf = d / "DisplayDxe.inf"; efi = (d / "DisplayDxe.efi").read_bytes() if (d / "DisplayDxe.efi").exists() else b""
        peoff = int.from_bytes(efi[0x3c:0x40], "little") if len(efi) > 0x40 else -1
        check(f"{tag} DisplayDxe bin dir 3 files .c/.h=0", names == ["DisplayDxe.depex", "DisplayDxe.efi", "DisplayDxe.inf"] and len(ch) == 0, names)
        check(f"{tag} DisplayDxe.inf binary INF no Sources", has_line(inf, "[Binaries.AARCH64]")
              and has_line(inf, "PE32|DisplayDxe.efi|*") and has_line(inf, "DXE_DEPEX|DisplayDxe.depex|*")
              and has_line(inf, "FILE_GUID                      = 4138022F-06C7-4F79-9C94-7E33B511A4E7")
              and not has_line(inf, "[Sources]"))
        check(f"{tag} DisplayDxe.efi 323584 sha PE@0xe58 S6E=14", len(efi) == 323584 and sha(efi) == PE_SHA
              and peoff == 0xe58 and efi[peoff:peoff + 4] == b"PE\x00\x00" and efi.count(b"S6E3FA9") == 14
              and efi.count(b"GraphicsOutput") == 1, f"len={len(efi)} peoff={hex(peoff)} sha={sha(efi)[:12]}")

    check("SimpleFb source INF [Sources] GUID GOP", has_line(SFB / "SimpleFbDxe.inf", "[Sources]")
          and has_line(SFB / "SimpleFbDxe.inf", "FILE_GUID                      = DCFD1E6D-788D-4FFC-8E1B-CA2F75651A92")
          and has_line(SFB / "SimpleFbDxe.inf", "gEfiGraphicsOutputProtocolGuid")
          and has_line(SFB / "SimpleFbDxe.inf", "ENTRY_POINT                    = RegisterFrameBuffer")
          and (SFB / "SimpleFb.c").exists())

    for tag, imgname, imgsha, imgsize, fdsha, innersha, innerlen, ffs_n, depex_n, ffs_size in [
        ("FD17", "Mu-hakios-fd17.img", "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56", 1564672,
         "1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c",
         "060d51b06c20b12bed205ba3976d169ab075401fdbfc6031da4d8016b21bcfbc", 9232392, 97, 126, 323770),
        ("FD16", "Mu-a71-boot16-fd16.img", "daf48e92b02f971b05ef127f0d384d13c80e126b0bbb2a70f33b186bc7dc398a", 1564672,
         "1b12a6d27987ad483dff83df5a90605fbdcc35f3ae3d22e5251b506e6e6fe36d",
         "a6a29c24b164fa028cc16e9bc598d7b296e624acda6e93ffc7ac6842f12bc270", 9232392, 97, 162, 323806),
    ]:
        img = (ROOT / "out" / imgname).read_bytes()
        check(f"{tag} img size+sha", len(img) == imgsize and sha(img) == imgsha, sha(img)[:12])
        ks, = struct.unpack_from("<I", img, 8)
        dec = zlib.decompressobj(31); fd = dec.decompress(img[2048:2048 + ks])[464:464 + 3145728]
        check(f"{tag} FD sha", sha(fd) == fdsha)
        inn = inner_of(fd); rows = walk(inn, 8)
        check(f"{tag} inner len+sha FFS={ffs_n}", len(inn) == innerlen and sha(inn) == innersha and len(rows) == ffs_n, f"len={len(inn)} rows={len(rows)}")
        dd = [r for r in rows if r["name"] == "DisplayDxe"]
        sf_name = [r for r in rows if r["name"] == "SimpleFbDxe"]
        sf_guid = [r for r in rows if r["guid"] == "DCFD1E6D-788D-4FFC-8E1B-CA2F75651A92"]
        depex = pe = None
        if dd:
            for t, p in dd[0]["secs"]:
                if t == 0x13: depex = p
                if t == 0x10: pe = p
        check(f"{tag} DisplayDxe FFS DEPEX{depex_n} PE=stock sha", len(dd) == 1 and dd[0]["guid"] == "4138022F-06C7-4F79-9C94-7E33B511A4E7"
              and dd[0]["type"] == 0x07 and dd[0]["size"] == ffs_size and depex is not None and len(depex) == depex_n
              and pe is not None and len(pe) == 323584 and sha(pe) == PE_SHA
              and int.from_bytes(pe[0x3c:0x40], "little") == 0xe58,
              f"dd={len(dd)} depex={len(depex) if depex else None} pe={sha(pe)[:12] if pe else None}")
        check(f"{tag} SimpleFb absent name+guid=0", len(sf_name) == 0 and len(sf_guid) == 0)

    for tok in ["SIMPLEFB-BRANCH-NAMED", "FEED_SCOPE_FILES=13", "FEED_USE_CUSTOM_DISPLAY_DRIVER=4",
                "HAKIOS_USE_CUSTOM_DISPLAY_DRIVER=4", "FEED_DISPLAYDXE_TOK=7", "FEED_SIMPLEFBDXE_TOK=4",
                "DISPLAYDXE_SOURCE_C_H=0", f"DISPLAYDXE_EFI_SHA={PE_SHA}", "FD17_DISPLAYDXE_FFS=323770",
                "FD17_DEPEX=126", "FD17_SIMPLEFB_FFS=0", "USE_CUSTOM_DISPLAY_DRIVER      = 1"]:
        check(f"audit token {tok}", tok in audit_text)

    if SCRATCH.exists(): shutil.rmtree(SCRATCH)
    check("scratch absent after run", not SCRATCH.exists(), str(SCRATCH))
    failed = [n for n, ok, _ in CHECKS if not ok]
    print(f"RESULT {'PASS' if not failed else 'FAIL'} checks={len(CHECKS)} failed={len(failed)} {failed}")
    return 1 if failed else 0

if __name__ == "__main__":
    try:
        sys.exit(main())
    finally:
        if SCRATCH.exists(): shutil.rmtree(SCRATCH, ignore_errors=True)
