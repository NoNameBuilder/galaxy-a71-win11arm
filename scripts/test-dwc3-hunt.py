#!/usr/bin/env python3
"""USB DWC3 host DXE external hunt harness (lane DS, host-only).

Stdlib re-check of acpi/DWC3-AUDIT.md. POSITIVE mode: a usable stock Qcom
pair (XhciPciEmulationDxe + XhciDxe) was found externally.

Asserts:
  - embedded SEARCH_LOG completeness (repo+commit+query+hit-count rows)
  - primary binaries exist in tmp clone (re-cloned sparse on demand into
    tmp/phase-dwc3/ if cleaned), PE32+ AArch64, subsystem = EFI driver
  - GUID + MODULE_TYPE parsed from Mu-Aloha Kona INF files match constants
    (XhciPciEmulationDxe BEB12BEE-..., XhciDxe B7F50E91-...)
  - emulation .efi strings show USB-Config mechanism (core base queried,
    not hardcoded): "Unable to get core base address"
  - depex GUID overlap >= 12/13 vs a71 stock UsbfnDwc3Dxe.depex (Mu tree)
  - pair size <= FD9 FVMAIN_COMPACT compressed headroom (DE/FVSIZE lane)
  - patches/a71pkg-dwc3-host.patch applies rc0 on pristine tmp copies of
    a71Pkg DXE.inc/APRIORI.inc + SiliciumPkg.dsc.inc (xhci-input's second
    target; stacked after fv-trim-fix/xhci-input per the FD11 canonical
    order in scripts/fd-build-windows11.sh, when those patch files are
    present in patches/), pair ordered before UsbBusDxe, UsbfnDwc3Dxe
    still present.
--seed flips one byte of the expected emulation GUID constant; the GUID
assert must then FAIL. Exit: 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import argparse
import hashlib
import os
import re
import shutil
import struct
import subprocess
import sys
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-dwc3"
DXE_REL = "Platforms/Samsung/a71Pkg/Include/DXE.inc"
APRIORI_REL = "Platforms/Samsung/a71Pkg/Include/APRIORI.inc"
DSC_INC_REL = "Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc"
EMU_INF = "Binaries/a71/QcomPkg/Drivers/XhciPciEmulationDxe/XhciPciEmulationDxe.inf"
XHCI_INF = "Binaries/a71/QcomPkg/Drivers/XhciDxe/XhciDxe.inf"
USBBUS_INF = "MdeModulePkg/Bus/Usb/UsbBusDxe/UsbBusDxe.inf"
USBFN_INF = "Binaries/a71/QcomPkg/Drivers/UsbfnDwc3Dxe/UsbfnDwc3Dxe.inf"
MU_SRC_DEFAULT = "/home/signalss/a71/uefi"

EMU_GUID = "BEB12BEE-F6E1-11E1-9FB8-6C626DE4AEB1"
XHCI_GUID = "B7F50E91-A759-412C-ADE4-DCD03E7F7C28"
# FD9 FVMAIN_COMPACT free after DisplayReEnabler+UiApp (acpi/FVSIZE-AUDIT.md,
# DE lane recomputed from FD bytes). FD8 free was 1548728 B.
FD9_COMPACT_FREE = 1533952
PRIMARY = {  # edk2-porting/edk2-sm7150 Dxe/all (Rennell SC7180X build)
    "XhciDxe.efi": (98304, "63cc92a0"),
    "XhciPciEmulation.efi": (40960, "2b6b7290"),
}

# repo, commit (or scope), query, hits -- hunt run 2026-12-11 via gh api /
# git clone ls-tree / websearch. See acpi/DWC3-AUDIT.md for narrative.
SEARCH_LOG = [
    ("gh api /orgs/edk2-porting/repos?per_page=100", "org listing 2026-12-11", "list repos", "22 repos"),
    ("gh api search/code", "unauthenticated-scope index", "XhciDwc3Dxe", "8 hits, 2 repos (MID-PC, lixkote) Intel Moorefield only"),
    ("gh api search/code", "index", "QcomUsb3Dxe", "0 hits"),
    ("gh api search/code", "index", "Dwc3Dxe org:edk2-porting", "36 hits (edk2-msm dxe/apriori fdf.inc)"),
    ("gh api search/code", "index", "XhciDxe org:edk2-porting", "48 hits"),
    ("gh api search/code", "index", "XhciPciEmulationDxe", "1644 hits (Project-Aloha per-device Binaries INFs dominate)"),
    ("gh api search/code", "index", "repo:edk2-porting/edk2-msm XhciPciEmulation", "16 hits"),
    ("gh api search/code", "index", "repo:edk2-porting/edk2-sm7150 xhci (+2 more)", "rate-limited (3 queries, logged)"),
    ("edk2-porting/edk2-msm", "e1952621f419f8db60ed28271264e1b5184c571d", "ls-tree + dxe.fdf.inc grep xhci", "submodule EFI_Binaries=d097b8a8; sm8250/sm8150/sdm845 active, sm7125 commented, sm7150/surya absent"),
    ("edk2-porting/edk2-msm-binary", "d097b8a8bf3641e5e0c8b36ef1ac9d7cc1a0bd94 (pinned) + main 1e0b95c067370ae906548a782f698cc7844bb814", "ls-tree grep xhci", "16 files / 5 SoC sets; sm7125=0 sm7150=0 in both revisions"),
    ("edk2-porting/edk2-sm7150", "b8c0f5665c678ca695ccc11f53c4891d585d8e1c", "ls-tree grep xhci|dwc3", "13 paths; Dxe/all Rennell pair + Dxe/usb sdm845-identical pair"),
    ("Project-Aloha/mu_aloha_platforms", "14ef986c8dd29dd82ef3067a1ebaa9cdd02450c1", "ls-tree grep xhci", "125 paths; per-device Binaries .efi+INF present (Kona mtp8250 checked out)"),
    ("Project-Silicium/Mu-Silicium", "08427148f2f344615b0106922aefdfaea6f1269c", "ls-tree grep xhci; Binaries mode", "0 in main tree; Binaries = submodule f878f9911485d606060a08c098f25e8dd0de1324 (not in git)"),
    ("liliumbeta/Mu-Qcom", "7b51bdd13b694ca71df61782140683ac30362772", "ls-tree grep xhci", "0; Binaries submodule 30a3c6c7e15fd86ad65fc4040a132b807b277695"),
    ("RenegadeProject/edk2-msm", "api probe", "repo exists?", "404 (org renamed: edk2-porting/edk2-msm)"),
    ("Project-Silicium/{SiliciumPkg,mu-snapdragon-main}", "git ls-remote", "repo exists?", "404 both (guessed names)"),
    ("local Mu tree /home/signalss/a71/uefi (read-only)", "checkout", "grep -rl XhciPciEmulationDxe Platforms --include=DXE.inc", "49 files (9 Binaries/generic + 40 per-board); find Binaries -iname *xhci* = 0"),
    ("MID-PC/edk2-intel-mid", "735b6baf47be24b57677d33ce3c0de712f53a68d", "raw XhciDwc3Dxe.inf/.c", "1 source candidate (Intel Moorefield, ScuIpc/PMIC-specific, not usable as-is)"),
    ("websearch", "2026-12-11", "Robotix22 MU-Qcom XhciPciEmulationDxe Snapdragon UEFI USB host", "liliumbeta/Mu-Qcom + mat-777/Mu-Qcom forks surfaced; liliumbeta cloned, 0 xhci in tree"),
]

fails = []
blocked = False


def check(label, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {label}" + (f"  {detail}" if detail else ""))
    if not ok:
        fails.append(label)
    return ok


def block(label, detail=""):
    global blocked
    blocked = True
    print(f"BLOCKED  {label}" + (f"  {detail}" if detail else ""))


def run(cmd, timeout=300):
    return subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)


def ensure_sparse_clone(url, dest, sparse_dirs, label):
    if dest.is_dir() and any(dest.rglob("*.efi")):
        return True
    print(f"CLONE {label}: sparse clone -> {dest}")
    scratch_ok = str(dest.resolve()).startswith(str(SCRATCH.resolve()))
    if not scratch_ok:
        block(f"clone dest outside scratch: {dest}")
        return False
    r = run(["git", "clone", "--depth", "1", "--filter=blob:none",
             "--no-checkout", url, str(dest)])
    if r.returncode != 0:
        block(f"clone failed {label}: {r.stderr.strip()[:200]}")
        return False
    r = run(["git", "-C", str(dest), "sparse-checkout", "set", *sparse_dirs])
    if r.returncode != 0:
        block(f"sparse-checkout failed {label}: {r.stderr.strip()[:200]}")
        return False
    r = run(["git", "-C", str(dest), "checkout"])
    if r.returncode != 0:
        block(f"checkout failed {label}: {r.stderr.strip()[:200]}")
        return False
    return True


def pe_info(data):
    """(machine, magic, subsystem) or None."""
    if len(data) < 0x40 or data[:2] != b"MZ":
        return None
    pe = struct.unpack_from("<I", data, 0x3C)[0]
    if data[pe:pe + 4] != b"PE\x00\x00":
        return None
    mach = struct.unpack_from("<H", data, pe + 4)[0]
    magic = struct.unpack_from("<H", data, pe + 24)[0]
    subsys = struct.unpack_from("<H", data, pe + 24 + 68)[0] if magic == 0x20B else -1
    return mach, magic, subsys


def inf_field(text, key):
    m = re.search(rf"^\s*{key}\s*=\s*(\S+)\s*$", text, re.M)
    return m.group(1) if m else ""


def depex_guids(path):
    d = Path(path).read_bytes()
    out, i = [], 0
    while i < len(d):
        op = d[i]
        i += 1
        if op == 0x02:
            out.append(str(uuid.UUID(bytes_le=d[i:i + 16])).upper())
            i += 16
    return out


def inf_paths(text):
    out = []
    for line in text.splitlines():
        s = line.strip()
        if s.startswith("#") or s.startswith("//"):
            continue
        m = re.match(r"(?:INF\s+)?([A-Za-z0-9_./-]+\.inf)\s*$", s)
        if m:
            out.append(m.group(1))
    return out


def apply_patch(work, patch_path, label):
    r = subprocess.run(["patch", "--batch", "-p1", "-d", str(work),
                        "-i", str(patch_path)], capture_output=True, text=True, timeout=60)
    print(f"PATCH-STEP {label} exit={r.returncode}")
    return check(f"{label} applies rc0", r.returncode == 0)


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--mu-src", default=MU_SRC_DEFAULT)
    ap.add_argument("--seed", action="store_true",
                    help="flip one byte of expected emulation GUID (must FAIL)")
    args = ap.parse_args()

    emu_guid_expected = EMU_GUID
    if args.seed:
        b = bytearray(uuid.UUID(EMU_GUID).bytes_le)
        b[0] ^= 0xFF
        emu_guid_expected = str(uuid.UUID(bytes_le=bytes(b))).upper()
        print(f"SEED applied: expected emulation GUID byte-flipped -> {emu_guid_expected} (must FAIL)")

    mu_src = Path(args.mu_src)
    print("mode: POSITIVE (usable stock pair found externally, FD11 vendoring required)")
    print(f"search-log rows={len(SEARCH_LOG)}")
    check("search log completeness (>=15 rows, repo+commit/query+hits each)",
          len(SEARCH_LOG) >= 15 and all(len(r) == 4 and all(r) for r in SEARCH_LOG),
          f"rows={len(SEARCH_LOG)}")
    for repo, commit, query, hits in SEARCH_LOG:
        print(f"SEARCH {repo} @ {commit} q={query!r} hits={hits}")

    # --- locate / clone primary binaries (edk2-sm7150 Dxe/all) ---
    sm7150_dirs = [SCRATCH / "edk2-sm7150", SCRATCH / "hunt-edk2-sm7150"]
    all_dir = next((d / "Dxe/all" for d in sm7150_dirs
                    if (d / "Dxe/all/XhciDxe.efi").is_file()), None)
    if all_dir is None:
        dest = SCRATCH / "hunt-edk2-sm7150"
        if ensure_sparse_clone("https://github.com/edk2-porting/edk2-sm7150.git",
                               dest, ["Dxe/all"], "edk2-sm7150-Dxe/all"):
            all_dir = dest / "Dxe/all"
    if all_dir is None or not (all_dir / "XhciDxe.efi").is_file():
        block("primary binaries not locatable and clone failed")
    pair_bytes = 0
    if not blocked:
        for name, (size, sha8) in PRIMARY.items():
            p = all_dir / name
            ok = p.is_file()
            check(f"primary binary present in tmp clone: Dxe/all/{name}", ok, str(p))
            if not ok:
                continue
            data = p.read_bytes()
            pair_bytes += len(data)
            info = pe_info(data)
            check(f"{name} PE32+ AArch64 EFI-driver (mach=AA64 magic=20B subsys=11)",
                  info == (0xAA64, 0x20B, 11), f"pe={info}")
            check(f"{name} size+sha match hunt record ({size} B, sha256 {sha8}...)",
                  len(data) == size and hashlib.sha256(data).hexdigest().startswith(sha8),
                  f"size={len(data)} sha256={hashlib.sha256(data).hexdigest()[:16]}")
        emu_data = (all_dir / "XhciPciEmulation.efi").read_bytes() if (all_dir / "XhciPciEmulation.efi").is_file() else b""
        check("emulation mechanism strings (USB Config core-base query, no hardcoded base)",
              b"Unable to get core base address" in emu_data
              and b"Unable to configure USB in host mode" in emu_data
              and b"Unable to open USB Config Protocol" in emu_data)
        print(f"FV-ESTIMATE pair uncompressed={pair_bytes} B; FD9 FVMAIN_COMPACT free={FD9_COMPACT_FREE} B"
              f" (acpi/FVSIZE-AUDIT.md); compressed delta UNKNOWN pre-build")
        check("pair fits worst-case (uncompressed) in FD9 compact headroom",
              0 < pair_bytes <= FD9_COMPACT_FREE, f"pair={pair_bytes}")

    # --- INF GUID/type from Mu-Aloha Kona templates (clone if needed) ---
    aloha_dirs = [SCRATCH / "mu-aloha", SCRATCH / "hunt-mu-aloha"]
    kona = "Platforms/KonaPkg/Device/qcom-mtp8250/Binaries/QcomPkg/Drivers"
    inf_dir = next((d / kona for d in aloha_dirs
                    if (d / kona / "XhciDxe/XhciDxe.inf").is_file()), None)
    if inf_dir is None and not blocked:
        dest = SCRATCH / "hunt-mu-aloha"
        if ensure_sparse_clone("https://github.com/Project-Aloha/mu_aloha_platforms.git",
                               dest, [f"{kona}/XhciDxe", f"{kona}/XhciPciEmulationDxe"],
                               "mu-aloha-Kona-INF"):
            inf_dir = dest / kona
    if inf_dir is None:
        block("Mu-Aloha INF templates not locatable and clone failed")
    if not blocked:
        emu_inf = (inf_dir / "XhciPciEmulationDxe/XhciPciEmulationDxe.inf").read_text(errors="ignore")
        xhci_inf = (inf_dir / "XhciDxe/XhciDxe.inf").read_text(errors="ignore")
        check("emulation INF FILE_GUID matches expected (seed flips this)",
              inf_field(emu_inf, "FILE_GUID").upper() == emu_guid_expected,
              f"inf={inf_field(emu_inf, 'FILE_GUID')} expected={emu_guid_expected}")
        check("XhciDxe INF FILE_GUID matches expected",
              inf_field(xhci_inf, "FILE_GUID").upper() == XHCI_GUID,
              f"inf={inf_field(xhci_inf, 'FILE_GUID')}")
        check("both INFs MODULE_TYPE=DXE_DRIVER",
              inf_field(emu_inf, "MODULE_TYPE") == "DXE_DRIVER"
              and inf_field(xhci_inf, "MODULE_TYPE") == "DXE_DRIVER")

        # depex overlap vs a71 stock UsbfnDwc3Dxe (same USB-Config GUID family)
        emu_depex = inf_dir / "XhciPciEmulationDxe/XhciPciEmulationDxe.depex"
        a71_depex = mu_src / "Binaries/a71/QcomPkg/Drivers/UsbfnDwc3Dxe/UsbfnDwc3Dxe.depex"
        if emu_depex.is_file() and a71_depex.is_file():
            eg, ag = depex_guids(emu_depex), depex_guids(a71_depex)
            overlap = len(set(eg) & set(ag))
            print(f"DEPEX emulation={len(eg)} GUIDs a71-Usbfn={len(ag)} overlap={overlap}")
            check("emulation depex GUIDs mostly producible in a71 FV (>=12/13 overlap)",
                  len(eg) == 13 and overlap >= 12, f"overlap={overlap}/13")
        else:
            block("depex files missing for overlap assert")

    # --- patch apply-test on pristine tmp copies ---
    if not blocked and (mu_src / DXE_REL).is_file():
        work = SCRATCH / "harness-patchtest"
        if work.exists():
            shutil.rmtree(work)
        for rel in (DXE_REL, APRIORI_REL, DSC_INC_REL):
            dst = work / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(mu_src / rel, dst)
        stack = []
        for cand in ("a71pkg-fv-trim-fix.patch", "a71pkg-xhci-input.patch"):
            p = ROOT / "patches" / cand
            if p.is_file():
                stack.append(p)
            else:
                print(f"STACK-NOTE {cand} absent in patches/ (applying dwc3-host on pristine; anchors disjoint)")
        ok = True
        for p in stack:
            ok = apply_patch(work, p, p.name) and ok
        if ok:
            ok = apply_patch(work, ROOT / "patches/a71pkg-dwc3-host.patch", "a71pkg-dwc3-host.patch") and ok
        if ok:
            dxe = inf_paths((work / DXE_REL).read_text(errors="ignore"))
            apri = inf_paths((work / APRIORI_REL).read_text(errors="ignore"))
            print(f"FINAL DXE.inc INF count={len(dxe)}")
            check("pair present in final DXE.inc", EMU_INF in dxe and XHCI_INF in dxe)
            check("pair present in final APRIORI.inc", EMU_INF in apri and XHCI_INF in apri)
            if EMU_INF in dxe and XHCI_INF in dxe and USBBUS_INF in dxe:
                check("order Usbfn < Emulation < XhciDxe < UsbBus (a52q mirror)",
                      dxe.index(USBFN_INF) < dxe.index(EMU_INF) < dxe.index(XHCI_INF) < dxe.index(USBBUS_INF))
            check("UsbBusDxe+UsbKbDxe still present (consumers intact)",
                  USBBUS_INF in dxe and any("UsbKbDxe" in p for p in dxe))
        shutil.rmtree(work, ignore_errors=True)
    elif not blocked:
        block(f"Mu source not locatable at {mu_src}")

    if fails:
        print(f"RESULT: FAIL ({len(fails)} failed: {', '.join(fails)})")
        return 1
    if blocked:
        print("RESULT: BLOCKED")
        return 2
    print("RESULT: PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
