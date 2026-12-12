#!/usr/bin/env python3
"""Harness for FLASHCMD-AUDIT.md (host-only, stdlib, subprocess).

Default: asserts audit + capture-log tokens (v2.2.2, flash-help token
`Missing parameter for argument: --help` as found live, `--BOOT` token
count 8 in BISECT-PROTOCOL.md, every unique heimdall-flash command string
from BISECT-PROTOCOL/PHONE-READY/TEST-GUIDE), then live re-runs ONLY
text invocations `heimdall version`, `heimdall flash --help`,
`heimdall help flash`, `heimdall help` (`nice -n 10 timeout 30`)
asserting rc0/tokens and no device-connection strings, and `--BOOT`/
`BOOT` absent from help output. No flash/detect/device commands.

--seed: copies the audit into tmp/phase-flashcmd/ scratch, flips
`v2.2.2` -> `v9.9.9-seed` in the copy, audit-token asserts FAIL ->
exit 1 (expected); production audit hash unchanged.
Seed scratch self-cleans on every exit.

Exit: 0 PASS, 1 FAIL, 2 BLOCKED (audit/docs/heimdall missing).
"""
import argparse
import hashlib
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "FLASHCMD-AUDIT.md"
BISECT = ROOT / "BISECT-PROTOCOL.md"
PHONE = ROOT / "PHONE-READY.md"
TESTGUIDE = ROOT / "TEST-GUIDE.md"
CAPTURE_LOG = ROOT / "logs" / "phase-flashcmd-capture.log"
SCRATCH = ROOT / "tmp" / "phase-flashcmd"

GENERIC_TOKENS = [
    "[--<partition name> <filename> ...]",
    "[--<partition identifier> <filename> ...]",
    "--repartition --pit <filename> [--<partition name> <filename> ...]",
    "Partition names",
    "(or identifiers) can be obtained by executing the print-pit action.",
]
FLASH_CMDS = [
    "heimdall flash --BOOT ...",
    "heimdall flash --BOOT out/Mu-a71-boot-bisect.img",
    "heimdall flash --BOOT out/Mu-a71-boot-pristine.img",
    "heimdall flash --BOOT out/Mu-a71-boot11.img",
    "heimdall flash --BOOT out/Mu-a71-boot-memmaprev.img",
    "heimdall flash --BOOT out/Mu-a71-boot-seclog.img",
    "heimdall flash --BOOT out/Mu-a71-boot10.img",
    "heimdall flash --BOOT out/Mu-a71-boot12.img",
]
AUDIT_TOKENS = [
    "v2.2.2",
    "Missing parameter for argument: --help",
    "Unknown argument: --help",
    "generic-only",
    "no mismatch",
    "BOOT upload successful",
    "already succeeded on device",
    "--BOOT token count in BISECT-PROTOCOL.md = 8",
    "help-literal absent",
    *GENERIC_TOKENS,
    *FLASH_CMDS,
]
DEVICE_TOKENS = ["Initialising connection", "Detecting device",
                 "Claiming interface", "Initialising protocol"]
FLASH_HELP_TOKEN = "Missing parameter for argument: --help"

FAILS = []
CHECKS = 0


def check(name, ok, detail=""):
    global CHECKS
    CHECKS += 1
    print(f"{'PASS' if ok else 'FAIL'} {name}"
          + (f" :: {detail}" if detail and not ok else ""))
    if not ok:
        FAILS.append(name)
    return ok


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest() if p.is_file() else None


def audit_fails(text):
    return [t for t in AUDIT_TOKENS if t not in text]


def run_heimdall(*args):
    cmd = ["nice", "-n", "10", "timeout", "30", "heimdall", *args]
    r = subprocess.run(cmd, capture_output=True, text=True,
                       errors="replace", timeout=60, cwd=str(ROOT))
    print(f"$ {' '.join(cmd)} -> rc={r.returncode}")
    if r.stdout.strip():
        print(r.stdout.rstrip())
    if r.stderr.strip():
        print(f"[stderr] {r.stderr.rstrip()}")
    return r


def no_device(r):
    return all(t not in (r.stdout + r.stderr) for t in DEVICE_TOKENS)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--seed", action="store_true",
                    help="flip v2.2.2 in tmp audit copy; must FAIL rc1")
    args = ap.parse_args()
    required = [AUDIT, BISECT, PHONE, TESTGUIDE]
    if not all(p.is_file() for p in required):
        print(f"BLOCKED: missing {[str(p) for p in required if not p.is_file()]}",
              file=sys.stderr)
        return 2
    if SCRATCH.resolve().parent != (ROOT / "tmp").resolve():
        print(f"BLOCKED: scratch escapes project tmp: {SCRATCH}", file=sys.stderr)
        return 2
    audit_before = sha(AUDIT)
    docs_before = {p: sha(p) for p in (BISECT, PHONE, TESTGUIDE)}

    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        try:
            text = AUDIT.read_text(errors="replace")
            flipped = text.replace("v2.2.2", "v9.9.9-seed")
            copy = SCRATCH / "FLASHCMD-AUDIT-seed.md"
            copy.write_text(flipped)
            print(f"seed copy: {copy} (v2.2.2 -> v9.9.9-seed)")
            check("seed: version token flipped in tmp copy",
                  flipped != text and "v9.9.9-seed" in flipped
                  and "v2.2.2" not in flipped)
            fails = audit_fails(flipped)
            check("seed: audit token asserts FAIL on flipped copy (expected)",
                  len(fails) > 0, f"missing={fails}")
            print(f"seed missing tokens (expected): {fails}")
            check("seed: production audit untouched", sha(AUDIT) == audit_before)
            print(f"RESULT {'FAIL' if fails else 'PASS'} (seed): "
                  f"{len(fails)} token failure(s), {CHECKS} checks"
                  + (" - expected" if fails else " - UNEXPECTED"))
            return 1 if fails else 0
        finally:
            if SCRATCH.is_dir():
                shutil.rmtree(SCRATCH, ignore_errors=True)
            print(f"cleaned {SCRATCH} exists={SCRATCH.exists()}")

    if shutil.which("heimdall") is None:
        print("BLOCKED: heimdall not found", file=sys.stderr)
        return 2

    a = AUDIT.read_text(errors="replace")
    check("FLASHCMD-AUDIT.md present", AUDIT.is_file())
    check("which heimdall == /usr/bin/heimdall",
          shutil.which("heimdall") == "/usr/bin/heimdall",
          f"which={shutil.which('heimdall')}")
    for tok in AUDIT_TOKENS:
        check(f"audit token {tok!r}", tok in a)

    check("capture log present", CAPTURE_LOG.is_file())
    if CAPTURE_LOG.is_file():
        c = CAPTURE_LOG.read_text(errors="replace")
        for tok in ("v2.2.2", FLASH_HELP_TOKEN,
                    "[--<partition name> <filename> ...]",
                    "Usage: heimdall <action> <action arguments>"):
            check(f"capture-log token {tok!r}", tok in c)

    for p in (BISECT, PHONE, TESTGUIDE):
        t = p.read_text(errors="replace")
        found = [s.rstrip("`,:") for s in re.findall(r"heimdall flash --BOOT \S+", t)]
        check(f"{p.name}: every heimdall flash --BOOT string is generic-form",
              len(found) > 0 and all(
                  re.fullmatch(r"heimdall flash --BOOT (\.\.\.|out/\S+\.img)",
                               s) for s in found),
              f"found={found}")
        for cmd in FLASH_CMDS:
            if cmd in t:
                check(f"audit lists {p.name} cmd {cmd!r}", cmd in a)

    bisect_text = BISECT.read_text(errors="replace")
    boot_count = bisect_text.count("--BOOT")
    check("--BOOT protocol token count in BISECT-PROTOCOL == 8",
          boot_count == 8, f"count={boot_count}")
    check("audit states --BOOT count 8",
          "--BOOT token count in BISECT-PROTOCOL.md = 8" in a)

    r = run_heimdall("version")
    check("live version: rc0 + v2.2.2 + stderr empty",
          r.returncode == 0 and r.stdout.strip() == "v2.2.2" and not r.stderr.strip(),
          f"rc={r.returncode} stdout={r.stdout!r}")
    check("live version: no device tokens", no_device(r))

    r = run_heimdall("flash", "--help")
    out = r.stdout + r.stderr
    check("live flash --help: rc0 + stderr empty",
          r.returncode == 0 and not r.stderr.strip(), f"rc={r.returncode}")
    check(f"live flash --help: flash-help token {FLASH_HELP_TOKEN!r}",
          FLASH_HELP_TOKEN in out)
    check("live flash --help: Action: flash + generic tokens",
          "Action: flash" in out and all(t in out for t in GENERIC_TOKENS))
    check("live flash --help: help-literal --BOOT/BOOT absent",
          "--BOOT" not in out and "BOOT" not in out)
    check("live flash --help: no device tokens", no_device(r))

    r_helpflash = run_heimdall("help", "flash")
    out_hf = r_helpflash.stdout + r_helpflash.stderr
    check("live help flash: rc0 + stderr empty",
          r_helpflash.returncode == 0 and not r_helpflash.stderr.strip(),
          f"rc={r_helpflash.returncode}")
    check("live help flash: Usage + Action: flash + generic tokens",
          "Usage: heimdall <action> <action arguments>" in out_hf
          and "Action: flash" in out_hf
          and all(t in out_hf for t in GENERIC_TOKENS))
    check("live help flash: no device tokens", no_device(r_helpflash))

    r_help = run_heimdall("help")
    check("live help flash == top-level help (byte-identical)",
          r_help.returncode == 0 and r_help.stdout == r_helpflash.stdout)
    check("live help: no device tokens", no_device(r_help))

    check("docs untouched during harness",
          all(sha(p) == docs_before[p] for p in docs_before))
    check("audit untouched during harness", sha(AUDIT) == audit_before)
    print(f"RESULT {'PASS' if not FAILS else 'FAIL'}: "
          f"{len(FAILS)} failure(s), {CHECKS} checks")
    return 0 if not FAILS else 1


if __name__ == "__main__":
    sys.exit(main())
