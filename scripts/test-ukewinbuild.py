#!/usr/bin/env python3
"""UKEWINBUILD harness (stdlib only, host-only, NO Windows build claimed).

Clone mode (tmp/phase-ukewinbuild/uke present): asserts build-system
inventory of drivers/uke-ufs in the port1+port2+wiring tree (build.py
tokens, README toolchain, INF CatalogFile/SUBSYS/REV, PhyCal count,
TLMM stub, common-header include, no .vcxproj/.sln) plus patch-text
branch-conflict tokens (wiring vs gccbcr share index base c3da35b).
Static mode (clone absent, post-cleanup): same token classes asserted
against the 4 patch files + acpi/UKEWINBUILD-AUDIT.md verbatim quotes.
--seed: flips SEC07150->SEC07151 in a tmp INF copy -> inf-subsys FAIL.
"""
import argparse
import pathlib
import re
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "acpi/UKEWINBUILD-AUDIT.md"
PATCHES = {
    "port1": ROOT / "patches/uke-ufs-sm7150-port.patch",
    "port2": ROOT / "patches/uke-ufs-sm7150-port2.patch",
    "wiring": ROOT / "patches/uke-wiring-fix.patch",
    "gccbcr": ROOT / "patches/uke-gccbcr-fix.patch",
}
DEFAULT_UKE = ROOT / "tmp/phase-ukewinbuild/uke"


def read(p):
    return p.read_text(encoding="utf-8", errors="replace") if p.is_file() else ""


def inf_subsys_ok(text):
    return r"ACPI\VEN_QCOM&DEV_24A5&SUBSYS_SEC07150" in text


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--uke", default=None, help="uke clone dir (clone mode)")
    ap.add_argument("--seed", action="store_true",
                    help="flip SEC07150 in a tmp INF copy; expect FAIL")
    args = ap.parse_args()

    uke = pathlib.Path(args.uke) if args.uke else DEFAULT_UKE
    drv = uke / "drivers/uke-ufs"
    clone_mode = (drv / "uke_ufs.inf").is_file()
    mode = "clone" if clone_mode else "static"
    print(f"mode: {mode} (uke={uke if clone_mode else 'absent'})")

    patches = {k: read(p) for k, p in PATCHES.items()}
    audit = read(AUDIT)

    if clone_mode:
        build = read(drv / "build.py")
        readme = read(drv / "README.md")
        inf = read(drv / "uke_ufs.inf")
        hw_h = read(drv / "src/uke_ufs_hw.h")
        hwinit = read(drv / "src/uke_ufs_hwinit.c")
        ufs_h = read(drv / "src/uke_ufs.h")
        tok = {"build.py": build, "README.md": readme, "uke_ufs.inf": inf,
               "acpi/UKEWINBUILD-AUDIT.md": audit}
    else:
        tok = {"build.py": audit, "README.md": audit, "uke_ufs.inf": audit,
               "acpi/UKEWINBUILD-AUDIT.md": audit}

    # --- seed INF text (clone INF, else wiring patch '+' SUBSYS line) ---
    inf_for_subsys = tok["uke_ufs.inf"]
    if args.seed:
        if clone_mode:
            seed_text = inf
        else:
            m = [ln[1:] for ln in patches["wiring"].splitlines()
                 if ln.startswith("+") and "SUBSYS_SEC07150" in ln]
            seed_text = m[0] if m else ""
        seed_dir = ROOT / "tmp/phase-ukewinbuild/seed"
        seed_dir.mkdir(parents=True, exist_ok=True)
        flipped = seed_text.replace("SEC07150", "SEC07151")
        (seed_dir / "uke_ufs.inf").write_text(flipped, encoding="utf-8")
        print(f"seed: wrote flipped tmp INF copy -> {seed_dir / 'uke_ufs.inf'}")
        inf_for_subsys = flipped

    results = []

    def check(name, ok, detail=""):
        results.append((name, bool(ok), detail))
        print(f"{'PASS' if ok else 'FAIL'}  {name}  {detail}")

    proj = []
    if clone_mode:
        proj = [p for p in uke.rglob("*") if p.is_file()
                and p.suffix.lower() in (".vcxproj", ".sln", ".props", ".targets")
                and ".git" not in p.parts]
    check("no-vcxproj-sln",
          (not proj) if clone_mode else ("no .vcxproj" in audit),
          f"clone proj files={len(proj)}" if clone_mode else "audit token")
    check("buildpy-VERSION-10.0.26100.0",
          "VERSION = '10.0.26100.0'" in tok["build.py"])
    check("buildpy-env-UKE_MSVC_DIR+UKE_WDK_ROOT+UKE_SDK_DIR",
          all(t in tok["build.py"] for t in
              ("UKE_MSVC_DIR", "UKE_WDK_ROOT", "UKE_SDK_DIR")))
    check("buildpy-arm64-sources-3",
          all(t in tok["build.py"] for t in
              ("uke_ufs_codec.c", "uke_ufs_hwinit.c", "uke_ufs_storport.c"))
          and ("'storport.lib'" in tok["build.py"]))
    check("buildpy-imports-storport-only",
          "== ['storport.sys']" in tok["build.py"])
    check("buildpy-inf2cat-10_VB_ARM64",
          "/os:10_VB_ARM64" in tok["build.py"] and "uke_ufs.cat" in tok["build.py"])
    check("buildpy-unsigned-no-signtool",
          "'signing': 'unsigned'" in tok["build.py"]
          and "uke_ufs_unsigned.sys" in tok["build.py"]
          and (("signtool" not in tok["build.py"].lower()) if clone_mode
               else ("signtool-invocation: NONE" in audit)))
    check("readme-MSVC-14.51+WDK-10.0.26100+Python3.11",
          all(t in tok["README.md"] for t in
              ("MSVC 14.51", "10.0.26100", "14.51.36231", "Python 3.11+")))
    inf_t = tok["uke_ufs.inf"]
    check("inf-CatalogFile+PnpLockdown-noSignMode",
          "CatalogFile = uke_ufs.cat" in inf_t and "PnpLockdown = 1" in inf_t
          and (("SignMode" not in inf_t and "testsign" not in inf_t.lower())
               if clone_mode else ("SignMode/testsign: absent" in audit)))
    check("inf-subsys-SEC07150", inf_subsys_ok(inf_for_subsys))
    check("inf-plain-QCOM24A5+REV_0001",
          (r"ACPI\QCOM24A5" in inf_t or r"ACPI\QCOM24A5" in patches["wiring"])
          and "&REV_0001" in inf_t)
    check("inf-NTarm64-model",
          "NTarm64.10.0...16299" in inf_t)
    if clone_mode:
        m = re.search(r"UkeUfsSm7150PhyCal\[\] = \{(.*?)\n\};", hwinit, re.S)
        n = m.group(1).count("{") if m else -1
        check("phycal-entries-63", n == 63 and "UkeUfsSm7150PhyPowerUp" in hwinit,
              f"entries={n}")
        check("tlmm119-stub-FALSE",
              "DEVICE_RESET_TLMM_PIN 119u" in hw_h
              and re.search(r"UkeUfsSm7150DeviceResetPulse.*?return FALSE;",
                            hwinit, re.S) is not None)
        check("ice-enable-present", "UkeUfsSm7150IceEnable" in hwinit)
        check("common-header-include",
              "../../common/tier0_hdr/uke_ufs_rpmb_if.h" in ufs_h
              and (uke / "drivers/common/tier0_hdr/uke_ufs_rpmb_if.h").is_file())
        check("wiring-tree-BCR-defines-present",
              "#define UFS_SM7150_GCC_UFS_PHY_BCR_OFF 0x77000u" in hw_h)
    else:
        check("phycal-entries-63", "PhyCal entries: 63" in audit
              and "UkeUfsSm7150PhyCal" in patches["port2"])
        check("tlmm119-stub-FALSE",
              "DEVICE_RESET_TLMM_PIN 119u" in patches["port2"]
              and "return FALSE" in patches["port2"])
        check("ice-enable-present", "UkeUfsSm7150IceEnable" in patches["port2"])
        check("common-header-include",
              "uke_ufs_rpmb_if.h" in audit and "tier0_hdr" in audit)
        check("wiring-tree-BCR-defines-present",
              "#define UFS_SM7150_GCC_UFS_PHY_BCR_OFF 0x77000u" in patches["wiring"])
    check("stack-branch-conflict-tokens",
          "index c3da35b" in patches["wiring"]
          and "index c3da35b" in patches["gccbcr"]
          and "-#define UFS_SM7150_GCC_UFS_PHY_BCR_OFF 0x77000u" in patches["gccbcr"]
          and "UKEFIX NEGATIVE" in patches["wiring"],
          "both patches share base c3da35b; gccbcr removes define wiring keeps")
    check("patches-no-new-files",
          all("new file mode" not in t for t in patches.values()))
    port2_files = sorted(re.findall(r"^\+\+\+ b/(.+)$", patches["port2"], re.M))
    check("port2-file-list-no-added-files",
          port2_files == ["drivers/uke-ufs/src/uke_ufs_hw.h",
                          "drivers/uke-ufs/src/uke_ufs_hwinit.c",
                          "drivers/uke-ufs/uke_ufs.inf"],
          f"port2 targets={port2_files}")

    if args.seed:
        seed_dir = ROOT / "tmp/phase-ukewinbuild/seed"
        if seed_dir.is_dir():
            shutil.rmtree(seed_dir)
        print("seed: tmp INF copy removed")

    fails = [r for r in results if not r[1]]
    print(f"RESULT {'PASS' if not fails else 'FAIL'} "
          f"{len(results) - len(fails)}/{len(results)} mode={mode}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
