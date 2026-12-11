#!/usr/bin/env python3
"""HOSTGUIDE2 harness (stdlib only).

Static mode (post-cleanup default): asserts WINDOWS-HOST-GUIDE.md
carries every F1-F12 fix token from HOSTGUIDE-AUDIT.md section 4,
cross-checks the guide allowlist paths verbatim against live
scripts/stage-drivers.py, and asserts superseded tokens are absent
(Storage/UKEUFS allowed only on a superseded historical-note line).

Seed (--seed): copies the guide to tmp/phase-hostguide2/seed-guide.md,
strips the canonical uke_ufs staging token, re-runs the guide checks
on the copy -> must FAIL (exit 1). Copy and scratch dir removed.
"""
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
GUIDE = ROOT / "WINDOWS-HOST-GUIDE.md"
STAGE = ROOT / "scripts" / "stage-drivers.py"
SCRATCH = ROOT / "tmp" / "phase-hostguide2"

ALLOWLIST = [
    "tas256X_win/tas256X_win.inf",
    "fingertips556a/FingerTipS556A.inf",
    "uke_ufs/uke_ufs.inf",
]

REQUIRED = [
    # F11 preamble source list
    "acpi/UKESTAGE-AUDIT.md", "acpi/UKEINT-AUDIT.md",
    "acpi/TASWIMINT-AUDIT.md", "DSDTFIX-AUDIT.md",
    "No UKEWINBUILD2 audit exists",
    # F3 no VS2022 minimum for uke; Test-Path verify
    "assume VS2022 provides it",
    'Test-Path "$env:UKE_MSVC_DIR\\Hostx64\\arm64\\cl.exe"',
    # F4 extracted WDK NuGet layout
    "*extracted* WDK toolchain root",
    "microsoft.windows.wdk.arm64/c", "microsoft.windows.wdk.x64/c",
    "NuGet layout, build.py:20-21",
    # F5 full clone + fetch-by-SHA shallow alternative
    "git clone https://github.com/MuxYang/uke-woa-repository",
    "fetch --depth 1 origin 7051f4a6b0376fd01fc9b2f9d90ec65c7d826060",
    "checkout FETCH_HEAD",
    # F6 $repo defined, patches via $repo
    '$repo = "<absolute path to your galaxy-a71-win11arm clone>"',
    "$repo\\patches\\uke-ufs-sm7150-port.patch",
    "$repo\\patches\\uke-ufs-sm7150-port2.patch",
    "$repo\\patches\\uke-wiring-fix.patch",
    "$repo\\patches\\uke-gccbcr-fix2.patch",
    "$repo\\patches\\tas256x-adapt-draft.patch",
    "$repo\\patches\\tas256x-mono-fix.patch",
    "$repo\\patches\\tas256x-ppc3-fix.patch",
    "$repo\\patches\\tas256x-defaults-fix.patch",
    # F7 msbuild invocation context
    "Developer Command Prompt for VS 2022",
    "msbuild tas256X_win.sln",
    "Microsoft Visual Studio\\2022\\<edition>\\MSBuild\\Current\\Bin\\MSBuild.exe",
    # F8 complete test-sign procedure
    "New-SelfSignedCertificate", "CN=A71 Test Code Signing",
    "signtool sign /fd sha256 /sha1 $cert.Thumbprint out\\pkg\\uke_ufs.sys",
    "regenerate uke_ufs.cat",
    "signtool verify /pa /v", "Secure Boot must be",
    "bcdedit /set testsigning on", "signtool sign",
    # F2 cmd_stage/cmd_verify + allowlist
    "cmd_stage", "cmd_verify", "EXTRA-IGNORED",
    "verify Moorea tree (allowlisted trios EXTRA-IGNORED)",
    # F12 explicit DSDT
    "--dsdt acpi/merged8/a71-merged8.dsl",
    # F1 uke staging canonical path (verbatim)
    "vendor/drivers/uke_ufs/",
    "vendor/drivers/uke_ufs/README-STAGING.txt",
    "NO-INF-INBOX-STORAGE",
    # F9 $out defined
    '$out = "<dir holding tas256X_win.inf/.sys/.cat from the WDK build>"',
    # F10 split hosts
    "returns the built trios", "to the Linux host first",
    "cwd = galaxy-a71-win11arm repo root",
]

FORBIDDEN = [
    "<galaxy-a71-win11arm>\\patches",
    "verify BEFORE adding tas",
    "minimum: VS2022",
    '/s My /n "<test-cert-name>"',
    "git clone --depth 1 https://github.com/MuxYang/uke-woa-repository",
    "entry for the INF by hand",
    "it has no uke handling",
]

failures = []


def check(name, ok):
    print(("PASS " if ok else "FAIL ") + name)
    if not ok:
        failures.append(name)
    return ok


def missing(text):
    return [t for t in REQUIRED if t not in text]


def present_forbidden(text):
    return [t for t in FORBIDDEN if t in text]


def guide_checks(text, label="guide"):
    check(f"{label} exists/content non-empty", len(text) > 2000)
    for tok in REQUIRED:
        check(f"{label} token {tok!r}", tok in text)
    for tok in FORBIDDEN:
        check(f"{label} forbidden absent {tok!r}", tok not in text)
    bad = [ln.strip()[:60] for ln in text.splitlines()
           if "Storage/UKEUFS" in ln and "superseded" not in ln]
    check(f"{label} Storage/UKEUFS only in superseded historical note", not bad)
    seq = ["New-SelfSignedCertificate",
           "signtool sign /fd sha256 /sha1 $cert.Thumbprint out\\pkg\\uke_ufs.sys",
           "signtool verify /pa /v", "bcdedit /set testsigning on"]
    pos = [text.find(t) for t in seq]
    check(f"{label} F8 sign order cert<sys<verify<bcdedit",
          -1 not in pos and all(a < b for a, b in zip(pos, pos[1:])))


def main():
    seed = "--seed" in sys.argv
    print(f"mode={'seed' if seed else 'static'} seed={seed}")
    check("WINDOWS-HOST-GUIDE.md exists", GUIDE.is_file())
    check("scripts/stage-drivers.py exists", STAGE.is_file())
    if failures:
        print("failures:", len(failures))
        return 1
    text = GUIDE.read_text(encoding="utf-8", errors="ignore")
    stage = STAGE.read_text(encoding="utf-8", errors="ignore")
    if seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        tmp = SCRATCH / "seed-guide.md"
        try:
            stripped = text.replace("vendor/drivers/uke_ufs/",
                                    "vendor/drivers/Storage/UKEUFS/")
            check("seed strip changed text", stripped != text)
            tmp.write_text(stripped, encoding="utf-8")
            seeded = tmp.read_text(encoding="utf-8", errors="ignore")
            guide_checks(seeded, label="seed-copy")
        finally:
            tmp.unlink(missing_ok=True)
            try:
                SCRATCH.rmdir()
            except OSError:
                pass
        print("failures:", len(failures))
        return 1 if failures else 0
    guide_checks(text)
    for rel in ALLOWLIST:
        check(f"stage-drivers allowlist token {rel!r} verbatim", f'"{rel}"' in stage)
        check(f"guide allowlist path {rel!r}", rel in text)
    stripped = text.replace("vendor/drivers/uke_ufs/",
                            "vendor/drivers/Storage/UKEUFS/")
    check("seed detector (in-memory strip caught)",
          bool(missing(stripped)) and "vendor/drivers/uke_ufs/" not in stripped)
    print("failures:", len(failures))
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
