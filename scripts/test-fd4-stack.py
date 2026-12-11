#!/usr/bin/env python3
"""FD4 stack dry-run (no full EDK2 build), stdlib only.

Mode at runtime:
  READY            merged2 DSL present at the resolved path
  PENDING-MERGED2  merged2 DSL absent at the resolved path

Part (a) merged2 / clean-fail:
  Always: run scripts/fd-build-windows4.sh with MERGED2_DSDT pointing at a
  missing file under tmp/phase-fd4prep/; assert exit != 0 and output names
  MERGED2_DSDT, the missing path, and the merge2 lane hint. The script
  checks MERGED2_DSDT before rsync/build, so this probe never starts a
  build. If merged2 is absent at the default path, also run the script
  with MERGED2_DSDT unset (same assertions). If merged2 is present:
  iasl-compile it here (assert 0 errors / 0 warnings, record remarks and
  the resulting DSDT.aml size+sha256) and run scripts/check-acpi.py as a
  subprocess, recording its SUMMARY counts (checker version is whatever
  sha256 is snapshotted at runtime; a validator FAIL exit with a parsed
  SUMMARY is recorded, not a harness failure -- see MERGE2-REPORT.md for
  the known ThermalZone checker gap).

Part (b) minimal stack apply:
  Derive touched files from the +++ headers of the stack patches, copy
  ONLY those files from the pristine Mu source tree into a mirror under
  tmp/phase-fd4prep/, then apply in script order: windows-acpi,
  moorea-fixed-acpi, memmap-msa, memmap-fwregions (each assert rc=0),
  optional memmap-stackfix if present, then memmap-modem (non-fatal:
  warn only, .rej/.orig swept like the build script). Assert the 7
  moorea-fixed AML inputs exist (FD3 sizes) and the patched
  AcpiTables.inf / a71.dsc / a71.fdf reference the expected tables.

Part (c) FD3 regression:
  sha256 of scripts/fd-build-windows3.sh before and after (assert equal);
  assert fd-build-windows4.sh differs from v3 and contains MERGED2_DSDT
  plus the default acpi/merged2/a71-merged2.dsl path; bash -n both.

Mu source resolution (values never printed, as test-fd3.py):
  --mu-src arg, else env MU_SILICIUM_SRC, else config/a71.env
  MU_SILICIUM_SRC, else default /home/signalss/a71/uefi.

Scratch only under tmp/phase-fd4prep/ (refuses other --workdir).
Mirror removed at end unless --keep-workdir.

Exit: 0 PASS, 1 FAIL (assert), 2 BLOCKED (missing tool/input, no assert
failure). RESULT line always prints mode=READY|PENDING-MERGED2.
"""
import argparse
import hashlib
import os
import re
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH_BASE = ROOT / "tmp/phase-fd4prep"
DEFAULT_MERGED2 = ROOT / "acpi/merged2/a71-merged2.dsl"
V3_SCRIPT = ROOT / "scripts/fd-build-windows3.sh"
V4_SCRIPT = ROOT / "scripts/fd-build-windows4.sh"
CHECKER = ROOT / "scripts/check-acpi.py"
MERGE2_REPORT = ROOT / "MERGE2-REPORT.md"
MOOREA_FIXED_DIR = ROOT / "acpi/moorea-fixed"
DEFAULT_MU_SRC = Path("/home/signalss/a71/uefi")

PATCH_WIN = ROOT / "patches/a71pkg-windows-acpi.patch"
PATCH_MOOREA = ROOT / "patches/a71pkg-moorea-fixed-acpi.patch"
PATCH_MSA = ROOT / "patches/a71pkg-memmap-msa.patch"
PATCH_FW = ROOT / "patches/a71pkg-memmap-fwregions.patch"
PATCH_MODEM = ROOT / "patches/a71pkg-memmap-modem.patch"
PATCH_STACKFIX = ROOT / "patches/a71pkg-memmap-stackfix.patch"

# FD3-REPORT.md table sizes (regression anchors for moorea-fixed inputs).
FD3_MOOREA_SIZES = {"APIC": 724, "DBG2": 348, "FACP": 276, "FACS": 64,
                    "GTDT": 156, "IORT": 1921, "PPTT": 414}
MEMMAP_REL = "Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c"
ACPI_INF_REL = "Silicium-ACPI/Platforms/Samsung/a71/AcpiTables.inf"
DSC_REL = "Platforms/Samsung/a71Pkg/a71.dsc"
FDF_REL = "Platforms/Samsung/a71Pkg/a71.fdf"

fails = []
blocked = False


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def sha256_file(p):
    return sha256(Path(p).read_bytes()) if Path(p).is_file() else None


def check(label, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {label}" + (f"  {detail}" if detail else ""))
    if not ok:
        fails.append(label)
    return ok


def block(label, detail=""):
    global blocked
    blocked = True
    print(f"BLOCKED  {label}" + (f"  {detail}" if detail else ""))


def env_from_config(key):
    if os.environ.get(key):
        return os.environ[key]
    cfg = ROOT / "config/a71.env"
    if cfg.is_file():
        for line in cfg.read_text().splitlines():
            s = line.strip()
            if s.startswith(key + "="):
                return s.split("=", 1)[1].strip()
    return ""


def resolve_mu_src(arg):
    """Return (path, source-label). Source value is never printed."""
    if arg:
        return Path(arg), "--mu-src"
    if os.environ.get("MU_SILICIUM_SRC"):
        return Path(os.environ["MU_SILICIUM_SRC"]), "env MU_SILICIUM_SRC"
    cfg = env_from_config("MU_SILICIUM_SRC")
    if cfg:
        return Path(cfg), "config/a71.env MU_SILICIUM_SRC"
    return DEFAULT_MU_SRC, "default /home/signalss/a71/uefi"


def resolve_merged2(arg):
    """Return (path, source-label), mirroring fd-build-windows4.sh."""
    if arg:
        return Path(arg), "--merged2-dsl"
    if os.environ.get("MERGED2_DSDT"):
        return Path(os.environ["MERGED2_DSDT"]), "env MERGED2_DSDT"
    return DEFAULT_MERGED2, "default acpi/merged2/a71-merged2.dsl"


def under_scratch(p):
    try:
        Path(p).resolve().relative_to(SCRATCH_BASE.resolve())
        return True
    except ValueError:
        return False


# ---------------- Part (a): clean-fail probe + merged2 compile/validate

def run_cleanfail_probe(label, env_extra, missing_path):
    env = dict(os.environ)
    env.pop("MERGED2_DSDT", None)
    env.update(env_extra)
    env["FD4_SCRATCH"] = str(SCRATCH_BASE / "build-probe")
    try:
        r = subprocess.run(["bash", str(V4_SCRIPT)], cwd=str(ROOT), env=env,
                           capture_output=True, text=True, timeout=30)
        out = r.stdout + r.stderr
        rc = r.returncode
    except subprocess.TimeoutExpired as e:
        out = (e.stdout or b"").decode(errors="ignore") if isinstance(e.stdout, bytes) else (e.stdout or "")
        check(f"{label}: script exits promptly (30s)", False, "timeout")
        return
    tail = " | ".join(out.strip().splitlines()[-3:])
    print(f"PROBE {label} exit={rc} out_tail={tail!r}")
    check(f"{label}: exit != 0", rc != 0, f"exit={rc}")
    check(f"{label}: message names MERGED2_DSDT", "MERGED2_DSDT" in out)
    check(f"{label}: message names missing path", str(missing_path) in out,
          f"want substring {missing_path}")
    check(f"{label}: message hints merge2 lane", "merge2" in out)


def merged2_markers(text):
    pats = {
        "Device(PILC)": r"Device\s*\(\s*PILC\s*\)",
        "PILC _SUB alias": r"Alias\s*\(\s*\\_SB\.PSUB\s*,\s*_SUB\s*\)",
        "Method(THTZ": r"Method\s*\(\s*THTZ\s*,",
        "Name(S2ZN": r"Name\s*\(\s*S2ZN\s*,",
        "ThermalZone(TZ": r"ThermalZone\s*\(\s*TZ\d+\s*\)",
        "Device(BTNS)": r"Device\s*\(\s*BTNS\s*\)",
        "PullUp": r"PullUp",
        "GpioInt": r"GpioInt\s*\(",
        "SEC07150": r"SEC07150",
    }
    for name, pat in pats.items():
        print(f"MARKER {name} count={len(re.findall(pat, text))}")


def check_merged2(args, merged2):
    present = merged2.is_file()
    print(f"merged2: path={merged2} present={'yes' if present else 'no'} source={args._merged2_label}")
    if present:
        data = merged2.read_bytes()
        text = data.decode(errors="ignore")
        print(f"merged2: size={len(data)} lines={len(text.splitlines())} sha256={sha256(data)}")
        merged2_markers(text)
    else:
        print("merged2: absent at harness runtime (PENDING-MERGED2 mode)")

    # Always: explicit missing-path probe (never starts a build).
    missing = SCRATCH_BASE / "probe-missing-merged2.dsl"
    if missing.exists():
        missing.unlink()
    run_cleanfail_probe("clean-fail(explicit-missing)",
                        {"MERGED2_DSDT": str(missing)}, missing)

    if not present:
        # True default-env probe only when the default path itself is absent.
        if merged2.resolve() == DEFAULT_MERGED2.resolve():
            run_cleanfail_probe("clean-fail(default-env)", {}, DEFAULT_MERGED2)
        else:
            print("PROBE clean-fail(default-env): skipped (resolved merged2 path != "
                  "default; unset env would test the real default path, explicit probe covers it)")
        print("iasl/validator on merged2: skipped (absent)")
        return present

    # Present: iasl compile (0 errors / 0 warnings gate).
    work = Path(args.workdir)
    if not shutil.which("iasl"):
        block("iasl not on PATH; cannot compile merged2")
        return present
    prefix = work / "DSDT"
    try:
        r = subprocess.run(["iasl", "-p", str(prefix), str(merged2)],
                           capture_output=True, text=True, timeout=300)
    except subprocess.TimeoutExpired:
        check("iasl merged2 compiles", False, "timeout 300s")
        return present
    out = r.stdout + r.stderr
    m = re.search(r"Compilation successful\.?\s*(\d+) Errors?, (\d+) Warnings?, (\d+) Remarks?", out)
    if m:
        errs, warns, remarks = (int(x) for x in m.groups())
        print(f"IASL merged2: errors={errs} warnings={warns} remarks={remarks} exit={r.returncode}")
    else:
        errs = len(re.findall(r"^Error", out, re.M))
        warns = len(re.findall(r"^Warning", out, re.M))
        remarks = len(re.findall(r"^Remark", out, re.M))
        print(f"IASL merged2 (line-count parse): errors={errs} warnings={warns} remarks={remarks} exit={r.returncode}")
        for line in out.strip().splitlines()[-5:]:
            print(f"iasl-tail: {line}")
    aml = work / "DSDT.aml"
    check("iasl merged2: 0 errors", errs == 0 and r.returncode == 0, f"errors={errs} exit={r.returncode}")
    check("iasl merged2: 0 warnings", warns == 0, f"warnings={warns} remarks={remarks}")
    if aml.is_file():
        data = aml.read_bytes()
        print(f"IASL merged2: DSDT.aml size={len(data)} sha256={sha256(data)} "
              f"(FD3 DSDT was 11250 B sha256 10b8f8f5c6ffa6466dcc3da9c814fb17e7796a54969b201006d3bdd87b49648b)")
    else:
        check("iasl merged2: DSDT.aml produced", False, f"missing {aml}")

    # Validator summary (recorded; parsed SUMMARY required, exit recorded).
    if args.skip_validator:
        print("VALIDATOR: skipped (--skip-validator)")
        return present
    checker = Path(args.checker)
    if not checker.is_file():
        block(f"validator missing: {checker}")
        return present
    checker_sha_before = sha256_file(checker)
    print(f"VALIDATOR checker={checker} sha256={checker_sha_before} (snapshot at validator time)")
    try:
        r = subprocess.run([sys.executable, str(checker), str(merged2)],
                           capture_output=True, text=True, timeout=300, cwd=str(ROOT))
        vout = r.stdout + r.stderr
        vrc = r.returncode
    except subprocess.TimeoutExpired:
        check("validator merged2: completes with SUMMARY", False, "timeout 300s")
        return present
    sm = re.search(r"SUMMARY pass=(\d+) fail=(\d+) warn=(\d+)", vout)
    rm = re.search(r"^RESULT (PASS|FAIL)$", vout, re.M)
    if sm:
        print(f"VALIDATOR merged2: exit={vrc} pass={sm.group(1)} fail={sm.group(2)} "
              f"warn={sm.group(3)} result={rm.group(1) if rm else '?'}")
        print("VALIDATOR note: counts recorded only; exit!=0 with parsed SUMMARY is "
              "not a harness failure (checker version / ThermalZone gap, see MERGE2-REPORT.md)")
    else:
        check("validator merged2: SUMMARY parsed", False, f"exit={vrc}; tail: {' | '.join(vout.strip().splitlines()[-3:])}")
    checker_sha_after = sha256_file(checker)
    print(f"VALIDATOR checker sha256 after={checker_sha_after} "
          f"{'unchanged' if checker_sha_after == checker_sha_before else 'CHANGED during run'}")
    return present


# ---------------- Part (b): minimal stack apply

def touched_files(patch_files):
    out = []
    for pf in patch_files:
        if not pf.is_file():
            continue
        for line in pf.read_text(errors="ignore").splitlines():
            if line.startswith("+++ "):
                rel = line[4:].strip().split("\t")[0]
                if rel.startswith("b/"):
                    rel = rel[2:]
                if rel and rel != "/dev/null" and rel not in out:
                    out.append(rel)
    return out


def apply_one(label, pf, mirror, fatal):
    print(f"PATCH-STEP {label} file={pf.name} fatal={'yes' if fatal else 'no'}")
    if not pf.is_file():
        if fatal:
            check(f"patch {label} exists", False, f"missing {pf}")
        else:
            print(f"PATCH {label} absent/non-fatal: skipped")
        return None
    try:
        r = subprocess.run(["patch", "--batch", "-p1", "-d", str(mirror), "-i", str(pf)],
                           capture_output=True, text=True, timeout=60)
    except subprocess.TimeoutExpired:
        check(f"patch {label} applies rc=0", False, "timeout 60s")
        return False
    detail = (r.stdout.strip().replace("\n", "; ")[:200])
    print(f"PATCH {label} exit={r.returncode} out={detail!r} err={r.stderr.strip()[:200]!r}")
    if fatal:
        check(f"patch {label} applies rc=0", r.returncode == 0, f"exit={r.returncode}")
    elif r.returncode != 0:
        print(f"WARN patch {label} failed rc={r.returncode} (non-fatal modem comment patch; continuing)")
        memdir = mirror / "Platforms/Samsung/a71Pkg/Library/MemoryMapLib"
        for junk in memdir.rglob("*") if memdir.is_dir() else []:
            if junk.name.endswith((".rej", ".orig")):
                junk.unlink()
                print(f"WARN swept {junk.relative_to(mirror)}")
    return r.returncode == 0


def check_stack(args, mu_src, mu_label):
    print("--- minimal stack apply part (b) ---")
    fatal = [("windows-acpi", PATCH_WIN), ("moorea-fixed-acpi", PATCH_MOOREA),
             ("memmap-msa", PATCH_MSA), ("memmap-fwregions", PATCH_FW)]
    stack = list(fatal)
    if PATCH_STACKFIX.is_file():
        stack.append(("memmap-stackfix", PATCH_STACKFIX))
        print(f"PATCH memmap-stackfix present: {PATCH_STACKFIX.name} (fatal, after fwregions)")
    else:
        print("PATCH memmap-stackfix absent: skipping (as build script)")

    all_patches = [pf for _, pf in stack] + [PATCH_MODEM]
    for _, pf in fatal + [("memmap-modem", PATCH_MODEM)]:
        if not pf.is_file():
            check(f"stack patch present {pf.name}", False, f"missing {pf}")

    mirror = Path(args.workdir) / "mirror"
    mirror.mkdir(parents=True, exist_ok=True)
    touched = touched_files(all_patches)
    print(f"TOUCHED files ({len(touched)}): {touched}")
    for rel in touched:
        src = mu_src / rel
        dest = mirror / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        if src.is_file():
            shutil.copy2(src, dest)
            print(f"COPY {rel} sha256={sha256_file(dest)[:16]}... (from Mu src, label={mu_label})")
        else:
            # Creation-by-patch case (e.g. AcpiTables.inf from windows-acpi);
            # a modification patch against a missing file fails below.
            print(f"ABSENT-IN-SRC {rel} (parent dir prepared; patch must create it)")

    for label, pf in stack:
        apply_one(label, pf, mirror, fatal=True)
    apply_one("memmap-modem", PATCH_MODEM, mirror, fatal=False)

    leftovers = [str(p.relative_to(mirror)) for p in mirror.rglob("*")
                 if p.is_file() and p.name.endswith((".rej", ".orig"))]
    check("no .rej/.orig leftovers in mirror", not leftovers, f"{leftovers}" if leftovers else "")

    # Moorea-fixed AML inputs (FD3 regression anchors).
    for sig, want_size in sorted(FD3_MOOREA_SIZES.items()):
        p = MOOREA_FIXED_DIR / f"{sig}.aml"
        if p.is_file():
            data = p.read_bytes()
            check(f"moorea-fixed {sig}.aml present size==FD3", len(data) == want_size,
                  f"size={len(data)} sha256={sha256(data)}")
        else:
            check(f"moorea-fixed {sig}.aml present", False, f"missing {p}")

    inf = mirror / ACPI_INF_REL
    if inf.is_file():
        text = inf.read_text(errors="ignore")
        check("AcpiTables.inf: CSRT dropped by moorea-fixed patch", "Moorea/CSRT.aml" not in text)
        check("AcpiTables.inf: MCFG dropped by moorea-fixed patch", "Moorea/MCFG.aml" not in text)
        check("AcpiTables.inf: DSDT.aml referenced", "ASL|DSDT.aml" in text)
        for sig in sorted(FD3_MOOREA_SIZES):
            check(f"AcpiTables.inf: Moorea/{sig}.aml referenced", f"Moorea/{sig}.aml" in text)
    else:
        check("AcpiTables.inf produced in mirror", False, f"missing {inf}")

    dsc = mirror / DSC_REL
    if dsc.is_file():
        check("a71.dsc: a71/AcpiTables.inf component enabled",
              "a71/AcpiTables.inf" in dsc.read_text(errors="ignore"))
    fdf = mirror / FDF_REL
    if fdf.is_file():
        check("a71.fdf: ACPITABLE RuleOverride for a71/AcpiTables.inf",
              "RuleOverride = ACPITABLE a71/AcpiTables.inf" in fdf.read_text(errors="ignore"))


# ---------------- Part (c): FD3 regression

def check_regression(v3_sha_before):
    print("--- FD3 regression part (c) ---")
    v3_sha_after = sha256_file(V3_SCRIPT)
    print(f"v3 script sha256 before={v3_sha_before}")
    print(f"v3 script sha256 after ={v3_sha_after}")
    check("v3 script unchanged", v3_sha_before is not None and v3_sha_before == v3_sha_after)
    v4 = V4_SCRIPT.read_bytes() if V4_SCRIPT.is_file() else b""
    v3 = V3_SCRIPT.read_bytes() if V3_SCRIPT.is_file() else b""
    print(f"v4 script sha256={sha256(v4) if v4 else None} size={len(v4)}")
    check("fd-build-windows4.sh differs from v3 script", bool(v4) and v4 != v3)
    check("fd-build-windows4.sh contains MERGED2_DSDT", b"MERGED2_DSDT" in v4)
    check("fd-build-windows4.sh contains default merged2 path",
          b"acpi/merged2/a71-merged2.dsl" in v4)
    check("fd-build-windows4.sh output is windows4.fd",
          b"SILICIUM_UEFI-windows4.fd" in v4)
    for p in (V3_SCRIPT, V4_SCRIPT):
        r = subprocess.run(["bash", "-n", str(p)], capture_output=True, text=True, timeout=30)
        check(f"bash -n {p.name}", r.returncode == 0, r.stderr.strip()[:200])


V3_BEFORE = [None]


def main():
    V3_BEFORE[0] = sha256_file(V3_SCRIPT)
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--merged2-dsl", default="",
                    help="merged2 DSL (default: env MERGED2_DSDT, else acpi/merged2/a71-merged2.dsl)")
    ap.add_argument("--mu-src", default="",
                    help="Mu source tree (default: env MU_SILICIUM_SRC, else config, else /home/signalss/a71/uefi)")
    ap.add_argument("--checker", default=str(CHECKER), help="validator script")
    ap.add_argument("--workdir", default=str(SCRATCH_BASE / "stack-harness"),
                    help="scratch mirror dir (must be under tmp/phase-fd4prep/)")
    ap.add_argument("--skip-validator", action="store_true")
    ap.add_argument("--keep-workdir", action="store_true", help="keep mirror (default: remove at end)")
    args = ap.parse_args()

    work = Path(args.workdir)
    if not work.is_absolute():
        work = ROOT / work
    args.workdir = str(work)
    print(f"FD4 stack dry-run start {datetime.now(timezone.utc).isoformat()}")
    print(f"v3 script sha256 (start)={sha256_file(V3_SCRIPT)}")
    if MERGE2_REPORT.is_file():
        print(f"MERGE2-REPORT.md present sha256={sha256_file(MERGE2_REPORT)}")
    else:
        print("MERGE2-REPORT.md absent at harness runtime")
    if not under_scratch(work):
        print(f"RESULT: BLOCKED mode=? (workdir outside tmp/phase-fd4prep/: {work})")
        return 2
    if work.exists():
        shutil.rmtree(work)
    work.mkdir(parents=True, exist_ok=True)

    merged2, merged2_label = resolve_merged2(args.merged2_dsl)
    args._merged2_label = merged2_label
    mode = "READY" if merged2.is_file() else "PENDING-MERGED2"
    print(f"mode={mode} (merged2 source: {merged2_label})")

    mu_src, mu_label = resolve_mu_src(args.mu_src)
    print(f"mu-src source: {mu_label} (a71.dsc locatable: "
          f"{'yes' if (mu_src / DSC_REL).is_file() else 'no'})")

    present = False
    try:
        print("--- merged2 / clean-fail part (a) ---")
        present = check_merged2(args, merged2)
        # Mode is fixed at start, per snapshot-at-runtime semantics.
        mode = "READY" if present else "PENDING-MERGED2"
        check_stack(args, mu_src, mu_label)
    finally:
        check_regression(V3_BEFORE[0])
        if not args.keep_workdir and work.exists():
            shutil.rmtree(work)
            print(f"cleaned scratch {work}")
        elif args.keep_workdir:
            print(f"kept scratch {work} (--keep-workdir)")

    if fails:
        print(f"RESULT: FAIL mode={mode} ({len(fails)} failed: {', '.join(fails)})")
        return 1
    if blocked:
        print(f"RESULT: BLOCKED mode={mode} (no assert failures, but a tool/input was missing)")
        return 2
    print(f"RESULT: PASS mode={mode}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
