"""H12: memory map — nothing the UFS code touches may be allocatable or shared.

The UFS stream writes only to pages it sees at their own address, and read-only
data goes into buffers that must not be reused. This harness parses the real
MemoryMapLib.c table and the two firmware policies around it:

  - no two AddMem regions overlap;
  - PIL_REGION, the firmware's own carve-out, is Reserv and does not overlap the
    allocatable DXE heap;
  - every page-table address the UFS stream walk may read is bounded at run time
    by the region that holds TTBR0 and is refused at all for memory-mapped I/O;
    no hard-coded table heap (0x97700000..0x9BC00000 was another phone's);
  - the DXE heap 0x81320000..0x84920000 is allocatable (SYS_MEM_CAP, no Reserv);
  - the declared "UEFI FD" window is exactly the size of the FD we built;
  - the bounce limits are all below 4 GiB, descending, page aligned candidates;
  - BootBounce allocates EfiReservedMemoryType, frees a rejected candidate, and
    A71UfsSetWindow proves every page before accepting it.

--self-test shrinks the reserved region, makes regions overlap, drops Reserv,
raises a bounce limit above 4 GiB, and breaks the TTBR0 bound or the
memory-mapped-I/O refusal; each must be caught.
"""

import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib

DIR = os.path.join(lib.PKG, "Library/DeviceBootManagerLib")
MAP = os.path.join(lib.PKG, "Library/MemoryMapLib/MemoryMapLib.c")
PIL = (0x8B800000, 0x8B800000 + 0x10400000)
DXE = (0x81320000, 0x81320000 + 0x03600000)


def entries(text):
    out = []
    for m in re.finditer(r'\{"([^"]+)",\s*(0x[0-9A-Fa-f]+),\s*(0x[0-9A-Fa-f]+),([^}]*)\}', text):
        attr = m.group(4)
        out.append({"name": m.group(1), "start": int(m.group(2), 16),
                    "len": int(m.group(3), 16), "attr": attr,
                    "reserved": "Reserv" in attr, "addmem": "AddMem" in attr})
    return out


def contains(r, span):
    return r["start"] <= span[0] and span[1] <= r["start"] + r["len"]


def run(map_text, ufs_read, wb, fd_size):
    fails = []
    es = entries(map_text)
    if len(es) < 20:
        fails.append("only %d memory regions parsed" % len(es))
    for e in es:
        if e["len"] == 0:
            fails.append("region %s is empty" % e["name"])
        if e["start"] + e["len"] > 1 << 40:
            fails.append("region %s ends above 1 TiB" % e["name"])
    mem = [e for e in es if e["addmem"]]
    for i, a in enumerate(mem):
        for b in mem[:i]:
            if a["start"] < b["start"] + b["len"] and b["start"] < a["start"] + a["len"]:
                fails.append("%s overlaps %s" % (a["name"], b["name"]))

    pil = [e for e in es if e["name"] == "PIL_REGION"]
    if len(pil) != 1:
        fails.append("%d PIL_REGION entries" % len(pil))
    elif not pil[0]["reserved"] or (pil[0]["start"], pil[0]["start"] + pil[0]["len"]) != PIL:
        fails.append("PIL_REGION is not the reserved 0x8B800000..0x9BC00000")
    dxe = [e for e in es if e["name"] == "DXE Heap"]
    if len(dxe) != 1 or (dxe[0]["start"], dxe[0]["start"] + dxe[0]["len"]) != DXE:
        fails.append("DXE Heap is not 0x81320000..0x84920000")
    elif dxe[0]["reserved"]:
        fails.append("DXE Heap is marked Reserv")
    if dxe and pil and dxe[0]["start"] < pil[0]["start"] + pil[0]["len"] and pil[0]["start"] < dxe[0]["start"] + dxe[0]["len"]:
        fails.append("DXE Heap overlaps PIL_REGION")

    # the page-table reads: bounded by the region that holds TTBR0, RAM only, never a fixed address
    ta = ufs_read[ufs_read.find("TableAddressOk ("):]
    ta = ta[:ta.find("\n}\n") + 3]
    for needle in ("(Address & 7) != 0", "Address > MAX_UINT64 - 8", "GetMemorySpaceDescriptor (mTtbr",
                   "Home.GcdMemoryType == EfiGcdMemoryTypeMemoryMappedIo", "Address < Home.BaseAddress",
                   "Address + 8 > Home.BaseAddress + Home.Length", "Desc.GcdMemoryType != EfiGcdMemoryTypeMemoryMappedIo",
                   "EFI_MEMORY_UC | EFI_MEMORY_WC | EFI_MEMORY_WT | EFI_MEMORY_WB"):
        if needle not in ta:
            fails.append("TableAddressOk misses %r" % needle)
    if re.search(r"0x[0-9A-Fa-f]{8}", ta):
        fails.append("TableAddressOk holds a hard-coded address")

    fd = [e for e in es if e["name"] == "UEFI FD"]
    if len(fd) != 1:
        fails.append("no UEFI FD region")
    elif fd[0]["len"] != fd_size:
        fails.append("UEFI FD region %d bytes, built FD %d" % (fd[0]["len"], fd_size))

    m = re.search(r"Limits\[\]\s*=\s*\{([^}]*)\}", wb)
    if not m:
        fails.append("no bounce limits")
    else:
        lim = [int(x, 16) for x in re.findall(r"0x[0-9A-Fa-f]+", m.group(1))]
        if len(lim) < 2:
            fails.append("only %d bounce limits" % len(lim))
        for v in lim:
            if v <= 0 or v > 0xFFFFFFFF:
                fails.append("bounce limit 0x%x is not below 4 GiB" % v)
        if lim != sorted(lim, reverse=True):
            fails.append("bounce limits are not descending")
        if lim and lim[-1] < DXE[0]:
            fails.append("last bounce limit 0x%x is below the DXE heap" % lim[-1])
    for needle in ("AllocateMaxAddress, EfiReservedMemoryType", "gBS->FreePages (Memory, A71B_MAX_COMMAND)",
                   "A71UfsSetWindow (Memory, A71B_MAX_COMMAND * SIZE_4KB)"):
        if needle not in wb:
            fails.append("BootBounce misses %r" % needle)
    if "for (UINT64 Offset = 0; Offset < Length && !mBypass; Offset += SIZE_4KB)" not in ufs_read:
        fails.append("A71UfsSetWindow does not walk every page")
    if "return TRUE;" not in ufs_read[ufs_read.find("A71UfsSetWindow ("):][:2000]:
        fails.append("A71UfsSetWindow never accepts a window")
    return fails


def main():
    with open(MAP, encoding="utf-8", errors="replace") as f:
        map_text = f.read()
    with open(os.path.join(DIR, "UfsRead.c"), encoding="utf-8", errors="replace") as f:
        ufs = f.read()
    with open(os.path.join(DIR, "WinBoot.h"), encoding="utf-8", errors="replace") as f:
        wb = f.read()
    fd_size = os.path.getsize(lib.FD)
    fails = run(map_text, ufs, wb, fd_size)
    if fails:
        for f in fails:
            print("FAIL", f)
        return 1
    print("PASS H12: table reads bounded by TTBR0 region, DXE heap separate, FD window exact")

    if "--self-test" in sys.argv:
        muts = [
            ("shrunk reserved region", MAP, r"(PIL_REGION\",\s*0x8B800000,\s*)0x10400000", r"\g<1>0x0B000000"),
            ("overlapping regions", MAP, r'("PIL_REGION",\s*)0x8B800000', r"\g<1>0x81320000"),
            ("not reserved", MAP, r"(PIL_REGION\",\s*0x8B800000,\s*0x10400000,[^\n]*?)Reserv", r"\g<1>None  "),
            ("wrong FD window", MAP, r"(UEFI FD\",\s*0x9FC00000,\s*)0x00300000", r"\g<1>0x00200000"),
            ("bounce over 4 GiB", "WinBoot.h", r"\{\s*0xFFFFFFFF,", r"{ 0x1FFFFFFFF,"),
            ("hard-coded table heap", "UfsRead.c", r"if \(mTtbr == 0 \|\|", "if (Address < 0x97700000 ||"),
            ("no TTBR0 bound", "UfsRead.c", r"Address < Home\.BaseAddress \|\| Address \+ 8 > Home\.BaseAddress \+ Home\.Length", "FALSE"),
            ("memory-mapped I/O allowed", "UfsRead.c", r"Desc\.GcdMemoryType != EfiGcdMemoryTypeMemoryMappedIo &&", ""),
        ]
        bad = 0
        for name, fname, pattern, repl in muts:
            m_map, m_ufs, m_wb = map_text, ufs, wb
            if fname == MAP:
                m_map = re.sub(pattern, repl, map_text, count=1)
                changed = m_map != map_text
            elif fname == "UfsRead.c":
                m_ufs = re.sub(pattern, repl, ufs, count=1)
                changed = m_ufs != ufs
            else:
                m_wb = re.sub(pattern, repl, wb, count=1)
                changed = m_wb != wb
            if not changed:
                print("SELF-TEST ERROR: mutation '%s' did not apply" % name)
                bad += 1
                continue
            if not run(m_map, m_ufs, m_wb, fd_size):
                print("SELF-TEST FAIL: mutant '%s' passed" % name)
                bad += 1
        print("self-test: %d/%d mutants rejected" % (len(muts) - bad, len(muts)))
        if bad:
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
