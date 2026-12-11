#!/usr/bin/env python3
"""TASWIMINT harness: live stage-drivers.py tas256X_win allowlist (fix B).

Stdlib only. Scratch tmp/phase-taswimint/test (recreated each run).
Checks live tokens + post sha, fixture --verify PASS with tas stub INF,
unknown-extra FAIL (negative control), and seed: tmp copy with allowlist
branch removed -> tas fixture FAIL EXTRA. Live file never mutated.
"""
import hashlib
import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORK = ROOT / "tmp" / "phase-taswimint" / "test"
LIVE = ROOT / "scripts" / "stage-drivers.py"
# ponytail: blob-pin = sha256 of HEAD:scripts/stage-drivers.py at SHAFIX23
# (live = HEAD blob, HEAD may move on unrelated blobs). Bump when it lands.
POST_SHA = "7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39"
FAILS = []

QCOM_INF = ("; fixture QCOM\n[Version]\nSignature=\"$Windows NT$\"\n"
            "[Standard.NT$ARCH$]\n%Dev% = Dev, ACPI\\QCOM00AB\n")
TAS_INF = ("; tas256X_win stub\n[Version]\nSignature=\"$Windows NT$\"\n"
           "CatalogFile = tas256X_win.cat\n"
           "[Standard.NT$ARCH$.10.0...16299]\n"
           "%tas256X_win.DeviceDesc% = tas256X_win_Device, ACPI\\TAS256X\n")
UNKNOWN_INF = ("; unknown fixture\n[Version]\nSignature=\"$Windows NT$\"\n"
               "[Standard.NT$ARCH$]\n%Dev% = Dev, ACPI\\QCOM9999\n")

# ponytail: evolved tuple allowlist in live stage-drivers.py (SHAFIX22/23);
# seed strips whole branch -> tas fixture EXTRA FAIL. Upgrade: revive
# single-path BLOCK if live reverts to `if rel == ...`.
BLOCK = ('            if rel in ("tas256X_win/tas256X_win.inf", '
         '"fingertips556a/FingerTipS556A.inf", "uke_ufs/uke_ufs.inf"):\n'
         '                ignored.append(rel)\n'
         '            else:\n'
         '                bad.append(f"EXTRA {rel}")\n')
SEED_BLOCK = '            bad.append(f"EXTRA {rel}")\n'


def check(name, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {detail}", flush=True)
    if not ok:
        FAILS.append(name)
    return ok


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def verify(script, tree, manifest):
    cmd = [sys.executable, str(script), "--verify", str(tree),
           "--manifest", str(manifest)]
    r = subprocess.run(cmd, capture_output=True, text=True)
    out = (r.stdout or "") + (r.stderr or "")
    print(f"+ rc={r.returncode} verify {tree}")
    for ln in out.splitlines():
        if ln.strip():
            print("  | " + ln)
    return r.returncode, out


def build_tree(tree, manifest, with_tas=True, with_unknown=False):
    if tree.exists():
        shutil.rmtree(tree)
    q = tree / "QcomPkg" / "qcomtest.inf"
    q.parent.mkdir(parents=True)
    q.write_text(QCOM_INF, encoding="utf-8")
    if with_tas:
        t = tree / "tas256X_win" / "tas256X_win.inf"
        t.parent.mkdir(parents=True)
        t.write_text(TAS_INF, encoding="utf-8")
    if with_unknown:
        u = tree / "UnknownPkg" / "unknown.inf"
        u.parent.mkdir(parents=True)
        u.write_text(UNKNOWN_INF, encoding="utf-8")
    man = {"schema": 1, "infs": [{"path": "QcomPkg/qcomtest.inf",
                                   "size": q.stat().st_size,
                                   "sha256_after": sha(q)}]}
    manifest.parent.mkdir(parents=True, exist_ok=True)
    manifest.write_text(json.dumps(man, indent=2) + "\n", encoding="utf-8")


def main():
    print(f"INFO taswimint work={WORK}")
    live_sha0 = sha(LIVE)
    text = LIVE.read_text(encoding="utf-8")
    check("live-post-sha", live_sha0 == POST_SHA, f"{live_sha0[:16]}...")
    check("live-tokens", all(t in text for t in (
        "HWID_RE", "--verify", "cmd_verify", "EXTRA",
        "tas256X_win/tas256X_win.inf", "fingertips556a/FingerTipS556A.inf",
        "uke_ufs/uke_ufs.inf", "EXTRA-IGNORED",
        "allowlisted tas256X_win/fingertips556a/uke_ufs")),
        "fix B exact-path allowlist present")
    try:
        compile(text, str(LIVE), "exec")
        comp = True
    except SyntaxError:
        comp = False
    check("live-compiles", comp)

    shutil.rmtree(WORK, ignore_errors=True)
    WORK.mkdir(parents=True)
    tree, man = WORK / "tree", WORK / "manifest.json"

    # Live fixture: tas stub not in Moorea-only manifest -> PASS, ignored.
    build_tree(tree, man, with_tas=True)
    rc, out = verify(LIVE, tree, man)
    check("fixture-tas-verify-pass", rc == 0 and "VERIFY PASS" in out
          and "EXTRA-IGNORED tas256X_win/tas256X_win.inf" in out
          and "\n  EXTRA tas256X_win/tas256X_win.inf" not in out, f"rc={rc}")

    # Negative control: unknown extra dir -> FAIL EXTRA.
    build_tree(tree, man, with_tas=True, with_unknown=True)
    rc, out = verify(LIVE, tree, man)
    check("control-unknown-extra-fails", rc == 1
          and "EXTRA UnknownPkg/unknown.inf" in out, f"rc={rc}")

    # Seed: tmp copy, remove allowlist line/branch -> tas fixture FAILs.
    if BLOCK not in text:
        check("seed-block-found", False, "allowlist block not in live text")
    else:
        seeded = WORK / "seeded-stage-drivers.py"
        seeded.write_text(text.replace(BLOCK, SEED_BLOCK), encoding="utf-8")
        check("seed-allowlist-removed",
              BLOCK not in seeded.read_text(encoding="utf-8"),
              "allowlist if-line removed in seed copy")
        try:
            compile(seeded.read_text(encoding="utf-8"), str(seeded), "exec")
            scomp = True
        except SyntaxError:
            scomp = False
        check("seed-compiles", scomp)
        build_tree(tree, man, with_tas=True)
        rc, out = verify(seeded, tree, man)
        check("seed-fixture-fails", rc == 1
              and "EXTRA tas256X_win/tas256X_win.inf" in out, f"rc={rc}")

    check("live-untouched", sha(LIVE) == live_sha0,
          f"{sha(LIVE)[:16]}...")
    print(f"\n{'ALL PASS' if not FAILS else 'FAILURES: ' + ', '.join(FAILS)}")
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
