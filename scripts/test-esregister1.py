#!/usr/bin/env python3
"""ESREGISTER1 harness: stdlib live re-grep of SCM ExitBootServices handler
declaration, consumer call, and event registration. Read-only trees.
--seed flips the handler token in a tmp copy -> FAIL rc1 (seed removed)."""
import hashlib, os, sys
ROOT = "/home/signalss/galaxy-a71-win11arm"
UEFI = "/home/signalss/a71/uefi"
PBM_REL = "Silicon/Qualcomm/QcomPkg/Library/PlatformBootManagerLib/PlatformBootManager.c"
EFISCM_REL = "Silicon/Qualcomm/QcomPkg/Include/Protocol/EFIScm.h"
LIBINF_REL = "Silicon/Qualcomm/QcomPkg/Library/PlatformBootManagerLib/PlatformBootManagerLib.inf"
SCMDXINF_REL = "Binaries/a71/QcomPkg/Drivers/TzDxe/ScmDxeLA.inf"
SCMDXEFI_REL = "Binaries/a71/QcomPkg/Drivers/TzDxe/ScmDxe.efi"
AUDIT = os.path.join(ROOT, "ESREGISTER1-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp/phase-esregister1")
SEED = os.path.join(SCRATCH, "seed-PlatformBootManager.c")
EXTS = {".c", ".h", ".inf", ".dec", ".dsc", ".fdf", ".inc"}
TOK = "ScmExitBootServicesHandler"
fails = []

def chk(cond, msg):
    print(("ok  " if cond else "FAIL") + " " + msg)
    if not cond:
        fails.append(msg)

def lines_of(path):
    return open(path, encoding="utf-8", errors="ignore").read().splitlines()

def exact(lines, n, exp, tag):
    got = lines[n - 1].strip() if 1 <= n <= len(lines) else "<missing>"
    chk(got == exp, f"{tag}:{n} exact-strip == {exp!r} (got {got!r})")

def hits(lines, tok):
    return [i + 1 for i, l in enumerate(lines) if tok in l]

def occ(lines, tok):
    return sum(l.count(tok) for l in lines)

def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()

def run(pbm_path, seed):
    for rel in (PBM_REL, EFISCM_REL, LIBINF_REL, SCMDXINF_REL, SCMDXEFI_REL):
        chk(os.path.isfile(os.path.join(UEFI, rel)), f"exists {rel}")
    if fails:
        return
    pbm, efi, libinf, dxinf = (lines_of(os.path.join(UEFI, r)) for r in (PBM_REL, EFISCM_REL, LIBINF_REL, SCMDXINF_REL))
    chk(sha(os.path.join(UEFI, EFISCM_REL)) == "aff2ad4a55e9837b7a9b487f586ecd210c1b4980abf029c7dbc908e58f853f40", "EFIScm.h sha256 pin")
    chk(sha(os.path.join(UEFI, LIBINF_REL)) == "b51a0df5f4dabccb47c8ff94bcdb9f340a6d6a1c68f17a9f2dfacf53d499388d", "PlatformBootManagerLib.inf sha256 pin")
    chk(sha(os.path.join(UEFI, SCMDXINF_REL)) == "0309d5161d96214e736cd2988bc86c53034f9f541402f297eeba3e4825b9e5a1", "ScmDxeLA.inf sha256 pin")
    chk(sha(os.path.join(UEFI, SCMDXEFI_REL)) == "0888b0f9b3876e4e78baaf92adb9dcca7dd7a369583ef58511af85ab1498d84f", "ScmDxe.efi sha256 pin (SCMDXE1 PE)")
    if not seed:
        chk(sha(pbm_path) == "d3a035e55c890bd19c5d89b0db12e1159d5fcd5dfcfa627f7e981374c6a9303e", "PlatformBootManager.c sha256 pin")
        chk(len(open(pbm_path, "rb").read()) == 2731, "PlatformBootManager.c size 2731")
    plines = lines_of(pbm_path) if seed else pbm
    exact(plines, 76, "ExitBootServicesCallback (", "PBM")
    exact(plines, 84, "Status = gBS->LocateProtocol (&gQcomScmProtocolGuid, NULL, (VOID *)&ScmProtocol);", "PBM")
    exact(plines, 86, 'DEBUG ((EFI_D_ERROR, "%a: Failed to Locate SCM Protocol! Status = %r\\n", __FUNCTION__, Status));', "PBM")
    exact(plines, 90, "// Call Exit Boot Services Callback", "PBM")
    exact(plines, 91, "Status = ScmProtocol->ScmExitBootServicesHandler(ScmProtocol);", "PBM")
    exact(plines, 93, 'DEBUG ((EFI_D_ERROR, "%a: Failed to Call Exit Boot Services Callback! Status = %r\\n", __FUNCTION__, Status));', "PBM")
    exact(plines, 103, "RegisterEBSCallback ()", "PBM")
    exact(plines, 109, "Status = gBS->CreateEventEx (EVT_NOTIFY_SIGNAL, TPL_CALLBACK, ExitBootServicesCallback, NULL, &gEfiEventExitBootServicesGuid, &EBSEvent);", "PBM")
    exact(plines, 111, 'DEBUG ((EFI_D_ERROR, "%a: Failed to Create ExitBootServices Event! Status = %r\\n", __FUNCTION__, Status));', "PBM")
    exact(plines, 119, "DeviceBootManagerBdsEntry ()", "PBM")
    exact(plines, 122, "ProtectRfsSharedArea ();", "PBM")
    exact(plines, 125, "RegisterEBSCallback ();", "PBM")
    chk(hits(plines, "ExitBootServices") == [76, 91, 109, 111], f"PBM ExitBootServices lines==[76,91,109,111] got {hits(plines,'ExitBootServices')}")
    chk(occ(plines, "ExitBootServices") == 5, f"PBM ExitBootServices occ==5 got {occ(plines,'ExitBootServices')}")
    chk(hits(plines, TOK) == [91], f"PBM {TOK} lines==[91] got {hits(plines,TOK)}")
    chk(hits(plines, "RegisterProtocolNotify") == [], "PBM RegisterProtocolNotify x0")
    chk(hits(plines, "CreateEventEx") == [33, 109], f"PBM CreateEventEx lines==[33,109] got {hits(plines,'CreateEventEx')}")
    chk(hits(plines, "ScmRegisterCallback") == [], "PBM ScmRegisterCallback x0 (distinct protocol member)")
    exact(efi, 307, "/* QCOM_SCM_EXIT_BOOT_SERVICES */", "EFIScm")
    exact(efi, 310, "Callback registered for ExitBootServices.", "EFIScm")
    exact(efi, 318, "typedef EFI_STATUS (EFIAPI *QCOM_SCM_EXIT_BOOT_SERVICES) (", "EFIScm")
    exact(efi, 319, "IN QCOM_SCM_PROTOCOL *This);", "EFIScm")
    exact(efi, 372, "Qualcomm Technologies Inc Secure Channel Messaging (SCM) Protocol interface.", "EFIScm")
    exact(efi, 377, "struct _QCOM_SCM_PROTOCOL {", "EFIScm")
    exact(efi, 384, "QCOM_SCM_EXIT_BOOT_SERVICES ScmExitBootServicesHandler;", "EFIScm")
    chk(hits(efi, TOK) == [384], f"EFIScm {TOK} lines==[384] got {hits(efi,TOK)}")
    chk(occ(efi, "QCOM_SCM_EXIT_BOOT_SERVICES") == 3, f"EFIScm QCOM_SCM_EXIT_BOOT_SERVICES occ==3 got {occ(efi,'QCOM_SCM_EXIT_BOOT_SERVICES')}")
    chk(hits(efi, "ScmRegisterCallback") == [382], "EFIScm ScmRegisterCallback [382] (distinct member)")
    exact(dxinf, 4, "FILE_GUID                      = 2D7A83E3-E343-4FFB-9109-631F2EE11694", "ScmDxeLA")
    exact(dxinf, 11, "PE32|ScmDxe.efi|*", "ScmDxeLA")
    chk("[Sources" not in "\n".join(dxinf), "ScmDxeLA.inf no [Sources] (binary-only producer)")
    chk("[Binaries.AARCH64]" in dxinf, "ScmDxeLA.inf [Binaries.AARCH64]")
    exact(libinf, 10, "PlatformBootManager.c", "LibInf [Sources]")
    exact(libinf, 25, "gEfiEventExitBootServicesGuid", "LibInf [Guids]")
    exact(libinf, 28, "gQcomScmProtocolGuid", "LibInf [Protocols]")
    for rel, ls in ((PBM_REL, pbm), (EFISCM_REL, efi), (LIBINF_REL, libinf), (SCMDXINF_REL, dxinf)):
        chk("RegisterProtocolNotify" not in "\n".join(ls), f"{os.path.basename(rel)} RegisterProtocolNotify x0 (vicinity searched)")
    # scoped whole-tree grep, exact extensions, Build/.git excluded
    scopes = [("PlatformBootManagerLib", "Silicon/Qualcomm/QcomPkg/Library/PlatformBootManagerLib"),
              ("Include/Protocol", "Silicon/Qualcomm/QcomPkg/Include/Protocol"),
              ("QcomPkg", "Silicon/Qualcomm/QcomPkg"), ("Silicium", "Silicon/Silicium"),
              ("BdsDxe", "Mu_Basecore/MdeModulePkg/Universal/BdsDxe"), ("uefi-whole", "")]
    cnt = {n: [0, 0, set(), 0] for n, _ in scopes}
    found, nfiles = [], 0
    for dp, dn, fn in os.walk(UEFI):
        dn[:] = [d for d in dn if d not in (".git", "Build")]
        for f in fn:
            if os.path.splitext(f)[1].lower() not in EXTS:
                continue
            nfiles += 1
            p = os.path.join(dp, f); rel = os.path.relpath(p, UEFI)
            ls = lines_of(p)
            hl = [(i + 1, l.strip()) for i, l in enumerate(ls) if TOK in l]
            for ln, _t in hl:
                found.append((rel, ln))
            for name, srel in scopes:
                if srel == "" or rel == srel or rel.startswith(srel + "/"):
                    cnt[name][3] += 1
                    cnt[name][0] += len(hl)
                    cnt[name][1] += sum(t.count(TOK) for _l, t in hl)
                    if hl:
                        cnt[name][2].add(rel)
    exp_scopes = {"PlatformBootManagerLib": (1, 1, 2), "Include/Protocol": (1, 1, 35),
                  "QcomPkg": (2, 2, 82), "Silicium": (0, 0, 2556), "BdsDxe": (0, 0, 7), "uefi-whole": (2, 2, 11071)}
    chk(nfiles == 11071, f"uefi files scanned==11071 got {nfiles}")
    for name, (el, eo, ef) in exp_scopes.items():
        gl, go, _h, gf = cnt[name]
        chk((gl, go, gf) == (el, eo, ef), f"scope {name} lines/occ/files=={(el,eo,ef)} got {(gl,go,gf)}")
    chk(sorted(found) == [(EFISCM_REL, 384), (PBM_REL, 91)], f"whole-tree {TOK} hits==EFIScm:384+PBM:91 got {sorted(found)}")
    if os.path.isfile(AUDIT):
        at = open(AUDIT).read()
        for tok in ("ESREGISTER-DIRECTCALL-ONLY", "NO-HANDLER-BODY-IN-TREE", "PlatformBootManager.c:91",
                    "EFIScm.h:384", "EFIScm.h:318", "gEfiEventExitBootServicesGuid", "11071",
                    "CreateEventEx", "RegisterProtocolNotify", "d3a035e55c890bd19c5d89b0db12e1159d5fcd5dfcfa627f7e981374c6a9303e"):
            chk(tok in at, f"audit token {tok!r}")
    else:
        chk(False, "audit exists")

def main():
    seed = "--seed" in sys.argv
    pbm_path = os.path.join(UEFI, PBM_REL)
    if seed:
        os.makedirs(SCRATCH, exist_ok=True)
        txt = open(pbm_path).read()
        assert txt.count(TOK) == 1
        open(SEED, "w").write(txt.replace(TOK, "XcmExitBootServicesHandler"))
        print(f"seed: flipped {TOK} in tmp copy {SEED}")
        run(SEED, True)
        try:
            os.unlink(SEED); print("seed: removed seed copy")
        except OSError as e:
            print(f"seed: unlink failed {e}")
    else:
        run(pbm_path, False)
    if fails:
        print(f"ESREGISTER1 FAIL ({len(fails)} failures)")
        return 1
    print("ESREGISTER1 PASS")
    return 0

if __name__ == "__main__":
    sys.exit(main())
