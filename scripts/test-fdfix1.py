#!/usr/bin/env python3
"""FDFIX1 harness: bash -n + stub-df gate tests. NEVER runs real build path.

(a) small-free df stub -> DISK-GATE-STOP rc3, no cp/rm/build tool called.
(b) garbage df stub   -> DISK-GATE-STOP rc3 (fail-closed).
(c) big-free df stub  -> DISK-GATE-PASS, then dies at rm shim (exit 9);
    every dangerous tool is a logging shim in scratch PATH first.
(d) --check with big df + dummy preflight env -> rc0 before any rm/cp.

--seed: audit copy in scratch with sha token flipped must FAIL rc1.
Scratch: tmp/phase-fdfix1/ only, removed on exit. Stdlib only.
"""
import os, pathlib, shutil, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "scripts/fd-build-windows11.sh"
AUDIT = ROOT / "FDFIX1-AUDIT.md"
SCRATCH = ROOT / "tmp/phase-fdfix1"
EXPECTED_SHA = "ecb0eca0fb01dff766ec30494d3d30b3d902245025b3ceff953085daff1ea8f8"
FORBIDDEN = ["cp", "rm", "mv", "mkdir", "rsync", "patch", "iasl", "make",
             "build", "python3", "python", "sha256sum", "stat", "git",
             "find", "dd", "ln"]
FAILURES = []


def check(label, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'} {label} {detail}".rstrip())
    if not ok:
        FAILURES.append(label)


def write_exe(path, body):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(body)
    path.chmod(0o755)


def make_stubdir(case_dir, avail):
    """df stub printing avail as field 4; dirname/awk logging passthroughs;
    dangerous tools logging exit-9 shims. Returns (bin_dir, log_path)."""
    bin_dir = case_dir / "bin"
    log = case_dir / "cmd.log"
    log.parent.mkdir(parents=True, exist_ok=True)
    log.write_text("")
    write_exe(bin_dir / "df",
              "#!/bin/sh\n"
              f"echo \"df $*\" >> '{log}'\n"
              "printf '%s\\n' 'Filesystem 1B-blocks Used Available Use% Mounted on'\n"
              f"printf '%s\\n' '/dev/stub0 100000000000 1 {avail} 1% /'\n")
    for name in ("dirname", "awk"):
        real = shutil.which(name) or f"/usr/bin/{name}"
        write_exe(bin_dir / name,
                  "#!/bin/sh\n"
                  f"echo \"{name} $*\" >> '{log}'\n"
                  f"exec {real} \"$@\"\n")
    for name in FORBIDDEN:
        write_exe(bin_dir / name,
                  "#!/bin/sh\n"
                  f"echo \"{name} $*\" >> '{log}'\n"
                  "exit 9\n")
    return bin_dir, log


def base_env(bin_dir):
    env = dict(os.environ)
    env["PATH"] = str(bin_dir) + os.pathsep + "/usr/bin:/bin"
    for k in ("MERGED8_DSDT", "MERGED7_DSDT", "MERGED6_DSDT",
              "FD11_ALLOW_NO_HEAP2", "FD11_ALLOW_ANY_MU_EDK2_DIR",
              "FD11_SCRATCH", "FD_JOBS", "FD_BUILD_TYPE"):
        env.pop(k, None)
    return env


def dummy_env(env, case_dir):
    feed = case_dir / "mu_basecore-8f10084c"
    genfw = feed / "BaseTools/Source/C/bin/GenFw"
    genfw.parent.mkdir(parents=True, exist_ok=True)
    genfw.write_text("stub\n"); genfw.chmod(0o755)
    clang = case_dir / "clangbin/clang"
    clang.parent.mkdir(parents=True, exist_ok=True)
    clang.write_text("stub\n"); clang.chmod(0o755)
    src = case_dir / "src"
    dsc = src / "Platforms/Samsung/a71Pkg/a71.dsc"
    dsc.parent.mkdir(parents=True, exist_ok=True)
    dsc.write_text("stub\n")
    vendor = case_dir / "vendor"
    for rel in ("a71/QcomPkg/Drivers/XhciDxe/XhciDxe.inf",
                "a71/QcomPkg/Drivers/XhciDxe/XhciDxe.efi",
                "a71/QcomPkg/Drivers/XhciPciEmulationDxe/XhciPciEmulationDxe.inf",
                "a71/QcomPkg/Drivers/XhciPciEmulationDxe/XhciPciEmulationDxe.efi",
                "a71/QcomPkg/Drivers/XhciPciEmulationDxe/XhciPciEmulationDxe.depex"):
        p = vendor / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text("stub\n")
    stock = case_dir / "stockxbl.img"
    stock.write_text("stub\n")
    env["MU_EDK2_DIR"] = str(feed)
    env["A71_CLANG_BIN"] = str(case_dir / "clangbin")
    env["MU_SILICIUM_SRC"] = str(src)
    env["FD11_VENDOR_DWC3"] = str(vendor)
    env["A71_STOCK_XBL"] = str(stock)
    return env


def run_script(bin_dir, log, extra_env=None, args=()):
    env = base_env(bin_dir)
    if extra_env is not None:
        env = extra_env
    try:
        r = subprocess.run(["bash", str(SCRIPT), *args], env=env, cwd=ROOT,
                           capture_output=True, text=True, timeout=15)
        out, rc = r.stdout + r.stderr, r.returncode
    except subprocess.TimeoutExpired as e:
        out, rc = (e.stdout or b"").decode() if isinstance(e.stdout, bytes) else "", -99
    log_text = log.read_text() if log.exists() else ""
    first_words = [ln.split()[0] for ln in log_text.splitlines() if ln.split()]
    return rc, out, log_text, first_words


def audit_failures(path):
    if not path.exists():
        return ["audit missing"]
    txt = path.read_text()
    fails = []
    for tok in (EXPECTED_SHA, "DISK-GATE-STOP", "7441920000", "FD_JOBS",
                "--check", "DEFECT-1"):
        if tok not in txt:
            fails.append(f"token missing: {tok}")
    return fails


def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            SCRATCH.mkdir(parents=True, exist_ok=True)
            if not AUDIT.exists():
                print("FAIL seed audit missing"); return 1
            flipped = AUDIT.read_text().replace(EXPECTED_SHA, "0" * 64)
            seed_path = SCRATCH / "seed-audit.md"
            seed_path.write_text(flipped)
            fails = audit_failures(seed_path)
            print(f"seed flipped-audit failures={fails}")
            if fails:
                print("SEED_FAIL_AS_REQUIRED rc1"); return 1
            print("FAIL seed flipped audit unexpectedly accepted"); return 1

        # static
        r = subprocess.run(["bash", "-n", str(SCRIPT)],
                           capture_output=True, text=True, timeout=10)
        check("bash-n-rc0", r.returncode == 0, f"rc={r.returncode}")
        txt = SCRIPT.read_text()
        sha = __import__("hashlib").sha256(SCRIPT.read_bytes()).hexdigest()
        check("sha-pin", sha == EXPECTED_SHA, sha[:12])
        check("disk-gate-tokens", "DISK_MIN=7441920000" in txt
              and "DISK-GATE-STOP" in txt and "DISK-GATE-PASS" in txt
              and "^[0-9]+$" in txt)
        i_gate = txt.find("DISK_MIN=7441920000")
        i_rm = txt.find('rm -rf "$UEFI" "$WORK"')
        i_rsync = txt.find("rsync -a")
        i_build = txt.find("\nbuild -p ")
        check("gate-order", 0 < i_gate < i_rm < i_rsync < i_build,
              f"gate={i_gate} rm={i_rm} rsync={i_rsync} build={i_build}")
        check("fd-jobs", '-n "${FD_JOBS:-2}"' in txt and "-t CLANGPDB -n 4" not in txt)
        check("defect3-feed", "mu_basecore-8f10084c" in txt
              and "FD11_ALLOW_ANY_MU_EDK2_DIR" in txt
              and '[ -x "$MU_EDK2_DIR/BaseTools/Source/C/bin/GenFw" ]' in txt)
        i_check = txt.find("--check)")
        check("defect4-check-mode", 0 < i_check < i_rm and "CHECK PASS" in txt)
        check("defect5-atomic", 'cp "$FD" "$ROOT/out/.SILICIUM_UEFI-windows11.fd.tmp.$$"' in txt
              and 'mv "$ROOT/out/.SILICIUM_UEFI-windows11.fd.tmp.$$"' in txt
              and 'cp "$FD" "$ROOT/out/SILICIUM_UEFI-windows11.fd"' not in txt)
        check("no-uefi-literal", "/home/signalss/a71/uefi" not in txt)
        check("audit-tokens", not audit_failures(AUDIT),
              ";".join(audit_failures(AUDIT)))

        SCRATCH.mkdir(parents=True, exist_ok=True)

        # (a) small free
        bd, log = make_stubdir(SCRATCH / "case-small", "12345")
        rc, out, lt, fw = run_script(bd, log)
        check("a-small-stop-rc3", rc == 3 and "DISK-GATE-STOP" in out
              and "avail_B=12345" in out, f"rc={rc}")
        check("a-small-no-forbidden", not any(w in FORBIDDEN for w in fw),
              f"log_first_words={fw}")

        # (b) garbage df
        bd, log = make_stubdir(SCRATCH / "case-garbage", "GARBAGE")
        rc, out, lt, fw = run_script(bd, log)
        check("b-garbage-stop-rc3", rc == 3 and "DISK-GATE-STOP" in out
              and "not numeric" in out and "GARBAGE" in out, f"rc={rc}")
        check("b-garbage-no-forbidden", not any(w in FORBIDDEN for w in fw),
              f"log_first_words={fw}")

        # (c) big free -> gate pass, dies at rm shim exit 9
        bd, log = make_stubdir(SCRATCH / "case-big", "99999999999")
        env = dummy_env(base_env(bd), SCRATCH / "case-big")
        rc, out, lt, fw = run_script(bd, log, extra_env=env)
        forb = [w for w in fw if w in FORBIDDEN]
        check("c-big-gate-pass", "DISK-GATE-PASS" in out and "DISK-GATE-STOP" not in out)
        check("c-big-dies-at-rm-shim", rc == 9 and forb == ["rm"],
              f"rc={rc} forbidden={forb} first_words={fw}")

        # (d) --check big free + dummy env -> rc0, no forbidden tool
        bd, log = make_stubdir(SCRATCH / "case-check", "99999999999")
        env = dummy_env(base_env(bd), SCRATCH / "case-check")
        rc, out, lt, fw = run_script(bd, log, extra_env=env, args=("--check",))
        check("d-check-rc0", rc == 0 and "CHECK PASS" in out and "CHECK ONLY" in out
              and "-n 2" in out and "BLOCKED" not in out, f"rc={rc}")
        check("d-check-no-forbidden", not any(w in FORBIDDEN for w in fw),
              f"log_first_words={fw}")

        print("RESULT " + ("FAIL " + ",".join(FAILURES) if FAILURES else "PASS"))
        return 1 if FAILURES else 0
    finally:
        if SCRATCH.exists():
            shutil.rmtree(SCRATCH, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main())
