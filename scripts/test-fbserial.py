#!/usr/bin/env python3
"""FBSERIAL harness (stdlib only): FrameBufferSerialPortLib write-path +
geometry arithmetic for FD10 (a71). Reads snapshot copies in
tmp/phase-fbserial/snap/ first, then live trees read-only
(/home/signalss/a71/uefi, basecore feed for ArmArchTimerLib).
Exit 0 PASS, 1 FAIL. --seed flips the Y-wrap comparator in a tmp copy
and must FAIL (exit 1); production sources untouched.
"""
import hashlib
import re
import sys
from pathlib import Path

ROOT = Path("/home/signalss/galaxy-a71-win11arm")
SNAP = ROOT / "tmp/phase-fbserial/snap"
UEFI = Path("/home/signalss/a71/uefi")
BASECORE = Path("/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c")

FB_REL = "Silicon/Silicium/SiliciumPkg/Library/FrameBufferSerialPortLib"


def find(name, rel_candidates):
    for p in rel_candidates:
        if p.exists():
            return p, p.read_text(errors="replace")
    return None, None


def locate(filename, live_rel=None):
    cands = [SNAP / filename]
    if live_rel:
        cands.append(UEFI / live_rel)
    return find(filename, cands)


def sha1_of(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check_all(fb_c, fb_h, font_h, a71_dsc, dsc_inc, memmap_c, timer_c,
              fb_label):
    errs = []

    def need(cond, msg):
        print(("  ok  " if cond else "FAIL  ") + msg)
        if not cond:
            errs.append(msg)

    # --- source tokens: SerialPortWrite path ---
    need(fb_c is not None, f"FrameBufferSerialPortLib.c found ({fb_label})")
    if fb_c is None:
        return errs
    need(re.search(r"for \(UINTN i = 0; i < NumberOfBytes; i\+\+\)", fb_c),
         "SerialPortWrite bounded loop i<NumberOfBytes")
    need("WriteFrameBuffer (FbBase, FbLength, *Buffer++)" in fb_c,
         "per-char WriteFrameBuffer(*Buffer++) - no buffering")
    need("WriteBackInvalidateDataCacheRange ((VOID *)FbBase, FbLength)" in fb_c,
         "per-call cache flush whole FbLength")
    need("ArmDisableInterrupts ()" in fb_c and "ArmEnableInterrupts ()" in fb_c,
         "interrupt disable/enable bracket in SerialPortWrite")
    need(fb_c.count("MicroSecondDelay (FB_DELAY_US)") == 1,
         "exactly one MicroSecondDelay(FB_DELAY_US) (AdvanceNewLine)")
    need("while" not in fb_c, "no while loop in FrameBufferSerialPortLib.c")
    need(re.search(r"for \(UINT8 i = 0; i < FontScale; i\+\+\)", fb_c),
         "bounded DrawPixel/DrawRow FontScale loops")
    need(re.search(r"for \(UINT8 Row = 0; Row < 12; Row\+\+\)", fb_c),
         "bounded DrawGlyph Row<12 loop")
    need("FbBase + FbLength - sizeof (EFI_FRAME_BUFFER_POSITION)" in fb_c,
         "cursor stored at FbBase+FbLength-sizeof(pos) (last 8B)")
    need("CurrentPosition->YPos >= MaxPosition.YPos" in fb_c,
         "Y wrap >= MaxPosition.YPos (seed flips this)")
    need("CurrentPosition->XPos >= MaxPosition.XPos" in fb_c,
         "X wrap >= MaxPosition.XPos")
    need("ZeroMem ((VOID *)FbBase, FB_WIDTH * FB_HEIGHT * FB_BPP)" in fb_c,
         "Y wrap clears FB_WIDTH*FB_HEIGHT*FB_BPP only (cursor tail kept)")
    need("LocateMemoryRegionByName (\"Display Reserved\"" in fb_c,
         "GetFrameBufferMemory locates 'Display Reserved'")
    need("if (EFI_ERROR (Status))" in fb_c and "return 0;" in fb_c,
         "not-found -> SerialPortWrite returns 0 (no block)")

    # --- FrameBuffer.h / Font.h tokens ---
    need(fb_h is not None and "FixedPcdGet32 (PcdFrameBufferWidth)" in fb_h
         and "FixedPcdGet32 (PcdFrameBufferHeight)" in fb_h
         and "FixedPcdGet8  (PcdFrameBufferColorDepth)" in fb_h
         and "FixedPcdGet32 (PcdFrameBufferDelay)" in fb_h,
         "FB_WIDTH/HEIGHT/BPP/DELAY are FixedPcd gets")
    mfw = re.search(r"#define FONT_WIDTH\s+(\d+)", font_h or "")
    mfh = re.search(r"#define FONT_HEIGHT\s+(\d+)", font_h or "")
    need(bool(mfw) and bool(mfh), "Font.h FONT_WIDTH/FONT_HEIGHT defines")
    font_w = int(mfw.group(1)) if mfw else 0
    font_hv = int(mfh.group(1)) if mfh else 0
    need((font_w, font_hv) == (5, 16), f"font {font_w}x{font_hv} == 5x16")

    # --- PCD values ---
    def pcd(text, name):
        m = re.search(r"PcdFrameBuffer" + name + r"\|(\d+)", text or "")
        return int(m.group(1)) if m else None

    W = pcd(a71_dsc, "Width"); H = pcd(a71_dsc, "Height")
    depth = pcd(a71_dsc, "ColorDepth"); delay = pcd(dsc_inc, "Delay")
    need((W, H, depth) == (1080, 2400, 32),
         f"a71.dsc FB {W}x{H}x{depth} == 1080x2400x32")
    need(delay == 10000, f"SiliciumPkg.dsc.inc PcdFrameBufferDelay={delay} == 10000")

    # --- descriptor geometry ---
    md = re.search(r'\{"Display Reserved",\s*(0x[0-9A-Fa-f]+),\s*(0x[0-9A-Fa-f]+)',
                   memmap_c or "")
    need(bool(md), "MemoryMapLib.c 'Display Reserved' descriptor parsed")
    need(bool(re.search(r'\{"GPU_CC",', memmap_c or "")),
         "GPU_CC is separate MMIO descriptor (not FB base)")
    if not (md and W and H and depth):
        return errs
    base = int(md.group(1), 16); region = int(md.group(2), 16)
    bpp = depth // 8
    scale = 1 if min(W, H) < 426 else min(W, H) // 426
    max_x = W // ((font_w + 1) * scale)
    max_y = H // ((font_hv - 4) * scale)
    fb_bytes = W * H * bpp
    glyph_w = (font_w + 1) * scale
    glyph_h = (font_hv - 4) * scale
    scanline = W * bpp
    stride = (W - font_w * scale) * bpp
    worst_start = (max_y - 1) * glyph_h * scanline + (max_x - 1) * glyph_w * bpp
    worst_end = worst_start + (glyph_h - 1) * scanline + font_w * scale * bpp
    print(f"  geo scale={scale} cell={glyph_w}x{glyph_h} max={max_x}x{max_y} "
          f"fb={fb_bytes}({fb_bytes:#x}) region={region:#x} "
          f"worst_end={worst_end} margin={region - fb_bytes}")
    need(scale == 2, f"FontScale={scale} == 2 (1080//426)")
    need((max_x, max_y) == (90, 100), f"max pos {max_x}x{max_y} == 90x100")
    need(base == 0x9C000000 and region == 0x01800000,
         f"Display Reserved {base:#x}+{region:#x} == 0x9c000000+0x01800000")
    need(fb_bytes == 10368000, f"FB bytes {fb_bytes} == 10368000")
    need(worst_end == fb_bytes - 8,
         f"worst glyph end {worst_end} == fb-8 (spacing col spare)")
    need(worst_end < fb_bytes <= region,
         "worst write fits FB and region (no escape after N chars)")
    need(region - fb_bytes == 14797824, "region margin 14797824 B")
    need(max_y * glyph_h * scanline == fb_bytes,
         "Y==MaxY row start == fb_bytes: wrap must fire before drawing row 100")
    need(max_x * max_y == 9000, "capacity 9000 chars before clear+restart")
    need(stride == scanline - font_w * scale * bpp,
         "DrawGlyph Stride lands on next scanline")

    # --- TimerLib (only conditional wait on the path) ---
    if timer_c is not None:
        need("while (TimerTicks64 > 0)" in timer_c,
             "ArmArchTimerLib NanoSecondDelay while(TimerTicks64>0) "
             "(terminates iff CNTVCT advances)")
        need("while (MicroSeconds >= 1000000U)" in timer_c,
             "MicroSecondDelay chunk loop bounded by argument")
    else:
        print("  note: ArmArchTimerLib.c not found (timer tokens skipped)")
    return errs


def main():
    seed_mode = "--seed" in sys.argv
    fb_path, fb_c = locate("FrameBufferSerialPortLib.c",
                           f"{FB_REL}/FrameBufferSerialPortLib.c")
    _, fb_h = locate("FrameBuffer.h", f"{FB_REL}/FrameBuffer.h")
    _, font_h = locate("Font.h", f"{FB_REL}/Font.h")
    _, a71_dsc = locate("a71.dsc", "Platforms/Samsung/a71Pkg/a71.dsc")
    _, dsc_inc = locate("SiliciumPkg.dsc.inc",
                        "Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc")
    mm_path, memmap_c = locate("MemoryMapLib.c",
                               "Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c")
    timer_path, timer_c = locate(
        "ArmArchTimerLib.c",
        "../UniXNU/out/feeds/mu_basecore-8f10084c/ArmPkg/Library/ArmArchTimerLib/ArmArchTimerLib.c")
    if timer_c is None:
        tp = BASECORE / "ArmPkg/Library/ArmArchTimerLib/ArmArchTimerLib.c"
        if tp.exists():
            timer_path, timer_c = tp, tp.read_text(errors="replace")

    label = str(fb_path) if fb_path else "NOT FOUND"
    if seed_mode:
        if fb_c is None:
            print("FAIL  seed: production source not found")
            return 1
        before = sha1_of(fb_path)
        seed_dir = ROOT / "tmp/phase-fbserial"
        seed_dir.mkdir(parents=True, exist_ok=True)
        seed_path = seed_dir / "seed-FrameBufferSerialPortLib.c"
        seeded = fb_c.replace("CurrentPosition->YPos >= MaxPosition.YPos",
                              "CurrentPosition->YPos > MaxPosition.YPos")
        assert seeded != fb_c, "seed flip did not change source"
        seed_path.write_text(seeded)
        print(f"seed: {seed_path} (Y wrap >= flipped to >)")
        errs = check_all(seeded, fb_h, font_h, a71_dsc, dsc_inc, memmap_c,
                         timer_c, f"seeded copy {seed_path}")
        after = sha1_of(fb_path)
        print(f"production sha256 unchanged: {before == after}")
        if before == after:
            errs.append("production modified by seed") if before != after else None
        seed_path.unlink(missing_ok=True)
        if errs:
            print(f"SEED RESULT: FAIL as required ({len(errs)} check(s))")
            return 1
        print("SEED RESULT: UNEXPECTED PASS (harness cannot fail)")
        return 0

    errs = check_all(fb_c, fb_h, font_h, a71_dsc, dsc_inc, memmap_c,
                     timer_c, label)
    print("PASS" if not errs else f"FAIL ({len(errs)} check(s))")
    return 0 if not errs else 1


if __name__ == "__main__":
    sys.exit(main())
