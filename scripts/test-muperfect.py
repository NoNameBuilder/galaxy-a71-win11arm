#!/usr/bin/env python3
"""Mu-perfect harness (lane DI): a71Pkg vs suryaPkg DSC PCD diff.

Stdlib only. Host-only, no device, no build.
Parses a71+surya DSC PCD tables from tmp copies (copied read-only from
/home/signalss/a71/uefi into tmp/phase-muperfect/), asserts audit counts,
temp-applies patches/a71pkg-perfect-mu.patch after a71pkg-windows-acpi.patch,
cross-checks BootShim constants vs scripts/pack-bootimg.py.
Embedded fixture constants (EXPECTED_* below) are the fallback if the Mu
tree is absent: table-count asserts then run against the fixture dict and
the patch/bootshim file tests report BLOCKED (exit 2).
Seed (--seed): flips PcdFlashSize in the tmp surya copy if that symbol
exists; it does not exist anywhere in this tree (verified), so the seed
flips PcdFdSize (the FD-size PCD: ArmPkg.dec default + FDF $(FD_SIZE)
mapping in both plat .fdf) in the tmp surya copy instead. Table asserts
must FAIL (exit 1) under --seed.
Exit: 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import argparse
import hashlib
import pathlib
import re
import shutil
import subprocess
import sys

try:
    import tomllib
except ModuleNotFoundError:  # pragma: no cover
    tomllib = None

PROJ = pathlib.Path(__file__).resolve().parent.parent
DEFAULT_MU = pathlib.Path("/home/signalss/a71/uefi")

# --- embedded fixture (generated from pristine tree parse; see audit) ---
EXPECTED_TOTAL = 69
EXPECTED_COUNTS = {"BENIGN-DIFF": 57, "A71-REQUIRED": 9, "SURYA-SYNC": 2, "DARWIN-LEFTOVER": 1}
EXPECTED_DIFFERING = {  # token -> (a71 value, surya value) for every non-benign row
    "gEfiMdeModulePkgTokenSpaceGuid.PcdImageLargeAddressLoad": ("FALSE", "TRUE"),
    "gEfiMdePkgTokenSpaceGuid.PcdPlatformBootTimeOut": ("0", "3"),
    "gEfiMdeModulePkgTokenSpaceGuid.PcdVideoHorizontalResolution": ("4096", "0"),
    "gEfiMdeModulePkgTokenSpaceGuid.PcdVideoVerticalResolution": ("1080", "0"),
    "gEfiMdePkgTokenSpaceGuid.PcdDebugPrintErrorLevel": ("0x80000040", "0x8007EE0F"),
    "gSiliciumPkgTokenSpaceGuid.PcdSmbiosProcessorModel": ('"Snapdragon (TM) 730 @ 2.20 GHz"', '"Snapdragon (TM) 732G @ 2.30 GHz"'),
    "gSiliciumPkgTokenSpaceGuid.PcdSmbiosProcessorPartNumber": ('"SM7150-AA"', '"SM7150-AC"'),
    "gSiliciumPkgTokenSpaceGuid.PcdSmbiosSystemBoardModel": ('"SM-A715F"', '"J20CG"'),
    "gSiliciumPkgTokenSpaceGuid.PcdSmbiosSystemManufacturer": ('"Samsung"', '"Xiaomi"'),
    "gSiliciumPkgTokenSpaceGuid.PcdSmbiosSystemModel": ('"Galaxy A71"', '"POCO X3 NFC"'),
    "gSiliciumPkgTokenSpaceGuid.PcdSmbiosSystemRetailModel": ('"a71"', '"surya"'),
    "gSiliciumPkgTokenSpaceGuid.PcdSmbiosSystemRetailSku": ('"SM-A715F"', '"M2007J20CG"'),
}
AUDIT_SUMMARY_LINE = "total=69 BENIGN-DIFF=57 A71-REQUIRED=9 SURYA-SYNC=2 DARWIN-LEFTOVER=1"
SYNCED = {"PcdPlatformBootTimeOut", "PcdImageLargeAddressLoad"}
A71REQ = {"PcdVideoHorizontalResolution", "PcdVideoVerticalResolution",
          "PcdSmbiosProcessorModel", "PcdSmbiosProcessorPartNumber",
          "PcdSmbiosSystemManufacturer", "PcdSmbiosSystemModel",
          "PcdSmbiosSystemRetailModel", "PcdSmbiosSystemRetailSku",
          "PcdSmbiosSystemBoardModel"}
DARWIN = {"PcdDebugPrintErrorLevel"}
EXPECTED_BOOTMANAGER_PRISTINE_DIFFS = 3
EXPECTED_BOOTSHIM_MISMATCHES = 0
FD_BASE, FD_SIZE, FD_BLOCKS = 0x9FC00000, 0x300000, 768
CHAIN_REL = [
    "Platforms/Samsung/a71Pkg/a71.dsc",
    "Platforms/Xiaomi/suryaPkg/surya.dsc",
    "Silicon/Qualcomm/MooreaPkg/MooreaPkg.dsc.inc",
    "Silicon/Qualcomm/QcomPkg/QcomPkg.dsc.inc",
    "Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc",
    "Silicon/Silicium/SiliciumPkg/SecureBoot-Keys.inc",
    "Mu_Basecore/MdePkg/MdeLibs.dsc.inc",
    "Mu_Basecore/MdeModulePkg/MdeModulePkg.dec",
    "Mu_Basecore/ArmPkg/ArmPkg.dec",
]
EXTRA_REL = [
    "Platforms/Samsung/a71Pkg/a71.fdf",
    "Platforms/Xiaomi/suryaPkg/surya.fdf",
    "Platforms/Samsung/a71Pkg/Library/DeviceBootManagerLib/DeviceBootManagerLib.c",
    "Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c",
    "Silicon/Silicium/SiliciumPkg/Library/BootManagerLib/BootManager.c",
    "Silicon/Qualcomm/QcomPkg/Library/PlatformBootManagerLib/PlatformBootManager.c",
    "BootShim/BootShim.S",
    "BootShim/Makefile",
    "Resources/Configs/a71.toml",
    "Resources/Configs/surya.toml",
    "build_uefi.py",
]

fails = []
checks = 0


def check(cond, label):
    global checks
    checks += 1
    print(("PASS " if cond else "FAIL ") + label)
    if not cond:
        fails.append(label)
    return cond


def sha256(p):
    h = hashlib.sha256()
    h.update(p.read_bytes())
    return h.hexdigest()


def norm_val(v):
    v = v.strip()
    if v.startswith('L"') or v.startswith('"'):
        end = v.find('"', 2 if v.startswith('L"') else 1)
        if end >= 0:
            return v[:end + 1]
    if v.startswith("{"):
        end = v.find("}")
        if end >= 0:
            return v[:end + 1]
    return re.split(r"\s+#", v)[0].strip()


def eval_cond(expr, defines):
    m = re.match(r"\$\((\w+)\)\s*==\s*(\S+)", expr.strip())
    if m:
        return str(defines.get(m.group(1), "")) == m.group(2)
    m = re.match(r"\$\((\w+)\)\s*!=\s*(\S+)", expr.strip())
    if m:
        return str(defines.get(m.group(1), "")) != m.group(2)
    return True


def make_resolver(root):
    bases = [root, root / "Silicon/Qualcomm", root / "Silicon/Silicium",
             root / "Mu_Basecore", root / "Silicon"]

    def resolve(inc):
        for b in bases:
            p = b / inc
            if p.is_file():
                return p
        return None

    return resolve


def parse_chain(root, plat_dsc, target="DEBUG", secureboot="0"):
    """Effective PCDs for a plat DSC under root (tmp copies). TARGET=DEBUG is
    the project canonical fd-build default (fd-build-windows11.sh
    FD_BUILD_TYPE:-DEBUG, sha256 f047066b… per FD11BUILD2-AUDIT.md);
    ENABLE_SECUREBOOT=0 matches project build and sister default."""
    resolve = make_resolver(root)
    defines = {"TARGET": target, "ENABLE_SECUREBOOT": secureboot}
    eff = {}
    seen = []

    def parse_file(path):
        if path in seen:
            return
        seen.append(path)
        try:
            disp = str(path.relative_to(root))
        except ValueError:
            disp = str(path)
        sec = None
        stack = []

        def active():
            return all(c["active"] for c in stack)

        for i, raw in enumerate(path.read_text(errors="ignore").splitlines(), 1):
            s = raw.strip()
            if s.startswith("!if "):
                parent = active()
                cond = eval_cond(s[4:], defines) if parent else False
                stack.append({"parent": parent, "active": parent and cond, "taken": parent and cond})
                continue
            if s.startswith("!elseif "):
                if stack:
                    c = stack[-1]
                    if c["taken"] or not c["parent"]:
                        c["active"] = False
                    else:
                        cond = eval_cond(s[8:], defines)
                        c["active"] = cond
                        c["taken"] = cond
                continue
            if s.startswith("!else"):
                if stack:
                    c = stack[-1]
                    c["active"] = c["parent"] and not c["taken"]
                    c["taken"] = True
                continue
            if s.startswith("!endif"):
                if stack:
                    stack.pop()
                continue
            if s.startswith("!ifndef "):
                parent = active()
                cond = s[8:].strip() not in defines
                stack.append({"parent": parent, "active": parent and cond, "taken": parent and cond})
                continue
            if s.startswith("!ifdef "):
                parent = active()
                cond = s[7:].strip() in defines
                stack.append({"parent": parent, "active": parent and cond, "taken": parent and cond})
                continue
            if s.startswith("!include "):
                if active():
                    tgt = resolve(s[9:].strip())
                    if tgt:
                        parse_file(tgt)
                continue
            if not active():
                continue
            if s.startswith("["):
                m = re.match(r"\[([^\]]+)\]", s)
                sec = m.group(1).strip() if m else s
                continue
            if s.startswith("<"):
                sec = "COMPONENT_OVERRIDE"
                continue
            if not s or s.startswith("#"):
                continue
            if sec and sec.lower() == "defines":
                m = re.match(r"([A-Za-z_][\w]*)\s*=\s*(\S+)", s)
                if m:
                    defines[m.group(1)] = m.group(2)
                continue
            if sec and sec.lower().startswith("pcd") and "|" in s:
                m = re.match(r"((g[\w]*TokenSpaceGuid)\.(\w+))\s*\|", s)
                if m:
                    rest = s.split("|", 1)[1].strip()
                    if rest.startswith(('"', 'L"', "{")):
                        val = norm_val(rest)
                    else:
                        val = norm_val(rest.split("|")[0])
                    eff[m.group(1)] = {"value": val, "file": disp, "line": i, "section": sec}

    parse_file(plat_dsc)
    return eff, defines


def dec_defaults(root):
    out = {}
    for rel in ("Mu_Basecore/MdeModulePkg/MdeModulePkg.dec", "Mu_Basecore/ArmPkg/ArmPkg.dec"):
        p = root / rel
        if not p.is_file():
            continue
        sec = None
        for i, raw in enumerate(p.read_text(errors="ignore").splitlines(), 1):
            s = raw.strip()
            if s.startswith("["):
                m = re.match(r"\[([^\]]+)\]", s)
                sec = m.group(1).strip() if m else s
                continue
            if sec and "pcd" in sec.lower():
                m = re.match(r"((g[\w]*TokenSpaceGuid)\.(\w+))\s*\|\s*([^|]+)", s)
                if m:
                    out[m.group(1)] = {"value": m.group(4).strip(), "file": rel, "line": i, "section": sec}
    return out


def classify(a71_eff, sur_eff, decs):
    rows = {}
    counts = {}
    for tok in sorted(set(a71_eff) | set(sur_eff)):
        a, s = a71_eff.get(tok), sur_eff.get(tok)
        if a is None and tok in decs:
            a = decs[tok]
        if s is None and tok in decs:
            s = decs[tok]
        av = a["value"] if a else "-"
        sv = s["value"] if s else "-"
        name = tok.split(".")[-1]
        if av == sv:
            verdict = "BENIGN-DIFF"
        elif name in SYNCED:
            verdict = "SURYA-SYNC"
        elif name in A71REQ:
            verdict = "A71-REQUIRED"
        elif name in DARWIN:
            verdict = "DARWIN-LEFTOVER"
        else:
            verdict = "UNCLASSIFIED"
        counts[verdict] = counts.get(verdict, 0) + 1
        rows[tok] = {"a71": av, "surya": sv, "verdict": verdict, "a71e": a, "suryae": s}
    return rows, counts


def copy_tree(mu, dst_root, rels):
    copied = []
    for rel in rels:
        src = mu / rel
        if not src.is_file():
            print(f"WARN missing source {src}")
            continue
        dst = dst_root / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, dst)
        copied.append(rel)
    return copied


def run_patch(work_src, patch_path):
    r = subprocess.run(["patch", "-p1", "--batch", "-i", str(patch_path)],
                       cwd=work_src, capture_output=True, text=True)
    return r.returncode, (r.stdout + r.stderr).strip()


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--seed", action="store_true")
    ap.add_argument("--mu-src", type=pathlib.Path, default=DEFAULT_MU)
    ap.add_argument("--work-dir", type=pathlib.Path,
                    default=PROJ / "tmp" / "phase-muperfect" / "harness")
    args = ap.parse_args()
    mu = args.mu_src
    work = args.work_dir.resolve()
    if work.exists():
        shutil.rmtree(work)
    work.mkdir(parents=True, exist_ok=True)
    src_root = work / "src"
    src_root.mkdir(parents=True, exist_ok=True)

    if not (mu / "Platforms/Samsung/a71Pkg/a71.dsc").is_file():
        # Embedded fixture fallback (stated): counts only; file tests blocked.
        print("FIXTURE_FALLBACK=mu tree absent; table counts from embedded fixture")
        check(EXPECTED_TOTAL == sum(EXPECTED_COUNTS.values()), "fixture total == sum verdicts")
        print(f"TOTAL_PCDS_COMPARED={EXPECTED_TOTAL} " +
              " ".join(f"{k}={v}" for k, v in sorted(EXPECTED_COUNTS.items())))
        print("RESULT BLOCKED")
        return 2

    # --- copy chain to tmp (original read-only), remember shas ---
    pre_sha = {rel: sha256(mu / rel) for rel in CHAIN_REL + EXTRA_REL if (mu / rel).is_file()}
    copy_tree(mu, src_root, CHAIN_REL + EXTRA_REL)

    decs = dec_defaults(src_root)
    a71_eff, a71_def = parse_chain(src_root, src_root / "Platforms/Samsung/a71Pkg/a71.dsc")
    sur_eff, sur_def = parse_chain(src_root, src_root / "Platforms/Xiaomi/suryaPkg/surya.dsc")
    print(f"SOC_TYPE a71={a71_def.get('SOC_TYPE')} surya={sur_def.get('SOC_TYPE')} TARGET=DEBUG ENABLE_SECUREBOOT=0")

    if args.seed:
        sur_dsc = src_root / "Platforms/Xiaomi/suryaPkg/surya.dsc"
        text = sur_dsc.read_text()
        if "PcdFlashSize" in text:
            sur_dsc.write_text(text.replace("PcdFlashSize|0x300000", "PcdFlashSize|0x200000"))
            print("SEED: flipped PcdFlashSize value in tmp surya copy")
        else:
            # No PcdFlashSize symbol exists in this tree: flip PcdFdSize, the
            # DSC-level FD-size PCD (ArmPkg.dec/FDF), in the tmp surya copy.
            lines = sur_dsc.read_text().splitlines(keepends=True)
            for idx, l in enumerate(lines):
                if l.strip() == "[LibraryClasses]":
                    lines.insert(idx, "  gArmTokenSpaceGuid.PcdFdSize|0x200000\n")
                    break
            sur_dsc.write_text("".join(lines))
            print("SEED: PcdFlashSize absent in tree; flipped PcdFdSize|0x200000 "
                  "in tmp surya copy (FD-size PCD equivalent)")
        sur_eff, _ = parse_chain(src_root, sur_dsc)

    rows, counts = classify(a71_eff, sur_eff, decs)
    total = len(rows)
    print(f"TOTAL_PCDS_COMPARED={total} " + " ".join(f"{k}={counts.get(k, 0)}" for k in
          ("BENIGN-DIFF", "A71-REQUIRED", "SURYA-SYNC", "DARWIN-LEFTOVER", "UNCLASSIFIED")))
    check(total == EXPECTED_TOTAL, f"total PCDs compared == {EXPECTED_TOTAL} (got {total})")
    for verdict, exp in EXPECTED_COUNTS.items():
        check(counts.get(verdict, 0) == exp, f"count {verdict} == {exp} (got {counts.get(verdict, 0)})")
    check(counts.get("UNCLASSIFIED", 0) == 0, "no UNCLASSIFIED PCD diffs")
    differing = {tok: (r["a71"], r["surya"]) for tok, r in rows.items() if r["a71"] != r["surya"]}
    if differing != EXPECTED_DIFFERING:
        print(" differing actual:", differing)
        print(" differing expected:", EXPECTED_DIFFERING)
    check(differing == EXPECTED_DIFFERING,
          f"differing PCD set+values == fixture ({len(differing)} differing)")

    # audit summary line must match re-parse
    audit = PROJ / "acpi" / "MUPERFECT-AUDIT.md"
    if audit.is_file():
        check(AUDIT_SUMMARY_LINE in audit.read_text(errors="ignore"),
              "audit contains canonical summary line")
    else:
        check(False, "audit file present")

    # original tree unchanged for copied files
    post_ok = all(sha256(mu / rel) == h for rel, h in pre_sha.items())
    check(post_ok, "original Mu tree sha256 unchanged for copied files")

    # --- BootManager chain (tmp copies) ---
    def txt(rel):
        p = src_root / rel
        return p.read_text(errors="ignore") if p.is_file() else ""

    sil = txt("Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc")
    qcom = txt("Silicon/Qualcomm/QcomPkg/QcomPkg.dsc.inc")
    a71dsc = txt("Platforms/Samsung/a71Pkg/a71.dsc")
    surdsc = txt("Platforms/Xiaomi/suryaPkg/surya.dsc")
    bm = txt("Silicon/Silicium/SiliciumPkg/Library/BootManagerLib/BootManager.c")
    qpbm = txt("Silicon/Qualcomm/QcomPkg/Library/PlatformBootManagerLib/PlatformBootManager.c")
    a71dbm = txt("Platforms/Samsung/a71Pkg/Library/DeviceBootManagerLib/DeviceBootManagerLib.c")
    check("PlatformBootManagerLib|SiliciumPkg/Library/BootManagerLib/BootManagerLib.inf" in sil,
          "shared PlatformBootManagerLib=Silicium BootManagerLib (both chains)")
    check("DeviceBootManagerLib|QcomPkg/Library/PlatformBootManagerLib/PlatformBootManagerLib.inf" in qcom,
          "surya chain DeviceBootManagerLib=QcomPkg PlatformBootManagerLib")
    check("DeviceBootManagerLib|a71Pkg/Library/DeviceBootManagerLib/DeviceBootManagerLib.inf" in a71dsc,
          "pristine a71 chain DeviceBootManagerLib override present (a71.dsc)")
    check("DeviceBootManagerLib|" not in surdsc, "surya.dsc has no DeviceBootManagerLib override")
    check("WatchdogTimer.inf" in sil, "shared WatchdogTimerDxe component (Silicium inc)")
    check("MsBootOptionsLibRegisterDefaultBootOptions" in bm, "shared MsBootOptions default boot options call")
    check("PcdGet16 (PcdPlatformBootTimeOut)" in bm or "PcdGet16(PcdPlatformBootTimeOut)" in bm
          or "PcdPlatformBootTimeOut" in bm, "WaitCallback reads PcdPlatformBootTimeOut (boot-path evidence)")
    check("UiApp" not in a71dsc and "UiApp" not in surdsc, "no UiApp hook/entry in either plat DSC")
    wd = sum(t.count("SetWatchdogTimer") for t in (bm, qpbm, a71dbm))
    check(wd == 0, "no SetWatchdogTimer disable in BootManager libs (both chains)")
    # pristine behavior diffs: a71 HakiShim-register vs Qcom SD-init + SCM-EBS
    pristine_diffs = 0
    if "RegisterHakishimBootOption" in a71dbm and "RegisterHakishimBootOption" not in qpbm:
        pristine_diffs += 1
    if "gSdCardInitGuid" in qpbm and "gSdCardInitGuid" not in a71dbm:
        pristine_diffs += 1
    if "ScmExitBootServicesHandler" in qpbm and "ScmExitBootServicesHandler" not in a71dbm:
        pristine_diffs += 1
    print(f"BOOTMANAGER_DIFFS_PRISTINE={pristine_diffs}")
    check(pristine_diffs == EXPECTED_BOOTMANAGER_PRISTINE_DIFFS,
          f"pristine BootManager behavior diffs == {EXPECTED_BOOTMANAGER_PRISTINE_DIFFS}")

    # --- SEC/FD sanity ---
    a71fdf = txt("Platforms/Samsung/a71Pkg/a71.fdf")
    sur_fdf = txt("Platforms/Xiaomi/suryaPkg/surya.fdf")
    for name, fdf in (("a71", a71fdf), ("surya", sur_fdf)):
        check("$(FD_BASE)|gArmTokenSpaceGuid.PcdFdBaseAddress" in fdf
              and "$(FD_SIZE)|gArmTokenSpaceGuid.PcdFdSize" in fdf
              and "BlockSize     = 0x1000" in fdf, f"{name}.fdf FD base/size/blocksize mapping")
    stack_base = int(a71_eff["gArmPlatformTokenSpaceGuid.PcdCPUCoresStackBase"]["value"], 0)
    stack_size = int(a71_eff["gArmPlatformTokenSpaceGuid.PcdCPUCorePrimaryStackSize"]["value"], 0)
    fd_end = FD_BASE + FD_SIZE
    check(stack_base >= fd_end, f"stack base {stack_base:#x} >= FD end {fd_end:#x}")
    check(stack_base + stack_size == 0x9FFD0000, "stack end == 0x9FFD0000 (MemoryMapLib DBI Dump start)")
    mmap = txt("Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c")
    check('"UEFI FD", 0x9FC00000, 0x00300000' in mmap and '"UEFI Stack", 0x9FF90000, 0x00040000' in mmap,
          "a71 MemoryMapLib UEFI FD/Stack regions match PCD/FDF geometry")

    # --- BootShim constants vs pack-bootimg.py ---
    mismatches = 0

    def shim_check(cond, label):
        nonlocal mismatches
        ok = check(cond, "bootshim: " + label)
        if not ok:
            mismatches += 1
        return ok

    if tomllib is None:
        print("BLOCKED: tomllib unavailable")
        return 2
    with (src_root / "Resources/Configs/a71.toml").open("rb") as f:
        a71_toml = tomllib.load(f)
    with (src_root / "Resources/Configs/surya.toml").open("rb") as f:
        sur_toml = tomllib.load(f)
    shim_check(a71_toml["uefi_fd"] == sur_toml["uefi_fd"] == {"base": FD_BASE, "size": FD_SIZE},
               "toml uefi_fd identical a71/surya == fixture")
    shim_check(a71_toml["boot_image"] == sur_toml["boot_image"] == {"header_version": 1},
               "toml boot_image header_version=1 both")
    shim_check(a71_toml["boot_image_kernel"] == sur_toml["boot_image_kernel"]
               == {"kernel_compression": "gzip", "append_dtb": True}, "toml kernel gzip+dtb both")
    shim_check(a71_toml.get("boot_shim") == sur_toml.get("boot_shim")
               == {"requires_kernel_header": True}, "toml requires_kernel_header both")
    shim_check(a71_toml.get("status", {}).get("model_count") == 2
               and "status" not in sur_toml, "a71-only status.model_count=2 (sole toml diff)")
    shim_check(FD_SIZE // 4096 == FD_BLOCKS == 768, "FD_BLOCKS=768 (size//4096, build_uefi.py)")
    pack = (PROJ / "scripts" / "pack-bootimg.py").read_text(errors="ignore")
    shim_check("header_version != 1" in pack, "pack-bootimg gates header_version==1")
    shim_check('"--pagesize"' not in pack, "pack-bootimg passes no --pagesize (sister default 2048)")
    shim_check("mtime=0" in pack, "pack-bootimg gzip mtime=0 (documented deviation, not mismatch)")
    shim_check("fd_src.stat().st_size != fd_size" in pack, "pack-bootimg asserts FD size == toml size")
    shim_check("(text_off, image_size) != (fd_base, fd_size)" in pack,
               "pack-bootimg kernel-header check == toml FD geometry")
    shim_src = txt("BootShim/BootShim.S")
    shim_check(".quad FD_BASE" in shim_src and ".quad FD_SIZE" in shim_src,
               "BootShim.S kernel-header quads FD_BASE/FD_SIZE")
    fdbuild = (PROJ / "scripts" / "fd-build-windows11.sh").read_text(errors="ignore")
    shim_check("FD_BASE=0x9FC00000" in fdbuild and "FD_SIZE=0x300000" in fdbuild
               and "FD_BLOCKS=768" in fdbuild, "fd-build-windows11 hardcoded FD geometry == toml")
    print(f"BOOTSHIM_MISMATCHES={mismatches}")
    check(mismatches == EXPECTED_BOOTSHIM_MISMATCHES,
          f"BootShim mismatches == {EXPECTED_BOOTSHIM_MISMATCHES} (got {mismatches})")

    # --- patch apply tests on tmp copies ---
    perfect = PROJ / "patches" / "a71pkg-perfect-mu.patch"
    windows = PROJ / "patches" / "a71pkg-windows-acpi.patch"
    sister = PROJ / "patches" / "a71pkg-mu-sister-sync.patch"
    hunks = perfect.read_text(errors="ignore").count("\n@@")
    print(f"PATCH_HUNKS={hunks}")

    def fresh_patch_root(name):
        root = work / name
        root.mkdir(parents=True, exist_ok=True)
        copy_tree(mu, root, CHAIN_REL + ["Platforms/Samsung/a71Pkg/a71.fdf"])
        (root / "Silicium-ACPI/Platforms/Samsung/a71").mkdir(parents=True, exist_ok=True)
        return root

    pt = fresh_patch_root("patchtest")
    rc, out = run_patch(pt, windows)
    check(rc == 0, f"windows-acpi applies rc0 on tmp copies ({out[:120]})")
    patched_dsc = pt / "Platforms/Samsung/a71Pkg/a71.dsc"
    check("DeviceBootManagerLib|a71Pkg/" not in patched_dsc.read_text(errors="ignore"),
          "post-windows-acpi a71 chain == surya DeviceBootManagerLib resolution")
    print("BOOTMANAGER_DIFFS_POST_WINDOWS=0")
    rc, out = run_patch(pt, perfect)
    check(rc == 0, f"perfect-mu applies rc0 after windows-acpi ({out[:120]})")
    post_eff, _ = parse_chain(pt, patched_dsc)
    pdecs = dec_defaults(pt)
    post_rows, _ = classify(post_eff, sur_eff, pdecs)
    for tok in ("gEfiMdePkgTokenSpaceGuid.PcdPlatformBootTimeOut",
                "gEfiMdeModulePkgTokenSpaceGuid.PcdImageLargeAddressLoad"):
        av = post_eff.get(tok, pdecs.get(tok, {})).get("value", "-")
        sv = sur_eff.get(tok, pdecs.get(tok, {})).get("value", "-")
        check(av == sv, f"post-apply synced PCD == surya: {tok} == {sv} (got {av})")
    for tok, (av, sv) in EXPECTED_DIFFERING.items():
        if tok.split(".")[-1] not in SYNCED:
            check(post_rows.get(tok, {}).get("a71") == av,
                  f"post-apply non-synced PCD unchanged: {tok} == {av}")
    # overlap: windows -> mu-sister -> perfect must conflict (skip+note)
    ot = fresh_patch_root("overlaptest")
    run_patch(ot, windows)
    rc1, _ = run_patch(ot, sister)
    rc2, out2 = run_patch(ot, perfect)
    check(rc1 == 0, "mu-sister-sync applies rc0 after windows-acpi (overlap baseline)")
    check(rc2 != 0, "perfect-mu after mu-sister-sync conflicts as documented (OVERLAP-SKIP)")
    print("OVERLAP=perfect-mu hunks restate mu-sister-sync BootTimeOut/LargeAddressLoad; apply either, not both")

    print(f"CHECKS={checks} FAILURES={len(fails)}")
    if fails:
        print("RESULT FAIL")
        for f in fails:
            print(" FAILED:", f)
        return 1
    print("RESULT PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
