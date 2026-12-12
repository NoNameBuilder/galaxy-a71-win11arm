#!/usr/bin/env python3
"""DSCPCD1 harness: live asserts DSCPCD1-AUDIT.md actuals (stdlib only).
--seed flips DSCPCD-BLOCK-NAMED in scratch copy -> FAIL rc1 (expected).
Scratch tmp/phase-dscpcd1/ self-cleaned every run."""
import argparse, hashlib, os, pathlib, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-dscpcd1"
AUDIT = ROOT / "DSCPCD1-AUDIT.md"
CHECKS = []

def check(name, cond, detail=""):
    CHECKS.append((name, bool(cond)))
    print(f"{'PASS' if cond else 'FAIL'} {name} {detail}".rstrip())

def sha(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
def lines(p): return pathlib.Path(p).read_text(errors="replace").splitlines()
def has(p, needle): return any(needle in l for l in lines(p))

FEED_PKG = "/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg"
HAK_PKG = "/home/signalss/a71/hakios/arch/arm64/boot/dts/a71/uefi/Platforms/Samsung/a71Pkg"
DSC = pathlib.Path(FEED_PKG) / "a71.dsc"
DSC_HAK = pathlib.Path(HAK_PKG) / "a71.dsc"
HDR = pathlib.Path("/home/signalss/a71/uefi/Mu_Basecore/MdePkg/Include/Protocol/GraphicsOutput.h")
SIL_DEC = pathlib.Path("/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/SiliciumPkg.dec")
MDE_DEC = pathlib.Path("/home/signalss/a71/uefi/Mu_Basecore/MdeModulePkg/MdeModulePkg.dec")
SFB_INC = pathlib.Path("/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc")
SFB_C = pathlib.Path("/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Drivers/SimpleFbDxe/SimpleFb.c")
GC_C = pathlib.Path("/home/signalss/a71/uefi/Mu_Basecore/MdeModulePkg/Universal/Console/GraphicsConsoleDxe/GraphicsConsole.c")
DTSI = pathlib.Path("/home/signalss/a71-mainline/linux-android/drivers/gpu/drm/msm/samsung/S6E3FA9_AMB667UM06/dsi_panel_S6E3FA9_AMB667UM06_fhd_octa_cmd.dtsi")

NAMES = ["PcdFrameBufferWidth", "PcdFrameBufferHeight", "PcdFrameBufferColorDepth",
         "PcdVideoHorizontalResolution", "PcdVideoVerticalResolution", "PcdFrameBuffer"]

def scan_counts(root):
    cnt = {n: 0 for n in NAMES}; files = 0
    for dp, dn, fn in os.walk(root):
        dn[:] = [d for d in dn if d not in ("Build", "__pycache__", ".git")]
        for f in sorted(fn):
            if f.endswith(".pyc"): continue
            files += 1
            try: t = (pathlib.Path(dp) / f).read_text(errors="ignore")
            except OSError: continue
            for n in NAMES: cnt[n] += t.count(n)
    return files, cnt

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true"); args = ap.parse_args()
    audit_text = AUDIT.read_text(errors="replace") if AUDIT.exists() else ""
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed = SCRATCH / "seed" / "DSCPCD1-AUDIT.md"; seed.parent.mkdir(parents=True, exist_ok=True)
        seed.write_text(audit_text.replace("DSCPCD-BLOCK-NAMED", "DSCPCD-SEEDFLIP"))
        audit_text = seed.read_text(errors="replace")
        print(f"SEED flipped DSCPCD-BLOCK-NAMED in {seed}")

    # 1. Verbatim block 85-118 both copies + governing headers
    for tag, p in (("feed", DSC), ("hakios", DSC_HAK)):
        dl = lines(p)
        check(f"{tag} range85-118 setters", dl[87].strip() == "gSiliciumPkgTokenSpaceGuid.PcdFrameBufferWidth|1080"
              and dl[88].strip() == "gSiliciumPkgTokenSpaceGuid.PcdFrameBufferHeight|2400"
              and dl[89].strip() == "gSiliciumPkgTokenSpaceGuid.PcdFrameBufferColorDepth|32"
              and dl[94].strip() == 'gQcomPkgTokenSpaceGuid.PcdPlatformType|"WP"'
              and dl[115].strip() == "gEfiMdeModulePkgTokenSpaceGuid.PcdVideoHorizontalResolution|4096"
              and dl[116].strip() == "gEfiMdeModulePkgTokenSpaceGuid.PcdVideoVerticalResolution|1080",
              f"{dl[87]!r} {dl[115]!r}")
        check(f"{tag} headers+quirk", dl[15] == "[Defines]" and "USE_CUSTOM_DISPLAY_DRIVER" in dl[25] and dl[25].strip().endswith("= 1")
              and dl[36] == "[PcdsFixedAtBuild]" and dl[96] == "[PcdsDynamicDefault]" and dl[118] == "[LibraryClasses]"
              and "PixelFormat=height(2400)" in dl[110] and "QueryMode(0) = {4096,1080}" in dl[112] and dl[117] == "" and dl[85].strip() == "# Simple Frame Buffer",
              f"l16={dl[15]!r} l26={dl[25]!r} l37={dl[36]!r} l97={dl[96]!r} l119={dl[118]!r}")
        # exactly 6 setter lines in 85-118 (strip contains '|')
        setters = [i + 1 for i in range(84, 118) if "|" in dl[i] and not dl[i].strip().startswith("#")]
        check(f"{tag} setter lines in 85-118 == 88,89,90,95,116,117", setters == [88, 89, 90, 95, 116, 117], str(setters))
    check("feed/hakios a71.dsc byte-identical", DSC.read_bytes() == DSC_HAK.read_bytes())

    # 2a. DEC definitions + dsc.inc defaults
    sl, ml = lines(SIL_DEC), lines(MDE_DEC)
    check("SiliciumPkg.dec:39-41", sl[38].strip() == "gSiliciumPkgTokenSpaceGuid.PcdFrameBufferWidth|0|UINT32|0x0000A000"
          and sl[39].strip() == "gSiliciumPkgTokenSpaceGuid.PcdFrameBufferHeight|0|UINT32|0x0000A001"
          and sl[40].strip() == "gSiliciumPkgTokenSpaceGuid.PcdFrameBufferColorDepth|0|UINT8|0x0000A002", str(sl[38:41]))
    check("MdeModulePkg.dec:1986,1991", ml[1985].strip() == "gEfiMdeModulePkgTokenSpaceGuid.PcdVideoHorizontalResolution|800|UINT32|0x40000009"
          and ml[1990].strip() == "gEfiMdeModulePkgTokenSpaceGuid.PcdVideoVerticalResolution|600|UINT32|0x4000000a", str(ml[1985:1991:5]))
    il = lines(SFB_INC)
    check("SiliciumPkg.dsc.inc:108-109 defaults 0", il[107].strip().endswith("PcdVideoHorizontalResolution|0")
          and il[108].strip().endswith("PcdVideoVerticalResolution|0") and il[106] == "[PcdsDynamicDefault]")

    # 2b. Scoped counts
    scopes = [
        ("feed_a71Pkg", FEED_PKG, 25, {"PcdFrameBufferWidth": 1, "PcdFrameBufferHeight": 1, "PcdFrameBufferColorDepth": 1, "PcdVideoHorizontalResolution": 1, "PcdVideoVerticalResolution": 1, "PcdFrameBuffer": 3}),
        ("hakios_a71Pkg", HAK_PKG, 24, {"PcdFrameBufferWidth": 1, "PcdFrameBufferHeight": 1, "PcdFrameBufferColorDepth": 1, "PcdVideoHorizontalResolution": 1, "PcdVideoVerticalResolution": 1, "PcdFrameBuffer": 3}),
        ("SimpleFbDxe", "/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Drivers/SimpleFbDxe", 2, {"PcdFrameBufferWidth": 2, "PcdFrameBufferHeight": 2, "PcdFrameBufferColorDepth": 2, "PcdVideoHorizontalResolution": 0, "PcdVideoVerticalResolution": 0, "PcdFrameBuffer": 6}),
        ("GraphicsConsoleDxe", "/home/signalss/a71/uefi/Mu_Basecore/MdeModulePkg/Universal/Console/GraphicsConsoleDxe", 7, {"PcdFrameBufferWidth": 0, "PcdFrameBufferHeight": 0, "PcdFrameBufferColorDepth": 0, "PcdVideoHorizontalResolution": 2, "PcdVideoVerticalResolution": 2, "PcdFrameBuffer": 0}),
    ]
    for name, root, expf, expc in scopes:
        f, c = scan_counts(root)
        check(f"scope {name} files+counts", f == expf and c == expc, f"got_files={f} exp={expf} got={c}")

    # 2c. Branch condition lines
    dxe = lines(pathlib.Path(FEED_PKG) / "Include/DXE.inc")
    apri = lines(pathlib.Path(FEED_PKG) / "Include/APRIORI.inc")
    check("DXE.inc:66-70 branch", dxe[65].strip() == "!if $(USE_CUSTOM_DISPLAY_DRIVER) == 1"
          and "DisplayDxe.inf" in dxe[66] and dxe[67].strip() == "!else" and "SimpleFbDxe.inf" in dxe[68] and dxe[69].strip() == "!endif", str(dxe[65:70]))
    check("APRIORI.inc:81-85 branch", apri[80].strip() == "!if $(USE_CUSTOM_DISPLAY_DRIVER) == 1"
          and "DisplayDxe.inf" in apri[81] and apri[82].strip() == "!else" and "SimpleFbDxe.inf" in apri[83] and apri[84].strip() == "!endif", str(apri[80:85]))

    # consumers
    sc = lines(SFB_C)
    check("SimpleFb.c:107-109 PcdGet pair", "FixedPcdGet32 (PcdFrameBufferWidth)" in sc[106] and "FixedPcdGet32 (PcdFrameBufferHeight)" in sc[107]
          and "FixedPcdGet32 (PcdFrameBufferColorDepth)" in sc[108])
    check("SimpleFb.c mode map", "Mode->Info->HorizontalResolution = Width;" in sc[174] and "Mode->Info->VerticalResolution" in sc[175]
          and "PixelsPerScanLine    = Width;" in sc[176])
    gc = lines(GC_C)
    check("GraphicsConsole.c:417-418", "HorizontalResolution = PcdGet32 (PcdVideoHorizontalResolution);" in gc[416]
          and "VerticalResolution   = PcdGet32 (PcdVideoVerticalResolution);" in gc[417])

    # 3. Header fields + dtsi expected
    hl = lines(HDR)
    exp_fields = [(63, "UINT32                       Version;"), (67, "UINT32                       HorizontalResolution;"),
                  (71, "UINT32                       VerticalResolution;"), (76, "EFI_GRAPHICS_PIXEL_FORMAT    PixelFormat;"),
                  (81, "EFI_PIXEL_BITMASK            PixelInformation;"), (85, "UINT32                       PixelsPerScanLine;")]
    check("header field lines", all(hl[n - 1].strip() == t for n, t in exp_fields), str([(n, hl[n - 1].strip()) for n, _ in exp_fields]))
    tl = lines(DTSI)
    check("dtsi 1080/2400/24bpp/cmd", "qcom,mdss-dsi-panel-width = <1080>;" in tl[1196] and "qcom,mdss-dsi-panel-height = <2400>;" in tl[1197]
          and "qcom,mdss-dsi-bpp = <24>;" in tl[17] and "dsi_cmd_mode" in tl[47], f"{tl[1196]!r} {tl[1197]!r} {tl[17]!r}")

    # 4. Hash spot
    check("DSC sha+size both", DSC.stat().st_size == 5712 and sha(DSC) == "ed82f9d778b5f1686f38a1ba926e68d7c3c4a7bc169d48863dc750f11f58cc53" == sha(DSC_HAK), sha(DSC))
    check("HDR sha+size", HDR.stat().st_size == 10368 and sha(HDR) == "1f63d49ac45dbc1c00464cff900c61952610d648e551e478428ef2ff601f4092", sha(HDR))
    check("SIL_DEC sha+size", SIL_DEC.stat().st_size == 4488 and sha(SIL_DEC) == "e1d346b8cd55a305e3b4ef3cb3f63471489c674b4343185d615474d5890a99a4", sha(SIL_DEC))
    check("MDE_DEC sha+size", MDE_DEC.stat().st_size == 156367 and sha(MDE_DEC) == "e9ec98a74017dc5a15e7a23191e3c5658370464a9948e7a6201a5911f9827b31", sha(MDE_DEC))

    # 5. Audit tokens
    for tok in ["DSCPCD-BLOCK-NAMED", "FBW_DSC=1080", "FBH_DSC=2400", "FBD_DSC=32", "VIDEOH_DSC=4096", "VIDEOV_DSC=1080",
                "RANGE=85-118", "FEED_FILES=25", "HAK_FILES=24", "FBW_A71=1", "FBH_A71=1", "FBD_A71=1", "VIDEOH_A71=1", "VIDEOV_A71=1",
                "FBW_SFB=2", "FBH_SFB=2", "FBD_SFB=2", "VIDEOH_GC=2", "VIDEOV_GC=2", "FB_GC=0",
                "DSC_SHA=ed82f9d778b5f1686f38a1ba926e68d7c3c4a7bc169d48863dc750f11f58cc53",
                "HDR_SHA=1f63d49ac45dbc1c00464cff900c61952610d648e551e478428ef2ff601f4092",
                "SILICIUM_DEC_SHA=e1d346b8cd55a305e3b4ef3cb3f63471489c674b4343185d615474d5890a99a4",
                "MDE_DEC_SHA=e9ec98a74017dc5a15e7a23191e3c5658370464a9948e7a6201a5911f9827b31",
                "PcdFrameBufferWidth|1080", "PcdVideoHorizontalResolution|4096", "PixelFormat=height(2400)", "QueryMode(0) = {4096,1080}"]:
        check(f"audit token {tok}", tok in audit_text)

    if SCRATCH.exists(): shutil.rmtree(SCRATCH)
    check("scratch absent after run", not SCRATCH.exists(), str(SCRATCH))
    failed = [n for n, ok in CHECKS if not ok]
    print(f"RESULT {'PASS' if not failed else 'FAIL'} checks={len(CHECKS)} failed={len(failed)} {failed}")
    return 1 if failed else 0

if __name__ == "__main__":
    try: sys.exit(main())
    finally:
        if SCRATCH.exists(): shutil.rmtree(SCRATCH, ignore_errors=True)
