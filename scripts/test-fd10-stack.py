#!/usr/bin/env python3
"""FD10 stack dry-run (no full EDK2 build), stdlib only.

Modes fixed at harness start (snapshot + recheck semantics):
  MODE_MERGED6=merged6-present|merged6-absent
  MODE_MERGED7=merged7-present|merged7-absent
  MODE_DG=dg-inert-drop-fvtrim-fix|dg-pending-excluded|dg-needed-keep-fvtrim
  MODE_DE=de-absent-no-reclaim|de-positive-reclaim-included|de-negative-excluded|de-present-not-positive-excluded
  MODE_MU=mu-sister-sync-canonical|perfect-mu-canonical
  MODE_XHCI=xhci-present-positive|xhci-pending
Mu adjudication rule (harness-derived): compare the two patches' hunk-body
removed lines. perfect-mu is canonical ONLY if its removed set is a strict
superset of mu-sister-sync's; otherwise the FD9-proven mu-sister-sync wins
(non-superset overlap, identical PCD outcome). DG: INERT/HARMFUL verdict
drops the DisplayReEnabler hunk (fv-trim-fix if delivered, else excluded =
dg-pending-excluded); NEEDED keeps fv-trim. DE: a present-positive
a71pkg-fv-reclaim.patch is included after the fv slot; otherwise excluded.
Resolved DSDT DSL bytes are snapshotted and rechecked (sha256) before
compile and after the validator run.

Part (a): clean-fail probe of scripts/fd-build-windows10.sh with
MERGED6_DSDT pointing at a missing file under tmp/phase-fd10prep/
(MERGED7_DSDT cleared) -> exit 1 naming MERGED6_DSDT, path, merge6 hint,
fd-build-windows9.sh fallback. Plus iasl 0/0 on the snapshot and a
check-acpi.py validator run (counts recorded only).

Part (b): minimal mirror stack apply on tmp copies in EXACT v10 order
(windows-acpi -> canonical Mu -> fv slot -> [fv-reclaim] ->
moorea-fixed-acpi -> memmap-msa -> memmap-fwregions -> memmap-reserved ->
memmap-reserved2 -> gic-timer-fix -> memmap-modem (non-fatal) ->
xhci-input iff present-positive). Asserts rc=0 each, no .rej, PCDs
BootTimeOut=3/LargeAddressLoad=TRUE (effective, no active bad overrides),
Virt=19/Hyp=16 (a71.dsc + effective Sec=17/Intr=18), descriptors == 89,
DisplayReEnabler INF present IFF DG-needed (inverted otherwise),
UiApp iff xhci included.

Part (c): v9 script sha unchanged (snapshot bf58209c...); v10 script
contains the canonical patch assignment and excludes the other Mu patch,
the DG/DE patches per MODE; stack order indices; bash -n v9+v10.
--seed swaps the canonical patch filename for the other Mu patch filename
in a tmp copy of the v10 script -> regression asserts must FAIL.

Mu source: --mu-src, else env MU_SILICIUM_SRC, else config/a71.env, else
/home/signalss/a71/uefi (value never printed, fd9 pattern).
DSDT resolution mirrors fd-build-windows10.sh: --dsdt, else MERGED7_DSDT
(env/config), else MERGED6_DSDT (env/config), else acpi/merged6 DSL.
Scratch only under tmp/phase-fd10prep/. Exit 0 PASS, 1 FAIL, 2 BLOCKED.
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
SCRATCH_BASE = ROOT / "tmp/phase-fd10prep"
DEFAULT_MERGED6 = ROOT / "acpi/merged6/a71-merged6.dsl"
MERGED7_DSL = ROOT / "acpi/merged7/a71-merged7.dsl"
V9_SCRIPT = ROOT / "scripts/fd-build-windows9.sh"
V10_SCRIPT = ROOT / "scripts/fd-build-windows10.sh"
V9_SHA_SNAPSHOT = "bf58209c9cf86341f2924c21c264c9e7e8f1a117b838fed25074305b3c7e5c78"
CHECKER = ROOT / "scripts/check-acpi.py"
MOOREA_FIXED_DIR = ROOT / "acpi/moorea-fixed"
DEFAULT_MU_SRC = Path("/home/signalss/a71/uefi")
PATCH_WIN = ROOT / "patches/a71pkg-windows-acpi.patch"
PATCH_MU_SISTER = ROOT / "patches/a71pkg-mu-sister-sync.patch"
PATCH_PERFECT = ROOT / "patches/a71pkg-perfect-mu.patch"
PATCH_FVTRIM = ROOT / "patches/a71pkg-fv-trim.patch"
PATCH_FVTRIMFIX = ROOT / "patches/a71pkg-fv-trim-fix.patch"
PATCH_RECLAIM = ROOT / "patches/a71pkg-fv-reclaim.patch"
PATCH_MOOREA = ROOT / "patches/a71pkg-moorea-fixed-acpi.patch"
PATCH_MSA = ROOT / "patches/a71pkg-memmap-msa.patch"
PATCH_FW = ROOT / "patches/a71pkg-memmap-fwregions.patch"
PATCH_RES = ROOT / "patches/a71pkg-memmap-reserved.patch"
PATCH_RES2 = ROOT / "patches/a71pkg-memmap-reserved2.patch"
PATCH_GIC = ROOT / "patches/a71pkg-gic-timer-fix.patch"
PATCH_MODEM = ROOT / "patches/a71pkg-memmap-modem.patch"
PATCH_HEAP = ROOT / "patches/memmap-heap-fix.patch"
PATCH_XHCI = ROOT / "patches/a71pkg-xhci-input.patch"
DG_AUDIT = ROOT / "acpi/DISPDXE-AUDIT.md"
DE_AUDIT = ROOT / "acpi/FVSIZE-AUDIT.md"
XHCI_VERDICT_TOKEN = "POSITIVE part of this patch = UiApp only"
FD3_MOOREA_SIZES = {"APIC": 724, "DBG2": 348, "FACP": 276, "FACS": 64,
                    "GTDT": 156, "IORT": 1921, "PPTT": 414}
ACPI_INF_REL = "Silicium-ACPI/Platforms/Samsung/a71/AcpiTables.inf"
DSC_REL = "Platforms/Samsung/a71Pkg/a71.dsc"
FDF_REL = "Platforms/Samsung/a71Pkg/a71.fdf"
DXE_REL = "Platforms/Samsung/a71Pkg/Include/DXE.inc"
APRIORI_REL = "Platforms/Samsung/a71Pkg/Include/APRIORI.inc"
SILICIUM_DSC_REL = "Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc"
MEMMAP_C_REL = "Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c"
CONTEXT = ["Silicon/Qualcomm/MooreaPkg/MooreaPkg.dsc.inc",
           "Mu_Basecore/ArmPkg/ArmPkg.dec", SILICIUM_DSC_REL,
           "Mu_Basecore/MdeModulePkg/MdeModulePkg.dec"]
EXPECT_PCD = {"PcdArmArchTimerSecIntrNum": 17, "PcdArmArchTimerIntrNum": 18,
              "PcdArmArchTimerVirtIntrNum": 19, "PcdArmArchTimerHypIntrNum": 16}
DESC_RE = re.compile(r'\{\s*"([^"]+)"\s*,\s*(0x[0-9a-fA-F]+)\s*,\s*(0x[0-9a-fA-F]+)\s*,'
                     r'\s*(\w+)\s*,\s*(\w+)\s*,\s*(\w+)\s*,\s*(\w+)\s*,\s*(\w+)\s*\}')
fails = []
blocked = False
cleanfail_verified = [False]
# MODES filled by snapshot_lanes(): dg, de, merged7, mu_canonical info, xhci.
MODES = {"dg": "dg-pending-excluded", "display_needed": False, "de": "de-absent-no-reclaim",
         "merged7": "merged7-absent", "merged6": "merged6-absent",
         "mu_label": "mu-sister-sync", "mu_patch": PATCH_MU_SISTER,
         "mu_other_label": "perfect-mu", "mu_other_patch": PATCH_PERFECT,
         "mu_mode": "mu-sister-sync-canonical",
         "xhci_snapshot": None, "xhci_live_sha": None, "xhci_included": False,
         "xhci_mode": "xhci-pending"}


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
    if arg:
        return Path(arg), "--mu-src"
    if os.environ.get("MU_SILICIUM_SRC"):
        return Path(os.environ["MU_SILICIUM_SRC"]), "env MU_SILICIUM_SRC"
    cfg = env_from_config("MU_SILICIUM_SRC")
    if cfg:
        return Path(cfg), "config/a71.env MU_SILICIUM_SRC"
    return DEFAULT_MU_SRC, "default /home/signalss/a71/uefi"


def resolve_dsdt(arg):
    """Mirror v10 script: MERGED7_DSDT > MERGED6_DSDT > default merged6."""
    if arg:
        return Path(arg), "--dsdt"
    for key in ("MERGED7_DSDT", "MERGED6_DSDT"):
        v = env_from_config(key)
        if v:
            return Path(v), f"env/config {key}"
    return DEFAULT_MERGED6, "default acpi/merged6/a71-merged6.dsl"


def under_scratch(p):
    try:
        Path(p).resolve().relative_to(SCRATCH_BASE.resolve())
        return True
    except ValueError:
        return False


def hunk_body_lines(patch_path, prefix):
    """Lines with given +/- prefix inside diff hunks (after ---/+++ headers)."""
    if not patch_path.is_file():
        return []
    out, in_hunk = [], False
    for line in patch_path.read_text(errors="ignore").splitlines():
        if line.startswith("@@"):
            in_hunk = True
            continue
        if line.startswith(("--- ", "+++ ")):
            continue
        if in_hunk and line.startswith(prefix):
            out.append(line[1:].strip())
    return out


def snapshot_lanes(work):
    print("--- lane snapshots (start) ---")
    # DG lane.
    dg_text = DG_AUDIT.read_text(errors="ignore") if DG_AUDIT.is_file() else ""
    m = re.search(r"Verdict:\s*([A-Z][A-Z\-]*)", dg_text)
    verdict = m.group(1) if m else "ABSENT"
    print(f"DG: audit sha256={sha256_file(DG_AUDIT)} verdict={verdict} "
          f"fv-trim-fix sha256={sha256_file(PATCH_FVTRIMFIX)} fv-trim sha256={sha256_file(PATCH_FVTRIM)}")
    if verdict == "NEEDED":
        MODES["dg"], MODES["display_needed"] = "dg-needed-keep-fvtrim", True
    elif verdict in ("INERT-BLOAT", "INERT", "HARMFUL") and PATCH_FVTRIMFIX.is_file():
        MODES["dg"], MODES["display_needed"] = "dg-inert-drop-fvtrim-fix", False
    else:
        MODES["dg"], MODES["display_needed"] = "dg-pending-excluded", False
    print(f"MODE_DG={MODES['dg']} display_needed={MODES['display_needed']}")
    # DE lane.
    de_text = DE_AUDIT.read_text(errors="ignore") if DE_AUDIT.is_file() else ""
    reclaim_text = PATCH_RECLAIM.read_text(errors="ignore") if PATCH_RECLAIM.is_file() else ""
    de_negative = bool(re.search(r"Verdict:\s*(NEGATIVE|REJECT)", de_text)) or \
        ("NEGATIVE" in reclaim_text and "zero diff hunks" in reclaim_text)
    de_positive = bool(re.search(r"POSITIVE|reclaim.{0,40}(include|adopt|apply)", de_text, re.I | re.S)) \
        and not de_negative and "@@" in reclaim_text
    print(f"DE: audit sha256={sha256_file(DE_AUDIT)} fv-reclaim sha256={sha256_file(PATCH_RECLAIM)} "
          f"negative={'yes' if de_negative else 'no'} positive-token={'yes' if de_positive else 'no'}")
    if not PATCH_RECLAIM.is_file():
        MODES["de"] = "de-absent-no-reclaim"
    elif de_negative or not de_positive:
        MODES["de"] = "de-negative-excluded" if de_negative else "de-present-not-positive-excluded"
    else:
        MODES["de"] = "de-positive-reclaim-included"
    print(f"MODE_DE={MODES['de']}")
    # merged7 snapshot (note only; resolved DSDT handled in part (a)).
    MODES["merged7"] = "merged7-present" if MERGED7_DSL.is_file() else "merged7-absent"
    print(f"merged7: DSL sha256={sha256_file(MERGED7_DSL)} -> MODE_MERGED7={MODES['merged7']} "
          f"(v10 honors MERGED7_DSDT override when set)")
    MODES["merged6"] = "merged6-present" if DEFAULT_MERGED6.is_file() else "merged6-absent"
    print(f"merged6: default DSL sha256={sha256_file(DEFAULT_MERGED6)} -> MODE_MERGED6={MODES['merged6']}")
    # Mu adjudication: strict-superset rule on hunk removed lines.
    sis_minus = set(hunk_body_lines(PATCH_MU_SISTER, "-"))
    per_minus = set(hunk_body_lines(PATCH_PERFECT, "-"))
    sis_plus_nc = {l for l in hunk_body_lines(PATCH_MU_SISTER, "+") if not l.startswith("#")}
    per_plus_nc = {l for l in hunk_body_lines(PATCH_PERFECT, "+") if not l.startswith("#")}
    strict_super = sis_minus < per_minus
    print(f"MU: sister removed={len(sis_minus)} perfect removed={len(per_minus)} "
          f"identical={sis_minus == per_minus} perfect-strict-superset-removals={strict_super} "
          f"noncomment-added sister={sorted(sis_plus_nc)} perfect={sorted(per_plus_nc)}")
    if strict_super:
        MODES.update(mu_label="perfect-mu", mu_patch=PATCH_PERFECT,
                     mu_other_label="mu-sister-sync", mu_other_patch=PATCH_MU_SISTER,
                     mu_mode="perfect-mu-canonical")
    else:
        MODES.update(mu_label="mu-sister-sync", mu_patch=PATCH_MU_SISTER,
                     mu_other_label="perfect-mu", mu_other_patch=PATCH_PERFECT,
                     mu_mode="mu-sister-sync-canonical")
    print(f"MODE_MU={MODES['mu_mode']} (rule: perfect-mu only if strict superset; else FD9-proven sister)")
    # XHCI snapshot (CX lane, fd9 pattern).
    if PATCH_XHCI.is_file():
        data = PATCH_XHCI.read_bytes()
        MODES["xhci_live_sha"] = sha256(data)
        if XHCI_VERDICT_TOKEN in data.decode(errors="ignore"):
            snap = work / "xhci-input-snapshot.patch"
            snap.write_bytes(data)
            MODES["xhci_snapshot"], MODES["xhci_included"] = snap, True
            MODES["xhci_mode"] = "xhci-present-positive"
    print(f"MODE_XHCI={MODES['xhci_mode']} sha256={MODES['xhci_live_sha']}")


def build_stack():
    stack = [("windows-acpi", PATCH_WIN, True),
             (MODES["mu_label"], MODES["mu_patch"], True)]
    if MODES["dg"] == "dg-inert-drop-fvtrim-fix":
        stack.append(("fv-trim-fix", PATCH_FVTRIMFIX, True))
    elif MODES["display_needed"]:
        stack.append(("fv-trim", PATCH_FVTRIM, True))
    if MODES["de"] == "de-positive-reclaim-included":
        stack.append(("fv-reclaim", PATCH_RECLAIM, True))
    stack += [("moorea-fixed-acpi", PATCH_MOOREA, True),
              ("memmap-msa", PATCH_MSA, True),
              ("memmap-fwregions", PATCH_FW, True),
              ("memmap-reserved", PATCH_RES, True),
              ("memmap-reserved2", PATCH_RES2, True),
              ("gic-timer-fix", PATCH_GIC, True),
              ("memmap-modem", PATCH_MODEM, False),
              ("memmap-heap-fix", PATCH_HEAP, True)]
    if MODES["xhci_included"]:
        stack.append(("xhci-input", MODES["xhci_snapshot"], True))
    return stack


def run_cleanfail_probe(label, missing):
    before = len(fails)
    env = dict(os.environ)
    env.pop("MERGED7_DSDT", None)
    env["MERGED6_DSDT"] = str(missing)
    env["FD10_SCRATCH"] = str(SCRATCH_BASE / "build-probe")
    try:
        r = subprocess.run(["bash", str(V10_SCRIPT)], cwd=str(ROOT), env=env,
                           capture_output=True, text=True, timeout=30)
        out, rc = r.stdout + r.stderr, r.returncode
    except subprocess.TimeoutExpired:
        check(f"{label}: exits promptly", False, "timeout")
        return False
    print(f"PROBE {label} exit={rc} tail={' | '.join(out.strip().splitlines()[-3:])!r}")
    check(f"{label}: exit == 1", rc == 1, f"exit={rc}")
    check(f"{label}: names MERGED6_DSDT", "MERGED6_DSDT" in out)
    check(f"{label}: names missing path", str(missing) in out)
    check(f"{label}: hints merge6 lane", "merge6" in out)
    check(f"{label}: hints FD9 fallback (fd-build-windows9.sh)", "fd-build-windows9.sh" in out)
    return len(fails) == before


def check_dsdt(args, dsdt, dsdt_label):
    present = dsdt.is_file()
    print(f"dsdt: path={dsdt} present={'yes' if present else 'no'} source={dsdt_label}")
    snapshot = snap_sha = None
    if present:
        data = dsdt.read_bytes()
        snap_sha = sha256(data)
        print(f"dsdt: size={len(data)} lines={len(data.decode(errors='ignore').splitlines())} sha256={snap_sha}")
        snapshot = Path(args.workdir) / "dsdt-snapshot.dsl"
        snapshot.write_bytes(data)
        print(f"dsdt snapshot sha256={sha256_file(snapshot)} "
              f"{'matches live' if sha256_file(snapshot) == snap_sha else 'MISMATCH'}")
    missing = SCRATCH_BASE / "probe-missing-merged6.dsl"
    if missing.exists():
        missing.unlink()
    cleanfail_verified[0] = run_cleanfail_probe("clean-fail(explicit-missing)", missing)
    if not present:
        if dsdt.resolve() == DEFAULT_MERGED6.resolve():
            cleanfail_verified[0] = run_cleanfail_probe("clean-fail(default-env)", DEFAULT_MERGED6) \
                and cleanfail_verified[0]
        print("iasl/validator: skipped (DSDT absent)")
        return present
    live_before = sha256_file(dsdt)
    print(f"dsdt recheck before compile: {'unchanged' if live_before == snap_sha else 'CHANGED (snapshot bytes used)'}")
    work = Path(args.workdir)
    if not shutil.which("iasl"):
        block("iasl not on PATH")
        return present
    try:
        r = subprocess.run(["iasl", "-p", str(work / "DSDT"), str(snapshot)],
                           capture_output=True, text=True, timeout=300)
    except subprocess.TimeoutExpired:
        check("iasl dsdt compiles", False, "timeout")
        return present
    out = r.stdout + r.stderr
    m = re.search(r"Compilation successful\.?\s*(\d+) Errors?, (\d+) Warnings?, (\d+) Remarks?", out)
    errs, warns, remarks = (int(x) for x in m.groups()) if m else (
        len(re.findall(r"^Error", out, re.M)), len(re.findall(r"^Warning", out, re.M)),
        len(re.findall(r"^Remark", out, re.M)))
    print(f"IASL dsdt: errors={errs} warnings={warns} remarks={remarks} exit={r.returncode}")
    check("iasl dsdt: 0/0", errs == 0 and warns == 0 and r.returncode == 0,
          f"errors={errs} warnings={warns}")
    aml = work / "DSDT.aml"
    if aml.is_file():
        data = aml.read_bytes()
        print(f"IASL dsdt: DSDT.aml size={len(data)} sha256={sha256(data)} "
              f"(merged6 FD9 DSDT was 15792 B dab10e0d...)")
    else:
        check("iasl dsdt: DSDT.aml produced", False, f"missing {aml}")
    if args.skip_validator:
        print("VALIDATOR: skipped (--skip-validator)")
        return present
    checker = Path(args.checker)
    if not checker.is_file():
        block(f"validator missing: {checker}")
        return present
    csha = sha256_file(checker)
    print(f"VALIDATOR checker sha256={csha} (counts only)")
    try:
        r = subprocess.run([sys.executable, str(checker), str(snapshot)],
                           capture_output=True, text=True, timeout=300, cwd=str(ROOT))
        vout = r.stdout + r.stderr
    except subprocess.TimeoutExpired:
        check("validator dsdt: completes", False, "timeout")
        return present
    sm = re.search(r"SUMMARY pass=(\d+) fail=(\d+) warn=(\d+)", vout)
    rm = re.search(r"^RESULT (PASS|FAIL)$", vout, re.M)
    if sm:
        print(f"VALIDATOR dsdt: exit={r.returncode} pass={sm.group(1)} fail={sm.group(2)} "
              f"warn={sm.group(3)} result={rm.group(1) if rm else '?'} (recorded only)")
    else:
        check("validator dsdt: SUMMARY parsed", False,
              f"exit={r.returncode}; tail {' | '.join(vout.strip().splitlines()[-3:])}")
    print(f"dsdt live sha256 after run={sha256_file(dsdt)} "
          f"{'unchanged during run' if sha256_file(dsdt) == snap_sha else 'CHANGED during run (snapshot bytes)'}")
    return present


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
    try:
        r = subprocess.run(["patch", "--batch", "-p1", "-d", str(mirror), "-i", str(pf)],
                           capture_output=True, text=True, timeout=60)
    except subprocess.TimeoutExpired:
        check(f"patch {label} applies rc=0", False, "timeout")
        return False
    print(f"PATCH {label} exit={r.returncode} out={r.stdout.strip().replace(chr(10), '; ')[:220]!r}")
    check(f"patch {label} applies rc=0", r.returncode == 0, f"exit={r.returncode}")
    if r.returncode != 0 and not fatal:
        memdir = mirror / "Platforms/Samsung/a71Pkg/Library/MemoryMapLib"
        for junk in (memdir.rglob("*") if memdir.is_dir() else []):
            if junk.name.endswith((".rej", ".orig")):
                junk.unlink()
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
    check("a71.dsc cites PcdPlatformBootTimeOut|3 (effective 3)", "PcdPlatformBootTimeOut|3" in dtxt)
    check("a71.dsc cites PcdImageLargeAddressLoad|TRUE (effective TRUE)",
          "PcdImageLargeAddressLoad|TRUE" in dtxt)
    boot_active = active_override_values(dtxt, "PcdPlatformBootTimeOut")
    large_active = active_override_values(dtxt, "PcdImageLargeAddressLoad")
    check("a71.dsc: no active Boot/Large override (inherit sister defaults)",
          not boot_active and not large_active, f"boot={boot_active!r} large={large_active!r}")
    sil = mirror / SILICIUM_DSC_REL
    sv = parse_overrides(sil.read_text(errors="replace")).get("PcdPlatformBootTimeOut") if sil.is_file() else None
    check("effective PcdPlatformBootTimeOut == 3 (SiliciumPkg.dsc.inc)", bool(sv) and sv[0] == "3", f"got={sv!r}")
    decp = mirror / "Mu_Basecore/MdeModulePkg/MdeModulePkg.dec"
    dv = parse_dec_defaults(decp.read_text(errors="replace")).get("PcdImageLargeAddressLoad") if decp.is_file() else None
    check("effective PcdImageLargeAddressLoad == TRUE (MdeModulePkg.dec)",
          bool(dv) and dv[0].upper() == "TRUE", f"got={dv!r}")
    a71 = parse_overrides(dtxt) if dtxt else {}
    for name, exp in (("PcdArmArchTimerVirtIntrNum", 19), ("PcdArmArchTimerHypIntrNum", 16)):
        v = a71.get(name)
        check(f"a71.dsc sets {name} == {exp}", bool(v) and v[0] == str(exp), f"got={v!r}")
    eff, src, chain_ok = {}, {}, True
    for label, rel, parser in (("ArmPkg.dec", CONTEXT[1], parse_dec_defaults),
                               ("MooreaPkg.dsc.inc", CONTEXT[0], parse_overrides),
                               ("a71.dsc", DSC_REL, parse_overrides)):
        p = mirror / rel
        if not p.is_file():
            chain_ok = False
            check(f"PCD chain input {label} present", False, f"missing {rel}")
            continue
        for name, (val, ln) in parser(p.read_text(errors="replace")).items():
            eff[name], src[name] = val, f"{label}:{ln}"
    if chain_ok:
        print("effective PCD sources: " + ", ".join(f"{k}={src.get(k)}" for k in EXPECT_PCD))
        for name, exp in EXPECT_PCD.items():
            try:
                got_i = int(eff.get(name), 0)
            except Exception:
                got_i = None
            check(f"effective {name} == {exp}", got_i == exp, f"got={eff.get(name)!r} from {src.get(name)}")
    memmap_c = mirror / MEMMAP_C_REL
    n_desc = len(DESC_RE.findall(memmap_c.read_text(errors="replace"))) if memmap_c.is_file() else -1
    check("MemoryMapLib descriptor count == 89", n_desc == 89, f"count={n_desc}")


def check_stack(args, mu_src, mu_label):
    print("--- minimal stack apply part (b) ---")
    if MODES["xhci_live_sha"] is not None:
        print(f"xhci recheck before stack: {'unchanged' if sha256_file(PATCH_XHCI) == MODES['xhci_live_sha'] else 'CHANGED (snapshot bytes)'}")
    stack = build_stack()
    print("STACK order: " + " -> ".join(f"{l}{'' if f else ' (non-fatal)'}" for l, _, f in stack))
    for label, pf, _ in stack:
        if not Path(pf).is_file():
            check(f"stack patch present {label}", False, f"missing {pf}")
    mirror = Path(args.workdir) / "mirror"
    mirror.mkdir(parents=True, exist_ok=True)
    touched = touched_files([pf for _, pf, _ in stack])
    print(f"TOUCHED files ({len(touched)}): {touched}")
    for rel in touched + [c for c in CONTEXT if c not in touched]:
        src, dest = mu_src / rel, mirror / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        if src.is_file():
            shutil.copy2(src, dest)
            print(f"COPY {rel} sha256={sha256_file(dest)[:16]}... (label={mu_label})")
        else:
            print(f"ABSENT-IN-SRC {rel}")
    rcs = {}
    for label, pf, fatal in stack:
        rcs[label] = apply_one(label, pf, mirror, fatal=fatal)
    print("STACK rc summary: " + ", ".join(f"{l}={'0' if ok else 'FAIL'}" for l, ok in rcs.items()))
    rejs = [str(p.relative_to(mirror)) for p in mirror.rglob("*") if p.is_file() and p.name.endswith(".rej")]
    print(f"LEFTOVERS .rej={rejs}")
    check("no .rej leftovers in mirror", not rejs)
    for sig, want in sorted(FD3_MOOREA_SIZES.items()):
        p = MOOREA_FIXED_DIR / f"{sig}.aml"
        ok = p.is_file() and p.stat().st_size == want
        check(f"moorea-fixed {sig}.aml present size==FD5", ok,
              f"size={p.stat().st_size if p.is_file() else 'NA'} sha256={sha256_file(p)}")
    inf = mirror / ACPI_INF_REL
    if inf.is_file():
        text = inf.read_text(errors="ignore")
        check("AcpiTables.inf: CSRT dropped", "Moorea/CSRT.aml" not in text)
        check("AcpiTables.inf: MCFG dropped", "Moorea/MCFG.aml" not in text)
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
    # DG inverted assert: DisplayReEnabler INF iff needed.
    dxe_t = (mirror / DXE_REL).read_text(errors="ignore") if (mirror / DXE_REL).is_file() else ""
    apr_t = (mirror / APRIORI_REL).read_text(errors="ignore") if (mirror / APRIORI_REL).is_file() else ""
    inf_tok = "INF QcomPkg/Drivers/DisplayReEnablerDxe/DisplayReEnablerDxe.inf"
    if MODES["display_needed"]:
        check("DXE.inc: DisplayReEnabler INF present (DG-needed)", inf_tok in dxe_t)
        check("APRIORI.inc: DisplayReEnabler INF present (DG-needed)", inf_tok in apr_t)
    else:
        check("DXE.inc: DisplayReEnabler INF ABSENT (DG drop inverted)", inf_tok not in dxe_t)
        check("APRIORI.inc: DisplayReEnabler INF ABSENT (DG drop inverted)", inf_tok not in apr_t)
        if MODES["dg"] == "dg-inert-drop-fvtrim-fix":
            check("DXE.inc: omission comment present (fv-trim-fix)",
                  "DisplayReEnablerDxe intentionally not packaged" in dxe_t)
            check("APRIORI.inc: omission comment present (fv-trim-fix)",
                  "DisplayReEnablerDxe intentionally not packaged" in apr_t)
    memmap_t = (mirror / MEMMAP_C_REL).read_text(errors="ignore") if (mirror / MEMMAP_C_REL).is_file() else ""
    check("MemoryMapLib.c: exact DXE Heap descriptor present (heap-fix)",
          '{"DXE Heap", 0x9A917000' in memmap_t)
    check("MemoryMapLib.c: DXE Heap Upper descriptor absent (heap-fix)",
          '{"DXE Heap Upper"' not in memmap_t)
    if MODES["xhci_included"]:
        check("DXE.inc: UiApp INF present (xhci-input)", "INF MdeModulePkg/Application/UiApp/UiApp.inf" in dxe_t)
        check("APRIORI.inc: UiApp absent (APPLICATION precedent)", "UiApp.inf" not in apr_t)
        sil_t = (mirror / SILICIUM_DSC_REL).read_text(errors="ignore") if (mirror / SILICIUM_DSC_REL).is_file() else ""
        check("SiliciumPkg.dsc.inc: UiApp DSC component present",
              "MdeModulePkg/Application/UiApp/UiApp.inf" in sil_t)
    check_pcds_and_descriptors(mirror)
    if MODES["xhci_live_sha"] is not None:
        print(f"xhci live sha256 after stack={sha256_file(PATCH_XHCI)} "
              f"{'unchanged during run' if sha256_file(PATCH_XHCI) == MODES['xhci_live_sha'] else 'CHANGED (snapshot bytes)'}")
    print(f"DE recheck after stack: reclaim sha256={sha256_file(PATCH_RECLAIM)} mode-at-start={MODES['de']}")
    print(f"merged7 recheck after stack: DSL sha256={sha256_file(MERGED7_DSL)} mode-at-start={MODES['merged7']}")


def script_assertions(txt, tag):
    """v10-script content asserts; tag prefixes labels (seeded copy in seed mode)."""
    canon_name = MODES["mu_patch"].name
    other_name = MODES["mu_other_patch"].name
    check(f"{tag}contains canonical patch {canon_name}", canon_name in txt)
    check(f"{tag}PATCH_MU assignment points at canonical patch",
          re.search(r'PATCH_MU="[^"]*' + re.escape(canon_name) + r'"', txt) is not None)
    check(f"{tag}no assignment of excluded other Mu patch {other_name}",
          re.search(r'PATCH_\w+="[^"]*' + re.escape(other_name) + r'"', txt) is None)
    check(f"{tag}no apply_patch for excluded {MODES['mu_other_label']}",
          f"apply_patch {MODES['mu_other_label']} " not in txt)
    check(f"{tag}contains MERGED6_DSDT", "MERGED6_DSDT" in txt)
    check(f"{tag}contains MERGED7_DSDT override", "MERGED7_DSDT" in txt)
    check(f"{tag}contains default merged6 path", "acpi/merged6/a71-merged6.dsl" in txt)
    check(f"{tag}contains PcdPlatformBootTimeOut|3 grep assert", "PcdPlatformBootTimeOut|3" in txt)
    check(f"{tag}contains PcdImageLargeAddressLoad|TRUE grep assert", "PcdImageLargeAddressLoad|TRUE" in txt)
    check(f"{tag}contains gic Virt grep assert", "PcdArmArchTimerVirtIntrNum|19" in txt)
    check(f"{tag}contains gic Hyp grep assert", "PcdArmArchTimerHypIntrNum|16" in txt)
    check(f"{tag}output is windows10.fd", "SILICIUM_UEFI-windows10.fd" in txt)
    check(f"{tag}does not output windows9.fd", 'SILICIUM_UEFI-windows9.fd"' not in txt)
    # DG per-MODE script asserts (inverted DisplayReEnabler).
    if MODES["dg"] == "dg-inert-drop-fvtrim-fix":
        check(f"{tag}applies fv-trim-fix", "apply_patch fv-trim-fix " in txt)
        check(f"{tag}PATCH_FVTRIMFIX points at a71pkg-fv-trim-fix.patch",
              'PATCH_FVTRIMFIX="$ROOT/patches/a71pkg-fv-trim-fix.patch"' in txt)
        check(f"{tag}does NOT apply original fv-trim", "apply_patch fv-trim " not in txt)
        check(f"{tag}no PATCH_FVTRIM= original assignment",
              re.search(r'PATCH_FVTRIM="', txt) is None)
        check(f"{tag}script asserts DisplayReEnabler absent (DG inverted guard)",
              "DisplayReEnablerDxe INF present in DXE.inc (DG drop violated)" in txt)
    elif MODES["display_needed"]:
        check(f"{tag}applies fv-trim (DG-needed)", "apply_patch fv-trim " in txt)
        check(f"{tag}does not apply fv-trim-fix", "apply_patch fv-trim-fix " not in txt)
    else:
        check(f"{tag}DG pending: no fv-trim apply", "apply_patch fv-trim " not in txt)
        check(f"{tag}DG pending: no fv-trim-fix apply", "apply_patch fv-trim-fix " not in txt)
    # DE per-MODE script asserts.
    if MODES["de"] == "de-positive-reclaim-included":
        check(f"{tag}applies fv-reclaim (DE-positive)", "apply_patch fv-reclaim " in txt)
    else:
        check(f"{tag}does NOT apply fv-reclaim ({MODES['de']})", "apply_patch fv-reclaim " not in txt)
    check(f"{tag}contains memmap-heap-fix.patch", "memmap-heap-fix.patch" in txt)
    check(f"{tag}PATCH_HEAP assignment points at heap-fix patch",
          'PATCH_HEAP="$ROOT/patches/memmap-heap-fix.patch"' in txt)
    if MODES["xhci_included"]:
        check(f"{tag}contains a71pkg-xhci-input.patch", "a71pkg-xhci-input.patch" in txt)
    # Order indices in script text.
    labels = ["windows-acpi", MODES["mu_label"]]
    if MODES["dg"] == "dg-inert-drop-fvtrim-fix":
        labels.append("fv-trim-fix")
    elif MODES["display_needed"]:
        labels.append("fv-trim")
    if MODES["de"] == "de-positive-reclaim-included":
        labels.append("fv-reclaim")
    labels += ["moorea-fixed-acpi", "memmap-reserved2", "gic-timer-fix", "memmap-modem",
               "memmap-heap-fix"]
    if MODES["xhci_included"]:
        labels.append("xhci-input")
    idx = [txt.find(f"apply_patch {l} ") for l in labels]
    print(f"{tag}apply indices: " + ", ".join(f"{l}={i}" for l, i in zip(labels, idx)))
    check(f"{tag}script order windows<mu<fvslot<moorea and res2<gic<modem<xhci-if-any",
          all(i >= 0 for i in idx) and idx == sorted(idx))


def check_regression(args, v9_sha_before):
    print("--- v9 regression part (c) ---")
    v9_after = sha256_file(V9_SCRIPT)
    print(f"v9 script sha256 before={v9_sha_before} after={v9_after} snapshot={V9_SHA_SNAPSHOT}")
    check("v9 script unchanged during harness", v9_sha_before is not None and v9_sha_before == v9_after)
    check("v9 script sha == FD9 snapshot bf58209c...", v9_after == V9_SHA_SNAPSHOT)
    txt = V10_SCRIPT.read_text(errors="ignore") if V10_SCRIPT.is_file() else ""
    print(f"v10 script sha256={sha256_file(V10_SCRIPT)} size={len(txt)}")
    check("fd-build-windows10.sh exists", bool(txt))
    check("fd-build-windows10.sh differs from v9 script", txt != V9_SCRIPT.read_text(errors="ignore"))
    if args.seed:
        seeded = txt.replace(MODES["mu_patch"].name, MODES["mu_other_patch"].name)
        seed_path = Path(args.workdir) / "fd-build-windows10-seeded.sh"
        seed_path.write_text(seeded)
        print(f"SEED: swapped {MODES['mu_patch'].name} -> {MODES['mu_other_patch'].name} "
              f"in tmp copy {seed_path} (canonical asserts must FAIL)")
        script_assertions(seeded, "seeded: ")
    else:
        script_assertions(txt, "")
    for p in (V9_SCRIPT, V10_SCRIPT):
        r = subprocess.run(["bash", "-n", str(p)], capture_output=True, text=True, timeout=30)
        check(f"bash -n {p.name}", r.returncode == 0, r.stderr.strip()[:200])


def mode_suffix():
    return (f"MODE_MERGED6={MODES['merged6']} MODE_MERGED7={MODES['merged7']} "
            f"MODE_DG={MODES['dg']} MODE_DE={MODES['de']} MODE_MU={MODES['mu_mode']} "
            f"MODE_XHCI={MODES['xhci_mode']}")


def main():
    v9_before = sha256_file(V9_SCRIPT)
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--dsdt", "--merged6-dsl", dest="dsdt", default="",
                    help="DSDT DSL (default: MERGED7_DSDT env/config, else MERGED6_DSDT, else merged6)")
    ap.add_argument("--mu-src", default="")
    ap.add_argument("--checker", default=str(CHECKER))
    ap.add_argument("--workdir", default=str(SCRATCH_BASE / "stack-harness"))
    ap.add_argument("--skip-validator", action="store_true")
    ap.add_argument("--seed", action="store_true",
                    help="swap canonical patch filename in tmp v10 copy (must FAIL)")
    ap.add_argument("--keep-workdir", action="store_true")
    args = ap.parse_args()
    work = Path(args.workdir)
    if not work.is_absolute():
        work = ROOT / work
    args.workdir = str(work)
    print(f"FD10 stack dry-run start {datetime.now(timezone.utc).isoformat()}")
    print(f"v9 script sha256 (start)={v9_before}")
    print(f"v10 script sha256 (start)={sha256_file(V10_SCRIPT)}")
    if not under_scratch(work):
        print(f"RESULT: BLOCKED {mode_suffix()} clean-fail=unverified (workdir outside tmp/phase-fd10prep/)")
        return 2
    if work.exists():
        shutil.rmtree(work)
    work.mkdir(parents=True, exist_ok=True)
    snapshot_lanes(work)
    print(f"MODE_LINES {mode_suffix()}")
    dsdt, dsdt_label = resolve_dsdt(args.dsdt)
    mu_src, mu_label = resolve_mu_src(args.mu_src)
    print(f"mu-src source: {mu_label} (a71.dsc locatable: {'yes' if (mu_src / DSC_REL).is_file() else 'no'})")
    try:
        print("--- dsdt / clean-fail part (a) ---")
        check_dsdt(args, dsdt, dsdt_label)
        check_stack(args, mu_src, mu_label)
    finally:
        check_regression(args, v9_before)
        if not args.keep_workdir and work.exists():
            shutil.rmtree(work)
            print(f"cleaned scratch {work}")
        elif args.keep_workdir:
            print(f"kept scratch {work} (--keep-workdir)")
    cf = "verified" if cleanfail_verified[0] and not any("clean-fail" in f for f in fails) else "unverified"
    if fails:
        print(f"RESULT: FAIL {mode_suffix()} clean-fail={cf} ({len(fails)} failed: {', '.join(fails)})")
        return 1
    if blocked:
        print(f"RESULT: BLOCKED {mode_suffix()} clean-fail={cf} (no assert failures, tool/input missing)")
        return 2
    print(f"RESULT: PASS {mode_suffix()} clean-fail={cf}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
