#!/usr/bin/env python3
"""R09FD3 harness (stdlib only, host-only) — STOP mode.

R09FD3 lane (MODE-B consistent in-tree feed retry) ended STOP NEGATIVE
(ScmDxeLA PE32/DXE_DEPEX diag repeats on pure in-tree feed, see
R09FD3-AUDIT.md): no FD/img produced. Normal mode verifies the STOP
deliverable state, not a packed image: img ABSENT, canonical FD pinned,
MODE-B evidence (config feed absent, scratch-only EDK_TOOLS_PATH /
PACKAGES_PATH, zero UniXNU refs), patch phase applied exactly as
approved, BUILD_RC=1 with exact ScmDxe line, live sentinels pristine.

Seed (--seed): audit copied to tmp/phase-r09fd3/, token STOP NEGATIVE
flipped to STOP POSITXVE in the copy, seeded audit-token verify must
FAIL rc1; production audit untouched (sha before/after), seed removed.

Exit: 0 PASS, 1 FAIL, 2 BLOCKED. (--seed returns 1 by design on success.)
"""
import argparse
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-r09fd3"
IMG = ROOT / "out/Mu-a71-boot-r09rev.img"
AUDIT = ROOT / "R09FD3-AUDIT.md"
LIVE = Path("/home/signalss/a71/uefi")
CANON_FD = ROOT / "out/SILICIUM_UEFI-windows11.fd"
CANON_FD_SHA = "b6444567515dec196b9ff4b470385e938053e1e95f454dacd1640df720132a82"
FD_SIZE = 3145728
SENTINELS = {
    "Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c":
        "3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99",
    "Platforms/Samsung/a71Pkg/a71.dsc":
        "ed82f9d778b5f1686f38a1ba926e68d7c3c4a7bc169d48863dc750f11f58cc53",
    "Platforms/Samsung/a71Pkg/a71.fdf":
        "1d943f434b078f9ef73dc78ab02ba135d7cba278f75472c126061879d096687f",
    "Platforms/Samsung/a71Pkg/Include/DXE.inc":
        "80118fd8ebe510beb1e9b1685477fc74c4fc850d7062f240c56bbab2cb94dac3",
    "Platforms/Samsung/a71Pkg/Include/APRIORI.inc":
        "44be34747174be651f55b379a536f8af00121af72571d88e2417ed2fd56ba55a",
    "Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc":
        "8938eec290b9e4c9e478c75f9ca948156b067a5e11e3b5bfb6dfeb2f2ee48132",
}
SCM_LINE = ("File Type 'PE32' of File ScmDxe.efi in "
            "Binaries/a71/QcomPkg/Drivers/TzDxe/ScmDxeLA.inf is not same "
            "with file type 'DXE_DEPEX' from Rule in FDF")
AUDIT_TOKENS = (
    "STOP NEGATIVE",
    "MODE-B",
    "UniXNU* names=[]",
    "mu_basecore-8f10084c",
    "b4c49a7fbd6172980d61960cb5a8eea5832b1fae",
    SCM_LINE,
    "OMIT R09 step207",
    '0x97700000, 0x03000000',
    "if false; then",
    "V-R09only",
    "Heap 2/1",
    "87 both methods",
    "NOT a fix",
)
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
    print(f"BLOCKED  {label}  {detail}")


def check_audit_text(tag, t):
    start = len(fails)
    for tok in AUDIT_TOKENS:
        check(f"{tag} audit token {tok[:40]}", tok in t)
    return len(fails) > start


def normal():
    check("STOP img absent (no PASS pack)", not IMG.exists(), str(IMG))
    if CANON_FD.exists():
        d = CANON_FD.read_bytes()
        check("canonical FD sha pinned", hashlib.sha256(d).hexdigest() == CANON_FD_SHA,
              hashlib.sha256(d).hexdigest()[:12])
        check("canonical FD size pinned", len(d) == FD_SIZE, str(len(d)))
    else:
        block("canonical FD", "missing")
    script = (ROOT / "scripts/fd-build-windows11.sh").read_text(errors="ignore").splitlines()
    check("canonical script line207 untouched",
          len(script) >= 207 and script[206].strip() ==
          'apply_patch memmap-fwregions "$PATCH_FW" "$MEMMAP_C_REL" fatal',
          script[206].strip()[:60] if len(script) >= 207 else "short")
    if AUDIT.exists():
        check_audit_text("live", AUDIT.read_text(errors="ignore"))
    else:
        block("audit", f"missing {AUDIT}")
    logs = ROOT / "logs"

    def logtext(name):
        p = logs / name
        if p.exists():
            return p.read_text(errors="ignore")
        block(f"log {name}", "missing")
        return ""

    gate = logtext("phase-r09fd3-gate.log")
    check("gate sentinel pin present",
          "3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99" in gate)
    check("gate MODE-B evidence (UniXNU absent, disk, HEAD)",
          "UniXNU* names=[]" in gate and "10099458048" in gate
          and "b4c49a7fbd6172980d61960cb5a8eea5832b1fae" in gate
          and "feed_exists=False" in gate)
    pre = logtext("phase-r09fd3-prestage.log")
    check("prestage scratch GenFw exec rc0",
          "GENFW_EXEC_OK" in pre and "PRESTAGE_RC=0" in pre)
    dep = logtext("phase-r09fd3-depprobe.log")
    check("depprobe PASS + literal208 rc1",
          "probe PASS" in dep and "literal208_rc=1" in dep)
    check("depprobe heap literal rc1 handled",
          "heapfix_literal_rc=1" in dep and "heap2_literal_rc=1" in dep)
    bld = logtext("phase-r09fd3-build.log")
    check("build patch phase: msa+reanchored reserved+reserved2 applied",
          "PATCH memmap-msa applied" in bld and "PATCH memmap-reserved applied" in bld
          and "PATCH memmap-reserved2 applied" in bld)
    check("build: no fwregions/heap-fix applied lines",
          "applying a71pkg-memmap-fwregions.patch" not in bld
          and "PATCH memmap-heap-fix applied" not in bld
          and "PATCH memmap-heap2-fix applied" not in bld)
    check("build: U1 greps passed (xhci step reached)", "PATCH xhci-input applied" in bld)
    check("build: U2 else-WARN marker", "WARN heap2-gate:" in bld)
    check("build MODE-B scratch EDK_TOOLS_PATH, zero UniXNU",
          "EDK_TOOLS_PATH   = /home/signalss/galaxy-a71-win11arm/tmp/phase-r09fd3/uefi/Mu_Basecore/BaseTools" in bld
          and "UniXNU" not in bld)
    check("build PACKAGES_PATH scratch-only Mu_Basecore",
          "PACKAGES_PATH    = /home/signalss/galaxy-a71-win11arm/tmp/phase-r09fd3/uefi:" in bld
          and "/home/signalss/galaxy-a71-win11arm/tmp/phase-r09fd3/uefi/Mu_Basecore:" in bld)
    check("build rc1 STOP line", "BUILD_RC=1" in bld and "BLOCKED: EDK2 build failed" in bld)
    sd = logtext("phase-r09fd3-scriptdiff.log")
    check("scriptdiff omit207 + U1 + U2-A tokens",
          "OMIT R09 step207" in sd and "0x97700000, 0x03000000" in sd
          and "if false; then" in sd)
    diag = logtext("phase-r09fd3-edk2diag.log")
    check("diag exact ScmDxeLA line repeats (MODE-B)", SCM_LINE in diag and "DIAG_RC=1" in diag)
    stop = logtext("phase-r09fd3-stop.log")
    check("stop exact ScmDxeLA line + MODE-B token",
          SCM_LINE in stop and "STOP NEGATIVE reason:" in stop and "MODE-B" in stop)
    sa = logtext("phase-r09fd3-sentinel-after.log")
    check("sentinel-after pin + source count 87",
          "3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99" in sa
          and "source_count=87" in sa)
    for rel, sha in SENTINELS.items():
        p = LIVE / rel
        if p.exists():
            check(f"sentinel untouched {rel.split('/')[-1]}",
                  hashlib.sha256(p.read_bytes()).hexdigest() == sha)
        else:
            block(f"sentinel {rel}", "missing")


def seed():
    if not AUDIT.exists():
        block("seed audit", "missing")
        print("RESULT BLOCKED")
        return 2
    prod_before = hashlib.sha256(AUDIT.read_bytes()).hexdigest()
    t = AUDIT.read_text(errors="ignore")
    assert "STOP NEGATIVE" in t
    t2 = t.replace("STOP NEGATIVE", "STOP POSITXVE")
    SCRATCH.mkdir(parents=True, exist_ok=True)
    seed_path = SCRATCH / "seed-audit.md"
    seed_path.write_text(t2)
    try:
        seeded_fails = check_audit_text("seeded", seed_path.read_text(errors="ignore"))
    finally:
        seed_path.unlink(missing_ok=True)
    prod_ok = hashlib.sha256(AUDIT.read_bytes()).hexdigest() == prod_before
    check("seed production audit untouched", prod_ok)
    check("seed tmp copy removed", not seed_path.exists())
    try:
        SCRATCH.rmdir()
    except OSError:
        pass
    if seeded_fails and prod_ok and not blocked:
        print("seeded verify FAILed as required (rc1 by design)")
        print("RESULT FAIL (seeded copy, rc=1 as required)")
        return 1
    print("RESULT FAIL (seed did not discriminate)")
    return 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true",
                    help="flip STOP token in tmp audit copy; seeded verify must FAIL")
    args = ap.parse_args()
    if args.seed:
        return seed()
    normal()
    if blocked:
        print("RESULT BLOCKED")
        return 2
    print("RESULT " + ("FAIL" if fails else "PASS") + (f" ({len(fails)} fails)" if fails else ""))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
