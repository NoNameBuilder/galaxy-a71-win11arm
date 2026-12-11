#!/usr/bin/env python3
"""UKEREBASE harness (stdlib only, host-only, NO Windows build claimed).

Clone mode (patched tree at tmp/phase-ukerebase/uke[.2] or --uke DIR,
stack port1->port2->wiring->gccbcr-fix2 already applied): asserts
BCR/GDSC defines absent, INF SUBSYS_SEC07150 present, wiring TLMM/INF
retained, fix2 targets hw.h only and deletes both defines.
Static mode (clone deleted, post-cleanup): same classes asserted
against patch files + acpi/UKEREBASE-AUDIT.md.
--seed: restores a deleted BCR define (0x77000u) in a tmp patched-tree
copy -> defines-absent FAIL, exit 1; seed copy removed by harness.
"""
import argparse
import pathlib
import re
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "acpi/UKEREBASE-AUDIT.md"
PATCHES = {
    "port1": ROOT / "patches/uke-ufs-sm7150-port.patch",
    "port2": ROOT / "patches/uke-ufs-sm7150-port2.patch",
    "wiring": ROOT / "patches/uke-wiring-fix.patch",
    "gccbcr": ROOT / "patches/uke-gccbcr-fix.patch",
    "fix2": ROOT / "patches/uke-gccbcr-fix2.patch",
    "buildfix": ROOT / "patches/uke-buildfix.patch",
}
SEED_DIR = ROOT / "tmp/phase-ukerebase/seed"


def read(p):
    return p.read_text(encoding="utf-8", errors="replace") if p.is_file() else ""


def defines_present(text):
    return re.findall(r"^#define\s+UFS_SM7150_GCC_UFS_PHY_(?:BCR|GDSC)_OFF", text, re.M)


def cleanup_seed():
    if SEED_DIR.is_dir():
        shutil.rmtree(SEED_DIR)
        print(f"seed: tmp copy removed -> {SEED_DIR}")
    try:
        SEED_DIR.parent.rmdir()
    except OSError:
        pass


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--uke", default=None, help="patched uke clone dir")
    ap.add_argument("--seed", action="store_true",
                    help="restore deleted BCR define in tmp copy; expect FAIL")
    args = ap.parse_args()

    uke = None
    if args.uke:
        cand = pathlib.Path(args.uke)
        uke = cand if (cand / "drivers/uke-ufs/src/uke_ufs_hw.h").is_file() else None
    else:
        for name in ("uke", "uke2"):
            cand = ROOT / f"tmp/phase-ukerebase/{name}"
            if (cand / "drivers/uke-ufs/src/uke_ufs_hw.h").is_file():
                uke = cand
                break
    clone_mode = uke is not None
    mode = "clone" if clone_mode else "static"
    print(f"mode: {mode} (uke={uke if clone_mode else 'absent'})")

    patches = {k: read(p) for k, p in PATCHES.items()}
    audit = read(AUDIT)

    hw_h = read(uke / "drivers/uke-ufs/src/uke_ufs_hw.h") if clone_mode else ""
    hwinit = read(uke / "drivers/uke-ufs/src/uke_ufs_hwinit.c") if clone_mode else ""
    inf = read(uke / "drivers/uke-ufs/uke_ufs.inf") if clone_mode else ""
    fix2 = patches["fix2"]

    if args.seed:
        SEED_DIR.mkdir(parents=True, exist_ok=True)
        if clone_mode:
            flipped = hw_h + "\n#define UFS_SM7150_GCC_UFS_PHY_BCR_OFF 0x77000u /* SEED restored */\n"
            (SEED_DIR / "uke_ufs_hw.h").write_text(flipped, encoding="utf-8")
            print(f"seed: restored BCR define in tmp copy -> {SEED_DIR / 'uke_ufs_hw.h'}")
            hw_h = flipped
        else:
            flipped = fix2 + "\n+#define UFS_SM7150_GCC_UFS_PHY_BCR_OFF 0x77000u /* SEED restored */\n"
            (SEED_DIR / "uke-gccbcr-fix2-seed.patch").write_text(flipped, encoding="utf-8")
            print(f"seed: restored BCR define in tmp patch copy -> {SEED_DIR}")
            fix2 = flipped

    results = []

    def check(name, ok, detail=""):
        results.append((name, bool(ok)))
        print(f"{'PASS' if ok else 'FAIL'}  {name}  {detail}".rstrip())

    # defines absent: live tree text, else fix2 patch deletes + adds none
    if clone_mode:
        check("defines-absent", defines_present(hw_h) == []
              and "0x77000u" not in hw_h and "0x77004u" not in hw_h,
              f"found={defines_present(hw_h)}")
        check("verdict-B-token-hw.h", "GCCBCR verdict B" in hw_h and "UKEREBASE" in hw_h)
    else:
        check("defines-absent",
              "-#define UFS_SM7150_GCC_UFS_PHY_BCR_OFF 0x77000u" in fix2
              and "-#define UFS_SM7150_GCC_UFS_PHY_GDSC_OFF 0x77004u" in fix2
              and not re.search(r"^\+#define\s+UFS_SM7150_GCC_UFS_PHY_(?:BCR|GDSC)_OFF", fix2, re.M))
    check("fix2-deletes-both-defines",
          "-#define UFS_SM7150_GCC_UFS_PHY_BCR_OFF 0x77000u" in patches["fix2"]
          and "-#define UFS_SM7150_GCC_UFS_PHY_GDSC_OFF 0x77004u" in patches["fix2"]
          and not re.search(r"^\+#define\s+\w*(?:BCR|GDSC)\w*", patches["fix2"], re.M))
    targets = sorted(re.findall(r"^diff --git a/(.+?) b/", patches["fix2"], re.M))
    check("fix2-targets-hw.h-only",
          targets == ["drivers/uke-ufs/src/uke_ufs_hw.h"], f"targets={targets}")
    check("fix2-index-rebased-on-wiring",
          "index 887eece.." in patches["fix2"]
          and "index c3da35b..887eece" in patches["wiring"]
          and "index c3da35b..7634642" in patches["gccbcr"],
          "wiring blob 887eece is fix2 base; old gccbcr base c3da35b")
    check("old-gccbcr-patch-intact",
          "-#define UFS_SM7150_GCC_UFS_PHY_BCR_OFF 0x77000u" in patches["gccbcr"]
          and "GCCBCR verdict B" in patches["gccbcr"])

    if clone_mode:
        check("inf-subsys-SEC07150",
              r"ACPI\VEN_QCOM&DEV_24A5&SUBSYS_SEC07150" in inf)
        check("inf-plain+REV_0001",
              r"ACPI\QCOM24A5" in inf and "&REV_0001" in inf)
        check("wiring-tlmm-negative-retained",
              "UKEFIX NEGATIVE: merged7" in hw_h
              and "#define UFS_SM7150_DEVICE_RESET_TLMM_PIN 119u" in hw_h)
        check("tlmm119-stub-FALSE",
              re.search(r"UkeUfsSm7150DeviceResetPulse.*?return FALSE;", hwinit, re.S) is not None)
        m = re.search(r"UkeUfsSm7150PhyCal\[\] = \{(.*?)\n\};", hwinit, re.S)
        n = m.group(1).count("{") if m else -1
        check("phycal-entries-63", n == 63 and "UkeUfsSm7150PhyPowerUp" in hwinit, f"entries={n}")
    else:
        check("inf-subsys-SEC07150",
              r"+%UkeUfs.DeviceDesc% = UkeUfs_Inst, ACPI\VEN_QCOM&DEV_24A5&SUBSYS_SEC07150" in patches["wiring"])
        check("inf-plain+REV_0001",
              "&REV_0001" in patches["wiring"] and r"ACPI\QCOM24A5" in patches["wiring"])
        check("wiring-tlmm-negative-retained",
              "UKEFIX NEGATIVE: merged7" in patches["wiring"])
        check("tlmm119-stub-FALSE",
              "DEVICE_RESET_TLMM_PIN 119u" in patches["port2"]
              and "return FALSE" in patches["wiring"])
        check("phycal-entries-63", "UkeUfsSm7150PhyCal" in patches["port2"]
              and "63" in audit)

    check("audit-supersession+canonical-stack",
          "uke-gccbcr-fix2.patch supersedes" in audit
          and "port1 -> port2 -> wiring -> gccbcr-fix2" in audit
          and "hw.h:121" in audit)
    check("buildfix-excluded-negative",
          "NEGATIVE" in patches["buildfix"] and "no diff" in patches["buildfix"].lower()
          and "uke-buildfix.patch excluded" in audit)
    check("conflict-cause-tokens",
          "index c3da35b" in patches["wiring"] and "index c3da35b" in patches["gccbcr"]
          and "UKEFIX NEGATIVE" in patches["wiring"])

    if args.seed:
        cleanup_seed()

    fails = [r for r in results if not r[1]]
    print(f"RESULT {'PASS' if not fails else 'FAIL'} "
          f"{len(results) - len(fails)}/{len(results)} mode={mode}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
