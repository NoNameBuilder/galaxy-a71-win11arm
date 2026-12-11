#!/usr/bin/env python3
"""Harness for scripts/wim-stage.py. Stdlib + wimlib-imagex.

Builds a fixture Windows-ish tree in tmp/phase-wimstage/test, captures a
real valid WIM (wimlib-imagex capture --compress=none), then proves:
apply to plain dir (no NTFS mount) -> inject 2 fixture driver packages
(+1 non-INF dir skipped) -> wimlib-imagex update into a new WIM ->
re-apply asserts injected files survive the round-trip hash-equal.
Seed: corrupt one injected file in the tree, update+re-apply, assert the
hash mismatch is DETECTED (the hash-equal assert must FAIL on seed).
Full run also runs scripts/test-production-image.py regression (plain
env, FD_PATH unset) and requires ALL PASS.

Side note: fixture WIMs live only under tmp/phase-wimstage/ (cleaned by
the lane at end). Usage: test-wim-stage.py [--seed-only]
"""
import hashlib
import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORK = ROOT / "tmp" / "phase-wimstage" / "test"
WSTAGE = ROOT / "scripts" / "wim-stage.py"
SEED_ONLY = "--seed-only" in sys.argv[1:]
FAILS = []


def check(name, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {detail}", flush=True)
    if not ok:
        FAILS.append(name)
    return ok


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def run_cmd(cmd, env=None, timeout=None):
    print("+ " + " ".join(str(c) for c in cmd), flush=True)
    r = subprocess.run([str(c) for c in cmd], capture_output=True, text=True,
                       env=env, timeout=timeout)
    out = (r.stdout or "") + (r.stderr or "")
    for ln in out.splitlines():
        if ln.strip():
            print("  | " + ln)
    return r.returncode, out


def wstage(*args, env=None):
    return run_cmd([sys.executable, str(WSTAGE)] + [str(x) for x in args], env=env)


def main():
    print(f"INFO  wim-stage harness seed_only={SEED_ONLY} work={WORK}")
    exe = shutil.which("wimlib-imagex")
    if not check("tool-wimlib-imagex", bool(exe),
                 f"{exe or 'MISSING'}; harness FAILs tool-missing honestly, never skip-passes"):
        print(f"\n{'ALL PASS' if not FAILS else 'FAILURES: ' + ', '.join(FAILS)}")
        return 1
    v = subprocess.run(["wimlib-imagex", "--version"], capture_output=True, text=True)
    print("TOOL  wimlib-imagex: " + ((v.stdout + v.stderr).strip().splitlines() or [""])[0])

    shutil.rmtree(WORK, ignore_errors=True)
    # --- fixture Windows-ish tree -> real capture ---
    t1 = WORK / "fixture-tree"
    repo1 = t1 / "Windows" / "System32" / "DriverStore" / "FileRepository"
    repo1.mkdir(parents=True)
    (t1 / "Windows" / "System32" / "config").mkdir(parents=True)
    files = {
        "Windows/System32/kernel32.dll": b"FAKE-KERNEL32-A71-" + b"K" * 2048,
        "Windows/System32/ntdll.dll": b"FAKE-NTDLL-A71-" + b"N" * 1024,
        "Windows/System32/config/SYSTEM": b"FAKE-SYSTEM-HIVE-" + b"S" * 512,
        "Windows/explorer.exe": b"MZ-FAKE-EXPLORER-" + b"E" * 1500,
        "Program Files/App/readme.txt": b"fake app\n",
    }
    for rel, data in files.items():
        p = t1 / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data)
    fixture_wim = WORK / "fixture.wim"
    rc, _ = run_cmd(["wimlib-imagex", "capture", t1, fixture_wim,
                     "Windows fixture", "--compress=none"])
    check("capture-fixture-wim", rc == 0 and fixture_wim.is_file() and fixture_wim.stat().st_size > 0,
          f"{fixture_wim} {fixture_wim.stat().st_size if fixture_wim.exists() else 0} B")
    if not fixture_wim.exists():
        print(f"\nFAILURES: {', '.join(FAILS)}")
        return 1

    # --- apply to plain dir (no NTFS mount / ntfs-3g involved) ---
    t2 = WORK / "tree2"
    rc, _ = wstage("apply", "--wim", fixture_wim, "--index", 1, "--out", t2)
    check("apply-to-dir-exit0", rc == 0, f"exit={rc}")
    kern = t2 / "Windows/System32/kernel32.dll"
    check("apply-to-dir-kernel32", kern.is_file() and sha256(kern) == sha256(t1 / "Windows/System32/kernel32.dll"),
          str(kern))
    rc, out = wstage("apply", "--wim", fixture_wim, "--index", 1, "--out", t2)
    check("apply-refuses-nonempty-out", rc != 0 and "not empty" in out, f"exit={rc}")
    env_nopath = {**os.environ, "PATH": ""}
    rc, out = wstage("apply", "--wim", fixture_wim, "--index", 1,
                     "--out", WORK / "tree-nopath", env=env_nopath)
    check("missing-tool-fails-clean", rc != 0 and "wimlib-imagex" in out, f"exit={rc}")

    # --- fixture drivers: 2 package dirs (one nested) + 1 non-INF dir ---
    drv = WORK / "fake-drivers"
    pkg_srcs = {}
    for rel, data in {
        "PkgA/fakedev.inf": b"; fake fakedev.inf fixture\n[Version]\nSignature=\"$Windows NT$\"\n",
        "PkgA/fakedev.sys": b"FAKE-FAKEDEV-SYS-" + b"A" * 777,
        "PkgA/fakedev.cat": b"FAKE-CAT-" + b"C" * 128,
        "Nested/Deep/qcdeep.inf": b"; fake qcdeep.inf fixture\n[Version]\nSignature=\"$Windows NT$\"\n",
        "Nested/Deep/qcdeep.sys": b"FAKE-QCDEEP-SYS-" + b"D" * 555,
    }.items():
        p = drv / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data)
        pkg_srcs[rel] = sha256(p)
    bad = drv / "NotADriver"
    bad.mkdir(parents=True)
    (bad / "readme.txt").write_text("not a driver package\n")
    (bad / "blob.bin").write_bytes(b"NOT-A-DRIVER")

    rc, out = wstage("inject", "--tree", t2, "--drivers", drv)
    check("inject-exit0", rc == 0, f"exit={rc}")
    check("inject-count-2-packages", "INJECTED packages=2" in out, "")
    check("inject-skips-non-inf-dir", "NotADriver" in out and "reason=no-inf" in out, "")
    repo2 = t2 / "Windows/System32/DriverStore/FileRepository"
    expect = {  # dest pkg name -> {file: source rel}
        "PkgA": ["fakedev.inf", "fakedev.sys", "fakedev.cat"],
        "Deep": ["qcdeep.inf", "qcdeep.sys"],
    }
    src_of = {"fakedev.inf": "PkgA/fakedev.inf", "fakedev.sys": "PkgA/fakedev.sys",
              "fakedev.cat": "PkgA/fakedev.cat", "qcdeep.inf": "Nested/Deep/qcdeep.inf",
              "qcdeep.sys": "Nested/Deep/qcdeep.sys"}
    ok_all = True
    for pkg, names in expect.items():
        for nm in names:
            dst = repo2 / pkg / nm
            ok = dst.is_file() and sha256(dst) == pkg_srcs[src_of[nm]]
            ok_all = ok_all and ok
            check(f"inject-{pkg}-{nm}-hash-equal", ok, f"{dst}")
    check("inject-no-notadriver-in-store", not (repo2 / "NotADriver").exists(), str(repo2))

    def update_and_reapply(tag):
        w = WORK / f"{tag}.wim"
        rc, _ = wstage("update", "--tree", t2, "--wim", fixture_wim,
                       "--index", 1, "--out-wim", w)
        check(f"{tag}-update-exit0", rc == 0, f"exit={rc} {w}")
        t3 = WORK / f"tree-{tag}"
        rc, _ = wstage("apply", "--wim", w, "--index", 1, "--out", t3)
        check(f"{tag}-reapply-exit0", rc == 0, f"exit={rc}")
        return w, t3

    orig_sys = pkg_srcs["PkgA/fakedev.sys"]
    if not SEED_ONLY:
        new_wim, t3 = update_and_reapply("new")
        check("update-wim-grew", new_wim.exists()
              and new_wim.stat().st_size > fixture_wim.stat().st_size,
              f"fixture={fixture_wim.stat().st_size} new={new_wim.stat().st_size if new_wim.exists() else 0}")
        repo3 = t3 / "Windows/System32/DriverStore/FileRepository"
        for pkg, names in expect.items():
            for nm in names:
                dst = repo3 / pkg / nm
                check(f"roundtrip-{pkg}-{nm}-hash-equal",
                      dst.is_file() and sha256(dst) == pkg_srcs[src_of[nm]], f"{dst}")
        k3 = t3 / "Windows/System32/kernel32.dll"
        check("roundtrip-base-file-intact",
              k3.is_file() and sha256(k3) == sha256(t1 / "Windows/System32/kernel32.dll"), str(k3))

    # --- seed: corrupt injected file before update -> mismatch detected ---
    victim = repo2 / "PkgA" / "fakedev.sys"
    data = bytearray(victim.read_bytes())
    data[20] ^= 0xFF
    victim.write_bytes(bytes(data))
    check("seed-corruption-applied", sha256(victim) != orig_sys, f"victim={victim}")
    _seed_wim, tseed = update_and_reapply("seed")
    sgot = tseed / "Windows/System32/DriverStore/FileRepository/PkgA/fakedev.sys"
    check("seed-hash-assert-fails-as-expected",
          sgot.is_file() and sha256(sgot) != orig_sys,
          f"seeded={sha256(sgot)[:16] if sgot.exists() else 'missing'}... orig={orig_sys[:16]}...")
    kseed = tseed / "Windows/System32/kernel32.dll"
    check("seed-base-file-unaffected",
          kseed.is_file() and sha256(kseed) == sha256(t1 / "Windows/System32/kernel32.dll"), str(kseed))

    if not SEED_ONLY:
        # Regression: production builder harness, plain env (FD_PATH unset).
        env = {k: v for k, v in os.environ.items() if k != "FD_PATH"}
        try:
            rc, out = run_cmd([sys.executable, str(ROOT / "scripts/test-production-image.py")],
                              env=env, timeout=900)
        except subprocess.TimeoutExpired:
            rc, out = -1, "TIMEOUT regression harness"
        check("regression-test-production-image", rc == 0 and "ALL PASS" in out, f"exit={rc}")
        if rc != 0 or "ALL PASS" not in out:
            print("  | regression tail:\n" + "\n".join("  | " + ln for ln in out.splitlines()[-25:]))

    print(f"\n{'ALL PASS' if not FAILS else 'FAILURES: ' + ', '.join(FAILS)}")
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
