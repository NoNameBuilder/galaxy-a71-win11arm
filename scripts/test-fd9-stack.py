#!/usr/bin/env python3
"""FD9 stack dry-run (no full EDK2 build), stdlib only.

Modes fixed at harness start (snapshot + recheck semantics):
  MODE=merged5-present|merged5-absent
  MODE_XHCI=xhci-present-positive|xhci-pending
Merged5 DSL bytes are snapshotted into scratch at start; the live file
is rechecked (sha256) before compile and after the validator run.
Xhci patch (CX lane may deliver mid-run) is likewise snapshotted at
start and applied from the snapshot copy; live sha is rechecked before
the stack apply and after the run. Positive-present means the patch
exists at start AND its header carries the audit verdict token
"POSITIVE part of this patch = UiApp only" (UiApp positive, XhciDxe
negative per patch header / CX harness). Otherwise xhci is PENDING:
excluded from stack and from expected v9-script content.

Part (a) merged5 / clean-fail:
  Always: run scripts/fd-build-windows9.sh with MERGED5_DSDT pointing at
  a missing file under tmp/phase-fd9prep/ (30s timeout guard); assert
  exit == 1 and output names MERGED5_DSDT, the missing path, the merge5
  hint, and the fd-build-windows8.sh FD8 fallback hint. When merged5 is
  present: iasl-compile the snapshot (0 errors / 0 warnings gate) and
  run scripts/check-acpi.py on the snapshot (SUMMARY parsed required;
  validator exit recorded only, FD8 pattern).

Part (b) minimal mirror stack apply (exact fd-build-windows9.sh order):
  windows-acpi -> mu-sister-sync -> fv-trim -> moorea-fixed-acpi ->
  memmap-msa -> memmap-fwregions -> memmap-reserved -> memmap-reserved2
  -> gic-timer-fix (fatal; fuzz 1 expected after mu-sync removed its
  FALSE anchor line) -> memmap-modem (non-fatal in script) ->
  xhci-input (last Mu patch, only if present-positive).
  Touched files derived from +++ headers; copies from pristine Mu tree
  into tmp/phase-fd9prep/ mirror. Assert every stack patch rc=0, no
  .rej,moorea-fixed AML inputs intact, DisplayReEnablerDxe INF in
  patched DXE.inc + APRIORI.inc, UiApp INF/DSC iff xhci included,
  PCD asserts: a71.dsc cites BootTimeOut|3 + LargeAddressLoad|TRUE and
  has no active |0 / |FALSE override; effective Boot=3 (SiliciumPkg
  .dsc.inc) Large=TRUE (MdeModulePkg.dec); Virt=19/Hyp=16 in a71.dsc,
  effective Virt=19 Hyp=16 Sec=17 Intr=18; descriptors == 89.
  --seed flips PcdPlatformBootTimeOut|3 -> |0 in the tmp mirror a71.dsc
  copy before the PCD asserts: harness must FAIL (exit 1).

Part (c) FD8 regression:
  sha256 of scripts/fd-build-windows8.sh before/after (assert equal);
  assert v9 script differs from v8 and contains MERGED5_DSDT, default
  merged5 path, a71pkg-mu-sister-sync.patch, a71pkg-fv-trim.patch,
  patch vars, Boot/Large/Virt/Hyp grep asserts, stack order indices
  (windows < mu < fv-trim, reserved2 < gic < modem < xhci iff included),
  output SILICIUM_UEFI-windows9.fd (not windows8.fd); bash -n v8 and v9.
  merged6 snapshot rule: acpi/merged6/a71-merged6.dsl absent at
  script-write time -> v9 must NOT reference a merged6 default path.

Mu source resolution (values never printed, as test-fd8-stack.py):
  --mu-src arg, else env MU_SILICIUM_SRC, else config/a71.env
  MU_SILICIUM_SRC, else default /home/signalss/a71/uefi.
Merged5 resolution mirrors fd-build-windows9.sh:
  --merged5-dsl arg, else env MERGED5_DSDT, else config/a71.env
  MERGED5_DSDT, else default acpi/merged5/a71-merged5.dsl.

Scratch only under tmp/phase-fd9prep/ (refuses other --workdir).
Mirror removed at end unless --keep-workdir.

Exit: 0 PASS, 1 FAIL (assert), 2 BLOCKED (missing tool/input).
MODE lines printed at start and in RESULT.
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
SCRATCH_BASE = ROOT / "tmp/phase-fd9prep"
DEFAULT_MERGED5 = ROOT / "acpi/merged5/a71-merged5.dsl"
MERGED6_DSL = ROOT / "acpi/merged6/a71-merged6.dsl"
V8_SCRIPT = ROOT / "scripts/fd-build-windows8.sh"
V9_SCRIPT = ROOT / "scripts/fd-build-windows9.sh"
CHECKER = ROOT / "scripts/check-acpi.py"
MOOREA_FIXED_DIR = ROOT / "acpi/moorea-fixed"
DEFAULT_MU_SRC = Path("/home/signalss/a71/uefi")

PATCH_WIN = ROOT / "patches/a71pkg-windows-acpi.patch"
PATCH_MU = ROOT / "patches/a71pkg-mu-sister-sync.patch"
PATCH_FVTRIM = ROOT / "patches/a71pkg-fv-trim.patch"
PATCH_MOOREA = ROOT / "patches/a71pkg-moorea-fixed-acpi.patch"
PATCH_MSA = ROOT / "patches/a71pkg-memmap-msa.patch"
PATCH_FW = ROOT / "patches/a71pkg-memmap-fwregions.patch"
PATCH_RES = ROOT / "patches/a71pkg-memmap-reserved.patch"
PATCH_RES2 = ROOT / "patches/a71pkg-memmap-reserved2.patch"
PATCH_GIC = ROOT / "patches/a71pkg-gic-timer-fix.patch"
PATCH_MODEM = ROOT / "patches/a71pkg-memmap-modem.patch"
PATCH_XHCI = ROOT / "patches/a71pkg-xhci-input.patch"
XHCI_VERDICT_TOKEN = "POSITIVE part of this patch = UiApp only"


def build_stack(xhci_patch_path):
    """FD9 stack in fd-build-windows9.sh order: (label, patch, fatal)."""
    stack = [
        ("windows-acpi", PATCH_WIN, True),
        ("mu-sister-sync", PATCH_MU, True),
        ("fv-trim", PATCH_FVTRIM, True),
        ("moorea-fixed-acpi", PATCH_MOOREA, True),
        ("memmap-msa", PATCH_MSA, True),
        ("memmap-fwregions", PATCH_FW, True),
        ("memmap-reserved", PATCH_RES, True),
        ("memmap-reserved2", PATCH_RES2, True),
        ("gic-timer-fix", PATCH_GIC, True),
        ("memmap-modem", PATCH_MODEM, False),
    ]
    if xhci_patch_path is not None:
        stack.append(("xhci-input", xhci_patch_path, True))
    return stack


FD3_MOOREA_SIZES = {"APIC": 724, "DBG2": 348, "FACP": 276, "FACS": 64,
                    "GTDT": 156, "IORT": 1921, "PPTT": 414}
ACPI_INF_REL = "Silicium-ACPI/Platforms/Samsung/a71/AcpiTables.inf"
DSC_REL = "Platforms/Samsung/a71Pkg/a71.dsc"
FDF_REL = "Platforms/Samsung/a71Pkg/a71.fdf"
DXE_REL = "Platforms/Samsung/a71Pkg/Include/DXE.inc"
APRIORI_REL = "Platforms/Samsung/a71Pkg/Include/APRIORI.inc"
SILICIUM_DSC_REL = "Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc"
MEMMAP_C_REL = "Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c"
# Parse-only context (not patch-touched unless noted): effective-PCD chain.
CONTEXT = [
    "Silicon/Qualcomm/MooreaPkg/MooreaPkg.dsc.inc",  # Sec=17/Intr=18 overrides
    "Mu_Basecore/ArmPkg/ArmPkg.dec",                  # Virt=27/Hyp=26 defaults
    SILICIUM_DSC_REL,                                 # BootTimeOut|3 default (xhci-touched)
    "Mu_Basecore/MdeModulePkg/MdeModulePkg.dec",      # LargeAddressLoad|TRUE default
]
EXPECT_PCD = {"PcdArmArchTimerSecIntrNum": 17, "PcdArmArchTimerIntrNum": 18,
              "PcdArmArchTimerVirtIntrNum": 19, "PcdArmArchTimerHypIntrNum": 16}
DESC_RE = re.compile(  # same descriptor shape as scripts/test-fd8-stack.py
    r'\{\s*"([^"]+)"\s*,\s*(0x[0-9a-fA-F]+)\s*,\s*(0x[0-9a-fA-F]+)\s*,'
    r'\s*(\w+)\s*,\s*(\w+)\s*,\s*(\w+)\s*,\s*(\w+)\s*,\s*(\w+)\s*\}')

fails = []
blocked = False
cleanfail_verified = [False]
# Set in main: xhci snapshot path (or None), live sha at start, included flag.
XHCI = {"snapshot": None, "live_sha_start": None, "included": False, "mode": "xhci-pending"}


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
    """Return (path, source-label), mirroring fd-build-windows9.sh."""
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


def snapshot_xhci(work):
    """Decide xhci mode at start; snapshot patch bytes if present-positive."""
    XHCI["snapshot"] = None
    XHCI["live_sha_start"] = None
    XHCI["included"] = False
    XHCI["mode"] = "xhci-pending"
    if not PATCH_XHCI.is_file():
        print(f"xhci: patch absent at harness start ({PATCH_XHCI}) -> PENDING")
        return
    data = PATCH_XHCI.read_bytes()
    XHCI["live_sha_start"] = sha256(data)
    text = data.decode(errors="ignore")
    positive = XHCI_VERDICT_TOKEN in text
    print(f"xhci: patch present size={len(data)} sha256={XHCI['live_sha_start']} "
          f"verdict-positive-token={'yes' if positive else 'no'}")
    if not positive:
        print("xhci: audit verdict token absent -> PENDING (not included in v9 stack)")
        return
    snap = work / "xhci-input-snapshot.patch"
    snap.write_bytes(data)
    XHCI["snapshot"] = snap
    XHCI["included"] = True
    XHCI["mode"] = "xhci-present-positive"
    print(f"xhci snapshot: {snap} sha256={sha256_file(snap)} "
          f"{'matches live read' if sha256_file(snap) == XHCI['live_sha_start'] else 'MISMATCH vs live read'}")


# ---------------- Part (a): clean-fail probe + merged5 compile/validate

def run_cleanfail_probe(label, env_extra, missing_path):
    """Assert v9 script exits 1 naming the path. Returns True iff all pass."""
    before = len(fails)
    env = dict(os.environ)
    env.pop("MERGED5_DSDT", None)
    env.update(env_extra)
    env["FD9_SCRATCH"] = str(SCRATCH_BASE / "build-probe")
    try:
        r = subprocess.run(["bash", str(V9_SCRIPT)], cwd=str(ROOT), env=env,
                           capture_output=True, text=True, timeout=30)
        out = r.stdout + r.stderr
        rc = r.returncode
    except subprocess.TimeoutExpired:
        check(f"{label}: script exits promptly (30s)", False, "timeout")
        return False
    tail = " | ".join(out.strip().splitlines()[-3:])
    print(f"PROBE {label} exit={rc} out_tail={tail!r}")
    check(f"{label}: exit == 1", rc == 1, f"exit={rc}")
    check(f"{label}: message names MERGED5_DSDT", "MERGED5_DSDT" in out)
    check(f"{label}: message names missing path", str(missing_path) in out,
          f"want substring {missing_path}")
    check(f"{label}: message hints merge5 lane", "merge5" in out)
    check(f"{label}: message hints FD8 fallback (fd-build-windows8.sh)",
          "fd-build-windows8.sh" in out)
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
        snapshot = Path(args.workdir) / "merged5-snapshot.dsl"
        snapshot.write_bytes(data)
        print(f"merged5 snapshot: {snapshot} sha256={sha256_file(snapshot)} "
              f"{'matches live read' if sha256_file(snapshot) == snap_sha else 'MISMATCH vs live read'}")
    else:
        print("merged5: absent at harness runtime (MODE=merged5-absent)")

    missing = SCRATCH_BASE / "probe-missing-merged5.dsl"
    if missing.exists():
        missing.unlink()
    ok_probe = run_cleanfail_probe("clean-fail(explicit-missing)",
                                   {"MERGED5_DSDT": str(missing)}, missing)
    cleanfail_verified[0] = cleanfail_verified[0] or ok_probe

    if not present:
        if merged5.resolve() == DEFAULT_MERGED5.resolve():
            ok_probe2 = run_cleanfail_probe("clean-fail(default-env)", {}, DEFAULT_MERGED5)
            cleanfail_verified[0] = cleanfail_verified[0] and ok_probe2
        else:
            print("PROBE clean-fail(default-env): skipped (resolved merged5 path != "
                  "default; unset env would test the real default path, explicit probe covers it)")
        print("iasl/validator on merged5: skipped (absent)")
        return present

    live_before = sha256_file(merged5)
    print(f"merged5 recheck before compile: live sha256={live_before} snapshot={snap_sha} "
          f"{'unchanged' if live_before == snap_sha else 'CHANGED (results apply to snapshot bytes)'}")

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
    print(f"IASL merged5: remarks={remarks} (recorded; FD8 merged5 was 0/0/95)")
    if aml.is_file():
        data = aml.read_bytes()
        print(f"IASL merged5: DSDT.aml size={len(data)} sha256={sha256(data)} "
              f"(FD8 DSDT from merged5 was 15498 B sha256 99ba947dcae27e08d530cfeadd4c98036ffb0cfb5fa9c932f02b66869e2e9e37)")
    else:
        check("iasl merged5: DSDT.aml produced", False, f"missing {aml}")

    if args.skip_validator:
        print("VALIDATOR: skipped (--skip-validator)")
        return present
    checker = Path(args.checker)
    if not checker.is_file():
        block(f"validator missing: {checker}")
        return present
    checker_sha_before = sha256_file(checker)
    print(f"VALIDATOR checker={checker} sha256={checker_sha_before} (snapshot at validator time; sha+counts only)")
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
              "not a harness failure (see FD9-PLAN.md residuals)")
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
        if pf is None or not Path(pf).is_file():
            continue
        for line in Path(pf).read_text(errors="ignore").splitlines():
            if line.startswith("+++ "):
                rel = line[4:].strip().split("\t")[0]
                if rel.startswith("b/"):
                    rel = rel[2:]
                if rel and rel != "/dev/null" and rel not in out:
                    out.append(rel)
    return out


def apply_one(label, pf, mirror, fatal):
    print(f"PATCH-STEP {label} file={Path(pf).name} fatal={'yes' if fatal else 'no'}")
    if not Path(pf).is_file():
        check(f"patch {label} exists", False, f"missing {pf}")
        return None
    try:
        r = subprocess.run(["patch", "--batch", "-p1", "-d", str(mirror), "-i", str(pf)],
                           capture_output=True, text=True, timeout=60)
    except subprocess.TimeoutExpired:
        check(f"patch {label} applies rc=0", False, "timeout 60s")
        return False
    detail = (r.stdout.strip().replace("\n", "; ")[:220])
    print(f"PATCH {label} exit={r.returncode} out={detail!r} err={r.stderr.strip()[:200]!r}")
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


def active_override_values(text, pcd_name):
    """Values from non-comment lines setting pcd_name (a71.dsc active check)."""
    vals = []
    for i, line in enumerate(text.splitlines(), 1):
        s = line.strip()
        if s.startswith("#"):
            continue
        m = re.search(r'\b' + re.escape(pcd_name) + r'\|([^\s|#]+)', s)
        if m:
            vals.append((m.group(1), i))
    return vals


def check_pcds_and_descriptors(mirror):
    print("--- PCD + descriptor asserts (mirrored tree) ---")
    dsc_path = mirror / DSC_REL
    dtxt = dsc_path.read_text(errors="replace") if dsc_path.is_file() else ""
    # Mu sister sync: a71.dsc cites effective tokens, no active bad override.
    check("a71.dsc cites PcdPlatformBootTimeOut|3 (effective 3)",
          "PcdPlatformBootTimeOut|3" in dtxt)
    check("a71.dsc cites PcdImageLargeAddressLoad|TRUE (effective TRUE)",
          "PcdImageLargeAddressLoad|TRUE" in dtxt)
    boot_active = active_override_values(dtxt, "PcdPlatformBootTimeOut")
    large_active = active_override_values(dtxt, "PcdImageLargeAddressLoad")
    check("a71.dsc: no active PcdPlatformBootTimeOut|0 override",
          all(v != "0" for v, _ in boot_active), f"active={boot_active!r}")
    check("a71.dsc: no active PcdImageLargeAddressLoad|FALSE override",
          all(v.upper() != "FALSE" for v, _ in large_active), f"active={large_active!r}")
    check("a71.dsc: no active Boot/Large override at all (inherit sister defaults)",
          not boot_active and not large_active,
          f"boot={boot_active!r} large={large_active!r}")
    # Effective inherited defaults (copied tree context files).
    sil = mirror / SILICIUM_DSC_REL
    if sil.is_file():
        sv = parse_overrides(sil.read_text(errors="replace")).get("PcdPlatformBootTimeOut")
        check("effective PcdPlatformBootTimeOut == 3 (SiliciumPkg.dsc.inc)",
              bool(sv) and sv[0] == "3", f"got={sv!r}")
    else:
        check("SiliciumPkg.dsc.inc present in mirror", False, f"missing {sil}")
    decp = mirror / "Mu_Basecore/MdeModulePkg/MdeModulePkg.dec"
    if decp.is_file():
        dv = parse_dec_defaults(decp.read_text(errors="replace")).get("PcdImageLargeAddressLoad")
        check("effective PcdImageLargeAddressLoad == TRUE (MdeModulePkg.dec)",
              bool(dv) and dv[0].upper() == "TRUE", f"got={dv!r}")
    else:
        check("MdeModulePkg.dec present in mirror", False, f"missing {decp}")
    # a71.dsc itself must set Virt/Hyp (not merely inherited defaults).
    a71 = parse_overrides(dtxt) if dtxt else {}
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
    # Recheck live xhci patch before stack apply (snapshot semantics).
    if XHCI["live_sha_start"] is not None:
        live_now = sha256_file(PATCH_XHCI)
        print(f"xhci recheck before stack: live sha256={live_now} start={XHCI['live_sha_start']} "
              f"{'unchanged' if live_now == XHCI['live_sha_start'] else 'CHANGED (applying snapshot bytes)'}")
    stack = build_stack(XHCI["snapshot"] if XHCI["included"] else None)
    print("STACK order: " + " -> ".join(
        f"{label}{'' if fatal else ' (non-fatal attempt)'}" for label, _, fatal in stack))
    print("STACK note: mu-sister-sync right after windows-acpi (a71.dsc disjoint hunks); "
          "fv-trim next (disjoint Inc files); gic after reserved2 (fuzz 1 expected after mu-sync); "
          "xhci-input last Mu patch iff present-positive (fv-trim -> xhci holds)")

    for _, pf, _ in stack:
        if not Path(pf).is_file():
            check(f"stack patch present {Path(pf).name}", False, f"missing {pf}")

    mirror = Path(args.workdir) / "mirror"
    mirror.mkdir(parents=True, exist_ok=True)
    touched = touched_files([pf for _, pf, _ in stack])
    print(f"TOUCHED files ({len(touched)}): {touched}")
    for rel in touched:
        src = mu_src / rel
        dest = mirror / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        if src.is_file():
            shutil.copy2(src, dest)
            print(f"COPY {rel} sha256={sha256_file(dest)[:16]}... (from Mu src, label={mu_label})")
        else:
            print(f"ABSENT-IN-SRC {rel} (parent dir prepared; patch must create it)")
    for rel in CONTEXT:
        if rel in touched:
            continue
        src = mu_src / rel
        dest = mirror / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        if src.is_file():
            shutil.copy2(src, dest)
            print(f"COPY-CONTEXT {rel} sha256={sha256_file(dest)[:16]}... (parse-only PCD chain)")
        else:
            print(f"ABSENT-IN-SRC-CONTEXT {rel}")

    rcs = {}
    for label, pf, fatal in stack:
        ok = apply_one(label, pf, mirror, fatal=fatal)
        rcs[label] = ok
    print("STACK rc summary: " + ", ".join(f"{label}={'0' if ok else 'FAIL'}" for label, ok in rcs.items()))

    rejs = [str(p.relative_to(mirror)) for p in mirror.rglob("*")
            if p.is_file() and p.name.endswith(".rej")]
    origs = [str(p.relative_to(mirror)) for p in mirror.rglob("*")
             if p.is_file() and p.name.endswith(".orig")]
    print(f"LEFTOVERS .rej={rejs} .orig={origs}")
    check("no .rej leftovers in mirror", not rejs, f"{rejs}" if rejs else "")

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

    # fv-trim packaging asserts on patched tmp copies.
    dxe_p, apr_p = mirror / DXE_REL, mirror / APRIORI_REL
    dxe_t = dxe_p.read_text(errors="ignore") if dxe_p.is_file() else ""
    apr_t = apr_p.read_text(errors="ignore") if apr_p.is_file() else ""
    check("DXE.inc: DisplayReEnablerDxe INF present (fv-trim)",
          "INF QcomPkg/Drivers/DisplayReEnablerDxe/DisplayReEnablerDxe.inf" in dxe_t)
    check("APRIORI.inc: DisplayReEnablerDxe INF present (fv-trim)",
          "INF QcomPkg/Drivers/DisplayReEnablerDxe/DisplayReEnablerDxe.inf" in apr_t)
    if XHCI["included"]:
        check("DXE.inc: UiApp INF present (xhci-input positive part)",
              "INF MdeModulePkg/Application/UiApp/UiApp.inf" in dxe_t)
        check("APRIORI.inc: UiApp absent (APPLICATION, BootManagerMenuApp precedent)",
              "UiApp.inf" not in apr_t)
        sil_p = mirror / SILICIUM_DSC_REL
        sil_t = sil_p.read_text(errors="ignore") if sil_p.is_file() else ""
        check("SiliciumPkg.dsc.inc: UiApp DSC component present (xhci-input)",
              "MdeModulePkg/Application/UiApp/UiApp.inf" in sil_t)
    else:
        print("xhci pending: UiApp asserts skipped (patch not in stack)")

    if args.seed:
        # Seed: flip BootTimeOut assert token in tmp mirror dsc copy.
        sp = mirror / DSC_REL
        if sp.is_file():
            st = sp.read_text(errors="replace")
            n = st.count("PcdPlatformBootTimeOut|3")
            sp.write_text(st.replace("PcdPlatformBootTimeOut|3", "PcdPlatformBootTimeOut|0"))
            print(f"SEED applied: flipped PcdPlatformBootTimeOut|3 -> |0 x{n} in tmp mirror a71.dsc "
                  f"(BootTimeOut assert must FAIL)")

    check_pcds_and_descriptors(mirror)

    if XHCI["live_sha_start"] is not None:
        live_after = sha256_file(PATCH_XHCI)
        print(f"xhci live sha256 after stack={live_after} start={XHCI['live_sha_start']} "
              f"{'unchanged during run' if live_after == XHCI['live_sha_start'] else 'CHANGED during run (results apply to snapshot bytes)'}")


# ---------------- Part (c): FD8 regression

def check_regression(v8_sha_before):
    print("--- FD8 regression part (c) ---")
    v8_sha_after = sha256_file(V8_SCRIPT)
    print(f"v8 script sha256 before={v8_sha_before}")
    print(f"v8 script sha256 after ={v8_sha_after}")
    check("v8 script unchanged", v8_sha_before is not None and v8_sha_before == v8_sha_after)
    v9 = V9_SCRIPT.read_bytes() if V9_SCRIPT.is_file() else b""
    v8prev = V8_SCRIPT.read_bytes() if V8_SCRIPT.is_file() else b""
    print(f"v9 script sha256={sha256(v9) if v9 else None} size={len(v9)}")
    check("fd-build-windows9.sh exists", bool(v9))
    check("fd-build-windows9.sh differs from v8 script", bool(v9) and v9 != v8prev)
    check("fd-build-windows9.sh contains MERGED5_DSDT", b"MERGED5_DSDT" in v9)
    check("fd-build-windows9.sh contains default merged5 path",
          b"acpi/merged5/a71-merged5.dsl" in v9)
    check("fd-build-windows9.sh contains a71pkg-mu-sister-sync.patch",
          b"a71pkg-mu-sister-sync.patch" in v9)
    check("fd-build-windows9.sh contains a71pkg-fv-trim.patch",
          b"a71pkg-fv-trim.patch" in v9)
    check("fd-build-windows9.sh contains PATCH_MU", b"PATCH_MU" in v9)
    check("fd-build-windows9.sh contains PATCH_FVTRIM", b"PATCH_FVTRIM" in v9)
    check("fd-build-windows9.sh contains BootTimeOut|3 grep assert",
          b"PcdPlatformBootTimeOut|3" in v9)
    check("fd-build-windows9.sh contains LargeAddressLoad|TRUE grep assert",
          b"PcdImageLargeAddressLoad|TRUE" in v9)
    check("fd-build-windows9.sh contains gic Virt grep assert",
          b"PcdArmArchTimerVirtIntrNum|19" in v9)
    check("fd-build-windows9.sh contains gic Hyp grep assert",
          b"PcdArmArchTimerHypIntrNum|16" in v9)
    check("fd-build-windows9.sh output is windows9.fd",
          b"SILICIUM_UEFI-windows9.fd" in v9)
    check("fd-build-windows9.sh does not output windows8.fd",
          b'SILICIUM_UEFI-windows8.fd"' not in v9)
    merged6_absent = not MERGED6_DSL.is_file()
    has_merged6_default = b"acpi/merged6/a71-merged6.dsl" in v9
    print(f"merged6 snapshot: DSL file exists={MERGED6_DSL.is_file()} v9 has merged6 default={has_merged6_default}")
    if merged6_absent:
        check("v9 has no merged6 default (merged6 absent at script-write snapshot)",
              not has_merged6_default)
    txt = v9.decode(errors="ignore")
    i_win = txt.find('apply_patch windows-acpi')
    i_mu = txt.find('apply_patch mu-sister-sync')
    i_fv = txt.find('apply_patch fv-trim')
    i_moor = txt.find('apply_patch moorea-fixed-acpi')
    i_res2 = txt.find('apply_patch memmap-reserved2')
    i_gic = txt.find('apply_patch gic-timer-fix')
    i_modem = txt.find('apply_patch memmap-modem')
    i_xhci = txt.find('apply_patch xhci-input')
    print(f"v9 apply indices: windows={i_win} mu={i_mu} fv={i_fv} moorea={i_moor} "
          f"reserved2={i_res2} gic={i_gic} modem={i_modem} xhci={i_xhci}")
    check("v9 script order: windows-acpi < mu-sister-sync < fv-trim < moorea-fixed-acpi",
          0 <= i_win < i_mu < i_fv < i_moor)
    check("v9 script order: reserved2 -> gic -> modem-attempt",
          0 <= i_res2 < i_gic < i_modem)
    if XHCI["included"]:
        check("v9 script contains a71pkg-xhci-input.patch (present-positive)",
              b"a71pkg-xhci-input.patch" in v9)
        check("v9 script contains PATCH_XHCI", b"PATCH_XHCI" in v9)
        check("v9 script order: xhci-input last (after modem-attempt)",
              0 <= i_modem < i_xhci)
    else:
        print("PENDING: a71pkg-xhci-input.patch not present-positive at harness start; "
              "v9 script must not apply it (see FD9-PLAN.md PENDING list)")
        check("v9 script does not apply xhci-input (pending mode)", i_xhci < 0)
    check("v9 script: mu-sister-sync apply is fatal on a71.dsc",
          'apply_patch mu-sister-sync "$PATCH_MU" "Platforms/Samsung/a71Pkg/a71.dsc" fatal' in txt)
    check("v9 script: fv-trim apply is fatal on DXE.inc",
          'apply_patch fv-trim "$PATCH_FVTRIM" "Platforms/Samsung/a71Pkg/Include/DXE.inc" fatal' in txt)
    for p in (V8_SCRIPT, V9_SCRIPT):
        if not p.is_file():
            check(f"bash -n {p.name}", False, f"missing {p}")
            continue
        r = subprocess.run(["bash", "-n", str(p)], capture_output=True, text=True, timeout=30)
        check(f"bash -n {p.name}", r.returncode == 0, r.stderr.strip()[:200])


V8_BEFORE = [None]


def main():
    V8_BEFORE[0] = sha256_file(V8_SCRIPT)
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--merged5-dsl", default="",
                    help="merged5 DSL (default: env MERGED5_DSDT, else config, else acpi/merged5/a71-merged5.dsl)")
    ap.add_argument("--mu-src", default="",
                    help="Mu source tree (default: env MU_SILICIUM_SRC, else config, else /home/signalss/a71/uefi)")
    ap.add_argument("--checker", default=str(CHECKER), help="validator script")
    ap.add_argument("--workdir", default=str(SCRATCH_BASE / "stack-harness"),
                    help="scratch mirror dir (must be under tmp/phase-fd9prep/)")
    ap.add_argument("--skip-validator", action="store_true")
    ap.add_argument("--seed", action="store_true",
                    help="flip BootTimeOut|3 -> |0 in tmp mirror a71.dsc (must FAIL)")
    ap.add_argument("--keep-workdir", action="store_true", help="keep mirror (default: remove at end)")
    args = ap.parse_args()

    work = Path(args.workdir)
    if not work.is_absolute():
        work = ROOT / work
    args.workdir = str(work)
    print(f"FD9 stack dry-run start {datetime.now(timezone.utc).isoformat()}")
    print(f"v8 script sha256 (start)={sha256_file(V8_SCRIPT)}")
    print(f"v9 script sha256 (start)={sha256_file(V9_SCRIPT)}")
    merged5, merged5_label = resolve_merged5(args.merged5_dsl)
    args._merged5_label = merged5_label
    mode = "merged5-present" if merged5.is_file() else "merged5-absent"
    if not under_scratch(work):
        print(f"RESULT: BLOCKED MODE={mode} MODE_XHCI=unknown clean-fail=unverified (workdir outside tmp/phase-fd9prep/: {work})")
        return 2
    if work.exists():
        shutil.rmtree(work)
    work.mkdir(parents=True, exist_ok=True)
    snapshot_xhci(work)
    print(f"MODE={mode} (merged5 source: {merged5_label})")
    print(f"MODE_XHCI={XHCI['mode']}")

    mu_src, mu_label = resolve_mu_src(args.mu_src)
    print(f"mu-src source: {mu_label} (a71.dsc locatable: "
          f"{'yes' if (mu_src / DSC_REL).is_file() else 'no'})")

    present = False
    try:
        print("--- merged5 / clean-fail part (a) ---")
        present = check_merged5(args, merged5)
        mode = "merged5-present" if present else "merged5-absent"
        check_stack(args, mu_src, mu_label)
    finally:
        check_regression(V8_BEFORE[0])
        if not args.keep_workdir and work.exists():
            shutil.rmtree(work)
            print(f"cleaned scratch {work}")
        elif args.keep_workdir:
            print(f"kept scratch {work} (--keep-workdir)")

    cf = "verified" if cleanfail_verified[0] and not any("clean-fail" in f for f in fails) else "unverified"
    if fails:
        print(f"RESULT: FAIL MODE={mode} MODE_XHCI={XHCI['mode']} clean-fail={cf} ({len(fails)} failed: {', '.join(fails)})")
        return 1
    if blocked:
        print(f"RESULT: BLOCKED MODE={mode} MODE_XHCI={XHCI['mode']} clean-fail={cf} (no assert failures, but a tool/input was missing)")
        return 2
    print(f"RESULT: PASS MODE={mode} MODE_XHCI={XHCI['mode']} clean-fail={cf}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
