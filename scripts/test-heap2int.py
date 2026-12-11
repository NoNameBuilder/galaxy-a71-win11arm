#!/usr/bin/env python3
"""HEAP2INT harness (stdlib only, no build, no device, live script read-only).

Live-script token asserts on scripts/fd-build-windows11.sh:
- (a) pre-copy heap2 gate line < rsync copy line, FD11_ALLOW_NO_HEAP2 semantics
  (exact "1" only, dry-only wording in gate fail + slot WARN).
- (b) memmap-heap-fix apply (step 9b) + DXE Heap grep assert.
- (c) guarded memmap-heap2-fix slot (step 9c, fatal) after heap-fix, before xhci.
- (d) apply_patch() uses patch --batch -p1 -d "$UEFI" -i "$pf".

Gate simulation (honest method, NO full/live script run): verbatim lines are
extracted from the live script (fail() def, pre-copy gate if-block, slot
if-block, apply_patch() function) into mini bash scripts under
tmp/phase-heap2int/, run with a tmp PATCH_HEAP2 path:
- absent + no override          -> rc1 BLOCKED heap2-gate, no GATE-PASSED
- absent + FD11_ALLOW_NO_HEAP2=0 -> rc1 (only exact "1" bypasses)
- absent + FD11_ALLOW_NO_HEAP2=1 -> pre-copy gate passes rc0; slot prints WARN
- dummy patch present (comment-only dummy, tmp fixture tree mirroring the
  -p1 -d "$UEFI" layout, anchored on the post-heap-fix DXE Heap descriptor)
  -> slot applies rc0, fixture gains dummy line, no .rej

--seed: swap memmap-heap-fix / memmap-heap2-fix apply tokens in a tmp copy
of the live script text -> token-order asserts must FAIL.
Scratch only under tmp/phase-heap2int/; self-cleans unless --keep-workdir.
Exit 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import argparse
import hashlib
import os
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH_BASE = ROOT / "tmp/phase-heap2int"
SCRIPT = ROOT / "scripts/fd-build-windows11.sh"
PATCH_HEAP2_REAL = ROOT / "patches/memmap-heap2-fix.patch"
MEMMAP_REL = "Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c"

TOKENS = [
    ("PATCH_HEAP2 assign", 'PATCH_HEAP2="$ROOT/patches/memmap-heap2-fix.patch"'),
    ("MEMMAP_C_REL assign", f'MEMMAP_C_REL="{MEMMAP_REL}"'),
    ("pre-copy gate if", 'if [ ! -f "$PATCH_HEAP2" ] && [ "${FD11_ALLOW_NO_HEAP2:-}" != "1" ]; then'),
    ("pre-copy gate fail", "heap2-gate: patches/memmap-heap2-fix.patch absent at runtime"),
    ("rsync copy", "rsync -a --exclude Build"),
    ("apply_patch patch cmd", 'patch --batch -p1 -d "$UEFI" -i "$pf"'),
    ("memmap-modem nonfatal", 'apply_patch memmap-modem "$PATCH_MODEM" "$MEMMAP_C_REL" nonfatal'),
    ("9b heap-fix apply", 'apply_patch memmap-heap-fix "$PATCH_HEAP" "$MEMMAP_C_REL" fatal'),
    ("9b heap grep assert", """grep -q '{"DXE Heap", 0x9A917000'"""),
    ("9c heap2 guard", 'if [ -f "$PATCH_HEAP2" ]; then'),
    ("9c heap2 apply", 'apply_patch memmap-heap2-fix "$PATCH_HEAP2" "$MEMMAP_C_REL" fatal'),
    ("9c slot WARN", "WARN heap2-gate: memmap-heap2-fix.patch absent, FD11_ALLOW_NO_HEAP2=1 dry testing only"),
    ("xhci apply", "apply_patch xhci-input "),
    ("dwc3 apply", "apply_patch dwc3-host "),
]
fails = []


def check(label, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {label}" + (f"  {detail}" if detail else ""))
    if not ok:
        fails.append(label)
    return ok


def line_no(txt, token):
    i = txt.find(token)
    return (txt[:i].count("\n") + 1) if i >= 0 else -1


def token_asserts(txt, tag=""):
    pos = {}
    for name, tok in TOKENS:
        i = txt.find(tok)
        pos[name] = i
        print(f"{tag}GATE-MAP {name}: line={line_no(txt, tok)} char={i} tok={tok[:70]!r}")
    check(f"{tag}all gate/order tokens present", all(v >= 0 for v in pos.values()))
    check(f"{tag}(a) PATCH_HEAP2 assign < pre-copy gate < rsync copy",
          0 <= pos["PATCH_HEAP2 assign"] < pos["pre-copy gate if"] < pos["rsync copy"])
    check(f"{tag}(a) gate fail msg inside gate, before rsync",
          pos["pre-copy gate if"] < pos["pre-copy gate fail"] < pos["rsync copy"])
    check(f"{tag}(d) override exact-1 semantics token",
          '[ "${FD11_ALLOW_NO_HEAP2:-}" != "1" ]' in txt)
    check(f"{tag}(d) gate fail dry-only wording",
          "FD11_ALLOW_NO_HEAP2=1 enables dry testing only, never a real build" in txt)
    check(f"{tag}(d) header dry-only wording",
          "FD11_ALLOW_NO_HEAP2=1 (dry testing only, never a real FD11 build)" in txt)
    check(f"{tag}(d) slot WARN dry-only wording",
          "FD11_ALLOW_NO_HEAP2=1 dry testing only (GCD verdict pending)" in txt)
    check(f"{tag}(b) modem(nonfatal) < heap-fix(9b) < heap grep assert",
          pos["memmap-modem nonfatal"] < pos["9b heap-fix apply"] < pos["9b heap grep assert"])
    check(f"{tag}(c) heap-fix < heap2 guard < heap2 apply(fatal) < xhci < dwc3",
          pos["9b heap-fix apply"] < pos["9c heap2 guard"] < pos["9c heap2 apply"]
          < pos["xhci apply"] < pos["dwc3 apply"])
    check(f"{tag}(c) heap2 apply guarded, WARN is else-branch after apply",
          pos["9c heap2 apply"] < pos["9c slot WARN"] < pos["xhci apply"])
    between = txt[pos["9b heap-fix apply"]:pos["9c heap2 apply"]] if pos["9b heap-fix apply"] >= 0 else ""
    check(f"{tag}(c) 9c slot header between heap-fix and heap2 apply", "# 9c." in between)
    check(f"{tag}(d) apply_patch uses patch -p1 -d $UEFI",
          'patch --batch -p1 -d "$UEFI" -i "$pf"' in txt)
    check(f"{tag}MEMMAP_C_REL target", pos["MEMMAP_C_REL assign"] >= 0)


def extract_lines(txt, pred, n, label):
    lines = txt.splitlines()
    for i, l in enumerate(lines):
        if pred(l):
            return lines[i:i + n]
    raise RuntimeError(f"extract failed: {label}")


def extract_apply_patch(txt):
    lines = txt.splitlines()
    for i, l in enumerate(lines):
        if l.startswith("apply_patch() {"):
            for j in range(i + 1, len(lines)):
                if lines[j] == "}":
                    return lines[i:j + 1]
    raise RuntimeError("extract failed: apply_patch()")


def run_bash(path, env_extra):
    env = dict(os.environ)
    env.pop("FD11_ALLOW_NO_HEAP2", None)
    env.update(env_extra)
    r = subprocess.run(["bash", str(path)], capture_output=True, text=True, timeout=30, env=env)
    return r.returncode, (r.stdout + r.stderr).strip()


def write_mini(path, body_lines):
    path.write_text("#!/usr/bin/env bash\nset -euo pipefail\n" + "\n".join(body_lines) + "\n")


def simulations(txt, work):
    sim = work / "sim"
    sim.mkdir(parents=True, exist_ok=True)
    fail_line = extract_lines(txt, lambda l: l.startswith("fail() {"), 1, "fail()")
    gate = extract_lines(txt, lambda l: l.startswith('if [ ! -f "$PATCH_HEAP2" ]'), 3, "gate")
    check("extract verbatim gate block is if/fail/fi",
          gate[0].startswith('if [ ! -f "$PATCH_HEAP2" ]') and "heap2-gate" in gate[1] and gate[2] == "fi",
          f"lines={len(gate)}")
    slot = extract_lines(txt, lambda l: l.strip() == 'if [ -f "$PATCH_HEAP2" ]; then', 5, "slot")
    check("extract verbatim slot block if/apply/else/WARN/fi",
          "apply_patch memmap-heap2-fix" in slot[1] and slot[2].strip() == "else"
          and "WARN heap2-gate" in slot[3] and slot[4] == "fi")
    absent = sim / "absent" / "memmap-heap2-fix.patch"  # never created
    base = [f'PATCH_HEAP2="{absent}"'] + fail_line + gate
    mini = sim / "gate-absent.sh"
    write_mini(mini, base + ['echo "GATE-PASSED"'])
    rc, out = run_bash(mini, {})
    check("sim absent+no-override: rc1 BLOCKED heap2-gate, no pass",
          rc == 1 and "BLOCKED: heap2-gate:" in out and "GATE-PASSED" not in out, f"rc={rc} out={out[:120]!r}")
    rc, out = run_bash(mini, {"FD11_ALLOW_NO_HEAP2": "0"})
    check("sim absent+override=0: rc1 (only exact 1 bypasses)",
          rc == 1 and "heap2-gate" in out and "GATE-PASSED" not in out, f"rc={rc}")
    rc, out = run_bash(mini, {"FD11_ALLOW_NO_HEAP2": "1"})
    check("sim absent+override=1: pre-copy gate passes rc0",
          rc == 0 and "GATE-PASSED" in out, f"rc={rc} out={out[:120]!r}")
    # Slot else-branch only (stub apply_patch proves WARN path taken, no apply).
    stub = ['apply_patch() { echo "STUB-APPLY $*"; }', f'PATCH_HEAP2="{absent}"'] + slot + ['echo "SLOT-DONE"']
    mini2 = sim / "slot-absent.sh"
    write_mini(mini2, stub)
    rc, out = run_bash(mini2, {"FD11_ALLOW_NO_HEAP2": "1"})
    check("sim absent+override=1 slot: WARN dry-only rc0, no apply",
          rc == 0 and "WARN heap2-gate:" in out and "STUB-APPLY" not in out and "SLOT-DONE" in out,
          f"rc={rc} out={out[:160]!r}")
    # Dummy present: fixture tree mirroring patch -p1 -d "$UEFI" layout.
    uefi = sim / "uefi"
    target = uefi / MEMMAP_REL
    target.parent.mkdir(parents=True, exist_ok=True)
    ctx = [
        '  {"PIL GPU", 0x9A915000, 0x00002000, AddMem, MEM_RES, SYS_MEM_CAP, Reserv, WRITE_BACK_XN},',
        '  {"DXE Heap", 0x9A917000, 0x012E9000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},',
        '  {"Sched Heap", 0x9BC00000, 0x00400000, AddMem, SYS_MEM, SYS_MEM_CAP, BsData, WRITE_BACK_XN},',
    ]
    target.write_text("// fixture MemoryMapLib.c (heap2int dummy)\n"
                     "static const MEMORY_MAP_ENTRY mMemoryMap[] = {\n"
                     + "\n".join(ctx) + "\n};\n")
    dummy = sim / "memmap-heap2-fix.patch"
    dummy.write_text(
        f"--- a/{MEMMAP_REL}\n+++ b/{MEMMAP_REL}\n@@ -3,3 +3,4 @@\n"
        f" {ctx[0]}\n+  // heap2int-dummy comment-only (fixture, not a GCD fix)\n {ctx[1]}\n {ctx[2]}\n")
    apply_fn = extract_apply_patch(txt)
    mini3 = sim / "slot-dummy.sh"
    write_mini(mini3, [f'UEFI="{uefi}"', f'MEMMAP_C_REL="{MEMMAP_REL}"',
                       f'PATCH_HEAP2="{dummy}"'] + fail_line + apply_fn + slot + ['echo "SLOT-DONE"'])
    rc, out = run_bash(mini3, {})
    body = target.read_text() if target.is_file() else ""
    rejs = list(uefi.rglob("*.rej"))
    check("sim dummy-present: slot applies rc0 via verbatim apply_patch+slot",
          rc == 0 and "PATCH memmap-heap2-fix applied" in out and "SLOT-DONE" in out,
          f"rc={rc} out={out[:200]!r}")
    check("sim dummy-present: fixture gained dummy comment, no .rej",
          "heap2int-dummy" in body and not rejs, f"rejs={[str(r) for r in rejs]}")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--workdir", default=str(SCRATCH_BASE / "harness"))
    ap.add_argument("--seed", action="store_true",
                    help="swap heap-fix/heap2 apply tokens in tmp copy (must FAIL)")
    ap.add_argument("--keep-workdir", action="store_true")
    args = ap.parse_args()
    work = Path(args.workdir)
    if not work.is_absolute():
        work = ROOT / work
    print(f"HEAP2INT harness start {datetime.now(timezone.utc).isoformat()}")
    if PATCH_HEAP2_REAL.is_file():
        b = PATCH_HEAP2_REAL.read_bytes()
        print(f"REAL heap2 patch: PRESENT size={len(b)} sha256={hashlib.sha256(b).hexdigest()}")
    else:
        print("REAL heap2 patch: ABSENT (snapshot; GCD lane pending)")
    print(f"heap-fix patch present={PATCH_HEAP2_REAL.parent.joinpath('memmap-heap-fix.patch').is_file()}")
    try:
        work.resolve().relative_to(SCRATCH_BASE.resolve())
    except ValueError:
        print("RESULT: BLOCKED (workdir outside tmp/phase-heap2int/)")
        return 2
    if work.exists():
        shutil.rmtree(work)
    work.mkdir(parents=True, exist_ok=True)
    try:
        txt = SCRIPT.read_text(errors="ignore") if SCRIPT.is_file() else ""
        check("fd-build-windows11.sh exists (read-only)", bool(txt))
        r = subprocess.run(["bash", "-n", str(SCRIPT)], capture_output=True, text=True, timeout=30)
        check(f"bash -n rc={r.returncode}", r.returncode == 0, r.stderr.strip()[:200])
        if args.seed:
            seeded = (txt.replace("apply_patch memmap-heap-fix ", "apply_patch @@HEAP@@ ")
                         .replace("apply_patch memmap-heap2-fix ", "apply_patch memmap-heap-fix ")
                         .replace("apply_patch @@HEAP@@ ", "apply_patch memmap-heap2-fix "))
            seed_path = work / "fd-build-windows11-seeded.sh"
            seed_path.write_text(seeded)
            print(f"SEED: swapped heap-fix/heap2 apply order in tmp copy {seed_path} (must FAIL)")
            token_asserts(seeded, "seeded: ")
        else:
            token_asserts(txt)
            simulations(txt, work)
    finally:
        if not args.keep_workdir and work.exists():
            shutil.rmtree(work)
            print(f"cleaned scratch {work}")
        elif args.keep_workdir:
            print(f"kept scratch {work} (--keep-workdir)")
    if fails:
        print(f"RESULT: FAIL ({len(fails)} failed: {', '.join(fails)})")
        return 1
    print("RESULT: PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
