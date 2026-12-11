#!/usr/bin/env python3
"""FD11DEFINT harness (stdlib only).

Checks live scripts/fd-build-windows11.sh after fd11-defaults.patch
applied: new sha recorded, bash -n rc0, merged8 default present /
merged6 default gone, heap2 gate+slot intact, obsolete pending doc
gone, stack order + iasl/vendor/output intact. Gate simulation
extracts fail()/MERGED6_DSL=/heap2-gate/DSDT-existence lines VERBATIM
from live script into tmp mini-scripts:
 (a) no MERGED* env -> merged8 default resolves, existence passes rc0
 (b) MERGED8_DSDT=/nonexistent -> rc1 BLOCKED listing path
 (c) heap2 patch present, no override -> gate passes rc0
 plus absent-heap2 blocks, override=1 bypass, MERGED6_DSDT force.
Seed mode --seed: removes merged8 default line from tmp copy;
token checks must FAIL rc1. Scratch tmp/phase-fd11defint/, self-removed.
"""
import hashlib, os, shutil, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LIVE = ROOT / "scripts" / "fd-build-windows11.sh"
PATCHF = ROOT / "patches" / "fd11-defaults.patch"
SCRATCH_BASE = ROOT / "tmp" / "phase-fd11defint"
HEAP2_REAL = ROOT / "patches" / "memmap-heap2-fix.patch"
MERGED8_REAL = ROOT / "acpi" / "merged8" / "a71-merged8.dsl"
MERGED6_REAL = ROOT / "acpi" / "merged6" / "a71-merged6.dsl"
DEFAULT_LINE = ('MERGED6_DSL="${MERGED8_DSDT:-${MERGED7_DSDT:-'
                '${MERGED6_DSDT:-$ROOT/acpi/merged8/a71-merged8.dsl}}}"')
OLD_DEFAULT_LINE = ('MERGED6_DSL="${MERGED8_DSDT:-${MERGED7_DSDT:-'
                    '${MERGED6_DSDT:-$ROOT/acpi/merged6/a71-merged6.dsl}}}"')
GATE_LINE = 'if [ ! -f "$PATCH_HEAP2" ] && [ "${FD11_ALLOW_NO_HEAP2:-}" != "1" ]; then'
SLOT_LINE = 'apply_patch memmap-heap2-fix "$PATCH_HEAP2" "$MEMMAP_C_REL" fatal'
DROP_ENV = {"MERGED8_DSDT", "MERGED7_DSDT", "MERGED6_DSDT", "FD11_ALLOW_NO_HEAP2"}

def run(cmd, env=None):
    return subprocess.run(cmd, capture_output=True, text=True, env=env)

def bashn(path):
    r = run(["bash", "-n", str(path)])
    return r.returncode == 0, r

def check_text(text):
    fails = []
    def chk(cond, label):
        print(f"{'ok' if cond else 'FAIL'}: {label}")
        if not cond: fails.append(label)
    chk(DEFAULT_LINE in text, "merged8 default line present (live patched)")
    chk(OLD_DEFAULT_LINE not in text, "old merged6 default line gone")
    chk(GATE_LINE in text, "heap2 pre-copy gate line intact")
    chk(SLOT_LINE in text, "heap2 slot 9c apply intact")
    chk("FD11_ALLOW_NO_HEAP2" in text, "override retained (backward compat)")
    chk("GCD verdict pending: build BLOCKED until heap2 patch lands" not in text,
        "obsolete gate doc gone")
    chk("is ABSENT at FD11 script-write time" not in text, "obsolete header doc gone")
    chk("(GCD verdict pending)" not in text, "obsolete slot WARN doc gone")
    chk("default acpi/merged8/a71-merged8.dsl" in text,
        "DSDT fail message lists merged8 default path")
    heap = text.find('apply_patch memmap-heap-fix "$PATCH_HEAP"')
    heap2 = text.find(SLOT_LINE)
    xhci = text.find('apply_patch xhci-input "$PATCH_XHCI"')
    dwc3 = text.find('apply_patch dwc3-host "$PATCH_DWC3"')
    chk(0 < heap < heap2 < xhci < dwc3, "stack order heap(9b)<heap2(9c)<xhci(10)<dwc3(11)")
    iasl = [ln for ln in text.splitlines() if ln.startswith("iasl ")]
    chk(len(iasl) == 1 and "-vw 6035" in iasl[0] and iasl[0].index("-vw 6035") < iasl[0].index("-p"),
        "iasl -vw 6035 line intact")
    chk('cp -a "$FD11_VENDOR_DWC3"/. "$UEFI/Binaries/"' in text, "dwc3 vendor cp intact")
    chk("SILICIUM_UEFI-windows11.fd" in text, "output windows11.fd intact")
    return fails

def extract_lines(text):
    lines = text.splitlines()
    fail_def = next(ln for ln in lines if ln.startswith("fail()"))
    default = next(ln for ln in lines if ln.startswith("MERGED6_DSL="))
    gi = lines.index(GATE_LINE)
    gate = lines[gi:gi + 3]
    exist = next(ln for ln in lines if ln.startswith('[ -f "$MERGED6_DSL" ]'))
    return fail_def, default, gate, exist

def gate_sim(text, work, fails):
    fail_def, default, gate, exist = extract_lines(text)
    absent_heap2 = work / "no-heap2.patch"
    def mini(heap2):
        body = ["#!/usr/bin/env bash", "set -euo pipefail",
                f'ROOT="{ROOT}"', f'PATCH_HEAP2="{heap2}"',
                fail_def, default, *gate, exist,
                'echo "GATE-PASSED MERGED6_DSL=$MERGED6_DSL"']
        p = work / "gate-sim.sh"; p.write_text("\n".join(body) + "\n"); return p
    def case(label, heap2, extra, want_rc, want_substr):
        env = {k: v for k, v in os.environ.items() if k not in DROP_ENV}
        env.update(extra)
        r = run(["bash", str(mini(heap2))], env=env)
        out = r.stdout + r.stderr
        ok = r.returncode == want_rc and want_substr in out
        print(f"{'ok' if ok else 'FAIL'}: gate-sim {label} (rc={r.returncode}, want={want_rc}, substr={want_substr!r})")
        if not ok:
            fails.append(f"gate-sim {label}"); print(out)
    case("(a) no MERGED env -> merged8 default exists passes", HEAP2_REAL, {}, 0,
         f"GATE-PASSED MERGED6_DSL={MERGED8_REAL}")
    case("(b) MERGED8_DSDT=/nonexistent -> rc!=0 lists path", HEAP2_REAL,
         {"MERGED8_DSDT": "/nonexistent"}, 1, "BLOCKED: MERGED8_DSDT/MERGED7_DSDT/MERGED6_DSDT missing: /nonexistent")
    case("(c) heap2 present no override -> gate passes", HEAP2_REAL, {}, 0, "GATE-PASSED")
    case("absent heap2 no override blocks", absent_heap2, {}, 1, "BLOCKED: heap2-gate:")
    case("absent heap2 override=1 backward-compat passes", absent_heap2,
         {"FD11_ALLOW_NO_HEAP2": "1"}, 0, "GATE-PASSED")
    case("MERGED6_DSDT forces merged6", HEAP2_REAL, {"MERGED6_DSDT": str(MERGED6_REAL)}, 0,
         f"GATE-PASSED MERGED6_DSL={MERGED6_REAL}")

def cleanup(work):
    shutil.rmtree(work, ignore_errors=True)
    try: SCRATCH_BASE.rmdir()
    except OSError: pass

def main():
    seed = "--seed" in sys.argv[1:]
    work = SCRATCH_BASE / ("seed" if seed else "harness")
    cleanup(work); work.mkdir(parents=True, exist_ok=True)
    fails = []
    try:
        text = LIVE.read_text()
        sha = hashlib.sha256(LIVE.read_bytes()).hexdigest()
        ok, r = bashn(LIVE)
        print(f"live sha256={sha} bash-n {'ok' if ok else 'FAIL'} rc={r.returncode}")
        if not ok: fails.append("bash -n live"); print(r.stderr)
        patch_text = PATCHF.read_text()
        chk = lambda c, l: (print(f"{'ok' if c else 'FAIL'}: {l}"), None if c else fails.append(l))[1]
        chk(any(DEFAULT_LINE in ln for ln in patch_text.splitlines() if ln.startswith("+")),
            "patch file adds merged8 default line")
        removed = [ln for ln in patch_text.splitlines() if ln.startswith("-") and not ln.startswith("---")]
        chk(not any(ln.startswith("-" + GATE_LINE) for ln in removed), "patch does not remove heap2 gate line")
        chk(not any("apply_patch memmap-heap2-fix" in ln for ln in removed), "patch does not remove heap2 slot apply")
        # token-diff guard: non-comment removed lines in patch are only the 3 expected
        noncomment_removed = [ln[1:] for ln in removed if not ln[1:].lstrip().startswith("#")]
        chk(len(noncomment_removed) == 4 and OLD_DEFAULT_LINE in noncomment_removed
            and sum("heap2-gate:" in ln for ln in noncomment_removed) == 2
            and any(ln.startswith('[ -f "$MERGED6_DSL" ]') for ln in noncomment_removed),
            f"patch non-comment removals ==4 defaults/fail/warn-lines only (got {len(noncomment_removed)})")
        if seed:
            lines = [ln for ln in text.splitlines() if ln.strip() != DEFAULT_LINE]
            seeded = work / "fd-build-windows11-seeded.sh"
            seeded.write_text("\n".join(lines) + "\n")
            ok3, r3 = bashn(seeded)
            print(f"seed: default line removed, bash -n rc={r3.returncode}")
            sf = check_text(seeded.read_text())
            if sf:
                print(f"SEED FAIL as expected ({len(sf)} asserts): " + "; ".join(sf)); return 1
            print("SEED UNEXPECTEDLY PASSED"); return 0
        fails += check_text(text)
        gate_sim(text, work, fails)
        if fails:
            print(f"FAIL ({len(fails)}): " + "; ".join(fails)); return 1
        print("PASS"); return 0
    finally:
        cleanup(work)

if __name__ == "__main__":
    sys.exit(main())
