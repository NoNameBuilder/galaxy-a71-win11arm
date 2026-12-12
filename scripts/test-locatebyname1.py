#!/usr/bin/env python3
"""LOCATEBYNAME1 harness (stdlib only, read-only, nice -n 10, <=30s).

Live re-grep of scoped trees: pinned files_scanned 1742/19064/11280,
LocateMemoryRegionByName census (90 lines uefi, 87 call sites, 3 non-call),
per-name literal counts (34 distinct, 83 sites), VARIABLE sites x4,
DXE Heap/DXE_Heap at Sec.c:62-63, helper first-match lines.
Seed (--seed): tmp seedtree consumer -> census mismatch -> FAIL rc1."""
import argparse, hashlib, os, re, shutil, sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-locatebyname1"
AUDIT = ROOT / "LOCATEBYNAME1-AUDIT.md"
HAKIOS = Path("/home/signalss/a71/hakios-devices")
UEFI = Path("/home/signalss/a71/uefi")
FEED = Path("/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb")
PRUNE = {".git", "Build", "out"}
SCOPES = [("hakios-devices", HAKIOS, 1742, 0), ("uefi", UEFI, 19064, 90),
          ("feed-89034cbb", FEED, 11280, 0)]
EXPECTED_NAMES = {
    'ADSP_EFS': 11, 'AP Mixed': 1, 'APCS_CC': 1, 'APSS_HM': 1,
    'APSS_WDT_TMR1': 6, 'CPUXGPT': 1, 'Chip Info': 1, 'DRM Decon': 1,
    'DXE Heap': 1, 'DXE_Heap': 1, 'Decon': 6, 'Display OVL': 2,
    'Display Reserved': 3, 'Display_Reserved': 3, 'EMI': 1,
    'FD Reserved': 1, 'FD_Reserved': 1, 'Info Blk': 1, 'Info_Blk': 1,
    'Infra Cfg AO': 1, 'Keypad': 1, 'MPSS EFS': 1, 'MPSS_EFS': 12,
    'MSHC': 2, 'NS_IRAM': 1, 'PMIC Wrapper': 1, 'PMU': 3, 'Pinctrl': 1,
    'QTIMER': 1, 'SMMU': 1, 'TGCM': 8, 'Top Ck Gen': 1,
    'WatchDog Timer': 4, 'Watchdog Timer': 1,
}
PINS = {
    UEFI / "Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c":
        "3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99",
    HAKIOS / "a71/uefi/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c":
        "3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99",
    UEFI / "Silicon/Silicium/SiliciumPkg/Library/MemoryMapHelperLib/MemoryMapHelper.c":
        "ec9c5e0f7b9a23fabb8ad7316906742139e0c8f8e49fec74f91a7822b41d5c79",
    UEFI / "Silicon/Silicium/SiliciumPkg/Sec/Sec.c":
        "9977edb13aeb147e6215ddf335709c1313e26767cceed895b95aad87252d8754",
    UEFI / "Platforms/Samsung/a71Pkg/Application/HakiShim/HakiShim.c":
        "d651109ce13d4c39b463476aef0bd62bab366c0841711b7d088f23708497a7a5",
}
fails, blocked = [], False
LIT_RE = re.compile(r'LocateMemoryRegionByName\s*\(\s*"([^"]*)"')
VAR_RE = re.compile(r'LocateMemoryRegionByName\s*\(\s*([A-Za-z_][A-Za-z0-9_\[\]]*)')


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def check(label, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {label}" + (f"  {detail}" if detail else ""))
    if not ok:
        fails.append(label)
    return ok


def block(label, detail=""):
    global blocked
    blocked = True
    print(f"BLOCKED  {label}  {detail}")


def census(root):
    """Walk root (prune .git/Build/out, NUL-skip): files, locate lines,
    call sites, non-call sites, literal Counter, variable sites."""
    files = locate = 0
    names, variables, noncall, calls = Counter(), [], [], []
    for dirpath, dirs, fns in os.walk(root):
        dirs[:] = [d for d in dirs if d not in PRUNE]
        for fn in fns:
            files += 1
            fp = os.path.join(dirpath, fn)
            try:
                data = open(fp, "rb").read()
            except OSError:
                continue
            if b"\x00" in data[:8192] or b"LocateMemoryRegionByName" not in data:
                continue
            rel = os.path.relpath(fp, root)
            for i, line in enumerate(data.decode("utf-8", errors="ignore").splitlines(), 1):
                if "LocateMemoryRegionByName" not in line:
                    continue
                locate += 1
                if rel.endswith("MemoryMapHelper.c") and i < 10:
                    noncall.append((rel, i, "definition")); continue
                if rel.endswith("MemoryMapHelperLib.h"):
                    noncall.append((rel, i, "declaration")); continue
                if "LocateMemoryRegionByName," in line:
                    noncall.append((rel, i, "function-pointer")); continue
                calls.append((rel, i))
                m = LIT_RE.search(line)
                if m:
                    names[m.group(1)] += 1
                else:
                    vm = VAR_RE.search(line)
                    variables.append((rel, i, vm.group(1) if vm else line.strip()))
    return dict(files=files, locate=locate, calls=calls, noncall=noncall,
                names=names, variables=variables)


def normal():
    for p in [r for _, r, *_ in SCOPES] + list(PINS) + [AUDIT]:
        if not Path(p).exists():
            block(str(p), "missing")
    if blocked:
        return
    before = {str(p): sha(p) for p in PINS}
    for p, want in PINS.items():
        check(f"sha pinned {p.name} ({p.parent.name})", before[str(p)] == want, before[str(p)][:12])
    results = {}
    for label, root, exp_files, exp_loc in SCOPES:
        r = census(root)
        results[label] = r
        print(f"SCAN {label} root={root} files={r['files']} locate={r['locate']} "
              f"calls={len(r['calls'])} noncall={len(r['noncall'])} "
              f"literal_sites={sum(r['names'].values())} distinct={len(r['names'])} var={len(r['variables'])}")
        check(f"{label} files_scanned={exp_files}", r["files"] == exp_files, f"actual={r['files']}")
        check(f"{label} LocateMemoryRegionByName lines={exp_loc}", r["locate"] == exp_loc, f"actual={r['locate']}")
    u = results["uefi"]
    check("uefi call sites=87", len(u["calls"]) == 87, f"actual={len(u['calls'])}")
    check("uefi non-call=3 (def/decl/ptr)", len(u["noncall"]) == 3, f"actual={u['noncall']}")
    check("uefi literal sites=83", sum(u["names"].values()) == 83, f"actual={sum(u['names'].values())}")
    check("uefi distinct literal names=34", len(u["names"]) == 34, f"actual={len(u['names'])}")
    check("uefi per-name counts exact", dict(u["names"]) == EXPECTED_NAMES,
          f"actual={dict(sorted(u['names'].items()))}")
    check("uefi VARIABLE sites=4", len(u["variables"]) == 4, f"actual={u['variables']}")
    check("no literal DRAM Above name searched",
          not any("DRAM Above" in n for n in u["names"]) and not any("DRAM Above" in v[2] for v in u["variables"]))
    # DXE Heap sites exact (D1 re-verify vs SILICIUMBUG1/SECFIX1).
    sec = (UEFI / "Silicon/Silicium/SiliciumPkg/Sec/Sec.c").read_text(errors="ignore").splitlines()
    check("Sec.c:62 DXE Heap", 'LocateMemoryRegionByName ("DXE Heap", &UefiMemoryRegion);' in sec[61], sec[61].strip())
    check("Sec.c:63 DXE_Heap", 'LocateMemoryRegionByName ("DXE_Heap", &UefiMemoryRegion);' in sec[62], sec[62].strip())
    # Helper semantics live: first-match lines 21-33.
    helper = (UEFI / "Silicon/Silicium/SiliciumPkg/Library/MemoryMapHelperLib/MemoryMapHelper.c").read_text(errors="ignore").splitlines()
    check("helper:21 for loop", "for (UINT8 i = 0; i < MemoryDescriptorCount; i++)" in helper[20], helper[20].strip())
    check("helper:23 AsciiStriCmp", "AsciiStriCmp (RegionName, MemoryDescriptor[i].Name)" in helper[22], helper[22].strip())
    check("helper:24 continue", helper[23].strip() == "continue;", helper[23].strip())
    check("helper:28 copy", "*MemoryRegionDescriptor = MemoryDescriptor[i];" in helper[27], helper[27].strip())
    check("helper:30 EFI_SUCCESS", helper[29].strip() == "return EFI_SUCCESS;", helper[29].strip())
    check("helper:33 EFI_NOT_FOUND", helper[32].strip() == "return EFI_NOT_FOUND;", helper[32].strip())
    # VARIABLE backing values.
    iort = (UEFI / "Silicon/Qualcomm/QcomPkg/Drivers/IortDtDxe/IortDtDxe.c").read_text(errors="ignore")
    check("VAR IortDt values", '{"DT BLOB", "XBL DT", "XBL_DT"}' in iort)
    msdc = (UEFI / "Silicon/MediaTek/MediaTekPkg/Drivers/MsdcDxe/MsdcDxe.c").read_text(errors="ignore")
    check("VAR Msdc constructed", '"MSDC-%u"' in msdc and '"MSDC Top-%u"' in msdc)
    board = (UEFI / "Silicon/Samsung/S5E7885Pkg/Library/PlatformMshcLib/BoardInit.c").read_text(errors="ignore")
    check("VAR BoardInit MSHC/MSHC2", '? "MSHC" : "MSHC2";' in board)
    check("trees read-only hash stable", all(sha(p) == before[str(p)] for p in PINS))
    t = AUDIT.read_text(errors="ignore")
    for tok in ("LOCATEBYNAME-SITES-NAMED", "1742", "19064", "11280",
                "MemoryMapHelper.c:21-31", "return EFI_NOT_FOUND;", "Sec.c:62",
                "DXE Heap", "call sites 87", "distinct=34", "VARIABLE"):
        check(f"audit token {tok[:40]}", tok in t)


def seed():
    pins = [p for p in PINS if Path(p).exists()]
    if not pins:
        block("seed pins", "missing"); print("RESULT BLOCKED"); return 2
    prod_before = {str(p): sha(p) for p in pins}
    tree = SCRATCH / "seedtree"
    tree.mkdir(parents=True, exist_ok=True)
    (tree / "consumer.c").write_text(
        'LocateMemoryRegionByName ("DRAM Above Kernel", &R);\n', encoding="utf-8")
    discriminates = False
    try:
        r = census(tree)
        print(f"SEED scan files={r['files']} locate={r['locate']} calls={len(r['calls'])} names={dict(r['names'])}")
        # Expected production census (87 calls / 34 names, no DRAM Above) must FAIL here.
        discriminates = (len(r["calls"]) != 87 or dict(r["names"]) != EXPECTED_NAMES
                         or any("DRAM Above" in n for n in r["names"]))
        check("seeded census mismatches expected (discriminates)", discriminates)
        print(f"SEED discriminates={discriminates} (expected verdict would FAIL on this tree)")
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
    prod_ok = all(sha(p) == prod_before[str(p)] for p in pins)
    check("seed production trees untouched", prod_ok)
    check("seed scratch removed", not SCRATCH.exists())
    if discriminates and prod_ok and not blocked:
        print("RESULT FAIL (seeded copy, rc=1 as required)")
        return 1
    print("RESULT FAIL (seed did not discriminate)")
    return 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true",
                    help="tmp seedtree consumer; must FAIL rc1")
    args = ap.parse_args()
    if args.seed:
        return seed()
    normal()
    if blocked:
        print("RESULT BLOCKED"); return 2
    print("RESULT " + ("FAIL" if fails else "PASS") + (f" ({len(fails)} fails)" if fails else ""))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
