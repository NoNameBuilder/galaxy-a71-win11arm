#!/usr/bin/env python3
"""UKESTAGE harness (stdlib only).

Normal: staging README tokens + vendor layout asserts + discovery
quotes in stage-drivers/wim-stage + ukefix patch tokens + audit
tokens. PASS post-cleanup (no scratch required).
--seed: tmp copy of staging txt with subdir token uke_ufs->uke_wrong;
token check must FAIL (exit 1). Seed copy removed by harness.
"""
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-ukestage"
STAGING = ROOT / "vendor/drivers/uke_ufs/README-STAGING.txt"
VENDOR = ROOT / "vendor/drivers"
AUDIT = ROOT / "acpi/UKESTAGE-AUDIT.md"
PATCH = ROOT / "patches/stage-drivers-ukefix.patch"
SD = ROOT / "scripts/stage-drivers.py"
WS = ROOT / "scripts/wim-stage.py"

STAGING_TOKENS = ("vendor/drivers/uke_ufs/", "uke_ufs.sys", "uke_ufs.inf",
                  "uke_ufs.cat", "land here after Windows build",
                  "Do not edit other vendor content")
failures = []


def check(name, ok):
    print(("PASS " if ok else "FAIL ") + name)
    if not ok:
        failures.append(name)
    return ok


def staging_ok(text):
    return all(t in text for t in STAGING_TOKENS)


def main():
    seed = "--seed" in sys.argv
    print(f"mode={'seed' if seed else 'normal'}")
    base = STAGING.read_text(errors="ignore") if STAGING.is_file() else ""
    if seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        tmp = SCRATCH / "seed-README-STAGING.txt"
        seeded = base.replace("uke_ufs", "uke_wrong")
        check("seed rename applied (uke_ufs->uke_wrong)", seeded != base)
        tmp.write_text(seeded)
        check("seeded staging tokens must pass (expect FAIL)",
              staging_ok(tmp.read_text(errors="ignore")) if tmp.is_file() else False)
        tmp.unlink(missing_ok=True)
        print("failures:", len(failures))
        return 1 if failures else 0

    check("staging txt exists", STAGING.is_file())
    check("staging txt tokens", staging_ok(base))
    # vendor layout
    check("vendor/drivers exists", VENDOR.is_dir())
    for d in ("Drivers", "Extensions", "Libraries", "ProvisioningPkgs",
              "Services", "Settings", "uke_ufs"):
        check(f"vendor top dir {d}/", (VENDOR / d).is_dir())
    check("no Storage/ (superseded proposal)",
          not (VENDOR / "Storage").exists())
    uke_dirs = [p for p in VENDOR.rglob("*") if p.is_dir() and p.name == "uke_ufs"]
    check("uke_ufs sole dir, top-level",
          len(uke_dirs) == 1 and uke_dirs[0] == VENDOR / "uke_ufs")
    contents = sorted(p.name for p in (VENDOR / "uke_ufs").iterdir()) \
        if (VENDOR / "uke_ufs").is_dir() else []
    check("uke_ufs placeholder holds only README-STAGING.txt",
          contents == ["README-STAGING.txt"])
    total_inf = sum(1 for p in VENDOR.rglob("*")
                    if p.is_file() and p.suffix.lower() == ".inf")
    check("vendor recursive INF total >=109 (109 BSP + 0 placeholder)",
          total_inf >= 109)
    # discovery quotes
    sd = SD.read_text(errors="ignore") if SD.is_file() else ""
    check("stage-drivers scan_infs rglob suffix.lower",
          "tree.rglob" in sd and 'p.suffix.lower() == ".inf"' in sd)
    check("stage-drivers tas allowlist present (live)",
          "tas256X_win/tas256X_win.inf" in sd)
    ws = WS.read_text(errors="ignore") if WS.is_file() else ""
    check("wim-stage inject rglob + direct iterdir .inf test",
          "drivers.rglob" in ws and "d.iterdir()" in ws
          and 'p.suffix.lower() == ".inf"' in ws)
    check("wim-stage no SUBSYS/HID parsing", "SUBSYS" not in ws)
    # patch + audit
    check("ukefix patch exists", PATCH.is_file())
    pt = PATCH.read_text(errors="ignore") if PATCH.is_file() else ""
    check("patch adds uke exact path", "uke_ufs/uke_ufs.inf" in pt)
    check("patch retains tas path + EXTRA logic",
          "tas256X_win/tas256X_win.inf" in pt and "EXTRA" in pt)
    audit = AUDIT.read_text(errors="ignore") if AUDIT.is_file() else ""
    for tok in ("vendor/drivers/uke_ufs/", "QCOM24A5", "uke_ufs.cat",
                "EXTRA uke_ufs/uke_ufs.inf", "INJECT pkg=uke_ufs",
                "Storage/UKEUFS"):
        check(f"audit token {tok!r}", tok in audit)
    # in-memory seed detector
    flipped = base.replace("uke_ufs", "uke_wrong")
    if flipped != base:
        check("seed detector (subdir rename fails tokens)",
              not staging_ok(flipped))
    print("failures:", len(failures))
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
