#!/usr/bin/env python3
"""FD7 stack dry-run (no full EDK2 build), stdlib only.

Mode at runtime (merged4 snapshot at harness start):
  MODE=merged4-present   merged4 DSL present at the resolved path
  MODE=merged4-absent    merged4 DSL absent at the resolved path
MODE is fixed at start. When present, the DSL bytes are snapshotted into
the scratch workdir at start (the merge4 lane may still be landing edits;
compile/check run on the snapshot bytes) and the live file is rechecked
(sha256) before compile and after the validator run; any drift is printed
(results then apply to the snapshot bytes only).

Part (a) merged4 / clean-fail:
  Always: run scripts/fd-build-windows7.sh with MERGED4_DSDT pointing at a
  missing file under tmp/phase-fd7prep/ (30s timeout guard); assert exit
  == 1 and output names MERGED4_DSDT, the missing path, the merge4 lane
  hint, and the fd-build-windows6.sh FD6 fallback hint. The script checks
  MERGED4_DSDT before rsync/build, so this probe never starts a build.
  If merged4 is absent at the default path, also run with MERGED4_DSDT
  unset (same assertions). If merged4 is present: iasl-compile the
  snapshot (assert 0 errors / 0 warnings, record remarks and DSDT.aml
  size+sha256) and run scripts/check-acpi.py (validator v7, stock-aware)
  on the snapshot as a subprocess, recording its sha256 and SUMMARY
  counts (parsed SUMMARY required; a validator FAIL exit is recorded,
  not a harness failure).

Part (b) minimal mirror stack apply (exact fd-build-windows7.sh order):
  windows-acpi -> moorea-fixed-acpi -> memmap-msa -> memmap-fwregions
  -> memmap-reserved -> memmap-reserved2 -> gic-timer-fix (fatal, after
  reserved2 per acpi/GIC-STACK-AUDIT.md BQ edit 3; gic is the last fatal
  patch) -> memmap-modem (non-fatal attempt in the build script, after
  gic; comment-only). Derive touched files from the +++ headers of the
  stack patches, copy ONLY those files from the pristine Mu source tree
  into a mirror under tmp/phase-fd7prep/, plus parse-only context
  (MooreaPkg.dsc.inc, ArmPkg.dec) for the effective-PCD chain. Assert
  every patch rc=0 (modem rc0 expected in mirror, as BQ/FD6; it stays
  non-fatal in the build script), no .rej, the 7 moorea-fixed AML inputs
  exist (FD3/FD5 sizes), patched a71.dsc sets Virt=19/Hyp=16, effective
  PCDs Virt=19 Hyp=16 Sec=17 Intr=18, descriptor count == 89.

Part (c) FD6 regression:
  sha256 of scripts/fd-build-windows6.sh before and after (assert equal);
  assert fd-build-windows7.sh differs from v6 and contains MERGED4_DSDT,
  the default acpi/merged4/a71-merged4.dsl path,
  a71pkg-memmap-reserved2.patch, a71pkg-gic-timer-fix.patch, the BQ grep
  asserts, stack order reserved2 -> gic -> modem-attempt, and output
  SILICIUM_UEFI-windows7.fd (not windows6.fd); bash -n v6 and v7.

Mu source resolution (values never printed, as test-fd6-stack.py):
  --mu-src arg, else env MU_SILICIUM_SRC, else config/a71.env
  MU_SILICIUM_SRC, else default /home/signalss/a71/uefi.
Merged4 resolution mirrors fd-build-windows7.sh:
  --merged4-dsl arg, else env MERGED4_DSDT, else config/a71.env
  MERGED4_DSDT, else default acpi/merged4/a71-merged4.dsl.

Scratch only under tmp/phase-fd7prep/ (refuses other --workdir).
Mirror removed at end unless --keep-workdir.

Exit: 0 PASS, 1 FAIL (assert), 2 BLOCKED (missing tool/input, no assert
failure). MODE=merged4-present|merged4-absent printed at start and in RESULT.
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
SCRATCH_BASE = ROOT / "tmp/phase-fd7prep"
DEFAULT_MERGED4 = ROOT / "acpi/merged4/a71-merged4.dsl"
V6_SCRIPT = ROOT / "scripts/fd-build-windows6.sh"
V7_SCRIPT = ROOT / "scripts/fd-build-windows7.sh"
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

# FD7 stack in fd-build-windows7.sh order: (label, patch, fatal-in-script).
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


def resolve_merged4(arg):
    """Return (path, source-label), mirroring fd-build-windows7.sh."""
    if arg:
        return Path(arg), "--merged4-dsl"
    if os.environ.get("MERGED4_DSDT"):
        return Path(os.environ["MERGED4_DSDT"]), "env MERGED4_DSDT"
    cfg = env_from_config("MERGED4_DSDT")
    if cfg:
        return Path(cfg), "config/a71.env MERGED4_DSDT"
    return DEFAULT_MERGED4, "default acpi/merged4/a71-merged4.dsl"


def under_scratch(p):
    try:
        Path(p).resolve().relative_to(SCRATCH_BASE.resolve())
        return True
    except ValueError:
        return False


# ---------------- Part (a): clean-fail probe + merged4 compile/validate

def run_cleanfail_probe(label, env_extra, missing_path):
    """Assert v7 script exits 1 naming the path. Returns True iff all pass."""
    before = len(fails)
    env = dict(os.environ)
    env.pop("MERGED4_DSDT", None)
    env.update(env_extra)
    env["FD7_SCRATCH"] = str(SCRATCH_BASE / "build-probe")
    try:
        r = subprocess.run(["bash", str(V7_SCRIPT)], cwd=str(ROOT), env=env,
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
    check(f"{label}: message names MERGED4_DSDT", "MERGED4_DSDT" in out)
    check(f"{label}: message names missing path", str(missing_path) in out,
          f"want substring {missing_path}")
    check(f"{label}: message hints merge4 lane", "merge4" in out)
    check(f"{label}: message hints FD6 fallback (fd-build-windows6.sh)",
          "fd-build-windows6.sh" in out)
    return len(fails) == before


def check_merged4(args, merged4):
    present = merged4.is_file()
    print(f"merged4: path={merged4} present={'yes' if present else 'no'} source={args._merged4_label}")
    snapshot = None
    snap_sha = None
    if present:
        data = merged4.read_bytes()
        text = data.decode(errors="ignore")
        snap_sha = sha256(data)
        print(f"merged4: size={len(data)} lines={len(text.splitlines())} sha256={snap_sha}")
        # Snapshot bytes verbatim into scratch; compile/check the snapshot
        # so a concurrent merge4-lane edit cannot race iasl/checker.
        snapshot = Path(args.workdir) / "merged4-snapshot.dsl"
        snapshot.write_bytes(data)
        print(f"merged4 snapshot: {snapshot} sha256={sha256_file(snapshot)} "
              f"{'matches live read' if sha256_file(snapshot) == snap_sha else 'MISMATCH vs live read'}")
    else:
        print("merged4: absent at harness runtime (MODE=merged4-absent)")

    # Always: explicit missing-path probe (never starts a build).
    missing = SCRATCH_BASE / "probe-missing-merged4.dsl"
    if missing.exists():
        missing.unlink()
    ok_probe = run_cleanfail_probe("clean-fail(explicit-missing)",
                                   {"MERGED4_DSDT": str(missing)}, missing)
    cleanfail_verified[0] = cleanfail_verified[0] or ok_probe

    if not present:
        # True default-env probe only when the default path itself is absent.
        if merged4.resolve() == DEFAULT_MERGED4.resolve():
            ok_probe2 = run_cleanfail_probe("clean-fail(default-env)", {}, DEFAULT_MERGED4)
            cleanfail_verified[0] = cleanfail_verified[0] and ok_probe2
        else:
            print("PROBE clean-fail(default-env): skipped (resolved merged4 path != "
                  "default; unset env would test the real default path, explicit probe covers it)")
        print("iasl/validator on merged4: skipped (absent)")
        return present

    # Recheck live file before compile (merge4 lane may deliver mid-run).
    live_before = sha256_file(merged4)
    print(f"merged4 recheck before compile: live sha256={live_before} snapshot={snap_sha} "
          f"{'unchanged' if live_before == snap_sha else 'CHANGED (results apply to snapshot bytes)'}")

    # Present: iasl compile (0 errors / 0 warnings gate; remarks recorded).
    work = Path(args.workdir)
    if not shutil.which("iasl"):
        block("iasl not on PATH; cannot compile merged4")
        return present
    prefix = work / "DSDT"
    src_for_compile = snapshot if snapshot is not None else merged4
    try:
        r = subprocess.run(["iasl", "-p", str(prefix), str(src_for_compile)],
                           capture_output=True, text=True, timeout=300)
    except subprocess.TimeoutExpired:
        check("iasl merged4 compiles", False, "timeout 300s")
        return present
    out = r.stdout + r.stderr
    m = re.search(r"Compilation successful\.?\s*(\d+) Errors?, (\d+) Warnings?, (\d+) Remarks?", out)
    if m:
        errs, warns, remarks = (int(x) for x in m.groups())
        print(f"IASL merged4: errors={errs} warnings={warns} remarks={remarks} exit={r.returncode}")
    else:
        errs = len(re.findall(r"^Error", out, re.M))
        warns = len(re.findall(r"^Warning", out, re.M))
        remarks = len(re.findall(r"^Remark", out, re.M))
        print(f"IASL merged4 (line-count parse): errors={errs} warnings={warns} remarks={remarks} exit={r.returncode}")
        for line in out.strip().splitlines()[-5:]:
            print(f"iasl-tail: {line}")
    aml = work / "DSDT.aml"
    check("iasl merged4: 0 errors / 0 warnings (0/0)", errs == 0 and warns == 0 and r.returncode == 0,
          f"errors={errs} warnings={warns} exit={r.returncode}")
    print(f"IASL merged4: remarks={remarks} (recorded; FD6 merged3 was 0/0/69)")
    if aml.is_file():
        data = aml.read_bytes()
        print(f"IASL merged4: DSDT.aml size={len(data)} sha256={sha256(data)} "
              f"(FD6 DSDT from merged3 was 12577 B sha256 f103cd360d1d5ab874dd36f830f3ee39f775f3d9844b9c4291aef1fcd2553791)")
    else:
        check("iasl merged4: DSDT.aml produced", False, f"missing {aml}")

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
        check("validator merged4: completes with SUMMARY", False, "timeout 300s")
        return present
    sm = re.search(r"SUMMARY pass=(\d+) fail=(\d+) warn=(\d+)", vout)
    rm = re.search(r"^RESULT (PASS|FAIL)$", vout, re.M)
    if sm:
        print(f"VALIDATOR merged4: exit={vrc} pass={sm.group(1)} fail={sm.group(2)} "
              f"warn={sm.group(3)} result={rm.group(1) if rm else '?'}")
        print("VALIDATOR note: counts recorded only; exit!=0 with parsed SUMMARY is "
              "not a harness failure (see FD7-PLAN.md residuals)")
    else:
        check("validator merged4: SUMMARY parsed", False, f"exit={vrc}; tail: {' | '.join(vout.strip().splitlines()[-3:])}")
    checker_sha_after = sha256_file(checker)
    print(f"VALIDATOR checker sha256 after={checker_sha_after} "
          f"{'unchanged' if checker_sha_after == checker_sha_before else 'CHANGED during run'}")
    live_after = sha256_file(merged4)
    print(f"merged4 live sha256 after run={live_after} snapshot={snap_sha} "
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
          "memmap-modem non-fatal attempt after gic (v6 script modem position kept, gic inserted before it)")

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


# ---------------- Part (c): FD6 regression

def check_regression(v6_sha_before):
    print("--- FD6 regression part (c) ---")
    v6_sha_after = sha256_file(V6_SCRIPT)
    print(f"v6 script sha256 before={v6_sha_before}")
    print(f"v6 script sha256 after ={v6_sha_after}")
    check("v6 script unchanged", v6_sha_before is not None and v6_sha_before == v6_sha_after)
    v7 = V7_SCRIPT.read_bytes() if V7_SCRIPT.is_file() else b""
    v6 = V6_SCRIPT.read_bytes() if V6_SCRIPT.is_file() else b""
    print(f"v7 script sha256={sha256(v7) if v7 else None} size={len(v7)}")
    check("fd-build-windows7.sh exists", bool(v7))
    check("fd-build-windows7.sh differs from v6 script", bool(v7) and v7 != v6)
    check("fd-build-windows7.sh contains MERGED4_DSDT", b"MERGED4_DSDT" in v7)
    check("fd-build-windows7.sh contains default merged4 path",
          b"acpi/merged4/a71-merged4.dsl" in v7)
    check("fd-build-windows7.sh contains a71pkg-memmap-reserved2.patch",
          b"a71pkg-memmap-reserved2.patch" in v7)
    check("fd-build-windows7.sh contains a71pkg-gic-timer-fix.patch",
          b"a71pkg-gic-timer-fix.patch" in v7)
    check("fd-build-windows7.sh contains PATCH_GIC", b"PATCH_GIC" in v7)
    check("fd-build-windows7.sh contains gic Virt grep assert",
          b"PcdArmArchTimerVirtIntrNum|19" in v7)
    check("fd-build-windows7.sh contains gic Hyp grep assert",
          b"PcdArmArchTimerHypIntrNum|16" in v7)
    check("fd-build-windows7.sh output is windows7.fd",
          b"SILICIUM_UEFI-windows7.fd" in v7)
    check("fd-build-windows7.sh does not output windows6.fd",
          b"SILICIUM_UEFI-windows6.fd" not in v7)
    # Stack order in the script text: reserved2 apply < gic apply < modem apply.
    txt = v7.decode(errors="ignore")
    i_res2 = txt.find('apply_patch memmap-reserved2')
    i_gic = txt.find('apply_patch gic-timer-fix')
    i_modem = txt.find('apply_patch memmap-modem')
    print(f"v7 script apply order indices: reserved2={i_res2} gic={i_gic} modem={i_modem}")
    check("v7 script order: reserved2 -> gic -> modem-attempt",
          0 <= i_res2 < i_gic < i_modem)
    check("v7 script: gic apply is fatal on a71.dsc",
          'apply_patch gic-timer-fix "$PATCH_GIC" "Platforms/Samsung/a71Pkg/a71.dsc" fatal' in txt)
    for p in (V6_SCRIPT, V7_SCRIPT):
        if not p.is_file():
            check(f"bash -n {p.name}", False, f"missing {p}")
            continue
        r = subprocess.run(["bash", "-n", str(p)], capture_output=True, text=True, timeout=30)
        check(f"bash -n {p.name}", r.returncode == 0, r.stderr.strip()[:200])


V6_BEFORE = [None]


def main():
    V6_BEFORE[0] = sha256_file(V6_SCRIPT)
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--merged4-dsl", default="",
                    help="merged4 DSL (default: env MERGED4_DSDT, else config, else acpi/merged4/a71-merged4.dsl)")
    ap.add_argument("--mu-src", default="",
                    help="Mu source tree (default: env MU_SILICIUM_SRC, else config, else /home/signalss/a71/uefi)")
    ap.add_argument("--checker", default=str(CHECKER), help="validator script")
    ap.add_argument("--workdir", default=str(SCRATCH_BASE / "stack-harness"),
                    help="scratch mirror dir (must be under tmp/phase-fd7prep/)")
    ap.add_argument("--skip-validator", action="store_true")
    ap.add_argument("--keep-workdir", action="store_true", help="keep mirror (default: remove at end)")
    args = ap.parse_args()

    work = Path(args.workdir)
    if not work.is_absolute():
        work = ROOT / work
    args.workdir = str(work)
    print(f"FD7 stack dry-run start {datetime.now(timezone.utc).isoformat()}")
    print(f"v6 script sha256 (start)={sha256_file(V6_SCRIPT)}")
    print(f"v7 script sha256 (start)={sha256_file(V7_SCRIPT)}")
    merged4, merged4_label = resolve_merged4(args.merged4_dsl)
    args._merged4_label = merged4_label
    mode = "merged4-present" if merged4.is_file() else "merged4-absent"
    print(f"MODE={mode} (merged4 source: {merged4_label})")
    if not under_scratch(work):
        print(f"RESULT: BLOCKED MODE={mode} clean-fail=unverified (workdir outside tmp/phase-fd7prep/: {work})")
        return 2
    if work.exists():
        shutil.rmtree(work)
    work.mkdir(parents=True, exist_ok=True)

    mu_src, mu_label = resolve_mu_src(args.mu_src)
    print(f"mu-src source: {mu_label} (a71.dsc locatable: "
          f"{'yes' if (mu_src / DSC_REL).is_file() else 'no'})")

    present = False
    try:
        print("--- merged4 / clean-fail part (a) ---")
        present = check_merged4(args, merged4)
        # Mode is fixed at start, per snapshot-at-runtime semantics.
        mode = "merged4-present" if present else "merged4-absent"
        check_stack(args, mu_src, mu_label)
    finally:
        check_regression(V6_BEFORE[0])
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
