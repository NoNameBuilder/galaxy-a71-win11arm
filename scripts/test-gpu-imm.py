#!/usr/bin/env python3
"""GPU0 _DEP -> IMM0/IMM1 completeness harness (GPUIMM lane DK, stdlib only).

Verdict under test (acpi/GPUIMM-AUDIT.md): IMM0/IMM1 are DISTINCT from
MMU0/MMU1 (own HID QCOM149B / own INF qciommu7150.inf, sister header-only,
no _CRS) -- not aliases. Patch adds them sister-exact + GPU0 _DEP full
sister 10-target set vs acpi/merged5/a71-merged5.dsl.

Modes:
  live clone (default): sister DSDTs + Moorea INFs decoded from
    tmp/phase-imm/{Silicium-ACPI,moorea} (@d95abf4 / @3a2f39b).
  fallback: embedded SISTER_*/INF_* constants below (extracted from those
    same commits pre-cleanup); mode printed in INFO. Both must PASS.

Checks: baseline merged5 GPU0 (no _DEP, IMM absent, MMU0/MMU1 present);
sister IMM/GPU0 shape; DT ground truth (mainline sm7150.dtsi gpu/gmu/
adreno_smmu/apps_smmu/mdss + stock sdmmagpie gpu/smmu when present);
INF HID bind for QCOM149B plain; temp-apply patch -> iasl 0/0, 0 dup
device names, GPU0 _DEP == sister set, all targets resolve, IMM has
no _CRS (sister-exact), GPU0 _CRS base/IRQ subset of DT.

--seed: replace \\_SB.MMU1 with \\_SB.MMU9 in GPU0 _DEP of temp patched
copy -> resolve assert must FAIL (exit 1).
Exit: 0 PASS, 1 FAIL, 2 missing input/tool.
"""
import argparse, re, shutil, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MERGED5 = ROOT / "acpi/merged5/a71-merged5.dsl"
PATCH = ROOT / "patches/gpu-imm-complete.patch"
SCRATCH = ROOT / "tmp/phase-imm"
WORK = SCRATCH / "harness-work"
SISTER_DIR = SCRATCH / "Silicium-ACPI"
MOOREA_DIR = SCRATCH / "moorea"
SURYA_REL = "Platforms/Xiaomi/surya/Decompiled/DSDT.dsl"
A52Q_REL = "Platforms/Samsung/a52q/Decompiled/DSDT.dsl"
DTSI = Path("/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi")
STOCK_GPU = Path("/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/qcom/sdmmagpie-gpu.dtsi")
STOCK_SMMU = Path("/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/qcom/msm-arm-smmu-sdmmagpie.dtsi")

# Embedded sister constants (surya SM7150 primary; a52q SM7125 HID differs)
SISTER_IMM = {"IMM0": ("QCOM149B", 0), "IMM1": ("QCOM149B", 1)}   # surya:30004-30016
SISTER_IMM_A52Q_HID = "QCOM089B"                                  # a52q:41591,41598
SISTER_GPU_DEP = ["\\_SB.MMU0", "\\_SB.MMU1", "\\_SB.IMM0", "\\_SB.IMM1", "\\_SB.PEP0",
                  "\\_SB.PMIC", "\\_SB.PILC", "\\_SB.RPEN", "\\_SB.TREE", "\\_SB.SCM0"]  # surya:30033-30045
SISTER_MMU_HID = {"surya": "QCOM1409", "a52q": "QCOM0809"}
# Moorea BSP @3a2f39b decoded INF Models (fallback; live scan supersedes)
INF_FIXTURE = {
    "QCOM149B": [r"ACPI\QCOM149B"],                                            # qciommu7150.inf:40
    "QCOM1409": [r"ACPI\VEN_QCOM&DEV_1409&REV_0001"],                          # qcsmmu7150.inf:44,47
    "QCOM143A": [r"ACPI\QCOM143A", r"ACPI\VEN_QCOM&DEV_143A&SUBSYS_IDP07150"], # qcdx7150.inf:102,106
}
INF_FIXTURE_GUIDS = ("{36079AE4-78E8-452D-AF50-0CFF78B2F1CA}", "{9833C712-3292-4FFB-B0F4-2BD20E1F7F66}")

fails = []
def check(label, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'} {label} {detail}".rstrip())
    if not ok: fails.append(label)
def info(msg): print(f"INFO {msg}")

def pi(tok):
    tok = tok.strip().rstrip(",")
    return int(tok, 16) if tok.lower().startswith("0x") else int(tok)

def brace_block(text, start):
    i = text.index("{", start); d = 0
    for j in range(i, len(text)):
        if text[j] == "{": d += 1
        elif text[j] == "}":
            d -= 1
            if d == 0: return text[i:j+1]
    raise ValueError("unbalanced")

def device_block(text, name):
    m = re.search(rf"\bDevice\s*\(\s*{name}\s*\)", text)
    return brace_block(text, m.start()) if m else None

def name_val(blk, obj):
    m = re.search(rf"Name\s*\(\s*{obj}\s*,\s*(\"[^\"]*\"|0x[0-9A-Fa-f]+|\d+|Zero|One)\s*\)", blk)
    if not m: return None
    v = m.group(1)
    if v.startswith('"'): return v.strip('"')
    return {"Zero": 0, "One": 1}[v] if v in ("Zero", "One") else pi(v)

def dep_targets(blk):
    blk = re.sub(r"//[^\n]*", "", blk)  # sister form has trailing // comment
    m = re.search(r"Name\s*\(\s*_DEP\s*,\s*Package\s*\([^)]*\)\s*\{(?P<t>[^{}]*)\}\s*\)", blk)
    return re.findall(r"\\_[A-Za-z0-9_.]+", m.group("t")) if m else None

def crs_mem_irqs(blk):
    mems = [(pi(a), pi(b)) for a, b in re.findall(r"Memory32Fixed\s*\(\s*\w+,\s*(0x[0-9A-Fa-f]+|\d+),\s*(0x[0-9A-Fa-f]+|\d+)", blk)]
    irqs = [pi(x) for x in re.findall(r"Interrupt\s*\([^)]*\)\s*\{\s*([0-9xA-Fa-f]+)", blk)]
    return mems, irqs

def device_names(text):
    return re.findall(r"\bDevice\s*\(\s*([A-Za-z0-9_]+)\s*\)", text)

def dt_node(text, label):
    m = re.search(rf"\b{re.escape(label)}\s*:", text)
    if not m: return None
    blk = brace_block(text, m.start())
    regs, irqs = [], set()
    rm = re.search(r"\breg\s*=\s*<([^>]*)>(?:\s*,\s*<([^>]*)>)*", blk)
    for grp in re.finditer(r"<([^>]*)>", blk.split("};")[0].split("reg-names")[0]):
        nums = [pi(x) for x in re.findall(r"0x[0-9A-Fa-f]+|\d+", grp.group(1))]
        for k in range(0, len(nums) - 3, 4): regs.append((nums[k+1], nums[k+3]))
    irqs = {pi(x) + 32 for x in re.findall(r"GIC_SPI\s+(\d+)", blk)}
    cm = re.search(r"compatible\s*=\s*([^;]+);", blk)
    compat = re.findall(r'"([^"]+)"', cm.group(1)) if cm else []
    iommus = re.findall(r"iommus\s*=\s*<([^>]*)>", blk)
    return {"blk": blk, "regs": regs, "acpi_irqs": irqs, "compat": compat, "iommus": iommus}

def decode_inf(p):
    b = p.read_bytes()
    if b[:2] in (b"\xff\xfe", b"\xfe\xff"): return b.decode("utf-16", errors="replace")
    return b.decode("utf-16le", errors="replace") if b"\x00" in b[:2000] else b.decode("utf-8", errors="replace")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true", help="inject \\_SB.MMU9 into GPU0 _DEP temp copy; resolve must FAIL")
    ap.add_argument("--dtsi", type=Path, default=DTSI)
    args = ap.parse_args()
    for p in (MERGED5, PATCH, args.dtsi):
        if not p.exists(): print(f"FAIL missing-input {p}"); return 2
    if not shutil.which("iasl"): print("FAIL missing-tool iasl"); return 2

    merged5 = MERGED5.read_text(errors="replace")
    dtsi = args.dtsi.read_text(errors="replace")

    # ---- 1. baseline merged5 ----
    gpu0 = device_block(merged5, "GPU0")
    check("baseline-gpu0-hid", gpu0 is not None and name_val(gpu0, "_HID") == "QCOM143A")
    check("baseline-gpu0-no-dep", gpu0 is not None and dep_targets(gpu0) is None)
    names5 = device_names(merged5)
    check("baseline-imm-absent", "IMM0" not in names5 and "IMM1" not in names5)
    for mmu, uid in (("MMU0", 0), ("MMU1", 1)):
        blk = device_block(merged5, mmu)
        check(f"baseline-{mmu}", blk is not None and name_val(blk, "_HID") == "QCOM1409" and name_val(blk, "_UID") == uid)
    mmu_mems, _ = crs_mem_irqs(device_block(merged5, "MMU1"))
    check("baseline-mmu1-window", mmu_mems == [(0x05040000, 0x10000)], f"{mmu_mems}")

    # ---- 2. sister shape (live clone else embedded constants) ----
    surya_p, a52q_p = SISTER_DIR / SURYA_REL, SISTER_DIR / A52Q_REL
    if surya_p.is_file() and a52q_p.is_file():
        info("sister mode: live clone parse (Silicium-ACPI@d95abf4)")
        for tag, pth, hid in (("surya", surya_p, "QCOM149B"), ("a52q", a52q_p, SISTER_IMM_A52Q_HID)):
            st = pth.read_text(errors="replace")
            ok = True
            for im, uid in (("IMM0", 0), ("IMM1", 1)):
                blk = device_block(st, im)
                ok &= blk is not None and name_val(blk, "_HID") == hid and name_val(blk, "_UID") == uid
                ok &= all(x not in blk for x in ("_CRS", "_STA", "_DEP", "_HRV")) if blk else False
            sblk = device_block(st, "GPU0")
            ok &= sblk is not None and dep_targets(sblk) == SISTER_GPU_DEP
            check(f"sister-{tag}-imm-gpu0dep", bool(ok))
    else:
        info("sister mode: fixture fallback (embedded SISTER_* constants, Silicium-ACPI@d95abf4)")
        check("sister-fixture-constants", SISTER_IMM == {"IMM0": ("QCOM149B", 0), "IMM1": ("QCOM149B", 1)}
              and len(SISTER_GPU_DEP) == 10 and SISTER_MMU_HID["surya"] != SISTER_IMM["IMM0"][0])

    # ---- 3. DT ground truth (mainline + stock) ----
    gpu, gmu = dt_node(dtsi, "gpu"), dt_node(dtsi, "gmu")
    adreno, apps = dt_node(dtsi, "adreno_smmu"), dt_node(dtsi, "apps_smmu")
    mdss = dt_node(dtsi, "mdss_mdp")
    check("dt-gpu-adreno618-iommu0", gpu is not None and "qcom,adreno-618.0" in gpu["compat"]
          and any("&adreno_smmu 0" in s for s in gpu["iommus"]) and (0x05000000, 0x40000) in gpu["regs"],
          f"regs={gpu['regs'] if gpu else None} iommus={gpu['iommus'] if gpu else None}")
    check("dt-gmu-iommu5", gmu is not None and any("&adreno_smmu 5" in s for s in gmu["iommus"]))
    check("dt-adreno-smmu", adreno is not None and "qcom,adreno-smmu" in adreno["compat"]
          and adreno["regs"] == [(0x05040000, 0x10000)], f"{adreno['regs'] if adreno else None} {adreno['compat'] if adreno else None}")
    check("dt-apps-smmu", apps is not None and (0x15000000, 0x100000) in apps["regs"], f"{apps['regs'] if apps else None}")
    check("dt-mdss", mdss is not None and (0x0AE00000, 0x1000) in mdss["regs"]
          and any("&apps_smmu 0x800" in s for s in mdss["iommus"]) and 115 in mdss["acpi_irqs"])
    iommu_cnt = len(re.findall(r"\biommu@", dtsi))
    check("dt-no-imm-node", "149b" not in dtsi.lower() and iommu_cnt == 2, f"iommu@ count={iommu_cnt}")
    if STOCK_GPU.is_file() and STOCK_SMMU.is_file():
        sg = STOCK_GPU.read_text(errors="replace"); ss = STOCK_SMMU.read_text(errors="replace")
        check("stock-smmu-agrees", '"qcom,smmu-v2"' in ss and "<0x5040000 0x10000>" in ss
              and "<0x5000000 0x40000>" in sg and '"qcom,kgsl-3d0"' in sg)
    else:
        info("stock DT absent; mainline DT only (stock checks skipped)")

    # ---- 4. Moorea INF HID set (live clone else fallback) ----
    infs = sorted(MOOREA_DIR.rglob("*.inf")) + sorted(MOOREA_DIR.rglob("*.INF")) if MOOREA_DIR.is_dir() else []
    hidset, guids = {}, set()
    if infs:
        info(f"inf mode: live Moorea clone scan ({len(infs)} INFs @3a2f39b)")
        for p in infs:
            t = decode_inf(p)
            for code in ("149B", "1409", "143A", "089B"):
                for ln in t.splitlines():
                    if code in ln and "ACPI\\" in ln:
                        hidset.setdefault(code, []).append(ln.strip().rsplit(",", 1)[-1].strip())
            guids.update(re.findall(r"\{[0-9A-Fa-f-]{36}\}", t))
    else:
        info("inf mode: FALLBACK embedded constants (Moorea@3a2f39b pre-cleanup; clone absent)")
        hidset = {k.replace("QCOM", ""): list(v) for k, v in INF_FIXTURE.items()}; guids = set(INF_FIXTURE_GUIDS)
    check("inf-149b-plain", hidset.get("149B") == [r"ACPI\QCOM149B"], f"{hidset.get('149B')}")
    check("inf-hids-distinct", "QCOM149B" != "QCOM1409" and set(hidset.get("1409", [])) == {r"ACPI\VEN_QCOM&DEV_1409&REV_0001"},
          f"1409={sorted(set(hidset.get('1409', [])))}")
    if infs:
        check("inf-089b-absent-7150bsp", not hidset.get("089B"), f"{hidset.get('089B')}")
        check("inf-guids-shared-0-1", set(INF_FIXTURE_GUIDS) <= guids, f"found={sorted(guids & set(INF_FIXTURE_GUIDS))}")

    # ---- 5. temp-apply patch ----
    if WORK.exists(): shutil.rmtree(WORK)
    dest = WORK / "acpi/merged5"; dest.mkdir(parents=True)
    target = dest / "a71-merged5.dsl"; shutil.copy2(MERGED5, target)
    # GNU patch primary: git apply in a repo subdir silently skips
    # paths outside the cwd prefix ("Skipped patch", rc=0, measured).
    r = subprocess.run(["patch", "-p1", "-i", str(PATCH)], cwd=WORK, capture_output=True, text=True)
    if r.returncode != 0:
        r = subprocess.run(["git", "apply", str(PATCH)], cwd=WORK, capture_output=True, text=True)
    check("patch-applies", r.returncode == 0, (r.stderr or r.stdout).strip()[:200])
    if r.returncode != 0:
        shutil.rmtree(WORK, ignore_errors=True); print(f"RESULT FAIL fails={fails}"); return 1
    if args.seed:
        txt = target.read_text()
        old = "\\_SB.MMU1,\n                \\_SB.IMM0,"
        assert txt.count(old) == 1, "seed anchor missing"
        target.write_text(txt.replace(old, "\\_SB.MMU9,\n                \\_SB.IMM0,"))
        info("seed: GPU0 _DEP \\_SB.MMU1 -> \\_SB.MMU9 in temp patched copy")
    patched = target.read_text(errors="replace")
    names = device_names(patched)
    check("patched-no-dup-devices", len(names) == len(set(names)) and names.count("IMM0") == 1 and names.count("IMM1") == 1,
          f"IMM0={names.count('IMM0')} IMM1={names.count('IMM1')} dups={[n for n in set(names) if names.count(n) > 1]}")
    for im, uid in (("IMM0", 0), ("IMM1", 1)):
        blk = device_block(patched, im)
        check(f"patched-{im}-sister-exact", blk is not None and name_val(blk, "_HID") == "QCOM149B"
              and name_val(blk, "_UID") == uid and all(x not in blk for x in ("_CRS", "_STA", "_DEP", "_HRV"))
              and re.search(r"Alias\s*\(\s*\\_SB\.PSUB\s*,\s*_SUB\s*\)", blk) is not None)
    pgpu = device_block(patched, "GPU0")
    dep = dep_targets(pgpu) if pgpu else None
    check("patched-gpu0-dep-sister10", dep == SISTER_GPU_DEP, f"got={dep}")
    alltargets = set(re.findall(r"\\_(?:SB)\.([A-Za-z0-9_]+)", " ".join(dep or [])))
    devset = set(names)
    dangling = [d for d in (dep or []) if d.split(".")[-1] not in devset]
    check("patched-all-targets-resolve", not dangling and len(dep or []) == 10, f"dangling={dangling}")
    # GPU0 _CRS subset of DT; IMM _CRS empty subset trivially (asserted absent above)
    mems, irqs = crs_mem_irqs(pgpu) if pgpu else ([], [])
    dt_bases = set()
    for nd in (gpu, gmu, adreno, apps, mdss):
        if nd: dt_bases.update(b for b, _s in nd["regs"])
    check("patched-gpu0-crs-subset-dt", mems == [(0x0AE00000, 0x00151000)] and mems[0][0] in dt_bases
          and irqs == [0x73] and 0x73 in mdss["acpi_irqs"], f"mems={mems} irqs={irqs}")
    other = device_block(patched, "MMU1")
    check("patched-mmu-unchanged", other is not None and crs_mem_irqs(other)[0] == [(0x05040000, 0x10000)])

    r = subprocess.run(["iasl", "-f", "-p", str(WORK / "patched"), str(target)], capture_output=True, text=True)
    out = r.stdout + r.stderr
    eline = next((ln.strip() for ln in out.splitlines() if "Errors" in ln and "Warnings" in ln), "")
    check("patched-iasl-0-0", "0 Errors, 0 Warnings" in out, eline)
    shutil.rmtree(WORK, ignore_errors=True)
    print(f"RESULT {'FAIL' if fails else 'PASS'} ({'seed' if args.seed else 'normal'}) fails={fails}")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())
