#!/usr/bin/env python3
"""DECDEF1 harness: live asserts DECDEF1-AUDIT.md actuals (stdlib only).
--seed flips DECDEF-VALUES-NAMED in scratch copy -> FAIL rc1 (expected).
Scratch tmp/phase-decdef1/ self-cleaned every run."""
import argparse, hashlib, pathlib, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-decdef1"
AUDIT = ROOT / "DECDEF1-AUDIT.md"
CHECKS = []

def check(name, cond, detail=""):
    CHECKS.append((name, bool(cond)))
    print(f"{'PASS' if cond else 'FAIL'} {name} {detail}".rstrip())

def sha(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
def lines(p): return pathlib.Path(p).read_text(errors="replace").splitlines()

SIL_DEC = pathlib.Path("/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/SiliciumPkg.dec")
MDE_DEC = pathlib.Path("/home/signalss/a71/uefi/Mu_Basecore/MdeModulePkg/MdeModulePkg.dec")
INC = pathlib.Path("/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc")
DSC = pathlib.Path("/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/a71.dsc")
DSC_HAK = pathlib.Path("/home/signalss/a71/hakios/arch/arm64/boot/dts/a71/uefi/Platforms/Samsung/a71Pkg/a71.dsc")

DEF_ONELINE = {
    "PcdFrameBufferWidth": ("gSiliciumPkgTokenSpaceGuid.PcdFrameBufferWidth|0|UINT32|0x0000A000", SIL_DEC, 39, "0", "UINT32", "0x0000A000"),
    "PcdFrameBufferHeight": ("gSiliciumPkgTokenSpaceGuid.PcdFrameBufferHeight|0|UINT32|0x0000A001", SIL_DEC, 40, "0", "UINT32", "0x0000A001"),
    "PcdFrameBufferColorDepth": ("gSiliciumPkgTokenSpaceGuid.PcdFrameBufferColorDepth|0|UINT8|0x0000A002", SIL_DEC, 41, "0", "UINT8", "0x0000A002"),
    "PcdVideoHorizontalResolution": ("gEfiMdeModulePkgTokenSpaceGuid.PcdVideoHorizontalResolution|800|UINT32|0x40000009", MDE_DEC, 1986, "800", "UINT32", "0x40000009"),
    "PcdVideoVerticalResolution": ("gEfiMdeModulePkgTokenSpaceGuid.PcdVideoVerticalResolution|600|UINT32|0x4000000a", MDE_DEC, 1991, "600", "UINT32", "0x4000000a"),
}

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true"); args = ap.parse_args()
    audit_text = AUDIT.read_text(errors="replace") if AUDIT.exists() else ""
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed = SCRATCH / "seed" / "DECDEF1-AUDIT.md"; seed.parent.mkdir(parents=True, exist_ok=True)
        seed.write_text(audit_text.replace("DECDEF-VALUES-NAMED", "DECDEF-SEEDFLIP"))
        audit_text = seed.read_text(errors="replace")
        print(f"SEED flipped DECDEF-VALUES-NAMED in {seed}")

    sl, ml = lines(SIL_DEC), lines(MDE_DEC)
    # 1. Exact DEC definition lines + parsed default/type/token + uniqueness
    for name, (exp, f, ln, dflt, typ, tok) in DEF_ONELINE.items():
        fl = sl if f == SIL_DEC else ml
        got = fl[ln - 1].strip()
        parts = got.split("|")
        check(f"DEC {name} :{ln} exact", got == exp and len(parts) == 4 and parts[1] == dflt and parts[2] == typ and parts[3] == tok, got)
        noncomment = [l for l in fl if name in l and not l.strip().startswith("#")]
        check(f"DEC {name} unique non-comment def", noncomment == [fl[ln - 1]], f"count={len(noncomment)}")
        check(f"DEC {name} no PcdFlexible token", "PcdFlexible" not in got and "Flexible" not in got)

    # 2. DSC spot-check 85-118 both copies + dsc.inc intermediate
    for tag, p in (("feed", DSC), ("hakios", DSC_HAK)):
        dl = lines(p)
        check(f"{tag} DSC 88-90,116-117 overrides", dl[87].strip() == "gSiliciumPkgTokenSpaceGuid.PcdFrameBufferWidth|1080"
              and dl[88].strip() == "gSiliciumPkgTokenSpaceGuid.PcdFrameBufferHeight|2400"
              and dl[89].strip() == "gSiliciumPkgTokenSpaceGuid.PcdFrameBufferColorDepth|32"
              and dl[115].strip() == "gEfiMdeModulePkgTokenSpaceGuid.PcdVideoHorizontalResolution|4096"
              and dl[116].strip() == "gEfiMdeModulePkgTokenSpaceGuid.PcdVideoVerticalResolution|1080", f"{dl[87]!r} {dl[115]!r}")
        check(f"{tag} DSC governing headers", dl[36] == "[PcdsFixedAtBuild]" and dl[96] == "[PcdsDynamicDefault]", f"l37={dl[36]!r} l97={dl[96]!r}")
    check("feed/hakios a71.dsc byte-identical", DSC.read_bytes() == DSC_HAK.read_bytes())
    il = lines(INC); itext = INC.read_text(errors="replace")
    check("dsc.inc:107-109 Video defaults 0", il[106] == "[PcdsDynamicDefault]"
          and il[107].strip() == "gEfiMdeModulePkgTokenSpaceGuid.PcdVideoHorizontalResolution|0"
          and il[108].strip() == "gEfiMdeModulePkgTokenSpaceGuid.PcdVideoVerticalResolution|0", str(il[106:109]))
    check("dsc.inc FrameBuffer trio absent", all(itext.count(n) == 0 for n in ("PcdFrameBufferWidth", "PcdFrameBufferHeight", "PcdFrameBufferColorDepth")),
          str({n: itext.count(n) for n in ("PcdFrameBufferWidth", "PcdFrameBufferHeight", "PcdFrameBufferColorDepth")}))

    # 3. Token-space + class sections
    check("SIL [Guids]:10 + GUID :11", sl[9] == "[Guids]"
          and sl[10].strip() == "gSiliciumPkgTokenSpaceGuid          = { 0x055720A6, 0xA739, 0x0047, { 0xBE, 0xC1, 0x67, 0xFC, 0x38, 0x34, 0x54, 0x53 } }", sl[10].strip())
    check("SIL [PcdsFixedAtBuild]:35", sl[34] == "[PcdsFixedAtBuild]" and "FixedAtBuild" in sl[34])
    check("MDE [Guids]:253 + GUID :261 shared", ml[252] == "[Guids]"
          and ml[260].strip() == "gEfiMdeModulePkgTokenSpaceGuid       = { 0xA1AFF049, 0xFDEB, 0x442a, { 0xB3, 0x20, 0x13, 0xAB, 0x4C, 0xB7, 0x2B, 0xBC }}"
          and "MdeModule package token space guid" in ml[258], ml[260].strip())
    check("MDE class section :1972 Patchable/Dynamic/DynamicEx", ml[1971] == "[PcdsPatchableInModule, PcdsDynamic, PcdsDynamicEx]"
          and "FixedAtBuild" not in ml[1971] and "Flexible" not in ml[1971], ml[1971])
    check("MDE Video lines have no FixedAtBuild/Flexible", "FixedAtBuild" not in ml[1985] + ml[1990] and "Flexible" not in ml[1985] + ml[1990])

    # 4. Hash spot
    check("SIL_DEC sha+size", SIL_DEC.stat().st_size == 4488 and sha(SIL_DEC) == "e1d346b8cd55a305e3b4ef3cb3f63471489c674b4343185d615474d5890a99a4", sha(SIL_DEC))
    check("MDE_DEC sha+size", MDE_DEC.stat().st_size == 156367 and sha(MDE_DEC) == "e9ec98a74017dc5a15e7a23191e3c5658370464a9948e7a6201a5911f9827b31", sha(MDE_DEC))
    check("DSC sha+size both", DSC.stat().st_size == 5712 and sha(DSC) == "ed82f9d778b5f1686f38a1ba926e68d7c3c4a7bc169d48863dc750f11f58cc53" == sha(DSC_HAK), sha(DSC))
    check("INC sha+size", INC.stat().st_size == 20259 and sha(INC) == "8938eec290b9e4c9e478c75f9ca948156b067a5e11e3b5bfb6dfeb2f2ee48132", sha(INC))

    # 5. Audit tokens
    for tok in ["DECDEF-VALUES-NAMED", "FBW_DEC=0", "FBH_DEC=0", "FBD_DEC=0", "VIDEOH_DEC=800", "VIDEOV_DEC=600",
                "FBW_DSC=1080", "FBH_DSC=2400", "FBD_DSC=32", "VIDEOH_DSC=4096", "VIDEOV_DSC=1080", "VIDEOH_INC=0", "VIDEOV_INC=0",
                "SIL_DEC_SHA=e1d346b8cd55a305e3b4ef3cb3f63471489c674b4343185d615474d5890a99a4",
                "MDE_DEC_SHA=e9ec98a74017dc5a15e7a23191e3c5658370464a9948e7a6201a5911f9827b31",
                "DSC_SHA=ed82f9d778b5f1686f38a1ba926e68d7c3c4a7bc169d48863dc750f11f58cc53",
                "INC_SHA=8938eec290b9e4c9e478c75f9ca948156b067a5e11e3b5bfb6dfeb2f2ee48132",
                r"PcdFrameBufferWidth\|0\|UINT32\|0x0000A000", r"PcdFrameBufferColorDepth\|0\|UINT8\|0x0000A002",
                r"PcdVideoHorizontalResolution\|800\|UINT32\|0x40000009", r"PcdVideoVerticalResolution\|600\|UINT32\|0x4000000a",
                "gEfiMdeModulePkgTokenSpaceGuid", "[PcdsPatchableInModule, PcdsDynamic, PcdsDynamicEx]", "[PcdsFixedAtBuild]"]:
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
