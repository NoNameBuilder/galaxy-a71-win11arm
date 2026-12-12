#!/usr/bin/env python3
"""FBLOCATE1 harness (stdlib only): live re-read Display Reserved sites."""
import hashlib, pathlib, shutil, sys

ROOT = pathlib.Path("/home/signalss/galaxy-a71-win11arm")
UEFI = pathlib.Path("/home/signalss/a71/uefi")
SCRATCH = ROOT / "tmp/phase-fblocatel1"

SEC = "Silicon/Silicium/SiliciumPkg/Sec/Sec.c"
SFB = "Silicon/Silicium/SiliciumPkg/Drivers/SimpleFbDxe/SimpleFb.c"
FBS = "Silicon/Silicium/SiliciumPkg/Library/FrameBufferSerialPortLib/FrameBufferSerialPortLib.c"
HELP = "Silicon/Silicium/SiliciumPkg/Library/MemoryMapHelperLib/MemoryMapHelper.c"
MMAP = "Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c"

PINS = {
 SEC: "9977edb13aeb147e6215ddf335709c1313e26767cceed895b95aad87252d8754",
 SFB: "926136fbf45aef45fda9a18c797e21cc361c2dbe34003176eadf9e98034a05d6",
 FBS: "85e7dba58a1022e042e72a56aff01a09d1fcf7360e5801ce73fa750e253ab7fe",
 HELP: "ec9c5e0f7b9a23fabb8ad7316906742139e0c8f8e49fec74f91a7822b41d5c79",
 MMAP: "3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99",
 "Silicon/Silicium/SiliciumPkg/Sec/Sec.inf":
   "0d4a9f6a1896cdd65491db3effa5c638b3a8a171be1d192651835738767ed392",
 "Silicon/Silicium/SiliciumPkg/Drivers/SimpleFbDxe/SimpleFbDxe.inf":
   "46a6ebe23cd5e4c9ec15dedb18a4e5a34d0fb5560143b0b2924dbb9b8ff0ff53",
 "Silicon/Silicium/SiliciumPkg/Library/FrameBufferSerialPortLib/FrameBufferSerialPortLib.inf":
   "1f396141743fe7169823670ca333e6ef2c6747cc6ad3cb767260cfea83152722",
 "Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc":
   "8938eec290b9e4c9e478c75f9ca948156b067a5e11e3b5bfb6dfeb2f2ee48132",
}
fails = []
def chk(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg)
    if not cond: fails.append(msg)
def lines(p): return p.read_text(errors="ignore").splitlines()
def ln(ls, n): return ls[n-1].strip() if 1 <= n <= len(ls) else "<missing>"
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def check_sites(sec_path, tag):
    sec, sfb, fbs = lines(sec_path), lines(UEFI/SFB), lines(UEFI/FBS)
    chk(ln(sec,29) == 'LocateMemoryRegionByName ("Display Reserved", &FrameBufferRegion);', f"{tag} Sec.c:29 space literal: {ln(sec,29)!r}")
    chk(ln(sec,30) == 'LocateMemoryRegionByName ("Display_Reserved", &FrameBufferRegion);', f"{tag} Sec.c:30 underscore literal: {ln(sec,30)!r}")
    chk(ln(sfb,97) == 'LocateMemoryRegionByName ("Display Reserved", &FrameBufferRegion);', f"{tag} SimpleFb.c:97 space literal: {ln(sfb,97)!r}")
    chk(ln(sfb,98) == 'LocateMemoryRegionByName ("Display_Reserved", &FrameBufferRegion);', f"{tag} SimpleFb.c:98 underscore literal: {ln(sfb,98)!r}")
    chk(ln(fbs,228) == 'LocateMemoryRegionByName ("Display Reserved", &FbRegion);', f"{tag} FrameBufferSerialPortLib.c:228 space literal: {ln(fbs,228)!r}")
    chk(ln(fbs,229) == 'LocateMemoryRegionByName ("Display_Reserved", &FbRegion);', f"{tag} FrameBufferSerialPortLib.c:229 underscore literal: {ln(fbs,229)!r}")
    for ls, n in ((sec,29),(sec,30),(sfb,97),(sfb,98),(fbs,228),(fbs,229)):
        s = ln(ls, n)
        chk(s.startswith("LocateMemoryRegionByName") and "Status" not in s and "EFI_ERROR" not in s and not s.startswith("if"), f"{tag} line {n} return discarded: {s!r}")
    chk(ln(sec,33) == "if (FrameBufferRegion.Address != 0 && FrameBufferRegion.Length != 0) {", f"{tag} Sec.c:33 guard: {ln(sec,33)!r}")
    chk(ln(sec,34) == "ZeroMem ((VOID *)FrameBufferRegion.Address, FrameBufferRegion.Length);", f"{tag} Sec.c:34 ZeroMem full length: {ln(sec,34)!r}")
    chk(ln(sec,26) == "EFI_MEMORY_REGION_DESCRIPTOR FrameBufferRegion;", f"{tag} Sec.c:26 uninit decl: {ln(sec,26)!r}")
    chk("#ifndef MDEPKG_NDEBUG" in ln(sec,21), f"{tag} Sec.c:21 debug-only gate: {ln(sec,21)!r}")
    chk(ln(sfb,101) == "if (!FrameBufferRegion.Address) {", f"{tag} SimpleFb.c:101 Address-only guard: {ln(sfb,101)!r}")
    chk(ln(sfb,103) == "return EFI_NOT_FOUND;", f"{tag} SimpleFb.c:103 return NOT_FOUND: {ln(sfb,103)!r}")
    chk(ln(sfb,120) == "*BaseAddress = FrameBufferRegion.Address;", f"{tag} SimpleFb.c:120 base pass, Length unused: {ln(sfb,120)!r}")
    chk("FrameBufferRegion.Length" not in "\n".join(sfb), f"{tag} SimpleFb.c Length never read (count=0)")
    chk(ln(sfb,168) == "mFrameBuffer.Mode->FrameBufferBase = BaseAddress;", f"{tag} SimpleFb.c:168 GOP FrameBufferBase: {ln(sfb,168)!r}")
    chk(ln(sfb,169) == "mFrameBuffer.Mode->FrameBufferSize = Width * Height * (ColorDepth / 8);", f"{tag} SimpleFb.c:169 GOP size from PCDs not descriptor: {ln(sfb,169)!r}")
    chk(ln(sfb,270) == "if (EFI_ERROR (Status)) {" and ln(sfb,271) == "return Status;", f"{tag} SimpleFb.c:270-271 caller propagates: {ln(sfb,270)!r} / {ln(sfb,271)!r}")
    chk(ln(fbs,230) == "if (!FbRegion.Address && !FbRegion.Length) {", f"{tag} FrameBufferSerialPortLib.c:230 both-zero guard: {ln(fbs,230)!r}")
    chk(ln(fbs,231) == "return EFI_NOT_FOUND;", f"{tag} FrameBufferSerialPortLib.c:231 return NOT_FOUND: {ln(fbs,231)!r}")
    chk(ln(fbs,235) == "*Base   = FbRegion.Address;" and ln(fbs,236) == "*Length = FbRegion.Length;", f"{tag} 235-236 base+length pass: {ln(fbs,235)!r} / {ln(fbs,236)!r}")
    chk(ln(fbs,253) == "if (EFI_ERROR (Status)) {" and ln(fbs,254) == "return 0;", f"{tag} 253-254 SerialPortWrite drops output: {ln(fbs,253)!r} / {ln(fbs,254)!r}")
    chk("FbBase + FbLength" in ln(fbs,146), f"{tag} :146 Length only as cursor offset base: {ln(fbs,146)!r}")
    chk(sec.count if False else "\n".join(sec).count("FrameBufferRegion.Length") == 2, f"{tag} Sec Length count==2")
    chk("\n".join(fbs).count("FbRegion.Length") == 2, f"{tag} FbRegion.Length count==2")

def main():
    seed = "--seed" in sys.argv
    before = {k: sha(UEFI/k) for k in PINS}
    for k, v in PINS.items():
        chk(before[k] == v, f"sha pin {k} == {v[:12]}..")
    sec_path = UEFI/SEC
    if seed:
        dest_dir = SCRATCH/"seedtree"; dest_dir.mkdir(parents=True, exist_ok=True)
        dest = dest_dir/"Sec.c"
        txt = (UEFI/SEC).read_text(errors="ignore").replace('LocateMemoryRegionByName ("Display Reserved"', 'LocateMemoryRegionByName ("Display Reserveq"', 1)
        dest.write_text(txt)
        print(f"SEED flipped copy at {dest} (Display Reserved->Display Reserveq L29)")
        try:
            check_sites(dest, "[seed]")
        finally:
            shutil.rmtree(SCRATCH, ignore_errors=True)
            print(f"SEED scratch removed; exists={SCRATCH.exists()}")
        after = {k: sha(UEFI/k) for k in PINS}
        chk(after == before, "seed prod hashes untouched")
        print("RESULT FAIL (seed, as required)" if fails else "RESULT PASS (seed UNEXPECTED)")
        return 1 if fails else 0
    check_sites(sec_path, "[live]")
    help_ls, mmap_ls = lines(UEFI/HELP), lines(UEFI/MMAP)
    chk("AsciiStriCmp (RegionName, MemoryDescriptor[i].Name)" in ln(help_ls,23), f"helper:23 compare: {ln(help_ls,23)!r}")
    chk(ln(help_ls,28) == "*MemoryRegionDescriptor = MemoryDescriptor[i];", f"helper:28 copy-on-match only: {ln(help_ls,28)!r}")
    chk(ln(help_ls,30) == "return EFI_SUCCESS;" and ln(help_ls,33) == "return EFI_NOT_FOUND;", f"helper:30/33 returns: {ln(help_ls,30)!r} / {ln(help_ls,33)!r}")
    chk(ln(mmap_ls,50) == '{"Display Reserved", 0x9C000000, 0x01800000, AddMem, MEM_RES, SYS_MEM_CAP, Reserv, WRITE_THROUGH_XN},', f"MemoryMapLib.c:50 descriptor exact: {ln(mmap_ls,50)!r}")
    chk("MODULE_TYPE                    = SEC" in (UEFI/"Silicon/Silicium/SiliciumPkg/Sec/Sec.inf").read_text(errors="ignore"), "Sec.inf MODULE_TYPE=SEC")
    chk("MODULE_TYPE                    = DXE_DRIVER" in (UEFI/"Silicon/Silicium/SiliciumPkg/Drivers/SimpleFbDxe/SimpleFbDxe.inf").read_text(errors="ignore"), "SimpleFbDxe.inf MODULE_TYPE=DXE_DRIVER")
    fb_inf = (UEFI/"Silicon/Silicium/SiliciumPkg/Library/FrameBufferSerialPortLib/FrameBufferSerialPortLib.inf").read_text(errors="ignore")
    chk("MODULE_TYPE                    = BASE" in fb_inf and "LIBRARY_CLASS                  = SerialPortLib" in fb_inf, "FrameBufferSerialPortLib.inf BASE/SerialPortLib")
    dsc = lines(UEFI/"Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc")
    chk("SerialPortLib|SiliciumPkg/Library/FrameBufferSerialPortLib/FrameBufferSerialPortLib.inf" in ln(dsc,162), f"dsc.inc:162 DEBUG SerialPortLib map: {ln(dsc,162)!r}")
    chk("!if $(TARGET) == DEBUG" in ln(dsc,161), f"dsc.inc:161 gate: {ln(dsc,161)!r}")
    audit = (ROOT/"FBLOCATE1-AUDIT.md").read_text(errors="ignore")
    for tok in ("FBLOCATE-SITES-NAMED","0x9C000000","0x01800000","Display_Reserved","Sec.c:29","SimpleFb.c:97","FrameBufferSerialPortLib.c:228","EFI_NOT_FOUND","DXE_DRIVER"):
        chk(tok in audit, f"audit token {tok!r}")
    lb = (ROOT/"LOCATEBYNAME1-AUDIT.md").read_text(errors="ignore")
    chk("FrameBufferSerialPortLib.c:228" in lb and "SimpleFb.c:97" in lb and "Sec.c:29" in lb, "LOCATEBYNAME1 site table tokens present")
    after = {k: sha(UEFI/k) for k in PINS}
    chk(after == before, "hash spot stable before/after")
    print("RESULT FAIL" if fails else "RESULT PASS")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())
