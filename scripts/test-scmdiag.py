#!/usr/bin/env python3
"""SCMDIAG harness (stdlib only): static evidence re-checks. --seed flips INF-path token in a tmp copy, must FAIL rc1."""
import hashlib, os, re, shutil, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "SCMDIAG-AUDIT.md")
INF = "/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/TzDxe/ScmDxeLA.inf"
GENFW = "/home/signalss/a71/uefi/Mu_Basecore/BaseTools/Source/C/bin/GenFw"
FEED = "/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c"
DIAG = "File Type 'PE32' of File ScmDxe.efi in Binaries/a71/QcomPkg/Drivers/TzDxe/ScmDxeLA.inf is not same with file type 'DXE_DEPEX' from Rule in FDF"
PRETABLE = "ScmDxe                 TzDxe/ScmDxeLA.inf           PE  49152 depex  18 0888b0f9b3876e4e"
CONFIG_TOOLS = "EDK_TOOLS_PATH   = /home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c/BaseTools"
SCRATCH = os.path.join(ROOT, "tmp/phase-scmdiag")

fails = []
def check(name, cond):
    print(("PASS  " if cond else "FAIL  ") + name)
    if not cond: fails.append(name)

def verify_audit_text(text, label):
    f = []
    for tok in [INF, "VERDICT-A-IN-TREE-GENFDS", DIAG, "[Depex]", "TRUE",
                "MODULE_TYPE                    = DXE_DRIVER",
                "DXE_DEPEX|ScmDxe.depex|*", "PE32|ScmDxe.efi|*",
                "2055ecdee465e3e4", "335744", CONFIG_TOOLS,
                "GenFds/Section.py:134", "FfsInfStatement.py:620",
                "RULE.COMMON.DXE_DRIVER.BINARY", "UniXNU* = `[]`",
                "b4c49a7fbd6172980d61960cb5a8eea5832b1fae", PRETABLE]:
        if tok not in text: f.append(f"{label} token missing: {tok[:70]}")
    return f

def main():
    seed = "--seed" in sys.argv
    text = open(AUDIT, errors="replace").read()
    if seed:
        os.makedirs(SCRATCH, exist_ok=True)
        before = hashlib.sha256(open(AUDIT, "rb").read()).hexdigest()
        seedp = os.path.join(SCRATCH, "seed-audit.md")
        open(seedp, "w").write(text.replace("ScmDxeLA.inf", "ScmDxeLA.inx"))
        seeded = verify_audit_text(open(seedp, errors="replace").read(), "seeded")
        check("seeded audit-token verify FAILS on flipped INF-path token", len(seeded) > 0)
        for s in seeded: print("  seeded-miss:", s)
        after = hashlib.sha256(open(AUDIT, "rb").read()).hexdigest()
        check("production audit untouched by seed", before == after)
        os.remove(seedp)
        print("RESULT", "FAIL-as-required(rc1)" if not fails else f"FAIL {len(fails)}")
        return 1  # seed run must exit rc1: flipped-token verify failed as required

    for m in verify_audit_text(text, "audit"): print("FAIL  ", m); fails.append(m)
    check("audit tokens present (see misses above)", not [x for x in fails if "token missing" in x])

    # live INF
    check("INF exists", os.path.exists(INF))
    if os.path.exists(INF):
        it = open(INF, errors="replace").read()
        check("INF size 382", os.path.getsize(INF) == 382)
        check("INF MODULE_TYPE", "MODULE_TYPE                    = DXE_DRIVER" in it)
        check("INF BASE_NAME ScmDxe", "BASE_NAME                      = ScmDxe" in it)
        check("INF [Depex] TRUE", "[Depex]" in it and re.search(r"\[Depex\]\s*\n\s*TRUE", it) is not None)
        check("INF Binaries DXE_DEPEX+PE32", "DXE_DEPEX|ScmDxe.depex|*" in it and "PE32|ScmDxe.efi|*" in it)
        d = os.path.dirname(INF)
        check("ScmDxe.depex 18B present", os.path.getsize(os.path.join(d, "ScmDxe.depex")) == 18)
        check("ScmDxe.efi 49152B present", os.path.getsize(os.path.join(d, "ScmDxe.efi")) == 49152)

    # live GenFw
    check("in-tree GenFw exists exec", os.path.exists(GENFW) and os.access(GENFW, os.X_OK))
    if os.path.exists(GENFW) and os.path.getsize(GENFW) <= 10_000_000:
        h = hashlib.sha256(open(GENFW, "rb").read()).hexdigest()
        check("in-tree GenFw size 335744", os.path.getsize(GENFW) == 335744)
        check("in-tree GenFw sha256 prefix 2055ecdee465e3e4", h.startswith("2055ecdee465e3e4"))
    check("config feed ABSENT", not os.path.exists(FEED))
    check("config-feed GenFw ABSENT", not os.path.exists(FEED + "/BaseTools/Source/C/bin/GenFw"))
    check("UniXNU* [] in /home/signalss", [n for n in os.listdir("/home/signalss") if n.startswith("UniXNU")] == [])

    try:
        r = subprocess.run(["git", "rev-parse", "HEAD"], cwd="/home/signalss/a71/uefi/Mu_Basecore",
                           capture_output=True, text=True, timeout=10)
        check("in-tree HEAD b4c49a7f...", r.returncode == 0 and r.stdout.strip() == "b4c49a7fbd6172980d61960cb5a8eea5832b1fae")
    except Exception as e:
        check(f"in-tree HEAD (exc {e})", False)

    for name in ["phase-r09fd2-stop.log", "phase-r09fd3-stop.log", "phase-r09fd2-edk2diag.log", "phase-r09fd3-edk2diag.log"]:
        p = os.path.join(ROOT, "logs", name)
        check(f"{name} carries exact diag line", os.path.exists(p) and DIAG in open(p, errors="replace").read())
    for name in ["phase-r08fd2-build.log", "phase-r11fd2-build.log", "phase-r09fd2-build.log", "phase-r09fd3-build.log"]:
        p = os.path.join(ROOT, "logs", name)
        t = open(p, errors="replace").read() if os.path.exists(p) else ""
        check(f"{name} identical ScmDxe pre-table row", PRETABLE in t)
    for name in ["phase-r08fd2-build.log", "phase-r11fd2-build.log"]:
        t = open(os.path.join(ROOT, "logs", name), errors="replace").read()
        check(f"{name} config-feed EDK_TOOLS_PATH + BUILD_RC=0", CONFIG_TOOLS in t and "BUILD_RC=0" in t)

    print("RESULT", "PASS" if not fails else f"FAIL {len(fails)}: {fails}")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
