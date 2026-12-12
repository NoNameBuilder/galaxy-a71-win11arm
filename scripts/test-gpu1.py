#!/usr/bin/env python3
"""GPU1 harness. Stdlib only, nice -n 10, read-only live asserts.

default                 validate GPU1-AUDIT.md + logs, run merged9 checker
                        (scripts/check-acpi.py must rc0 RESULT PASS), live
                        GPU-token asserts matching the audit (GPU0 scope +
                        MDSS-only _CRS gap in merged9, IMM/MMU scopes,
                        vendor INF census: 110 INFs, Display-class only
                        qcdx7150.inf, Models lines, GMU hits==0, .mbn
                        CopyFiles, DXKM binaries present). Scratch
                        tmp/phase-gpu1/ must be absent before and after.
--seed                  write flipped-token copy of GPU1-AUDIT.md under
                        tmp/phase-gpu1/, validate it must FAIL; exits 1 by
                        design (run pre-cleanup, then remove scratch, rerun).
Exit 0=PASS 1=FAIL.
"""
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-gpu1"
NICE = shutil.which("nice") or "/usr/bin/nice"

NEEDLES = [
    "GPU-GAP-NAMED",
    "Device (GPU0)",
    "QCOM143A",
    "QCOM149B",
    "QCOM1409",
    "0x0AE00000",
    "0x00151000",
    "0x05000000",
    "0x0003F010",
    "0x0000014C",
    "SUBSYS_SEC07150",
    "qciommu7150.inf:40",
    "qcsmmu7150.inf:44,47",
    "qcdxkmsuc7150.mbn",
    "qcvss7150.mbn",
    "qcdxkm7150.sys",
    "GmuPwrStart",
    "SubsystemLoad\\GFXSUC",
    "DisplayDxe.efi",
    "USE_CUSTOM_DISPLAY_DRIVER = 1",
    "A71KeysDxe",
    "SUMMARY pass=74 fail=0 warn=38",
    "RESULT PASS",
    "3 INFs",
    "gmu_token_hits_all_infs=0",
    "display_class_infs=[qcdx7150.inf]",
    "Patch SPEC",
]
LOG_NEEDLES = {
    "logs/phase-gpu1-census.log": [
        "inf_total=110",
        "display_class_infs=['vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf']",
        "gmu_token_hits_all_infs=0",
        "ACPI\\QCOM143A",
        "ACPI\\QCOM149B",
        "DEV_1409&REV_0001",
        "qcdxkmsuc7150.mbn",
    ],
    "logs/phase-gpu1-merged9-checker.log": [
        "SUMMARY pass=74 fail=0 warn=38",
        "RESULT PASS",
    ],
}
DEP10 = ["MMU0", "MMU1", "IMM0", "IMM1", "PEP0", "PMIC", "PILC", "RPEN", "TREE", "SCM0"]


def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]


def read_or_fail(path):
    try:
        return path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return None


def inf_text(p):
    b = p.read_bytes()
    return b.decode("utf-16", errors="replace") if b[:2] in (b"\xff\xfe", b"\xfe\xff") \
        else b.decode("utf-8", errors="replace")


def live_asserts(fails):
    # merged9 checker rc0
    try:
        r = subprocess.run([NICE, "-n", "10", "python3", str(ROOT / "scripts/check-acpi.py"),
                            str(ROOT / "acpi/merged9/a71-merged9.dsl")],
                           cwd=str(ROOT), capture_output=True, text=True, timeout=300)
        ok = r.returncode == 0 and "RESULT PASS" in (r.stdout + r.stderr)
        print(f"merged9-checker rc={r.returncode} result_pass={int('RESULT PASS' in (r.stdout + r.stderr))}")
        if not ok:
            print(f"FAIL merged9 checker not rc0/PASS: head={(r.stdout + r.stderr)[:300]!r}")
            fails.append("merged9-checker")
        else:
            print("ok   merged9 checker rc0 RESULT PASS")
    except Exception as e:
        print(f"FAIL merged9 checker error: {e}")
        fails.append("merged9-checker-error")

    # merged9 GPU token asserts (gap: _CRS MDSS-only, no KGSL window in GPU0 block)
    dsl = (ROOT / "acpi/merged9/a71-merged9.dsl").read_text(errors="replace")

    def block(name, nxt):
        i = dsl.find(f"Device ({name})")
        if i < 0:
            return ""
        j = dsl.find(f"Device ({nxt})", i) if nxt else i + 6000
        return dsl[i:j if j > 0 else i + 6000]

    gpu0 = block("GPU0", "ADC1")
    checks = [
        ("gpu0-hid", '"QCOM143A"' in gpu0),
        ("gpu0-hrv", "0x7C" in gpu0),
        ("gpu0-sub-alias", "_SUB" in gpu0),
        ("gpu0-crs-mdss", "0x0AE00000" in gpu0 and "0x00151000" in gpu0),
        ("gpu0-dep10", all(f"\\_SB.{t}" in gpu0 for t in DEP10)),
        ("gpu0-gap-no-kgsl-window", "0x05000000" not in gpu0),
        ("imm0-149b", '"QCOM149B"' in block("IMM0", "IMM1")),
        ("imm1-149b", '"QCOM149B"' in block("IMM1", "GPU0")),
        ("mmu0-1409", '"QCOM1409"' in block("MMU0", None)),
        ("mmu1-adreno-smmu-window", "0x05040000" in block("MMU1", None)),
    ]
    for label, ok in checks:
        print(f"{'ok  ' if ok else 'FAIL'} gpu-token {label}")
        if not ok:
            fails.append(f"gpu-token-{label}")

    # vendor INF census asserts
    infs = sorted((ROOT / "vendor/drivers").rglob("*.inf"))
    disp = []
    gmu_hits = 0
    texts = {}
    for p in infs:
        t = inf_text(p)
        texts[p] = t
        if re.search(r"Class\s*=\s*Display\b", t, re.I):
            disp.append(str(p.relative_to(ROOT)))
        gmu_hits += len(re.findall(r"GMU", t)) + len(re.findall(r"gmu", t))
    qcdx = ROOT / "vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf"
    qiommu = ROOT / "vendor/drivers/Drivers/SOC/IOMMU/qciommu7150.inf"
    qsmmu = ROOT / "vendor/drivers/Drivers/SOC/SMMU/qcsmmu7150.inf"
    qtexts = {str(qcdx): texts.get(qcdx, ""), str(qiommu): texts.get(qiommu, ""), str(qsmmu): texts.get(qsmmu, "")}
    dxkm = ROOT / "vendor/drivers/Drivers/Graphics/DXKM"
    vchecks = [
        ("inf-total-110", len(infs) == 110),
        ("display-class-only-qcdx", disp == ["vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf"]),
        ("gmu-token-hits-0", gmu_hits == 0),
        ("qcdx-plain-143a", r"ACPI\QCOM143A" in qtexts[str(qcdx)]),
        ("qcdx-sec-143a", "SUBSYS_SEC07150" in qtexts[str(qcdx)]),
        ("qcdx-mbn-copyfiles", "qcdxkmsuc7150.mbn" in qtexts[str(qcdx)] and "qcvss7150.mbn" in qtexts[str(qcdx)]),
        ("qiommu-149b-plain", r"ACPI\QCOM149B" in qtexts[str(qiommu)]),
        ("qsmmu-1409-rev", r"DEV_1409&REV_0001" in qtexts[str(qsmmu)]),
        ("dxkm-sys-present", (dxkm / "qcdxkm7150.sys").is_file()),
        ("dxkm-mbns-present", (dxkm / "qcdxkmsuc7150.mbn").is_file() and (dxkm / "qcvss7150.mbn").is_file()),
        ("dxkm-cat-present", (dxkm / "qcdx7150.cat").is_file()),
    ]
    print(f"census inf_total={len(infs)} display_class={disp} gmu_hits={gmu_hits}")
    for label, ok in vchecks:
        print(f"{'ok  ' if ok else 'FAIL'} vendor {label}")
        if not ok:
            fails.append(f"vendor-{label}")


def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    if arg == "--seed":
        text = read_or_fail(ROOT / "GPU1-AUDIT.md")
        if text is None:
            return 1
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "audit-seed.md"
        seed_path.write_text(text.replace("QCOM143A", "QCOM9999"))
        fails = validate(seed_path.read_text(errors="replace"))
        print(f"seed: flipped QCOM143A->QCOM9999 in {seed_path}: rejects={len(fails)}")
        for f in fails:
            print(f"  {f}")
        print("RESULT FAIL (seed, expected)" if fails else "RESULT FAIL (seed): flip NOT detected")
        return 1
    if arg:
        text = read_or_fail(Path(arg))
        if text is None:
            return 1
        fails = validate(text)
        for f in fails:
            print(f"FAIL {f}")
        print("PASS" if not fails else "FAIL")
        return 0 if not fails else 1

    fails = []
    text = read_or_fail(ROOT / "GPU1-AUDIT.md")
    if text is None:
        return 1
    fails += validate(text)
    flips = [
        ("GPU-GAP-NAMED", "GPU-BINDABLE", "verdict"),
        ("gmu_token_hits_all_infs=0", "gmu_token_hits_all_infs=7", "gmu hits"),
        ("0x0000014C", "0x00000999", "kgsl irq"),
        ("SUMMARY pass=74 fail=0 warn=38", "SUMMARY pass=74 fail=3 warn=38", "checker summary"),
    ]
    for old, new, label in flips:
        if old not in text:
            print(f"FAIL seed(internal): {label} token absent, cannot flip")
            fails.append(f"seed-internal-{label}")
        elif validate(text.replace(old, new)):
            print(f"ok   seed(internal): flipped {label} rejected")
        else:
            print(f"FAIL seed(internal): flipped {label} accepted")
            fails.append(f"seed-internal-{label}")
    for rel, needles in LOG_NEEDLES.items():
        lt = read_or_fail(ROOT / rel)
        if lt is None:
            fails.append(f"log-missing:{rel}")
            continue
        for n in needles:
            if n not in lt:
                print(f"FAIL missing log token in {rel}: {n[:80]}")
                fails.append(f"log:{rel}:{n[:40]}")
    preexisting = SCRATCH.exists() and any(SCRATCH.iterdir())
    if preexisting:
        print(f"FAIL scratch still present: {SCRATCH} (cleanup pending; remove it, then rerun)")
        fails.append("scratch-present")
    else:
        live_asserts(fails)
        if SCRATCH.exists():
            print(f"FAIL scratch still present after live asserts: {SCRATCH}")
            fails.append("scratch-present-after")
        else:
            print(f"ok   scratch absent: {SCRATCH}")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
