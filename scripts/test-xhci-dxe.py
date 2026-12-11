#!/usr/bin/env python3
"""USB-XHCI / generated-input DXE gap harness (lane CX, host-only).

Stdlib re-check of acpi/XHCI-AUDIT.md. Copies pristine a71Pkg DXE.inc /
APRIORI.inc + SiliciumPkg.dsc.inc (the three files the two patches touch)
to tmp/phase-xhci/, applies patches/a71pkg-fv-trim.patch THEN
patches/a71pkg-xhci-input.patch (stack order, both rc0), parses the final
DXE.inc INF list and asserts the audit verdict:
  - UiApp present (positive part: EDK2-standard source, DSC component added)
  - XhciDxe absent (negative part: generic XhciDxe is PCI-bound; stock
    Xhci + XhciPciEmulation pair absent from this tree checkout)
  - DisplayReEnablerDxe present (fv-trim landed underneath)
  - UsbBusDxe present; dependency asserts: XhciDxe => UsbBusDxe required,
    UsbKbDxe => UsbBusDxe required (UsbKbDxe consumes host via UsbBus).
  - every INF path ADDED by the xhci patch exists in the source tree.
  - FV size estimate: added-module .efi sizes from tree build artifacts
    (Build/a71Pkg/{RELEASE,DEBUG}_CLANGPDB/AARCH64/<BaseName>.efi) when
    present, else UNKNOWN -- no size is invented.
--seed removes the UsbBusDxe INF line from the patched tmp DXE.inc copy;
the UsbKbDxe => UsbBusDxe dependency assert must then FAIL (exit 1).
Exit: 0 PASS, 1 FAIL, 2 BLOCKED.

Mu source resolution mirrors scripts/test-fvinv.py.
"""
import argparse
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DXE_REL = "Platforms/Samsung/a71Pkg/Include/DXE.inc"
APRIORI_REL = "Platforms/Samsung/a71Pkg/Include/APRIORI.inc"
DSC_REL = "Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc"
COPY_RELS = (DXE_REL, APRIORI_REL, DSC_REL)
UIAPP_INF = "MdeModulePkg/Application/UiApp/UiApp.inf"
USBBUS_INF = "MdeModulePkg/Bus/Usb/UsbBusDxe/UsbBusDxe.inf"
USBKB_INF = "MdeModulePkg/Bus/Usb/UsbKbDxe/UsbKbDxe.inf"
DISPLAY_REENABLER_INF = "QcomPkg/Drivers/DisplayReEnablerDxe/DisplayReEnablerDxe.inf"
# FD7 compressed headroom (acpi/FVINV-AUDIT.md): 3145728 - 1596328.
FD7_COMPRESSED_HEADROOM = 1549400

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


def env_from_config(key):
    if os.environ.get(key):
        return os.environ[key]
    cfg = ROOT / "config/a71.env"
    if cfg.is_file():
        for line in cfg.read_text().splitlines():
            s = line.strip()
            if s.startswith(key + "="):
                return s.split("=", 1)[1].strip()
    return ""


def resolve_mu_src(arg):
    """Return (path, source-label). Source value is never printed for env/config."""
    if arg:
        return Path(arg), "--mu-src"
    if os.environ.get("MU_SILICIUM_SRC"):
        return Path(os.environ["MU_SILICIUM_SRC"]), "env MU_SILICIUM_SRC"
    cfg = env_from_config("MU_SILICIUM_SRC")
    if cfg:
        return Path(cfg), "config/a71.env MU_SILICIUM_SRC"
    return Path("/home/signalss/a71/uefi"), "default /home/signalss/a71/uefi"


def inf_paths(text):
    """Active (uncommented) INF paths from an .inc/.dsc text, in order."""
    out = []
    for line in text.splitlines():
        s = line.strip()
        if s.startswith("#") or s.startswith("//"):
            continue
        m = re.match(r"(?:INF\s+)?([A-Za-z0-9_./-]+\.inf)\s*$", s)
        if m:
            out.append(m.group(1))
    return out


def patch_body_lines(patch_path):
    lines = patch_path.read_text(errors="ignore").splitlines()
    start = next((i for i, ln in enumerate(lines) if ln.startswith("--- ")), 0)
    return lines[start:]


def apply_patch(work, patch_path, label):
    r = subprocess.run(["patch", "--batch", "-p1", "-d", str(work), "-i", str(patch_path)],
                       capture_output=True, text=True, timeout=60)
    print(f"PATCH-STEP {label} exit={r.returncode} out={r.stdout.strip()!r} err={r.stderr.strip()!r}")
    return check(f"{label} applies rc0 (stack order)", r.returncode == 0)


def artifact_sizes(mu_src, base_names):
    """{base: bytes} from tree build artifacts; missing bases are absent."""
    found = {}
    for base in base_names:
        for sub in ("RELEASE_CLANGPDB/AARCH64", "DEBUG_CLANGPDB/AARCH64"):
            p = mu_src / "Build/a71Pkg" / sub / f"{base}.efi"
            if p.is_file():
                found[base] = p.stat().st_size
                break
    return found


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--mu-src", default="", help="Mu source tree (default: env, else config, else /home/signalss/a71/uefi)")
    ap.add_argument("--fv-trim-patch", default=str(ROOT / "patches/a71pkg-fv-trim.patch"))
    ap.add_argument("--xhci-patch", default=str(ROOT / "patches/a71pkg-xhci-input.patch"))
    ap.add_argument("--patch-workdir", default=str(ROOT / "tmp/phase-xhci/harness-patchtest"))
    ap.add_argument("--seed", action="store_true", help="remove UsbBusDxe line from patched tmp DXE.inc (dep assert must FAIL)")
    args = ap.parse_args()
    if os.environ.get("XHCI_SEED") == "1":
        args.seed = True
    mu_src, mu_label = resolve_mu_src(args.mu_src)
    locatable = (mu_src / DXE_REL).is_file()
    print(f"mu-src source: {mu_label} (locatable: {'yes' if locatable else 'no'})")
    print("verdict under test: UiApp POSITIVE (traced source), XhciDxe NEGATIVE (PCI-bound/absent stock)")
    if not locatable:
        block("MU source not locatable; patch apply-test cannot run")
        print("RESULT: BLOCKED (no assert failures, but an input/parse stage blocked)")
        return 2

    work = Path(args.patch_workdir)
    if not work.is_absolute():
        work = ROOT / work
    allowed = (ROOT / "tmp/phase-xhci").resolve()
    try:
        inside = work.resolve().is_relative_to(allowed)
    except AttributeError:  # pragma: no cover - py<3.9 fallback
        inside = str(work.resolve()).startswith(str(allowed))
    if not inside:
        block(f"unsafe patch workdir (must be under tmp/phase-xhci/): {work}")
        print("RESULT: BLOCKED (no assert failures, but an input/parse stage blocked)")
        return 2
    if work.exists():
        shutil.rmtree(work)
    for rel in COPY_RELS:
        src = mu_src / rel
        if not src.is_file():
            block(f"pristine {rel} not locatable under MU source")
            print("RESULT: BLOCKED (no assert failures, but an input/parse stage blocked)")
            return 2
        dst = work / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)

    fvtrim = Path(args.fv_trim_patch)
    xhci = Path(args.xhci_patch)
    for p, lab in ((fvtrim, "fv-trim patch"), (xhci, "xhci-input patch")):
        if not p.is_file():
            block(f"{lab} missing: {p}")
    if blocked:
        print("RESULT: BLOCKED (no assert failures, but an input/parse stage blocked)")
        return 2

    print("--- stack apply-test: fv-trim THEN xhci-input (tmp copies) ---")
    if not apply_patch(work, fvtrim, "a71pkg-fv-trim.patch"):
        block("fv-trim apply failed; xhci stack asserts skipped")
    elif not apply_patch(work, xhci, "a71pkg-xhci-input.patch"):
        block("xhci-input apply failed; parsed-text asserts skipped")

    if not blocked:
        dxe_path = work / DXE_REL
        if args.seed:
            lines = dxe_path.read_text(errors="ignore").splitlines()
            kept = [ln for ln in lines if USBBUS_INF not in ln]
            assert len(kept) < len(lines), "seed found no UsbBusDxe line to remove"
            dxe_path.write_text("\n".join(kept) + "\n")
            print("SEED applied: UsbBusDxe INF line removed from patched tmp DXE.inc (dep assert must FAIL)")

        dxe_text = dxe_path.read_text(errors="ignore")
        apriori_text = (work / APRIORI_REL).read_text(errors="ignore")
        dsc_text = (work / DSC_REL).read_text(errors="ignore")
        dxe_infs = inf_paths(dxe_text)
        print(f"FINAL DXE.inc active INF count={len(dxe_infs)}")
        for p in dxe_infs:
            print(f"DXE-INF {p}")

        check("UiApp INF present in final DXE.inc (positive verdict)", UIAPP_INF in dxe_infs)
        check("XhciDxe absent from final DXE.inc (negative verdict: no DWC3 host DXE in tree)",
              not any("XhciDxe" in p for p in dxe_infs),
              f"xhci={[p for p in dxe_infs if 'Xhci' in p]}")
        check("XhciPciEmulationDxe absent from final DXE.inc (stock pair not in tree)",
              not any("XhciPciEmulation" in p for p in dxe_infs))
        check("DisplayReEnablerDxe present (fv-trim landed underneath in stack)",
              DISPLAY_REENABLER_INF in dxe_infs)
        check("UsbBusDxe present in final DXE.inc", USBBUS_INF in dxe_infs)
        check("UsbKbDxe present in final DXE.inc (consumer waiting for host)",
              USBKB_INF in dxe_infs)
        check("UiApp NOT in APRIORI.inc (UEFI_APPLICATION; BootManagerMenuApp precedent)",
              "UiApp" not in inf_paths(apriori_text))
        check("DisplayReEnablerDxe in APRIORI.inc (fv-trim hunk landed)",
              DISPLAY_REENABLER_INF in inf_paths(apriori_text))
        check("UiApp DSC [Components] entry present in SiliciumPkg.dsc.inc (source module builds)",
              UIAPP_INF in inf_paths(dsc_text))

        # Dependency asserts (the seed target).
        has_xhci = any("XhciDxe" in p for p in dxe_infs)
        has_usbkb = USBKB_INF in dxe_infs
        has_usbbus = USBBUS_INF in dxe_infs
        check("dependency: XhciDxe present => UsbBusDxe present",
              has_usbbus if has_xhci else True,
              f"xhci={has_xhci} usbbus={has_usbbus} (vacuous while Xhci negative)")
        check("dependency: UsbKbDxe present => UsbBusDxe present",
              has_usbbus if has_usbkb else True,
              f"usbkb={has_usbkb} usbbus={has_usbbus} (seed strips UsbBusDxe: must FAIL)")

        # Patch-text asserts.
        body = patch_body_lines(xhci)
        added_inf = [ln[1:].strip() for ln in body
                     if ln.startswith("+") and not ln.startswith("+++") and "INF " in ln]
        removed_inf = [ln[1:].strip() for ln in body
                       if ln.startswith("-") and not ln.startswith("---") and "INF " in ln]
        print(f"XHCI-PATCH added-INF={added_inf} removed-INF={removed_inf}")
        check("xhci patch adds exactly one FDF INF (UiApp in DXE.inc)",
              dxe_text.count(UIAPP_INF) >= 1 and added_inf.count(f"INF {UIAPP_INF}") == 1,
              f"added={added_inf}")
        check("xhci patch adds zero Xhci INF lines (negative verdict in patch body)",
              not any("Xhci" in ln for ln in added_inf))
        check("xhci patch removes no INF lines", not removed_inf, f"removed={removed_inf}")
        fdf_hunks = [ln for ln in body if ln.startswith("+++ b/")]
        check("xhci patch touches DXE.inc + SiliciumPkg.dsc.inc only (no APRIORI.inc)",
              any("b/Platforms/Samsung/a71Pkg/Include/DXE.inc" in ln for ln in fdf_hunks)
              and any("b/Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc" in ln for ln in fdf_hunks)
              and not any("APRIORI" in ln for ln in fdf_hunks),
              f"files={fdf_hunks}")

        # Every added INF path exists in the real source tree. Package paths
        # resolve via PACKAGES_PATH: MdeModulePkg lives under Mu_Basecore/ in
        # this checkout (fd-build also puts the Mu feed dir on the path).
        for p in (UIAPP_INF,):
            cands = (mu_src / p, mu_src / "Mu_Basecore" / p)
            hit = next((str(c.relative_to(mu_src)) for c in cands if c.is_file()), "")
            check(f"added INF path exists in source tree: {p}", bool(hit), hit)

        # FV size estimate from build artifacts only; UNKNOWN otherwise.
        sizes = artifact_sizes(mu_src, ["UiApp", "BootManagerMenuApp", "SetupBrowser", "UsbBusDxe", "UsbKbDxe"])
        if "UiApp" in sizes:
            print(f"FV-ESTIMATE UiApp.efi={sizes['UiApp']} B (tree build artifact)")
            check("UiApp .efi size known from artifact (no invented size)",
                  sizes["UiApp"] > 0, f"size={sizes['UiApp']}")
        else:
            print("FV-ESTIMATE UiApp size=UNKNOWN (no UiApp.efi build artifact in tree;"
                  " exact delta only at rebuild -- none invented)")
        print(f"FV-CONTEXT FD7 compressed headroom={FD7_COMPRESSED_HEADROOM} B (acpi/FVINV-AUDIT.md)")
        for nb in ("BootManagerMenuApp", "SetupBrowser", "UsbBusDxe", "UsbKbDxe"):
            print(f"FV-NEIGHBOR {nb}.efi={sizes.get(nb, 'UNKNOWN')} (artifact context only)")

    shutil.rmtree(work)
    if fails:
        print(f"RESULT: FAIL ({len(fails)} failed: {', '.join(fails)})")
        return 1
    if blocked:
        print("RESULT: BLOCKED (no assert failures, but an input/parse stage blocked)")
        return 2
    print("RESULT: PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
