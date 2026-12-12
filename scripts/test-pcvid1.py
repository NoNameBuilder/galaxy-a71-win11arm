#!/usr/bin/env python3
"""PCVID1 harness (stdlib only): live re-grep of PcdVideo* consumers.
Asserts PCVID1-AUDIT.md actuals. --seed flips verdict in scratch copy -> FAIL rc1.
Scratch tmp/phase-pcvid1/ self-cleaned + verified absent every run.
"""
import hashlib, os, shutil, sys

PROJ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(PROJ, "PCVID1-AUDIT.md")
FEED = "/home/signalss/a71/uefi"
HAKIOS = "/home/signalss/a71/hakios/arch/arm64/boot/dts/a71/uefi"
MU_PREFIX = "Mu_Basecore/"
SCRATCH = os.path.join(PROJ, "tmp", "phase-pcvid1")
H = "PcdVideoHorizontalResolution"
V = "PcdVideoVerticalResolution"
PRUNE = {".git", "Build", "__pycache__"}
BINEXT = {".pyc", ".efi", ".fd", ".img", ".bin", ".dll", ".so", ".a", ".o"}

def census(root):
    files = 0; hitfiles = set(); hits = []  # (rel,line,code H/V/B)
    for dp, ds, fs in os.walk(root):
        ds[:] = [d for d in ds if d not in PRUNE]
        for f in fs:
            if os.path.splitext(f)[1] in BINEXT:
                continue
            p = os.path.join(dp, f); files += 1
            try:
                txt = open(p, errors="replace").read()
            except OSError:
                continue
            if "PcdVideo" not in txt:
                continue
            rel = os.path.relpath(p, root)
            for i, ln in enumerate(txt.splitlines(), 1):
                h, v = H in ln, V in ln
                if h or v:
                    hits.append((rel, i, "B" if h and v else ("H" if h else "V")))
                    hitfiles.add(rel)
    return files, hitfiles, hits

def classify(rel, line):
    if rel.endswith(".uni"): return "UNI"
    if rel.endswith(".dec"): return "DECCOMMENT" if line == 1994 else "DEC"
    if ".dsc" in rel: return "DSC"
    if rel.endswith(".inf"): return "INF"
    if rel.endswith(".c"): return "C"
    return "OTHER"

BMC = "Mu_Basecore/MdeModulePkg/"
EXPECTED = {
 ("Common/Mu/MsCorePkg/Library/PlatformBootManagerLib/PlatformBootManagerLib.inf",76,"H"),
 ("Common/Mu/MsCorePkg/Library/PlatformBootManagerLib/PlatformBootManagerLib.inf",77,"V"),
 ("Common/Mu/PcBdsPkg/Library/GraphicsConsoleHelperLib/GraphicsConsoleHelper.c",271,"H"),
 ("Common/Mu/PcBdsPkg/Library/GraphicsConsoleHelperLib/GraphicsConsoleHelper.c",273,"V"),
 ("Common/Mu/PcBdsPkg/Library/GraphicsConsoleHelperLib/GraphicsConsoleHelper.inf",43,"H"),
 ("Common/Mu/PcBdsPkg/Library/GraphicsConsoleHelperLib/GraphicsConsoleHelper.inf",44,"V"),
 ("Common/Mu_OEM_Sample/OemPkg/FrontPage/FrontPage.inf",107,"H"),
 ("Common/Mu_OEM_Sample/OemPkg/FrontPage/FrontPage.inf",108,"V"),
 ("Platforms/Samsung/a71Pkg/a71.dsc",116,"H"),
 ("Platforms/Samsung/a71Pkg/a71.dsc",117,"V"),
 ("Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc",108,"H"),
 ("Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc",109,"V"),
 (BMC+"MdeModulePkg.uni",628,"H"), (BMC+"MdeModulePkg.uni",630,"H"),
 (BMC+"MdeModulePkg.uni",632,"V"), (BMC+"MdeModulePkg.uni",634,"V"),
 (BMC+"MdeModulePkg.dec",1986,"H"), (BMC+"MdeModulePkg.dec",1991,"V"),
 (BMC+"MdeModulePkg.dec",1994,"B"),
 (BMC+"Universal/Console/GraphicsConsoleDxe/GraphicsConsole.c",417,"H"),
 (BMC+"Universal/Console/GraphicsConsoleDxe/GraphicsConsole.c",418,"V"),
 (BMC+"Universal/Console/GraphicsConsoleDxe/GraphicsConsoleDxe.inf",62,"H"),
 (BMC+"Universal/Console/GraphicsConsoleDxe/GraphicsConsoleDxe.inf",63,"V"),
 (BMC+"Library/BootManagerUiLib/BootManagerUiLib.inf",60,"H"),
 (BMC+"Library/BootManagerUiLib/BootManagerUiLib.inf",61,"V"),
 (BMC+"Library/BootManagerUiLib/BootManager.c",260,"H"),
 (BMC+"Library/BootManagerUiLib/BootManager.c",262,"V"),
 (BMC+"Library/BootMaintenanceManagerUiLib/BootMaintenanceManagerUiLib.inf",94,"H"),
 (BMC+"Library/BootMaintenanceManagerUiLib/BootMaintenanceManagerUiLib.inf",95,"V"),
 (BMC+"Library/BootMaintenanceManagerUiLib/BootMaintenance.c",295,"H"),
 (BMC+"Library/BootMaintenanceManagerUiLib/BootMaintenance.c",297,"V"),
 (BMC+"Application/UiApp/FrontPage.c",854,"H"),
 (BMC+"Application/UiApp/FrontPage.c",856,"V"),
 (BMC+"Application/UiApp/UiApp.inf",72,"H"),
 (BMC+"Application/UiApp/UiApp.inf",73,"V"),
 (BMC+"Application/BootManagerMenuApp/BootManagerMenu.c",962,"H"),
 (BMC+"Application/BootManagerMenuApp/BootManagerMenu.c",964,"V"),
 (BMC+"Application/BootManagerMenuApp/BootManagerMenuApp.inf",54,"H"),
 (BMC+"Application/BootManagerMenuApp/BootManagerMenuApp.inf",55,"V"),
}

TOKENS = ["FEED_FILES=18781","FEED_HITFILES=18","FEED_LINES=39","FEED_H=20","FEED_V=20",
 "HAKIOS_FILES=110","HAKIOS_HITFILES=1","HAKIOS_LINES=2","HAKIOS_H=1","HAKIOS_V=1",
 "MU_FILES=8731","MU_HITFILES=12","MU_LINES=27","MU_H=14","MU_V=14",
 "FEED_C=12","FEED_INF=16","FEED_DSC=4","FEED_DEC=2","FEED_UNI=4",
 "BIN_H_ASCII=0","BIN_H_UTF16=0","BIN_V_ASCII=0","BIN_V_UTF16=0",
 "BIN_GUIDNAME_ASCII=0","BIN_GUIDNAME_UTF16=0","SFB_VIDEO=0",
 "DSC_SHA=ed82f9d778b5f1686f38a1ba926e68d7c3c4a7bc169d48863dc750f11f58cc53",
 "DEC_SHA=e9ec98a74017dc5a15e7a23191e3c5658370464a9948e7a6201a5911f9827b31",
 "EFI_SHA=d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6",
 "GC_SHA=9cf8b1a4e3f53930221034bbeda75b0249ec45801fcc6e0c1046a2cb4721655f",
 "PCVID-CONSUMERS-NAMED"]

def lines_of(relpath):
    return open(os.path.join(FEED, relpath), errors="replace").read().splitlines()

def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()

def check_audit_text(txt, fails):
    for t in TOKENS:
        if t not in txt:
            fails.append(f"audit token missing: {t}")

def cleanup():
    if os.path.exists(SCRATCH):
        shutil.rmtree(SCRATCH)
    if os.path.exists(SCRATCH):
        raise AssertionError("scratch not absent after cleanup")

def main():
    seed = "--seed" in sys.argv
    fails = []
    try:
        # --- scopes: feed single walk; Mu = Mu_Basecore/ subset; hakios separate
        feed_files, feed_hitfiles, feed_hits = census(FEED)
        hak_files, hak_hitfiles, hak_hits = census(HAKIOS)
        mu_hits = [h for h in feed_hits if h[0].startswith(MU_PREFIX)]
        mu_hitfiles = {h[0] for h in mu_hits}
        mu_files = 0
        mu_root = os.path.join(FEED, "Mu_Basecore")
        for dp, ds, fs in os.walk(mu_root):
            ds[:] = [d for d in ds if d not in PRUNE]
            mu_files += sum(1 for f in fs if os.path.splitext(f)[1] not in BINEXT)
        def cnt(hits, code):
            return sum(1 for _,_,c in hits if c in (code, "B"))
        scope_expect = [
            ("FEED_FILES", feed_files, 18781), ("FEED_HITFILES", len(feed_hitfiles), 18),
            ("FEED_LINES", len(feed_hits), 39), ("FEED_H", cnt(feed_hits,"H"), 20),
            ("FEED_V", cnt(feed_hits,"V"), 20),
            ("HAKIOS_FILES", hak_files, 110), ("HAKIOS_HITFILES", len(hak_hitfiles), 1),
            ("HAKIOS_LINES", len(hak_hits), 2), ("HAKIOS_H", cnt(hak_hits,"H"), 1),
            ("HAKIOS_V", cnt(hak_hits,"V"), 1),
            ("MU_FILES", mu_files, 8731), ("MU_HITFILES", len(mu_hitfiles), 12),
            ("MU_LINES", len(mu_hits), 27), ("MU_H", cnt(mu_hits,"H"), 14),
            ("MU_V", cnt(mu_hits,"V"), 14),
        ]
        for name, got, want in scope_expect:
            if got != want: fails.append(f"{name} got={got} want={want}")
        # exact feed hit set + classification counts
        if set(feed_hits) != EXPECTED:
            fails.append(f"feed hit set mismatch extra={sorted(set(feed_hits)-EXPECTED)[:5]} missing={sorted(EXPECTED-set(feed_hits))[:5]}")
        from collections import Counter
        cls = Counter(classify(r, n) for r, n, _ in feed_hits)
        for k, want in [("C",12),("INF",16),("DSC",4),("DEC",2),("UNI",4),("DECCOMMENT",1),("OTHER",0)]:
            if cls.get(k,0) != want: fails.append(f"class {k} got={cls.get(k,0)} want={want}")
        if hak_hits != [("Platforms/Samsung/a71Pkg/a71.dsc",116,"H"), ("Platforms/Samsung/a71Pkg/a71.dsc",117,"V")]:
            fails.append(f"hakios hits mismatch: {hak_hits}")

        # --- C-use contexts
        gc = lines_of(BMC+"Universal/Console/GraphicsConsoleDxe/GraphicsConsole.c")
        for ln, sub in [(417,H),(418,V),(426,"HorizontalResolution == 0x0"),
                        (430,"MaxMode = Private->GraphicsOutput->Mode->MaxMode;"),
                        (432,"for (ModeIndex = 0;"),(440,"Info->HorizontalResolution > HorizontalResolution"),
                        (441,"Info->VerticalResolution >"),(443,"HorizontalResolution = Info->HorizontalResolution;"),
                        (445,"ModeNumber")]:
            if sub not in gc[ln-1]: fails.append(f"GraphicsConsole.c:{ln} lacks {sub!r}: {gc[ln-1]!r}")
        setters = [
            ("Common/Mu/PcBdsPkg/Library/GraphicsConsoleHelperLib/GraphicsConsoleHelper.c",271),
            (BMC+"Library/BootManagerUiLib/BootManager.c",260),
            (BMC+"Library/BootMaintenanceManagerUiLib/BootMaintenance.c",295),
            (BMC+"Application/UiApp/FrontPage.c",854),
            (BMC+"Application/BootManagerMenuApp/BootManagerMenu.c",962),
        ]
        for rel, hl in setters:
            L = lines_of(rel)
            checks = [(hl-3,"Set PCD to Inform GraphicsConsole to change video resolution."),
                      (hl,"PcdSet32S (PcdVideoHorizontalResolution, NewHorizontalResolution)"),
                      (hl+2,"PcdSet32S (PcdVideoVerticalResolution, NewVerticalResolution)"),
                      (hl+4,"PcdSet32S (PcdConOutColumn, NewColumns)")]
            for ln, sub in checks:
                if sub not in L[ln-1]: fails.append(f"{rel}:{ln} lacks {sub!r}: {L[ln-1]!r}")

        # --- INF-only
        pbm = os.path.join(FEED, "Common/Mu/MsCorePkg/Library/PlatformBootManagerLib")
        for f in sorted(os.listdir(pbm)):
            if f.endswith(".c"):
                t = open(os.path.join(pbm, f), errors="replace").read()
                if H in t or V in t: fails.append(f"PlatformBootManagerLib/{f} unexpectedly uses PcdVideo*")
        fp = lines_of("Common/Mu_OEM_Sample/OemPkg/FrontPage/FrontPage.inf")
        if not (fp[106].strip().startswith("#gEfi") and fp[107].strip().startswith("#gEfi")):
            fails.append("OEM FrontPage.inf:107-108 not commented")

        # --- packaging / DSC lines (both trees)
        for root in (FEED, HAKIOS):
            dsc = open(os.path.join(root, "Platforms/Samsung/a71Pkg/a71.dsc"), errors="replace").read().splitlines()
            if "USE_CUSTOM_DISPLAY_DRIVER" not in dsc[25] or "= 1" not in dsc[25]: fails.append(f"{root} a71.dsc:26 {dsc[25]!r}")
            if "|4096" not in dsc[115] or H not in dsc[115]: fails.append(f"{root} a71.dsc:116 {dsc[115]!r}")
            if "|1080" not in dsc[116] or V not in dsc[116]: fails.append(f"{root} a71.dsc:117 {dsc[116]!r}")
        dxe = lines_of("Platforms/Samsung/a71Pkg/Include/DXE.inc")
        apr = lines_of("Platforms/Samsung/a71Pkg/Include/APRIORI.inc")
        if "GraphicsConsoleDxe.inf" not in dxe[23]: fails.append(f"DXE.inc:24 {dxe[23]!r}")
        if "GraphicsConsoleDxe.inf" not in apr[95]: fails.append(f"APRIORI.inc:96 {apr[95]!r}")
        inc = lines_of("Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc")
        for ln, sub in [(108,"|0"),(109,"|0"),(222,"GraphicsConsoleHelperLib"),(463,"GraphicsConsoleDxe.inf")]:
            if sub not in inc[ln-1]: fails.append(f"SiliciumPkg.dsc.inc:{ln} lacks {sub!r}")

        # --- binary census
        efi_p = os.path.join(FEED, "Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi")
        efi = open(efi_p, "rb").read()
        hak_efi = open(os.path.join(HAKIOS, "Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi"), "rb").read()
        if efi != hak_efi: fails.append("DisplayDxe.efi feed != hakios")
        if len(efi) != 323584: fails.append(f"efi size {len(efi)}")
        for tok in [H, V, "PcdVideo", "gEfiMdeModulePkgTokenSpaceGuid."+H,
                    "PcdFrameBufferWidth", "PcdFrameBufferHeight", "PcdFrameBufferColorDepth"]:
            a, u = efi.count(tok.encode()), efi.count(tok.encode("utf-16le"))
            if a or u: fails.append(f"efi token {tok!r} ascii={a} utf16={u} want 0/0")
        einf = open(os.path.join(FEED, "Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.inf"), errors="replace").read()
        if "[Pcds" in einf or "PcdVideo" in einf: fails.append("DisplayDxe.inf mentions Pcds/PcdVideo")
        dec = lines_of(BMC+"MdeModulePkg.dec")
        if "0xA1AFF049" not in dec[260]: fails.append(f"DEC GUID line261: {dec[260]!r}")
        if "0x40000009" not in dec[1985] or "0x4000000a" not in dec[1990]: fails.append("DEC token lines 1986/1991")

        # --- SimpleFb expectation (0 PcdVideo*)
        sfb_dir = os.path.join(FEED, "Silicon/Silicium/SiliciumPkg/Drivers/SimpleFbDxe")
        sfb_files = sorted(os.listdir(sfb_dir))
        if len(sfb_files) != 2: fails.append(f"SimpleFbDxe files={sfb_files}")
        sfb_total = sum(open(os.path.join(sfb_dir,f), errors="replace").read().count("PcdVideo") for f in sfb_files)
        if sfb_total != 0: fails.append(f"SimpleFb PcdVideo count={sfb_total}")
        sfb = lines_of("Silicon/Silicium/SiliciumPkg/Drivers/SimpleFbDxe/SimpleFb.c")
        for ln, n in [(107,"PcdFrameBufferWidth"),(108,"PcdFrameBufferHeight"),(109,"PcdFrameBufferColorDepth")]:
            if n not in sfb[ln-1] or "FixedPcdGet32" not in sfb[ln-1]: fails.append(f"SimpleFb.c:{ln} {sfb[ln-1]!r}")

        # --- hashes
        hash_expect = [
            (os.path.join(FEED,"Platforms/Samsung/a71Pkg/a71.dsc"), "ed82f9d778b5f1686f38a1ba926e68d7c3c4a7bc169d48863dc750f11f58cc53"),
            (os.path.join(HAKIOS,"Platforms/Samsung/a71Pkg/a71.dsc"), "ed82f9d778b5f1686f38a1ba926e68d7c3c4a7bc169d48863dc750f11f58cc53"),
            (os.path.join(FEED,BMC+"MdeModulePkg.dec"), "e9ec98a74017dc5a15e7a23191e3c5658370464a9948e7a6201a5911f9827b31"),
            (os.path.join(FEED,BMC+"Universal/Console/GraphicsConsoleDxe/GraphicsConsole.c"), "9cf8b1a4e3f53930221034bbeda75b0249ec45801fcc6e0c1046a2cb4721655f"),
            (efi_p, "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"),
        ]
        for p, want in hash_expect:
            if sha(p) != want: fails.append(f"sha mismatch {p}")

        # --- audit tokens (seed mode flips a scratch copy)
        audit_txt = open(AUDIT, errors="replace").read()
        if seed:
            os.makedirs(SCRATCH, exist_ok=True)
            flipped = audit_txt.replace("PCVID-CONSUMERS-NAMED", "PCVID-SEEDFLIP")
            seed_path = os.path.join(SCRATCH, "seed-audit.md")
            open(seed_path, "w").write(flipped)
            check_audit_text(open(seed_path, errors="replace").read(), fails)
            print("SEED: flipped verdict in scratch copy (FAIL expected)")
        else:
            check_audit_text(audit_txt, fails)
    finally:
        cleanup()
    if fails:
        print("FAIL pcvid1:")
        for f in fails: print(" -", f)
        print(f"scratch absent: {not os.path.exists(SCRATCH)}")
        return 1
    print("PASS pcvid1: feed 39 lines (H20/V20), hakios 2, Mu 27; C12 INF16 DSC4 DEC2 UNI4; GraphicsConsole PcdGet32 reader + 5 PcdSet32S setters; DisplayDxe.efi name tokens 0/0; hashes ok")
    print(f"scratch absent: {not os.path.exists(SCRATCH)}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
