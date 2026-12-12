#!/usr/bin/env python3
"""End-to-end positive-path rehearsal of BOOT flash chain (host-only, stdlib).

Stub heimdall first in PATH in workdir/bin; real heimdall never executed.
Chain: capture-pit.sh (stub print-pit) -> pit-parse.py inside it ->
flash-a71-boot.sh dry-run (no --execute ever). Stub flash calls must stay 0.
Exit: 0 REHEARSAL-PASS, 1 REHEARSAL-FAIL / REFUSE (clean, no traceback).
"""
import argparse
import os
import re
import shlex
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp"
CAPTURE = ROOT / "scripts" / "capture-pit.sh"
FLASH = ROOT / "scripts" / "flash-a71-boot.sh"
BOOT_COUNT = "16384"  # appears once, in stub canned PIT; seed flips it there
BOOT_BYTES = "67108864"  # 16384 * 4096 per pit-parse contract

STUB = r"""#!/usr/bin/env bash
LOG=__LOG__
kind=other
case "${1:-}" in
  print-pit) kind=print-pit ;;
  detect) kind=detect ;;
  flash) kind=flash ;;
esac
printf 'CALL kind=%s args=%s\n' "$kind" "$*" >>"$LOG"
case "${1:-}" in
  print-pit)
    cat <<'PIT'
Heimdall v2.2.2
PIT information:
----------------------------------------
Entry count: 1
----------------------------------------
Entry #0
Binary Type: 0 (AP)
Device Type: 2 (STORAGE)
Identifier: 0
Attributes: 5 (RWX)
Update Attributes: 1 (FOTAUpdate)
Name: BOOT
Block Size: 512
Block Count: __COUNT__
PIT
    exit 0 ;;
  detect)
    echo "Heimdall v2.2.2"
    echo "Device detected (stub)"
    exit 0 ;;
  flash)
    echo "STUB-FLASH-CALLED args=$*" >&2
    exit 99 ;;
  *)
    echo "stub heimdall: unsupported subcommand ${1:-}" >&2
    exit 99 ;;
esac
"""


class _Parser(argparse.ArgumentParser):
    def error(self, message):
        self.print_usage(sys.stderr)
        self.exit(1, f"{self.prog}: error: {message}\n")


def fail(leg, rc, out, why):
    head = " | ".join((out or "").splitlines())[:600]
    print(f"REHEARSAL-FAIL leg{leg} rc={rc} why={why} output_head={head!r}")
    return 1


def counts(log):
    c = {"print-pit": 0, "detect": 0, "flash": 0, "other": 0}
    if log.is_file():
        for line in log.read_text(errors="replace").splitlines():
            for k in c:
                if f"kind={k} " in line or line.rstrip().endswith(f"kind={k}"):
                    c[k] += 1
    return c


def delta(a, b):
    return {k: b[k] - a[k] for k in a}


def _bad_link(p):
    # Symlink/hardlink at a write target: following it writes outside workdir.
    if p.is_symlink():
        return True
    try:
        return p.is_file() and p.stat().st_nlink > 1
    except OSError:
        return False


def run(cmd, env, leg):
    prefix = ["nice", "-n", "10"] if shutil.which("nice") else []
    try:
        p = subprocess.run(prefix + cmd, env=env, stdout=subprocess.PIPE,
                           stderr=subprocess.STDOUT, text=True, errors="replace", timeout=55)
        return p.returncode, p.stdout or ""
    except subprocess.TimeoutExpired as e:
        out = e.stdout.decode() if isinstance(e.stdout, bytes) else (e.stdout or "")
        return 124, out + "\nTIMEOUT"
    except OSError as e:
        return 1, f"OSError: {e}"


def main():
    try: sys.stdout.reconfigure(errors="backslashreplace")
    except Exception: pass
    ap = _Parser(description=__doc__)
    ap.add_argument("--img", required=True)
    ap.add_argument("--workdir", required=True)
    args = ap.parse_args()

    img_arg = args.img
    try:
        workdir = Path(args.workdir).resolve()
        tmp_r = TMP.resolve()
        img = Path(img_arg)
        img_ok = img.is_file()
    except (OSError, ValueError, RuntimeError) as e:
        print(f"REFUSE rc1: {e}")
        return 1
    if workdir == tmp_r or tmp_r not in workdir.parents:
        print(f"REFUSE rc1: workdir must be under project tmp/ ({TMP}): {args.workdir}")
        return 1
    if not img_ok:
        print(f"REFUSE rc1: image not found: {img_arg}")
        return 1

    try:
        workdir.mkdir(parents=True, exist_ok=True)
        bindir = workdir / "bin"
        stub = bindir / "heimdall"
        stublog = workdir / "stub.log"
        if _bad_link(bindir) or _bad_link(stub) or _bad_link(stublog):
            print(f"REFUSE rc1: workdir symlink/hardlink escape refused: {bindir.parent}")
            return 1
        bindir.mkdir(parents=True, exist_ok=True)
        # Build stub only if absent: a pre-seeded stub copy in workdir is
        # reused verbatim (harness seed mechanism); fresh workdir gets this.
        if not stub.exists():
            stub.write_text(STUB.replace("__LOG__", shlex.quote(str(stublog)))
                            .replace("__COUNT__", BOOT_COUNT))
            stub.chmod(0o755)
            stublog.write_text("")
        elif not stublog.exists():
            stublog.write_text("")

        env = dict(os.environ)
        env["PATH"] = str(bindir) + os.pathsep + env.get("PATH", "")
        start = counts(stublog)

        # Leg 1: stub detect probe.
        rc, out = run([str(stub), "detect"], env, 1)
        d = delta(start, counts(stublog))
        print(f"leg1 stub-detect rc={rc} delta={d}")
        if rc != 0 or d["detect"] != 1 or d["flash"] != 0:
            return fail(1, rc, out, "stub detect!=rc0 or flash called")

        # Leg 2: capture-pit via stub print-pit.
        pit = workdir / "pit.txt"
        if _bad_link(pit):
            print(f"REFUSE rc1: pit.txt symlink/hardlink escape refused: {pit}")
            return 1
        before = counts(stublog)
        rc, out = run(["bash", str(CAPTURE), "--out", str(pit),
                       "--img", img_arg], env, 2)
        d = delta(before, counts(stublog))
        print(f"leg2 capture rc={rc} delta={d}")
        print(out.rstrip())
        if (rc != 0
                or not re.search(rf"(?m)^BOOT_bytes=parsed_int\*4096={BOOT_BYTES}$", out)
                or not re.search(rf"(?m)^PIT-GO BOOT_bytes={BOOT_BYTES} img=\d+$", out)):
            return fail(2, rc, out, f"want rc0 PIT-GO BOOT_bytes={BOOT_BYTES}")
        if d["print-pit"] != 1 or d["flash"] != 0:
            return fail(2, rc, out, f"want print-pit delta1 flash0, got {d}")

        # Leg 3: flash dry-run (default; no --execute) with captured PIT.
        before = counts(stublog)
        rc, out = run(["bash", str(FLASH), img_arg, "--pit", str(pit)], env, 3)
        d = delta(before, counts(stublog))
        print(f"leg3 flash-dry rc={rc} delta={d}")
        print(out.rstrip())
        if rc != 0:
            return fail(3, rc, out, "want rc0 dry-run")
        if f"heimdall flash --BOOT {img_arg}" not in out:
            return fail(3, rc, out, "printed flash command lacks IMG path")
        if "sha_gate=KNOWN MATCH" not in out or "dry-run: nothing executed" not in out:
            return fail(3, rc, out, "sha gate / dry-run token missing")
        if d["flash"] != 0:
            return fail(3, rc, out, f"flash delta!=0: {d}")

        # Leg 4: junk PIT (389B text) -> flash dry-run rc2.
        junk = workdir / "junk-pit.txt"
        if _bad_link(junk):
            print(f"REFUSE rc1: junk-pit.txt symlink/hardlink escape refused: {junk}")
            return 1
        base = ("Heimdall v2.2.2\nERROR: Protocol initialisation failed!\n"
                "ERROR: Failed to detect compatible device.\n")
        junk.write_text(base + "." * (389 - len(base)))
        before = counts(stublog)
        rc, out = run(["bash", str(FLASH), img_arg, "--pit", str(junk)], env, 4)
        d = delta(before, counts(stublog))
        print(f"leg4 junk-pit rc={rc} junk_bytes={junk.stat().st_size} delta={d}")
        print(out.rstrip())
        if rc != 2 or "BOOT-SIZE-NOT-FOUND" not in out or "REFUSE rc2" not in out:
            return fail(4, rc, out, "want rc2 REFUSE/BOOT-SIZE-NOT-FOUND")
        if d["flash"] != 0:
            return fail(4, rc, out, f"flash delta!=0: {d}")

        # Leg 5: flipped-byte copy, basename not in known table -> rc1.
        flipdir = workdir / "flipped"
        copy = flipdir / (img.stem + "-flipped" + (img.suffix or ".img"))
        if _bad_link(flipdir) or _bad_link(copy):
            print(f"REFUSE rc1: flipped symlink/hardlink escape refused: {flipdir}")
            return 1
        flipdir.mkdir(parents=True, exist_ok=True)
        data = bytearray(img.read_bytes())
        if data: data[0] ^= 0xFF
        copy.write_bytes(bytes(data))
        before = counts(stublog)
        rc, out = run(["bash", str(FLASH), str(copy), "--pit", str(pit)], env, 5)
        d = delta(before, counts(stublog))
        print(f"leg5 flipped-copy rc={rc} delta={d}")
        print(out.rstrip())
        if rc != 1 or "unknown sha" not in out:
            return fail(5, rc, out, "want rc1 unknown sha refuse")
        if d["flash"] != 0:
            return fail(5, rc, out, f"flash delta!=0: {d}")

        total = delta(start, counts(stublog))
        if total["flash"] != 0:
            return fail(5, 1, "", f"total flash!=0: {total}")
        print(f"REHEARSAL-PASS legs=5 stub_printpit={total['print-pit']} "
              f"stub_detect={total['detect']} stub_flash={total['flash']} "
              f"stub_other={total['other']}")
        return 0
    except (OSError, UnicodeError, ValueError, RuntimeError) as e:
        print(f"REFUSE rc1: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
