#!/usr/bin/env python3
"""H43: remaining complete ACPI-bound SM7150 peripheral drivers are staged.

Checks the real staging script and install bundle:

  - all 63 packages are staged byte-equal from vendor/drivers with regenerated
    A71-test-signed catalogs and ARM64 ServiceBinaries
  - the 41 system packages cover PMIC GPIO/apps, GPIO, I2C, SPI, ADC, ABD, BAM,
    cache, GPI, shutdown, UCSI, GNSS, cellular, ADSP RPC, audio service,
    camera, touch 556A, PEP/MPSS extensions, CDI, FM radio transport, LED,
    SoC partition and camera ISP
  - built-FD DSDT coverage: every vendor ACPI device HID is covered by a
    staged INF (TCH0 A71T0001 by the project A71Touch INF) except explicit
    gaps CAMF/CAMS/HWN1/QDSS/QWPP/SDC2/SEN2/SSM/UFS0 and S2MU A71B0001
  - the four incomplete vendor extension packages and uke_ufs remain
    unstaged because they reference missing files
  - install.cmd checks each system INF+CAT and adds each with dism
    /Add-Driver /ForceUnsigned in order after Apply-Image and before boot/
    guard setup
  - mutants delete package files, corrupt a driver, reuse a stale catalog,
    drop a package, break ACPI HID coverage or damage install.cmd, and all
    are caught
"""
import hashlib
import importlib.util
import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import lib

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
TMP = os.path.join(ROOT, "tmp", "h43")
VENDOR = os.path.join(ROOT, "vendor", "drivers")
CUSTOM_INF = os.path.join(ROOT, "windrv", "A71Touch", "A71Touch.inf")

EXPECTED_QCOM_GAPS = {
    ("CAMF", "QCOM1406"), ("CAMS", "QCOM1429"), ("HWN1", "QCOM146E"),
    ("QDSS", "QCOM145A"), ("QWPP", "QCOM1481"), ("SDC2", "QCOM2466"),
    ("SEN2", "QCOM149F"), ("SSM", "QCOM1415"), ("UFS0", "QCOM24A5"),
}
EXPECTED_OTHER_GAPS = {("S2MU", "A71B0001")}
INCOMPLETE_VENDOR = [
    ("qcaudminiport_Base7150", "Drivers/Audio/AudMiniport/qcaudminiport_Base7150.inf"),
    ("qcauddev7150", "Drivers/Audio/Device/qcauddev7150.inf"),
    ("qcsubsys_ext_adsp7150", "Extensions/Subsystems/Audio/qcsubsys_ext_adsp7150.inf"),
    ("qcsubsys_ext_cdsp7150", "Extensions/Subsystems/Compute/qcsubsys_ext_cdsp7150.inf"),
    ("mcfg_subsys_ext7150", "Extensions/Subsystems/ModemConfig/mcfg_subsys_ext7150.inf"),
    ("uke_ufs", "uke_ufs/uke_ufs.inf"),
]

FAILS = []
PASS = 0
hw = None
h41 = None


def check(ok, name, detail=""):
    global PASS
    if ok:
        PASS += 1
    else:
        FAILS.append((name, detail))


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def tree_hashes(root):
    out = {}
    for base, _dirs, files in os.walk(root):
        for name in files:
            p = os.path.join(base, name)
            out[os.path.relpath(p, root)] = hashlib.sha256(
                open(p, "rb").read()).hexdigest()
    return out


def covered_codes(rows):
    covered = set(h41.inf_hid_codes(CUSTOM_INF))
    for pkg in rows:
        try:
            inf, _raw, _parsed, _src = hw.package_sources(VENDOR, pkg)
        except Exception:
            continue
        covered |= h41.inf_hid_codes(inf)
    return covered


def coverage_problems(text, rows):
    devices = h41.parse_acpi(text)
    covered = covered_codes(rows)
    missing_qcom = set()
    missing_other = set()
    for name, dev in devices.items():
        hid = dev["hid"]
        if not hid or hid in covered:
            continue
        if hid.startswith("QCOM"):
            missing_qcom.add((name, hid))
        elif not hid.startswith(("ACPI", "PNP", "PNP0", "PRP")):
            missing_other.add((name, hid))
    problems = []
    if missing_qcom != EXPECTED_QCOM_GAPS:
        problems.append("uncovered QCOM devices %s != expected %s" %
                        (sorted(missing_qcom), sorted(EXPECTED_QCOM_GAPS)))
    if missing_other != EXPECTED_OTHER_GAPS:
        problems.append("uncovered non-ACPI devices %s != expected %s" %
                        (sorted(missing_other), sorted(EXPECTED_OTHER_GAPS)))
    if "STFT556A" not in covered:
        problems.append("STFT556A touch controller is not covered")
    if "A71T0001" not in covered or devices.get("TCH0", {}).get("hid") != "A71T0001":
        problems.append("built TCH0 A71T0001 is not covered by the A71Touch INF")
    for gap in EXPECTED_QCOM_GAPS:
        dev = devices.get(gap[0], {})
        if dev.get("hid") != gap[1]:
            problems.append("expected gap %s changed to %r" %
                            (gap[0], dev.get("hid")))
    return problems


def main():
    global hw, h41
    shutil.rmtree(TMP, ignore_errors=True)
    os.makedirs(TMP)
    try:
        hw = load_module("a71_stage_hwdrivers_h43",
                         os.path.join(ROOT, "scripts", "a71-stage-hwdrivers.py"))
        h41 = load_module("h41_gpu_driver_bundle_h43",
                          os.path.join(HERE, "h41_gpu_driver_bundle.py"))
        h41.hw = hw
        out = os.path.join(TMP, "vendor")
        r = subprocess.run([sys.executable,
                            os.path.join(ROOT, "scripts", "a71-stage-hwdrivers.py"),
                            "--out", out], capture_output=True, text=True)
        check(r.returncode == 0, "stage script succeeds", r.stderr[-300:])
        if r.returncode:
            return report()
        check(sorted(os.listdir(out)) ==
              sorted(p["name"] for p in hw.ALL_PACKAGES),
              "exactly all 63 packages are staged")
        check(len(hw.ALL_PACKAGES) == 63, "package manifest has 63 entries")

        for pkg in hw.SYSTEM_PACKAGES:
            probs = h41.package_problems(VENDOR, pkg,
                                         os.path.join(out, pkg["name"]))
            check(probs == [], "system package %s is complete and test-signed" %
                  pkg["name"], "; ".join(probs))
        check(len(hw.SYSTEM_PACKAGES) == 41,
              "41 system packages are staged")

        # Touch controller files and multiple-file system packages.
        touch = os.path.join(out, "fingertips556a")
        if os.path.isdir(touch):
            files = set(os.listdir(touch))
            check({"FingerTipS556A.inf", "FingerTipS556A.sys"} <= files and
                  len([f for f in files if f.lower().endswith(".cat")]) == 1,
                  "touch 556A package carries INF, SYS and catalog")
        else:
            check(False, "touch 556A package is staged")
        for name, min_files in (("qcsubsys_ext_mpss7150", 5),
                                ("qcadsprpc7150", 9),
                                ("qcdiagrouter7150", 4)):
            d = os.path.join(out, name)
            n = len(os.listdir(d)) if os.path.isdir(d) else 0
            check(n >= min_files, "%s package has at least %d files" %
                  (name, min_files))

        # Stale vendor catalogs must not be shipped for system packages.
        by_name = {p["name"]: p for p in hw.SYSTEM_PACKAGES}
        for pkg, rel_cat in (
                (by_name["qcadc7150"],
                 "Drivers/SOC/VoltageCurrentMonitoring/qcadc7150.cat"),
                (by_name["qcusbcucsi7150"],
                 "Drivers/USB/UCSI/qcusbcucsi7150.cat")):
            d = os.path.join(out, pkg["name"])
            cats = [f for f in os.listdir(d) if f.lower().endswith(".cat")]
            if len(cats) == 1:
                staged = open(os.path.join(d, cats[0]), "rb").read()
                vendor = open(os.path.join(VENDOR, rel_cat), "rb").read()
                check(staged != vendor,
                      "%s catalog replaced the stale vendor catalog" %
                      pkg["name"])
            else:
                check(False, "%s has one catalog" % pkg["name"])

        # Decompile the actual DSDT carried by the built firmware FD.
        fd = open(lib.FD, "rb").read()
        _fv, files = lib.load_image(fd)
        tables = dict(lib.acpi_tables(files))
        aml_path = os.path.join(TMP, "DSDT.aml")
        open(aml_path, "wb").write(tables[b"DSDT"])
        r = subprocess.run(["iasl", "-d", aml_path], capture_output=True,
                           text=True)
        dsl_path = os.path.join(TMP, "DSDT.dsl")
        if r.returncode != 0 or not os.path.isfile(dsl_path):
            raise RuntimeError("iasl decompile failed: " + r.stderr[-300:])
        dsdt = open(dsl_path, encoding="utf-8", errors="replace").read()
        probs = coverage_problems(dsdt, hw.ALL_PACKAGES)
        check(probs == [],
              "all built-DSDT vendor ACPI HID devices covered; gaps exact",
              "; ".join(probs))

        # Incomplete vendor packages must stay unstaged and fail resolution.
        staged_names = {p["name"] for p in hw.ALL_PACKAGES}
        for name, rel in INCOMPLETE_VENDOR:
            failed = False
            try:
                hw.package_sources(VENDOR, {"name": name, "inf": rel})
            except Exception:
                failed = True
            check(failed and name not in staged_names,
                  "incomplete vendor package %s is not staged" % name)

        bundle = os.path.join(TMP, "bundle")
        r = subprocess.run([sys.executable,
                            os.path.join(ROOT, "scripts", "a71-install-stage.py"),
                            "--out", bundle], capture_output=True, text=True)
        check(r.returncode == 0, "a71-install-stage.py runs", r.stderr[-300:])
        if r.returncode == 0:
            inst = open(os.path.join(bundle, "install.cmd"),
                        encoding="ascii").read()
            rows = hw.stage_all(os.path.join(bundle, "drivers", "vendor"))
            iprobs = h41.install_cmd_problems(inst, rows)
            check(iprobs == [], "install.cmd checks and adds all 63 packages",
                  "; ".join(iprobs))
            check(tree_hashes(os.path.join(bundle, "drivers", "vendor")) ==
                  tree_hashes(out), "bundle vendor tree equals staged tree")
            for row in rows:
                if row["name"] not in [p["name"] for p in hw.SYSTEM_PACKAGES]:
                    continue
                base = "X:\\a71\\drivers\\vendor\\%s" % row["name"]
                check(("if not exist %s\\%s goto fail" %
                       (base, row["inf"])) in inst and
                      ("if not exist %s\\%s goto fail" %
                       (base, row["catalog"])) in inst and
                      ("dism /Image:W:\\ /Add-Driver /Driver:%s\\%s /ForceUnsigned"
                       % (base, row["inf"])) in inst,
                      "install.cmd checks and adds %s" % row["name"])
            readme = open(os.path.join(bundle, "README.txt"),
                          encoding="ascii").read()
            check("peripheral" in readme and "test certificate" in readme,
                  "bundle README documents the staged system drivers")

            mut = os.path.join(TMP, "mut")
            pkg = [p for p in hw.SYSTEM_PACKAGES if p["name"] == "qcadc7150"][0]
            shutil.copytree(os.path.join(out, "qcadc7150"), mut)
            os.remove(os.path.join(mut, "qcadc7150.sys"))
            check(h41.package_problems(VENDOR, pkg, mut) != [],
                  "M1 deleting the ADC driver SYS is caught")
            shutil.rmtree(mut)
            shutil.copytree(os.path.join(out, "qcadc7150"), mut)
            with open(os.path.join(mut, "qcadc7150.sys"), "ab") as f:
                f.write(b"x")
            check(h41.package_problems(VENDOR, pkg, mut) != [],
                  "M2 changing the ADC SYS bytes is caught")
            shutil.rmtree(mut)
            shutil.copytree(os.path.join(out, "qcadc7150"), mut)
            shutil.copyfile(os.path.join(VENDOR,
                                         "Drivers/SOC/VoltageCurrentMonitoring/qcadc7150.cat"),
                            os.path.join(mut, "qcadc7150.cat"))
            check(h41.package_problems(VENDOR, pkg, mut) != [],
                  "M3 reusing the stale ADC vendor catalog is caught")
            shutil.rmtree(mut)
            shutil.copytree(os.path.join(out, "fingertips556a"), mut)
            os.remove(os.path.join(mut, "FingerTipS556A.sys"))
            tpkg = [p for p in hw.SYSTEM_PACKAGES
                    if p["name"] == "fingertips556a"][0]
            check(h41.package_problems(VENDOR, tpkg, mut) != [],
                  "M4 deleting the touch SYS is caught")

            bad_rows = [p for p in hw.ALL_PACKAGES if p["name"] != "qcadc7150"]
            check(coverage_problems(dsdt, bad_rows) != [],
                  "M5 dropping qcadc from the staged set is caught")
            broken = dsdt.replace('Name (_HID, "QCOM142E")',
                                  'Name (_HID, "QCOM9999")', 1)
            check(coverage_problems(broken, hw.ALL_PACKAGES) != [],
                  "M6 uncovering a QCOM ACPI HID is caught")
            reordered = dsdt.replace('Name (_HID, "QCOM24A5")',
                                     'Name (_HID, "QCOM24A4")', 1)
            check(coverage_problems(reordered, hw.ALL_PACKAGES) != [],
                  "M7 changing the expected gap device HID is caught")
            no_tch = [p for p in hw.ALL_PACKAGES]  # custom INF checked separately
            broken_touch = dsdt.replace('Name (_HID, "A71T0001")',
                                        'Name (_HID, "A71T9999")', 1)
            check(coverage_problems(broken_touch, no_tch) != [],
                  "M7b breaking TCH0 A71T0001 coverage is caught")

            row = [r for r in rows if r["name"] == "qcadc7150"][0]
            inf = "X:\\a71\\drivers\\vendor\\%s\\%s" % (row["name"], row["inf"])
            line = "dism /Image:W:\\ /Add-Driver /Driver:%s /ForceUnsigned" % inf
            bad = inst.replace(line + "\n", "")
            check(h41.install_cmd_problems(bad, rows) != [],
                  "M8 missing ADC dism add is caught")
            bad = inst.replace(line, line.replace(" /ForceUnsigned", ""))
            check(h41.install_cmd_problems(bad, rows) != [],
                  "M9 removing /ForceUnsigned from ADC add is caught")
            bad = inst.replace(line + "\n", "")
            bad = bad.replace("dism /Apply-Image",
                              line + "\ndism /Apply-Image", 1)
            check(h41.install_cmd_problems(bad, rows) != [],
                  "M10 adding ADC before Apply-Image is caught")
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
    return report()


def report():
    if not FAILS:
        print("PASS H43: %d checks on the system driver closure and install flow"
              % PASS)
    print("summary: PASS %d, FAIL %d" % (PASS, len(FAILS)))
    for name, detail in FAILS:
        print("FAIL %s %s" % (name, detail))
    return 0 if not FAILS else 1


if __name__ == "__main__":
    sys.exit(main())
