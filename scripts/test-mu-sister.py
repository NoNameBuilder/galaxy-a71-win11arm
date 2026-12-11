#!/usr/bin/env python3
"""Mu-Silicium sister-diff harness (host-only, stdlib).

Copies pristine sister + a71Pkg files from the Mu tree into
tmp/phase-musister/harness-tree/, parses .dsc/.fdf/.toml entries,
applies patches/a71pkg-mu-sister-sync.patch on the tmp copy, and
asserts: (a) patch brings the 2 Darwin-only PCD overrides to sister
values, cleanly; (b) FD size math (3145728 B) consistent across
surya/phoenix/a71 configs + FDF; (c) every bootimg packing param in
the embedded traced table is present in acpi/MU-SISTER-AUDIT.md and
matches the parsed mkbootimg.py/toml source copies.

--seed mutates the FD size constant in the tmp a71.toml copy
(a71.dsc carries no FD_SIZE literal; the toml is the FD constant
source build_uefi.py feeds to the DSC build) -> expected FAIL.

Exit: 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import re
import shutil
import subprocess
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PATCH = ROOT / "patches/a71pkg-mu-sister-sync.patch"
AUDIT = ROOT / "acpi/MU-SISTER-AUDIT.md"
WORK = ROOT / "tmp/phase-musister/harness-tree"

FILES = [
    "Platforms/Samsung/a71Pkg/a71.dsc",
    "Platforms/Samsung/a71Pkg/a71.fdf",
    "Platforms/Samsung/a71Pkg/Include/DXE.inc",
    "Platforms/Samsung/a52qPkg/a52q.dsc",
    "Platforms/Samsung/a52qPkg/a52q.fdf",
    "Platforms/Xiaomi/suryaPkg/surya.dsc",
    "Platforms/Xiaomi/suryaPkg/surya.fdf",
    "Platforms/Xiaomi/suryaPkg/Include/DXE.inc",
    "Platforms/Xiaomi/phoenixPkg/phoenix.dsc",
    "Platforms/Xiaomi/phoenixPkg/phoenix.fdf",
    "Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc",
    "Mu_Basecore/MdeModulePkg/MdeModulePkg.dec",
    "Resources/Configs/surya.toml",
    "Resources/Configs/phoenix.toml",
    "Resources/Configs/a52q.toml",
    "Resources/Configs/a71.toml",
    "Resources/Scripts/mkbootimg.py",
    "build_uefi.py",
]

# Embedded traced packing table: (token that must appear in audit, check-id)
PACKING_TOKENS = [
    "--header_version 1", "pagesize = 2048", "--base 0x10000000",
    "--kernel_offset 0x00008000", "0x10008000", "--ramdisk_offset 0x01000000",
    "--tags_offset 0x00000100", "--dtb_offset 0x01f00000",
    "os_version = 0", "os_patch_level = 0",
    "Resources/ramdisk", "dummy", 'kernel_compression = "gzip"',
    "append_dtb = true", "FD_BASE = 0x9FC00000", "FD_SIZE = 0x300000",
    "FD_BLOCKS = 768", "3145728", "ANDROID!", "1648",
    "Mu-a71-<DEVICE_MODEL>.img", "Resources/Scripts/mkbootimg.py",
    "build_uefi.py", "BootShim.bin", "Resources/DTBs/a71.dtb",
]

results = []


def check(name, ok, detail=""):
    results.append((name, bool(ok), detail))
    print(f"{'PASS' if ok else 'FAIL'} {name}" + (f" :: {detail}" if detail and not ok else ""))


def active_pcds(text):
    """TokenSpace.PcdName|value for non-comment lines."""
    out = {}
    for line in text.splitlines():
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        m = re.search(r"(g\w+TokenSpaceGuid\.Pcd\w+)\|([^\s#]+)", s)
        if m:
            out[m.group(1).split(".")[-1]] = m.group(2)
    return out


def active_infs(text):
    return [l.strip()[4:].strip() for l in text.splitlines()
            if l.strip().startswith("INF ")]


def main():
    seed = "--seed" in sys.argv
    src = None
    for a in sys.argv:
        if a.startswith("--src="):
            src = Path(a[6:])
    if src is None:
        src = Path("/home/signalss/a71/uefi")
    if not (src / "Platforms/Samsung/a71Pkg/a71.dsc").is_file():
        print(f"BLOCKED Mu tree not found at {src}")
        return 2
    if not PATCH.is_file() or not AUDIT.is_file():
        print("BLOCKED patch/audit missing")
        return 2
    if shutil.which("patch") is None:
        print("BLOCKED patch(1) not found")
        return 2

    # Fresh tmp copies (scratch only; guard target).
    if WORK.name != "harness-tree" or "phase-musister" not in str(WORK):
        print("BLOCKED unsafe WORK path")
        return 2
    shutil.rmtree(WORK, ignore_errors=True)
    for rel in FILES:
        dst = WORK / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src / rel, dst)

    if seed:
        toml_p = WORK / "Resources/Configs/a71.toml"
        t = toml_p.read_text()
        assert "0x300000" in t
        toml_p.write_text(t.replace("0x300000", "0x200000", 1))
        print("SEED applied: tmp a71.toml size 0x300000 -> 0x200000")

    def rd(rel):
        return (WORK / rel).read_text(errors="ignore")

    a71_dsc = rd("Platforms/Samsung/a71Pkg/a71.dsc")
    surya_dsc = rd("Platforms/Xiaomi/suryaPkg/surya.dsc")
    a52q_dsc = rd("Platforms/Samsung/a52qPkg/a52q.dsc")
    phoenix_dsc = rd("Platforms/Xiaomi/phoenixPkg/phoenix.dsc")
    silicium_inc = rd("Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc")
    dec = rd("Mu_Basecore/MdeModulePkg/MdeModulePkg.dec")
    a71 = active_pcds(a71_dsc)

    # --- preconditions: pristine a71 carries the Darwin overrides ---
    check("pre: a71 PcdPlatformBootTimeOut|0",
          a71.get("PcdPlatformBootTimeOut") == "0")
    check("pre: a71 PcdImageLargeAddressLoad|FALSE",
          a71.get("PcdImageLargeAddressLoad") == "FALSE")
    # --- sister effective values ---
    sil = active_pcds(silicium_inc)
    check("sister: SiliciumPkg.dsc.inc PcdPlatformBootTimeOut|3",
          sil.get("PcdPlatformBootTimeOut") == "3")
    for nm, txt in (("surya", surya_dsc), ("a52q", a52q_dsc), ("phoenix", phoenix_dsc)):
        p = active_pcds(txt)
        check(f"sister: {nm} no BootTimeOut override",
              "PcdPlatformBootTimeOut" not in p)
        check(f"sister: {nm} no ImageLargeAddressLoad override",
              "PcdImageLargeAddressLoad" not in p)
    m = re.search(r"PcdImageLargeAddressLoad\|(\w+)\|BOOLEAN", dec)
    check("sister: MdeModulePkg.dec PcdImageLargeAddressLoad|TRUE",
          bool(m) and m.group(1) == "TRUE")
    check("sister: surya USE_CUSTOM_DISPLAY_DRIVER=1 matches a71",
          "USE_CUSTOM_DISPLAY_DRIVER      = 1" in surya_dsc
          and "USE_CUSTOM_DISPLAY_DRIVER      = 1" in a71_dsc)

    # --- FD math from toml copies + FDF ---
    cfgs = {}
    for nm in ("surya", "phoenix", "a71", "a52q"):
        with open(WORK / f"Resources/Configs/{nm}.toml", "rb") as f:
            cfgs[nm] = tomllib.load(f)
    for nm in ("surya", "phoenix", "a71"):
        fd = cfgs[nm]["uefi_fd"]
        check(f"FD: {nm} base 0x9FC00000 size 0x300000 blocks 768",
              fd["base"] == 0x9FC00000 and fd["size"] == 0x300000
              and fd["size"] // 4096 == 768 and 768 * 4096 == 3145728)
    fd52 = cfgs["a52q"]["uefi_fd"]
    check("FD: a52q differs (0x9FD00000/0x200000), not synced",
          fd52["base"] == 0x9FD00000 and fd52["size"] == 0x200000)
    for nm, rel in (("a71", "Platforms/Samsung/a71Pkg/a71.fdf"),
                    ("surya", "Platforms/Xiaomi/suryaPkg/surya.fdf")):
        fdf = rd(rel)
        check(f"FD: {nm} FDF Base/Size/BlockSize symbolic",
              "$(FD_BASE)|gArmTokenSpaceGuid.PcdFdBaseAddress" in fdf
              and "$(FD_SIZE)|gArmTokenSpaceGuid.PcdFdSize" in fdf
              and "BlockSize     = 0x1000" in fdf
              and "NumBlocks     = $(FD_BLOCKS)" in fdf)
    check("FD: 3145728 == 768*0x1000",
          768 * 0x1000 == 3145728 == 0x300000)

    # --- DXE list sanity (parsed, rejected-sync items stay as-is) ---
    surya_dxe = rd("Platforms/Xiaomi/suryaPkg/Include/DXE.inc")
    a71_dxe = rd("Platforms/Samsung/a71Pkg/Include/DXE.inc")
    check("DXE: surya DisplayReEnabler listed, PILDxe commented (facts)",
          any("DisplayReEnablerDxe" in x for x in active_infs(surya_dxe))
          and not any("PILDxe" in x for x in active_infs(surya_dxe)))
    check("DXE: a71 PILDxe active (kept, a52q counter-evidence)",
          any("PILDxe" in x for x in active_infs(a71_dxe)))
    check("DXE: a71 A71KeysDxe active (kept)",
          any("A71KeysDxe" in x for x in active_infs(a71_dxe)))

    # --- apply patch on tmp copies (clean) ---
    r = subprocess.run(["patch", "--batch", "-p1", "-d", str(WORK),
                        "-i", str(PATCH)], capture_output=True, text=True)
    check("patch applies clean on pristine tmp copy", r.returncode == 0,
          r.stdout + r.stderr)
    rej = list(WORK.rglob("*.rej"))
    check("patch produces no .rej", not rej, str(rej))
    patched = active_pcds(rd("Platforms/Samsung/a71Pkg/a71.dsc"))
    check("post: BootTimeOut override gone (effective = sister 3)",
          "PcdPlatformBootTimeOut" not in patched)
    check("post: ImageLargeAddressLoad override gone (effective = TRUE)",
          "PcdImageLargeAddressLoad" not in patched)
    # --- protected a71 items untouched by this patch ---
    check("post: video pins 4096/1080 kept",
          patched.get("PcdVideoHorizontalResolution") == "4096"
          and patched.get("PcdVideoVerticalResolution") == "1080")
    check("post: SOC_TYPE 0 kept", "SOC_TYPE                       = 0" in a71_dsc
          and "SOC_TYPE                       = 0" in rd("Platforms/Samsung/a71Pkg/a71.dsc"))
    patch_text = PATCH.read_text()
    check("patch: no HakiShim/AcpiTables hunks (existing patch owns those)",
          "HakiShim.inf" not in patch_text and "AcpiTables" not in patch_text)
    check("patch: only a71.dsc touched",
          patch_text.count("--- a/") == 1 and "a71Pkg/a71.dsc" in patch_text)

    # --- packing table: audit contains each token; sources match ---
    audit = AUDIT.read_text(errors="ignore")
    for tok in PACKING_TOKENS:
        check(f"audit contains packing token {tok!r}", tok in audit)
    mk = rd("Resources/Scripts/mkbootimg.py")

    def mkdefault(opt, expect):
        m2 = re.search(re.escape(opt) + r"[^)]*?default=([^\s,)]+)", mk, re.S)
        return bool(m2) and m2.group(1) == expect

    check("src: mkbootimg --base default 0x10000000",
          mkdefault("--base", "0x10000000"))
    check("src: mkbootimg --kernel_offset default 0x00008000",
          mkdefault("--kernel_offset", "0x00008000"))
    check("src: mkbootimg --ramdisk_offset default 0x01000000",
          mkdefault("--ramdisk_offset", "0x01000000"))
    check("src: mkbootimg --tags_offset default 0x00000100",
          mkdefault("--tags_offset", "0x00000100"))
    check("src: mkbootimg --dtb_offset default 0x01f00000",
          mkdefault("--dtb_offset", "0x01f00000"))
    check("src: mkbootimg --os_version/--os_patch_level defaults 0",
          mkdefault("--os_version", "0") and mkdefault("--os_patch_level", "0"))
    check("src: mkbootimg --pagesize default 2048",
          bool(re.search(r"'--pagesize'.*?default=2048", mk, re.S)))
    check("src: mkbootimg BOOT_IMAGE_HEADER_V1_SIZE=1648, magic ANDROID!",
          "BOOT_IMAGE_HEADER_V1_SIZE = 1648" in mk and "BOOT_MAGIC = 'ANDROID!'" in mk)
    for nm in ("surya", "a71"):
        c = cfgs[nm]
        check(f"src: {nm}.toml header_version=1 gzip append_dtb",
              c["boot_image"]["header_version"] == 1
              and c["boot_image_kernel"]["kernel_compression"] == "gzip"
              and c["boot_image_kernel"]["append_dtb"] is True)
    bu = rd("build_uefi.py")
    check("src: build_uefi.py concat BootShim.bin+FD, gzip, +dtb, mkbootimg",
          "boot_shim_payload.read_bytes () + uefi_fd.read_bytes ()" in bu
          and '"--ramdisk",    "Resources/ramdisk"' in bu
          and 'f"Mu-{ctx.device}-{ctx.device_model}.img"' in bu)

    fails = [r for r in results if not r[1]]
    print(f"RESULT {'PASS' if not fails else 'FAIL'}: "
          f"{len(results) - len(fails)}/{len(results)} pass"
          + (f", failed: {[f[0] for f in fails]}" if fails else ""))
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
