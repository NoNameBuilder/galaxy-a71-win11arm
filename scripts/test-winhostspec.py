#!/usr/bin/env python3
"""WINHOSTSPEC harness (stdlib only).

Static mode (post-cleanup default): asserts guide file exists and
carries the required tokens — both canonical patch stacks in order,
version strings per driver, install/signing/staging/troubleshooting
sections, UNKNOWN markings, build commands, output names.

Seed (--seed): flips the uke patch order in a tmp copy of the guide
(swaps port2 line above port1 line) and re-runs the order checks on
the copy; the flipped copy must FAIL (exit 1). Seed copy lives under
tmp/phase-winhostspec/ and is removed by the harness.
"""
import pathlib
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
GUIDE = ROOT / "WINDOWS-HOST-GUIDE.md"
SCRATCH = ROOT / "tmp" / "phase-winhostspec"

UKE_STACK = [
    "uke-ufs-sm7150-port.patch",
    "uke-ufs-sm7150-port2.patch",
    "uke-wiring-fix.patch",
    "uke-gccbcr-fix2.patch",
]
TAS_STACK = [
    "tas256x-adapt-draft.patch",
    "tas256x-mono-fix.patch",
    "tas256x-ppc3-fix.patch",
    "tas256x-defaults-fix.patch",
]

failures = []


def check(name, ok):
    print(("PASS " if ok else "FAIL ") + name)
    if not ok:
        failures.append(name)


def in_order(text, seq):
    """True iff every token occurs, positions strictly increasing."""
    pos = [text.find(tok) for tok in seq]
    if -1 in pos:
        return False
    return all(a < b for a, b in zip(pos, pos[1:]))


def guide_checks(text, label="guide"):
    check(f"{label} exists/content non-empty", len(text) > 2000)
    check(f"{label} uke stack order", in_order(text, UKE_STACK))
    check(f"{label} tas stack order", in_order(text, TAS_STACK))
    for tok in [
        "14.51.36231", "10.0.26100.0", "Python 3.11+",
        "17.9.34622.214", "WindowsKernelModeDriver10.0",
        "7051f4a6b0376fd01fc9b2f9d90ec65c7d826060",
        "f195c267f47cefc3c554bc14de00ee6f35b3f064",
        "python build.py", "UKE_MSVC_DIR", "UKE_WDK_ROOT",
        "uke_ufs_unsigned.sys", "uke_ufs.cat",
        "tas256X_win.sys", "tas256X_win.cat", "CatalogFile",
        "bcdedit /set testsigning on", "signtool sign",
        "vendor/drivers/tas256X_win",
        "UKE_MSVC_DIR must point to the MSVC toolset directory",
        "UKE_WDK_ROOT must point to the extracted WDK toolchain root",
        "Inf2Cat did not produce a non-empty uke_ufs.cat",
        "Non-Storport imports found:",
        "UNKNOWN", "INFERENCE", "general-knowledge",
    ]:
        check(f"{label} token {tok!r}", tok in text)
    for sec in ["## 1. Install list", "## 2. Per-driver build",
                "## 3. Signing", "## 4. Staging",
                "## 5. Troubleshooting tokens"]:
        check(f"{label} section {sec!r}", sec in text)


def main():
    seed = "--seed" in sys.argv
    print(f"mode={'seed' if seed else 'static'} seed={seed}")
    check("WINDOWS-HOST-GUIDE.md exists", GUIDE.is_file())
    if not GUIDE.is_file():
        print("failures:", len(failures))
        return 1
    text = GUIDE.read_text(encoding="utf-8", errors="ignore")
    if seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        tmp = SCRATCH / "seed-guide.md"
        # swap ALL occurrences of the first two stack tokens so the
        # first-occurrence order check sees the flipped order
        a, b = UKE_STACK[0], UKE_STACK[1]
        flipped = text.replace(a, "\x00").replace(b, a).replace("\x00", b)
        tmp.write_text(flipped, encoding="utf-8")
        seeded = tmp.read_text(encoding="utf-8", errors="ignore")
        check("seeded guide uke stack order (must FAIL)",
              in_order(seeded, UKE_STACK))
        tmp.unlink(missing_ok=True)
    else:
        guide_checks(text)
        # in-memory seed self-check: flipped text must fail order check
        a, b = UKE_STACK[0], UKE_STACK[1]
        flipped = text.replace(a, "\x00").replace(b, a).replace("\x00", b)
        check("seed detector (in-memory flip fails order)",
              not in_order(flipped, UKE_STACK))
    print("failures:", len(failures))
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
