#!/usr/bin/env python3
"""H42: WLAN/Bluetooth driver stack is staged, test-signed and installed.

Checks the real staging script and install bundle:

  - the WLAN/BT packages (GLINK, IPC router, remote FS, TFTP, PDSR, UART, PIL
    extension, combined subsystem, BT UART + extension + radio registry,
    WLAN) are copied byte-equal from vendor/drivers with every referenced
    firmware/TLV/DLL file present
  - every regenerated catalog validates all package files with the A71 test
    certificate and differs from the stale vendor catalog
  - every ServiceBinary is ARM64
  - merged10 UAR4/BTH0/AMSS and their transitive _DEP closure map to staged
    INFs; qcsubsys registers the QCMS WLAN child QCOM142B and qcwlan binds it;
    BTH0 uses the SEC07150 line; qcpilEXT carries the WCNSS memory reservation
  - a71-install-stage.py places all 57 staged packages under /a71/drivers/vendor and
    install.cmd checks each INF+CAT and adds each with dism /Add-Driver
    /ForceUnsigned in prerequisite-first order after Apply-Image and before
    boot/guard setup
  - mutants delete firmware, corrupt a driver, reuse a stale catalog, break
    bindings/registry/reservation, drop a package or damage the install
    command, and every mutant is caught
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
TMP = os.path.join(ROOT, "tmp", "h42")
VENDOR = os.path.join(ROOT, "vendor", "drivers")
DSDT = os.path.join(ROOT, "acpi", "merged10", "a71-merged10.dsl")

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


def pkg_by_name(name):
    for pkg in hw.WLAN_PACKAGES:
        if pkg["name"] == name:
            return pkg
    raise KeyError(name)


def inf_text(path):
    return hw.decode_inf(open(path, "rb").read())


def wlan_stack_problems(stage_root):
    """Return problems for the WLAN/BT package contents and INF contracts."""
    problems = []
    expect = {
        "qcwlan7150": {"qcwlan7150.inf", "qcwlan7150.sys", "qcwlan7150.cat",
                       "WLANMDSP.MBN", "Data.msc", "bdwlan.bin"},
        "qcbtfmuart7150": {"qcbtfmuart7150.inf", "qcbtfmuart7150.sys",
                           "qcbtfmuart7150.cat", "apbtfw10.tlv",
                           "apbtfw11.tlv", "apnv10.bin", "apnv11.bin",
                           "crbtfw11.tlv", "crbtfw20.tlv", "crbtfw21.tlv",
                           "crnv11.bin", "crnv20.bin", "crnv21.bin"},
        "qcbtfmuart_ext7150": {"qcbtfmuart_ext7150.inf",
                               "qcbtfmuart_ext7150.cat"},
        "qcbtaddvscregistry7150": {"qcbtaddvscregistry7150.inf",
                                   "qcbtaddvscregistry7150.cat"},
        "qcpilEXT7150": {"qcpilEXT7150.inf", "qcpilext7150.cat"},
        "qcsubsys7150": {"qcsubsys7150.inf", "qcsubsys7150.sys",
                         "qcsubsysti7150.sys", "qcsubsys7150.cat"},
    }
    for pkg, files in expect.items():
        d = os.path.join(stage_root, pkg)
        if not os.path.isdir(d):
            problems.append("missing package dir " + pkg)
            continue
        # case-sensitive comparison on Linux where vendor files differ in case
        actual = {f for f in os.listdir(d)}
        if actual != files:
            problems.append("%s files %s != %s" %
                            (pkg, sorted(actual), sorted(files)))
    wlan = inf_text(os.path.join(stage_root, "qcwlan7150", "qcwlan7150.inf"))
    if "QCMS\\VEN_QCOM&DEV_142B" not in wlan:
        problems.append("qcwlan INF lacks QCMS\\VEN_QCOM&DEV_142B plain model")
    if "&DEV_142B&SUBSYS_SEC07150" not in wlan:
        problems.append("qcwlan INF lacks SEC07150 model")
    bt = inf_text(os.path.join(stage_root, "qcbtfmuart7150",
                               "qcbtfmuart7150.inf"))
    if "&DEV_1471&SUBSYS_SEC07150" not in bt:
        problems.append("qcbtfmuart INF lacks SEC07150 model")
    if "WLANMDSP.MBN" not in wlan and "wlanmdsp.mbn" not in wlan.lower():
        problems.append("qcwlan INF does not copy WLANMDSP.MBN")
    subsys = inf_text(os.path.join(stage_root, "qcsubsys7150",
                                   "qcsubsys7150.inf"))
    if "ACPI\\QCOM141E" not in subsys:
        problems.append("qcsubsys INF lacks ACPI\\QCOM141E")
    if subsys.count('"QCOM142B"') < 2:
        problems.append("qcsubsys INF lacks two QCOM142B child _HID values")
    pil = inf_text(os.path.join(stage_root, "qcpilEXT7150",
                                "qcpilEXT7150.inf"))
    if "SubsystemLoad\\WCNSS" not in pil or "0x00180000" not in pil:
        problems.append("qcpilEXT INF lacks WCNSS 0x00180000 reservation")
    return problems


def closure_problems(text, vendor, rows):
    """Check ACPI UAR4/BTH0/AMSS plus transitive _DEP closure is covered."""
    devices = h41.parse_acpi(text)
    problems = []
    expected = {
        "UAR4": "QCOM1418", "BTH0": "QCOM1471", "AMSS": "QCOM141E",
        "SSDD": "QCOM1422", "PDSR": "QCOM14DC", "TFTP": "QCOM148B",
        "RFS0": "QCOM1417", "IPC0": "QCOM140E", "GLNK": "QCOM148D",
    }
    for name, hid in expected.items():
        if devices.get(name, {}).get("hid") != hid:
            problems.append("%s HID %r != %s" %
                            (name, devices.get(name, {}).get("hid"), hid))
    if "QWLN" not in devices or devices["QWLN"].get("hid") is not None:
        problems.append("QWLN must exist without _HID")
    covered = set()
    for pkg in rows:
        try:
            inf_path, _raw, _parsed, _src = hw.package_sources(vendor, pkg)
        except Exception:
            continue
        covered |= h41.inf_hid_codes(inf_path)
    closure = set()
    queue = ["UAR4", "BTH0", "AMSS"]
    while queue:
        name = queue.pop()
        if name in closure:
            continue
        closure.add(name)
        dev = devices.get(name)
        if dev is None:
            problems.append("closure device missing: " + name)
            continue
        queue.extend(dev["dep"])
    for name in sorted(closure):
        dev = devices.get(name)
        if dev is None or not dev["hid"]:
            continue
        if dev["hid"] not in covered:
            problems.append("no staged INF covers %s (%s)" %
                            (name, dev["hid"]))
    for need in ("GLNK", "PEP0", "PMIC", "SPMI", "MMU0", "MMU1", "PILC",
                 "RPEN", "RFS0", "IPC0", "SSDD", "PDSR", "TFTP"):
        if need not in closure:
            problems.append("WLAN closure missing %s" % need)
    if "QCOM142B" not in covered:
        problems.append("no staged INF covers WLAN child QCOM142B")
    # Every WLAN package must be present; dropping any is rejected.
    names = {pkg["name"] for pkg in rows}
    for pkg in hw.WLAN_PACKAGES:
        if pkg["name"] not in names:
            problems.append("staged set missing " + pkg["name"])
    return problems


def main():
    global hw, h41
    shutil.rmtree(TMP, ignore_errors=True)
    os.makedirs(TMP)
    try:
        hw = load_module("a71_stage_hwdrivers_h42",
                         os.path.join(ROOT, "scripts", "a71-stage-hwdrivers.py"))
        h41 = load_module("h41_gpu_driver_bundle_h42",
                          os.path.join(HERE, "h41_gpu_driver_bundle.py"))
        h41.hw = hw
        out1 = os.path.join(TMP, "vendor1")
        out2 = os.path.join(TMP, "vendor2")
        script = os.path.join(ROOT, "scripts", "a71-stage-hwdrivers.py")
        r1 = subprocess.run([sys.executable, script, "--out", out1],
                            capture_output=True, text=True)
        check(r1.returncode == 0, "stage script succeeds", r1.stderr[-300:])
        r2 = subprocess.run([sys.executable, script, "--out", out2],
                            capture_output=True, text=True)
        check(r2.returncode == 0, "stage script is repeatable", r2.stderr[-300:])
        if r1.returncode or r2.returncode:
            return report()
        check(tree_hashes(out1) == tree_hashes(out2),
              "staged package tree is byte-identical across runs")
        all_names = sorted(p["name"] for p in hw.ALL_PACKAGES)
        check(sorted(os.listdir(out1)) == all_names,
              "exactly the staged GPU, WLAN/BT and system packages are present")

        for pkg in hw.ALL_PACKAGES:
            dest = os.path.join(out1, pkg["name"])
            probs = h41.package_problems(VENDOR, pkg, dest)
            check(probs == [], "package %s is complete and test-signed" %
                  pkg["name"], "; ".join(probs))
        check(wlan_stack_problems(out1) == [],
              "WLAN/BT firmware, INF bindings and WCNSS reservation are staged",
              "; ".join(wlan_stack_problems(out1)))

        # Stale vendor catalogs must not have been shipped.
        for pkg, rel_cat in (
                (pkg_by_name("qcwlan7150"), "Drivers/WLAN/qcwlan7150.cat"),
                (pkg_by_name("qcsubsys7150"),
                 "Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.cat")):
            staged_cat = open(os.path.join(out1, pkg["name"],
                                           pkg["name"] + ".cat"), "rb").read()
            if pkg["name"] == "qcpilEXT7150":
                staged_cat = open(os.path.join(out1, pkg["name"],
                                               "qcpilext7150.cat"), "rb").read()
            vendor_cat = open(os.path.join(VENDOR, rel_cat), "rb").read()
            check(staged_cat != vendor_cat,
                  "%s catalog replaced the stale vendor catalog" % pkg["name"])

        dsdt_text = open(DSDT, encoding="utf-8", errors="replace").read()
        probs = closure_problems(dsdt_text, VENDOR, hw.ALL_PACKAGES)
        check(probs == [], "WLAN/BT/AMSS transitive closure maps to staged INFs",
              "; ".join(probs))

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
            check(iprobs == [],
                  "install.cmd checks and adds every GPU/WLAN package",
                  "; ".join(iprobs))
            check(tree_hashes(os.path.join(bundle, "drivers", "vendor")) ==
                  tree_hashes(out1),
                  "bundle vendor tree equals the staged package tree")
            for row in rows:
                if row["name"] not in [p["name"] for p in hw.WLAN_PACKAGES]:
                    continue
                base = "X:\\a71\\drivers\\vendor\\%s" % row["name"]
                check(("if not exist %s\\%s goto fail" %
                       (base, row["inf"])) in inst and
                      ("if not exist %s\\%s goto fail" %
                       (base, row["catalog"])) in inst,
                      "install.cmd checks %s INF and catalog" % row["name"])

            mut = os.path.join(TMP, "mut")
            base_wlan = os.path.join(out1, "qcwlan7150")
            shutil.rmtree(mut, ignore_errors=True)
            shutil.copytree(base_wlan, mut)
            os.remove(os.path.join(mut, "Data.msc"))
            check(h41.package_problems(VENDOR, pkg_by_name("qcwlan7150"),
                                       mut) != [],
                  "M1 deleting WLAN Data.msc is caught")
            shutil.rmtree(mut)
            shutil.copytree(base_wlan, mut)
            with open(os.path.join(mut, "qcwlan7150.sys"), "ab") as f:
                f.write(b"x")
            check(h41.package_problems(VENDOR, pkg_by_name("qcwlan7150"),
                                       mut) != [],
                  "M2 changing qcwlan7150.sys bytes is caught")
            shutil.rmtree(mut)
            shutil.copytree(base_wlan, mut)
            shutil.copyfile(os.path.join(VENDOR, "Drivers", "WLAN",
                                         "qcwlan7150.cat"),
                            os.path.join(mut, "qcwlan7150.cat"))
            check(h41.package_problems(VENDOR, pkg_by_name("qcwlan7150"),
                                       mut) != [],
                  "M3 reusing the stale vendor WLAN catalog is caught")

            shutil.rmtree(mut)
            shutil.copytree(os.path.join(out1, "qcbtfmuart7150"), mut)
            os.remove(os.path.join(mut, "crbtfw20.tlv"))
            check(h41.package_problems(VENDOR, pkg_by_name("qcbtfmuart7150"),
                                       mut) != [],
                  "M4 deleting a Bluetooth firmware TLV is caught")

            # Textual / INF contract mutants.
            bad_rows = [p for p in hw.ALL_PACKAGES
                        if p["name"] != "qcsubsys7150"]
            check(closure_problems(dsdt_text, VENDOR, bad_rows) != [],
                  "M5 dropping qcsubsys from the staged set is caught")
            bad_rows = [p for p in hw.ALL_PACKAGES
                        if p["name"] != "qcwlan7150"]
            check(closure_problems(dsdt_text, VENDOR, bad_rows) != [],
                  "M6 dropping qcwlan from the staged set is caught")
            broken = dsdt_text.replace('Name (_HID, "QCOM1471")',
                                       'Name (_HID, "QCOM9999")', 1)
            check(closure_problems(broken, VENDOR, hw.ALL_PACKAGES) != [],
                  "M7 breaking BTH0 HID in ACPI is caught")

            # Mutate staged copy checks on INF content (wlan_stack_problems).
            mut_root = os.path.join(TMP, "mutroot")
            shutil.copytree(out1, mut_root)
            p = os.path.join(mut_root, "qcsubsys7150", "qcsubsys7150.inf")
            raw = open(p, "rb").read()
            data = hw.decode_inf(raw).replace('"QCOM142B"', '"QCOM0000"')
            open(p, "wb").write(data.encode("utf-16"))
            check(wlan_stack_problems(mut_root) != [],
                  "M8 breaking QCMS QCOM142B child registration is caught")
            shutil.rmtree(mut_root)
            shutil.copytree(out1, mut_root)
            p = os.path.join(mut_root, "qcpilEXT7150", "qcpilEXT7150.inf")
            raw = open(p, "rb").read()
            data = hw.decode_inf(raw).replace("0x00180000", "0x00100000")
            open(p, "wb").write(data.encode("utf-16"))
            check(wlan_stack_problems(mut_root) != [],
                  "M9 breaking WCNSS memory reservation is caught")
            shutil.rmtree(mut_root)
            shutil.copytree(out1, mut_root)
            p = os.path.join(mut_root, "qcbtfmuart7150",
                             "qcbtfmuart7150.inf")
            raw = open(p, "rb").read()
            data = hw.decode_inf(raw).replace("&SUBSYS_SEC07150", "&SUBSYS_00000000", 1)
            open(p, "wb").write(data.encode("utf-16"))
            check(wlan_stack_problems(mut_root) != [],
                  "M10 breaking BTH0 SEC07150 model is caught")
            shutil.rmtree(mut_root)

            row = [r for r in rows if r["name"] == "qcwlan7150"][0]
            inf = "X:\\a71\\drivers\\vendor\\%s\\%s" % (row["name"], row["inf"])
            line = "dism /Image:W:\\ /Add-Driver /Driver:%s /ForceUnsigned" % inf
            bad = inst.replace(line + "\n", "")
            check(h41.install_cmd_problems(bad, rows) != [],
                  "M11 missing WLAN dism add is caught")
            bad = inst.replace(line, line.replace(" /ForceUnsigned", ""))
            check(h41.install_cmd_problems(bad, rows) != [],
                  "M12 removing /ForceUnsigned from WLAN add is caught")
            first = rows[0]
            first_inf = "X:\\a71\\drivers\\vendor\\%s\\%s" % (
                first["name"], first["inf"])
            first_line = ("dism /Image:W:\\ /Add-Driver /Driver:%s /ForceUnsigned"
                          % first_inf)
            bad = inst.replace(line + "\n", "")
            bad = bad.replace(first_line + "\n",
                              line + "\n" + first_line + "\n", 1)
            check(h41.install_cmd_problems(bad, rows) != [],
                  "M13 WLAN added before prerequisites is caught")
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
    return report()


def report():
    if not FAILS:
        print("PASS H42: %d checks on the WLAN/BT driver closure and install flow"
              % PASS)
    print("summary: PASS %d, FAIL %d" % (PASS, len(FAILS)))
    for name, detail in FAILS:
        print("FAIL %s %s" % (name, detail))
    return 0 if not FAILS else 1


if __name__ == "__main__":
    sys.exit(main())
