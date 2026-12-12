#!/usr/bin/env python3
"""GOPPIN1 harness: live re-grep asserts GOPPIN1-AUDIT.md actuals (stdlib only).
--seed flips GOPPIN-SITE-NAMED in a scratch copy -> FAIL rc1 (expected).
Scratch tmp/phase-goppin1/ self-cleaned every run.
"""
import argparse, hashlib, os, pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-goppin1"
AUDIT = ROOT / "GOPPIN1-AUDIT.md"
CHECKS = []

def check(name, cond, detail=""):
    CHECKS.append((name, bool(cond)))
    print(f"{'PASS' if cond else 'FAIL'} {name} {detail}".rstrip())

def sha(b): return hashlib.sha256(b).hexdigest()
def sha_of(p): return sha(pathlib.Path(p).read_bytes())
def lines(p): return pathlib.Path(p).read_text(errors="replace").splitlines()
def has(p, needle): return any(needle in l for l in lines(p))

BRACE = re.compile(r"\{\s*4096\s*,\s*1080\s*\}")
SAME = re.compile(r"4096.{0,40}1080")
EXTS = {".c", ".h", ".dsc", ".inc", ".dec", ".inf", ".fdf", ".xml", ".py"}

def scan(root, ext_filter=False):
    """walk excl Build/__pycache__/.git; return (walk, scanned, brace_hits, same_hits, ml_pairs)
    hits are (path, lineno1based, text) / (path, from1, to1)."""
    walk = scanned = 0
    brace_hits, same_hits, ml = [], [], []
    for dp, dn, fn in os.walk(root):
        dn[:] = [d for d in dn if d not in ("Build", "__pycache__", ".git")]
        for f in sorted(fn):
            walk += 1
            p = pathlib.Path(dp) / f
            if ext_filter:
                if p.suffix.lower() not in EXTS and not f.lower().endswith(".dsc.inc"):
                    continue
                try:
                    if p.stat().st_size > 3000000:
                        continue
                except OSError:
                    continue
            try:
                ls = p.read_text(errors="ignore").splitlines()
            except OSError:
                continue
            scanned += 1
            for i, line in enumerate(ls):
                if BRACE.search(line):
                    brace_hits.append((str(p), i + 1, line.strip()))
                if SAME.search(line):
                    same_hits.append((str(p), i + 1, line.strip()))
                if "4096" in line:
                    for j in range(i + 1, min(i + 4, len(ls))):
                        if "1080" in ls[j]:
                            ml.append((str(p), i + 1, j + 1))
                            break
    return walk, scanned, brace_hits, same_hits, ml

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true"); args = ap.parse_args()
    audit_text = AUDIT.read_text(errors="replace") if AUDIT.exists() else ""
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed = SCRATCH / "seed" / "GOPPIN1-AUDIT.md"; seed.parent.mkdir(parents=True, exist_ok=True)
        seed.write_text(audit_text.replace("GOPPIN-SITE-NAMED", "GOPPIN-SEEDFLIP"))
        audit_text = seed.read_text(errors="replace")
        print(f"SEED flipped GOPPIN-SITE-NAMED in {seed}")

    FEED_PKG = "/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg"
    HAK_PKG = "/home/signalss/a71/hakios/arch/arm64/boot/dts/a71/uefi/Platforms/Samsung/a71Pkg"
    DSC = pathlib.Path(FEED_PKG) / "a71.dsc"
    DSC_HAK = pathlib.Path(HAK_PKG) / "a71.dsc"
    HDR = pathlib.Path("/home/signalss/a71/uefi/Mu_Basecore/MdePkg/Include/Protocol/GraphicsOutput.h")
    EFI = pathlib.Path("/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi")
    GC = pathlib.Path("/home/signalss/a71/uefi/Mu_Basecore/MdeModulePkg/Universal/Console/GraphicsConsoleDxe/GraphicsConsole.c")
    SFB_INC = pathlib.Path("/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc")

    # 1. Scoped literal hunt: walk/scanned + brace/same/ml actuals (§1 table)
    scopes = [
        ("feed_a71Pkg", FEED_PKG, False, (25, 25, 1, 2, 2)),
        ("hakios_a71Pkg", HAK_PKG, False, (24, 24, 1, 2, 2)),
        ("feed_Platforms", "/home/signalss/a71/uefi/Platforms", False, (1014, 1014, 1, 2, 2)),
        ("Mu_QcomDrivers", "/home/signalss/a71/uefi/Silicon/Qualcomm/QcomPkg/Drivers", False, (4, 4, 0, 0, 0)),
        ("SimpleFbDxe", "/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Drivers/SimpleFbDxe", False, (2, 2, 0, 0, 0)),
        ("GraphicsConsoleDxe", "/home/signalss/a71/uefi/Mu_Basecore/MdeModulePkg/Universal/Console/GraphicsConsoleDxe", False, (7, 7, 0, 0, 0)),
        ("DisplayDxeBin", "/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe", False, (3, 3, 0, 0, 0)),
        ("ProtocolHdrDir", "/home/signalss/a71/uefi/Mu_Basecore/MdePkg/Include/Protocol", False, (252, 252, 0, 0, 0)),
        ("Silicon_broad", "/home/signalss/a71/uefi/Silicon", True, (6786, 3036, 0, 0, 0)),
        ("Mu_Basecore_broad", "/home/signalss/a71/uefi/Mu_Basecore", True, (8826, 6536, 0, 0, 0)),
    ]
    results = {}
    for name, root, extf, exp in scopes:
        w, s, bh, sh, ml = scan(root, ext_filter=extf)
        results[name] = (bh, sh, ml)
        got = (w, s, len(bh), len(sh), len(ml))
        check(f"scope {name} walk/scanned/brace/same/ml", got == exp, f"got={got} exp={exp}")

    # exact hit lines / pairs (feed + hakios)
    for tag, key in (("feed", "feed_a71Pkg"), ("hakios", "hakios_a71Pkg")):
        bh, sh, ml = results[key]
        check(f"{tag} brace hit a71.dsc:113", len(bh) == 1 and bh[0][1] == 113
              and bh[0][0].endswith("a71Pkg/a71.dsc") and "QueryMode(0) = {4096,1080}" in bh[0][2], str(bh))
        check(f"{tag} same lines 111,113", [x[1] for x in sh] == [111, 113], str(sh))
        check(f"{tag} ml pairs 111->112,116->117", [(x[1], x[2]) for x in ml] == [(111, 112), (116, 117)], str(ml))
    check("feed/hakios a71.dsc byte-identical", DSC.read_bytes() == DSC_HAK.read_bytes())

    # 2. Struct context +-15 around :113 (lines 98-128)
    dl = lines(DSC)
    win = dl[97:128]  # 1-based 98..128
    check("a71.dsc:111 HRes/VRes/PF prose", "see HRes=4096, VRes=width(1080), PixelFormat=height(2400)" in dl[110])
    check("a71.dsc:113 QueryMode brace", "QueryMode(0) = {4096,1080}." in dl[112])
    check("a71.dsc:116-117 PCD pin pair", dl[115].strip() == "gEfiMdeModulePkgTokenSpaceGuid.PcdVideoHorizontalResolution|4096"
          and dl[116].strip() == "gEfiMdeModulePkgTokenSpaceGuid.PcdVideoVerticalResolution|1080", f"{dl[115]!r} {dl[116]!r}")
    check("no third brace element {4096,1080,2400} in a71.dsc", not any("{4096,1080,2400}" in l for l in dl))
    check("no struct type token in +-15 window", not any("EFI_GRAPHICS_OUTPUT_MODE_INFORMATION" in l for l in win))
    check("SiliciumPkg.dsc.inc:108-109 defaults 0", lines(SFB_INC)[107].strip().endswith("PcdVideoHorizontalResolution|0")
          and lines(SFB_INC)[108].strip().endswith("PcdVideoVerticalResolution|0"))
    gl = lines(GC)
    check("GraphicsConsole.c:417-418 PcdGet32 pair", "HorizontalResolution = PcdGet32 (PcdVideoHorizontalResolution);" in gl[416]
          and "VerticalResolution   = PcdGet32 (PcdVideoVerticalResolution);" in gl[417])
    check("GraphicsConsole.c QueryMode loop + Info compare", has(GC, "Private->GraphicsOutput->QueryMode (")
          and has(GC, "Info->HorizontalResolution > HorizontalResolution"))

    # 3. Header field map (GraphicsOutput.h :58-86, typedef :102-109)
    hl = lines(HDR)
    exp_fields = [(63, "UINT32                       Version;"),
                  (67, "UINT32                       HorizontalResolution;"),
                  (71, "UINT32                       VerticalResolution;"),
                  (76, "EFI_GRAPHICS_PIXEL_FORMAT    PixelFormat;"),
                  (81, "EFI_PIXEL_BITMASK            PixelInformation;"),
                  (85, "UINT32                       PixelsPerScanLine;")]
    check("header MODE_INFORMATION field lines/order", all(hl[n - 1].strip() == t for n, t in exp_fields),
          str([(n, hl[n - 1].strip()) for n, _ in exp_fields]))
    check("header close + QueryMode typedef Info", hl[85] == "} EFI_GRAPHICS_OUTPUT_MODE_INFORMATION;"
          and "OUT EFI_GRAPHICS_OUTPUT_MODE_INFORMATION  **Info" in hl[107])
    check("header PROTOCOL_MODE MaxMode/Mode lines", "MaxMode;" in hl[226] and "Mode;" in hl[230])

    # 4. Hash spot + binary tokens (read-only)
    check("a71.dsc sha+size (feed==hakios)", DSC.stat().st_size == 5712
          and sha_of(DSC) == "ed82f9d778b5f1686f38a1ba926e68d7c3c4a7bc169d48863dc750f11f58cc53" == sha_of(DSC_HAK), sha_of(DSC))
    check("GraphicsOutput.h sha+size", HDR.stat().st_size == 10368
          and sha_of(HDR) == "1f63d49ac45dbc1c00464cff900c61952610d648e551e478428ef2ff601f4092", sha_of(HDR))
    efi = EFI.read_bytes()
    check("DisplayDxe.efi sha+size", len(efi) == 323584
          and sha(efi) == "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6", sha(efi))
    check("bin ASCII tokens 4096/brace/QueryMode=0, 1080=12, 2400=16",
          efi.count(b"4096") == 0 and efi.count(b"{4096,1080}") == 0 and efi.count(b"QueryMode") == 0
          and efi.count(b"1080") == 12 and efi.count(b"2400") == 16,
          str({t: efi.count(t) for t in (b"4096", b"{4096,1080}", b"QueryMode", b"1080", b"2400")}))

    # 5. Audit tokens
    for tok in ["GOPPIN-SITE-NAMED", "BRACE_FEED=1", "BRACE_HAKIOS=1", "BRACE_PLATFORMS=1",
                "BRACE_SILICON=0", "BRACE_MU=0", "SAME_FEED=2", "ML_FEED=2", "PIN_LINE=113",
                "PIN_PCD_H=116", "PIN_PCD_V=117", "BIN_4096=0", "BIN_BRACE=0", "BIN_1080=12", "BIN_2400=16",
                "DSC_SHA=ed82f9d778b5f1686f38a1ba926e68d7c3c4a7bc169d48863dc750f11f58cc53",
                "HDR_SHA=1f63d49ac45dbc1c00464cff900c61952610d648e551e478428ef2ff601f4092",
                "EFI_SHA=d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6",
                "QueryMode(0) = {4096,1080}", "PcdVideoHorizontalResolution|4096",
                "PcdVideoVerticalResolution|1080", "PixelFormat=height(2400)"]:
        check(f"audit token {tok}", tok in audit_text)

    if SCRATCH.exists():
        shutil.rmtree(SCRATCH)
    check("scratch absent after run", not SCRATCH.exists(), str(SCRATCH))
    failed = [n for n, ok in CHECKS if not ok]
    print(f"RESULT {'PASS' if not failed else 'FAIL'} checks={len(CHECKS)} failed={len(failed)} {failed}")
    return 1 if failed else 0

if __name__ == "__main__":
    try:
        sys.exit(main())
    finally:
        if SCRATCH.exists():
            shutil.rmtree(SCRATCH, ignore_errors=True)
