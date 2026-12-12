#!/usr/bin/env python3
"""GOP1 harness: live re-grep/re-count asserts GOP1-AUDIT.md actuals (stdlib only).
--seed flips GOP-PATH-NAMED in a scratch copy of the audit -> FAIL rc1 (expected).
Scratch tmp/phase-gop1/ self-cleaned every run.
"""
import argparse, collections, hashlib, lzma, pathlib, re, shutil, struct, sys, uuid, zlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-gop1"
AUDIT = ROOT / "GOP1-AUDIT.md"
EXTS = {".c", ".h", ".inf", ".dsc", ".inc", ".fdf", ".dec", ".xml", ".py", ".efi"}
CHECKS = []

def check(name, cond, detail=""):
    CHECKS.append((name, bool(cond), str(detail)))
    print(f"{'PASS' if cond else 'FAIL'} {name} {detail}".rstrip())

def sha(b): return hashlib.sha256(b).hexdigest()

def scan(base):
    files = [p for p in base.rglob("*") if p.is_file() and "__pycache__" not in p.parts and "Build" not in p.parts]
    scanned = [p for p in files if p.suffix.lower() in EXTS]
    agg = collections.Counter()
    toks = [b"GraphicsOutput", b"gEfiGraphicsOutputProtocolGuid", b"EFI_GRAPHICS_OUTPUT_PROTOCOL",
            b"S6E3FA9", b"s6e3fa9", b"InstallMultipleProtocolInterfaces", b"9C000000",
            b"Display Reserved", b"DSIInitSequence", b"samsung_panel", b"write_cmd",
            b"panel_init", b"PanelInit", b"dcs", b"DCS", b"1080", b"2400"]
    for p in scanned:
        d = p.read_bytes()
        for t in toks:
            agg[t.decode()] += d.count(t)
    return len(files), len(scanned), agg

def lines(path):
    return path.read_text(errors="replace").splitlines()

def has_line(path, needle):
    return any(needle in l for l in lines(path))

# ---- FD helpers (method quoted in GOP1-AUDIT.md s4, from test-fd2bin1.py) ----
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
        seed = SCRATCH / "seed" / "GOP1-AUDIT.md"; seed.parent.mkdir(parents=True, exist_ok=True)
        seed.write_text(audit_text.replace("GOP-PATH-NAMED", "GOP-PATH-SEEDFLIP"))
        audit_text = seed.read_text(errors="replace")
        print(f"SEED flipped GOP-PATH-NAMED in {seed}")

    FEED = pathlib.Path("/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg")
    HAKNEST = pathlib.Path("/home/signalss/a71/hakios/arch/arm64/boot/dts/a71/uefi/Platforms/Samsung/a71Pkg")
    QCOMD = pathlib.Path("/home/signalss/a71/uefi/Silicon/Qualcomm/QcomPkg/Drivers")
    SFB = pathlib.Path("/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Drivers/SimpleFbDxe")
    DDBIN = pathlib.Path("/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe")
    GCON = pathlib.Path("/home/signalss/a71/uefi/Mu_Basecore/MdeModulePkg/Universal/Console/GraphicsConsoleDxe")
    HBOARD = pathlib.Path("/home/signalss/a71/hakios/drivers/board")

    w, s, a = scan(FEED)
    check("feed walk/scanned 25/24", (w, s) == (25, 24), f"{w}/{s}")
    check("feed tokens", a["S6E3FA9"] == 2 and a["GraphicsOutput"] == 0 and a["gEfiGraphicsOutputProtocolGuid"] == 0
          and a["EFI_GRAPHICS_OUTPUT_PROTOCOL"] == 0 and a["9C000000"] == 1 and a["Display Reserved"] == 1
          and a["DSIInitSequence"] == 2 and a["write_cmd"] == 0 and a["panel_init"] == 0 and a["dcs"] == 0 and a["DCS"] == 0
          and a["1080"] == 9 and a["2400"] == 9, dict(a))
    w, s, a = scan(HAKNEST)
    check("hakios nested walk/scanned 24/23 S6E=2 GOP=0", (w, s) == (24, 23) and a["S6E3FA9"] == 2 and a["GraphicsOutput"] == 0, f"{w}/{s} S6E={a['S6E3FA9']}")
    w, s, a = scan(QCOMD)
    check("qcom drivers 4/4 all zero", (w, s) == (4, 4) and a["S6E3FA9"] == 0 and a["GraphicsOutput"] == 0 and a["DSIInitSequence"] == 0, f"{w}/{s}")
    w, s, a = scan(SFB)
    check("simplefb 2/2 GOP=2 guid=2 install=1 S6E=0", (w, s) == (2, 2) and a["GraphicsOutput"] == 2 and a["gEfiGraphicsOutputProtocolGuid"] == 2
          and a["EFI_GRAPHICS_OUTPUT_PROTOCOL"] == 6 and a["InstallMultipleProtocolInterfaces"] == 1 and a["S6E3FA9"] == 0 and a["Display Reserved"] == 3, dict(a))
    w, s, a = scan(DDBIN)
    check("displaydxe bin 3/2", (w, s) == (3, 2), f"{w}/{s}")
    check("displaydxe bin tokens", a["S6E3FA9"] == 14 and a["GraphicsOutput"] == 1 and a["DSIInitSequence"] == 14
          and a["samsung_panel"] == 3 and a["Display Reserved"] == 1 and a["PanelInit"] == 1
          and a["write_cmd"] == 0 and a["panel_init"] == 0 and a["dcs"] == 1 and a["DCS"] == 1, dict(a))
    src_ch = [p for p in DDBIN.iterdir() if p.suffix.lower() in (".c", ".h")]
    check("displaydxe source .c/.h = 0 (NO SOURCE)", len(src_ch) == 0, str(src_ch))
    w, s, a = scan(GCON)
    check("graphicsconsole 7/5 GOP=71 S6E=0 consumer TO_START", (w, s) == (7, 5) and a["GraphicsOutput"] == 71 and a["S6E3FA9"] == 0, dict(a))
    check("graphicsconsole inf TO_START", has_line(GCON / "GraphicsConsoleDxe.inf", "gEfiGraphicsOutputProtocolGuid                ## TO_START"))
    w, s, a = scan(HBOARD)
    check("hakios board 120/119 S6E=19 dcs=43 GOP=0", (w, s) == (120, 119) and a["S6E3FA9"] == 19 and a["dcs"] == 43 and a["GraphicsOutput"] == 0 and a["write_cmd"] == 0, f"{w}/{s} S6E={a['S6E3FA9']} dcs={a['dcs']}")

    # quoted lines
    check("DXE.inc taken branch", has_line(FEED / "Include/DXE.inc", "!if $(USE_CUSTOM_DISPLAY_DRIVER) == 1")
          and has_line(FEED / "Include/DXE.inc", "INF Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.inf")
          and has_line(FEED / "Include/DXE.inc", "INF SiliciumPkg/Drivers/SimpleFbDxe/SimpleFbDxe.inf"))
    check("APRIORI.inc taken branch", has_line(FEED / "Include/APRIORI.inc", "INF Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.inf"))
    dsc = FEED / "a71.dsc"
    check("a71.dsc USE_CUSTOM=1 + PcdFrameBuffer 1080x2400/32", has_line(dsc, "USE_CUSTOM_DISPLAY_DRIVER      = 1")
          and has_line(dsc, "gSiliciumPkgTokenSpaceGuid.PcdFrameBufferWidth|1080")
          and has_line(dsc, "gSiliciumPkgTokenSpaceGuid.PcdFrameBufferHeight|2400")
          and has_line(dsc, "gSiliciumPkgTokenSpaceGuid.PcdFrameBufferColorDepth|32"))
    check("a71.dsc QueryMode quirk pin 4096x1080", has_line(dsc, "gEfiMdeModulePkgTokenSpaceGuid.PcdVideoHorizontalResolution|4096")
          and has_line(dsc, "gEfiMdeModulePkgTokenSpaceGuid.PcdVideoVerticalResolution|1080")
          and has_line(dsc, "QueryMode(0) = {4096,1080}") and has_line(dsc, "MaxMode == 0xFFFFFFFF"))
    check("MemoryMapLib Display Reserved 0x9C000000", has_line(FEED / "Library/MemoryMapLib/MemoryMapLib.c",
          '{"Display Reserved", 0x9C000000, 0x01800000, AddMem, MEM_RES, SYS_MEM_CAP, Reserv, WRITE_THROUGH_XN}'))
    xml = FEED / "RawFiles/Panel_ss_a71_S6E3FA9_fhd_cmd.xml"
    check("Panel XML cmd 1080x2400 4lanes DSIInitSequence", has_line(xml, "ss a71 S6E3FA9 AMB667UM06 Command Mode Panel (1080x2400 24bpp)")
          and has_line(xml, "<HorizontalActive>1080</HorizontalActive>") and has_line(xml, "<VerticalActive>2400</VerticalActive>")
          and has_line(xml, "<DSILanes>4</DSILanes>") and has_line(xml, "<DSIInitSequence>"))
    check("SimpleFb install + Display Reserved locate", has_line(SFB / "SimpleFb.c", 'LocateMemoryRegionByName ("Display Reserved", &FrameBufferRegion)')
          and has_line(SFB / "SimpleFb.c", "*BaseAddress = FrameBufferRegion.Address;")
          and has_line(SFB / "SimpleFb.c", "gBS->InstallMultipleProtocolInterfaces (&ImageHandle, &gEfiDevicePathProtocolGuid, &DisplayDevicePath, &gEfiGraphicsOutputProtocolGuid, &mFrameBuffer, NULL);"))
    check("DisplayDxe.inf GUID/PE32/Depex TRUE no Protocols", has_line(DDBIN / "DisplayDxe.inf", "FILE_GUID                      = 4138022F-06C7-4F79-9C94-7E33B511A4E7")
          and has_line(DDBIN / "DisplayDxe.inf", "PE32|DisplayDxe.efi|*") and has_line(DDBIN / "DisplayDxe.inf", "TRUE")
          and not has_line(DDBIN / "DisplayDxe.inf", "gEfiGraphicsOutputProtocolGuid"))
    check("SimpleFb.inf Protocols GOP", has_line(SFB / "SimpleFbDxe.inf", "gEfiGraphicsOutputProtocolGuid")
          and has_line(SFB / "SimpleFbDxe.inf", "ENTRY_POINT                    = RegisterFrameBuffer"))
    check("RAW.inc no Panel FREEFORM", not has_line(FEED / "Include/RAW.inc", "Panel"))

    efi = (DDBIN / "DisplayDxe.efi").read_bytes()
    PE_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
    check("DisplayDxe.efi size+sha", len(efi) == 323584 and sha(efi) == PE_SHA, sha(efi))
    strs = [m.group(0) for m in re.finditer(rb"[ -~]{4,}", efi)]
    check("DisplayDxe.efi strings panel-init class", any(b"DisplayDxe: MDP init failed!" in x for x in strs)
          and any(b"display_panel_power_up_S6E3FA9_AMB667UM06" == x for x in strs)
          and any(b"DisplayUtils: Cannot locate GraphicsOutput." in x for x in strs)
          and any(b"samsung_panel_select_xml_data" == x for x in strs))

    # FDs (read-only hash spot)
    for tag, imgname, imgsha, imgsize, fdsha, innersha, innerlen in [
        ("FD_ORIG", "Mu-hakios-orig.img", "82aad9fb61a666f9bed2690724eaacd032bdd5ae4c9c18706e9c2db8dfb07188", 1488896,
         "b908c66581218b2f500acc383b9b5a4d24cb557e60a9db745a8bd97f1ceec721",
         "665ba6c76afb058b9873327ed6807b12a854fe709ed69b763b651ae4e0b1d8a6", 6664200),
        ("FD17", "Mu-hakios-fd17.img", "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56", 1564672,
         "1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c",
         "060d51b06c20b12bed205ba3976d169ab075401fdbfc6031da4d8016b21bcfbc", 9232392),
    ]:
        img = (ROOT / "out" / imgname).read_bytes()
        check(f"{tag} img size+sha", len(img) == imgsize and sha(img) == imgsha, sha(img)[:12])
        ks, = struct.unpack_from("<I", img, 8)
        dec = zlib.decompressobj(31); plain = dec.decompress(img[2048:2048 + ks]); fd = plain[464:464 + 3145728]
        check(f"{tag} FD sha + raw S6E=0", sha(fd) == fdsha and fd.count(b"S6E3FA9") == 0)
        inn = inner_of(fd)
        check(f"{tag} inner len+sha S6E=14", len(inn) == innerlen and sha(inn) == innersha and inn.count(b"S6E3FA9") == 14,
              f"len={len(inn)} S6E={inn.count(b'S6E3FA9')}")
        rows = [r for r in walk(inn, 8) if r["name"] == "DisplayDxe"]
        ok = len(rows) == 1 and rows[0]["guid"] == "4138022F-06C7-4F79-9C94-7E33B511A4E7" and rows[0]["type"] == 0x07 and rows[0]["size"] == 323770
        depex = pe = None
        if rows:
            for t, p in rows[0]["secs"]:
                if t == 0x13: depex = p
                if t == 0x10: pe = p
        check(f"{tag} DisplayDxe FFS DEPEX126 PEsha S6E14", ok and depex is not None and len(depex) == 126 and pe is not None
              and len(pe) == 323584 and sha(pe) == PE_SHA and pe.count(b"S6E3FA9") == 14 and pe.count(b"GraphicsOutput") == 1,
              f"rows={len(rows)} depex={len(depex) if depex else None}")

    # audit tokens (live audit, or flipped scratch copy under --seed)
    for tok in ["GOP-PATH-NAMED", "FEED_A71PKG_SCANNED=24", "FEED_S6E3FA9=2", "SIMPLEFB_GRAPHICSOUTPUT=2",
                "DISPLAYDXE_S6E3FA9=14", "DISPLAYDXE_SOURCE_C_H=0", "FD_ORIG_S6E3FA9_INNER=14", "FD17_S6E3FA9_INNER=14",
                "NO-MODE-TOKEN", "0x9C000000", "QueryMode(0) = {4096,1080}"]:
        check(f"audit token {tok}", tok in audit_text)

    # cleanup scratch (seed copy lives there); verify absent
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
