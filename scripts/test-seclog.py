#!/usr/bin/env python3
"""SECLOG harness (stdlib only, host-only, live tree read-only).

R01: pristine a71.dsc:133 SerialPortLib override (SecLogSerialPortLib)
dropped by patches/a71pkg-windows-acpi.patch; DEBUG default then is
FrameBufferSerialPortLib (SiliciumPkg.dsc.inc). Restored by
patches/a71pkg-seclog-restore.patch (one added line, minimal common
context blank/UefiDecompressLib/FdtLib, applies direct-on-pristine
and after windows-acpi; meant to stack AFTER windows-acpi as step 1b).

Asserts: pristine live a71.dsc sha + line 133 verbatim, windows patch
removes the token, seclog patch header/added token, tmp apply rc0
direct (token present; count 2 on pristine = duplicate artifact of
direct-only test) and windows->seclog rc0 both (token absent after
windows alone, count exactly 1 after seclog, immediately before the
blank/UefiDecompressLib pair), windows->seclog->mu rc0.

Seed (--seed): flip one byte of the path token SecLogSerialPortLib in
a tmp copy of the seclog patch, apply to a post-windows tmp copy,
verify token-present must FAIL (rc1); production patch untouched,
tmp copies removed.

Exit: 0 PASS, 1 FAIL, 2 BLOCKED (input missing).
Normal mode creates tmp/phase-seclog workdirs and removes them.
"""
import argparse
import hashlib
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UEFI = Path("/home/signalss/a71/uefi")
SCRATCH = ROOT / "tmp/phase-seclog"
LIVE_DSC = UEFI / "Platforms/Samsung/a71Pkg/a71.dsc"
LIVE_SHA = "ed82f9d778b5f1686f38a1ba926e68d7c3c4a7bc169d48863dc750f11f58cc53"
TOKEN = "SerialPortLib|a71Pkg/Library/SecLogSerialPortLib/SecLogSerialPortLib.inf"
DSC_REL = "Platforms/Samsung/a71Pkg/a71.dsc"
WIN_PATCH = ROOT / "patches/a71pkg-windows-acpi.patch"
MU_PATCH = ROOT / "patches/a71pkg-mu-sister-sync.patch"
SECLOG_PATCH = ROOT / "patches/a71pkg-seclog-restore.patch"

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


def prep(name):
    root = SCRATCH / name
    if root.exists():
        shutil.rmtree(root)
    (root / "Platforms/Samsung/a71Pkg").mkdir(parents=True)
    (root / "Silicium-ACPI/Platforms/Samsung/a71").mkdir(parents=True)
    shutil.copy(LIVE_DSC, root / DSC_REL)
    shutil.copy(UEFI / "Platforms/Samsung/a71Pkg/a71.fdf",
                root / "Platforms/Samsung/a71Pkg/a71.fdf")
    return root


def apply(root, pf):
    r = subprocess.run(["patch", "--batch", "-p1", "-d", str(root), "-i", str(pf)],
                       capture_output=True, text=True)
    print(f"  patch {pf.name} on {root.name}: rc{r.returncode}")
    return r.returncode


def token_lines(root):
    lines = (root / DSC_REL).read_text(errors="ignore").splitlines()
    return lines, [i for i, l in enumerate(lines) if l.strip() == TOKEN]


def static_checks():
    if not LIVE_DSC.exists():
        block("live a71.dsc", f"missing {LIVE_DSC}")
        return
    data = LIVE_DSC.read_bytes()
    check("live a71.dsc sha256 (pristine==clone)", hashlib.sha256(data).hexdigest() == LIVE_SHA,
          hashlib.sha256(data).hexdigest()[:12])
    lines = data.decode(errors="ignore").splitlines()
    check("pristine line 133 verbatim", len(lines) > 133 and lines[132] == "  " + TOKEN,
          lines[132] if len(lines) > 133 else "missing")
    check("pristine comment 130-132",
          len(lines) > 132 and lines[129] == "  #" and "Debug output: append the EDK2 log" in lines[130]
          and lines[131] == "  #")
    if WIN_PATCH.exists():
        t = WIN_PATCH.read_text(errors="ignore")
        check("windows-acpi removes token", "-  " + TOKEN in t)
    else:
        block("windows patch", f"missing {WIN_PATCH}")
    if SECLOG_PATCH.exists():
        t = SECLOG_PATCH.read_text(errors="ignore")
        check("seclog patch header path",
              "--- a/Platforms/Samsung/a71Pkg/a71.dsc" in t
              and "+++ b/Platforms/Samsung/a71Pkg/a71.dsc" in t)
        check("seclog patch added token", "+  " + TOKEN in t)
        check("seclog patch minimal context",
              "UefiDecompressLib|MdePkg/Library/BaseUefiDecompressLib/BaseUefiDecompressLib.inf" in t
              and "FdtLib|MdePkg/Library/BaseFdtLib/BaseFdtLib.inf" in t)
    else:
        block("seclog patch", f"missing {SECLOG_PATCH}")


def direct_apply():
    root = prep("harness-direct")
    try:
        rc = apply(root, SECLOG_PATCH)
        check("direct-on-pristine rc0", rc == 0)
        lines, idx = token_lines(root)
        check("direct token present", len(idx) >= 1, f"count={len(idx)}")
    finally:
        shutil.rmtree(root, ignore_errors=True)


def stack_apply(with_mu=False):
    name = "harness-win-seclog-mu" if with_mu else "harness-win-seclog"
    root = prep(name)
    try:
        rcw = apply(root, WIN_PATCH)
        check(f"{name} windows rc0", rcw == 0)
        _, idx0 = token_lines(root)
        check(f"{name} token absent after windows alone", len(idx0) == 0, f"count={len(idx0)}")
        rcs = apply(root, SECLOG_PATCH)
        check(f"{name} seclog rc0", rcs == 0)
        lines, idx = token_lines(root)
        check(f"{name} token count exactly 1", len(idx) == 1, f"count={len(idx)}")
        if len(idx) == 1:
            i = idx[0]
            check(f"{name} token before blank/UefiDecompressLib",
                  i + 2 < len(lines) and lines[i + 1] == ""
                  and lines[i + 2].strip().startswith("UefiDecompressLib|"))
        if with_mu:
            rcm = apply(root, MU_PATCH)
            check(f"{name} mu-sister-sync rc0 after seclog", rcm == 0)
            _, idx2 = token_lines(root)
            check(f"{name} token still count 1 after mu", len(idx2) == 1, f"count={len(idx2)}")
    finally:
        shutil.rmtree(root, ignore_errors=True)


def seed():
    if blocked or not SECLOG_PATCH.exists() or not LIVE_DSC.exists():
        block("seed inputs", "missing patch/live dsc")
        print("RESULT BLOCKED")
        return 2
    prod_sha = hashlib.sha256(SECLOG_PATCH.read_bytes()).hexdigest()
    SCRATCH.mkdir(parents=True, exist_ok=True)
    seed_patch = SCRATCH / "seed-seclog.patch"
    text = SECLOG_PATCH.read_text(errors="ignore").replace("SecLogSerialPortLib", "SecLogSerialPortLiX")
    seed_patch.write_text(text)
    root = prep("harness-seed")
    try:
        rcw = apply(root, WIN_PATCH)
        rcs = apply(root, seed_patch)
        lines, idx = token_lines(root)
        # Production verify = token present exactly once; flipped tmp
        # patch applies (rc0) but restores the wrong path, so it FAILs.
        present = (rcw == 0 and rcs == 0 and len(idx) == 1)
        print(f"{'PASS' if present else 'FAIL'}  seed token present exactly once"
              f"  count={len(idx)}")
        if not present:
            fails.append("seed token present exactly once")
        seeded_fails = list(fails)
    finally:
        shutil.rmtree(root, ignore_errors=True)
        try:
            seed_patch.unlink()
        except FileNotFoundError:
            pass
    prod_ok = hashlib.sha256(SECLOG_PATCH.read_bytes()).hexdigest() == prod_sha
    check("seed production patch untouched", prod_ok)
    check("seed tmp patch removed", not seed_patch.exists())
    if blocked:
        print("RESULT BLOCKED")
        return 2
    if seeded_fails and prod_ok:
        print(f"seeded verify FAILed {len(seeded_fails)} checks (by design)")
        print("RESULT FAIL (seeded copy, rc=1 as required)")
        return 1
    print("RESULT FAIL (seed did not discriminate)")
    return 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true",
                    help="flip path token in tmp patch copy; seeded verify must FAIL")
    args = ap.parse_args()
    for p in (WIN_PATCH, SECLOG_PATCH, LIVE_DSC):
        if not p.exists():
            block(str(p), "missing")
    if blocked:
        print("RESULT BLOCKED")
        return 2
    static_checks()
    if blocked:
        print("RESULT BLOCKED")
        return 2
    if args.seed:
        return seed()
    direct_apply()
    stack_apply(with_mu=False)
    stack_apply(with_mu=True)
    if blocked:
        print("RESULT BLOCKED")
        return 2
    print("RESULT " + ("FAIL" if fails else "PASS") + (f" ({len(fails)} fails)" if fails else ""))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
