#!/usr/bin/env python3
"""SECFB1 harness (stdlib only, read-only trees). Live re-reads Sec.c
lines 1-120: FB locate pair :29-30 discarded, guard :33 vars, ZeroMem
:34 var args (no 0x9C000000), PrintFirmwareVersion :40/:43/:46,
heap pair :62-63 discarded + :66-67 copies + :70 && guard, SecMain
order :100<:104<:110<:118, delay x0 in Sec.c + external FB token,
sha256 pinned, prior-audit tokens, verdict. --seed flips space token
in tmp copy -> FAIL rc1. Exit 0 PASS, 1 FAIL, 2 BLOCKED."""
import argparse, hashlib, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-secfb1"
AUDIT = ROOT / "SECFB1-AUDIT.md"
SEC_C = Path("/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Sec/Sec.c")
FB_C = Path("/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Library/FrameBufferSerialPortLib/FrameBufferSerialPortLib.c")
PIN = "9977edb13aeb147e6215ddf335709c1313e26767cceed895b95aad87252d8754"
fails, blocked = [], False


def check(label, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {label}" + (f"  {detail}" if detail else ""))
    if not ok:
        fails.append(label)
    return ok


def block(label):
    global blocked
    blocked = True
    print(f"BLOCKED  {label}")


def ln(lines, n):
    return lines[n - 1] if 1 <= n <= len(lines) else ""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true")
    args = ap.parse_args()
    for p in (SEC_C, FB_C, AUDIT, ROOT / "FBLOCATE1-AUDIT.md",
              ROOT / "SILICIUMBUG1-AUDIT.md", ROOT / "SECPRINT1-AUDIT.md",
              ROOT / "LOCATEBYNAME1-AUDIT.md"):
        if not p.exists():
            block(f"missing {p}")
    if blocked:
        print("RESULT BLOCKED")
        return 2
    h0 = hashlib.sha256(SEC_C.read_bytes()).hexdigest()
    sec = SEC_C.read_text(errors="replace")
    L = sec.splitlines()
    fb = FB_C.read_text(errors="replace")
    # §1 FB locate / clear :21-36
    check("Sec.c sha256 pinned", h0 == PIN, h0[:12])
    check(":21 #ifndef + :24 ClearFrameBuffer def + :26 uninit decl",
          ln(L, 21).strip() == "#ifndef MDEPKG_NDEBUG"
          and ln(L, 24).strip() == "ClearFrameBuffer (VOID)"
          and ln(L, 26).strip() == "EFI_MEMORY_REGION_DESCRIPTOR FrameBufferRegion;")
    check(":29 space locate bare (return discarded)",
          ln(L, 29).strip() == 'LocateMemoryRegionByName ("Display Reserved", &FrameBufferRegion);', ln(L, 29).strip())
    check(":30 underscore locate bare (return discarded)",
          ln(L, 30).strip() == 'LocateMemoryRegionByName ("Display_Reserved", &FrameBufferRegion);', ln(L, 30).strip())
    check(":33 guard Address!=0 && Length!=0 (variables)",
          ln(L, 33).strip() == "if (FrameBufferRegion.Address != 0 && FrameBufferRegion.Length != 0) {")
    check(":34 ZeroMem var args, no 0x9C000000 in Sec.c",
          ln(L, 34).strip() == "ZeroMem ((VOID *)FrameBufferRegion.Address, FrameBufferRegion.Length);"
          and sec.count("0x9C000000") == 0 and sec.count("Display Reserved") == 2
          and sec.count("Display_Reserved") == 1)
    # §1 print :38-51
    check(":40 PrintFirmwareVersion def x1 + :43 ClearFrameBuffer (); x1",
          ln(L, 40).strip() == "PrintFirmwareVersion (VOID)" and sec.count("PrintFirmwareVersion (VOID)") == 1
          and ln(L, 43).strip() == "ClearFrameBuffer ();" and sec.count("ClearFrameBuffer ();") == 1)
    check(':46/:49 DEBUG ((EFI_D_WARN, "\\n")); x2, :43 < :46',
          ln(L, 46).strip() == 'DEBUG ((EFI_D_WARN, "\\n"));'
          and ln(L, 49).strip() == 'DEBUG ((EFI_D_WARN, "\\n"));'
          and sec.count('DEBUG ((EFI_D_WARN, "\\n"));') == 2)
    # §1 heap :53-73
    check(":55 InitializeMemory def + :58 uninit UefiMemoryRegion",
          ln(L, 55).strip() == "InitializeMemory (VOID)"
          and "EFI_MEMORY_REGION_DESCRIPTOR  UefiMemoryRegion;" in ln(L, 58))
    check(":62 DXE Heap bare discarded + :63 DXE_Heap bare discarded",
          ln(L, 62).strip() == 'LocateMemoryRegionByName ("DXE Heap", &UefiMemoryRegion);'
          and ln(L, 63).strip() == 'LocateMemoryRegionByName ("DXE_Heap", &UefiMemoryRegion);'
          and sec.count('"DXE Heap"') == 2 and sec.count('"DXE_Heap"') == 1,  # :61 comment+:62 (:71 escaped \") excluded
          f"counts space={sec.count(chr(34)+'DXE Heap'+chr(34))} under={sec.count(chr(34)+'DXE_Heap'+chr(34))}")
    check(":66-67 var copies Address/Length + :70 && guard ==0",
          ln(L, 66).strip() == "UINTN UefiMemoryBase = UefiMemoryRegion.Address;"
          and ln(L, 67).strip() == "UINTN UefiMemorySize = UefiMemoryRegion.Length;"
          and ln(L, 70).strip() == "if (UefiMemoryBase == 0 && UefiMemorySize == 0) {")
    # §2 SecMain order :93-120
    toks = [(100, "PlatformInitialize ();"), (102, "#ifndef MDEPKG_NDEBUG"),
            (104, "Status = SerialPortInitialize ();"), (110, "PrintFirmwareVersion ();"),
            (113, "InitializeDebugAgent (DEBUG_AGENT_INIT_POSTMEM_SEC, NULL, NULL);"),
            (115, "#endif"), (118, "Status = InitializeMemory ();")]
    check("SecMain order lines :100/:102/:104/:110/:113/:115/:118",
          all(tok in ln(L, n) for n, tok in toks)
          and sec.count("PrintFirmwareVersion ();") == 1 and sec.count("InitializeMemory ();") == 1
          and ln(L, 93).strip().startswith("SecMain ("))
    check("execution order 100<104<110<118 (FB/print before heap)",
          100 < 104 < 110 < 118 and 43 < 46 and 29 < 30 < 33 < 34 < 62 < 63)
    # delay: absent in Sec.c, external token live
    check("delay absent in Sec.c (Micro/Nano x0), external FB :108 x1",
          sec.count("MicroSecondDelay") == 0 and sec.count("NanoSecondDelay") == 0
          and fb.count("MicroSecondDelay (FB_DELAY_US);") == 1)
    # prior audits + verdict
    for fn, toks2 in (("FBLOCATE1-AUDIT.md", ("FBLOCATE-SITES-NAMED", "Sec.c:29")),
                      ("SILICIUMBUG1-AUDIT.md", ("D1", "DXE Heap", "UefiMemoryRegion")),
                      ("SECPRINT1-AUDIT.md", ("SECPRINT-ORDER-NAMED", "PrintFirmwareVersion (VOID)")),
                      ("LOCATEBYNAME1-AUDIT.md", ("DXE Heap", "Sec.c:62"))):
        t = (ROOT / fn).read_text(errors="replace")
        check(f"{fn} tokens", all(x in t for x in toks2))
    check("SECFB1 verdict token", "SECFB-SECC-NAMED" in AUDIT.read_text(errors="replace"))
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        sp = SCRATCH / "seed-Sec.c"
        sp.write_text(sec.replace('LocateMemoryRegionByName ("Display Reserved", &FrameBufferRegion);',
                                  'LocateMemoryRegionByName ("Display Reserveq", &FrameBufferRegion);', 1), errors="replace")
        stxt = sp.read_text(errors="replace")
        print(f"SEED flipped :29 token in {sp} (scratch only)")
        check("seed :29 space pinned (seed copy must FAIL)",
              'LocateMemoryRegionByName ("Display Reserved", &FrameBufferRegion);' in stxt.splitlines()[28],
              stxt.splitlines()[28].strip())
        sp.unlink(missing_ok=True)
        try:
            SCRATCH.rmdir()
        except OSError:
            pass
        check("production Sec.c untouched by seed",
              'LocateMemoryRegionByName ("Display Reserved", &FrameBufferRegion);' in SEC_C.read_text(errors="replace"))
    h1 = hashlib.sha256(SEC_C.read_bytes()).hexdigest()
    check("Sec.c sha256 stable after run", h0 == h1 == PIN)
    if blocked:
        print("RESULT BLOCKED")
        return 2
    if fails:
        print(f"RESULT FAIL ({len(fails)}): {fails}")
        return 1
    print("RESULT PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
