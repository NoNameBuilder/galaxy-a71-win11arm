#!/usr/bin/env python3
"""Harness for scripts/flash-a71-boot.sh (FLASHKIT1). Stdlib only.

Runs tests a-d live in tmp/phase-flashkit1/ (self-cleaned every exit):
  (a) junk PIT (default tmp/phase-flash-pit.txt, 389B) -> refuse rc2
  (b) synthetic valid PIT (BOOT block count 16384 -> 67108864B) +
      boot12-fd12 dry-run -> PASS rc0, prints exact heimdall command
  (c) oversize synthetic img (>BOOT) -> refuse rc1 (size gate isolated
      with --allow-unknown-sha)
  (d) unknown basename/sha, no flag -> refuse rc1
--execute is NEVER invoked here (static ordering check only: command
print before PITGO check before exec heimdall). No heimdall execution.

--seed: copies FLASHKIT1-AUDIT.md to scratch, flips the boot12-fd12 sha
token in the copy, audit-token asserts on copy must FAIL rc1.
"""
import argparse
import hashlib
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "scripts" / "flash-a71-boot.sh"
AUDIT = ROOT / "FLASHKIT1-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-flashkit1"
BOOT12_IMG = "out/Mu-a71-boot12-fd12.img"
BOOT12_SHA = "5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15"
VALID_PIT = ("--- Entry #1 ---\nPartition Name: BOOT\n"
             "Partition Block Count: 16384\n")
KNOWN = {
    "Mu-a71-boot-bisect.img": "c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82",
    "Mu-a71-boot-pristine.img": "d6fb941a83ac7f2c514bee1e0ecab78f6ae880239723d9f3ad11494720923be7",
    "Mu-a71-boot-seclog.img": "75bfa64ccfa38ca780d7d000f40a3a114162e1b4cef5cac44bc36ddb5dd979e3",
    "Mu-a71-boot10.img": "ccc3478ce91fc487e284852c04f9644d55fd15ec1e891eeef306ece3a2abc032",
    "Mu-a71-boot11.img": "592331d97f6d4a1786841ba22e7d51cbd58614f8b2250d2ad0594d2db8e94c17",
    "Mu-a71-boot12.img": "81fbd008fac58be1043b2341cadedaba874f5ffa4cd1ff581fcb6a274982e3e5",
    "Mu-a71-boot12-fd12.img": BOOT12_SHA,
    "Mu-a71-boot-memmaprev.img": "731d8033f04e418cb1a4f73328b027abd5a79d0d06ec2c8b8823d28077fe01d4",
    "Mu-a71-boot-r08rev.img": "7518706f2aa0f37b9c621c200c73b690012f67a622a68dd500bfb5793f1868bb",
    "Mu-a71-boot-r11rev.img": "cacbb7ada8c5fc520590552e9ce1ca9a6bf5fc97223b200af189038e110aab4b",
    "Mu-a71-boot-r09rev.img": "10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d",
}
FAILS = []
CHECKS = 0


def check(name, ok, detail=""):
    global CHECKS
    CHECKS += 1
    print(f"{'PASS' if ok else 'FAIL'} {name}" + (f" :: {detail}" if detail and not ok else ""))
    if not ok:
        FAILS.append(name)
    return ok


def run_flash(*args):
    r = subprocess.run(["nice", "-n", "10", "bash", str(SCRIPT), *args],
                       cwd=ROOT, capture_output=True, text=True, timeout=60)
    return r.returncode, r.stdout + r.stderr


def audit_tokens(text):
    toks = list(KNOWN.values()) + [
        "BOOT-SIZE-NOT-FOUND", "67108864", "16384", "parsed_int", "4096",
        "PITGO=1", "heimdall flash --BOOT out/Mu-a71-boot12-fd12.img",
        "BOOT_bytes=parsed_int*4096=67108864", "img_size=1564672",
        "REFUSE rc2", "oversize", "unknown sha", "--allow-unknown-sha",
        "dry-run", "test (a)", "test (b)", "test (c)", "test (d)",
        "Gate: image size must be ≤ BOOT size else STOP — do not flash.",
    ]
    return [t for t in toks if t not in text]


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--seed", action="store_true",
                    help="flip boot12 sha token in tmp audit copy; must FAIL rc1")
    args = ap.parse_args()
    if ROOT.resolve() not in SCRATCH.resolve().parents and SCRATCH.resolve().parent != (ROOT / "tmp").resolve():
        print(f"BLOCKED: scratch escapes project tmp: {SCRATCH}", file=sys.stderr)
        return 2
    try:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        audit_before = hashlib.sha256(AUDIT.read_bytes()).hexdigest() if AUDIT.is_file() else None

        if args.seed:
            if not AUDIT.is_file():
                print(f"MISSING: {AUDIT}", file=sys.stderr)
                return 2
            seed_copy = SCRATCH / "FLASHKIT1-AUDIT-seed.md"
            text = AUDIT.read_text()
            flipped = text.replace(BOOT12_SHA, BOOT12_SHA[:-1] + ("0" if BOOT12_SHA[-1] != "0" else "1"))
            seed_copy.write_text(flipped)
            missing = audit_tokens(seed_copy.read_text())
            detected = bool(missing)
            check("seed: flipped boot12 sha token detected in tmp copy", detected, str(missing[:3]))
            untouched = hashlib.sha256(AUDIT.read_bytes()).hexdigest() == audit_before
            check("seed: production audit untouched", untouched)
            print(f"RESULT {'FAIL' if detected else 'PASS'} (seed, expected FAIL): "
                  f"failures={FAILS}")
            return 1 if detected else 0

        # Static: --execute ordering in script (never invoked by this harness).
        src = SCRIPT.read_text()
        i_print = src.find('echo "heimdall flash --BOOT $IMG"')
        i_pitgo = src.find('"${PITGO:-}" != "1"')
        i_exec = src.find('exec heimdall flash --BOOT "$IMG"')
        check("static: command printed before PITGO check before exec",
              0 <= i_print < i_pitgo < i_exec, f"{i_print},{i_pitgo},{i_exec}")
        check("static: dry-run default (EXECUTE=0)", "EXECUTE=0" in src)
        check("static: PITGO=1 required for execute", 'PITGO:-' in src and '"1"' in src)

        valid_pit = SCRATCH / "valid-pit.txt"
        valid_pit.write_text(VALID_PIT)
        pit_rel = str(valid_pit.relative_to(ROOT))

        # (a) junk PIT, default pit file -> rc2
        rc, out = run_flash(BOOT12_IMG)
        check("test (a): junk PIT default refuses rc2", rc == 2, f"rc={rc} out={out!r}")
        check("test (a): BOOT-SIZE-NOT-FOUND + REFUSE rc2",
              "BOOT-SIZE-NOT-FOUND" in out and "REFUSE rc2" in out)

        # (b) synthetic valid PIT + boot12 dry-run -> rc0, exact command
        rc, out = run_flash(BOOT12_IMG, "--pit", pit_rel)
        check("test (b): valid PIT boot12 dry-run rc0", rc == 0, f"rc={rc} out={out!r}")
        check("test (b): exact command printed",
              f"heimdall flash --BOOT {BOOT12_IMG}" in out)
        check("test (b): BOOT_bytes=67108864 gate values",
              "BOOT_bytes=parsed_int*4096=67108864" in out and "img_size=1564672" in out
              and BOOT12_SHA in out and "parsed_int=16384" in out)
        check("test (b): dry-run executes nothing", "dry-run: nothing executed" in out)

        # (c) oversize synthetic (>BOOT_BYTES) -> rc1, size gate isolated
        big = SCRATCH / "big.img"
        with big.open("wb") as f:
            f.truncate(67108865)
        rc, out = run_flash(str(big.relative_to(ROOT)), "--pit", pit_rel,
                            "--allow-unknown-sha")
        check("test (c): oversize refuses rc1", rc == 1 and "oversize" in out,
              f"rc={rc} out={out!r}")

        # (d) unknown sha, no flag -> rc1
        small = SCRATCH / "small.img"
        small.write_bytes(b"\0" * 4096)
        rc, out = run_flash(str(small.relative_to(ROOT)), "--pit", pit_rel)
        check("test (d): unknown sha refuses rc1", rc == 1 and "unknown sha" in out,
              f"rc={rc} out={out!r}")

        # Extra: missing image -> rc1
        rc, out = run_flash("out/no-such-boot.img", "--pit", pit_rel)
        check("extra: missing img refuses rc1", rc == 1 and "image not found" in out,
              f"rc={rc} out={out!r}")

        # Audit tokens
        if AUDIT.is_file():
            missing = audit_tokens(AUDIT.read_text())
            check("audit tokens present (11 known shas + gates)", not missing, str(missing))
        else:
            check("audit present", False, str(AUDIT))

        print(f"RESULT {'PASS' if not FAILS else 'FAIL'}: {len(FAILS)} failure(s), {CHECKS} checks")
        return 0 if not FAILS else 1
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
        print(f"cleanup: scratch removed, exists={SCRATCH.exists()}")


if __name__ == "__main__":
    sys.exit(main())
