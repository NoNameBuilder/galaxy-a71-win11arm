#!/usr/bin/env python3
"""DSCINC1 harness: live asserts DSCINC1-AUDIT.md actuals (stdlib only).
--seed flips DSCINC-PRECEDENCE-NAMED in scratch copy -> FAIL rc1 (expected).
Scratch tmp/phase-dscinc1/ self-cleaned every run."""
import argparse, hashlib, pathlib, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-dscinc1"
AUDIT = ROOT / "DSCINC1-AUDIT.md"
CHECKS = []

def check(name, cond, detail=""):
    CHECKS.append((name, bool(cond)))
    print(f"{'PASS' if cond else 'FAIL'} {name} {detail}".rstrip())

def sha(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
def lines(p): return pathlib.Path(p).read_text(errors="replace").splitlines()
def incs(ls): return [(i+1, l.strip()) for i, l in enumerate(ls) if l.strip().startswith("!include")]
def conds(ls): return [(i+1, l.strip()) for i, l in enumerate(ls) if l.strip().startswith(("!if", "!elseif", "!else", "!endif"))]

INC = pathlib.Path("/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc")
MOOREA = pathlib.Path("/home/signalss/a71/uefi/Silicon/Qualcomm/MooreaPkg/MooreaPkg.dsc.inc")
QCOM = pathlib.Path("/home/signalss/a71/uefi/Silicon/Qualcomm/QcomPkg/QcomPkg.dsc.inc")
DSC = pathlib.Path("/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/a71.dsc")
DSC_HAK = pathlib.Path("/home/signalss/a71/hakios/arch/arm64/boot/dts/a71/uefi/Platforms/Samsung/a71Pkg/a71.dsc")
HAK_UEFI = pathlib.Path("/home/signalss/a71/hakios/arch/arm64/boot/dts/a71/uefi")
MDE_DEC = pathlib.Path("/home/signalss/a71/uefi/Mu_Basecore/MdeModulePkg/MdeModulePkg.dec")
SB_KEYS = pathlib.Path("/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/SecureBoot-Keys.inc")
MDELIBS = pathlib.Path("/home/signalss/a71/uefi/Mu_Basecore/MdePkg/MdeLibs.dsc.inc")

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true"); args = ap.parse_args()
    audit_text = AUDIT.read_text(errors="replace") if AUDIT.exists() else ""
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed = SCRATCH / "seed" / "DSCINC1-AUDIT.md"; seed.parent.mkdir(parents=True, exist_ok=True)
        seed.write_text(audit_text.replace("DSCINC-PRECEDENCE-NAMED", "DSCINC-SEEDFLIP"))
        audit_text = seed.read_text(errors="replace")
        print(f"SEED flipped DSCINC-PRECEDENCE-NAMED in {seed}")

    il, ml, ql, dl, dh = lines(INC), lines(MOOREA), lines(QCOM), lines(DSC), lines(DSC_HAK)
    # 1. SiliciumPkg.dsc.inc 95-125 key lines + no conditional enclosing 107-109
    check("inc :95-97 header+Graphics", il[94] == "  # Graphics" and il[96].strip().startswith("gSiliciumPkgTokenSpaceGuid.PcdFrameBufferDelay|10000"), repr(il[94:97]))
    check("inc :104-105 [PcdsDynamicExDefault]", il[103] == "[PcdsDynamicExDefault]"
          and il[104].strip() == "gMsGraphicsPkgTokenSpaceGuid.PcdPostBackgroundColoringSkipCount|0", repr(il[103:105]))
    check("inc :107-109 Video 0/0", il[106] == "[PcdsDynamicDefault]"
          and il[107].strip() == "gEfiMdeModulePkgTokenSpaceGuid.PcdVideoHorizontalResolution|0"
          and il[108].strip() == "gEfiMdeModulePkgTokenSpaceGuid.PcdVideoVerticalResolution|0", repr(il[106:109]))
    check("inc :111 [PcdsFeatureFlag] + :123-124 nested inc", il[110] == "[PcdsFeatureFlag]"
          and il[122] == "!include SiliciumPkg/SecureBoot-Keys.inc" and il[123] == "!include MdePkg/MdeLibs.dsc.inc", repr(il[122:124]))
    check("inc no conditional in :104-110", not [l for l in il[103:110] if l.strip().startswith("!")], str(il[103:110]))
    check("inc Video count 1 each", il.count(il[107]) == 1 and sum("PcdVideoHorizontalResolution" in l for l in il) == 1
          and sum("PcdVideoVerticalResolution" in l for l in il) == 1)
    check("inc platform timeout :89 =3 (pattern corroboration)", il[88].strip() == "gEfiMdePkgTokenSpaceGuid.PcdPlatformBootTimeOut|3", il[88].strip())

    # 2. Include chain + order vs block 85-118, both a71.dsc copies
    for tag, x in (("feed", dl), ("hakios", dh)):
        check(f"{tag} a71.dsc sole include :35", incs(x) == [(35, "!include MooreaPkg/MooreaPkg.dsc.inc")], str(incs(x)))
        check(f"{tag} a71.dsc zero conditionals", conds(x) == [], str(conds(x)[:3]))
        check(f"{tag} a71.dsc :37/:97 headers + :116-117 pin", x[36] == "[PcdsFixedAtBuild]" and x[96] == "[PcdsDynamicDefault]"
              and x[115].strip() == "gEfiMdeModulePkgTokenSpaceGuid.PcdVideoHorizontalResolution|4096"
              and x[116].strip() == "gEfiMdeModulePkgTokenSpaceGuid.PcdVideoVerticalResolution|1080", f"{x[115]!r} {x[116]!r}")
        check(f"{tag} order 35<85<116", 35 < 85 < 116 and x[34].strip().startswith("!include") and "PcdVideoHorizontalResolution|4096" in x[115])
        check(f"{tag} a71.dsc :52 timeout override + :100 inc-default comment",
              x[51].strip() == "gEfiMdePkgTokenSpaceGuid.PcdPlatformBootTimeOut|0" and "SiliciumPkg.dsc.inc default" in x[99], x[99].strip())
    check("feed/hakios a71.dsc byte-identical", DSC.read_bytes() == DSC_HAK.read_bytes())
    check("moorea sole include :25 + cond only :63 SOC", incs(ml) == [(25, "!include QcomPkg/QcomPkg.dsc.inc")]
          and conds(ml) and conds(ml)[0] == (63, "!if $(SOC_TYPE) == 0"), str(incs(ml)) + str(conds(ml)[:1]))
    check("qcom sole include :10 + zero conditionals", incs(ql) == [(10, "!include SiliciumPkg/SiliciumPkg.dsc.inc")] and conds(ql) == [], str(incs(ql)))
    for name, p in (("moorea", MOOREA), ("qcom", QCOM), ("SecureBoot-Keys", SB_KEYS), ("MdeLibs", MDELIBS)):
        t = p.read_text(errors="replace")
        check(f"{name} Video count 0", t.count("PcdVideoHorizontalResolution") == 0 and t.count("PcdVideoVerticalResolution") == 0, str(p))
    check("hakios chain files absent", not (HAK_UEFI / "Silicon/Qualcomm/MooreaPkg/MooreaPkg.dsc.inc").exists()
          and not (HAK_UEFI / "Silicon/Qualcomm/QcomPkg/QcomPkg.dsc.inc").exists()
          and not (HAK_UEFI / "Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc").exists())

    # 3. DEC layer
    mdl = lines(MDE_DEC)
    check("DEC Video :1986=800/:1991=600", mdl[1985].strip() == "gEfiMdeModulePkgTokenSpaceGuid.PcdVideoHorizontalResolution|800|UINT32|0x40000009"
          and mdl[1990].strip() == "gEfiMdeModulePkgTokenSpaceGuid.PcdVideoVerticalResolution|600|UINT32|0x4000000a"
          and mdl[1971] == "[PcdsPatchableInModule, PcdsDynamic, PcdsDynamicEx]", mdl[1985].strip())

    # 4. Hash spot
    check("INC sha+size", INC.stat().st_size == 20259 and sha(INC) == "8938eec290b9e4c9e478c75f9ca948156b067a5e11e3b5bfb6dfeb2f2ee48132", sha(INC))
    check("MOOREA sha+size", MOOREA.stat().st_size == 2144 and sha(MOOREA) == "6c068ce30cc3d3afabd5c2ff65804b1c4a439512ff0128f954d975b009a371cc", sha(MOOREA))
    check("QCOM sha+size", QCOM.stat().st_size == 1705 and sha(QCOM) == "57986ebaec6204ffe1c9d226591c5395acbfb7caad849116f0ca703e393972da", sha(QCOM))
    check("DSC sha+size both", DSC.stat().st_size == 5712 and sha(DSC) == "ed82f9d778b5f1686f38a1ba926e68d7c3c4a7bc169d48863dc750f11f58cc53" == sha(DSC_HAK), sha(DSC))
    check("MDE_DEC sha+size", MDE_DEC.stat().st_size == 156367 and sha(MDE_DEC) == "e9ec98a74017dc5a15e7a23191e3c5658370464a9948e7a6201a5911f9827b31", sha(MDE_DEC))

    # 5. Audit tokens
    for tok in ["DSCINC-PRECEDENCE-NAMED", "VIDEOH_DEC=800", "VIDEOV_DEC=600", "VIDEOH_INC=0", "VIDEOV_INC=0",
                "VIDEOH_DSC=4096", "VIDEOV_DSC=1080", "FINAL_VIDEOH=4096", "FINAL_VIDEOV=1080",
                "A71_INC_LINE=35", "MOOREA_INC_LINE=25", "QCOM_INC_LINE=10", "SIL_VIDEOH_LINE=108", "SIL_VIDEOV_LINE=109",
                "DSC_VIDEOH_LINE=116", "DSC_VIDEOV_LINE=117",
                "INC_SHA=8938eec290b9e4c9e478c75f9ca948156b067a5e11e3b5bfb6dfeb2f2ee48132",
                "MOOREA_SHA=6c068ce30cc3d3afabd5c2ff65804b1c4a439512ff0128f954d975b009a371cc",
                "QCOM_SHA=57986ebaec6204ffe1c9d226591c5395acbfb7caad849116f0ca703e393972da",
                "DSC_SHA=ed82f9d778b5f1686f38a1ba926e68d7c3c4a7bc169d48863dc750f11f58cc53",
                "MDE_DEC_SHA=e9ec98a74017dc5a15e7a23191e3c5658370464a9948e7a6201a5911f9827b31",
                "!include MooreaPkg/MooreaPkg.dsc.inc", "!include QcomPkg/QcomPkg.dsc.inc",
                "!include SiliciumPkg/SiliciumPkg.dsc.inc",
                "gEfiMdeModulePkgTokenSpaceGuid.PcdVideoHorizontalResolution|0",
                "gEfiMdeModulePkgTokenSpaceGuid.PcdVideoHorizontalResolution|4096",
                "[PcdsDynamicDefault]", "Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc"]:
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
