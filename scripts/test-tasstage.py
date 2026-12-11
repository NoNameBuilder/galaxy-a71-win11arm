#!/usr/bin/env python3
"""TASSTAGE harness (stdlib only).

Modes:
  clone   - stacked tree in tmp/phase-tasstage/stacked: INF tokens
            (Class/HardwareID/CatalogFile/no SignMode), .vcxproj
            surface (no TargetName/OutDir override, Inf include,
            sha256 DriverSign, Inf2CatUseLocalTime), merged8 SPK1
            _HID exact match, wim-stage inject package detection,
            stage-drivers parse_hwids invisibility (no drop), plus
            replay pristine -> draft -> mono -> ppc3 -> defaults rc0.
  static  - post-cleanup: same tokens from embedded INF excerpts +
            audit + merged8 DSL + both staging scripts.
  --seed  - flip ACPI\\TAS256X -> ACPI\\TAS256Y in a tmp INF copy;
            binding check must FAIL (exit 1).
"""
import pathlib
import re
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-tasstage"
STACKED = SCRATCH / "stacked"
PRISTINE = SCRATCH / "tas256X_win"
INF_REL = "tas256X_win/tas256X_win.inf"
VCX_REL = "tas256X_win/tas256X_win.vcxproj"
AUDIT_INF_REL = "AudFilter/AudFilter.inf"
AUDIT = ROOT / "acpi/TASSTAGE-AUDIT.md"
DSL = ROOT / "acpi/merged8/a71-merged8.dsl"
STAGE_DRIVERS = ROOT / "scripts/stage-drivers.py"
WIM_STAGE = ROOT / "scripts/wim-stage.py"
PATCHES = ["patches/tas256x-adapt-draft.patch", "patches/tas256x-mono-fix.patch",
           "patches/tas256x-ppc3-fix.patch", "patches/tas256x-defaults-fix.patch"]

# Embedded INF excerpts (verbatim, tas256X_win.inf @f195c26; stack touches no INF)
INF_EXCERPT = "\n".join([
    "Class       = Media",
    "ClassGuid   = {4d36e96c-e325-11ce-bfc1-08002be10318}",
    "CatalogFile = tas256X_win.cat",
    "DriverVer   =",
    "PnpLockdown = 1",
    "tas256X_win.sys  = 1,,",
    "%tas256X_win.DeviceDesc% = tas256X_win_Device, ACPI\\TAS256X",
    "ServiceBinary  = %13%\\tas256X_win.sys",
    "KmdfLibraryVersion = $KMDFVERSION$",
])
AUDINF_EXCERPT = "\n".join([
    "Class       = System",
    "CatalogFile = AudFilter.cat",
    "%AudFilter.DeviceDesc% = AudFilter_Device, ACPI\\AFLT0001",
    "AudFilter.sys  = 1,,",
])

HWID_RE = re.compile(
    r"\b([A-Za-z][A-Za-z0-9_]*)\\((?:VEN_QCOM&DEV_|QCOM)([0-9A-Fa-f]{4})"
    r"(?:&[A-Za-z0-9_]+)*)")

failures = []


def check(name, ok):
    print(("PASS " if ok else "FAIL ") + name)
    if not ok:
        failures.append(name)


def inf_tokens_ok(text):
    return ("Class       = Media" in text
            and "ACPI\\TAS256X" in text
            and "CatalogFile = tas256X_win.cat" in text
            and "tas256X_win.sys  = 1,," in text
            and "ServiceBinary  = %13%\\tas256X_win.sys" in text
            and "PnpLockdown = 1" in text
            and "SignMode" not in text
            and "SUBSYS" not in text)


def binding_ok(inf_text, hid):
    m = re.search(r"ACPI\\([A-Za-z0-9]+)", inf_text)
    return bool(m) and m.group(1) == hid == "TAS256X"


def spk1_hid(dsl_text):
    i = dsl_text.find("Device (SPK1)")
    if i < 0:
        return None
    m = re.search(r'Name\s*\(\s*_HID\s*,\s*"([^"]+)"\s*\)', dsl_text[i:i + 600])
    return m.group(1) if m else None


def spk1_has_cid(dsl_text):
    i = dsl_text.find("Device (SPK1)")
    seg = dsl_text[i:i + 2500] if i >= 0 else ""
    seg = seg[:seg.find("Method (_CRS")] if "Method (_CRS" in seg else seg
    return "_CID" in seg


def parse_hwids_stage(text):
    """Mirror stage-drivers.py parse_hwids (HWID_RE :87-89, :131-140)."""
    hwids, codes = set(), set()
    for line in text.splitlines():
        if "=" not in line:
            continue
        for m in HWID_RE.finditer(line):
            hwids.add(m.group(0))
            codes.add(m.group(3).upper())
    return sorted(hwids), sorted(codes)


def static_checks():
    check("audit exists", AUDIT.is_file())
    audit = AUDIT.read_text(errors="ignore") if AUDIT.is_file() else ""
    for tok in ("ACPI\\TAS256X", "tas256X_win.cat", "tas256X_win.sys",
                "vendor/drivers/tas256X_win", "SEC07150", "filter-drop risk: no",
                "SignMode", "merged8"):
        check(f"audit token {tok!r}", tok in audit)
    check("embedded INF excerpt tokens ok", inf_tokens_ok(INF_EXCERPT))
    check("embedded AudFilter excerpt tokens",
          "ACPI\\AFLT0001" in AUDINF_EXCERPT and "AudFilter.cat" in AUDINF_EXCERPT)
    dsl = DSL.read_text(errors="ignore")
    hid = spk1_hid(dsl)
    check("merged8 SPK1 _HID == TAS256X (exact)", hid == "TAS256X")
    check("merged8 SPK1 has no _CID", not spk1_has_cid(dsl))
    check("static binding excerpt HID == merged8 HID",
          binding_ok(INF_EXCERPT, hid or ""))
    # staging scripts: no SUBSYS drop gate in inject path
    ws = WIM_STAGE.read_text(errors="ignore")
    check("wim-stage inject: suffix.lower()==.inf package test",
          'p.suffix.lower() == ".inf"' in ws)
    check("wim-stage inject: no SUBSYS/HID parsing",
          "SUBSYS" not in ws and "parse_hwids" not in ws)
    sd = STAGE_DRIVERS.read_text(errors="ignore")
    check("stage-drivers: HWID_RE QCOM-only (TAS invisible, not dropped)",
          "VEN_QCOM&DEV_" in sd and 'startswith("QCOM")' in sd)
    check("stage-drivers: copytree whole src (no INF filtering)",
          "shutil.copytree(src, out" in sd)


def clone_checks():
    inf = STACKED / INF_REL
    if not inf.is_file():
        print("SKIP clone checks (no scratch stacked tree; static mode)")
        return
    text = inf.read_text(errors="ignore")
    check("clone INF tokens ok", inf_tokens_ok(text))
    check("clone INF ClassVer absent (no ClassVer line)",
          "ClassVer" not in text)
    check("clone INF DriverVer empty (build-time set required)",
          re.search(r"^DriverVer\s*=\s*$", text, re.M) is not None)
    vcx = (STACKED / VCX_REL).read_text(errors="ignore")
    check("clone vcxproj no TargetName override", "<TargetName>" not in vcx)
    check("clone vcxproj no OutDir override", "<OutDir>" not in vcx)
    check("clone vcxproj Inf include tas256X_win.inf",
          '<Inf Include="tas256X_win.inf" />' in vcx)
    check("clone vcxproj FilesToPackage $(TargetPath)",
          '<FilesToPackage Include="$(TargetPath)" />' in vcx)
    check("clone vcxproj sha256 DriverSign x2",
          vcx.count("<FileDigestAlgorithm>sha256</FileDigestAlgorithm>") == 2)
    check("clone vcxproj Inf2CatUseLocalTime x2",
          vcx.count("<Inf2CatUseLocalTime>true</Inf2CatUseLocalTime>") == 2)
    check("clone vcxproj ARM64-only WDK10 KMDF",
          "WindowsKernelModeDriver10.0" in vcx and "Debug|ARM64" in vcx
          and "x64" not in vcx.split("ProjectConfigurations")[1].split("</ItemGroup>")[0])
    aud = (STACKED / AUDIT_INF_REL).read_text(errors="ignore")
    check("clone AudFilter INF tokens (optional pkg)",
          "ACPI\\AFLT0001" in aud and "CatalogFile = AudFilter.cat" in aud
          and "ACPI\\TAS256X" not in aud)
    allf = [p for p in STACKED.rglob("*") if p.is_file()]
    check("clone tree: zero .dll/.sys/.cat/.bin/.exe (source only)",
          all(p.suffix.lower() not in {".dll", ".sys", ".cat", ".bin", ".exe"}
              for p in allf))
    check("clone tree: zero coinstaller tokens in INFs/vcxproj",
          all(tok not in text and tok not in vcx
              for tok in ("CoInstaller", "AddCoinstaller")))
    dev = (STACKED / "tas256X_win/Device.c").read_text(errors="ignore")
    check("clone stack applied: PPC3 gate define present",
          "#define TAS256X_A71_DISABLE_PPC3 1" in dev)
    hid = spk1_hid(DSL.read_text(errors="ignore"))
    check("clone binding: INF ACPI\\TAS256X == merged8 _HID",
          binding_ok(text, hid or ""))
    hwids, codes = parse_hwids_stage(text)
    check("stage-drivers parse_hwids(tas INF) == empty (invisible, kept)",
          hwids == [] and codes == [])
    check("tas INF has no &SUBSYS_ line (subsys_lines empty)",
          "&SUBSYS_" not in text)


def clone_apply_check():
    if not PRISTINE.is_dir():
        print("SKIP clone apply (no scratch pristine; static mode)")
        return
    work = SCRATCH / "harness-apply"
    if work.exists():
        shutil.rmtree(work)
    shutil.copytree(PRISTINE, work, ignore=shutil.ignore_patterns(".git"))
    for rel in PATCHES:
        r = subprocess.run(["patch", "-p1", "--batch", "-i", str(ROOT / rel)],
                           cwd=work, capture_output=True, text=True)
        check(f"apply {pathlib.Path(rel).name} rc0", r.returncode == 0)
    check("applied tree INF untouched (still binds ACPI\\TAS256X)",
          inf_tokens_ok((work / INF_REL).read_text(errors="ignore")))
    shutil.rmtree(work, ignore_errors=True)


def main():
    seed = "--seed" in sys.argv
    print(f"mode={'clone' if (STACKED / INF_REL).is_file() else 'static'} seed={seed}")
    if seed:
        src = STACKED / INF_REL
        base = src.read_text(errors="ignore") if src.is_file() else INF_EXCERPT
        tmp = SCRATCH / "seed-tas256X_win.inf"
        tmp.parent.mkdir(parents=True, exist_ok=True)
        seeded = base.replace("ACPI\\TAS256X", "ACPI\\TAS256Y")
        check("seed flip applied (TAS256X->TAS256Y)", seeded != base)
        tmp.write_text(seeded)
        hid = spk1_hid(DSL.read_text(errors="ignore"))
        check("seeded binding must pass-check (expect FAIL)",
              binding_ok(tmp.read_text(errors="ignore"), hid or ""))
        tmp.unlink(missing_ok=True)
    else:
        static_checks()
        clone_checks()
        clone_apply_check()
        base = (STACKED / INF_REL).read_text(errors="ignore") \
            if (STACKED / INF_REL).is_file() else INF_EXCERPT
        flipped = base.replace("ACPI\\TAS256X", "ACPI\\TAS256Y")
        if flipped != base:
            check("seed detector (in-memory HID flip fails binding)",
                  not binding_ok(flipped, "TAS256X"))
    print("failures:", len(failures))
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
