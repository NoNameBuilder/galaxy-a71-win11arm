#!/usr/bin/env python3
"""Stdlib harness for GPUWIN lane (acpi/GPUWIN-AUDIT.md).

Live vendor+merged8 grep: GPU0 (QCOM143A+_SUB), MON0 no-HID,
adjacent MMU0/MMU1 (QCOM1409+_SUB) / IMM0/IMM1 (QCOM149B+_SUB),
MDP/DSI/DSS/DISP/MDSS/DPU/PANEL/ADRENO/KGSL negatives, PSUB
SEC07150; vendor 110-INF census (gpu/adreno/kgsl/display/dsi/mdp
tokens: path 0 / HWID-only 0 / Class 1), Display-class == qcdx
only, SEC counts qcdx 1 / qciommu 0 / qcsmmu 0, plain bound
143A/149B, REV 1409, qcdx SEC DEV line, moorea-a71 patch adds
the 143A SEC line x1, NEGATIVE patch verdict (no gpuwin patch).
Seed: flip QCOM143A->QCOM9999 in tmp copy of qcdx7150.inf under
tmp/phase-gpuwin/test-gpuwin-seed/; bound check must FAIL.
--seed-only exits 1 with SEED-ONLY RESULT: FAIL (expected...)
when the flipped copy correctly fails. Own scratch removed.
"""
import argparse
import pathlib
import re
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DSL = ROOT / "acpi/merged8/a71-merged8.dsl"
VENDOR = ROOT / "vendor/drivers"
AUDIT = ROOT / "acpi/GPUWIN-AUDIT.md"
SCRATCH = ROOT / "tmp/phase-gpuwin/test-gpuwin-seed"
TOKS = ["gpu", "adreno", "kgsl", "display", "dsi", "mdp"]
CORE = {"GPU0": ("QCOM143A", True)}
ADJ = {
    "MMU0": ("QCOM1409", True), "MMU1": ("QCOM1409", True),
    "IMM0": ("QCOM149B", True), "IMM1": ("QCOM149B", True),
}
NEG_DEVS = ("MDP", "DSI", "DSS", "DISP", "MDSS", "DPU", "PANEL",
            "ADRENO", "KGSL")
QCDX = "Drivers/Graphics/DXKM/qcdx7150.inf"
QIOMMU = "Drivers/SOC/IOMMU/qciommu7150.inf"
QSMMU = "Drivers/SOC/SMMU/qcsmmu7150.inf"
FAILs = []


def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg)
    if not cond:
        FAILs.append(msg)
    return cond


def decode(raw):
    if raw[:2] == b"\xff\xfe" or raw.count(b"\x00") > len(raw) * 0.2:
        return raw.decode("utf-16le", errors="ignore")
    return raw.decode("utf-8", errors="ignore")


def read_inf(p):
    return decode(p.read_bytes())


def parse_dsl():
    lines = DSL.read_text(errors="ignore").splitlines()
    devs = {}
    for i, l in enumerate(lines):
        m = re.search(r"Device\s*\(\s*([A-Za-z0-9_]+)\s*\)", l)
        if not m:
            continue
        name, hid, sub = m.group(1), None, False
        for j in range(i + 1, min(i + 25, len(lines))):
            if re.search(r"Device\s*\(", lines[j]):
                break
            if hid is None:
                mh = re.search(r'_HID,\s*"([^"]+)"', lines[j])
                if mh:
                    hid = mh.group(1)
            if "Alias (\\_SB.PSUB, _SUB)" in lines[j]:
                sub = True
        devs.setdefault(name, (hid, sub, i + 1))
    return lines, devs


def bound_plain_ok(text):
    return "ACPI\\QCOM143A" in text


def seed_segment():
    src = VENDOR / QCDX
    text = read_inf(src)
    if SCRATCH.exists():
        shutil.rmtree(SCRATCH)
    SCRATCH.mkdir(parents=True)
    try:
        flipped = text.replace("QCOM143A", "QCOM9999")
        dst = SCRATCH / "qcdx7150.inf"
        dst.write_text(flipped, encoding="utf-8")
        ok_live = bound_plain_ok(text)
        ok_flip = bound_plain_ok(dst.read_text(encoding="utf-8"))
        print(f"seed: live_bound={ok_live} flipped_bound={ok_flip} "
              f"copy={dst.relative_to(ROOT)}")
        return ok_live and not ok_flip
    finally:
        if SCRATCH.exists():
            shutil.rmtree(SCRATCH)
        parent = SCRATCH.parent
        if parent.exists() and not any(parent.iterdir()):
            parent.rmdir()


def patch_sec_count(rel, needle):
    p = ROOT / "patches" / rel
    if not p.is_file():
        return -1
    return sum(1 for ln in p.read_text(errors="ignore").splitlines()
               if ln.startswith("+") and not ln.startswith("+++")
               and needle in ln)


def class_of(txt):
    m = re.search(r"^\s*Class\s*=\s*([^\s;]+)", txt, re.M | re.I)
    return m.group(1) if m else ""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed-only", action="store_true")
    args = ap.parse_args()

    if args.seed_only:
        ok = seed_segment()
        if ok:
            print("SEED-ONLY RESULT: FAIL (expected: flipped QCOM9999 "
                  "must fail bound check)")
            return 1
        print("SEED-ONLY RESULT: PASS (unexpected: flipped copy still bound)")
        return 0

    # --- merged8 inventory ---
    check(DSL.is_file(), f"merged8 DSL exists: {DSL.relative_to(ROOT)}")
    lines, devs = parse_dsl()
    check('Name (PSUB, "SEC07150")' in "\n".join(lines), "PSUB SEC07150 present")
    for group, label in ((CORE, "core"), (ADJ, "adjacent")):
        for name, (hid, sub) in sorted(group.items()):
            got = devs.get(name)
            check(got is not None and got[:2] == (hid, sub),
                  f"{label} \\_SB.{name} HID={hid} _SUB={sub} (got {got})")
    check(devs.get("MON0", (None,))[0] is None,
          "MON0 no _HID (got %r)" % (devs.get("MON0"),))
    for neg in NEG_DEVS:
        check(neg not in devs, f"negative: no Device({neg}) in merged8")

    # --- vendor census ---
    check(VENDOR.is_dir(), f"vendor/drivers exists: {VENDOR.relative_to(ROOT)}")
    infs = sorted(VENDOR.rglob("*.inf")) if VENDOR.is_dir() else []
    check(len(infs) == 110, f"vendor INF total == 110 (got {len(infs)})")
    texts = {str(p.relative_to(VENDOR)): read_inf(p) for p in infs}
    path_tok, hwid_only, class_tok = set(), set(), set()
    display_class = set()
    for rel, txt in texts.items():
        low = rel.lower()
        if class_of(txt).lower() == "display":
            display_class.add(rel)
        if any(t in low for t in TOKS):
            path_tok.add(rel)
            continue
        hit = False
        for ln in txt.splitlines():
            s = ln.split(";", 1)[0].strip()
            if re.match(r"%[^%]+%\s*=", s) and "," in s:
                hw = s.split(",", 1)[-1].lower()
                if any(t in hw for t in TOKS):
                    hit = True
                    break
        if hit:
            hwid_only.add(rel)
        if any(t in class_of(txt).lower() for t in TOKS):
            class_tok.add(rel)
    check(path_tok == set(), f"path-token set empty (got {sorted(path_tok)})")
    check(hwid_only == set(), f"HWID-token-only set empty (got {sorted(hwid_only)})")
    check(class_tok == {QCDX}, f"Class-token set == {{qcdx}} (got {sorted(class_tok)})")
    check(display_class == {QCDX},
          f"Display-class INFs == {{qcdx}} only (got {sorted(display_class)})")

    sec_expect = {QCDX: 1, QIOMMU: 0, QSMMU: 0}
    for rel, n in sorted(sec_expect.items()):
        c = sum(1 for ln in texts.get(rel, "").splitlines() if "SEC07150" in ln)
        check(c == n, f"SEC07150 count == {n}: {rel} (got {c})")

    # --- binder lines ---
    qcdx = texts.get(QCDX, "")
    for needle in ("ACPI\\QCOM143A",
                   "ACPI\\VEN_QCOM&DEV_143A",
                   "ACPI\\VEN_QCOM&DEV_143A&REV_0D13",
                   "ACPI\\VEN_QCOM&DEV_143A&REV_0912",
                   "ACPI\\VEN_QCOM&DEV_143A&SUBSYS_IDP07150",
                   "ACPI\\VEN_QCOM&DEV_143A&SUBSYS_SEC07150",
                   "ACPI\\VEN_QCOM&DEV_143A&SUBSYS_IDPA7150",
                   "Qualcomm(R) Adreno(TM) 618 GPU"):
        check(needle in qcdx, f"qcdx line: {needle}")
    check("ACPI\\QCOM149B" in texts.get(QIOMMU, ""),
          "plain bound ACPI\\QCOM149B in qciommu7150.inf")
    qsmmu = texts.get(QSMMU, "")
    check(qsmmu.count("ACPI\\VEN_QCOM&DEV_1409&REV_0001") == 2,
          "qcsmmu REV_0001 lines == 2")
    check("ACPI\\QCOM1409" not in qsmmu, "qcsmmu has no plain ACPI\\QCOM1409 line")
    check(all("kgsl" not in t.lower() and "dsi" not in t.lower()
              for t in texts.values()),
          "kgsl/dsi tokens absent in all 110 vendor INF texts")

    # --- SEC provenance: stack #1 already adds the qcdx SEC line ---
    check(patch_sec_count("moorea-a71-subsys.patch",
                          "DEV_143A&SUBSYS_SEC07150") == 1,
          "moorea-a71-subsys.patch adds 143A SEC line x1")

    # --- audit + patch verdict tokens ---
    check(AUDIT.is_file(), "audit exists: acpi/GPUWIN-AUDIT.md")
    if AUDIT.is_file():
        at = AUDIT.read_text(errors="ignore")
        for hid in ("QCOM143A", "QCOM149B", "QCOM1409"):
            check(hid in at, f"audit mentions HID {hid}")
        check("Patch verdict: NEGATIVE" in at, "audit patch verdict NEGATIVE token")
    check(not (ROOT / "patches/gpuwin-subsys-fix.patch").exists(),
          "no patches/gpuwin-subsys-fix.patch (NEGATIVE)")

    # seed segment (in-harness: flipped copy must fail, live passes)
    check(seed_segment(), "seed: flipped QCOM9999 tmp INF copy FAILS bound check")

    print(f"RESULT: {'PASS' if not FAILs else 'FAIL'} "
          f"({len(FAILs)} failures, infs={len(infs)})")
    return 1 if FAILs else 0


if __name__ == "__main__":
    sys.exit(main())
