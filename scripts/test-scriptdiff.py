#!/usr/bin/env python3
"""SCRIPTDIFF harness (stdlib only).

Checks live scripts/fd-build-windows11.sh (read-only), applies
patches/fd11-defaults.patch to a tmp copy under tmp/phase-scriptdiff/,
then: bash -n live+patched rc0, token asserts (merged8 default line,
heap2 gate + slot intact, override retained, obsolete doc gone, step
order unchanged), and a dry-gate simulation extracting the pre-copy
gate lines verbatim from the patched tmp script (absent-env case with
the landed heap2 patch passes rc0; absent heap2 blocks; override=1
still bypasses; missing default DSDT fails listing expected path).

Seed mode: python3 scripts/test-scriptdiff.py --seed
Removes the merged8 default line from a tmp patched copy; token
checks must FAIL (exit 1).
Scratch: only tmp/phase-scriptdiff/harness|seed, self-removed.
"""
import hashlib
import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LIVE = ROOT / "scripts" / "fd-build-windows11.sh"
PATCHF = ROOT / "patches" / "fd11-defaults.patch"
SCRATCH_BASE = ROOT / "tmp" / "phase-scriptdiff"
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


def apply_patch(work):
    dest = work / "scripts" / "fd-build-windows11.sh"
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(LIVE, dest)
    # ponytail: fd11-defaults.patch already landed in live (merged8
    # default); re-applying auto-reverses. Patched tmp = live copy.
    if DEFAULT_LINE in dest.read_text() and OLD_DEFAULT_LINE not in dest.read_text():
        print("patch already applied in live (merged8 default landed); "
              "patched tmp = live copy")
        return True, dest
    r = run(["patch", "--batch", "-p1", "-d", str(work), "-i", str(PATCHF)])
    print(f"patch apply rc={r.returncode}: {r.stdout.strip()} {r.stderr.strip()}")
    return r.returncode == 0, dest


def check_patched(text):
    """Return list of failed labels for the patched script text."""
    fails = []

    def chk(cond, label):
        print(f"{'ok' if cond else 'FAIL'}: {label}")
        if not cond:
            fails.append(label)

    chk(DEFAULT_LINE in text, "merged8 default line present")
    chk(OLD_DEFAULT_LINE not in text, "old merged6 default line gone")
    chk(GATE_LINE in text, "heap2 pre-copy gate line intact")
    chk(SLOT_LINE in text, "heap2 slot 9c apply intact")
    chk("FD11_ALLOW_NO_HEAP2" in text, "override retained (backward compat)")
    chk("GCD verdict pending: build BLOCKED until heap2 patch lands" not in text,
        "obsolete gate doc gone (pending/blocked)")
    chk("is ABSENT at FD11 script-write time" not in text,
        "obsolete header doc gone (absent at script-write)")
    chk("(GCD verdict pending)" not in text, "obsolete slot WARN doc gone")
    chk("default acpi/merged8/a71-merged8.dsl" in text,
        "DSDT fail message lists merged8 default path")
    heap = text.find('apply_patch memmap-heap-fix "$PATCH_HEAP"')
    heap2 = text.find(SLOT_LINE)
    xhci = text.find('apply_patch xhci-input "$PATCH_XHCI"')
    dwc3 = text.find('apply_patch dwc3-host "$PATCH_DWC3"')
    chk(0 < heap < heap2 < xhci < dwc3,
        "stack order heap-fix(9b) < heap2(9c) < xhci(10) < dwc3(11)")
    iasl = [ln for ln in text.splitlines() if ln.startswith("iasl ")]
    chk(len(iasl) == 1 and "-vw 6035" in iasl[0] and "-p" in iasl[0]
        and iasl[0].index("-vw 6035") < iasl[0].index("-p"),
        "iasl -vw 6035 line intact")
    chk('cp -a "$FD11_VENDOR_DWC3"/. "$UEFI/Binaries/"' in text,
        "dwc3 vendor cp line intact")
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


def gate_sim(patched_text, work, fails):
    fail_def, default, gate, exist = extract_lines(patched_text)
    empty_root = work / "emptyroot"
    empty_root.mkdir(parents=True, exist_ok=True)
    absent_heap2 = work / "no-heap2.patch"

    def mini(root, heap2):
        body = ["#!/usr/bin/env bash", "set -euo pipefail",
                f'ROOT="{root}"', f'PATCH_HEAP2="{heap2}"',
                fail_def, default, *gate, exist,
                'echo "GATE-PASSED MERGED6_DSL=$MERGED6_DSL"']
        p = work / "gate-sim.sh"
        p.write_text("\n".join(body) + "\n")
        return p

    def case(label, root, heap2, extra_env, want_rc, want_substr):
        env = {k: v for k, v in os.environ.items() if k not in DROP_ENV}
        env.update(extra_env)
        r = run(["bash", str(mini(root, heap2))], env=env)
        out = r.stdout + r.stderr
        ok = r.returncode == want_rc and want_substr in out
        print(f"{'ok' if ok else 'FAIL'}: gate-sim {label} "
              f"(rc={r.returncode}, want {want_rc}, substr {want_substr!r})")
        if not ok:
            fails.append(f"gate-sim {label}")
            print(out)

    case("absent-env, heap2 landed, merged8 default", ROOT, HEAP2_REAL, {},
         0, f"GATE-PASSED MERGED6_DSL={MERGED8_REAL}")
    case("absent heap2, no override blocks", ROOT, absent_heap2, {},
         1, "BLOCKED: heap2-gate:")
    case("absent heap2, override=1 backward-compat", ROOT, absent_heap2,
         {"FD11_ALLOW_NO_HEAP2": "1"}, 0, "GATE-PASSED")
    case("absent-env, default merged8 missing lists path", empty_root,
         HEAP2_REAL, {}, 1,
         f"{empty_root}/acpi/merged8/a71-merged8.dsl")
    case("MERGED6_DSDT forces merged6 (backward compat)", ROOT, HEAP2_REAL,
         {"MERGED6_DSDT": str(MERGED6_REAL)}, 0,
         f"GATE-PASSED MERGED6_DSL={MERGED6_REAL}")


def cleanup(work):
    shutil.rmtree(work, ignore_errors=True)
    try:
        SCRATCH_BASE.rmdir()
    except OSError:
        pass


def main():
    seed = "--seed" in sys.argv[1:]
    work = SCRATCH_BASE / ("seed" if seed else "harness")
    cleanup(work)
    fails = []
    try:
        live_text = LIVE.read_text()
        patch_text = PATCHF.read_text()
        sha = hashlib.sha256(LIVE.read_bytes()).hexdigest()
        print(f"live sha256={sha} bashn={bashn(LIVE)[0]}")
        ok, patched_path = apply_patch(work)
        if not ok:
            fails.append("patch apply rc0")
        ok2, r2 = bashn(patched_path)
        print(f"{'ok' if ok2 else 'FAIL'}: bash -n patched tmp rc0")
        if not ok2:
            fails.append("bash -n patched")
            print(r2.stderr)
        chk = lambda c, l: (print(f"{'ok' if c else 'FAIL'}: {l}"),
                            None if c else fails.append(l))[1]
        chk((OLD_DEFAULT_LINE in live_text and DEFAULT_LINE not in live_text)
            or (DEFAULT_LINE in live_text and OLD_DEFAULT_LINE not in live_text),
            "live script scope: merged6 pre-patch or merged8 landed")
        chk(any(ln.startswith("+" + DEFAULT_LINE) or DEFAULT_LINE in ln
                for ln in patch_text.splitlines() if ln.startswith("+")),
            "patch file adds merged8 default line")
        removed = [ln for ln in patch_text.splitlines()
                   if ln.startswith("-") and not ln.startswith("---")]
        chk(not any(ln.startswith("-" + GATE_LINE) for ln in removed),
            "patch does not remove heap2 gate line")
        chk(not any("apply_patch memmap-heap2-fix" in ln for ln in removed),
            "patch does not remove heap2 slot apply")
        text = patched_path.read_text()
        if seed:
            lines = [ln for ln in text.splitlines() if ln.strip() != DEFAULT_LINE]
            seeded = patched_path.with_name("fd-build-windows11-seeded.sh")
            seeded.write_text("\n".join(lines) + "\n")
            ok3, r3 = bashn(seeded)
            print(f"seed: default line removed, bash -n rc={r3.returncode}")
            seed_fails = check_patched(seeded.read_text())
            if seed_fails:
                print(f"SEED FAIL as expected ({len(seed_fails)} asserts): "
                      + "; ".join(seed_fails))
                return 1
            print("SEED UNEXPECTEDLY PASSED")
            return 0
        fails += check_patched(text)
        gate_sim(text, work, fails)
        if fails:
            print(f"FAIL ({len(fails)}): " + "; ".join(fails))
            return 1
        print("PASS")
        return 0
    finally:
        cleanup(work)


if __name__ == "__main__":
    sys.exit(main())
