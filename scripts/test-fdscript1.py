#!/usr/bin/env python3
"""FDSCRIPT1 static-audit harness: bash -n + token greps only. Never runs the audited script."""
import hashlib, os, re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "scripts/fd-build-windows11.sh"
WRAP = ROOT / "scripts/build-fd14.sh"
AUDIT = ROOT / "FDSCRIPT1-AUDIT.md"
CFG = ROOT / "config/a71.env"
EXPECTED_SHA = "f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e"
fails = []

def check(name, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'} {name} {detail}".rstrip())
    if not ok:
        fails.append(name)

def audit_text_ok(text):
    toks = [EXPECTED_SHA, "DEFECTS-NAMED", "7441920000", "mu_basecore-8f10084c",
            "-n 4", 'rm -rf "$UEFI" "$WORK"', "DEFECT-1", "DEFECT-2", "DEFECT-3",
            "DEFECT-4", "DEFECT-5", "el3-cnt-enable", "merged9", "fd14-stack",
            "uefi-write ops in script text: NONE", "A71_STOCK_XBL", "dwc3-host"]
    return all(t in text for t in toks)

def main():
    seed = "--seed" in sys.argv
    text = SCRIPT.read_text()
    lines = text.splitlines()
    sha = hashlib.sha256(SCRIPT.read_bytes()).hexdigest()
    rc = subprocess.run(["bash", "-n", str(SCRIPT)]).returncode
    check("bash_n_rc0", rc == 0, f"rc={rc}")
    check("live_sha_expected", sha == EXPECTED_SHA, sha)
    check("set_euo_pipefail_L61", len(lines) > 60 and lines[60].strip() == "set -euo pipefail")
    # disk gate: absent canonical, 7441920000 in build-fd14.sh:22 (DEFECT-1)
    check("disk_gate_absent_canonical", "7441920000" not in text and "DISK_MIN" not in text)
    check("disk_gate_7441920000_buildfd14", "DISK_MIN=7441920000" in WRAP.read_text())
    # parallelism: -n 4 hardcoded, no -n 2 / MAKEFLAGS in canonical (DEFECT-2)
    check("edk2_n4_L304", "-t CLANGPDB -n 4" in text)
    check("no_n2_or_makeflags_canonical", "-n 2" not in text and "MAKEFLAGS" not in text)
    check("buildfd14_n2_tmpcap", "-t CLANGPDB -n 2" in WRAP.read_text())
    # feed: name not in script, resolved via config symlink basename (DEFECT-3 note)
    cfg = dict(l.split("=", 1) for l in CFG.read_text().splitlines() if "=" in l)
    check("config_var_names", list(cfg) == ["A71_STOCK_XBL", "MU_EDK2_DIR", "MU_SILICIUM_SRC", "A71_CLANG_BIN"], ",".join(cfg))
    feed = cfg.get("MU_EDK2_DIR", "")
    check("feed_name_absent_in_script", "mu_basecore-8f10084c" not in text)
    check("feed_symlink_name_live", os.path.basename(feed) == "mu_basecore-8f10084c" and os.path.islink(feed) and os.path.basename(os.path.realpath(feed)) == "mu_basecore-89034cbb")
    check("no_board_toml_ln_uefi_literal", "board.toml" not in text and "ln -s" not in text and "/home/signalss/a71/uefi" not in text)
    check("no_dd_mv_words", not re.search(r"(^|\s)(dd|mv)\s", text))
    # rm scope (guarded scratch only)
    for tok in ['"$ROOT"/tmp/phase-fd11', 'rm -rf "$UEFI" "$WORK"',
                "find \"$UEFI/Platforms/Samsung/a71Pkg/Library/MemoryMapLib\"",
                'rm -f "$MOOREA_DIR/CSRT.aml" "$MOOREA_DIR/MCFG.aml"',
                'rm -f "$UEFI/BootShim/BootShim.elf" "$UEFI/BootShim/BootShim.bin"',
                'cp -a "$FD11_VENDOR_DWC3"/. "$UEFI/Binaries/"',
                'cp "$FD" "$ROOT/out/SILICIUM_UEFI-windows11.fd"']:
        check(f"token:{tok[:40]}", tok in text)
    # XBL keeper read-only usage in script
    check("xbl_lines", '[ -f "$A71_STOCK_XBL" ]' in text and 'extract-stock-drivers.py "$A71_STOCK_XBL"' in text)
    # patch stack order present, FD16 deltas absent
    labels = ["windows-acpi", "mu-sister-sync", "fv-trim-fix", "moorea-fixed-acpi", "memmap-msa",
              "memmap-fwregions", "memmap-reserved2", "gic-timer-fix", "memmap-heap-fix",
              "memmap-heap2-fix", "xhci-input", "dwc3-host"]
    idx = [text.find(f"apply_patch {l}") for l in labels]
    check("patch_order_increasing", all(i >= 0 for i in idx) and idx == sorted(idx), str(idx))
    check("fd16_deltas_absent_canonical", all(t not in text for t in ["el3-cnt-enable", "merged9", "sec-dxe-trace", "fd14-stack"]))
    check("no_check_only_mode", "CHECK_ONLY" not in text and "--help" not in text)
    if seed:
        tmp = ROOT / "tmp/phase-fdscript1"; tmp.mkdir(parents=True, exist_ok=True)
        seeded = tmp / "FDSCRIPT1-AUDIT-seed.md"
        seeded.write_text(AUDIT.read_text().replace(EXPECTED_SHA, "0" + EXPECTED_SHA[1:], 1))
        ok = audit_text_ok(seeded.read_text())
        seeded.unlink()
        print(f"seed_flip_audit_check_ok={ok} (must be False)")
        print("SEED_FAIL_AS_REQUIRED" if not ok else "SEED_UNEXPECTED_PASS")
        return 1
    check("audit_tokens_match", audit_text_ok(AUDIT.read_text()))
    print("HARNESS_PASS" if not fails else f"HARNESS_FAIL {fails}")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())
