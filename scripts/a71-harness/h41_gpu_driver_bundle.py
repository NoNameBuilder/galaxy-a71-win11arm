#!/usr/bin/env python3
"""H41: GPU0 ACPI _DEP driver closure is staged, test-signed and installed.

Checks the real staging script and install bundle:

  - scripts/a71-stage-hwdrivers.py copies exactly the files each INF references
    (SourceDisksFiles + ServiceBinary + INF) from vendor/drivers, byte-equal,
    for the nine-package GPU0 dependency closure
  - every staged package catalog validates against the exact staged files with
    the A71 test certificate and is reproducible; the stale vendor catalog is
    never shipped
  - every ServiceBinary is an ARM64 PE image
  - merged10 GPU0 _DEP resolves to MMU0/MMU1, IMM0/IMM1, PEP0, PMIC, PILC,
    RPEN, TREE and SCM0, and every HID is covered by a staged INF
  - a71-install-stage.py places the packages under /a71/drivers/vendor and
    install.cmd checks each INF+CAT, adds each with dism /Add-Driver
    /ForceUnsigned in prerequisite-first order after Apply-Image and before
    the boot files/BCD/testsigning/GPT restore
  - mutants remove files, corrupt driver bytes, reuse the stale catalog, drop
    an ACPI dependency package, break the DSDT _DEP, or damage the install
    command, and every mutant is caught
"""
import hashlib
import importlib.util
import os
import re
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import lib

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
TMP = os.path.join(ROOT, "tmp", "h41")
VENDOR = os.path.join(ROOT, "vendor", "drivers")
DSDT = os.path.join(ROOT, "acpi", "merged10", "a71-merged10.dsl")
EXPECTED_DEP = {"MMU0", "MMU1", "IMM0", "IMM1", "PEP0", "PMIC",
                "PILC", "RPEN", "TREE", "SCM0"}
EXPECTED_CLOSURE = EXPECTED_DEP | {"GPU0", "SPMI"}

FAILS = []
PASS = 0


def check(ok, name, detail=""):
    global PASS
    if ok:
        PASS += 1
    else:
        FAILS.append((name, detail))


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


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
            out[os.path.relpath(p, root)] = sha(p)
    return out


def package_problems(vendor, pkg, staged):
    """Return a list of problems for one staged driver package."""
    try:
        _inf_path, _raw, parsed, sources = hw.package_sources(vendor, pkg)
    except Exception as e:
        return ["source package unreadable: %s" % e]
    if not os.path.isdir(staged):
        return ["staged directory missing"]
    expected = {p.name for p in sources} | {parsed["catalog"]}
    actual = {p.name for p in os.scandir(staged) if p.is_file()}
    problems = []
    if expected != actual:
        problems.append("file set mismatch: missing=%s extra=%s" %
                        (sorted(expected - actual), sorted(actual - expected)))
    for src in sources:
        dst = os.path.join(staged, src.name)
        if not os.path.isfile(dst):
            problems.append("missing " + src.name)
        elif open(dst, "rb").read() != src.read_bytes():
            problems.append("bytes differ from vendor: " + src.name)
    cat_path = os.path.join(staged, parsed["catalog"])
    if not os.path.isfile(cat_path):
        problems.append("missing catalog " + parsed["catalog"])
    else:
        blobs = [open(p.path, "rb").read() for p in os.scandir(staged)
                 if p.is_file() and p.name.lower() != parsed["catalog"].lower()]
        ok, why = lib.catalog_signature(open(cat_path, "rb").read(), blobs)
        if not ok:
            problems.append("catalog invalid: " + why)
        orig_cat = os.path.join(VENDOR, os.path.dirname(pkg["inf"]),
                                parsed["catalog"])
        if os.path.isfile(orig_cat) and \
                open(cat_path, "rb").read() == open(orig_cat, "rb").read():
            problems.append("shipped stale vendor catalog")
    staged_by_lower = {n.lower(): os.path.join(staged, n)
                       for n in os.listdir(staged)} if os.path.isdir(staged) else {}
    for binary in parsed["binaries"]:
        p = staged_by_lower.get(binary.lower())
        if p is None or not os.path.isfile(p):
            problems.append("missing ServiceBinary " + binary)
        elif hw.pe_machine(open(p, "rb").read()) != hw.PE_ARM64:
            problems.append("ServiceBinary not ARM64: " + binary)
    return problems


def install_cmd_problems(inst, rows):
    """Validate the vendor driver checks and dism /Add-Driver ordering."""
    problems = []
    if "dism /Apply-Image" not in inst:
        problems.append("missing Apply-Image")
        apply_pos = -1
    else:
        apply_pos = inst.index("dism /Apply-Image")
    positions = []
    for row in rows:
        base = "X:\\a71\\drivers\\vendor\\%s" % row["name"]
        inf = base + "\\" + row["inf"]
        cat = base + "\\" + row["catalog"]
        if ("if not exist %s goto fail" % inf) not in inst:
            problems.append("missing INF check " + row["name"])
        if ("if not exist %s goto fail" % cat) not in inst:
            problems.append("missing CAT check " + row["name"])
        line = ("dism /Image:W:\\ /Add-Driver /Driver:%s /ForceUnsigned" % inf)
        if line not in inst:
            problems.append("missing dism line " + row["name"])
            positions.append(-1)
        else:
            positions.append(inst.index(line))
    valid = [p for p in positions if p >= 0]
    if len(valid) != len(rows) or valid != sorted(valid):
        problems.append("vendor packages not in prerequisite-first order")
    if apply_pos >= 0 and valid and min(valid) < apply_pos:
        problems.append("vendor driver added before Apply-Image")
    for marker in ("xcopy /E /I /Y /Q X:\\a71\\efi S:\\EFI",
                   "copy /y X:\\a71\\BCD S:\\EFI\\Microsoft\\Boot\\BCD",
                   "bcdedit /store S:\\EFI\\Microsoft\\Boot\\BCD /set {default} testsigning on",
                   "X:\\a71\\a71lun0.exe --write-gpt"):
        if marker not in inst:
            problems.append("missing install marker " + marker)
        elif valid and max(valid) > inst.index(marker):
            problems.append("vendor driver added after " + marker)
    return problems


def strip_comments(text):
    out, i, in_str = [], 0, False
    while i < len(text):
        c = text[i]
        if in_str:
            out.append(c)
            in_str = c != '"'
        elif c == '"':
            in_str = True
            out.append(c)
        elif text.startswith("/*", i):
            j = text.find("*/", i + 2)
            j = len(text) if j < 0 else j + 2
            out.append("".join("\n" if x == "\n" else " " for x in text[i:j]))
            i = j - 1
        elif text.startswith("//", i):
            j = text.find("\n", i)
            j = len(text) if j < 0 else j
            out.append(" " * (j - i))
            i = j - 1
        else:
            out.append(c)
        i += 1
    return "".join(out)


def brace_block(text, start):
    brace = text.find("{", start)
    if brace < 0:
        return ""
    depth = 0
    for i in range(brace, len(text)):
        if text[i] == "{":
            depth += 1
        elif text[i] == "}":
            depth -= 1
            if depth == 0:
                return text[brace:i + 1]
    return ""


def parse_acpi(text):
    clean = strip_comments(text)
    devices = {}
    for m in re.finditer(r"\bDevice\s*\(\s*([A-Za-z0-9_]+)\s*\)", clean):
        name = m.group(1)
        block = brace_block(clean, m.end())
        nested = re.search(r"\bDevice\s*\(", block[1:])
        seg = block[:1 + nested.start()] if nested else block
        hm = re.search(r'_HID\s*,\s*"([^"]+)"', seg)
        hrv = re.search(r'_HRV\s*,\s*(0x[0-9A-Fa-f]+|\d+)', seg)
        dep_m = re.search(r'Name\s*\(\s*_DEP\s*,\s*Package\s*\([^)]*\)\s*\{([^}]*)\}',
                          block, re.S)
        dep = re.findall(r"\\_SB\.([A-Za-z0-9_]+)", dep_m.group(1)) if dep_m else []
        devices[name] = {"hid": hm.group(1) if hm else None,
                         "hrv": int(hrv.group(1), 0) if hrv else None,
                         "dep": dep}
    return devices


def inf_hid_codes(inf_path):
    raw = open(inf_path, "rb").read()
    text = hw.decode_inf(raw)
    out = set()
    for line in text.splitlines():
        if "=" not in line:
            continue
        for m in re.finditer(r"(?:ACPI|QCMS)\\([^,\s;\"]+)", line, re.I):
            token = m.group(1).strip().upper()
            q = re.search(r"(?:VEN_QCOM&DEV_|QCOM)([0-9A-F]{4})(?:&|$)", token)
            if q:
                out.add("QCOM" + q.group(1))
                continue
            if re.match(r"^[A-Z0-9_]+$", token):
                out.add(token)
    return out


def acpi_closure_problems(text, vendor, rows):
    devices = parse_acpi(text)
    if "GPU0" not in devices:
        return ["GPU0 device missing"]
    gpu = devices["GPU0"]
    problems = []
    deps = gpu["dep"]
    if set(deps) != EXPECTED_DEP:
        problems.append("GPU0 _DEP %s != %s" % (sorted(deps), sorted(EXPECTED_DEP)))
    if gpu["hid"] != "QCOM143A":
        problems.append("GPU0 HID %r != QCOM143A" % gpu["hid"])
    covered = {}
    for pkg in rows:
        try:
            _inf, _raw, _parsed, _sources = hw.package_sources(vendor, pkg)
        except Exception:
            continue
        covered.setdefault(pkg["name"], set()).update(
            inf_hid_codes(os.path.join(vendor, pkg["inf"])))
    all_codes = set()
    for codes in covered.values():
        all_codes |= codes
    for dep in deps:
        dev = devices.get(dep)
        if dev is None:
            problems.append("dependency device missing: " + dep)
            continue
        if not dev["hid"]:
            problems.append("dependency has no HID: " + dep)
            continue
        if dev["hid"] not in all_codes:
            problems.append("no staged INF covers %s (%s)" % (dep, dev["hid"]))
    for target in ("MMU0", "MMU1"):
        if devices.get(target, {}).get("hrv") != 1:
            problems.append("%s _HRV not 1" % target)
    # Transitive _DEP closure: every prerequisite of a prerequisite must also
    # have its binder staged (PMIC depends on SPMI).
    closure = set()
    queue = ["GPU0"]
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
    if closure != EXPECTED_CLOSURE:
        problems.append("GPU0 transitive closure %s != %s" %
                        (sorted(closure), sorted(EXPECTED_CLOSURE)))
    for name in sorted(closure):
        dev = devices.get(name)
        if dev is None or not dev["hid"]:
            continue
        if dev["hid"] not in all_codes:
            msg = "no staged INF covers closure device %s (%s)" % (name, dev["hid"])
            if msg not in problems:
                problems.append(msg)
    return problems


def main():
    global hw
    shutil.rmtree(TMP, ignore_errors=True)
    os.makedirs(TMP)
    try:
        hw = load_module("a71_stage_hwdrivers",
                         os.path.join(ROOT, "scripts", "a71-stage-hwdrivers.py"))
        out1 = os.path.join(TMP, "vendor1")
        out2 = os.path.join(TMP, "vendor2")
        r1 = subprocess.run([sys.executable,
                             os.path.join(ROOT, "scripts", "a71-stage-hwdrivers.py"),
                             "--out", out1], capture_output=True, text=True)
        check(r1.returncode == 0, "stage script succeeds", r1.stderr[-300:])
        r2 = subprocess.run([sys.executable,
                             os.path.join(ROOT, "scripts", "a71-stage-hwdrivers.py"),
                             "--out", out2], capture_output=True, text=True)
        check(r2.returncode == 0, "stage script is repeatable", r2.stderr[-300:])
        if r1.returncode or r2.returncode:
            return report()
        check(tree_hashes(out1) == tree_hashes(out2),
              "staged package tree is byte-identical across runs")
        check(sorted(os.listdir(out1)) ==
              sorted(p["name"] for p in hw.ALL_PACKAGES),
              "exactly the staged GPU and WLAN/BT packages are present")

        for pkg in hw.ALL_PACKAGES:
            dest = os.path.join(out1, pkg["name"])
            probs = package_problems(VENDOR, pkg, dest)
            check(probs == [], "package %s is complete and test-signed" % pkg["name"],
                  "; ".join(probs))
            inf_path, _raw, parsed, sources = hw.package_sources(VENDOR, pkg)
            check(open(os.path.join(dest, inf_path.name), "rb").read() ==
                  inf_path.read_bytes(),
                  "package %s INF is byte-equal to vendor" % pkg["name"])

        dsdt_text = open(DSDT, encoding="utf-8", errors="replace").read()
        probs = acpi_closure_problems(dsdt_text, VENDOR, hw.PACKAGES)
        check(probs == [], "GPU0 transitive _DEP closure maps to staged INFs",
              "; ".join(probs))

        # Bundle scripts and staged vendor tree.
        bundle = os.path.join(TMP, "bundle")
        r = subprocess.run([sys.executable,
                            os.path.join(ROOT, "scripts", "a71-install-stage.py"),
                            "--out", bundle], capture_output=True, text=True)
        check(r.returncode == 0, "a71-install-stage.py runs", r.stderr[-300:])
        if r.returncode == 0:
            inst = open(os.path.join(bundle, "install.cmd"),
                        encoding="ascii").read()
            rows = hw.stage_all(os.path.join(bundle, "drivers", "vendor"))
            iprobs = install_cmd_problems(inst, rows)
            check(iprobs == [], "install.cmd checks and adds every vendor package",
                  "; ".join(iprobs))
            check(tree_hashes(os.path.join(bundle, "drivers", "vendor")) ==
                  tree_hashes(out1),
                  "bundle vendor tree equals the staged package tree")
            readme = open(os.path.join(bundle, "README.txt"),
                          encoding="ascii").read()
            check("test certificate" in readme and "drivers/vendor/" in readme,
                  "bundle README explains regenerated test-signed catalogs")
            check("vendor_drivers" not in inst and "{media}" not in inst,
                  "install.cmd template placeholders were replaced")

            # Mutants: each damaged input must be rejected.
            mut = os.path.join(TMP, "mut")
            shutil.rmtree(mut, ignore_errors=True)
            shutil.copytree(os.path.join(out1, "qcdx7150"), mut)
            os.remove(os.path.join(mut, "qcdx12arm64xum7150.dll"))
            check(package_problems(VENDOR, hw.PACKAGES[-1], mut) != [],
                  "M1 deleting a referenced GPU DLL is caught")
            shutil.rmtree(mut)
            shutil.copytree(os.path.join(out1, "qcdx7150"), mut)
            p = os.path.join(mut, "qcdxkm7150.sys")
            with open(p, "ab") as f:
                f.write(b"x")
            check(package_problems(VENDOR, hw.PACKAGES[-1], mut) != [],
                  "M2 changing the GPU SYS bytes is caught")
            shutil.rmtree(mut)
            shutil.copytree(os.path.join(out1, "qcdx7150"), mut)
            orig_cat = os.path.join(VENDOR, "Drivers", "Graphics", "DXKM",
                                    "qcdx7150.cat")
            shutil.copyfile(orig_cat, os.path.join(mut, "qcdx7150.cat"))
            check(package_problems(VENDOR, hw.PACKAGES[-1], mut) != [],
                  "M3 using the stale vendor catalog is caught")
            shutil.rmtree(mut)
            shutil.copytree(os.path.join(out1, "qcdx7150"), mut)
            p = os.path.join(mut, "qcdx7150.inf")
            open(p, "wb").write(open(p, "rb").read() + b"\x00" * 2)
            check(package_problems(VENDOR, hw.PACKAGES[-1], mut) != [],
                  "M4 changing the INF bytes is caught")

            # ACPI closure mutants.
            gpu_block_dep = "\\_SB.IMM1"
            mutated = dsdt_text.replace(gpu_block_dep + ",", "", 1)
            check(acpi_closure_problems(mutated, VENDOR, hw.PACKAGES) != [],
                  "M5 dropping an ACPI GPU0 dependency is caught")
            no_iommu = [p for p in hw.PACKAGES if p["name"] != "qciommu7150"]
            check(acpi_closure_problems(dsdt_text, VENDOR, no_iommu) != [],
                  "M6 dropping qciommu from the closure is caught")
            no_spmi = [p for p in hw.PACKAGES if p["name"] != "qcspmi7150"]
            check(acpi_closure_problems(dsdt_text, VENDOR, no_spmi) != [],
                  "M6b dropping qcspmi from the transitive closure is caught")
            no_pmic_dep = dsdt_text.replace(
                "Name (_DEP, Package (One) { \\_SB.SPMI })", "", 1)
            check(acpi_closure_problems(no_pmic_dep, VENDOR, hw.PACKAGES) != [],
                  "M6c dropping PMIC's SPMI dependency is caught")

            # install.cmd mutants.
            row = rows[-1]
            inf = "X:\\a71\\drivers\\vendor\\%s\\%s" % (row["name"], row["inf"])
            bad = inst.replace("if not exist X:\\a71\\drivers\\vendor\\%s\\%s goto fail\n" %
                               (row["name"], row["catalog"]), "")
            check(install_cmd_problems(bad, rows) != [],
                  "M7 missing vendor catalog check is caught")
            line = "dism /Image:W:\\ /Add-Driver /Driver:%s /ForceUnsigned" % inf
            bad = inst.replace(line, line.replace(" /ForceUnsigned", ""))
            check(install_cmd_problems(bad, rows) != [],
                  "M8 removing /ForceUnsigned is caught")
            bad = inst.replace(line + "\n", "")
            check(install_cmd_problems(bad, rows) != [],
                  "M9 missing vendor dism add is caught")
            # Move the GPU line ahead of the first prerequisite line.
            first_inf = "X:\\a71\\drivers\\vendor\\%s\\%s" % (
                rows[0]["name"], rows[0]["inf"])
            first_line = ("dism /Image:W:\\ /Add-Driver /Driver:%s /ForceUnsigned" %
                          first_inf)
            bad = inst.replace(line + "\n", "")
            bad = bad.replace(first_line + "\n", line + "\n" + first_line + "\n", 1)
            check(install_cmd_problems(bad, rows) != [],
                  "M10 GPU added before its prerequisites is caught")
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
    return report()


def report():
    if not FAILS:
        print("PASS H41: %d checks on the GPU0 driver closure and install flow" % PASS)
    print("summary: PASS %d, FAIL %d" % (PASS, len(FAILS)))
    for name, detail in FAILS:
        print("FAIL %s %s" % (name, detail))
    return 0 if not FAILS else 1


if __name__ == "__main__":
    sys.exit(main())
