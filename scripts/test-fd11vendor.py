#!/usr/bin/env python3
"""FD11 DWC3 vendor staging harness (lane FD11VENDOR, host-only, stdlib).

Asserts on scripts/fd-build-windows11.sh:
  - token order: extract-stock-drivers < vendor cp < edk2 build
  - FD11_VENDOR_DWC3 env override, default $ROOT/vendor/dwc3-host/Binaries
  - pre-copy staging fail-clean check ([ -d ... ] + [ -f "$FD11_VENDOR_DWC3/$v" ]
    loop over the 5 files) with refill spec (repo/commits from
    acpi/DWC3VENDOR-AUDIT.md); post-copy [ -f "$UEFI/$v" ] re-check loop
  - heap2-gate tokens present and ordered before the vendor check
  - dwc3-host apply still after xhci-input (step 11 untouched)
  - bash -n rc0 (subprocess)
Live-checks vendor/dwc3-host/Binaries (5 files, size+sha256 vs embedded
EXPECT from acpi/DWC3VENDOR-AUDIT.md); missing file -> embedded sha/size
checked against the audit table text instead (DEGRADED mode, explicit).
--seed: remove the vendor cp line in a tmp copy under
tmp/phase-fd11vendor/ -> token-order assert must FAIL (exit 1); seed dir
removed by the harness. Normal mode creates no scratch.
Exit: 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import argparse
import hashlib
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "scripts/fd-build-windows11.sh"
AUDIT = ROOT / "acpi/DWC3VENDOR-AUDIT.md"
VENDOR = ROOT / "vendor/dwc3-host/Binaries"
SEED_DIR = ROOT / "tmp/phase-fd11vendor/seed"

CP_TOKEN = 'cp -a "$FD11_VENDOR_DWC3"/. "$UEFI/Binaries/"'
EXTRACT_TOKEN = "python3 scripts/extract-stock-drivers.py"
BUILD_TOKEN = "build -p Platforms/Samsung/a71Pkg/a71.dsc"
ENV_TOKEN_RE = r'FD11_VENDOR_DWC3="\$\{FD11_VENDOR_DWC3:-\$ROOT/vendor/dwc3-host/Binaries\}"'
REFILL_TOKENS = [
    "edk2-porting/edk2-sm7150@b8c0f5665c678ca695ccc11f53c4891d585d8e1c",
    "Project-Aloha/mu_aloha_platforms@14ef986c8dd29dd82ef3067a1ebaa9cdd02450c1",
]
VENDOR_FILES = [  # relpath under staging root -> (size, sha256) per DWC3VENDOR audit
    ("a71/QcomPkg/Drivers/XhciDxe/XhciDxe.inf",
     (503, "bc720084a34742bb500f800a4ce2e1adeadaad8e73fdddcca0729062e75f5a81")),
    ("a71/QcomPkg/Drivers/XhciDxe/XhciDxe.efi",
     (98304, "63cc92a03b6274ea7f0afa21b5eb7c16d7d252fa4cf15fff8c59b613c95b2b95")),
    ("a71/QcomPkg/Drivers/XhciPciEmulationDxe/XhciPciEmulationDxe.inf",
     (620, "5e3adf2c31ebb45cce696eaa3cc53e73d778b17ce6a8ff8173e5c51fc271593a")),
    ("a71/QcomPkg/Drivers/XhciPciEmulationDxe/XhciPciEmulationDxe.efi",
     (40960, "2b6b7290b9ddadd6c8c7e62a4e238ec445e37d992d31ca3a6f8743aaf8918ba6")),
    ("a71/QcomPkg/Drivers/XhciPciEmulationDxe/XhciPciEmulationDxe.depex",
     (234, "6e3f02198c4fa8c831cff254f5913e1cb682ffa122066be8813f9937cd9b64d2")),
]

fails = []
blocked = False
fallback_used = False


def check(label, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {label}" + (f"  {detail}" if detail else ""))
    if not ok:
        fails.append(label)
    return ok


def block(label, detail=""):
    global blocked
    blocked = True
    print(f"BLOCKED  {label}" + (f"  {detail}" if detail else ""))


def script_assertions(txt, label=""):
    def idx(tok):
        return txt.find(tok)

    i_extract, i_cp, i_build = idx(EXTRACT_TOKEN), idx(CP_TOKEN), idx(BUILD_TOKEN)
    check(f"{label}token order extract-stock < vendor-cp < build",
          0 <= i_extract < i_cp < i_build,
          f"extract@{i_extract} cp@{i_cp} build@{i_build}")
    check(f"{label}FD11_VENDOR_DWC3 env override + default",
          re.search(ENV_TOKEN_RE, txt) is not None)
    check(f"{label}staging dir fail-clean check",
          '[ -d "$FD11_VENDOR_DWC3" ]' in txt)
    check(f"{label}staging 5-file fail-clean loop",
          '[ -f "$FD11_VENDOR_DWC3/$v" ]' in txt)
    check(f"{label}post-copy $UEFI re-check loop",
          '[ -f "$UEFI/$v" ]' in txt)
    check(f"{label}post-copy XhciDxe.efi covered",
          'cp -a "$FD11_VENDOR_DWC3"/. "$UEFI/Binaries/"' in txt
          and "Binaries/a71/QcomPkg/Drivers/XhciDxe/XhciDxe.efi" in txt[i_cp:])
    for tok in REFILL_TOKENS:
        check(f"{label}refill spec token {tok[:40]}...", tok in txt)
    for rel, _ in VENDOR_FILES:
        check(f"{label}vendor path present: {rel}", rel in txt)
    i_heap2, i_vendor = idx('fail "heap2-gate:'), idx('[ -d "$FD11_VENDOR_DWC3" ]')
    check(f"{label}heap2-gate present, ordered before vendor check",
          0 <= i_heap2 < i_vendor, f"heap2@{i_heap2} vendor@{i_vendor}")
    i_xhci, i_dwc3 = idx("apply_patch xhci-input"), idx("apply_patch dwc3-host")
    check(f"{label}dwc3-host apply after xhci-input (step 11 kept)",
          0 <= i_xhci < i_dwc3, f"xhci@{i_xhci} dwc3@{i_dwc3}")


def vendor_assertions():
    global fallback_used
    audit_text = AUDIT.read_text(errors="ignore") if AUDIT.is_file() else ""
    if not audit_text:
        block(f"audit missing for embedded-sha fallback: {AUDIT}")
    for rel, (size, sha) in VENDOR_FILES:
        p = VENDOR / rel
        if not p.is_file():
            fallback_used = True
            check(f"{rel} vendor-cleaned FALLBACK embedded sha in audit table",
                  sha in audit_text and str(size) in audit_text,
                  f"size={size} sha256={sha[:16]}...")
            continue
        data = p.read_bytes()
        got = hashlib.sha256(data).hexdigest()
        check(f"{rel} live size+sha256", len(data) == size and got == sha,
              f"size={len(data)} sha256={got[:16]}...")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--seed", action="store_true",
                    help="remove vendor cp line in tmp copy (order assert must FAIL)")
    args = ap.parse_args()

    if not SCRIPT.is_file():
        block(f"script missing: {SCRIPT}")
        print("RESULT: BLOCKED")
        return 2
    txt = SCRIPT.read_text(errors="ignore")

    if args.seed:
        seeded = txt.replace(CP_TOKEN, "", 1)
        try:
            SEED_DIR.mkdir(parents=True, exist_ok=True)
            seed_path = SEED_DIR / "fd-build-windows11-seeded.sh"
            seed_path.write_text(seeded)
            print(f"SEED applied: removed vendor cp line in tmp copy {seed_path} "
                  "(token-order assert must FAIL)")
            script_assertions(seeded, "seeded: ")
        finally:
            if SEED_DIR.exists():
                shutil.rmtree(SEED_DIR, ignore_errors=True)
                print(f"SEED cleanup: removed {SEED_DIR}")
            try:
                SEED_DIR.parent.rmdir()  # only if empty (our lane scratch)
            except OSError:
                pass
        if fails:
            print(f"RESULT: FAIL ({len(fails)} failed: {', '.join(fails)})")
            return 1
        print("RESULT: FAIL (seed did not fail: order assert passed on mutated script)")
        return 1

    script_assertions(txt)
    r = subprocess.run(["bash", "-n", str(SCRIPT)], capture_output=True, text=True)
    check("bash -n rc0", r.returncode == 0, (r.stderr or r.stdout).strip()[:200])
    vendor_assertions()

    if fallback_used:
        print("MODE: DEGRADED fallback (vendor cleaned; embedded sha checked vs audit)")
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
