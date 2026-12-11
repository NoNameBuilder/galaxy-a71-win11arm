#!/usr/bin/env python3
"""QCOM1409 (MMU0/MMU1 SMMU) _HRV bind harness (stdlib only).

Pre-cleanup mode: if tmp/phase-smmu7150/moorea/.../qcsmmu7150.inf exists
(clone via `git clone https://github.com/Project-Aloha/windows_silicon_qcom_moorea`
@3a2f39bc612f648c1e12c6dfa38821229b0e95c7), Models lines are decoded from it
(UTF-16LE). Standalone post-cleanup mode: the two decoded Models lines are
embedded below as asserted constants (source: qcsmmu7150.inf:44,47 @3a2f39b,
see acpi/SMMU7150-AUDIT.md) and checked structurally (both REV_0001, no
plain/SUBSYS line) without the clone.

Checks:
  1. perfect2 MMU0/MMU1 present, _HID QCOM1409, _CRS windows/IRQs parsed.
  2. INF requirement derived from Models REV suffix (REV_0001 -> _HRV 0x0001;
     MS Learn: REV_rrrr segment comes from _HRV 0xRRRR).
  3. Unpatched perfect2 _HRV (SVMJ alias) does NOT bind (expected FAIL proof).
  4. patches/smmu-hrv-complete.patch temp-applied to a perfect2 copy:
     iasl 0 errors; patched _HRV == required for MMU0 and MMU1.
  5. MMU windows/IRQs subset of DT (sm7150.dtsi apps_smmu/adreno_smmu,
     GIC_SPI + 32 = ACPI GSI).

Usage:
  python3 scripts/test-smmu-hrv.py            # PASS expected, exit 0
  python3 scripts/test-smmu-hrv.py --seed-hrv-ffff   # _HRV flipped to 0xFFFF
                                                # in temp copy -> exit 1 (FAIL)
Exit: 0 PASS, 1 FAIL, 2 missing input/tool.
"""
import argparse
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-smmu7150" / "harness-scratch"
DEFAULT_DSL = ROOT / "acpi/perfect2/a71-perfect2.dsl"
DEFAULT_PATCH = ROOT / "patches/smmu-hrv-complete.patch"
DEFAULT_DTS = Path("/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi")
DEFAULT_INF = ROOT / "tmp/phase-smmu7150/moorea/Drivers/SOC/SMMU/qcsmmu7150.inf"

# Embedded decoded fixture (post-cleanup standalone mode):
# qcsmmu7150.inf @3a2f39bc612f648c1e12c6dfa38821229b0e95c7, lines 44,47.
INF_MODELS_FIXTURE = [
    r"%SMMU.DeviceDesc% = SMMU_Device_7150_TI, ACPI\VEN_QCOM&DEV_1409&REV_0001",
    r"%SMMU.DeviceDesc% = SMMU_Device_7150, ACPI\VEN_QCOM&DEV_1409&REV_0001",
]

fails = []


def check(label, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'} {label} {detail}".rstrip())
    if not ok:
        fails.append(label)


def brace_block(text, start):
    """Text of brace-delimited block starting at/after index start."""
    i = text.index("{", start)
    depth = 0
    for j in range(i, len(text)):
        if text[j] == "{":
            depth += 1
        elif text[j] == "}":
            depth -= 1
            if depth == 0:
                return text[i:j + 1]
    raise ValueError("unbalanced braces")


def parse_int(tok):
    tok = tok.strip()
    return int(tok, 16) if tok.lower().startswith("0x") else int(tok)


def device_info(text, name):
    m = re.search(rf"\bDevice\s*\(\s*{name}\s*\)", text)
    if not m:
        return None
    blk = brace_block(text, m.start())
    hid = re.search(r'Name\s*\(\s*_HID\s*,\s*"([^"]+)"', blk)
    hrv_name = re.search(r"Name\s*\(\s*_HRV\s*,\s*(0x[0-9A-Fa-f]+|\d+|Zero|One)\s*\)", blk)
    hrv_alias = re.search(r"Alias\s*\(\s*\\_SB\.([A-Za-z0-9_]+)\s*,\s*_HRV\s*\)", blk)
    sub = re.search(r"Alias\s*\(\s*\\_SB\.([A-Za-z0-9_]+)\s*,\s*_SUB\s*\)", blk)
    mem = re.search(r"Memory32Fixed\s*\(\s*\w+,\s*(0x[0-9A-Fa-f]+),\s*(0x[0-9A-Fa-f]+)", blk)
    irqs = [parse_int(x) for x in re.findall(r"Interrupt\s*\([^)]*\)\s*\{\s*([0-9xA-Fa-f]+)\s*\}", blk)]
    info = {
        "hid": hid.group(1) if hid else None,
        "sub_alias": sub.group(1) if sub else None,
        "mem": (parse_int(mem.group(1)), parse_int(mem.group(2))) if mem else None,
        "irqs": irqs,
    }
    if hrv_name:
        v = hrv_name.group(1)
        info["hrv_direct"] = {"Zero": 0, "One": 1}.get(v, parse_int(v))
        info["hrv_alias"] = None
    elif hrv_alias:
        info["hrv_alias"] = hrv_alias.group(1)
        info["hrv_direct"] = None
    else:
        info["hrv_alias"] = info["hrv_direct"] = None
    return info


def resolve_hrv(text, info):
    if info is None:
        return None
    if info["hrv_direct"] is not None:
        return info["hrv_direct"]
    if info["hrv_alias"]:
        m = re.search(rf"Name\s*\(\s*{re.escape(info['hrv_alias'])}\s*,\s*(0x[0-9A-Fa-f]+|\d+)\s*\)", text)
        return parse_int(m.group(1)) if m else None
    return None


def dt_node(text, label):
    m = re.search(rf"\b{re.escape(label)}\s*:", text)
    if not m:
        return None
    blk = brace_block(text, m.start())
    reg = re.search(r"\breg\s*=\s*<([^>]*)>", blk)
    nums = [parse_int(x) for x in re.findall(r"0x[0-9A-Fa-f]+|\d+", reg.group(1))] if reg else []
    window = (nums[1], nums[3]) if len(nums) >= 4 else None
    irqs = sorted({parse_int(x) + 32 for x in re.findall(r"GIC_SPI\s+(\d+)", blk)})
    compat = re.findall(r'"([^"]+)"', re.search(r"compatible\s*=\s*([^;]+);", blk).group(1)) if re.search(r"compatible\s*=\s*([^;]+);", blk) else []
    return {"window": window, "acpi_irqs": irqs, "compatible": compat}


def inf_models(inf_path):
    if inf_path and inf_path.exists():
        raw = inf_path.read_bytes()
        text = raw.decode("utf-16") if raw[:2] == b"\xff\xfe" else raw.decode("utf-8", "replace")
        lines = [ln.strip() for ln in text.splitlines() if "DEV_1409" in ln]
        return lines, f"clone {inf_path}"
    return INF_MODELS_FIXTURE, "embedded fixture (qcsmmu7150.inf:44,47 @3a2f39b)"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dsl", type=Path, default=DEFAULT_DSL)
    ap.add_argument("--patch", type=Path, default=DEFAULT_PATCH)
    ap.add_argument("--dts", type=Path, default=DEFAULT_DTS)
    ap.add_argument("--inf", type=Path, default=DEFAULT_INF)
    ap.add_argument("--seed-hrv-ffff", action="store_true",
                    help="flip patched _HRV to 0xFFFF in temp copy; bind asserts must FAIL")
    args = ap.parse_args()

    for p in (args.dsl, args.patch, args.dts):
        if not p.exists():
            print(f"FAIL missing-input {p}")
            return 2
    if not shutil.which("iasl") or not shutil.which("patch"):
        print("FAIL missing-tool iasl/patch")
        return 2

    text = args.dsl.read_text()
    dts_text = args.dts.read_text()

    # 1. parse perfect2 MMU0/MMU1
    infos = {n: device_info(text, n) for n in ("MMU0", "MMU1")}
    for n, info in infos.items():
        check(f"{n}-present-hid", info is not None and info["hid"] == "QCOM1409",
              f"hid={info['hid'] if info else None} mem={info['mem'] if info else None} "
              f"irqs={len(info['irqs']) if info else 0} sub_alias={info['sub_alias'] if info else None}")

    # PSUB value (for generated SUBSYS id shape)
    m = re.search(r'Name\s*\(\s*PSUB\s*,\s*"([^"]+)"', text)
    psub = m.group(1) if m else None
    print(f"INFO PSUB={psub}")

    # 2. INF requirement from Models suffix
    models, mode = inf_models(args.inf)
    print(f"INFO inf-mode={mode}")
    for ln in models:
        print(f"INFO inf-models: {ln}")
    hwids = [ln.rsplit(",", 1)[-1].strip() for ln in models]
    revs = {re.search(r"&REV_([0-9A-Fa-f]{4})$", h).group(1).upper() for h in hwids if "&REV_" in h}
    plain = [h for h in hwids if "&REV_" not in h and "&SUBSYS_" not in h]
    subsys = [h for h in hwids if "SUBSYS_" in h]
    check("inf-models-2-rev0001-only",
          len(hwids) == 2 and revs == {"0001"} and not plain and not subsys,
          f"hwids={hwids}")
    required = int(next(iter(revs)), 16) if len(revs) == 1 else None
    print(f"INFO required _HRV=0x{required:04X}" if required is not None else "INFO required _HRV=unknown")

    def generated_ids(info, hrv):
        # MS Learn descending patterns; _SUB present iff alias, _HRV iff resolves.
        ids = []
        base = r"ACPI\VEN_QCOM&DEV_1409"
        if info["sub_alias"] and psub and hrv is not None:
            ids.append(f"{base}&SUBSYS_{psub}&REV_{hrv:04X}")
        if info["sub_alias"] and psub:
            ids.append(f"{base}&SUBSYS_{psub}")
        if hrv is not None:
            ids.append(f"{base}&REV_{hrv:04X}")
        ids.append(base)
        ids.append(r"ACPI\QCOM1409")
        return ids

    def binds(info, hrv):
        return any(g in hwids for g in generated_ids(info, hrv)) if hrv is not None else False

    # 3. unpatched perfect2 must NOT bind (SVMJ=0xFFFF vs REV_0001-only INF)
    for n, info in infos.items():
        hrv0 = resolve_hrv(text, info)
        print(f"INFO unpatched {n} _HRV={hrv0:#06x} via-alias={info['hrv_alias']}"
              if info else f"INFO unpatched {n} missing")
        check(f"unpatched-{n}-bind-fails", info is not None and not binds(info, hrv0),
              f"hrv={hrv0:#06x} generated={generated_ids(info, hrv0) if info else []}")

    # 4. temp-apply patch to perfect2 copy (/home/signalss/.../tmp scratch only)
    if SCRATCH.exists():
        shutil.rmtree(SCRATCH)
    tree = SCRATCH / "tree"
    dest = tree / "acpi/perfect2"
    dest.mkdir(parents=True)
    shutil.copyfile(args.dsl, dest / "a71-perfect2.dsl")
    cp = subprocess.run(["patch", "-p1", "-d", str(tree), "-i", str(args.patch)],
                        capture_output=True, text=True)
    print(cp.stdout + cp.stderr)
    check("patch-applies", cp.returncode == 0, f"rc={cp.returncode}")
    if cp.returncode != 0:
        print(f"RESULT FAIL fails={fails}")
        return 1
    patched_path = dest / "a71-perfect2.dsl"
    patched = patched_path.read_text()
    if args.seed_hrv_ffff:
        patched = patched.replace("Name (_HRV, 0x0001)", "Name (_HRV, 0xFFFF)")
        patched_path.write_text(patched)
        print("INFO SEED: temp copy _HRV flipped 0x0001 -> 0xFFFF")

    # 5. iasl 0 errors on patched copy
    proc = subprocess.run(["iasl", "-p", str(SCRATCH / "DSDT-smmu-hrv"), str(patched_path)],
                          capture_output=True, text=True)
    out = proc.stdout + proc.stderr
    print(out[-2000:])
    mm = re.search(r"Compilation (?:successful|failed)\. (\d+) Errors?", out)
    errors = int(mm.group(1)) if mm else -1
    check("iasl-0-errors", proc.returncode == 0 and errors == 0, f"rc={proc.returncode} errors={errors}")
    check("aml-produced", (SCRATCH / "DSDT-smmu-hrv.aml").exists())

    # 6. patched _HRV binds REV_0001 INF (both MMUs)
    for n in ("MMU0", "MMU1"):
        pinfo = device_info(patched, n)
        hrv = resolve_hrv(patched, pinfo) if pinfo else None
        ok = pinfo is not None and hrv == required and binds(pinfo, hrv)
        check(f"patched-{n}-hrv-binds", ok,
              f"hrv={hrv:#06x} required=0x{required:04X} generated={generated_ids(pinfo, hrv) if pinfo else []}"
              if hrv is not None else f"hrv=None required=0x{required:04X}")

    # 7. windows/IRQs subset of DT
    for n, label in (("MMU0", "apps_smmu"), ("MMU1", "adreno_smmu")):
        info = infos[n]
        dt = dt_node(dts_text, label)
        if info is None or dt is None or dt["window"] is None:
            check(f"{n}-dt-subset", False, f"info={info is not None} dt={dt}")
            continue
        win_ok = info["mem"] == dt["window"]
        irq_ok = set(info["irqs"]) <= set(dt["acpi_irqs"])
        print(f"INFO {n} DT {label} compat={dt['compatible']} window={dt['window']} "
              f"acpi_irq_n={len(dt['acpi_irqs'])}")
        check(f"{n}-dt-subset", win_ok and irq_ok,
              f"mem={info['mem']} dt={dt['window']} irqs={len(info['irqs'])} "
              f"missing={sorted(set(info['irqs']) - set(dt['acpi_irqs']))}")

    print(f"RESULT {'FAIL' if fails else 'PASS'} fails={fails}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
