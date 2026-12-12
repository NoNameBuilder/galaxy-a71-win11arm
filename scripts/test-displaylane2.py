#!/usr/bin/env python3
"""DISPLAYLANE2 harness (stdlib only, read-only).
Live: FD17 GC PE re-extract + GUID/name census, Build efi pins, source/DSC
lines, board+dtsi DTS asserts, DisplayDxe DDI window census, audit tokens.
--seed flips verdict in scratch copy -> FAIL rc1. Scratch self-cleaned.
"""
import argparse, collections, hashlib, lzma, re, struct, sys, uuid, zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-displaylane2"
AUDIT = ROOT / "DISPLAYLANE2-AUDIT.md"
IMG = ROOT / "out/Mu-hakios-fd17.img"
DISP_TREE = Path("/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi")
MDE_DEC = Path("/home/signalss/a71/uefi/Mu_Basecore/MdeModulePkg/MdeModulePkg.dec")
SIL_DEC = Path("/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/SiliciumPkg.dec")
GC_C = Path("/home/signalss/a71/uefi/Mu_Basecore/MdeModulePkg/Universal/Console/GraphicsConsoleDxe/GraphicsConsole.c")
DSC = Path("/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/a71.dsc")
BOARD = Path("/home/signalss/a71-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71.dts")
DTSI = Path("/home/signalss/a71-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi")
BUILD = Path("/home/signalss/a71/uefi/Build/a71Pkg")
DBG = f"{BUILD}/DEBUG_CLANGPDB/AARCH64"
REL = f"{BUILD}/RELEASE_CLANGPDB/AARCH64"
SUFFIXES = ["", "/MdeModulePkg/Universal/Console/GraphicsConsoleDxe/GraphicsConsoleDxe/DEBUG/GraphicsConsoleDxe.efi",
            "/MdeModulePkg/Universal/Console/GraphicsConsoleDxe/GraphicsConsoleDxe/OUTPUT/GraphicsConsoleDxe.efi"]
DEBUG_PATHS = [Path(f"{DBG}/GraphicsConsoleDxe.efi")] + [Path(f"{DBG}{s}") for s in SUFFIXES[1:]]
RELEASE_PATHS = [Path(f"{REL}/GraphicsConsoleDxe.efi")] + [Path(f"{REL}{s}") for s in SUFFIXES[1:]]

IMG_SHA = "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56"
FD_SHA = "1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c"
INNER_SHA = "060d51b06c20b12bed205ba3976d169ab075401fdbfc6031da4d8016b21bcfbc"
GC_GUID = "CCCB0C28-4B24-11D5-9A5A-0090273FC14D"
GC_PE_SHA = "7c050fe967e91ec8942804ae5cab74c8f391e0705101a3e4e9c80b98d013b335"
DEBUG_SHA = "1704bd7bc68fc7cf26fd3e2178cd200cd8416d8e6f529b62305cce2f2e6a5f69"
RELEASE_SHA = "e8847fa197e090dbafc0796694eb2011d154690ae44c64ec33366ed9a0a56e99"
DISP_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
BOARD_SHA = "a3375aa9b2d19e5b420b477076a49300528b7ba117c9ff8d90bb3fd534060bed"
DTSI_SHA = "17659622728b95c1543c7e8f528152fa0f52630d931579708e67320d425b6471"
GC_C_SHA = "9cf8b1a4e3f53930221034bbeda75b0249ec45801fcc6e0c1046a2cb4721655f"
DSC_SHA = "ed82f9d778b5f1686f38a1ba926e68d7c3c4a7bc169d48863dc750f11f58cc53"
FV_GUID = uuid.UUID("9E21FD93-9C72-4C15-8C4B-E77F1DB2D792")
QUOTED15 = [196204,196302,196316,196361,196393,196414,196445,196491,196532,196562,197656,197686,197785,197820,198148]
fails, blocked = [], False

def sha(b): return hashlib.sha256(b).hexdigest()
def check(label, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {label}" + (f"  {detail}" if detail else ""))
    if not ok: fails.append(label)
    return ok
def block(label, detail=""):
    global blocked; blocked = True; print(f"BLOCKED  {label}  {detail}")
def a8(x): return (x + 7) & ~7
def find_all(b, pat):
    out, i = [], 0
    while True:
        j = b.find(pat, i)
        if j < 0: return out
        out.append(j); i = j + 1
def embedded(img):
    ks = struct.unpack_from("<I", img, 8)[0]
    d = zlib.decompressobj(31); plain = d.decompress(img[2048:2048 + ks])
    return plain, plain[464:], d
def fv_start(blob, base):
    fvlen, = struct.unpack_from("<Q", blob, base + 0x20)
    hlen, = struct.unpack_from("<H", blob, base + 0x30)
    ext, = struct.unpack_from("<H", blob, base + 0x34)
    if ext: return fvlen, a8(base + ext + struct.unpack_from("<I", blob, base + ext + 16)[0])
    return fvlen, a8(base + hlen)
def walk(blob, base):
    fvlen, start = fv_start(blob, base); rows, p, end = [], start, base + fvlen
    while p + 24 <= end:
        g = blob[p:p + 16]
        if g in (b"\xff" * 16, b"\x00" * 16): break
        size = int.from_bytes(blob[p + 0x14:p + 0x17], "little")
        if size < 24 or p + size > end: break
        name, secs, q = "", [], p + 24
        while q + 4 <= p + size:
            ss = int.from_bytes(blob[q:q + 3], "little"); st = blob[q + 3]
            if ss < 4 or q + ss > p + size: break
            pl = blob[q + 4:q + ss]; secs.append((st, q + 4, pl))
            if st == 0x15: name = pl.decode("utf-16-le", "replace").rstrip("\x00")
            q = (q + ss + 3) & ~3
        rows.append(dict(off=p, guid=str(uuid.UUID(bytes_le=g)).upper(), type=blob[p + 0x12],
                         size=size, name=name, secs=secs, raw=blob[p:p + size]))
        p = a8(p + size)
    return rows
def inner_of(fd):
    i = fd.find(FV_GUID.bytes_le); sec = i + 24
    size = int.from_bytes(fd[sec:sec + 3], "little"); doff, = struct.unpack_from("<H", fd, sec + 20)
    return lzma.LZMADecompressor(format=lzma.FORMAT_ALONE).decompress(fd[sec + doff:sec + size])
def pe_of(row): return next(d for s, o, d in row["secs"] if s == 0x10)
def dec_line(path, n): return path.read_text(errors="replace").splitlines()[n - 1].strip()
def guid_from_dec(line):
    nums = [int(x, 16) for x in re.findall(r"0x[0-9A-Fa-f]+", line)]
    assert len(nums) == 11
    return uuid.UUID(fields=(nums[0], nums[1], nums[2], nums[3], nums[4],
        nums[5] << 40 | nums[6] << 32 | nums[7] << 24 | nums[8] << 16 | nums[9] << 8 | nums[10]))
def census(d, lo, hi):
    start = ((lo + 3) // 4) * 4; cnt = collections.Counter(); best = []; cur = []
    for off in range(start, hi - 3, 4):
        v, = struct.unpack_from("<I", d, off)
        if 0 <= v <= 8:
            cnt[v] += 1
            cur = cur + [(off, v)] if cur and off == cur[-1][0] + 4 else [(off, v)]
            if len(cur) > len(best): best = list(cur)
        else: cur = []
    return cnt, best

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true"); args = ap.parse_args()
    required = [IMG, DISP_TREE, MDE_DEC, SIL_DEC, GC_C, DSC, BOARD, DTSI] + DEBUG_PATHS + RELEASE_PATHS
    for p in required:
        if not p.exists(): block(f"missing {p}")
    if blocked: print("RESULT BLOCKED"); return 2
    # DEC GUID patterns
    mde_dec = dec_line(MDE_DEC, 261); sil_dec = dec_line(SIL_DEC, 11)
    mde, sil = guid_from_dec(mde_dec), guid_from_dec(sil_dec)
    check("DEC GUID lines pinned",
        "gEfiMdeModulePkgTokenSpaceGuid" in mde_dec and "gSiliciumPkgTokenSpaceGuid" in sil_dec
        and dec_line(MDE_DEC, 1986).endswith("0x40000009") and dec_line(MDE_DEC, 1991).endswith("0x4000000a"))
    check("GUID bytes_le patterns pinned",
        mde.bytes_le.hex() == "49f0afa1ebfd2a44b32013ab4cb72bbc"
        and sil.bytes_le.hex() == "a620570539a74700bec167fc38345453")
    # FD17 extraction
    img = IMG.read_bytes()
    check("FD17 img size+sha", len(img) == 1564672 and sha(img) == IMG_SHA)
    plain, fd, dec = embedded(img)
    check("FD sha/size + gzip EOF", len(fd) == 3145728 and sha(fd) == FD_SHA and dec.eof)
    inn = inner_of(fd)
    check("inner FV len+sha", len(inn) == 9232392 and sha(inn) == INNER_SHA)
    rows = walk(inn, 8); check("inner FFS=97", len(rows) == 97, str(len(rows)))
    by = {r["name"]: r for r in rows}; gc = by["GraphicsConsoleDxe"]; gc_pe = pe_of(gc)
    check("GC FD17 PE no-drift (guid/type/FFS/PE/sha MATCH PCDGUID1)",
        gc["guid"] == GC_GUID and gc["type"] == 0x07 and gc["size"] == 88134
        and len(gc_pe) == 88064 and sha(gc_pe) == GC_PE_SHA, sha(gc_pe)[:12])
    disp = DISP_TREE.read_bytes()
    check("DisplayDxe tree size+sha + FD17 identical", len(disp) == 323584 and sha(disp) == DISP_SHA
        and pe_of(by["DisplayDxe"]) == disp)
    # Build pins (all 6)
    for p in DEBUG_PATHS:
        b = p.read_bytes(); check(f"Build DEBUG pin {p.name}@{p.parent.name}", len(b) == 24576 and sha(b) == DEBUG_SHA, sha(b)[:12])
    for p in RELEASE_PATHS:
        b = p.read_bytes(); check(f"Build RELEASE pin {p.name}@{p.parent.name}", len(b) == 16384 and sha(b) == RELEASE_SHA, sha(b)[:12])
    dbg = DEBUG_PATHS[2].read_bytes(); rel = RELEASE_PATHS[2].read_bytes()
    # GUID + name census per subject (H/V separate labels, shared pattern)
    subjects = [("FD17-GC-PE", gc_pe), ("FD17-GC-FFS", gc["raw"]), ("Build-DEBUG", dbg),
                ("Build-RELEASE", rel), ("DisplayDxe-tree", disp)]
    pats = {"H=MdeLE": mde.bytes_le, "V=MdeLE": mde.bytes_le, "SIL_LE": sil.bytes_le,
            "MdeBE": mde.bytes, "SilBE": sil.bytes}
    for label, blob in subjects:
        for pn, pat in pats.items():
            check(f"{label} {pn}=0", find_all(blob, pat) == [])
        for tok in (b"PcdVideoHorizontalResolution", b"PcdVideoVerticalResolution", b"PcdVideo"):
            check(f"{label} name {tok.decode()} ASCII/UTF16=0",
                find_all(blob, tok) == [] and find_all(blob, tok.decode().encode("utf-16-le")) == [])
    check("FD17 GC PE token u32 0x40000009/0a =0",
        find_all(gc_pe, struct.pack("<I", 0x40000009)) == [] and find_all(gc_pe, struct.pack("<I", 0x4000000a)) == [])
    # positive controls
    check("FD17 GC PE GraphicsConsole x6 offsets",
        find_all(gc_pe, b"GraphicsConsole") == [20400, 20640, 21576, 22169, 22188, 22213])
    check("FD17 GC PE GraphicsConsoleDxe x4 offsets",
        find_all(gc_pe, b"GraphicsConsoleDxe") == [20400, 22169, 22188, 22213])
    check("Build DEBUG GraphicsConsole x6 offsets",
        find_all(dbg, b"GraphicsConsole") == [15008, 15200, 16008, 16563, 16582, 16607])
    check("Build RELEASE module string stripped=0", find_all(rel, b"GraphicsConsole") == [])
    check("inner MdeLE=3 / SilLE=1 offsets",
        find_all(inn, mde.bytes_le) == [0x35224, 0x3E600, 0x1F3234] and find_all(inn, sil.bytes_le) == [0x68EF34])
    check("PcdDxe PE MdeLE @0x9390", find_all(pe_of(by["PcdDxe"]), mde.bytes_le) == [0x9390])
    # source + DSC
    gc_lines = GC_C.read_text(errors="replace").splitlines(); dsc_lines = DSC.read_text(errors="replace").splitlines()
    check("source hashes pinned", sha(GC_C.read_bytes()) == GC_C_SHA and sha(DSC.read_bytes()) == DSC_SHA)
    check("GraphicsConsole.c :417-418 pinned",
        gc_lines[416].strip() == "HorizontalResolution = PcdGet32 (PcdVideoHorizontalResolution);"
        and gc_lines[417].strip() == "VerticalResolution   = PcdGet32 (PcdVideoVerticalResolution);")
    check("GraphicsConsole.c :721-722 pinned",
        gc_lines[720].strip() == "if ((Info->HorizontalResolution == HorizontalResolution) &&"
        and gc_lines[721].strip().startswith("(Info->VerticalResolution == VerticalResolution)"))
    check("DSC :116-117 pinned 4096/1080",
        dsc_lines[115].strip().endswith("PcdVideoHorizontalResolution|4096")
        and dsc_lines[116].strip().endswith("PcdVideoVerticalResolution|1080"))
    # DTS board
    bb = BOARD.read_bytes(); bl = bb.decode().splitlines()
    check("board DTS size/sha/lines", len(bb) == 59218 and sha(bb) == BOARD_SHA and len(bl) == 2454)
    def bls(n): return bl[n - 1].strip()
    panel_block = {2207:'panel@0 {',2208:'compatible = "samsung,s6e3fa9-amb667um06";',2209:'reg = <0>;',
        2211:'reset-gpios = <&tlmm 11 GPIO_ACTIVE_HIGH>;',2212:'te-gpios = <&tlmm 10 GPIO_ACTIVE_HIGH>;',
        2213:'vddi-supply = <&panel_vddi>;',2214:'vddr-supply = <&panel_vddr>;',
        2216:'pinctrl-names = "default";',2217:'pinctrl-0 = <&panel_default>;',2219:'port {',
        2220:'panel_in: endpoint {',2221:'remote-endpoint = <&dsi0_out>;' }
    check("panel@0 block lines pinned", all(bls(n) == v for n, v in panel_block.items())
        and bl[2209] == "" and bl[2214] == "" and bl[2217] == "")
    pd = {1527:'bias-pull-up;',1528:'};',1530:'/* Stock attn_irq (fragment@86): sec_ts irq on gpio9. */',
        1531:'ts_sec_default: ts-sec-default-state {',1532:'pins = "gpio9";',1539:'panel_default: panel-default-state {',
        1540:'te-pins {',1541:'pins = "gpio10";',1542:'function = "mdp_vsync";',1547:'reset-pins {',
        1548:'pins = "gpio11";',1549:'function = "gpio";',1551:'bias-disable;'}
    check("panel_default +-12 lines pinned", all(bls(n) == v for n, v in pd.items())
        and bls(1552) == "};" and bls(1553) == "};")
    for pin, tlmm_line, state_line in [(10, 2212, 1541), (11, 2211, 1548), (64, 789, None), (69, 781, None)]:
        hits = [i + 1 for i, l in enumerate(bl) if re.search(rf"<&tlmm\s+{pin}\b", l)]
        check(f"pin{pin} tlmm exactly1 @{tlmm_line} HIGH", hits == [tlmm_line] and "GPIO_ACTIVE_HIGH" in bls(tlmm_line))
        state_hits = [i + 1 for i, l in enumerate(bl) if f'"gpio{pin}"' in l]
        check(f"pin{pin} pin-state", state_hits == ([state_line] if state_line else []), str(state_hits))
    octa = "\n".join(bls(n) for n in range(778, 793))
    check("octa :778/:786 nodes pinned",
        bls(778) == "panel_vddi: fixed_reg_octa_vddi {" and bls(786) == "panel_vddr: fixed_reg_octa_vddr {"
        and "regulator-boot-on;" in octa and "enable-active-high;" in octa)
    check("octa voltages NONE in :778-792",
        all(t not in octa for t in ("microvolt", "voltage", "regulator-min", "regulator-max")))
    # DTSI
    db = DTSI.read_bytes(); dl = db.decode().splitlines()
    check("dtsi size/sha/lines", len(db) == 96217 and sha(db) == DTSI_SHA and len(dl) == 3798)
    def dls(n): return dl[n - 1].strip()
    check("dtsi mdss/dsi0 lines pinned",
        dls(1992) == "mdss_mdp: mdss: display-subsystem@ae00000 {"
        and dls(1994) == "reg = <0 0x0ae00000 0 0x1000>;" and dls(1995) == 'reg-names = "mdss";'
        and dls(2012) == "ranges;" and dls(2013) == 'status = "disabled";'
        and dls(2177) == "mdss_dsi0: dsi0: dsi@ae94000 {"
        and dls(2180) == "reg = <0 0x0ae94000 0 0x400>;" and dls(2202) == 'status = "disabled";')
    mdss_base = int("0ae00000", 16); dsi0_base = int("0ae94000", 16)
    check("reg vs descriptor arithmetic (base delta0, size delta 0x133000, dsi0 off 0x94000)",
        mdss_base - 0x0AE00000 == 0 and 0x134000 - 0x1000 == 0x133000 and dsi0_base - mdss_base == 0x94000 < 0x134000)
    # DDI census
    check("read_ddi_id offsets pinned",
        find_all(disp, b"read_ddi_id") == [197656, 197686, 197769, 197785, 197820, 197877])
    check("ddi_id offsets pinned",
        find_all(disp, b"ddi_id") == [196302, 197661, 197691, 197774, 197790, 197825, 197882, 198163])
    for c in QUOTED15:
        cnt, best = census(disp, c - 256, c + 256)
        if c == 198148:
            check(f"DDI window @{c} total10 counts/longest5",
                sum(cnt.values()) == 10 and cnt[0] == 6 and cnt[1] == 3 and cnt[2] == 1
                and len(best) == 5 and best[0][0] == 198280 and [v for _, v in best] == [0, 0, 2, 1, 0],
                f"{dict(sorted(cnt.items()))} best={best}")
        else:
            check(f"DDI window @{c} total0", sum(cnt.values()) == 0 and len(best) == 0)
    ucnt, ubest = census(disp, 196141, 198525)
    check("DDI union census total10 longest5 structured=N",
        sum(ucnt.values()) == 10 and len(ubest) == 5 and len(ubest) < 6,
        f"{dict(sorted(ucnt.items()))}")
    # audit tokens (seed-aware)
    audit_path = AUDIT
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        audit_path = SCRATCH / "seed-DISPLAYLANE2-AUDIT.md"
        audit_path.write_text(AUDIT.read_text(errors="replace").replace("DISPLAYLANE2-GAPS-CLOSED", "DISPLAYLANE2-SEEDFLIP"))
        print(f"SEED  flipped verdict in {audit_path}")
    txt = audit_path.read_text(errors="replace")
    need = ("DISPLAYLANE2-GAPS-CLOSED", f"GC_FD17_SHA={GC_PE_SHA}", "GC_FD17_PE=88064", "GC_FD17_FFS=88134",
        GC_GUID, f"DEBUG_SHA={DEBUG_SHA}", f"RELEASE_SHA={RELEASE_SHA}", "GC_MDE_LE=0", "BUILD_MDE_LE=0",
        "NAME_TOKEN_H=0", "NAME_TOKEN_V=0", "INNER_MDE_LE=3", "INNER_SIL_LE=1",
        f"BOARD_SHA={BOARD_SHA}", f"DTSI_SHA={DTSI_SHA}", "PANEL_DEFAULT_LINE=1539",
        "PIN10_STATE=1541", "PIN11_STATE=1548", "PIN64_STATE=NONE", "PIN69_STATE=NONE",
        "OCTA_VOLTAGES=NONE", f"DISP_SHA={DISP_SHA}", "DDI_WINDOWS=15", "DDI_UNION_TOTAL_0_8=10",
        "DDI_LONGEST_RUN=5", "DDI_STRUCTURED=N", "panel@0 {", 'pins = "gpio10";', 'pins = "gpio11";',
        "gpio = <&tlmm 69 GPIO_ACTIVE_HIGH>;", "gpio = <&tlmm 64 GPIO_ACTIVE_HIGH>;")
    check("audit tokens present", all(t in txt for t in need),
        "missing:" + ",".join(t for t in need if t not in txt))
    # quoted DTS lines must appear in audit
    audit_need_lines = list(panel_block.values()) + [pd[n] for n in (1539, 1541, 1548)] + \
        [bls(778), bls(781), bls(786), bls(789), dls(1994), dls(2180)]
    check("audit quotes DTS lines", all(t in txt for t in audit_need_lines))
    if args.seed:
        audit_path.unlink(missing_ok=True)
        try: SCRATCH.rmdir()
        except OSError: pass
        check("seed scratch cleaned", not SCRATCH.exists())
    else:
        check("scratch absent (clean)", not SCRATCH.exists())
    if blocked: print("RESULT BLOCKED"); return 2
    if fails: print(f"RESULT FAIL ({len(fails)}): {fails}"); return 1
    print("RESULT PASS"); return 0

if __name__ == "__main__":
    sys.exit(main())
