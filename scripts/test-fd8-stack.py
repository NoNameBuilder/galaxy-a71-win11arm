#!/usr/bin/env python3
"""FD8 stack dry-run (no full EDK2 build), stdlib only.

Mode at runtime (merged5 snapshot at harness start):
  MODE=merged5-present   merged5 DSL present at the resolved path
  MODE=merged5-absent    merged5 DSL absent at the resolved path
MODE is fixed at start. When present, the DSL bytes are snapshotted into
the scratch workdir at start (the merge5/CM lane may still be landing
edits; compile/check run on the snapshot bytes) and the live file is
rechecked (sha256) before compile and after the validator run; any drift
is printed (results then apply to the snapshot bytes only).

Part (a) merged5 / clean-fail:
  Always: run scripts/fd-build-windows8.sh with MERGED5_DSDT pointing at a
  missing file under tmp/phase-fd8prep/ (30s timeout guard); assert exit
  == 1 and output names MERGED5_DSDT, the missing path, the merge5 lane
  hint, and the fd-build-windows7.sh FD7 fallback hint. The script checks
  MERGED5_DSDT before rsync/build, so this probe never starts a build.
  If merged5 is absent at the default path, also run with MERGED5_DSDT
  unset (same assertions). If merged5 is present: iasl-compile the
  snapshot (assert 0 errors / 0 warnings, record remarks and DSDT.aml
  size+sha256) and run scripts/check-acpi.py on the snapshot as a
  subprocess, recording its sha256 and SUMMARY counts (parsed SUMMARY
  required; a validator FAIL exit is recorded, not a harness failure;
  the checker may be CI-edited concurrently, so only sha + counts are
  recorded, never a dependence on its verdict).

Part (b) minimal mirror stack apply (exact fd-build-windows8.sh order):
  windows-acpi -> moorea-fixed-acpi -> memmap-msa -> memmap-fwregions
  -> memmap-reserved -> memmap-reserved2 -> gic-timer-fix (fatal, after
  reserved2 per acpi/GIC-STACK-AUDIT.md BQ edit 3; gic is the last fatal
  patch) -> memmap-modem (non-fatal attempt in the build script, after
  gic; comment-only). Derive touched files from the +++ headers of the
  stack patches, copy ONLY those files from the pristine Mu source tree
  into a mirror under tmp/phase-fd8prep/, plus parse-only context
  (MooreaPkg.dsc.inc, ArmPkg.dec) for the effective-PCD chain. Assert
  every patch rc=0 (modem rc0 expected in mirror, as BQ/FD6/FD7; it
  stays non-fatal in the build script), no .rej, the 7 moorea-fixed AML
  inputs exist (FD3/FD5 sizes), patched a71.dsc sets Virt=19/Hyp=16,
  effective PCDs Virt=19 Hyp=16 Sec=17 Intr=18, descriptor count == 89.

Part (c) FD7 regression:
  sha256 of scripts/fd-build-windows7.sh before and after (assert equal);
  assert fd-build-windows8.sh differs from v7 and contains MERGED5_DSDT,
  the default acpi/merged5/a71-merged5.dsl path,
  a71pkg-memmap-reserved2.patch, a71pkg-gic-timer-fix.patch, the BQ grep
  asserts, stack order reserved2 -> gic -> modem-attempt, and output
  SILICIUM_UEFI-windows8.fd (not windows7.fd); bash -n v7 and v8.

Mu source resolution (values never printed, as test-fd7-stack.py):
  --mu-src arg, else env MU_SILICIUM_SRC, else config/a71.env
  MU_SILICIUM_SRC, else default /home/signalss/a71/uefi.
Merged5 resolution mirrors fd-build-windows8.sh:
  --merged5-dsl arg, else env MERGED5_DSDT, else config/a71.env
  MERGED5_DSDT, else default acpi/merged5/a71-merged5.dsl.

Scratch only under tmp/phase-fd8prep/ (refuses other --workdir).
Mirror removed at end unless --keep-workdir.

Exit: 0 PASS, 1 FAIL (assert), 2 BLOCKED (missing tool/input, no assert
failure). MODE=merged5-present|merged5-absent printed at start and in RESULT.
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
SCRATCH_BASE = ROOT / "tmp/phase-fd8prep"
DEFAULT_MERGED5 = ROOT / "acpi/merged5/a71-merged5.dsl"
V7_SCRIPT = ROOT / "scripts/fd-build-windows7.sh"
V8_SCRIPT = ROOT / "scripts/fd-build-windows8.sh"
CHECKER = ROOT / "scripts/check-acpi.py"
MOOREA_FIXED_DIR = ROOT / "acpi/moorea-fixed"
DEFAULT_MU_SRC = Path("/home/signalss/a71/uefi")

PATCH_WIN = ROOT / "patches/a71pkg-windows-acpi.patch"
PATCH_MOOREA = ROOT / "patches/a71pkg-moorea-fixed-acpi.patch"
PATCH_MSA = ROOT / "patches/a71pkg-memmap-msa.patch"
PATCH_FW = ROOT / "patches/a71pkg-memmap-fwregions.patch"
PATCH_RES = ROOT / "patches/a71pkg-memmap-reserved.patch"
PATCH_RES2 = ROOT / "patches/a71pkg-memmap-reserved2.patch"
PATCH_GIC = ROOT / "patches/a71pkg-gic-timer-fix.patch"
PATCH_MODEM = ROOT / "patches/a71pkg-memmap-modem.patch"

# FD8 stack in fd-build-windows8.sh order: (label, patch, fatal-in-script).
# gic sits after reserved2 (BQ edit 3) and is the last fatal patch; the
# modem comment-only attempt is non-fatal in the script and follows gic.
STACK = [
    ("windows-acpi", PATCH_WIN, True),
    ("moorea-fixed-acpi", PATCH_MOOREA, True),
    ("memmap-msa", PATCH_MSA, True),
    ("memmap-fwregions", PATCH_FW, True),
    ("memmap-reserved", PATCH_RES, True),
    ("memmap-reserved2", PATCH_RES2, True),
    ("gic-timer-fix", PATCH_GIC, True),
    ("memmap-modem", PATCH_MODEM, False),
]

# FD3/FD5 moorea-fixed table sizes (regression anchors).
FD3_MOOREA_SIZES = {"APIC": 724, "DBG2": 348, "FACP": 276, "FACS": 64,
                    "GTDT": 156, "IORT": 1921, "PPTT": 414}
ACPI_INF_REL = "Silicium-ACPI/Platforms/Samsung/a71/AcpiTables.inf"
DSC_REL = "Platforms/Samsung/a71Pkg/a71.dsc"
FDF_REL = "Platforms/Samsung/a71Pkg/a71.fdf"
MEMMAP_C_REL = "Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c"
# Parse-only context (not patch-touched): effective-PCD chain inputs.
CONTEXT = [
    "Silicon/Qualcomm/MooreaPkg/MooreaPkg.dsc.inc",  # Sec=17/Intr=18 overrides
    "Mu_Basecore/ArmPkg/ArmPkg.dec",                  # Virt=27/Hyp=26 defaults
]
EXPECT_PCD = {"PcdArmArchTimerSecIntrNum": 17, "PcdArmArchTimerIntrNum": 18,
              "PcdArmArchTimerVirtIntrNum": 19, "PcdArmArchTimerHypIntrNum": 16}
DESC_RE = re.compile(  # same descriptor shape as scripts/test-gic-stack.py / test-fd5.py
    r'\{\s*"([^"]+)"\s*,\s*(0x[0-9a-fA-F]+)\s*,\s*(0x[0-9a-fA-F]+)\s*,'
    r'\s*(\w+)\s*,\s*(\w+)\s*,\s*(\w+)\s*,\s*(\w+)\s*,\s*(\w+)\s*\}')

fails = []
blocked = False
cleanfail_verified = [False]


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


def resolve_merged5(arg):
    """Return (path, source-label), mirroring fd-build-windows8.sh."""
    if arg:
        return Path(arg), "--merged5-dsl"
    if os.environ.get("MERGED5_DSDT"):
        return Path(os.environ["MERGED5_DSDT"]), "env MERGED5_DSDT"
    cfg = env_from_config("MERGED5_DSDT")
    if cfg:
        return Path(cfg), "config/a71.env MERGED5_DSDT"
    return DEFAULT_MERGED5, "default acpi/merged5/a71-merged5.dsl"


def under_scratch(p):
    try:
        Path(p).resolve().relative_to(SCRATCH_BASE.resolve())
        return True
    except ValueError:
        return False


# ---------------- Part (a): clean-fail probe + merged5 compile/validate

def run_cleanfail_probe(label, env_extra, missing_path):
    """Assert v8 script exits 1 naming the path. Returns True iff all pass."""
    before = len(fails)
    env = dict(os.environ)
    env.pop("MERGED5_DSDT", None)
    env.update(env_extra)
    env["FD8_SCRATCH"] = str(SCRATCH_BASE / "build-probe")
    try:
        r = subprocess.run(["bash", str(V8_SCRIPT)], cwd=str(ROOT), env=env,
                           capture_output=True, text=True, timeout=30)
        out = r.stdout + r.stderr
        rc = r.returncode
    except subprocess.TimeoutExpired as e:
        out = (e.stdout or b"").decode(errors="ignore") if isinstance(e.stdout, bytes) else (e.stdout or "")
        check(f"{label}: script exits promptly (30s)", False, "timeout")
        return False
    tail = " | ".join(out.strip().splitlines()[-3:])
    print(f"PROBE {label} exit={rc} out_tail={tail!r}")
    check(f"{label}: exit == 1", rc == 1, f"exit={rc}")
    check(f"{label}: message names MERGED5_DSDT", "MERGED5_DSDT" in out)
    check(f"{label}: message names missing path", str(missing_path) in out,
          f"want substring {missing_path}")
    check(f"{label}: message hints merge5 lane", "merge5" in out)
    check(f"{label}: message hints FD7 fallback (fd-build-windows7.sh)",
          "fd-build-windows7.sh" in out)
    return len(fails) == before


def check_merged5(args, merged5):
    present = merged5.is_file()
    print(f"merged5: path={merged5} present={'yes' if present else 'no'} source={args._merged5_label}")
    snapshot = None
    snap_sha = None
    if present:
        data = merged5.read_bytes()
        text = data.decode(errors="ignore")
        snap_sha = sha256(data)
        print(f"merged5: size={len(data)} lines={len(text.splitlines())} sha256={snap_sha}")
        # Snapshot bytes verbatim into scratch; compile/check the snapshot
        # so a concurrent merge5-lane edit cannot race iasl/checker.
        snapshot = Path(args.workdir) / "merged5-snapshot.dsl"
        snapshot.write_bytes(data)
        print(f"merged5 snapshot: {snapshot} sha256={sha256_file(snapshot)} "
              f"{'matches live read' if sha256_file(snapshot) == snap_sha else 'MISMATCH vs live read'}")
    else:
        print("merged5: absent at harness runtime (MODE=merged5-absent)")

    # Always: explicit missing-path probe (never starts a build).
    missing = SCRATCH_BASE / "probe-missing-merged5.dsl"
    if missing.exists():
        missing.unlink()
    ok_probe = run_cleanfail_probe("clean-fail(explicit-missing)",
                                   {"MERGED5_DSDT": str(missing)}, missing)
    cleanfail_verified[0] = cleanfail_verified[0] or ok_probe

    if not present:
        # True default-env probe only when the default path itself is absent.
        if merged5.resolve() == DEFAULT_MERGED5.resolve():
            ok_probe2 = run_cleanfail_probe("clean-fail(default-env)", {}, DEFAULT_MERGED5)
            cleanfail_verified[0] = cleanfail_verified[0] and ok_probe2
        else:
            print("PROBE clean-fail(default-env): skipped (resolved merged5 path != "
                  "default; unset env would test the real default path, explicit probe covers it)")
        print("iasl/validator on merged5: skipped (absent)")
        return present

    # Recheck live file before compile (merge5 lane may deliver mid-run).
    live_before = sha256_file(merged5)
    print(f"merged5 recheck before compile: live sha256={live_before} snapshot={snap_sha} "
          f"{'unchanged' if live_before == snap_sha else 'CHANGED (results apply to snapshot bytes)'}")

    # Present: iasl compile (0 errors / 0 warnings gate; remarks recorded).
    work = Path(args.workdir)
    if not shutil.which("iasl"):
        block("iasl not on PATH; cannot compile merged5")
        return present
    prefix = work / "DSDT"
    src_for_compile = snapshot if snapshot is not None else merged5
    try:
        r = subprocess.run(["iasl", "-p", str(prefix), str(src_for_compile)],
                           capture_output=True, text=True, timeout=300)
    except subprocess.TimeoutExpired:
        check("iasl merged5 compiles", False, "timeout 300s")
        return present
    out = r.stdout + r.stderr
    m = re.search(r"Compilation successful\.?\s*(\d+) Errors?, (\d+) Warnings?, (\d+) Remarks?", out)
    if m:
        errs, warns, remarks = (int(x) for x in m.groups())
        print(f"IASL merged5: errors={errs} warnings={warns} remarks={remarks} exit={r.returncode}")
    else:
        errs = len(re.findall(r"^Error", out, re.M))
        warns = len(re.findall(r"^Warning", out, re.M))
        remarks = len(re.findall(r"^Remark", out, re.M))
        print(f"IASL merged5 (line-count parse): errors={errs} warnings={warns} remarks={remarks} exit={r.returncode}")
        for line in out.strip().splitlines()[-5:]:
            print(f"iasl-tail: {line}")
    aml = work / "DSDT.aml"
    check("iasl merged5: 0 errors / 0 warnings (0/0)", errs == 0 and warns == 0 and r.returncode == 0,
          f"errors={errs} warnings={warns} exit={r.returncode}")
    print(f"IASL merged5: remarks={remarks} (recorded; FD7 merged4 was 0/0/85)")
    if aml.is_file():
        data = aml.read_bytes()
        print(f"IASL merged5: DSDT.aml size={len(data)} sha256={sha256(data)} "
              f"(FD7 DSDT from merged4 was 14196 B sha256 f397eb84b3b3be655c92afb15a69ed4d30e54eb5a4b23ae7b07d9ad6a87f13d2)")
    else:
        check("iasl merged5: DSDT.aml produced", False, f"missing {aml}")

    # Checker summary (recorded; parsed SUMMARY required, exit recorded).
    if args.skip_validator:
        print("VALIDATOR: skipped (--skip-validator)")
        return present
    checker = Path(args.checker)
    if not checker.is_file():
        block(f"validator missing: {checker}")
        return present
    checker_sha_before = sha256_file(checker)
    print(f"VALIDATOR checker={checker} sha256={checker_sha_before} (snapshot at validator time; CI-edited checker, sha+counts only)")
    try:
        r = subprocess.run([sys.executable, str(checker), str(src_for_compile)],
                           capture_output=True, text=True, timeout=300, cwd=str(ROOT))
        vout = r.stdout + r.stderr
        vrc = r.returncode
    except subprocess.TimeoutExpired:
        check("validator merged5: completes with SUMMARY", False, "timeout 300s")
        return present
    sm = re.search(r"SUMMARY pass=(\d+) fail=(\d+) warn=(\d+)", vout)
    rm = re.search(r"^RESULT (PASS|FAIL)$", vout, re.M)
    if sm:
        print(f"VALIDATOR merged5: exit={vrc} pass={sm.group(1)} fail={sm.group(2)} "
              f"warn={sm.group(3)} result={rm.group(1) if rm else '?'}")
        print("VALIDATOR note: counts recorded only; exit!=0 with parsed SUMMARY is "
              "not a harness failure (see FD8-PLAN.md residuals)")
    else:
        check("validator merged5: SUMMARY parsed", False, f"exit={vrc}; tail: {' | '.join(vout.strip().splitlines()[-3:])}")
    checker_sha_after = sha256_file(checker)
    print(f"VALIDATOR checker sha256 after={checker_sha_after} "
          f"{'unchanged' if checker_sha_after == checker_sha_before else 'CHANGED during run'}")
    live_after = sha256_file(merged5)
    print(f"merged5 live sha256 after run={live_after} snapshot={snap_sha} "
          f"{'unchanged during run' if live_after == snap_sha else 'CHANGED during run (results apply to snapshot bytes)'}")
    return present


# ---------------- Part (b): minimal mirror stack apply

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
        check(f"patch {label} exists", False, f"missing {pf}")
        return None
    try:
        r = subprocess.run(["patch", "--batch", "-p1", "-d", str(mirror), "-i", str(pf)],
                           capture_output=True, text=True, timeout=60)
    except subprocess.TimeoutExpired:
        check(f"patch {label} applies rc=0", False, "timeout 60s")
        return False
    detail = (r.stdout.strip().replace("\n", "; ")[:200])
    print(f"PATCH {label} exit={r.returncode} out={detail!r} err={r.stderr.strip()[:200]!r}")
    # All patches rc0 expected in mirror (modem: non-fatal in build script,
    # but BQ/FD6 evidence is rc0 comment-only; harness asserts rc0).
    check(f"patch {label} applies rc=0", r.returncode == 0, f"exit={r.returncode}")
    if r.returncode != 0 and not fatal:
        print(f"WARN patch {label} failed rc={r.returncode} (non-fatal modem comment patch in build script)")
        memdir = mirror / "Platforms/Samsung/a71Pkg/Library/MemoryMapLib"
        for junk in memdir.rglob("*") if memdir.is_dir() else []:
            if junk.name.endswith((".rej", ".orig")):
                junk.unlink()
                print(f"WARN swept {junk.relative_to(mirror)}")
    return r.returncode == 0


def parse_overrides(text):
    out = {}
    for i, line in enumerate(text.splitlines(), 1):
        m = re.search(r'\b(Pcd\w+)\|([^\s|#]+)', line)
        if m:
            out[m.group(1)] = (m.group(2), i)
    return out


def parse_dec_defaults(text):
    out = {}
    for i, line in enumerate(text.splitlines(), 1):
        m = re.search(r'\b(Pcd\w+)\|([^|]+)\|[^|]+\|', line)
        if m:
            out[m.group(1)] = (m.group(2).strip(), i)
    return out


def check_pcds_and_descriptors(mirror):
    print("--- PCD + descriptor asserts (mirrored tree) ---")
    # a71.dsc itself must set Virt/Hyp (not merely inherited defaults).
    a71 = parse_overrides((mirror / DSC_REL).read_text(errors="replace")) \
        if (mirror / DSC_REL).is_file() else {}
    for name, exp in (("PcdArmArchTimerVirtIntrNum", 19), ("PcdArmArchTimerHypIntrNum", 16)):
        v = a71.get(name)
        check(f"a71.dsc sets {name} == {exp}", bool(v) and v[0] == str(exp),
              f"a71.dsc={v!r} line={v[1] if v else None}")
    # Effective chain: ArmPkg.dec defaults <- MooreaPkg.dsc.inc <- a71.dsc.
    eff, src = {}, {}
    chain_ok = True
    for label, rel, parser in (("ArmPkg.dec", CONTEXT[1], parse_dec_defaults),
                               ("MooreaPkg.dsc.inc", CONTEXT[0], parse_overrides),
                               ("a71.dsc", DSC_REL, parse_overrides)):
        p = mirror / rel
        if not p.is_file():
            chain_ok = False
            check(f"PCD chain input {label} present in mirror", False, f"missing {rel}")
            continue
        for name, (val, ln) in parser(p.read_text(errors="replace")).items():
            eff[name] = val
            src[name] = f"{label}:{ln}"
    if chain_ok:
        print("effective PCD sources: " + ", ".join(f"{k}={src.get(k)}" for k in EXPECT_PCD))
        for name, exp in EXPECT_PCD.items():
            got = eff.get(name)
            try:
                got_i = int(got, 0)
            except Exception:
                got_i = None
            check(f"effective {name} == {exp}", got_i == exp, f"got={got!r} from {src.get(name)}")
    memmap_c = mirror / MEMMAP_C_REL
    if memmap_c.is_file():
        n_desc = len(DESC_RE.findall(memmap_c.read_text(errors="replace")))
        check("MemoryMapLib descriptor count == 89", n_desc == 89, f"count={n_desc}")
    else:
        check("MemoryMapLib.c present in mirror", False, f"missing {memmap_c}")


def check_stack(args, mu_src, mu_label):
    print("--- minimal stack apply part (b) ---")
    print("STACK order: " + " -> ".join(
        f"{label}{'' if fatal else ' (non-fatal attempt)'}" for label, _, fatal in STACK))
    print("STACK note: gic-timer-fix after memmap-reserved2 (BQ edit 3), last fatal patch; "
          "memmap-modem non-fatal attempt after gic (v7 script modem position kept, gic inserted before it)")

    for _, pf, _ in STACK:
        if not pf.is_file():
            check(f"stack patch present {pf.name}", False, f"missing {pf}")

    mirror = Path(args.workdir) / "mirror"
    mirror.mkdir(parents=True, exist_ok=True)
    touched = touched_files([pf for _, pf, _ in STACK])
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
    for rel in CONTEXT:
        src = mu_src / rel
        dest = mirror / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        if src.is_file():
            shutil.copy2(src, dest)
            print(f"COPY-CONTEXT {rel} sha256={sha256_file(dest)[:16]}... (parse-only PCD chain)")
        else:
            print(f"ABSENT-IN-SRC-CONTEXT {rel}")

    rcs = {}
    for label, pf, fatal in STACK:
        ok = apply_one(label, pf, mirror, fatal=fatal)
        rcs[label] = ok
    print("STACK rc summary: " + ", ".join(f"{label}={'0' if ok else 'FAIL'}" for label, ok in rcs.items()))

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

    check_pcds_and_descriptors(mirror)


# ---------------- Part (c): FD7 regression

def check_regression(v7_sha_before):
    print("--- FD7 regression part (c) ---")
    v7_sha_after = sha256_file(V7_SCRIPT)
    print(f"v7 script sha256 before={v7_sha_before}")
    print(f"v7 script sha256 after ={v7_sha_after}")
    check("v7 script unchanged", v7_sha_before is not None and v7_sha_before == v7_sha_after)
    v8 = V8_SCRIPT.read_bytes() if V8_SCRIPT.is_file() else b""
    v7prev = V7_SCRIPT.read_bytes() if V7_SCRIPT.is_file() else b""
    print(f"v8 script sha256={sha256(v8) if v8 else None} size={len(v8)}")
    check("fd-build-windows8.sh exists", bool(v8))
    check("fd-build-windows8.sh differs from v7 script", bool(v8) and v8 != v7prev)
    check("fd-build-windows8.sh contains MERGED5_DSDT", b"MERGED5_DSDT" in v8)
    check("fd-build-windows8.sh contains default merged5 path",
          b"acpi/merged5/a71-merged5.dsl" in v8)
    check("fd-build-windows8.sh contains a71pkg-memmap-reserved2.patch",
          b"a71pkg-memmap-reserved2.patch" in v8)
    check("fd-build-windows8.sh contains a71pkg-gic-timer-fix.patch",
          b"a71pkg-gic-timer-fix.patch" in v8)
    check("fd-build-windows8.sh contains PATCH_GIC", b"PATCH_GIC" in v8)
    check("fd-build-windows8.sh contains gic Virt grep assert",
          b"PcdArmArchTimerVirtIntrNum|19" in v8)
    check("fd-build-windows8.sh contains gic Hyp grep assert",
          b"PcdArmArchTimerHypIntrNum|16" in v8)
    check("fd-build-windows8.sh output is windows8.fd",
          b"SILICIUM_UEFI-windows8.fd" in v8)
    check("fd-build-windows8.sh does not output windows7.fd",
          b"SILICIUM_UEFI-windows7.fd" not in v8)
    # Stack order in the script text: reserved2 apply < gic apply < modem apply.
    txt = v8.decode(errors="ignore")
    i_res2 = txt.find('apply_patch memmap-reserved2')
    i_gic = txt.find('apply_patch gic-timer-fix')
    i_modem = txt.find('apply_patch memmap-modem')
    print(f"v8 script apply order indices: reserved2={i_res2} gic={i_gic} modem={i_modem}")
    check("v8 script order: reserved2 -> gic -> modem-attempt",
          0 <= i_res2 < i_gic < i_modem)
    check("v8 script: gic apply is fatal on a71.dsc",
          'apply_patch gic-timer-fix "$PATCH_GIC" "Platforms/Samsung/a71Pkg/a71.dsc" fatal' in txt)
    for p in (V7_SCRIPT, V8_SCRIPT):
        if not p.is_file():
            check(f"bash -n {p.name}", False, f"missing {p}")
            continue
        r = subprocess.run(["bash", "-n", str(p)], capture_output=True, text=True, timeout=30)
        check(f"bash -n {p.name}", r.returncode == 0, r.stderr.strip()[:200])


V7_BEFORE = [None]


def main():
    V7_BEFORE[0] = sha256_file(V7_SCRIPT)
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--merged5-dsl", default="",
                    help="merged5 DSL (default: env MERGED5_DSDT, else config, else acpi/merged5/a71-merged5.dsl)")
    ap.add_argument("--mu-src", default="",
                    help="Mu source tree (default: env MU_SILICIUM_SRC, else config, else /home/signalss/a71/uefi)")
    ap.add_argument("--checker", default=str(CHECKER), help="validator script")
    ap.add_argument("--workdir", default=str(SCRATCH_BASE / "stack-harness"),
                    help="scratch mirror dir (must be under tmp/phase-fd8prep/)")
    ap.add_argument("--skip-validator", action="store_true")
    ap.add_argument("--keep-workdir", action="store_true", help="keep mirror (default: remove at end)")
    args = ap.parse_args()

    work = Path(args.workdir)
    if not work.is_absolute():
        work = ROOT / work
    args.workdir = str(work)
    print(f"FD8 stack dry-run start {datetime.now(timezone.utc).isoformat()}")
    print(f"v7 script sha256 (start)={sha256_file(V7_SCRIPT)}")
    print(f"v8 script sha256 (start)={sha256_file(V8_SCRIPT)}")
    merged5, merged5_label = resolve_merged5(args.merged5_dsl)
    args._merged5_label = merged5_label
    mode = "merged5-present" if merged5.is_file() else "merged5-absent"
    print(f"MODE={mode} (merged5 source: {merged5_label})")
    if not under_scratch(work):
        print(f"RESULT: BLOCKED MODE={mode} clean-fail=unverified (workdir outside tmp/phase-fd8prep/: {work})")
        return 2
    if work.exists():
        shutil.rmtree(work)
    work.mkdir(parents=True, exist_ok=True)

    mu_src, mu_label = resolve_mu_src(args.mu_src)
    print(f"mu-src source: {mu_label} (a71.dsc locatable: "
          f"{'yes' if (mu_src / DSC_REL).is_file() else 'no'})")

    present = False
    try:
        print("--- merged5 / clean-fail part (a) ---")
        present = check_merged5(args, merged5)
        # Mode is fixed at start, per snapshot-at-runtime semantics.
        mode = "merged5-present" if present else "merged5-absent"
        check_stack(args, mu_src, mu_label)
    finally:
        check_regression(V7_BEFORE[0])
        if not args.keep_workdir and work.exists():
            shutil.rmtree(work)
            print(f"cleaned scratch {work}")
        elif args.keep_workdir:
            print(f"kept scratch {work} (--keep-workdir)")

    cf = "verified" if cleanfail_verified[0] and not any("clean-fail" in f for f in fails) else "unverified"
    if fails:
        print(f"RESULT: FAIL MODE={mode} clean-fail={cf} ({len(fails)} failed: {', '.join(fails)})")
        return 1
    if blocked:
        print(f"RESULT: BLOCKED MODE={mode} clean-fail={cf} (no assert failures, but a tool/input was missing)")
        return 2
    print(f"RESULT: PASS MODE={mode} clean-fail={cf}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
