#!/usr/bin/env python3
"""EL3TARGET1 harness: live re-grep Moorea vs hakios FD17 el3-cnt target."""
import hashlib, pathlib, shutil, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
UEFI = pathlib.Path("/home/signalss/a71/uefi")
HAKIOS_DEV = pathlib.Path("/home/signalss/a71/hakios-devices")
SCRATCH = ROOT / "tmp" / "phase-el3target1"
REL_PH = "Silicon/Qualcomm/MooreaPkg/Library/PlatformSecLib/AArch64/PlatformHelper.S"
REL_MEP = "Silicon/Silicium/SiliciumPkg/Sec/AArch64/ModuleEntryPoint.S"
FD17_REV = "0ae47b9ee63aacc8bca7122e3572eecc284e92d6"
HAKIOS_REV = "85f10e23b8185adf854df78f63a721a0012b6240"
failures = []

def check(name, actual, expected):
    ok = actual == expected
    print(f"{'OK ' if ok else 'FAIL'} {name}: actual={actual!r} expected={expected!r}")
    if not ok:
        failures.append(name)

def cnt(text, tok):
    return text.count(tok)

def lines_of(text):
    return text.splitlines()

def line_no(lines, needle, exact=False):
    for i, l in enumerate(lines, 1):
        if (l.strip() == needle) if exact else (needle in l):
            return i
    return 0

def git(repo, *args):
    r = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True, timeout=15)
    return r.stdout if r.returncode == 0 else ""

def sha256(b):
    return hashlib.sha256(b).hexdigest()

def check_stub(label, text):
    check(f"{label} PlatformAssemblyInitialize", cnt(text, "PlatformAssemblyInitialize"), 1)
    check(f"{label} Nothing", cnt(text, "// Nothing to do Here."), 1)
    check(f"{label} cntfrq_el0", cnt(text, "cntfrq_el0"), 0)
    check(f"{label} cnthctl_el2", cnt(text, "cnthctl_el2"), 0)
    check(f"{label} 19200000", cnt(text, "19200000"), 0)
    check(f"{label} msr-cntfrq", cnt(text, "msr   cntfrq_el0"), 0)
    check(f"{label} msr-cnthctl", cnt(text, "msr   cnthctl_el2"), 0)
    check(f"{label} CurrentEL", cnt(text, "CurrentEL"), 0)
    check(f"{label} cbnz", cnt(text, "cbnz"), 0)

def main():
    seed = "--seed" in sys.argv
    patch_p = ROOT / "patches/el3-cnt-enable.patch"
    patch = patch_p.read_text(errors="ignore")
    check("patch sha", sha256(patch_p.read_bytes()), "408a7a2bb00c932bbe7d78d9b2b6eb863d6317cd1fe1836122dea804e07200a2")
    check("patch hdr ---", cnt(patch, "--- a/Silicon/Qualcomm/MooreaPkg/Library/PlatformSecLib/AArch64/PlatformHelper.S"), 1)
    check("patch hdr +++", cnt(patch, "+++ b/Silicon/Qualcomm/MooreaPkg/Library/PlatformSecLib/AArch64/PlatformHelper.S"), 1)
    check("patch PlatformAssemblyInitialize", cnt(patch, "PlatformAssemblyInitialize"), 1)
    check("patch cntfrq_el0", cnt(patch, "cntfrq_el0"), 2)
    check("patch cnthctl_el2", cnt(patch, "cnthctl_el2"), 2)
    check("patch 19200000", cnt(patch, "19200000"), 1)
    check("patch msr-cntfrq", cnt(patch, "msr   cntfrq_el0"), 1)
    check("patch msr-cnthctl", cnt(patch, "msr   cnthctl_el2"), 1)
    check("patch CurrentEL", cnt(patch, "CurrentEL"), 1)
    check("patch cbnz", cnt(patch, "cbnz"), 1)

    moorea_p = UEFI / REL_PH
    moorea = moorea_p.read_text(errors="ignore")
    if seed:
        seed_dir = SCRATCH / "seed"
        seed_dir.mkdir(parents=True, exist_ok=True)
        seed_p = seed_dir / "PlatformHelper.S"
        seed_p.write_text(moorea.replace("PlatformAssemblyInitialize", "PlatformAssemblyInitializ9"))
        check_stub("seed", seed_p.read_text(errors="ignore"))
        shutil.rmtree(SCRATCH, ignore_errors=True)
        print("RESULT " + ("FAIL" if failures else "PASS") + f" failures={len(failures)}")
        return 1 if failures else 0

    check("Moorea sha", sha256(moorea_p.read_bytes()), "a550e2262b9426ae46e2e1da5225ec57d1a1740c0ed79845c06c5f4ed6137db8")
    check_stub("Moorea-live", moorea)
    check("Moorea L8", line_no(lines_of(moorea), "ASM_FUNC (PlatformAssemblyInitialize)"), 8)

    fd17_ph = git(UEFI, "show", f"{FD17_REV}:{REL_PH}")
    check("FD17rev PlatformHelper blob", "375012cfa962cf20c34d5db7b2b04f2d23277c60" in git(UEFI, "ls-tree", FD17_REV, "--", REL_PH), True)
    check("FD17rev body == Moorea live", lines_of(fd17_ph), lines_of(moorea))
    check_stub("FD17rev", fd17_ph)

    names = git(HAKIOS_DEV, "ls-tree", "-r", "--name-only", HAKIOS_REV).splitlines()
    check("hakios-devices files", len(names), 1676)
    check("hakios-devices PlatformHelper.S", sum(n.endswith("PlatformHelper.S") for n in names), 0)
    check("hakios-devices ModuleEntryPoint.S", sum(n.endswith("ModuleEntryPoint.S") for n in names), 0)

    fd17_mep = git(UEFI, "show", f"{FD17_REV}:{REL_MEP}")
    fl = lines_of(fd17_mep)
    check("FD17rev MEP lines", len(fl), 63)
    check("FD17rev MEP bl PlatformAssemblyInitialize line", line_no(fl, "bl    ASM_PFX (PlatformAssemblyInitialize)"), 17)
    check("FD17rev MEP ldr x0 SecEntry line", line_no(fl, "ldr   x0, =ASM_PFX (SecEntry)"), 54)
    check("FD17rev MEP blr x0 line", line_no(fl, "blr   x0"), 60)
    check("FD17rev MEP blr x1", cnt(fd17_mep, "blr   x1"), 0)
    check("FD17rev MEP blr x0 count", cnt(fd17_mep, "blr   x0"), 1)
    check("FD17rev order 17<54<60", line_no(fl, "bl    ASM_PFX (PlatformAssemblyInitialize)") < line_no(fl, "ldr   x0, =ASM_PFX (SecEntry)") < line_no(fl, "blr   x0"), True)

    live_mep = (UEFI / REL_MEP).read_text(errors="ignore")
    ll = lines_of(live_mep)
    check("Moorea-live MEP sha", sha256((UEFI / REL_MEP).read_bytes()), "1cb5a13059605947d4b8998279d054a68d788824407f2a19f6a8178509139e39")
    check("Moorea-live MEP bl line", line_no(ll, "bl    ASM_PFX (PlatformAssemblyInitialize)"), 23)
    check("Moorea-live MEP ldr x1 SecEntry line", line_no(ll, "ldr   x1, =ASM_PFX (SecEntry)"), 63)
    check("Moorea-live MEP blr x1 line", line_no(ll, "blr   x1"), 70)
    check("Moorea-live MEP PlatformAssemblyInitialize total", cnt(live_mep, "PlatformAssemblyInitialize"), 2)
    check("Moorea-live order 23<63<70", line_no(ll, "bl    ASM_PFX (PlatformAssemblyInitialize)") < line_no(ll, "ldr   x1, =ASM_PFX (SecEntry)") < line_no(ll, "blr   x1"), True)

    secprint = (ROOT / "SECPRINT1-AUDIT.md").read_text(errors="ignore")
    check("SECPRINT1 bl token", cnt(secprint, "bl    ASM_PFX (PlatformAssemblyInitialize)"), 1)
    check("SECPRINT1 PlatformAssemblyInitialize", cnt(secprint, "PlatformAssemblyInitialize"), 8)

    cntfrq1 = (ROOT / "CNTFRQ1-AUDIT.md").read_text(errors="ignore")
    check("CNTFRQ1 FD17 row", cnt(cntfrq1, "| FD17 | YES | YES (1 / 1) | YES (patch, set-if-zero 19200000) | YES (patch, EL2-only) |"), 1)
    check("CNTFRQ1 applied sha", cnt(cntfrq1, "2caf2056c6df35389b9c36490ed05b64c61224cae23d37e63d5ce0aec4dbb441"), 1)
    check("CNTFRQ1 0x73030", cnt(cntfrq1, "0x73030"), 2)

    fd17hak = (ROOT / "FD17HAKIOS1-AUDIT.md").read_text(errors="ignore")
    check("FD17HAKIOS1 mapping row", cnt(fd17hak, "el3-cnt-enable (`patches/el3-cnt-enable.patch`) | `Silicon/Qualcomm/MooreaPkg/Library/PlatformSecLib/AArch64/PlatformHelper.S` | APPLIES (`git apply --check` rc0)"), 1)
    check("FD17HAKIOS1 pristine quote", cnt(fd17hak, "PlatformHelper.S content `// Nothing to do Here.` + `ret`"), 1)
    check("FD17HAKIOS1 uefi rev", cnt(fd17hak, FD17_REV), 1)
    check("FD17HAKIOS1 el3 tokens line", cnt(fd17hak, "el3 tokens `cnthctl_el2`/`cntfrq_el0`/`19200000`"), 1)

    maplog = (ROOT / "logs/phase-fd17hakios1-mapping.log").read_text(errors="ignore")
    check("maplog patching", cnt(maplog, "patching file Silicon/Qualcomm/MooreaPkg/Library/PlatformSecLib/AArch64/PlatformHelper.S"), 1)
    check("maplog applies", cnt(maplog, "el3-cnt-enable APPLIES"), 1)
    map2 = (ROOT / "logs/phase-fd17hakios1-mapping2.log").read_text(errors="ignore")
    check("map2 applied sha", cnt(map2, "2caf2056c6df35389b9c36490ed05b64c61224cae23d37e63d5ce0aec4dbb441"), 1)
    check("map2 cntfrq token", cnt(map2, "cntfrq_el0"), 1)
    check("FD17 build copy gone", (ROOT / "tmp/phase-fd17hakios1" / REL_PH).exists(), False)

    audit = (ROOT / "EL3TARGET1-AUDIT.md").read_text(errors="ignore")
    check("EL3TARGET1 verdict", cnt(audit, "EL3TARGET-HAKIOS-CONFIRMED"), 1)
    print("RESULT " + ("FAIL" if failures else "PASS") + f" failures={len(failures)}")
    return 1 if failures else 0

if __name__ == "__main__":
    sys.exit(main())
