#!/usr/bin/env python3
"""GCONSOLE1 harness (stdlib only): live re-read of GraphicsConsoleDxe PcdVideo* use.
Asserts GCONSOLE1-AUDIT.md actuals. --seed flips verdict in scratch copy -> FAIL rc1.
Scratch tmp/phase-gconsole1/ self-cleaned + verified absent every run.
"""
import hashlib, os, shutil, sys

PROJ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(PROJ, "GCONSOLE1-AUDIT.md")
FD17BIN1 = os.path.join(PROJ, "FD17BIN1-AUDIT.md")
FEED = "/home/signalss/a71/uefi"
GC = os.path.join(FEED, "Mu_Basecore/MdeModulePkg/Universal/Console/GraphicsConsoleDxe/GraphicsConsole.c")
DSC = os.path.join(FEED, "Platforms/Samsung/a71Pkg/a71.dsc")
DEC = os.path.join(FEED, "Mu_Basecore/MdeModulePkg/MdeModulePkg.dec")
HDR = os.path.join(FEED, "Mu_Basecore/MdePkg/Include/Protocol/GraphicsOutput.h")
SCRATCH = os.path.join(PROJ, "tmp", "phase-gconsole1")

TOKENS = ["FUNC=GraphicsConsoleControllerDriverStart", "FUNC_SIG=365-371", "FUNC_END=596",
 "PCD_H_LINE=417", "PCD_V_LINE=418", "LOCAL_H=375", "LOCAL_V=376", "ZERO_CHECK=426",
 "DSC_H=4096", "DSC_V=1080", "DEC_H=800", "DEC_V=600", "CHECK_FN=696-751", "CHECK_LOOP=713",
 "CHECK_EXACT=721-722", "CHECK_SETMODE=733", "CHECK_UNSUP=745-746", "START_SETMODE=495",
 "FALLBACK_W=800", "FALLBACK_H=600", "FD17_GC_PRESENT=Y",
 "GC_SHA=9cf8b1a4e3f53930221034bbeda75b0249ec45801fcc6e0c1046a2cb4721655f",
 "DSC_SHA=ed82f9d778b5f1686f38a1ba926e68d7c3c4a7bc169d48863dc750f11f58cc53",
 "DEC_SHA=e9ec98a74017dc5a15e7a23191e3c5658370464a9948e7a6201a5911f9827b31",
 "GCONSOLE-PCDUSE-NAMED"]

def lines(p):
    return open(p, errors="replace").read().splitlines()

def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()

def cleanup():
    if os.path.exists(SCRATCH):
        shutil.rmtree(SCRATCH)
    if os.path.exists(SCRATCH):
        raise AssertionError("scratch not absent after cleanup")

def main():
    seed = "--seed" in sys.argv
    fails = []
    L = lines(GC)
    def has(n, tok):
        if tok not in L[n-1]:
            fails.append(f"GC:{n} missing {tok!r} got {L[n-1]!r}")
    # §1 function + PCD gets (PCVID1 :417-418 MATCH)
    has(365, "EFI_STATUS"); has(367, "GraphicsConsoleControllerDriverStart (")
    has(375, "HorizontalResolution;"); has(376, "VerticalResolution;")
    has(379, "ModeNumber;"); has(390, "ModeNumber = 0;")
    has(417, "HorizontalResolution = PcdGet32 (PcdVideoHorizontalResolution);")
    has(418, "VerticalResolution   = PcdGet32 (PcdVideoVerticalResolution);")
    has(426, "(HorizontalResolution == 0x0) || (VerticalResolution == 0x0)")
    has(430, "MaxMode = Private->GraphicsOutput->Mode->MaxMode;")
    has(432, "for (ModeIndex = 0; (UINTN)ModeIndex < MaxMode; ModeIndex++)")
    has(433, "Private->GraphicsOutput->QueryMode (")
    has(440, "Info->HorizontalResolution > HorizontalResolution")
    has(441, "(Info->HorizontalResolution == HorizontalResolution) && (Info->VerticalResolution > VerticalResolution)")
    has(443, "HorizontalResolution = Info->HorizontalResolution;")
    has(444, "VerticalResolution   = Info->VerticalResolution;")
    has(445, "ModeNumber           = ModeIndex;")
    has(452, "(HorizontalResolution == 0x0) || (VerticalResolution == 0x0)")
    has(453, "Status = EFI_UNSUPPORTED;"); has(454, "goto Error;")
    has(458, "Use user-defined resolution")
    has(460, "Status = CheckModeSupported (")
    has(466, "if (EFI_ERROR (Status)) {")
    has(468, "try 800x600 which is required by UEFI/EFI spec")
    has(470, "HorizontalResolution = 800;"); has(471, "VerticalResolution   = 600;")
    has(472, "Status               = CheckModeSupported (")
    has(479, "if (EFI_ERROR (Status) && (Mode->MaxMode != 0)) {")
    has(483, "HorizontalResolution = Mode->Info->HorizontalResolution;")
    has(484, "VerticalResolution   = Mode->Info->VerticalResolution;")
    has(485, "ModeNumber           = Mode->Mode;")
    has(490, "if (EFI_ERROR (Status) || (ModeNumber != Private->GraphicsOutput->Mode->Mode)) {")
    has(495, "Status = Private->GraphicsOutput->SetMode (Private->GraphicsOutput, ModeNumber);")
    has(505, "GraphicsConsole video resolution %d x %d")
    has(510, "InitializeGraphicsConsoleTextMode (")
    has(595, "return Status;"); has(596, "}")
    # §2a CheckModeSupported
    has(696, "EFI_STATUS"); has(697, "CheckModeSupported (")
    has(711, "MaxMode = GraphicsOutput->Mode->MaxMode;")
    has(713, "for (ModeNumber = 0; ModeNumber < MaxMode; ModeNumber++) {")
    has(714, "GraphicsOutput->QueryMode (")
    has(721, "(Info->HorizontalResolution == HorizontalResolution) &&")
    has(722, "(Info->VerticalResolution == VerticalResolution)")
    has(724, "(GraphicsOutput->Mode->Info->HorizontalResolution == HorizontalResolution) &&")
    has(725, "(GraphicsOutput->Mode->Info->VerticalResolution == VerticalResolution)")
    has(728, "If video device has been set to this mode, we do not need to SetMode again")
    has(733, "Status = GraphicsOutput->SetMode (GraphicsOutput, ModeNumber);")
    has(745, "if (ModeNumber == GraphicsOutput->Mode->MaxMode) {")
    has(746, "Status = EFI_UNSUPPORTED;")
    has(749, "*CurrentModeNumber = ModeNumber;")
    has(751, "}")
    # DSC pin + DEC defaults + GOP fields
    D = lines(DSC)
    if "PcdVideoHorizontalResolution|4096" not in D[115]: fails.append(f"DSC:116 {D[115]!r}")
    if "PcdVideoVerticalResolution|1080" not in D[116]: fails.append(f"DSC:117 {D[116]!r}")
    E = lines(DEC)
    if "PcdVideoHorizontalResolution|800|UINT32|0x40000009" not in E[1985]: fails.append(f"DEC:1986 {E[1985]!r}")
    if "PcdVideoVerticalResolution|600|UINT32|0x4000000a" not in E[1990]: fails.append(f"DEC:1991 {E[1990]!r}")
    H = lines(HDR)
    if "HorizontalResolution;" not in H[66]: fails.append(f"HDR:67 {H[66]!r}")
    if "VerticalResolution;" not in H[70]: fails.append(f"HDR:71 {H[70]!r}")
    # §4 FD17 presence from FD17BIN1 row 4
    F = open(FD17BIN1, errors="replace").read()
    if "GraphicsConsoleDxe" not in F: fails.append("FD17BIN1: GraphicsConsoleDxe absent")
    grow = [ln for ln in F.splitlines() if "GraphicsConsoleDxe" in ln]
    if not any("FFS sizes equal except SetupBrowser" in ln for ln in grow):
        fails.append("FD17BIN1 GraphicsConsoleDxe row missing FFS-equal token")
    # §5 hashes
    for p, want in [(GC, "9cf8b1a4e3f53930221034bbeda75b0249ec45801fcc6e0c1046a2cb4721655f"),
                    (DSC, "ed82f9d778b5f1686f38a1ba926e68d7c3c4a7bc169d48863dc750f11f58cc53"),
                    (DEC, "e9ec98a74017dc5a15e7a23191e3c5658370464a9948e7a6201a5911f9827b31")]:
        if sha(p) != want: fails.append(f"sha mismatch {p}: {sha(p)}")
    # audit tokens (seed target)
    audit_path = AUDIT
    if seed:
        os.makedirs(SCRATCH, exist_ok=True)
        audit_path = os.path.join(SCRATCH, "GCONSOLE1-AUDIT.md")
        txt = open(AUDIT, errors="replace").read().replace("GCONSOLE-PCDUSE-NAMED", "GCONSOLE-SEEDFLIP")
        open(audit_path, "w").write(txt)
    txt = open(audit_path, errors="replace").read()
    for t in TOKENS:
        if t not in txt: fails.append(f"audit token missing: {t}")
    cleanup()
    if fails:
        print("FAIL " + "; ".join(fails[:20]))
        return 1
    print("PASS GCONSOLE1 harness (seed=%s)" % seed)
    return 0

if __name__ == "__main__":
    try:
        rc = main()
    finally:
        cleanup()
    sys.exit(rc)
