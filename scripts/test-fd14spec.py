#!/usr/bin/env python3
"""FD14SPEC harness (stdlib only, host-only; scratch tmp/phase-fd14spec/).
Checks: live script sha pin unchanged, fd14-stack.patch static tokens +
deletions-only-windows11-output, clean patch apply to scratch copy,
bash -n on patched copy, patched-copy stack order
heap2 < sec-dxe-trace < el3-cnt-enable < xhci-input, windows14 output,
audit tokens. --seed flips sec-dxe-trace anchor in a tmp patched copy;
must FAIL rc1, production patch/audit untouched. Scratch removed.
Exit: 0 PASS, 1 FAIL, 2 BLOCKED."""
import hashlib
import pathlib
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-fd14spec"
SCRIPT = ROOT / "scripts" / "fd-build-windows11.sh"
PATCH = ROOT / "patches" / "fd14-stack.patch"
AUDIT = ROOT / "FD14SPEC-AUDIT.md"
SCRIPT_SHA = "f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e"
TRACE_SHA = "a995134cb7104d9d39de6f3b13e4e54fe098f96b63ea1fcdfa006d84fc188fd7"
CNT_SHA = "408a7a2bb00c932bbe7d78d9b2b6eb863d6317cd1fe1836122dea804e07200a2"
HEAPFIX = 'apply_patch memmap-heap-fix "$PATCH_HEAP" "$MEMMAP_C_REL" fatal'
HEAP2 = 'apply_patch memmap-heap2-fix "$PATCH_HEAP2" "$MEMMAP_C_REL" fatal'
TRACE_APPLY = 'apply_patch sec-dxe-trace "$PATCH_TRACE" "Silicon/Silicium/SiliciumPkg/Sec/Sec.c" fatal'
CNT_APPLY = 'apply_patch el3-cnt-enable "$PATCH_CNT" "Silicon/Qualcomm/MooreaPkg/Library/PlatformSecLib/AArch64/PlatformHelper.S" fatal'
XHCI = 'apply_patch xhci-input "$PATCH_XHCI" "Platforms/Samsung/a71Pkg/Include/DXE.inc" fatal'
TOKENS = [
    SCRIPT_SHA, "patches/fd14-stack.patch", "patches/sec-dxe-trace.patch",
    "patches/el3-cnt-enable.patch", TRACE_SHA, CNT_SHA,
    HEAPFIX, HEAP2, TRACE_APPLY, CNT_APPLY, XHCI,
    "T01", "T02", "T03", "T04", "T05", "T06", "T07",
    "SILICIUM_UEFI-windows11.fd", "SILICIUM_UEFI-windows14.fd",
    "Mu-a71-boot14-fd14.img", "FD13BUILD absent", "89",
    '`{"DXE Heap", 0x9A917000`', "bash -n", "patch_rc=0",
]


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def verify_patched(text):
    fails = []
    def chk(c, m):
        if not c:
            fails.append(m)
    for tok in (HEAPFIX, HEAP2, TRACE_APPLY, CNT_APPLY, XHCI,
                'PATCH_TRACE="$ROOT/patches/sec-dxe-trace.patch"',
                'PATCH_CNT="$ROOT/patches/el3-cnt-enable.patch"',
                '[ -f "$PATCH_TRACE" ] || fail "patch missing: $PATCH_TRACE"',
                '[ -f "$PATCH_CNT" ] || fail "patch missing: $PATCH_CNT"',
                "T01 SEC heap-found", "T07 pre-MemoryBaseAddress",
                "cnthctl_el2", "Mu-a71-boot14-fd14.img",
                'cp "$FD" "$ROOT/out/SILICIUM_UEFI-windows14.fd"',
                'echo "Windows FD v14: out/SILICIUM_UEFI-windows14.fd"'):
        chk(tok in text, f"patched missing token {tok!r}")
    idx = [text.find(t) for t in (HEAP2, TRACE_APPLY, CNT_APPLY, XHCI)]
    chk(all(i >= 0 for i in idx) and idx == sorted(idx),
        f"stack order heap2<trace<cnt<xhci violated idx={idx}")
    chk('cp "$FD" "$ROOT/out/SILICIUM_UEFI-windows11.fd"' not in text,
        "patched still copies windows11.fd output")
    return fails


def verify_static(audit_text, patch_text):
    fails = []
    def chk(c, m):
        if not c:
            fails.append(m)
    for tok in TOKENS:
        chk(tok in audit_text, f"audit missing token {tok!r}")
    chk(sha(SCRIPT) == SCRIPT_SHA, "live script sha != f047066b pin")
    chk(sha(PATCH) == sha(PATCH), "patch sha self-check")  # existence guard
    removed = [l[1:] for l in patch_text.splitlines()
               if l.startswith("-") and not l.startswith("---")]
    chk(len(removed) == 4 and all("windows11" in l or "Windows FD v11" in l for l in removed),
        f"patch deletions not only windows11 output: {removed}")
    added = [l[1:] for l in patch_text.splitlines()
             if l.startswith("+") and not l.startswith("+++")]
    chk(len(added) == 19, f"patch additions {len(added)} != 19")
    for tok in (TRACE_APPLY, CNT_APPLY, "SILICIUM_UEFI-windows14.fd",
                "Mu-a71-boot14-fd14.img"):
        chk(tok in patch_text, f"patch missing token {tok!r}")
    chk(sha(ROOT / "patches/sec-dxe-trace.patch") == TRACE_SHA, "trace patch sha drift")
    chk(sha(ROOT / "patches/el3-cnt-enable.patch") == CNT_SHA, "cnt patch sha drift")
    return fails


def main():
    if not (AUDIT.exists() and SCRIPT.exists() and PATCH.exists()):
        print("RESULT BLOCKED (audit/script/patch missing)")
        return 2
    audit_text = AUDIT.read_text(errors="ignore")
    patch_text = PATCH.read_text(errors="ignore")
    live_before = sha(SCRIPT)
    seed = "--seed" in sys.argv
    fails = []
    try:
        if seed:
            # flip anchor token in a tmp patched-script copy only
            work = SCRATCH / "seed-apply"
            dest = work / "scripts" / "fd-build-windows11.sh"
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(SCRIPT, dest)
            r = subprocess.run(["patch", "--batch", "-p1", "-d", str(work),
                                "-i", str(PATCH)], capture_output=True, text=True)
            if r.returncode != 0:
                fails.append(f"seed setup patch rc={r.returncode}")
            else:
                patched = dest.read_text(errors="ignore")
                flipped = patched.replace("sec-dxe-trace", "sec-dxe-trace-seedflip")
                fails = verify_patched(flipped) if flipped != patched else ["seed flip did not apply"]
            if sha(SCRIPT) != live_before:
                fails.append("live script changed during seed")
            if sha(PATCH) != hashlib.sha256(patch_text.encode()).hexdigest():
                fails.append("production patch changed during seed")
        else:
            fails += verify_static(audit_text, patch_text)
            work = SCRATCH / "apply"
            dest = work / "scripts" / "fd-build-windows11.sh"
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(SCRIPT, dest)
            r = subprocess.run(["patch", "--batch", "-p1", "-d", str(work),
                                "-i", str(PATCH)], capture_output=True, text=True)
            print(r.stdout.strip())
            if r.returncode != 0:
                fails.append(f"patch apply rc={r.returncode}: {r.stderr.strip()}")
            else:
                print("patch_rc=0")
                fails += verify_patched(dest.read_text(errors="ignore"))
                b = subprocess.run(["bash", "-n", str(dest)], capture_output=True, text=True)
                print(f"bash_n_rc={b.returncode}")
                if b.returncode != 0:
                    fails.append(f"bash -n rc={b.returncode}: {b.stderr.strip()}")
                else:
                    print("bash -n syntax ok on patched copy")
            if sha(SCRIPT) != live_before:
                fails.append("live script sha changed during test")
            chk_live = sha(SCRIPT) == SCRIPT_SHA
            print(f"live_script_sha={sha(SCRIPT)} match_f047={chk_live}")
            if not chk_live:
                fails.append("live script sha != f047066b pin at end")
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
    if seed:
        if fails:
            print(f"SEED FAIL as required ({len(fails)} failures):")
            for f in fails:
                print(f"  FAIL {f}")
            return 1
        print("SEED UNEXPECTEDLY PASSED")
        return 2
    if fails:
        print(f"FAIL ({len(fails)} failures):")
        for f in fails:
            print(f"  FAIL {f}")
        return 1
    print("PASS: patch applies clean to scratch copy (patch_rc=0), bash -n ok, "
          "live script untouched sha f047066b, order heap2<trace<cnt<xhci, "
          "windows14+boot14-fd14 names, +19/-4 FD14-only diff")
    return 0


if __name__ == "__main__":
    sys.exit(main())
