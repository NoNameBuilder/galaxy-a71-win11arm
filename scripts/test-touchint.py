#!/usr/bin/env python3
"""TOUCHINT harness: live stage-drivers.py touchfix allowlist.

Stdlib only. Scratch tmp/phase-touchint/test (recreated each run).
Checks live tokens + post sha, fixture --verify PASS with a
fingertips556a stub INF, tas256X_win stub still ignored (prior
allowlist intact), unknown-extra FAIL (negative control), and seed:
tmp copy with allowlist line/block removed -> touch fixture FAILs.
Live file never mutated; vendor/drivers never touched.
"""
import hashlib
import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORK = ROOT / "tmp" / "phase-touchint" / "test"
LIVE = ROOT / "scripts" / "stage-drivers.py"
PATCH = ROOT / "patches" / "stage-drivers-touchfix.patch"
# ponytail: blob-pin = sha256 of HEAD:scripts/stage-drivers.py at SHAFIX24
# (live = HEAD blob, HEAD may move on unrelated blobs). Bump when it lands.
POST_SHA = "7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39"
PRE_SHA = "01e368c6a3d828f9f1d1786a7714f697eab9a90e32d7ef3d8f1fe438a2e1ece3"
FAILS = []

QCOM_INF = ("; fixture QCOM\n[Version]\nSignature=\"$Windows NT$\"\n"
            "[Standard.NT$ARCH$]\n%Dev% = Dev, ACPI\\QCOM00AB\n")
TOUCH_INF = ("; fingertips556a stub\n[Version]\nSignature=\"$Windows NT$\"\n"
             "CatalogFile = FingerTipS556A.cat\n"
             "[Standard.NT$ARCH$.10.0...22000]\n"
             "%DeviceDesc% = FingerTipS556A, ACPI\\STFT556A\n")
TAS_INF = ("; tas256X_win stub\n[Version]\nSignature=\"$Windows NT$\"\n"
           "CatalogFile = tas256X_win.cat\n"
           "[Standard.NT$ARCH$.10.0...16299]\n"
           "%tas256X_win.DeviceDesc% = tas256X_win_Device, ACPI\\TAS256X\n")
UNKNOWN_INF = ("; unknown fixture\n[Version]\nSignature=\"$Windows NT$\"\n"
               "[Standard.NT$ARCH$]\n%Dev% = Dev, ACPI\\QCOM9999\n")

# ponytail: live evolved past touchfix via ukefix to the 3-entry tuple
# (SHAFIX22/23); seed strips whole branch. Historical 2-entry line kept
# only for patch-file-tokens (touchfix patch itself unchanged).
ALLOW_LINE = ('            if rel in ("tas256X_win/tas256X_win.inf", '
              '"fingertips556a/FingerTipS556A.inf", "uke_ufs/uke_ufs.inf"):\n')
PATCH_LINE = ('            if rel in ("tas256X_win/tas256X_win.inf", '
              '"fingertips556a/FingerTipS556A.inf"):\n')
BLOCK = (ALLOW_LINE +
         '                ignored.append(rel)\n'
         '            else:\n'
         '                bad.append(f"EXTRA {rel}")\n')
SEED_BLOCK = '            bad.append(f"EXTRA {rel}")\n'
OLD_LINE = '            if rel == "tas256X_win/tas256X_win.inf":\n'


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


def build_tree(tree, manifest, with_touch=False, with_tas=False,
               with_unknown=False):
    if tree.exists():
        shutil.rmtree(tree)
    q = tree / "QcomPkg" / "qcomtest.inf"
    q.parent.mkdir(parents=True)
    q.write_text(QCOM_INF, encoding="utf-8")
    if with_touch:
        t = tree / "fingertips556a" / "FingerTipS556A.inf"
        t.parent.mkdir(parents=True)
        t.write_text(TOUCH_INF, encoding="utf-8")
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
    print(f"INFO touchint work={WORK}")
    live_sha0 = sha(LIVE)
    text = LIVE.read_text(encoding="utf-8")
    check("live-post-sha", live_sha0 == POST_SHA, f"{live_sha0[:16]}...")
    check("live-not-pre-sha", live_sha0 != PRE_SHA, f"{live_sha0[:16]}...")
    check("live-tokens", all(t in text for t in (
        "HWID_RE", "--verify", "cmd_verify", "EXTRA",
        "EXTRA-IGNORED", "allowlisted tas256X_win/fingertips556a/uke_ufs",
        "tas256X_win/tas256X_win.inf",
        "fingertips556a/FingerTipS556A.inf",
        "uke_ufs/uke_ufs.inf")), "exact-path allowlist")
    check("live-allowlist-line", ALLOW_LINE in text, "touchfix line present")
    check("live-old-tas-only-line-absent", OLD_LINE not in text,
          "tas-only if replaced, not duplicated")
    patch_text = PATCH.read_text(encoding="utf-8") if PATCH.is_file() else ""
    check("patch-file-tokens", PATCH_LINE.strip() in patch_text
          and OLD_LINE.strip() in patch_text
          and "stage-drivers-touchfix" not in patch_text,
          "patch matches live change")
    try:
        compile(text, str(LIVE), "exec")
        comp = True
    except SyntaxError:
        comp = False
    check("live-compiles", comp)

    shutil.rmtree(WORK, ignore_errors=True)
    WORK.mkdir(parents=True)
    tree, man = WORK / "tree", WORK / "manifest.json"

    # Live fixture: touch stub not in Moorea-only manifest -> PASS, ignored.
    build_tree(tree, man, with_touch=True)
    rc, out = verify(LIVE, tree, man)
    check("fixture-touch-verify-pass", rc == 0 and "VERIFY PASS" in out
          and "EXTRA-IGNORED fingertips556a/FingerTipS556A.inf" in out
          and "\n  EXTRA fingertips556a/FingerTipS556A.inf" not in out,
          f"rc={rc}")

    # Prior allowlist intact: tas stub alone still ignored.
    build_tree(tree, man, with_tas=True)
    rc, out = verify(LIVE, tree, man)
    check("fixture-tas-still-ignored", rc == 0 and "VERIFY PASS" in out
          and "EXTRA-IGNORED tas256X_win/tas256X_win.inf" in out
          and "\n  EXTRA tas256X_win/tas256X_win.inf" not in out, f"rc={rc}")

    # Both allowlisted packages together -> PASS.
    build_tree(tree, man, with_touch=True, with_tas=True)
    rc, out = verify(LIVE, tree, man)
    check("fixture-both-ignored-pass", rc == 0 and "VERIFY PASS" in out
          and "EXTRA-IGNORED fingertips556a/FingerTipS556A.inf" in out
          and "EXTRA-IGNORED tas256X_win/tas256X_win.inf" in out, f"rc={rc}")

    # Negative control: unknown extra -> FAIL EXTRA.
    build_tree(tree, man, with_touch=True, with_tas=True, with_unknown=True)
    rc, out = verify(LIVE, tree, man)
    check("control-unknown-extra-fails", rc == 1
          and "VERIFY FAIL" in out
          and "EXTRA UnknownPkg/unknown.inf" in out, f"rc={rc}")

    # Seed: tmp copy, remove allowlist line/block -> touch fixture FAILs.
    if BLOCK not in text:
        check("seed-block-found", False, "allowlist block not in live text")
    else:
        seeded = WORK / "seeded-stage-drivers.py"
        seeded.write_text(text.replace(BLOCK, SEED_BLOCK), encoding="utf-8")
        seeded_text = seeded.read_text(encoding="utf-8")
        check("seed-allowlist-removed",
              ALLOW_LINE not in seeded_text
              and "fingertips556a/FingerTipS556A.inf" not in seeded_text,
              "allowlist line removed in seed copy")
        try:
            compile(seeded_text, str(seeded), "exec")
            scomp = True
        except SyntaxError:
            scomp = False
        check("seed-compiles", scomp)
        build_tree(tree, man, with_touch=True)
        rc, out = verify(seeded, tree, man)
        check("seed-fixture-fails", rc == 1
              and "EXTRA fingertips556a/FingerTipS556A.inf" in out, f"rc={rc}")

    check("live-untouched", sha(LIVE) == live_sha0,
          f"{sha(LIVE)[:16]}...")
    print(f"\n{'ALL PASS' if not FAILS else 'FAILURES: ' + ', '.join(FAILS)}")
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
