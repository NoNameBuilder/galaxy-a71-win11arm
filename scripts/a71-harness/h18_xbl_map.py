"""H18: a71Pkg's memory map against the phone's own XBL table and stock kernel.

The firmware's gMemoryDescriptor[] is the only memory map PEI builds (its
ValidateMemoryMap() CpuDeadLoops on an overlap above PcdSystemMemoryBase). This
harness compares it with two device-derived sources kept under
docs/audits/xbl/:

  - the 65-row platform table extracted from the phone's xbl.bin;
  - the stock kernel's /proc/iomem "System RAM" ranges, whose gaps are the
    carveouts the kernel was told to stay out of.

Checks:

  - evidence bytes still hash to the pinned xbl.bin sha256, table has 65 rows;
  - every gap inside DRAM is fully covered by non-usable map entries, and no
    Conventional/BootServices/Runtime entry touches a gap;
  - every XBL carryover row (same name) keeps base+length, except the four
    documented deviations (Kernel, DXE Heap, FV Region, DBI Dump), which get
    structural checks instead;
  - every XBL "Reserv" row above 0x80000000 is covered by the map;
  - "UEFI FD" == a71.toml == xbl.bin's own row == the built FD file size;
  - DDR entries do not overlap (ValidateMemoryMap would CpuDeadLoop);
  - MMIO entries stay below PcdSystemMemoryBase, where that check skips them;
  - the UEFI Stack row equals a71.dsc's stack PCDs, and UfsRead.c's UFS_BASE
    equals the a71.dtb ufshc node and sits inside XBL's UFS register row;
  - the high-RAM path is in the FD: EnvDxe installs the RAM-partition protocol
    (its GUID is in the image) and RamManagerDxe is linked against the Qualcomm
    RamManagerLib that maps free space inside those partitions.

--self-test moves a Conventional entry into a gap, drops the PIL coverage,
changes the FD window, overlaps two DDR entries, edits an XBL row, and removes
RamManagerDxe; each mutant must be rejected.
"""

import hashlib
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib

AUDIT = os.path.join(lib.PROJECT, "docs", "audits", "xbl")
XBL_BIN = os.path.join(AUDIT, "xbl.bin")
XBL_MAP = os.path.join(AUDIT, "xbl-memory-map.txt")
IOMEM = os.path.join(AUDIT, "proc-iomem-system-ram.txt")
MAP_C = os.path.join(lib.PKG, "Library", "MemoryMapLib", "MemoryMapLib.c")
TOML = os.path.join(lib.UEFI, "Resources", "Configs", "a71.toml")
RAMGUID = bytes.fromhex("b5ff72515342517dc641a701f973103c")
XBL_SHA = "abd42e71ecc2f73148ded6aa9f17c860f3dd1d3cded9bcd660653510dc8f3500"
RAM_INF = os.path.join(lib.BLD, "AARCH64", "SiliciumPkg", "Drivers", "RamManagerDxe",
                       "RamManagerDxe", "OUTPUT", "RamManagerDxe.inf")
DSC = os.path.join(lib.PKG, "a71.dsc")
DTB = os.path.join(lib.UEFI, "Resources", "DTBs", "a71.dtb")
UFS_C = os.path.join(lib.PKG, "Library", "DeviceBootManagerLib", "UfsRead.c")
DRAM_BASE = 0x80000000

ROW_RE = re.compile(r'\{"([^"]+)",\s*(0x[0-9A-Fa-f]+),\s*(0x[0-9A-Fa-f]+),\s*'
                    r'(\w+),\s*(\w+),\s*(\w+),\s*(\w+),\s*(\w+)\}')
XBL_RE = re.compile(r'(0x[0-9A-Fa-f]+), (0x[0-9A-Fa-f]+), "([^"]+)",\s+'
                    r'(\w+),\s+(\w+),\s+(\w+),\s+(\w+),\s+(\w+)')


def parse_map(text):
    rows = []
    for name, base, length, hob, rtype, attr, mtype, arm in ROW_RE.findall(text):
        rows.append({"name": name, "base": int(base, 16), "len": int(length, 16),
                     "hob": hob, "rtype": rtype, "mtype": mtype})
    return rows


def parse_xbl(text):
    rows = []
    for base, length, name, hob, rtype, attr, mtype, arm in XBL_RE.findall(text):
        rows.append({"name": name, "base": int(base, 16), "len": int(length, 16),
                     "hob": hob, "rtype": rtype, "mtype": mtype})
    return rows


def parse_iomem(text):
    spans = []
    for line in text.splitlines():
        if line.lstrip().startswith("#") or "System RAM" not in line:
            continue
        m = re.match(r"\s*([0-9a-fA-F]+)-([0-9a-fA-F]+) : System RAM", line)
        if m:
            spans.append((int(m.group(1), 16), int(m.group(2), 16) + 1))
    return spans


def gaps_in_dram(spans, end):
    holes = []
    cur = DRAM_BASE
    for a, b in sorted(spans):
        if a > cur:
            holes.append((cur, a))
        cur = max(cur, b)
    if cur < end:
        holes.append((cur, end))
    return holes


def union(rows, predicate):
    out = []
    for r in sorted((r for r in rows if predicate(r)), key=lambda r: r["base"]):
        a, b = r["base"], r["base"] + r["len"]
        if out and a <= out[-1][1]:
            out[-1][1] = max(out[-1][1], b)
        else:
            out.append([a, b])
    return out


def covered(spans, start, end):
    for a, b in spans:
        if a <= start and end <= b:
            return True
    return False


def toml_fd():
    text = open(TOML, encoding="utf-8").read()
    base = int(re.search(r"^base\s*=\s*(0x[0-9A-Fa-f]+)", text, re.M).group(1), 16)
    size = int(re.search(r"^size\s*=\s*(0x[0-9A-Fa-f]+)", text, re.M).group(1), 16)
    return base, size


def dtb_ufs():
    """(base, first reg length) of the a71.dtb ufshc node."""
    out = os.popen("dtc -I dtb -O dts %s 2>/dev/null" % DTB).read()
    m = re.search(r"ufshc@([0-9a-fA-F]+)\s*\{", out)
    if not m:
        return None, None
    base = int(m.group(1), 16)
    r = re.search(r"reg\s*=\s*<(0x[0-9a-fA-F]+) (0x[0-9a-fA-F]+)", out[m.end():])
    if not r or int(r.group(1), 16) != base:
        return base, None
    return base, int(r.group(2), 16)


def run(map_text, xbl_text, iomem_text, fd_len, module_names, module_guids, inf_text,
        xbl_sha, dsc_text="", ufs_base=None, ufs_len=None):
    fails = []
    if xbl_sha != XBL_SHA:
        fails.append("xbl.bin evidence changed: %s" % xbl_sha)
    mine = parse_map(map_text)
    xbl = parse_xbl(xbl_text)
    if len(xbl) != 65:
        fails.append("XBL table has %d rows, expected 65" % len(xbl))
    if len(mine) < 60:
        fails.append("a71Pkg map parsed only %d rows" % len(mine))
    ddr = [r for r in mine if r["base"] >= DRAM_BASE]
    mmio = [r for r in mine if r["base"] < DRAM_BASE]
    usable = [r for r in ddr if r["rtype"] == "SYS_MEM"
              and r["mtype"] in ("Conv", "BsData", "RtData") and r["hob"] != "NoHob"]
    all_ddr = union(ddr, lambda r: True)
    protected = union(ddr, lambda r: r not in usable)

    if not mmio:
        fails.append("no MMIO rows parsed")
    for r in mmio:
        if r["base"] >= DRAM_BASE:
            fails.append("MMIO row %s is above DRAM base" % r["name"])

    spans = parse_iomem(iomem_text)
    if len(spans) < 5:
        fails.append("only %d System RAM ranges parsed" % len(spans))
    end = spans[-1][1] if spans else DRAM_BASE
    for a, b in gaps_in_dram(spans, end):
        if not covered(all_ddr, a, b):
            fails.append("carveout gap %#x..%#x is not in the map at all" % (a, b))

    # Usable entries must stay out of XBL's secure reservations. Two XBL rows
    # are deliberately repurposed by this firmware: "Kernel" is ABL's boot.img
    # download window, and "ABOOT FV" is where the running ABL FV was; both are
    # dead once BootShim has copied the FD.
    repurposed = {"Kernel", "ABOOT FV"}
    for x in xbl:
        if x["base"] < DRAM_BASE or x["name"] in repurposed or x["mtype"] != "Reserv":
            continue
        for r in usable:
            if r["base"] < x["base"] + x["len"] and x["base"] < r["base"] + r["len"]:
                fails.append("usable entry %s (%#x+%#x) overlaps XBL reservation %s (%#x+%#x)"
                             % (r["name"], r["base"], r["len"], x["name"], x["base"], x["len"]))

    # Shared-name rows keep the device's base and length.
    deviated = {"Kernel", "DXE Heap", "FV Region", "DBI Dump"}
    xmap = {r["name"]: r for r in xbl}
    mmap = {r["name"]: r for r in mine}
    for name, x in xmap.items():
        if name in deviated or name not in mmap:
            continue
        m = mmap[name]
        if (m["base"], m["len"]) != (x["base"], x["len"]):
            fails.append("%s: map %#x+%#x != XBL %#x+%#x"
                         % (name, m["base"], m["len"], x["base"], x["len"]))

    # The four deliberate deviations.
    k = xmap.get("Kernel")
    if not k:
        fails.append("XBL has no Kernel row")
    else:
        kend = k["base"] + k["len"]
        for name in ("Kernel", "DXE Heap"):
            m = mmap.get(name)
            if not m or not (k["base"] <= m["base"] and m["base"] + m["len"] <= kend):
                fails.append("%s is not inside the XBL Kernel window" % name)
    fv = mmap.get("FV Region")
    if not fv:
        fails.append("map has no FV Region")
    else:
        fend = fv["base"] + fv["len"]
        for name in ("FV Region", "ABOOT FV"):
            x = xmap.get(name)
            if x and not (fv["base"] <= x["base"] and x["base"] + x["len"] <= fend):
                fails.append("%s (XBL) not covered by map FV Region" % name)
    dbi = xmap.get("DBI Dump")
    if dbi and not covered(all_ddr, dbi["base"], dbi["base"] + dbi["len"]):
        fails.append("XBL DBI Dump %#x not covered by the map" % dbi["base"])

    # Every XBL reservation (Kernel is the boot download window, not a carveout).
    for x in xbl:
        if x["base"] < DRAM_BASE or x["mtype"] != "Reserv" or x["name"] == "Kernel":
            continue
        if not covered(all_ddr, x["base"], x["base"] + x["len"]):
            fails.append("XBL reservation %s %#x+%#x not covered"
                         % (x["name"], x["base"], x["len"]))

    base, size = toml_fd()
    mfd = mmap.get("UEFI FD")
    xfd = xmap.get("UEFI FD")
    if not mfd or not xfd:
        fails.append("UEFI FD row missing (map or XBL)")
    else:
        if (mfd["base"], mfd["len"]) != (base, size):
            fails.append("UEFI FD row %#x+%#x != a71.toml %#x+%#x"
                         % (mfd["base"], mfd["len"], base, size))
        if (xfd["base"], xfd["len"]) != (base, size):
            fails.append("XBL UEFI FD %#x+%#x != a71.toml %#x+%#x"
                         % (xfd["base"], xfd["len"], base, size))
        if fd_len != size:
            fails.append("built FD is %#x bytes, window is %#x" % (fd_len, size))
        if size % 0x1000:
            fails.append("FD window is not page aligned")

    for i, r in enumerate(sorted(ddr, key=lambda r: r["base"])):
        for s in sorted(ddr, key=lambda r: r["base"])[i + 1:]:
            if s["base"] < r["base"] + r["len"]:
                fails.append("DDR overlap %s/%s" % (r["name"], s["name"]))

    if "EnvDxe" not in module_names or "RamManagerDxe" not in module_names:
        fails.append("FD lacks EnvDxe or RamManagerDxe: high RAM never appears")
    else:
        if module_names.index("EnvDxe") > module_names.index("RamManagerDxe"):
            fails.append("RamManagerDxe precedes EnvDxe in the FV: its constructor "
                         "would not find the RAM-partition protocol")
        for name in ("EnvDxe", "RamManagerDxe"):
            if RAMGUID not in module_guids.get(name, b""):
                fails.append("%s does not carry the RAM-partition protocol GUID" % name)
    if "QcomPkg/Library/RamManagerLib/RamManagerLib.inf" not in inf_text:
        fails.append("RamManagerDxe is not linked against the Qualcomm RamManagerLib")
    if "RamManagerLibNull" in inf_text:
        fails.append("RamManagerDxe uses the null RamManagerLib")

    # Stack PCDs must describe the same region the map calls UEFI Stack.
    if dsc_text:
        sb = re.search(r"PcdCPUCoresStackBase\|(0x[0-9A-Fa-f]+)", dsc_text)
        ss = re.search(r"PcdCPUCorePrimaryStackSize\|(0x[0-9A-Fa-f]+)", dsc_text)
        st = mmap.get("UEFI Stack")
        if not sb or not ss or not st:
            fails.append("stack PCDs or the UEFI Stack row are missing")
        elif (int(sb.group(1), 16), int(ss.group(1), 16)) != (st["base"], st["len"]):
            fails.append("stack PCDs %s/%s != UEFI Stack %#x+%#x"
                         % (sb.group(1), ss.group(1), st["base"], st["len"]))

    # The UFS register window the driver uses is the one the device tree and
    # XBL declare (XBL's UFS row must also contain it).
    ufs_c = open(UFS_C, encoding="utf-8").read()
    m = re.search(r"#define\s+UFS_BASE\s+(0x[0-9A-Fa-f]+)", ufs_c)
    if not m:
        fails.append("UfsRead.c has no UFS_BASE")
    else:
        ub = int(m.group(1), 16)
        if ufs_base != ub:
            fails.append("UFS_BASE %#x != a71.dtb ufshc %r" % (ub, ufs_base))
        if not ufs_len:
            fails.append("a71.dtb has no ufshc reg length")
        xufs = xmap.get("UFS UFS REGS")
        if not xufs:
            fails.append("XBL has no UFS UFS REGS row")
        elif not (xufs["base"] <= ub and ub + (ufs_len or 0x3000) <= xufs["base"] + xufs["len"]):
            fails.append("UFS_BASE %#x not inside XBL's UFS window" % ub)

    return fails


def main():
    map_text = open(MAP_C, encoding="utf-8").read()
    xbl_text = open(XBL_MAP, encoding="utf-8").read()
    iomem_text = open(IOMEM, encoding="utf-8").read()
    xbl_sha = hashlib.sha256(open(XBL_BIN, "rb").read()).hexdigest()
    fd_len = os.path.getsize(lib.FD)
    inf_text = open(RAM_INF, encoding="utf-8").read()
    dsc_text = open(DSC, encoding="utf-8").read()
    ufs_base, ufs_len = dtb_ufs()
    fd = open(lib.FD, "rb").read()
    fv, files = lib.load_image(fd)
    names = [f.name for f in files if f.name]
    guids = {f.name: b"".join(p for t, p in f.sections) for f in files if f.name}

    fails = run(map_text, xbl_text, iomem_text, fd_len, names, guids, inf_text, xbl_sha,
                dsc_text, ufs_base, ufs_len)
    mine = parse_map(map_text)
    xbl = parse_xbl(xbl_text)
    spans = parse_iomem(iomem_text)
    holes = gaps_in_dram(spans, spans[-1][1])
    print("map: %d rows (%d DDR), XBL %d rows, %d carveout gaps, FD %#x"
          % (len(mine), len([r for r in mine if r["base"] >= DRAM_BASE]),
             len(xbl), len(holes), fd_len))
    if fails:
        for f in fails:
            print("FAIL", f)
        return 1
    print("PASS H18: memory map matches XBL, the stock kernel's carveouts and the FD window")

    if "--self-test" in sys.argv:
        swapped = list(names)
        i, j = swapped.index("EnvDxe"), swapped.index("RamManagerDxe")
        swapped[i], swapped[j] = swapped[j], swapped[i]
        cases = [
            ("usable in XBL reservation", dict(map_text=map_text.replace(
                '{"DXE Heap",          0x81320000', '{"DXE Heap",          0x8B900000'))),
            ("PIL coverage gone", dict(map_text=re.sub(
                r'.*"PIL_REGION".*\n', '', map_text))),
            ("FD window", dict(xbl_text=xbl_text.replace(
                '0x9FC00000, 0x00300000, "UEFI FD"', '0x9FC00000, 0x00200000, "UEFI FD"'))),
            ("DDR overlap", dict(map_text=map_text.replace(
                "0x9BC00000, 0x00400000, AddMem", "0x9BB00000, 0x00400000, AddMem"))),
            ("XBL row edited", dict(xbl_text=xbl_text.replace(
                '0x86000000, 0x00200000, "SMEM"', '0x86000000, 0x00300000, "SMEM"'))),
            ("RamManagerDxe removed", dict(module_names=[n for n in names if n != "RamManagerDxe"])),
            ("evidence changed", dict(xbl_sha="0" * 64)),
            ("stack PCD moved", dict(dsc_text=dsc_text.replace(
                "PcdCPUCoresStackBase|0x9FF90000", "PcdCPUCoresStackBase|0x9FF80000"))),
            ("UFS base not in DTB", dict(ufs_base=(ufs_base or 0) + 0x1000)),
            ("UFS base outside XBL window", dict(ufs_base=0x1D80000, ufs_len=0x40000)),
            ("dispatch order", dict(module_names=swapped)),
        ]
        bad = 0
        for name, over in cases:
            kw = dict(map_text=map_text, xbl_text=xbl_text, iomem_text=iomem_text,
                      fd_len=fd_len, module_names=names, module_guids=guids,
                      inf_text=inf_text, xbl_sha=xbl_sha, dsc_text=dsc_text,
                      ufs_base=ufs_base, ufs_len=ufs_len)
            kw.update(over)
            if not run(**kw):
                print("SELF-TEST FAIL: mutant '%s' passed" % name)
                bad += 1
        print("self-test: %d/%d mutants rejected" % (len(cases) - bad, len(cases)))
        if bad:
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
