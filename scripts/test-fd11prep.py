#!/usr/bin/env python3
"""FD11PREP harness (stdlib only, no build, no device).

Asserts on scripts/fd-build-windows11.sh:
- apply_patch token order: windows-acpi < mu-sister-sync < fv-trim-fix <
  moorea-fixed-acpi < memmap-msa < memmap-fwregions < memmap-reserved <
  memmap-reserved2 < gic-timer-fix < memmap-modem < memmap-heap-fix <
  memmap-heap2-fix (heap2-gate comment in between) < xhci-input < dwc3-host.
- bash -n rc0 (subprocess); executable bit; output windows11.fd only.
- DSDT precedence tokens MERGED8_DSDT > MERGED7_DSDT > MERGED6_DSDT >
  default acpi/merged6/a71-merged6.dsl (in the MERGED6_DSL assignment).
- heap2-gate tokens: guarded [ -f ] apply, verbatim GCD BLOCKED comment,
  FD11_ALLOW_NO_HEAP2 override, fatal apply after memmap-heap-fix.
  If patches/memmap-heap2-fix.patch is absent: live clean-fail probe
  (script exits 1 naming heap2-gate/GCD before any copy). If present:
  probe skipped (live run could proceed to a real build).
- DWC3 vendor-check tokens: all 5 vendor paths, fail-clean loop,
  edk2-sm7150/Mu-Aloha source note, both GUIDs, INF grep asserts.
- w10 fail-clean asserts preserved (spot tokens: heap descriptor grep,
  PCD BootTimeOut/LargeAddressLoad, GIC Virt/Hyp, DisplayReEnabler guard).
- shellcheck informational only (absent is not a failure).

--seed: swap xhci-input/dwc3-host apply order in a tmp copy -> must FAIL.
Scratch only under tmp/phase-fd11prep/; self-cleans unless --keep-workdir.
Exit 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import argparse
import os
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH_BASE = ROOT / "tmp/phase-fd11prep"
SCRIPT = ROOT / "scripts/fd-build-windows11.sh"
PATCH_DWC3 = ROOT / "patches/a71pkg-dwc3-host.patch"
PATCH_HEAP2 = ROOT / "patches/memmap-heap2-fix.patch"

# (label, search token with trailing space to disambiguate reserved/reserved2)
ORDER = [
    ("windows-acpi", "apply_patch windows-acpi "),
    ("mu-sister", "apply_patch mu-sister-sync "),
    ("fv-trim-fix", "apply_patch fv-trim-fix "),
    ("moorea", "apply_patch moorea-fixed-acpi "),
    ("msa", "apply_patch memmap-msa "),
    ("fwregions", "apply_patch memmap-fwregions "),
    ("reserved", "apply_patch memmap-reserved "),
    ("reserved2", "apply_patch memmap-reserved2 "),
    ("gic", "apply_patch gic-timer-fix "),
    ("modem", "apply_patch memmap-modem "),
    ("heap-fix", "apply_patch memmap-heap-fix "),
    ("heap2-gate", "apply_patch memmap-heap2-fix "),
    ("xhci", "apply_patch xhci-input "),
    ("dwc3", "apply_patch dwc3-host "),
]
VENDOR5 = [
    "Binaries/a71/QcomPkg/Drivers/XhciDxe/XhciDxe.inf",
    "Binaries/a71/QcomPkg/Drivers/XhciDxe/XhciDxe.efi",
    "Binaries/a71/QcomPkg/Drivers/XhciPciEmulationDxe/XhciPciEmulationDxe.inf",
    "Binaries/a71/QcomPkg/Drivers/XhciPciEmulationDxe/XhciPciEmulationDxe.efi",
    "Binaries/a71/QcomPkg/Drivers/XhciPciEmulationDxe/XhciPciEmulationDxe.depex",
]
GUIDS = ["BEB12BEE-F6E1-11E1-9FB8-6C626DE4AEB1",
         "B7F50E91-A759-412C-ADE4-DCD03E7F7C28"]
fails = []
blocked = False


def check(label, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {label}" + (f"  {detail}" if detail else ""))
    if not ok:
        fails.append(label)
    return ok


def under_scratch(p):
    try:
        Path(p).resolve().relative_to(SCRATCH_BASE.resolve())
        return True
    except ValueError:
        return False


def script_assertions(txt, tag=""):
    idx = [txt.find(tok) for _, tok in ORDER]
    print(f"{tag}order indices: " + ", ".join(f"{n}={i}" for (n, _), i in zip(ORDER, idx)))
    check(f"{tag}all apply_patch steps present", all(i >= 0 for i in idx))
    check(f"{tag}token order windows-acpi<mu-sister<fv-trim-fix<moorea<msa<fwregions"
          f"<reserved<reserved2<gic<modem<heap-fix<heap2-gate<xhci<dwc3",
          all(i >= 0 for i in idx) and idx == sorted(idx) and len(set(idx)) == len(idx))
    # heap2-gate comment sits between heap-fix apply and heap2 apply.
    hi, h2i = txt.find("apply_patch memmap-heap-fix "), txt.find("apply_patch memmap-heap2-fix ")
    between = txt[hi:h2i] if 0 <= hi < h2i else ""
    check(f"{tag}heap2-gate comment between heap-fix and heap2 apply", "heap2-gate" in between)
    check(f"{tag}heap2 apply guarded by [ -f PATCH_HEAP2 ]",
          'if [ -f "$PATCH_HEAP2" ]; then' in txt)
    check(f"{tag}heap2 apply fatal", 'apply_patch memmap-heap2-fix "$PATCH_HEAP2" "$MEMMAP_C_REL" fatal' in txt)
    check(f"{tag}heap2 pre-build gate before copy/build",
          txt.find("heap2-gate: patches/memmap-heap2-fix.patch absent") >= 0
          and txt.find("heap2-gate: patches/memmap-heap2-fix.patch absent") < txt.find("rsync -a"))
    check(f"{tag}GCD BLOCKED comment verbatim",
          "GCD verdict pending: build BLOCKED until heap2 patch lands" in txt)
    check(f"{tag}FD11_ALLOW_NO_HEAP2 override token", "FD11_ALLOW_NO_HEAP2" in txt)
    check(f"{tag}PATCH_HEAP2 assignment",
          'PATCH_HEAP2="$ROOT/patches/memmap-heap2-fix.patch"' in txt)
    check(f"{tag}PATCH_DWC3 assignment + missing check",
          'PATCH_DWC3="$ROOT/patches/a71pkg-dwc3-host.patch"' in txt
          and '[ -f "$PATCH_DWC3" ] || fail "patch missing: $PATCH_DWC3"' in txt)
    check(f"{tag}dwc3 apply fatal after xhci",
          'apply_patch dwc3-host "$PATCH_DWC3" "Platforms/Samsung/a71Pkg/Include/DXE.inc" fatal' in txt)
    # Vendor-check tokens.
    for v in VENDOR5:
        check(f"{tag}vendor path in script: {v}", v in txt)
    check(f"{tag}vendor fail-clean loop msg", "dwc3-host vendor file missing under" in txt)
    check(f"{tag}vendor loop over $UEFI", '[ -f "$UEFI/$v" ] || fail "dwc3-host vendor file missing' in txt)
    check(f"{tag}vendor source note edk2-sm7150+Mu-Aloha",
          "edk2-sm7150 Rennell" in txt and "Mu-Aloha Kona" in txt)
    for g in GUIDS:
        check(f"{tag}GUID token {g}", g in txt)
    for f in ("DXE.inc", "APRIORI.inc"):
        check(f"{tag}dwc3 INF grep assert {f} XhciPciEmulation",
              f'grep -q "XhciPciEmulationDxe/XhciPciEmulationDxe.inf" "$UEFI/Platforms/Samsung/a71Pkg/Include/{f}"' in txt)
        check(f"{tag}dwc3 INF grep assert {f} XhciDxe",
              f'grep -q "XhciDxe/XhciDxe.inf" "$UEFI/Platforms/Samsung/a71Pkg/Include/{f}"' in txt)
    # DSDT precedence (textual order inside the MERGED6_DSL assignment).
    mline = next((l for l in txt.splitlines() if l.startswith("MERGED6_DSL=")), "")
    pos = [mline.find(k) for k in ("MERGED8_DSDT", "MERGED7_DSDT", "MERGED6_DSDT",
                                   "acpi/merged6/a71-merged6.dsl")]
    print(f"{tag}DSDT assignment positions 8/7/6/default={pos} line={mline[:120]}")
    check(f"{tag}DSDT precedence MERGED8>MERGED7>MERGED6>default-merged6",
          all(p >= 0 for p in pos) and pos == sorted(pos))
    # Output + w10 fail-clean spot tokens.
    check(f"{tag}output windows11.fd", "out/SILICIUM_UEFI-windows11.fd" in txt)
    check(f"{tag}no windows10.fd output", 'SILICIUM_UEFI-windows10.fd"' not in txt)
    for tok, name in [
        ("'{\"DXE Heap\", 0x9A917000'", "heap descriptor grep (w10 assert)"),
        ("PcdPlatformBootTimeOut|3", "BootTimeOut|3 grep"),
        ("PcdImageLargeAddressLoad|TRUE", "LargeAddressLoad|TRUE grep"),
        ("PcdArmArchTimerVirtIntrNum|19", "GIC Virt|19 grep"),
        ("PcdArmArchTimerHypIntrNum|16", "GIC Hyp|16 grep"),
        ("DisplayReEnablerDxe INF present in DXE.inc (DG drop violated)", "DG guard"),
        ("UiApp/UiApp.inf", "UiApp grep"),
    ]:
        check(f"{tag}w10 assert preserved: {name}", tok in txt)
    check(f"{tag}modem stays nonfatal", 'apply_patch memmap-modem "$PATCH_MODEM" "$MEMMAP_C_REL" nonfatal' in txt)


def heap2_probe(work):
    """Live clean-fail probe, only safe while heap2 patch is absent."""
    if PATCH_HEAP2.is_file():
        print("PROBE skipped: memmap-heap2-fix.patch PRESENT (live run could proceed to build)")
        return
    env = dict(os.environ)
    env.pop("FD11_ALLOW_NO_HEAP2", None)
    env.pop("MERGED8_DSDT", None)
    env.pop("MERGED7_DSDT", None)
    probe_scratch = work / "probe-scratch"
    env["FD11_SCRATCH"] = str(probe_scratch)
    try:
        r = subprocess.run(["bash", str(SCRIPT)], cwd=str(ROOT), env=env,
                           capture_output=True, text=True, timeout=30)
        out, rc = r.stdout + r.stderr, r.returncode
    except subprocess.TimeoutExpired:
        check("heap2-gate probe exits promptly", False, "timeout")
        return
    print(f"PROBE heap2-gate exit={rc} tail={' | '.join(out.strip().splitlines()[-2:])!r}")
    check("heap2-gate probe exit == 1", rc == 1, f"exit={rc}")
    check("heap2-gate probe names heap2-gate", "heap2-gate" in out)
    check("heap2-gate probe names GCD BLOCKED", "GCD verdict pending: build BLOCKED until heap2 patch lands" in out)
    check("heap2-gate probe names override", "FD11_ALLOW_NO_HEAP2=1" in out)
    check("heap2-gate probe fails before copy (no uefi tree)", not (probe_scratch / "uefi").exists())


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--workdir", default=str(SCRATCH_BASE / "harness"))
    ap.add_argument("--seed", action="store_true",
                    help="swap xhci/dwc3 order in tmp copy (must FAIL)")
    ap.add_argument("--keep-workdir", action="store_true")
    args = ap.parse_args()
    work = Path(args.workdir)
    if not work.is_absolute():
        work = ROOT / work
    args.workdir = str(work)
    print(f"FD11PREP harness start {datetime.now(timezone.utc).isoformat()}")
    print(f"heap2 patch present={'yes' if PATCH_HEAP2.is_file() else 'no (expected-gate)'}")
    if not under_scratch(work):
        print("RESULT: BLOCKED (workdir outside tmp/phase-fd11prep/)")
        return 2
    if work.exists():
        shutil.rmtree(work)
    work.mkdir(parents=True, exist_ok=True)
    try:
        txt = SCRIPT.read_text(errors="ignore") if SCRIPT.is_file() else ""
        check("fd-build-windows11.sh exists", bool(txt))
        check("script executable bit", os.access(SCRIPT, os.X_OK) if SCRIPT.is_file() else False)
        dwc3_txt = PATCH_DWC3.read_text(errors="ignore") if PATCH_DWC3.is_file() else ""
        for v in VENDOR5:
            check(f"vendor path in dwc3 patch header: {v}", v in dwc3_txt)
        if args.seed:
            seeded = (txt.replace("apply_patch xhci-input ", "apply_patch @@XHCI@@ ")
                         .replace("apply_patch dwc3-host ", "apply_patch xhci-input ")
                         .replace("apply_patch @@XHCI@@ ", "apply_patch dwc3-host "))
            seed_path = work / "fd-build-windows11-seeded.sh"
            seed_path.write_text(seeded)
            print(f"SEED: swapped xhci-input/dwc3-host order in tmp copy {seed_path} (must FAIL)")
            script_assertions(seeded, "seeded: ")
        else:
            script_assertions(txt)
            heap2_probe(work)
        r = subprocess.run(["bash", "-n", str(SCRIPT)], capture_output=True, text=True, timeout=30)
        check(f"bash -n fd-build-windows11.sh rc={r.returncode}", r.returncode == 0,
              r.stderr.strip()[:200])
        sc = shutil.which("shellcheck")
        if sc:
            r2 = subprocess.run([sc, str(SCRIPT)], capture_output=True, text=True, timeout=60)
            print(f"shellcheck present rc={r2.returncode} (informational, not gating)")
        else:
            print("shellcheck absent (informational, not gating)")
    finally:
        if not args.keep_workdir and work.exists():
            shutil.rmtree(work)
            print(f"cleaned scratch {work}")
        elif args.keep_workdir:
            print(f"kept scratch {work} (--keep-workdir)")
    if fails:
        print(f"RESULT: FAIL ({len(fails)} failed: {', '.join(fails)})")
        return 1
    if blocked:
        print("RESULT: BLOCKED (no assert failures, tool/input missing)")
        return 2
    print("RESULT: PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
