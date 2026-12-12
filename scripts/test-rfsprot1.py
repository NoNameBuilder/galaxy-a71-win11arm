#!/usr/bin/env python3
"""RFSPROT1 harness (stdlib only, read-only on LIVE source trees).

Live re-reads RfsProtection.c ProtectRfsSharedArea (span 37-106),
PlatformBootManager.c caller vicinity, scm_sip_interface.h syscall
constants, scoped caller/KEP greps (QcomPkg + PBM dir), and pinned
KernelErrataPatcherLib.c KEP handler lines. --seed flips the 'H' of
HYP_MEM_PROTECT_ASSIGN in a tmp copy (tmp/phase-rfsprot1/seed-rfs.c,
removed by harness) -> pinned sha FAIL rc1, production untouched.
Exit 0/1/2.
"""
import argparse, hashlib, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-rfsprot1"
AUDIT = ROOT / "RFSPROT1-AUDIT.md"
LIVE = Path("/home/signalss/a71/uefi")
RFS_REL = "Silicon/Qualcomm/QcomPkg/Library/RfsProtectionLib/RfsProtection.c"
PBM_REL = "Silicon/Qualcomm/QcomPkg/Library/PlatformBootManagerLib/PlatformBootManager.c"
RFSLIB_REL = "Silicon/Qualcomm/QcomPkg/Include/Library/RfsProtectionLib.h"
SCM_REL = "Silicon/Qualcomm/QcomPkg/Include/Protocol/scm_sip_interface.h"
KEP_REL = "Silicon/Silicium/SiliciumPkg/Library/KernelErrataPatcherLib/KernelErrataPatcherLib.c"
KEPMA_REL = "Silicon/Silicium/SiliciumPkg/Library/KernelErrataPatcherLib/MemoryAttribute.c"
PINS = {
    RFS_REL: ("6ee7e63a049a983f3d5390b3f489e6ee419cb574f4d8d5d6c933dc47b016a0fc", 4684, 155),
    PBM_REL: ("d3a035e55c890bd19c5d89b0db12e1159d5fcd5dfcfa627f7e981374c6a9303e", 2731, 126),
    RFSLIB_REL: ("badf9ece8bf9e0522efd7dffb2b15708fa244f7e3370c78f9a6f7505de0df503", 136, 7),
    SCM_REL: ("b44e28ccce1d757a8fb33243ce18205bd6154866bd644befa905044570de7506", 190764, 5806),
    KEP_REL: ("d493a1a32877220dd5d8832b7579e5ee4b330988b2826acd6c33b284c68ad841", 5243, 199),
    KEPMA_REL: ("cef98e82440d6384ff18ab5e223c8308cee064f46c7f3994b626b1e8b98c82a2", 1445, 55),
}
fails = []
blocked = False


def sha(b):
    return hashlib.sha256(b).hexdigest()


def check(label, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {label}" + (f"  {detail}" if detail else ""))
    if not ok:
        fails.append(label)
    return ok


def block(label, detail=""):
    global blocked
    blocked = True
    print(f"BLOCKED  {label}  {detail}")


def lines_of(p):
    return p.read_text(errors="replace").splitlines() if p.exists() else []


def line_is(ls, n, token):
    return 1 <= n <= len(ls) and token in ls[n - 1]


def grep(root, token, exts=(".c", ".h", ".inf", ".dec", ".dsc")):
    hits, nfiles = [], 0
    if not root.exists():
        return hits, nfiles
    for p in sorted(root.rglob("*")):
        if not p.is_file() or p.suffix.lower() not in exts:
            continue
        nfiles += 1
        for i, l in enumerate(p.read_text(errors="ignore").splitlines(), 1):
            if token in l:
                hits.append(f"{p.relative_to(LIVE)}:{i}")
    return hits, nfiles


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true")
    args = ap.parse_args()
    paths = {rel: LIVE / rel for rel in PINS}
    for rel, p in paths.items():
        if not p.exists():
            block(f"missing {rel}")
    if blocked:
        print("RESULT BLOCKED")
        return 2
    # hash spot: read-only trees pinned
    for rel, (exp_sha, exp_len, exp_lines) in PINS.items():
        b = paths[rel].read_bytes()
        check(f"pin {rel} sha+len+lines", sha(b) == exp_sha and len(b) == exp_len
              and len(b.decode(errors="replace").splitlines()) == exp_lines,
              f"{sha(b)[:12]} len={len(b)}")
    # Task 1: ProtectRfsSharedArea span 37-106
    rls = lines_of(paths[RFS_REL])
    check("RfsProtection.c span 37-106 EFI_STATUS/name/close",
          line_is(rls, 37, "EFI_STATUS") and line_is(rls, 38, "ProtectRfsSharedArea ()")
          and rls[105].strip() == "}" and rls[107].strip() == "EFI_STATUS", "37..106")
    check("RfsProtection.c:47-49 DestinationVmList NULL -> EFI_NOT_READY (no DEBUG)",
          line_is(rls, 47, "if (DestinationVmList == NULL)") and line_is(rls, 48, "return EFI_NOT_READY;"))
    check("RfsProtection.c:52 Assign=(hyp_memprot_assign_t*)ParameterArray :55 SourceVm=AC_VM_HLOS",
          line_is(rls, 52, "(hyp_memprot_assign_t *)ParameterArray") and line_is(rls, 55, "UINT32 SourceVm = AC_VM_HLOS;"))
    check("RfsProtection.c:58-62 alloc Data, fail DEBUG+OUT_OF_RESOURCES+goto exit",
          line_is(rls, 58, "Data = AllocateZeroPool") and line_is(rls, 60, "Failed to Allocate Memory for the Assign Data!")
          and line_is(rls, 61, "Status = EFI_OUT_OF_RESOURCES;") and line_is(rls, 62, "goto exit;"))
    check("RfsProtection.c:66-67 region base/size MpssEfsRegion.Address/Length",
          line_is(rls, 66, "IpaInfo.IPAaddr = MpssEfsRegion.Address;")
          and line_is(rls, 67, "IpaInfo.IPAsize = MpssEfsRegion.Length;"))
    check("RfsProtection.c:70-88 Assign IPA/source/dest lists + CopyMem x3",
          line_is(rls, 70, "Assign->IPAinfolist") and line_is(rls, 74, "CopyMem")
          and line_is(rls, 77, "Assign->sourceVMlist") and line_is(rls, 84, "Assign->destVMlist")
          and line_is(rls, 85, "Assign->destVMlistsize = DestinationVmListSize;")
          and line_is(rls, 88, "CopyMem ((VOID *)Assign->destVMlist, DestinationVmList, DestinationVmListSize);"))
    check("RfsProtection.c:91 syscall exact (ScmSipSysCall HYP_MEM_PROTECT_ASSIGN param-id ParameterArray Results)",
          line_is(rls, 91, "mScmProtocol->ScmSipSysCall (mScmProtocol, HYP_MEM_PROTECT_ASSIGN, HYP_MEM_PROTECT_ASSIGN_PARAM_ID, ParameterArray, Results)"))
    check("RfsProtection.c:92-93 failure guard+DEBUG Modify-RFS exact",
          line_is(rls, 92, "if (EFI_ERROR (Status))")
          and line_is(rls, 93, '"%a: Failed to Modify RFS Protection! Status = %r\\n", __FUNCTION__, Status'))
    check("RfsProtection.c:96-105 success/fallthrough exit: FreePool DestinationVmList/Data return Status (no success DEBUG)",
          line_is(rls, 96, "exit:") and line_is(rls, 98, "FreePool (DestinationVmList);")
          and line_is(rls, 101, "if (Data != NULL)") and line_is(rls, 105, "return Status;"))
    check("RfsProtection.c:124-126 Prepare context LocateMemoryRegionByName MPSS EFS/MPSS_EFS",
          line_is(rls, 125, 'LocateMemoryRegionByName ("MPSS EFS", &MpssEfsRegion);')
          and line_is(rls, 126, 'LocateMemoryRegionByName ("MPSS_EFS", &MpssEfsRegion);'))
    # syscall constants in scm_sip_interface.h
    sls = lines_of(paths[SCM_REL])
    check("scm_sip_interface.h:2796-2799 smc_id 0x02000C16 param_id 0x00001117",
          line_is(sls, 2796, "0x02000C16") and line_is(sls, 2799, "0x00001117"))
    check("scm_sip_interface.h:2810-2811 HYP_MEM_PROTECT_ASSIGN TZ_SYSCALL_CREATE_SMC_ID(TZ_OWNER_SIP,TZ_SVC_MEMORY_PROTECTION,0x16)",
          line_is(sls, 2810, "#define HYP_MEM_PROTECT_ASSIGN")
          and line_is(sls, 2811, "TZ_SYSCALL_CREATE_SMC_ID (TZ_OWNER_SIP, TZ_SVC_MEMORY_PROTECTION, 0x16)"))
    check("scm_sip_interface.h:2813 HYP_MEM_PROTECT_ASSIGN_PARAM_ID",
          line_is(sls, 2813, "#define HYP_MEM_PROTECT_ASSIGN_PARAM_ID"))
    # Task 2: caller vicinity + guard
    pls = lines_of(paths[PBM_REL])
    check("PBM:117-126 DeviceBootManagerBdsEntry unconditional ProtectRfsSharedArea(); RegisterEBSCallback()",
          line_is(pls, 117, "VOID") and line_is(pls, 119, "DeviceBootManagerBdsEntry ()")
          and line_is(pls, 121, "// Protect Shared RFS Area") and line_is(pls, 122, "ProtectRfsSharedArea ();")
          and line_is(pls, 125, "RegisterEBSCallback ();") and pls[125].strip() == "}")
    check("PBM: no if-guard on lines 120-122, ProtectRfsSharedArea count==1 in PBM.c",
          all("if" not in pls[n - 1] for n in (120, 121, 122))
          and sum(l.count("ProtectRfsSharedArea") for l in pls) == 1)
    check("RfsProtectionLib.h:5 decl ProtectRfsSharedArea ();",
          line_is(lines_of(paths[RFSLIB_REL]), 5, "ProtectRfsSharedArea ();"))
    # scoped caller grep: QcomPkg 80 files (c/h/inf/dec/dsc)
    qcom = LIVE / "Silicon/Qualcomm/QcomPkg"
    hits, nfiles = grep(qcom, "ProtectRfsSharedArea")
    exp_hits = [
        "Silicon/Qualcomm/QcomPkg/Include/Library/RfsProtectionLib.h:5",
        "Silicon/Qualcomm/QcomPkg/Library/PlatformBootManagerLib/PlatformBootManager.c:122",
        "Silicon/Qualcomm/QcomPkg/Library/RfsProtectionLib/RfsProtection.c:38",
    ]
    check(f"scoped QcomPkg ProtectRfsSharedArea hits==3 (decl/def/sole-call) files={nfiles}",
          hits == exp_hits, f"hits={hits}")
    # Task 3: KEP scoped vicinity BINARY-ONLY, wider source-present pinned file
    pbm_dir = qcom / "Library/PlatformBootManagerLib"
    for tok in ("KEP", "Unprotect", "Reprotect", "Winload"):
        h, n = grep(pbm_dir, tok)
        check(f"PBM-dir scoped {tok} x0 (files={n})", h == [], f"hits={h}")
    h, n = grep(qcom, "[KEP]")
    check(f"QcomPkg scoped [KEP] x0 (files={n}) BINARY-ONLY in vicinity", h == [], f"hits={h}")
    h, n = grep(qcom, "KEP")
    check(f"QcomPkg scoped KEP x0 (files={n})", h == [], f"hits={h}")
    kls = lines_of(paths[KEP_REL])
    check("KEP source KernelErrataPatcherLib.c:62 KepAllocatePagesHook :112 KepExitBootServicesHook",
          line_is(kls, 62, "KepAllocatePagesHook (") and line_is(kls, 112, "KepExitBootServicesHook ("))
    check("KEP :89 range DEBUG :91-94 Unprotect/SetWinloadProtection(FALSE)+DEBUG",
          line_is(kls, 89, '"[KEP] Winload .text Memory Range') and line_is(kls, 92, "SetWinloadProtection (FALSE)")
          and line_is(kls, 94, '"[KEP] Failed to Unprotect Winload .text Section! Status = %r\\n", Status'))
    check("KEP :101-104 Reprotect/SetWinloadProtection(TRUE)+DEBUG :99 ApplyPlatformErrataPatches",
          line_is(kls, 99, "ApplyPlatformErrataPatches (mWinloadBase, mWinloadEnd);")
          and line_is(kls, 102, "SetWinloadProtection (TRUE)")
          and line_is(kls, 104, '"[KEP] Failed to Reprotect Winload .text Section! Status = %r\\n", Status'))
    check("KEP :138-151 second handler Unprotect/PatchWinloadTransferToKernel/Reprotect",
          line_is(kls, 139, "SetWinloadProtection (FALSE)") and line_is(kls, 141, "Failed to Unprotect Winload")
          and line_is(kls, 146, "PatchWinloadTransferToKernel (ShellCode, ShellCodeSize);")
          and line_is(kls, 149, "SetWinloadProtection (TRUE)") and line_is(kls, 151, "Failed to Reprotect Winload"))
    check("KEP file counts [KEP]x5 UnprotectWinloadx4 ReprotectWinloadx4 FALSE x2 TRUE x2",
          sum(l.count("[KEP]") for l in kls) == 5
          and sum(l.count("Unprotect Winload") for l in kls) == 4
          and sum(l.count("Reprotect Winload") for l in kls) == 4
          and sum(l.count("SetWinloadProtection (FALSE)") for l in kls) == 2
          and sum(l.count("SetWinloadProtection (TRUE)") for l in kls) == 2)
    mls = lines_of(paths[KEPMA_REL])
    check("MemoryAttribute.c:28 SetWinloadProtection(Enable) :44-45 Set/ClearMemoryAttributes EFI_MEMORY_RO",
          line_is(mls, 28, "SetWinloadProtection (IN BOOLEAN Enable)")
          and line_is(mls, 44, "SetMemoryAttributes") and line_is(mls, 45, "ClearMemoryAttributes"))
    if AUDIT.exists():
        txt = AUDIT.read_text(errors="replace")
        check("audit tokens present", all(t in txt for t in
              ("RFSPROT-CALLCHAIN-NAMED", "HYP_MEM_PROTECT_ASSIGN", "0x02000C16",
               "MpssEfsRegion.Address", "DeviceBootManagerBdsEntry", "[KEP]",
               "KernelErrataPatcherLib.c", "SetWinloadProtection")))
    else:
        print("SKIP  audit tokens (RFSPROT1-AUDIT.md not written yet)")
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "seed-rfs.c"
        tampered = bytearray(paths[RFS_REL].read_bytes())
        j = bytes(tampered).find(b", HYP_MEM_PROTECT_ASSIGN,")
        check("seed precondition: ', HYP_MEM_PROTECT_ASSIGN,' present in tmp copy source", j > 0, hex(j))
        tampered[j + 2] ^= 0xFF  # 'H' of HYP_MEM_PROTECT_ASSIGN (exact arg, not PARAM_ID)
        seed_path.write_bytes(bytes(tampered))
        raw = seed_path.read_bytes()
        check("RfsProtection.c sha pinned (seed copy)", sha(raw) == PINS[RFS_REL][0], sha(raw)[:12])
        check("seed copy ', HYP_MEM_PROTECT_ASSIGN,' count 0 (tampered)", raw.count(b", HYP_MEM_PROTECT_ASSIGN,") == 0,
              str(raw.count(b", HYP_MEM_PROTECT_ASSIGN,")))
        seed_path.unlink(missing_ok=True)
        try:
            SCRATCH.rmdir()
        except OSError:
            pass
        prod = paths[RFS_REL].read_bytes()
        check("production RfsProtection.c untouched by seed", sha(prod) == PINS[RFS_REL][0])
    if blocked:
        print("RESULT BLOCKED")
        return 2
    if fails:
        print(f"RESULT FAIL ({len(fails)}): {fails}")
        return 1
    print("RESULT PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
