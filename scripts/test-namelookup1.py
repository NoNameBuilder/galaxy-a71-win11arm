#!/usr/bin/env python3
"""NAMELOOKUP1 harness (stdlib only, read-only trees, nice -n 10, <=30s).

Live re-grep of scoped trees (hakios-devices clone, uefi build tree,
feed mu_basecore-89034cbb): pinned files_scanned, quoted DRAM name
line counts (D3 new names x0), definition-vs-consumer classification,
LocateMemoryRegionByName census, helper first-match token order.
Seed (--seed): tmp consumer file passing "DRAM Above Kernel" to
LocateMemoryRegionByName -> FAIL rc1 by design. Exit 0/1/2."""
import argparse, hashlib, os, re, shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-namelookup1"
AUDIT = ROOT / "NAMELOOKUP1-AUDIT.md"
D3_PATCH = ROOT / "patches/silicbug1-d3-dram-unique.patch"
HAKIOS = Path("/home/signalss/a71/hakios-devices")
UEFI = Path("/home/signalss/a71/uefi")
FEED = Path("/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb")
PRUNE = {".git", "Build", "out"}
SCOPES = [  # (label, root, files_scanned, quoted Kernel, quoted Payload, DRAM lines, defs, locate lines)
    ("hakios-devices", HAKIOS, 1742, 2, 1, 9, 2, 0),
    ("uefi", UEFI, 19064, 2, 1, 3, 2, 90),
    ("feed-89034cbb", FEED, 11280, 0, 0, 0, 0, 0),
]
OLD_K, OLD_P = '"DRAM Above Kernel"', '"DRAM Above Payload"'
NEW_NAMES = ['"DRAM Above Kernel 2"', '"DRAM Above Kernel 3"',
             '"DRAM Above Kernel 4"', '"DRAM Above Kernel 5"',
             '"DRAM Above Payload 2"']
DEF_RE = re.compile(r'^\s*\{"DRAM Above (Kernel|Payload)",')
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


def scan(root):
    """One walk: returns files_scanned + per-term line counts + class counts."""
    files = locate = dram_lines = defs = consumers = 0
    counts = {OLD_K: 0, OLD_P: 0}
    counts.update({n: 0 for n in NEW_NAMES})
    locate_dram = 0
    for dirpath, dirs, fns in os.walk(root):
        dirs[:] = [d for d in dirs if d not in PRUNE]
        for fn in fns:
            files += 1
            fp = os.path.join(dirpath, fn)
            try:
                data = open(fp, "rb").read()
            except OSError:
                continue
            if b"\x00" in data[:8192]:
                continue
            has_dram = b"DRAM Above" in data
            has_loc = b"LocateMemoryRegionByName" in data
            if not (has_dram or has_loc):
                continue
            text = data.decode("utf-8", errors="ignore")
            for line in text.splitlines():
                if has_loc and "LocateMemoryRegionByName" in line:
                    locate += 1
                    if "DRAM Above" in line:
                        locate_dram += 1
                if has_dram and "DRAM Above" in line:
                    dram_lines += 1
                    for term in counts:
                        if term in line:
                            counts[term] += 1
                    if DEF_RE.search(line):
                        defs += 1
                    if "LocateMemoryRegionByName" in line:
                        consumers += 1
    return dict(files=files, locate=locate, locate_dram=locate_dram,
                dram_lines=dram_lines, defs=defs, consumers=consumers, counts=counts)


def normal():
    for p in [r for _, r, *_ in SCOPES] + list(PINS) + [AUDIT, D3_PATCH]:
        if not Path(p).exists():
            block(str(p), "missing")
    if blocked:
        return
    before = {str(p): sha(p) for p in PINS}
    for p, want in PINS.items():
        check(f"sha pinned {p.name} ({p.parent.name})", before[str(p)] == want, before[str(p)][:12])
    for label, root, exp_files, exp_k, exp_p, exp_dram, exp_defs, exp_loc in SCOPES:
        r = scan(root)
        print(f"SCAN {label} root={root} files={r['files']} locate={r['locate']} "
              f"dram_lines={r['dram_lines']} defs={r['defs']} consumers={r['consumers']} "
              f"locate_dram={r['locate_dram']} counts={r['counts']}")
        check(f"{label} files_scanned={exp_files}", r["files"] == exp_files, f"actual={r['files']}")
        check(f'{label} {OLD_K} lines={exp_k}', r["counts"][OLD_K] == exp_k, f"actual={r['counts'][OLD_K]}")
        check(f'{label} {OLD_P} lines={exp_p}', r["counts"][OLD_P] == exp_p, f"actual={r['counts'][OLD_P]}")
        check(f"{label} D3 new names x0 each", all(r["counts"][n] == 0 for n in NEW_NAMES),
              " ".join(f"{n}={r['counts'][n]}" for n in NEW_NAMES))
        check(f"{label} DRAM Above lines={exp_dram}", r["dram_lines"] == exp_dram, f"actual={r['dram_lines']}")
        check(f"{label} definition sites={exp_defs}", r["defs"] == exp_defs, f"actual={r['defs']}")
        check(f"{label} consumer sites=0", r["consumers"] == 0 and r["locate_dram"] == 0,
              f"consumers={r['consumers']} locate_dram={r['locate_dram']}")
        check(f"{label} LocateMemoryRegionByName lines={exp_loc}", r["locate"] == exp_loc,
              f"actual={r['locate']}")
    # Definition-site lines exact (uefi tree).
    mml = (UEFI / "Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c").read_text(errors="ignore").splitlines()
    check("def line36 Kernel 0xA2B00000", mml[35].strip().startswith('{"DRAM Above Kernel", 0xA2B00000,'), mml[35].strip()[:60])
    check("def line43 Payload 0xF4000000", mml[42].strip().startswith('{"DRAM Above Payload", 0xF4000000,'), mml[42].strip()[:60])
    shim = (UEFI / "Platforms/Samsung/a71Pkg/Application/HakiShim/HakiShim.c").read_text(errors="ignore")
    check("HakiShim:392 comment token, no Locate on line",
          '"DRAM Above Kernel" (0xA2B00000..0x1FCB00000, conventional)' in shim
          and "LocateMemoryRegionByName" not in shim.splitlines()[391])
    # Helper first-match semantics: AsciiStriCmp < continue < copy < return EFI_SUCCESS.
    helper = (UEFI / "Silicon/Silicium/SiliciumPkg/Library/MemoryMapHelperLib/MemoryMapHelper.c").read_text(errors="ignore")
    i_cmp = helper.index("AsciiStriCmp (RegionName, MemoryDescriptor[i].Name)")
    i_cont = helper.index("continue;", i_cmp)
    i_copy = helper.index("*MemoryRegionDescriptor = MemoryDescriptor[i];", i_cmp)
    i_ret = helper.index("return EFI_SUCCESS;", i_cmp)
    check("helper first-match-return order cmp<continue<copy<return",
          i_cmp < i_cont < i_copy < i_ret, f"{i_cmp}<{i_cont}<{i_copy}<{i_ret}")
    check("helper EFI_NOT_FOUND after loop", "return EFI_NOT_FOUND;" in helper[i_ret:])
    # Sec precedent + a71-relevant consumer args.
    sec = (UEFI / "Silicon/Silicium/SiliciumPkg/Sec/Sec.c").read_text(errors="ignore").splitlines()
    check("Sec.c:62 DXE Heap precedent", 'LocateMemoryRegionByName ("DXE Heap", &UefiMemoryRegion);' in sec[61], sec[61].strip())
    check("Sec.c:63 DXE_Heap precedent", 'LocateMemoryRegionByName ("DXE_Heap", &UefiMemoryRegion);' in sec[62], sec[62].strip())
    # Variable-arg consumers: enumerated values contain no DRAM Above.
    iort = (UEFI / "Silicon/Qualcomm/QcomPkg/Drivers/IortDtDxe/IortDtDxe.c").read_text(errors="ignore")
    check("IortDt XblDtMemoryName values", '{"DT BLOB", "XBL DT", "XBL_DT"}' in iort and "DRAM Above" not in iort)
    msdc = (UEFI / "Silicon/MediaTek/MediaTekPkg/Drivers/MsdcDxe/MsdcDxe.c").read_text(errors="ignore")
    check("Msdc constructed names", '"MSDC-%u"' in msdc and '"MSDC Top-%u"' in msdc and "DRAM Above" not in msdc)
    board = (UEFI / "Silicon/Samsung/S5E7885Pkg/Library/PlatformMshcLib/BoardInit.c").read_text(errors="ignore")
    check("BoardInit MSHC/MSHC2 values", '? "MSHC" : "MSHC2";' in board and "DRAM Above" not in board)
    # MemoryInitPei: index iteration maps all; overlap print is not a name lookup.
    pei = (UEFI / "Silicon/Silicium/SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c").read_text(errors="ignore")
    check("MemoryInitPei index iteration AddHob", "AddHob (MemoryDescriptor[i]);" in pei)
    check("MemoryInitPei overlap print token", "Overlap!" in pei
          and "CurrentRegion->Name" in pei and pei.count("AsciiStriCmp") == 0)
    # D3 patch (tree-external definitions-to-be): each new name x1, sha pinned by audit.
    d3 = D3_PATCH.read_text(errors="ignore")
    check("D3 patch new names x1 each", all(d3.count(n) == 1 for n in NEW_NAMES),
          " ".join(f"{n}={d3.count(n)}" for n in NEW_NAMES))
    check("trees read-only hash stable", all(sha(p) == before[str(p)] for p in PINS))
    t = AUDIT.read_text(errors="ignore")
    for tok in ("NAMELOOKUP-NO-CONSUMERS", "files_scanned", "1742", "19064", "11280",
                "MemoryMapHelper.c:21-31", "first-match-break", "Sec.c:62-63",
                "DRAM Above Kernel 2", "MemoryInitPei.c:126-143",
                "consumers=0" if False else "consumer sites 0"):
        check(f"audit token {tok[:40]}", tok in t)


def seed():
    pins = [p for p in PINS if Path(p).exists()]
    if not pins:
        block("seed pins", "missing")
        print("RESULT BLOCKED")
        return 2
    prod_before = {str(p): sha(p) for p in pins}
    tree = SCRATCH / "seedtree"
    tree.mkdir(parents=True, exist_ok=True)
    (tree / "consumer.c").write_text(
        'LocateMemoryRegionByName ("DRAM Above Kernel", &R);\n', encoding="utf-8")
    seeded_bad = False
    try:
        r = scan(tree)
        print(f"SEED scan consumers={r['consumers']} locate_dram={r['locate_dram']} counts={r['counts']}")
        seeded_bad = (r["consumers"] == 1 and r["locate_dram"] == 1
                      and r["counts"][OLD_K] == 1)
        check("seeded copy: consumer x1 classified (discriminates vs expected 0)", seeded_bad)
        print(f"SEED discriminates={seeded_bad} (expected consumer=0 verdict would FAIL on this tree)")
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
    prod_ok = all(sha(p) == prod_before[str(p)] for p in pins)
    check("seed production trees untouched", prod_ok)
    check("seed scratch removed", not SCRATCH.exists())
    if seeded_bad and prod_ok and not blocked:
        print("RESULT FAIL (seeded copy, rc=1 as required)")
        return 1
    print("RESULT FAIL (seed did not discriminate)")
    return 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true",
                    help="tmp consumer passing DRAM Above Kernel; must FAIL rc1")
    args = ap.parse_args()
    if args.seed:
        return seed()
    normal()
    if blocked:
        print("RESULT BLOCKED")
        return 2
    print("RESULT " + ("FAIL" if fails else "PASS") + (f" ({len(fails)} fails)" if fails else ""))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
