#!/usr/bin/env python3
"""FD6 stack dry-run (no full EDK2 build), stdlib only.

Mode at runtime (merged3 snapshot at harness start):
  READY            merged3 DSL present at the resolved path
  PENDING-MERGED3  merged3 DSL absent at the resolved path

Part (a) merged3 / clean-fail:
  Always: run scripts/fd-build-windows6.sh with MERGED3_DSDT pointing at a
  missing file under tmp/phase-fd6prep/ (30s timeout guard); assert exit
  != 0 and output names MERGED3_DSDT, the missing path, the merge3 lane
  hint, and the fd-build-windows5.sh FD5 fallback hint. The script checks
  MERGED3_DSDT before rsync/build, so this probe never starts a build.
  If merged3 is absent at the default path, also run with MERGED3_DSDT
  unset (same assertions). If merged3 is present: snapshot it into the
  scratch workdir first (the merge3 lane may still be landing edits;
  compile/check run on the snapshot bytes, whose sha256 is printed),
  iasl-compile the snapshot (assert 0 errors, record warnings/remarks
  and DSDT.aml size+sha256) and run scripts/check-acpi.py (checker v7)
  on the snapshot as a subprocess, recording
  its sha256 and SUMMARY counts (parsed SUMMARY required; a validator
  FAIL exit is recorded, not a harness failure).

Part (b) minimal stack apply (same stack as fd-build-windows5.sh):
  Derive touched files from the +++ headers of the stack patches, copy
  ONLY those files from the pristine Mu source tree into a mirror under
  tmp/phase-fd6prep/, then apply in script order: windows-acpi,
  moorea-fixed-acpi, memmap-msa, memmap-fwregions, memmap-reserved,
  memmap-reserved2 (each assert rc=0), then memmap-modem (non-fatal:
  warn only, .rej/.orig swept like the build script). Assert the 7
  moorea-fixed AML inputs exist (FD3/FD5 sizes) and the patched
  AcpiTables.inf / a71.dsc / a71.fdf reference the expected tables.

Part (c) FD5 regression:
  sha256 of scripts/fd-build-windows5.sh before and after (assert equal);
  assert fd-build-windows6.sh differs from v5 and contains MERGED3_DSDT,
  the default acpi/merged3/a71-merged3.dsl path, and the
  a71pkg-memmap-reserved2.patch name; bash -n both.

Mu source resolution (values never printed, as test-fd5.py):
  --mu-src arg, else env MU_SILICIUM_SRC, else config/a71.env
  MU_SILICIUM_SRC, else default /home/signalss/a71/uefi.

Scratch only under tmp/phase-fd6prep/ (refuses other --workdir).
Mirror removed at end unless --keep-workdir.

Exit: 0 PASS, 1 FAIL (assert), 2 BLOCKED (missing tool/input, no assert
failure). MODE=READY|PENDING-MERGED3 printed at start and in RESULT.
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
SCRATCH_BASE = ROOT / "tmp/phase-fd6prep"
DEFAULT_MERGED3 = ROOT / "acpi/merged3/a71-merged3.dsl"
V5_SCRIPT = ROOT / "scripts/fd-build-windows5.sh"
V6_SCRIPT = ROOT / "scripts/fd-build-windows6.sh"
CHECKER = ROOT / "scripts/check-acpi.py"
MOOREA_FIXED_DIR = ROOT / "acpi/moorea-fixed"
DEFAULT_MU_SRC = Path("/home/signalss/a71/uefi")

PATCH_WIN = ROOT / "patches/a71pkg-windows-acpi.patch"
PATCH_MOOREA = ROOT / "patches/a71pkg-moorea-fixed-acpi.patch"
PATCH_MSA = ROOT / "patches/a71pkg-memmap-msa.patch"
PATCH_FW = ROOT / "patches/a71pkg-memmap-fwregions.patch"
PATCH_RES = ROOT / "patches/a71pkg-memmap-reserved.patch"
PATCH_RES2 = ROOT / "patches/a71pkg-memmap-reserved2.patch"
PATCH_MODEM = ROOT / "patches/a71pkg-memmap-modem.patch"

# FD3/FD5 moorea-fixed table sizes (regression anchors).
FD3_MOOREA_SIZES = {"APIC": 724, "DBG2": 348, "FACP": 276, "FACS": 64,
                    "GTDT": 156, "IORT": 1921, "PPTT": 414}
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


def resolve_merged3(arg):
    """Return (path, source-label), mirroring fd-build-windows6.sh."""
    if arg:
        return Path(arg), "--merged3-dsl"
    if os.environ.get("MERGED3_DSDT"):
        return Path(os.environ["MERGED3_DSDT"]), "env MERGED3_DSDT"
    return DEFAULT_MERGED3, "default acpi/merged3/a71-merged3.dsl"


def under_scratch(p):
    try:
        Path(p).resolve().relative_to(SCRATCH_BASE.resolve())
        return True
    except ValueError:
        return False


# ---------------- Part (a): clean-fail probe + merged3 compile/validate

def run_cleanfail_probe(label, env_extra, missing_path):
    env = dict(os.environ)
    env.pop("MERGED3_DSDT", None)
    env.update(env_extra)
    env["FD6_SCRATCH"] = str(SCRATCH_BASE / "build-probe")
    try:
        r = subprocess.run(["bash", str(V6_SCRIPT)], cwd=str(ROOT), env=env,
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
    check(f"{label}: message names MERGED3_DSDT", "MERGED3_DSDT" in out)
    check(f"{label}: message names missing path", str(missing_path) in out,
          f"want substring {missing_path}")
    check(f"{label}: message hints merge3 lane", "merge3" in out)
    check(f"{label}: message hints FD5 fallback (fd-build-windows5.sh)",
          "fd-build-windows5" in out)


def check_merged3(args, merged3):
    present = merged3.is_file()
    print(f"merged3: path={merged3} present={'yes' if present else 'no'} source={args._merged3_label}")
    snapshot = None
    if present:
        data = merged3.read_bytes()
        text = data.decode(errors="ignore")
        print(f"merged3: size={len(data)} lines={len(text.splitlines())} sha256={sha256(data)}")
        # Snapshot bytes verbatim into scratch; compile/check the snapshot
        # so a concurrent merge3-lane edit cannot race iasl/checker.
        snapshot = Path(args.workdir) / "merged3-snapshot.dsl"
        snapshot.write_bytes(data)
        print(f"merged3 snapshot: {snapshot} sha256={sha256_file(snapshot)} "
              f"{'matches live read' if sha256_file(snapshot) == sha256(data) else 'MISMATCH vs live read'}")
    else:
        print("merged3: absent at harness runtime (PENDING-MERGED3 mode)")

    # Always: explicit missing-path probe (never starts a build).
    missing = SCRATCH_BASE / "probe-missing-merged3.dsl"
    if missing.exists():
        missing.unlink()
    run_cleanfail_probe("clean-fail(explicit-missing)",
                        {"MERGED3_DSDT": str(missing)}, missing)

    if not present:
        # True default-env probe only when the default path itself is absent.
        if merged3.resolve() == DEFAULT_MERGED3.resolve():
            run_cleanfail_probe("clean-fail(default-env)", {}, DEFAULT_MERGED3)
        else:
            print("PROBE clean-fail(default-env): skipped (resolved merged3 path != "
                  "default; unset env would test the real default path, explicit probe covers it)")
        print("iasl/validator on merged3: skipped (absent)")
        return present

    # Present: iasl compile (0 errors gate; warnings/remarks recorded).
    work = Path(args.workdir)
    if not shutil.which("iasl"):
        block("iasl not on PATH; cannot compile merged3")
        return present
    prefix = work / "DSDT"
    src_for_compile = snapshot if snapshot is not None else merged3
    try:
        r = subprocess.run(["iasl", "-p", str(prefix), str(src_for_compile)],
                           capture_output=True, text=True, timeout=300)
    except subprocess.TimeoutExpired:
        check("iasl merged3 compiles", False, "timeout 300s")
        return present
    out = r.stdout + r.stderr
    m = re.search(r"Compilation successful\.?\s*(\d+) Errors?, (\d+) Warnings?, (\d+) Remarks?", out)
    if m:
        errs, warns, remarks = (int(x) for x in m.groups())
        print(f"IASL merged3: errors={errs} warnings={warns} remarks={remarks} exit={r.returncode}")
    else:
        errs = len(re.findall(r"^Error", out, re.M))
        warns = len(re.findall(r"^Warning", out, re.M))
        remarks = len(re.findall(r"^Remark", out, re.M))
        print(f"IASL merged3 (line-count parse): errors={errs} warnings={warns} remarks={remarks} exit={r.returncode}")
        for line in out.strip().splitlines()[-5:]:
            print(f"iasl-tail: {line}")
    aml = work / "DSDT.aml"
    check("iasl merged3: 0 errors", errs == 0 and r.returncode == 0, f"errors={errs} exit={r.returncode}")
    print(f"IASL merged3: warnings={warns} remarks={remarks} (recorded; FD5 merged2 was 0/0/69)")
    if aml.is_file():
        data = aml.read_bytes()
        print(f"IASL merged3: DSDT.aml size={len(data)} sha256={sha256(data)} "
              f"(FD5 DSDT from merged2 was 12563 B sha256 dcfebbd1222995e19b82e31dce4d2397eb452a3c4ff12c6a50d4c00f65713939)")
    else:
        check("iasl merged3: DSDT.aml produced", False, f"missing {aml}")

    # Checker v7 summary (recorded; parsed SUMMARY required, exit recorded).
    if args.skip_validator:
        print("VALIDATOR: skipped (--skip-validator)")
        return present
    checker = Path(args.checker)
    if not checker.is_file():
        block(f"validator missing: {checker}")
        return present
    checker_sha_before = sha256_file(checker)
    print(f"VALIDATOR checker={checker} sha256={checker_sha_before} (snapshot at validator time; v7 stock-aware per header)")
    try:
        r = subprocess.run([sys.executable, str(checker), str(src_for_compile)],
                           capture_output=True, text=True, timeout=300, cwd=str(ROOT))
        vout = r.stdout + r.stderr
        vrc = r.returncode
    except subprocess.TimeoutExpired:
        check("validator merged3: completes with SUMMARY", False, "timeout 300s")
        return present
    sm = re.search(r"SUMMARY pass=(\d+) fail=(\d+) warn=(\d+)", vout)
    rm = re.search(r"^RESULT (PASS|FAIL)$", vout, re.M)
    if sm:
        print(f"VALIDATOR merged3: exit={vrc} pass={sm.group(1)} fail={sm.group(2)} "
              f"warn={sm.group(3)} result={rm.group(1) if rm else '?'}")
        print("VALIDATOR note: counts recorded only; exit!=0 with parsed SUMMARY is "
              "not a harness failure (see FD6-PLAN.md residuals)")
    else:
        check("validator merged3: SUMMARY parsed", False, f"exit={vrc}; tail: {' | '.join(vout.strip().splitlines()[-3:])}")
    checker_sha_after = sha256_file(checker)
    print(f"VALIDATOR checker sha256 after={checker_sha_after} "
          f"{'unchanged' if checker_sha_after == checker_sha_before else 'CHANGED during run'}")
    live_after = sha256_file(merged3)
    snap_sha = sha256_file(snapshot) if snapshot is not None else None
    print(f"merged3 live sha256 after run={live_after} snapshot={snap_sha} "
          f"{'unchanged during run' if live_after == snap_sha else 'CHANGED during run (results apply to snapshot bytes)'}")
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
             ("memmap-msa", PATCH_MSA), ("memmap-fwregions", PATCH_FW),
             ("memmap-reserved", PATCH_RES), ("memmap-reserved2", PATCH_RES2)]

    all_patches = [pf for _, pf in fatal] + [PATCH_MODEM]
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

    for label, pf in fatal:
        apply_one(label, pf, mirror, fatal=True)
    apply_one("memmap-modem", PATCH_MODEM, mirror, fatal=False)

    # .rej = failed hunk (hard fail). .orig = patch backup on offset/fuzz
    # applies; the real build script tolerates these (it only sweeps on
    # the non-fatal modem path), so record them, do not fail on them.
    rejs = [str(p.relative_to(mirror)) for p in mirror.rglob("*")
            if p.is_file() and p.name.endswith(".rej")]
    origs = [str(p.relative_to(mirror)) for p in mirror.rglob("*")
             if p.is_file() and p.name.endswith(".orig")]
    print(f"LEFTOVERS .rej={rejs} .orig={origs}")
    check("no .rej leftovers in mirror", not rejs, f"{rejs}" if rejs else "")

    # Moorea-fixed AML inputs (FD3/FD5 regression anchors).
    for sig, want_size in sorted(FD3_MOOREA_SIZES.items()):
        p = MOOREA_FIXED_DIR / f"{sig}.aml"
        if p.is_file():
            data = p.read_bytes()
            check(f"moorea-fixed {sig}.aml present size==FD5", len(data) == want_size,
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


# ---------------- Part (c): FD5 regression

def check_regression(v5_sha_before):
    print("--- FD5 regression part (c) ---")
    v5_sha_after = sha256_file(V5_SCRIPT)
    print(f"v5 script sha256 before={v5_sha_before}")
    print(f"v5 script sha256 after ={v5_sha_after}")
    check("v5 script unchanged", v5_sha_before is not None and v5_sha_before == v5_sha_after)
    v6 = V6_SCRIPT.read_bytes() if V6_SCRIPT.is_file() else b""
    v5 = V5_SCRIPT.read_bytes() if V5_SCRIPT.is_file() else b""
    print(f"v6 script sha256={sha256(v6) if v6 else None} size={len(v6)}")
    check("fd-build-windows6.sh differs from v5 script", bool(v6) and v6 != v5)
    check("fd-build-windows6.sh contains MERGED3_DSDT", b"MERGED3_DSDT" in v6)
    check("fd-build-windows6.sh contains default merged3 path",
          b"acpi/merged3/a71-merged3.dsl" in v6)
    check("fd-build-windows6.sh contains a71pkg-memmap-reserved2.patch",
          b"a71pkg-memmap-reserved2.patch" in v6)
    check("fd-build-windows6.sh output is windows6.fd",
          b"SILICIUM_UEFI-windows6.fd" in v6)
    for p in (V5_SCRIPT, V6_SCRIPT):
        r = subprocess.run(["bash", "-n", str(p)], capture_output=True, text=True, timeout=30)
        check(f"bash -n {p.name}", r.returncode == 0, r.stderr.strip()[:200])


V5_BEFORE = [None]


def main():
    V5_BEFORE[0] = sha256_file(V5_SCRIPT)
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--merged3-dsl", default="",
                    help="merged3 DSL (default: env MERGED3_DSDT, else acpi/merged3/a71-merged3.dsl)")
    ap.add_argument("--mu-src", default="",
                    help="Mu source tree (default: env MU_SILICIUM_SRC, else config, else /home/signalss/a71/uefi)")
    ap.add_argument("--checker", default=str(CHECKER), help="validator script")
    ap.add_argument("--workdir", default=str(SCRATCH_BASE / "stack-harness"),
                    help="scratch mirror dir (must be under tmp/phase-fd6prep/)")
    ap.add_argument("--skip-validator", action="store_true")
    ap.add_argument("--keep-workdir", action="store_true", help="keep mirror (default: remove at end)")
    args = ap.parse_args()

    work = Path(args.workdir)
    if not work.is_absolute():
        work = ROOT / work
    args.workdir = str(work)
    print(f"FD6 stack dry-run start {datetime.now(timezone.utc).isoformat()}")
    print(f"v5 script sha256 (start)={sha256_file(V5_SCRIPT)}")
    merged3, merged3_label = resolve_merged3(args.merged3_dsl)
    args._merged3_label = merged3_label
    mode = "READY" if merged3.is_file() else "PENDING-MERGED3"
    print(f"MODE={mode} (merged3 source: {merged3_label})")
    if not under_scratch(work):
        print(f"RESULT: BLOCKED MODE={mode} (workdir outside tmp/phase-fd6prep/: {work})")
        return 2
    if work.exists():
        shutil.rmtree(work)
    work.mkdir(parents=True, exist_ok=True)

    mu_src, mu_label = resolve_mu_src(args.mu_src)
    print(f"mu-src source: {mu_label} (a71.dsc locatable: "
          f"{'yes' if (mu_src / DSC_REL).is_file() else 'no'})")

    present = False
    try:
        print("--- merged3 / clean-fail part (a) ---")
        present = check_merged3(args, merged3)
        # Mode is fixed at start, per snapshot-at-runtime semantics.
        mode = "READY" if present else "PENDING-MERGED3"
        check_stack(args, mu_src, mu_label)
    finally:
        check_regression(V5_BEFORE[0])
        if not args.keep_workdir and work.exists():
            shutil.rmtree(work)
            print(f"cleaned scratch {work}")
        elif args.keep_workdir:
            print(f"kept scratch {work} (--keep-workdir)")

    if fails:
        print(f"RESULT: FAIL MODE={mode} ({len(fails)} failed: {', '.join(fails)})")
        return 1
    if blocked:
        print(f"RESULT: BLOCKED MODE={mode} (no assert failures, but a tool/input was missing)")
        return 2
    print(f"RESULT: PASS MODE={mode}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
