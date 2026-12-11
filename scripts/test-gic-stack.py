#!/usr/bin/env python3
"""GIC timer patch stacked into FD6 stack — dry-run harness (lane BQ). Stdlib only, host-only, no FD build.

Rebuilds a minimal mirror in tmp/phase-gicstack/ from the source Mu tree
(copy every file touched by the stack patches, paths extracted from patch
headers, preserving relative paths; parent dirs created for files a patch
creates), applies the FD6 stack in order with gic-timer-fix LAST, then:

  - asserts every fatal patch rc==0 (modem comment patch attempted non-fatally),
  - parses final a71.dsc + effective PCD chain
    (ArmPkg.dec defaults <- MooreaPkg.dsc.inc <- a71Pkg/a71.dsc) and asserts
    Virt=19, Hyp=16, Sec=17, Intr=18 (acpi/GIC-AUDIT.md items 12-15),
  - parses MemoryMapLib.c gMemoryDescriptor[] and asserts count == 89
    (proves the memmap stack stayed coherent under the gic patch),
  - internal negative control: rebuilds the same mirror WITHOUT the gic
    patch and asserts the Virt/Hyp PCD checks FAIL there (defaults 27/26).
    Overall PASS requires the stacked tree PASS and the seed tree FAIL.

Usage:
  test-gic-stack.py [--mu-src DIR] [--alt-order] [--seed-only]
    --alt-order  gic patch right after windows-acpi (instead of LAST)
    --seed-only  run only the gic-dropped tree as primary; expect FAIL/exit 1
Source tree: --mu-src > env MU_SILICIUM_SRC > config/a71.env > /home/signalss/a71/uefi
Exit: 0 PASS, 1 FAIL, 2 BLOCKED (missing input).
Audit: acpi/GIC-STACK-AUDIT.md
"""
import argparse, os, re, shutil, subprocess, sys
from pathlib import Path

# label, patch file, fatal? (modem is comment-only/non-fatal, as in FD5/FD6 scripts)
STACK = [
    ("windows-acpi",     "a71pkg-windows-acpi.patch",        True),
    ("moorea-fixed-acpi","a71pkg-moorea-fixed-acpi.patch",   True),
    ("memmap-msa",       "a71pkg-memmap-msa.patch",          True),
    ("memmap-fwregions", "a71pkg-memmap-fwregions.patch",    True),
    ("memmap-reserved",  "a71pkg-memmap-reserved.patch",     True),
    ("memmap-reserved2", "a71pkg-memmap-reserved2.patch",    True),
    ("memmap-modem",     "a71pkg-memmap-modem.patch",        False),
    ("gic-timer-fix",    "a71pkg-gic-timer-fix.patch",       True),
]
# Parse-only context files (not patch-touched): effective-PCD chain inputs.
CONTEXT = [
    "Silicon/Qualcomm/MooreaPkg/MooreaPkg.dsc.inc",  # Sec=17/Intr=18 overrides
    "Mu_Basecore/ArmPkg/ArmPkg.dec",                  # Virt=27/Hyp=26 defaults
]
EXPECT_PCD = {"PcdArmArchTimerSecIntrNum": 17, "PcdArmArchTimerIntrNum": 18,
              "PcdArmArchTimerVirtIntrNum": 19, "PcdArmArchTimerHypIntrNum": 16}
EXPECT_DESCRIPTORS = 89
DESC_RE = re.compile(  # same descriptor shape as scripts/test-fd5.py
    r'\{\s*"([^"]+)"\s*,\s*(0x[0-9a-fA-F]+)\s*,\s*(0x[0-9a-fA-F]+)\s*,'
    r'\s*(\w+)\s*,\s*(\w+)\s*,\s*(\w+)\s*,\s*(\w+)\s*,\s*(\w+)\s*\}')
A71_DSC = "Platforms/Samsung/a71Pkg/a71.dsc"
MEMMAP_C = "Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c"
NEW_INF = "Silicium-ACPI/Platforms/Samsung/a71/AcpiTables.inf"  # created by windows-acpi

fails = []
def check(label, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {label}" + (f"  {detail}" if detail else ""))
    if not ok:
        fails.append(label)
    return ok

def patch_paths(patch_file):
    out = []
    for line in Path(patch_file).read_text(errors="replace").splitlines():
        m = re.match(r'^\+\+\+ b/(.+)$', line) or re.match(r'^--- a/(.+)$', line)
        if m and m.group(1) != "/dev/null" and m.group(1) not in out:
            out.append(m.group(1))
    return out

def parse_overrides(text):
    out = {}
    for i, line in enumerate(text.splitlines(), 1):
        m = re.search(r'\b(Pcd\w+)\|([^\s|#]+)', line)
        if m:
            out[m.group(1)] = (m.group(2), i)
    return out

def parse_dec_defaults(text):
    out = {}
    for i, line in enumerate(text.splitlines(), 1):
        m = re.search(r'\b(Pcd\w+)\|([^|]+)\|[^|]+\|', line)
        if m:
            out[m.group(1)] = (m.group(2).strip(), i)
    return out

def effective_pcds(mirror):
    """ArmPkg.dec defaults <- MooreaPkg.dsc.inc <- a71.dsc (later file wins)."""
    eff, src = {}, {}
    for label, rel, parser in (("ArmPkg.dec", CONTEXT[1], parse_dec_defaults),
                               ("MooreaPkg.dsc.inc", CONTEXT[0], parse_overrides),
                               ("a71.dsc", A71_DSC, parse_overrides)):
        for name, (val, ln) in parser((mirror / rel).read_text(errors="replace")).items():
            eff[name] = val; src[name] = f"{label}:{ln}"
    return eff, src

def a71_pcds(mirror):
    return parse_overrides((mirror / A71_DSC).read_text(errors="replace"))

def build_and_apply(mode, stack, mu, proj, scratch):
    """Fresh minimal mirror at scratch/<mode>/uefi; apply stack; return (mirror, rc-map)."""
    mirror = scratch / mode / "uefi"
    if mirror.parent.exists():
        shutil.rmtree(mirror.parent)
    mirror.mkdir(parents=True)
    touched = []
    for _label, pf, _fatal in stack:
        for p in patch_paths(proj / "patches" / pf):
            if p not in touched:
                touched.append(p)
    for rel in touched + CONTEXT:
        src = mu / rel
        if src.exists():
            dst = mirror / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)
        else:  # file created by a patch (e.g. AcpiTables.inf): parent dir only
            (mirror / rel).parent.mkdir(parents=True, exist_ok=True)
            print(f"  mirror: {rel} absent in source (patch-created), dir prepared")
    print(f"  mirror files: {sorted(str(p.relative_to(mirror)) for p in mirror.rglob('*') if p.is_file())}")
    rcs = {}
    for label, pf, fatal in stack:
        r = subprocess.run(["patch", "--batch", "-p1", "-d", str(mirror),
                            "-i", str(proj / "patches" / pf)], capture_output=True, text=True)
        rcs[label] = (r.returncode, fatal)
        out = (r.stdout + r.stderr).strip().replace("\n", "; ")
        print(f"  PATCH {label} rc={r.returncode} {'(non-fatal)' if not fatal else ''} {out}")
    return mirror, rcs

def evaluate(mode, mirror, rcs, expect_gic_pass):
    """Assert stack rc0 + PCDs + descriptors. Returns (gic_ok, desc_ok)."""
    print(f"--- {mode} tree ---")
    for label, (rc, fatal) in rcs.items():
        if fatal:
            check(f"{mode}: patch {label} rc0", rc == 0, f"rc={rc}")
        else:
            print(f"INFO  {mode}: patch {label} rc={rc} (non-fatal, comment-only)")
    rej = [str(p.relative_to(mirror)) for p in mirror.rglob("*.rej")]
    check(f"{mode}: no .rej files", not rej, f"rej={rej}")
    check(f"{mode}: patch-created {NEW_INF} exists", (mirror / NEW_INF).exists())
    eff, src = effective_pcds(mirror)
    a71 = a71_pcds(mirror)
    print(f"  effective PCD sources: " + ", ".join(f"{k.split('Timer')[-1]}={src.get(k)}" for k in EXPECT_PCD))
    gic_ok = True
    for name, exp in EXPECT_PCD.items():
        got = eff.get(name)
        try:
            got_i = int(got, 0)
        except Exception:
            got_i = None
        ok = (got_i == exp)
        gic_ok &= ok
        check(f"{mode}: effective {name} == {exp}", ok, f"got={got!r} from {src.get(name)}")
    # Virt/Hyp must be set in a71.dsc itself (not merely inherited defaults)
    for name, exp in (("PcdArmArchTimerVirtIntrNum", 19), ("PcdArmArchTimerHypIntrNum", 16)):
        v = a71.get(name)
        check(f"{mode}: a71.dsc sets {name} == {exp}", bool(v) and v[0] == str(exp),
              f"a71.dsc={v!r} line={v[1] if v else None}")
    n_desc = len(DESC_RE.findall((mirror / MEMMAP_C).read_text(errors="replace")))
    desc_ok = (n_desc == EXPECT_DESCRIPTORS)
    check(f"{mode}: MemoryMapLib descriptor count == {EXPECT_DESCRIPTORS}", desc_ok, f"count={n_desc}")
    return gic_ok, desc_ok

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mu-src", default=None)
    ap.add_argument("--alt-order", action="store_true",
                    help="gic patch right after windows-acpi instead of LAST")
    ap.add_argument("--seed-only", action="store_true",
                    help="primary tree drops the gic patch (expect FAIL, exit 1)")
    args = ap.parse_args()

    proj = Path(__file__).resolve().parent.parent
    mu = args.mu_src or os.environ.get("MU_SILICIUM_SRC")
    if not mu:
        env = proj / "config/a71.env"
        if env.exists():
            m = re.search(r'^MU_SILICIUM_SRC=(\S+)', env.read_text(), re.M)
            mu = m.group(1) if m else None
    mu = Path(mu or "/home/signalss/a71/uefi")
    scratch = proj / "tmp/phase-gicstack"
    assert scratch.resolve().is_relative_to((proj / "tmp").resolve()), f"unsafe scratch {scratch}"

    missing = [str(mu / p) for p in CONTEXT + [A71_DSC, MEMMAP_C] if not (mu / p).exists()]
    missing += [str(proj / "patches" / pf) for _l, pf, _f in STACK if not (proj / "patches" / pf).exists()]
    if missing:
        print("BLOCKED missing input(s): " + ", ".join(missing)); return 2
    if shutil.which("patch") is None:
        print("BLOCKED patch(1) not found"); return 2

    stack = list(STACK)
    if args.alt_order:
        gic = stack.pop()  # gic-timer-fix is last in STACK
        stack.insert(1, gic)  # right after windows-acpi
    mode_line = ("alt-order: windows-acpi -> gic-timer-fix -> moorea-fixed-acpi -> memmap-* (modem last-but-gic)"
                 if args.alt_order else
                 "stacked: windows-acpi -> moorea-fixed-acpi -> msa -> fwregions -> reserved -> reserved2 -> modem(non-fatal) -> gic-timer-fix LAST")
    print(f"MODE: {mode_line} | internal negative control: same stack minus gic-timer-fix must FAIL Virt/Hyp")
    print(f"SRC: MU_SILICIUM_SRC={mu} (default /home/signalss/a71/uefi)")

    primary_mode = "alt" if args.alt_order else "stacked"
    if args.seed_only:
        stack = [s for s in stack if s[0] != "gic-timer-fix"]
        print("MODE: seed-only (gic patch dropped from primary stack; PCD asserts must FAIL)")

    mirror, rcs = build_and_apply(primary_mode, stack, mu, proj, scratch)
    gic_ok, _desc_ok = evaluate(primary_mode, mirror, rcs, expect_gic_pass=not args.seed_only)
    primary_fails = list(fails)

    if not args.seed_only:
        seed_stack = [s for s in stack if s[0] != "gic-timer-fix"]
        print("--- internal negative control: gic patch dropped ---")
        seed_mirror, seed_rcs = build_and_apply("seed", seed_stack, mu, proj, scratch)
        before = len(fails)
        evaluate("seed", seed_mirror, seed_rcs, expect_gic_pass=False)
        seed_fails = fails[before:]
        del fails[before:]  # seed failures are expected, not primary failures
        virt_hyp_fail = any("VirtIntrNum" in f or "HypIntrNum" in f for f in seed_fails)
        check("negative control: seed tree FAILS Virt/Hyp PCD asserts (gic dropped)", virt_hyp_fail,
              f"seed failures={seed_fails}")
        check("negative control: seed tree memmap still 89 (failure isolated to gic patch)",
              not any("descriptor count" in f for f in seed_fails))

    ok = not fails
    print(f"RESULT {'PASS' if ok else 'FAIL'} primary_mode={primary_mode} "
          f"primary_fails={primary_fails if primary_fails else 'none'}")
    return 0 if ok else 1

if __name__ == "__main__":
    sys.exit(main())
