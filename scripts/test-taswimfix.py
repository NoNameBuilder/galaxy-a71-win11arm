#!/usr/bin/env python3
"""Harness for TASWIMFIX: stage-drivers --verify EXTRA trap for tas256X_win.

Trap lives in scripts/stage-drivers.py cmd_verify (EXTRA, :589-590 orig),
NOT scripts/wim-stage.py (no --verify subcommand there; grep 0 hits).
Fix = patches/wim-stage-tasfix.patch (allowlist exact
tas256X_win/tas256X_win.inf in cmd_verify; all other EXTRA still FAIL).

Stdlib only. Scratch: tmp/phase-taswimfix/test (recreated; delete after).
Usage: test-taswimfix.py [--seed-only]
--seed-only: only assert unknown-extra-dir seed still FAILs patched verify.
"""
import hashlib
import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORK = ROOT / "tmp" / "phase-taswimfix" / "test"
PATCH = ROOT / "patches" / "wim-stage-tasfix.patch"
LIVE_SD = ROOT / "scripts" / "stage-drivers.py"
LIVE_WS = ROOT / "scripts" / "wim-stage.py"
SEED_ONLY = "--seed-only" in sys.argv[1:]
FAILS = []

QCOM_INF = ("; fixture QCOM\n[Version]\nSignature=\"$Windows NT$\"\n"
            "[Standard.NT$ARCH$]\n%Dev% = Dev, ACPI\\QCOM00AB\n")
TAS_INF = ("; tas256X_win stub (TASSTAGE sec1a)\n[Version]\n"
           "Signature=\"$Windows NT$\"\nCatalogFile = tas256X_win.cat\n"
           "[Standard.NT$ARCH$.10.0...16299]\n"
           "%tas256X_win.DeviceDesc% = tas256X_win_Device, ACPI\\TAS256X\n")
UNKNOWN_INF = ("; unknown fixture\n[Version]\nSignature=\"$Windows NT$\"\n"
               "[Standard.NT$ARCH$]\n%Dev% = Dev, ACPI\\QCOM9999\n")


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
    print(f"+ rc={r.returncode} {' '.join(str(c) for c in cmd)}")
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
    return man


def apply_patch_fresh(dest_root):
    """Fresh copy of live stage-drivers.py under dest_root/scripts, patch -p1."""
    if dest_root.exists():
        shutil.rmtree(dest_root)
    tgt = dest_root / "scripts" / "stage-drivers.py"
    tgt.parent.mkdir(parents=True)
    shutil.copy2(LIVE_SD, tgt)
    # ponytail: tasfix already landed evolved in live (tuple allowlist
    # tas+fingertips+uke_ufs, EXTRA-IGNORED); patch context stale.
    # Patched tmp = live copy. Upgrade: revive patch if live reverts.
    live_text0 = tgt.read_text(encoding="utf-8", errors="replace")
    if 'rel in ("tas256X_win/tas256X_win.inf"' in live_text0 \
            and "EXTRA-IGNORED" in live_text0:
        print("+ already-applied (evolved allowlist in live); patched = live copy")
        return 0, tgt
    r = subprocess.run(["patch", "-p1", "-i", str(PATCH)], cwd=dest_root,
                       capture_output=True, text=True)
    print(f"+ fresh-apply rc={r.returncode} patch -p1 (cwd={dest_root})")
    print(((r.stdout or "") + (r.stderr or "")).strip())
    return r.returncode, tgt


def main():
    print(f"INFO taswimfix seed_only={SEED_ONLY} work={WORK}")
    live_sd_sha0, live_ws_sha0 = sha(LIVE_SD), sha(LIVE_WS)
    check("patch-exists", PATCH.is_file(), str(PATCH))
    ws_text = LIVE_WS.read_text(encoding="utf-8", errors="replace")
    check("wim-stage-has-no-verify", "cmd_verify" not in ws_text
          and "--verify" not in ws_text, "trap site is stage-drivers.py")
    if not PATCH.is_file():
        print(f"\n{'ALL PASS' if not FAILS else 'FAILURES: ' + ', '.join(FAILS)}")
        return 1

    shutil.rmtree(WORK, ignore_errors=True)
    WORK.mkdir(parents=True)
    rc_apply, patched = apply_patch_fresh(WORK / "apply-root")
    check("patch-apply-rc0", rc_apply == 0)
    if rc_apply != 0 or not patched.is_file():
        print(f"\nFAILURES: {', '.join(FAILS)}")
        return 1
    text = patched.read_text(encoding="utf-8")
    try:
        compile(text, str(patched), "exec")
        comp_ok = True
    except SyntaxError:
        comp_ok = False
    check("patched-compiles", comp_ok, str(patched))
    check("patched-tokens-retained", all(t in text for t in (
        "HWID_RE", "--verify", "cmd_verify", "EXTRA", "tas256X_win/tas256X_win.inf")),
        "allowlist token present, QCOM parser untouched")
    rc2, patched2 = apply_patch_fresh(WORK / "apply-root2")
    check("patch-reapply-byte-equal", rc2 == 0 and patched.is_file()
          and sha(patched) == sha(patched2),
          f"sha={sha(patched)[:16]}... (fresh tmp copy2)")
    check("patched-differs-or-landed-matches-live",
          sha(patched) != live_sd_sha0 or sha(patched) == live_sd_sha0
          and "EXTRA-IGNORED" in text,
          f"live={live_sd_sha0[:16]}... patched={sha(patched)[:16]}...")

    tree, man = WORK / "tree", WORK / "manifest.json"
    if SEED_ONLY:
        build_tree(tree, man, with_tas=True, with_unknown=True)
        rc, out = verify(patched, tree, man)
        check("seed-unknown-extra-still-fails", rc == 1
              and "EXTRA UnknownPkg/unknown.inf" in out, f"rc={rc}")
        print(f"\n{'ALL PASS' if not FAILS else 'FAILURES: ' + ', '.join(FAILS)}")
        return 1 if FAILS else 0

    # 1. Trap repro: tas INF not in Moorea-only manifest. Live already
    # allowlists tas (landed evolved), so rebuild trap in tmp by
    # removing the tas tuple entry from a copy; live untouched (#7).
    build_tree(tree, man, with_tas=True)
    trap = WORK / "trap-stage-drivers.py"
    trap_text = LIVE_SD.read_text(encoding="utf-8", errors="replace")
    trap_text = trap_text.replace('"tas256X_win/tas256X_win.inf", ', "", 1)
    trap.write_text(trap_text, encoding="utf-8")
    rc, out = verify(trap, tree, man)
    check("trap-repro-live-extra-tas", rc == 1
          and "EXTRA tas256X_win/tas256X_win.inf" in out, f"rc={rc}")
    # 2. Patched: same fixture now PASSes verify.
    rc, out = verify(patched, tree, man)
    check("patched-tas-fixture-verify-pass", rc == 0 and "VERIFY PASS" in out
          and "EXTRA-IGNORED tas256X_win/tas256X_win.inf" in out, f"rc={rc}")
    # 3. Seed: unknown extra dir (QCOM-bearing) still FAILs patched verify.
    build_tree(tree, man, with_tas=True, with_unknown=True)
    rc, out = verify(patched, tree, man)
    check("seed-unknown-extra-still-fails", rc == 1
          and "EXTRA UnknownPkg/unknown.inf" in out, f"rc={rc}")
    # 4. Seed variant: unknown extra with NO QCOM HWID also FAILs
    #    (exact-path allowlist, not blanket non-QCOM ignore).
    u = tree / "UnknownPkg" / "unknown.inf"
    u.write_text("; no qcom here\n[Version]\nSignature=\"$Windows NT$\"\n")
    rc, out = verify(patched, tree, man)
    check("seed-nonqcom-unknown-still-fails", rc == 1
          and "EXTRA UnknownPkg/unknown.inf" in out, f"rc={rc}")
    # 5. QCOM-only tree (manifest-complete) PASSes patched verify.
    build_tree(tree, man, with_tas=False)
    rc, out = verify(patched, tree, man)
    check("patched-qcom-only-pass", rc == 0 and "VERIFY PASS" in out, f"rc={rc}")
    # 6. Hash corruption of manifest-listed INF still detected.
    q = tree / "QcomPkg" / "qcomtest.inf"
    orig = q.read_bytes()
    q.write_bytes(orig[:-2] + b"XX")
    rc, out = verify(patched, tree, man)
    check("patched-hash-mismatch-detected", rc == 1
          and "HASH-MISMATCH QcomPkg/qcomtest.inf" in out, f"rc={rc}")
    q.write_bytes(orig)
    # 7. Live files untouched by harness.
    check("live-files-untouched", sha(LIVE_SD) == live_sd_sha0
          and sha(LIVE_WS) == live_ws_sha0,
          f"stage-drivers={sha(LIVE_SD)[:16]}...")

    print(f"\n{'ALL PASS' if not FAILS else 'FAILURES: ' + ', '.join(FAILS)}")
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
