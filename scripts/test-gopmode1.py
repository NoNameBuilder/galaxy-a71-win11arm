#!/usr/bin/env python3
"""GOPMODE1 harness: live re-grep/re-strings asserts GOPMODE1-AUDIT.md actuals (stdlib only).
--seed flips GOPMODE-FIELDS-NAMED in a scratch copy -> FAIL rc1 (expected).
Scratch tmp/phase-gopmode1/ self-cleaned every run.
"""
import argparse, hashlib, lzma, pathlib, re, shutil, struct, sys, uuid, zlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-gopmode1"
AUDIT = ROOT / "GOPMODE1-AUDIT.md"
CHECKS = []

def check(name, cond, detail=""):
    CHECKS.append((name, bool(cond)))
    print(f"{'PASS' if cond else 'FAIL'} {name} {detail}".rstrip())

def sha(b): return hashlib.sha256(b).hexdigest()
def lines(p): return p.read_text(errors="replace").splitlines()
def has(p, needle): return any(needle in l for l in lines(p))
def idx(p, needle):
    ls = lines(p)
    return next((i for i, l in enumerate(ls) if needle in l), -1)

# FD helpers: method from FD17BIN1/GOP1 (boot img -> gzip -> FD -> FV_IMAGE LZMA -> walk)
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
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed = SCRATCH / "seed" / "GOPMODE1-AUDIT.md"; seed.parent.mkdir(parents=True, exist_ok=True)
        seed.write_text(audit_text.replace("GOPMODE-FIELDS-NAMED", "GOPMODE-SEEDFLIP"))
        audit_text = seed.read_text(errors="replace")
        print(f"SEED flipped GOPMODE-FIELDS-NAMED in {seed}")

    HDR = pathlib.Path("/home/signalss/a71/uefi/Mu_Basecore/MdePkg/Include/Protocol/GraphicsOutput.h")
    FEED = pathlib.Path("/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg")
    DDBIN = pathlib.Path("/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe")
    SFB = pathlib.Path("/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Drivers/SimpleFbDxe")

    # 1. Struct field order (MODE_INFORMATION, PROTOCOL_MODE, PROTOCOL)
    mi = [idx(HDR, x) for x in ["UINT32                       Version;", "UINT32                       HorizontalResolution;",
          "UINT32                       VerticalResolution;", "EFI_GRAPHICS_PIXEL_FORMAT    PixelFormat;",
          "EFI_PIXEL_BITMASK            PixelInformation;", "UINT32                       PixelsPerScanLine;"]]
    check("MODE_INFORMATION field order Version/HRes/VRes/PF/PixelInfo/PPL", all(i >= 0 for i in mi) and mi == sorted(mi), str(mi))
    pm = [idx(HDR, x) for x in ["UINT32                                  MaxMode;", "UINT32                                  Mode;",
          "EFI_GRAPHICS_OUTPUT_MODE_INFORMATION    *Info;", "UINTN                                   SizeOfInfo;",
          "EFI_PHYSICAL_ADDRESS                    FrameBufferBase;", "UINTN                                   FrameBufferSize;"]]
    check("PROTOCOL_MODE field order MaxMode/Mode/Info/SizeOfInfo/FBBase/FBSize", all(i >= 0 for i in pm) and pm == sorted(pm), str(pm))
    pr = [idx(HDR, x) for x in ["EFI_GRAPHICS_OUTPUT_PROTOCOL_QUERY_MODE    QueryMode;", "EFI_GRAPHICS_OUTPUT_PROTOCOL_SET_MODE      SetMode;",
          "EFI_GRAPHICS_OUTPUT_PROTOCOL_BLT           Blt;", "EFI_GRAPHICS_OUTPUT_PROTOCOL_MODE          *Mode;"]]
    check("PROTOCOL field order QueryMode/SetMode/Blt/Mode", all(i >= 0 for i in pr) and pr == sorted(pr), str(pr))
    check("QueryMode typedef returns MODE_INFORMATION**", has(HDR, "EFI_GRAPHICS_OUTPUT_PROTOCOL_QUERY_MODE)(") and has(HDR, "OUT EFI_GRAPHICS_OUTPUT_MODE_INFORMATION  **Info"))

    # 2. a71.dsc branch + pins + quirk comment (live re-quote)
    dsc = FEED / "a71.dsc"
    check("a71.dsc:26 USE_CUSTOM=1", has(dsc, "USE_CUSTOM_DISPLAY_DRIVER      = 1"))
    check("DXE.inc:66-70 branch", has(FEED / "Include/DXE.inc", "!if $(USE_CUSTOM_DISPLAY_DRIVER) == 1")
          and has(FEED / "Include/DXE.inc", "INF Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.inf")
          and has(FEED / "Include/DXE.inc", "INF SiliciumPkg/Drivers/SimpleFbDxe/SimpleFbDxe.inf"))
    check("a71.dsc:88-90 PcdFrameBuffer 1080/2400/32 (dead)", has(dsc, "gSiliciumPkgTokenSpaceGuid.PcdFrameBufferWidth|1080")
          and has(dsc, "gSiliciumPkgTokenSpaceGuid.PcdFrameBufferHeight|2400")
          and has(dsc, "gSiliciumPkgTokenSpaceGuid.PcdFrameBufferColorDepth|32"))
    check("a71.dsc:116-117 PcdVideo 4096/1080 (live pin)", has(dsc, "gEfiMdeModulePkgTokenSpaceGuid.PcdVideoHorizontalResolution|4096")
          and has(dsc, "gEfiMdeModulePkgTokenSpaceGuid.PcdVideoVerticalResolution|1080"))
    check("a71.dsc quirk comment tokens", has(dsc, "MaxMode == 0xFFFFFFFF") and has(dsc, "QueryMode(0) = {4096,1080}")
          and has(dsc, "NOT the panel's native 1080x2400")
          and has(dsc, "{+0x58: 4096 stride field, +0x5c: width, +0x60: height, +0x64: PF=1,")
          and has(dsc, "see HRes=4096, VRes=width(1080), PixelFormat=height(2400)"))

    # 3. Panel XML (tree) + SimpleFb dead-branch consumer
    xml = FEED / "RawFiles/Panel_ss_a71_S6E3FA9_fhd_cmd.xml"
    check("Panel XML 1080x2400 lines", has(xml, "(1080x2400 24bpp)") and has(xml, "<HorizontalActive>1080</HorizontalActive>") and has(xml, "<VerticalActive>2400</VerticalActive>"))
    check("RAW.inc no Panel", not has(FEED / "Include/RAW.inc", "Panel"))
    sfb = SFB / "SimpleFb.c"
    check("SimpleFb.c PCD->Mode (dead)", has(sfb, "*Width      = FixedPcdGet32 (PcdFrameBufferWidth);")
          and has(sfb, "mFrameBuffer.Mode->MaxMode = 1;")
          and has(sfb, "mFrameBuffer.Mode->Info->HorizontalResolution = Width;")
          and has(sfb, "mFrameBuffer.Mode->Info->VerticalResolution   = Height;")
          and has(sfb, "mFrameBuffer.Mode->Info->PixelsPerScanLine    = Width;"))

    # 4. DisplayDxe binary strings census (tree .efi == FD17 PE, checked below)
    src_ch = [p for p in DDBIN.iterdir() if p.suffix.lower() in (".c", ".h")]
    check("DisplayDxe source .c/.h = 0 (NO-MODE-SOURCE)", len(src_ch) == 0, str(src_ch))
    efi = (DDBIN / "DisplayDxe.efi").read_bytes()
    PE_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
    check("DisplayDxe.efi size+sha", len(efi) == 323584 and sha(efi) == PE_SHA, sha(efi))
    cnt = {t: efi.count(t.encode()) for t in ["1080", "2400", "4096", "QueryMode", "SetMode", "MaxMode",
          "HorizontalResolution", "VerticalResolution", "PixelFormat", "PixelsPerScanLine",
          "HorizontalActive", "VerticalActive", "GraphicsOutput", "S6E3FA9", "24bpp", "2160"]}
    check("bin text counts 1080/2400/4096/QueryMode/SetMode/MaxMode", cnt["1080"] == 12 and cnt["2400"] == 16 and cnt["4096"] == 0
          and cnt["QueryMode"] == 0 and cnt["SetMode"] == 4 and cnt["MaxMode"] == 0, str(cnt))
    check("bin text counts HRes/VRes/PF/PPL/HActive/VActive/GOP", cnt["HorizontalResolution"] == 1 and cnt["VerticalResolution"] == 1
          and cnt["PixelFormat"] == 5 and cnt["PixelsPerScanLine"] == 0 and cnt["HorizontalActive"] == 13
          and cnt["VerticalActive"] == 13 and cnt["GraphicsOutput"] == 1 and cnt["S6E3FA9"] == 14 and cnt["24bpp"] == 6, str(cnt))
    check("bin utf16le 1080/4096 = 0", efi.count("1080".encode("utf-16-le")) == 0 and efi.count("4096".encode("utf-16-le")) == 0)
    strs = [m.group(0) for m in re.finditer(rb"[ -~]{4,}", efi)]
    check("bin mode strings present", any(b"(HorizontalResolution != 0) && (VerticalResolution !=0)" == x for x in strs)
          and any(b"DisplayDxe: Mode Select, Number=%d width=%d height=%d refresh=%x" == x for x in strs)
          and any(b"DisplayDxe: Resolution %dx%d (%d intf)" == x for x in strs)
          and any(b"DisplayUtils: Cannot locate GraphicsOutput." == x for x in strs)
          and any(b"DisplayDxe: MDPSetMode() failed!" == x for x in strs), f"ascii>=4={len(strs)}")
    check("bin embedded AMB667UM06 XML 1080x2400", any(b"<PanelName>AMB667UM06</PanelName>" in x and b"(1080x2400 24bpp)" in x for x in strs))

    # 5. FD17 embedded DisplayDxe (read-only hash spot)
    img = (ROOT / "out/Mu-hakios-fd17.img").read_bytes()
    check("FD17 img size+sha", len(img) == 1564672 and sha(img) == "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56", sha(img))
    ks, = struct.unpack_from("<I", img, 8)
    plain = zlib.decompressobj(31).decompress(img[2048:2048 + ks]); fd = plain[464:464 + 3145728]
    check("FD17 FD sha", sha(fd) == "1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c", sha(fd))
    inn = inner_of(fd)
    check("FD17 inner len+sha", len(inn) == 9232392 and sha(inn) == "060d51b06c20b12bed205ba3976d169ab075401fdbfc6031da4d8016b21bcfbc", f"len={len(inn)}")
    rows = [r for r in walk(inn, 8) if r["name"] == "DisplayDxe"]
    pe = depex = None
    if rows:
        for t, p in rows[0]["secs"]:
            if t == 0x13: depex = p
            if t == 0x10: pe = p
    check("FD17 DisplayDxe FFS row + PE==tree", len(rows) == 1 and rows[0]["guid"] == "4138022F-06C7-4F79-9C94-7E33B511A4E7"
          and rows[0]["type"] == 0x07 and rows[0]["size"] == 323770 and depex is not None and len(depex) == 126
          and pe is not None and len(pe) == 323584 and sha(pe) == PE_SHA and pe == efi,
          f"rows={len(rows)} depex={len(depex) if depex else None}")
    check("FD17 PE token counts == tree", pe is not None and pe.count(b"1080") == 12 and pe.count(b"2400") == 16
          and pe.count(b"4096") == 0 and pe.count(b"QueryMode") == 0 and pe.count(b"SetMode") == 4 and pe.count(b"HorizontalActive") == 13)

    # 6. Audit tokens (live audit, or flipped scratch copy under --seed)
    for tok in ["GOPMODE-FIELDS-NAMED", "BIN_1080=12", "BIN_2400=16", "BIN_4096_TEXT=0", "BIN_QUERYMODE=0",
                "BIN_SETMODE=4", "BIN_MAXMODE=0", "BIN_HORIZONTALACTIVE=13", "BIN_VERTICALACTIVE=13", "SRC_C_H=0",
                "HorizontalResolution", "VerticalResolution", "PcdVideoHorizontalResolution|4096",
                "PcdFrameBufferWidth|1080", "QueryMode(0) = {4096,1080}", "NO-MODE-SOURCE"]:
        check(f"audit token {tok}", tok in audit_text)

    if SCRATCH.exists(): shutil.rmtree(SCRATCH)
    check("scratch absent after run", not SCRATCH.exists(), str(SCRATCH))
    failed = [n for n, ok in CHECKS if not ok]
    print(f"RESULT {'PASS' if not failed else 'FAIL'} checks={len(CHECKS)} failed={len(failed)} {failed}")
    return 1 if failed else 0

if __name__ == "__main__":
    try:
        sys.exit(main())
    finally:
        if SCRATCH.exists(): shutil.rmtree(SCRATCH, ignore_errors=True)
