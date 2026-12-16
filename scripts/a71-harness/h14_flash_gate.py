"""H14: the sanctioned flash path refuses everything except a dry-run by default.

`scripts/flash-a71-boot.sh` is the only script allowed to flash the boot
partition. This harness exercises its gates with a fake `heimdall` on PATH, so a
mistake would hit the fake, never the phone:

  1. missing image                 -> rc1, no heimdall
  2. unparsable PIT                -> rc2, no heimdall
  3. unknown image hash            -> rc1, no heimdall
  4. valid PIT, unknown override   -> rc0 dry-run, prints `flash --BOOT`, no heimdall
  5. image bigger than the PIT BOOT size -> rc1, no heimdall
  6. --execute without PITGO=1     -> rc1, no heimdall
  7. --execute with PITGO=1        -> fake heimdall called with exactly `flash --BOOT <img>`

--self-test removes the size gate from a copy of the script and requires check 5
to notice, so this harness cannot silently pass a broken gate.
"""

import os
import shutil
import stat
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib

ROOT = lib.PROJECT
SCRIPT = os.path.join(ROOT, "scripts/flash-a71-boot.sh")
PIT = os.path.join(ROOT, "tmp/phase-flash-pit.txt")
TMP = os.path.join(ROOT, "tmp", "harness-h14")
IMG = os.path.join(lib.UEFI, "Mu-a71.img")


def setup():
    shutil.rmtree(TMP, ignore_errors=True)
    os.makedirs(os.path.join(TMP, "bin"))
    fake = os.path.join(TMP, "bin", "heimdall")
    with open(fake, "w") as f:
        f.write('#!/bin/sh\nprintf "%s\\n" "$*" > "$(dirname "$0")/called"\n')
    os.chmod(fake, os.stat(fake).st_mode | stat.S_IEXEC)
    junk = os.path.join(TMP, "junk.pit")
    with open(junk, "w") as f:
        f.write("no such entry here\n")
    big = os.path.join(TMP, "big.img")
    with open(big, "wb") as f:
        f.truncate((119818 - 103435 + 1) * 4096 + 4096)
    return fake, junk, big


def run(script, args, execute=False):
    env = dict(os.environ)
    env["PATH"] = os.path.join(TMP, "bin") + ":" + env.get("PATH", "")
    env.pop("PITGO", None)
    if execute:
        env["PITGO"] = "1"
    r = subprocess.run([script] + args, capture_output=True, text=True, env=env, cwd=ROOT)
    called = os.path.join(TMP, "bin", "called")
    hit = open(called).read().strip() if os.path.isfile(called) else ""
    if os.path.isfile(called):
        os.remove(called)
    return r.returncode, r.stdout + r.stderr, hit


def gates(script):
    fails = []
    common = ["--allow-unknown-sha"]
    rc, out, hit = run(script, [os.path.join(TMP, "nope.img"), "--pit", PIT])
    if rc != 1 or hit or "image not found" not in out:
        fails.append("missing image: rc=%d hit=%r" % (rc, hit))
    rc, out, hit = run(script, [IMG, "--pit", os.path.join(TMP, "junk.pit"), "--allow-unknown-sha"])
    if rc != 2 or hit:
        fails.append("junk PIT: rc=%d hit=%r" % (rc, hit))
    rc, out, hit = run(script, [IMG, "--pit", PIT])
    if rc != 1 or hit or "unknown sha" not in out:
        fails.append("unknown sha: rc=%d hit=%r" % (rc, hit))
    rc, out, hit = run(script, [IMG, "--pit", PIT] + common)
    if rc != 0 or hit or "heimdall flash --BOOT" not in out or "dry-run: nothing executed" not in out:
        fails.append("dry-run: rc=%d hit=%r" % (rc, hit))
    rc, out, hit = run(script, [os.path.join(TMP, "big.img"), "--pit", PIT] + common)
    if rc != 1 or hit or "oversize" not in out:
        fails.append("oversize: rc=%d hit=%r" % (rc, hit))
    rc, out, hit = run(script, [IMG, "--pit", PIT] + common + ["--execute"])
    if rc != 1 or hit or "PITGO" not in out:
        fails.append("execute without PITGO: rc=%d hit=%r" % (rc, hit))
    rc, out, hit = run(script, [IMG, "--pit", PIT] + common + ["--execute"], execute=True)
    if rc != 0 or hit != "flash --BOOT " + IMG:
        fails.append("execute with PITGO: rc=%d hit=%r" % (rc, hit))
    return fails


def main():
    fake, junk, big = setup()
    try:
        fails = gates(SCRIPT)
        if fails:
            for f in fails:
                print("FAIL", f)
            return 1
        print("PASS H14: flash script refuses junk/unknown/oversize, dry-run default, only --BOOT")

        if "--self-test" in sys.argv:
            broken = os.path.join(TMP, "flash-no-size-gate.sh")
            with open(SCRIPT, encoding="utf-8") as f:
                text = f.read()
            mutated = text.replace('if [ "$IMG_SIZE" -gt "$BOOT_BYTES" ]; then',
                                   'if false; then', 1)
            if mutated == text:
                print("SELF-TEST ERROR: size gate mutation did not apply")
                return 1
            with open(broken, "w", encoding="utf-8") as f:
                f.write(mutated)
            os.chmod(broken, os.stat(broken).st_mode | stat.S_IEXEC)
            got = gates(broken)
            if not any("oversize" in g for g in got):
                print("SELF-TEST FAIL: a script without the size gate passed")
                return 1
            print("self-test: size-gate mutant rejected")
        return 0
    finally:
        shutil.rmtree(TMP, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main())
