#!/usr/bin/env python3
"""REFRESHCLK1 harness: live re-extract asserts REFRESHCLK1-AUDIT.md actuals (stdlib only).
--seed flips REFRESHCLK-ARITHMETIC-NAMED in a scratch copy of the audit -> FAIL rc1 (expected).
Scratch tmp/phase-refreshclk1/ self-cleaned every run.
"""
import argparse, hashlib, pathlib, re, shutil, sys
from fractions import Fraction

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-refreshclk1"
AUDIT = ROOT / "REFRESHCLK1-AUDIT.md"
BIN = pathlib.Path("/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi")
DTS = pathlib.Path("/home/signalss/a71-mainline/linux-android/drivers/gpu/drm/msm/samsung/S6E3FA9_AMB667UM06/dsi_panel_S6E3FA9_AMB667UM06_fhd_octa_cmd.dtsi")
PE_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
CHECKS = []

def check(name, cond, detail=""):
    CHECKS.append((name, bool(cond), str(detail)))
    print(f"{'PASS' if cond else 'FAIL'} {name} {detail}".rstrip())

BLOCKS = {"hdr3": (230033, 234218), "hdr4": (235034, 239219), "hdr5": (239958, 244143)}
# tag, tag_off, val_off, value
BITCLOCK = {
    "hdr3": ("DSIBitClockFrequency", 231783, 231821, "1176500000"),
    "hdr4": ("DSIBitClockFrequency", 236784, 236822, "1200000000"),
    "hdr5": ("DSIBitClockFrequency", 241708, 241746, "1200000000"),
}
REFRESH_TAGS = [  # hdr3: tag, tag_off, val_off, value
    ("DSIRefreshRate", 231741, 231757, "0x3C0000"),
    ("DSIEnableAutoRefresh", 231977, 232012, "True"),
    ("DSIAutoRefreshFrameNumDiv", 232040, 232083, "2"),
]
CENSUS = {  # token -> absolute offsets in hdr3 block (ASCII CI substring hits)
    "refreshrate": [231745, 231770],
    "framerate": [],
    "refresh": [231745, 231770, 231991, 232031, 232048, 232093],
    "fps": [],
    "colordepth": [],
    "bpp": [230169],
}
PORCH = [  # hdr3 tag -> int value (DSITIMECHK1 sums)
    ("HorizontalActive", 1080), ("HorizontalFrontPorch", 120),
    ("HorizontalBackPorch", 122), ("HorizontalSyncPulse", 121),
    ("VerticalActive", 2400), ("VerticalFrontPorch", 248),
    ("VerticalBackPorch", 16), ("VerticalSyncPulse", 2),
]
DTS_LINES = {34: "qcom,mdss-dsi-panel-framerate = <60>;", 35: "qcom,mdss-dsi-panel-clockrate = <1200000000>;",
             1209: "qcom,mdss-dsi-panel-framerate = <60>;", 1211: "qcom,mdss-dsi-panel-clockrate = <1176500000>;"}

def parse_pairs(text, lo):
    out = {}
    for m in re.finditer(r"<([A-Za-z][A-Za-z0-9_]*)((?:\s+[^>]*)?)>([^<]*)</\1>", text):
        out[m.group(1)] = (lo + m.start(), lo + m.start(3), m.group(3))
    return out

def ci_offsets(seg, lo, tok):
    low, needle, out, i = seg.lower(), tok.lower().encode(), [], 0
    while (j := low.find(needle, i)) >= 0:
        out.append(lo + j); i = j + 1
    return out

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true"); args = ap.parse_args()
    audit_text = AUDIT.read_text(errors="replace") if AUDIT.exists() else ""
    if args.seed:
        seed = SCRATCH / "seed" / "REFRESHCLK1-AUDIT.md"; seed.parent.mkdir(parents=True, exist_ok=True)
        seed.write_text(audit_text.replace("REFRESHCLK-ARITHMETIC-NAMED", "REFRESHCLK-SEEDFLIP"))
        audit_text = seed.read_text(errors="replace")
        print(f"SEED flipped REFRESHCLK-ARITHMETIC-NAMED in {seed}")

    d = BIN.read_bytes() if BIN.exists() else b""
    sha = hashlib.sha256(d).hexdigest()
    check("efi size 323584 sha MATCH", len(d) == 323584 and sha == PE_SHA, f"len={len(d)} sha={sha[:12]}")

    pairs_by_block = {}
    for name, (lo, hi) in BLOCKS.items():
        seg = d[lo:hi]
        check(f"{name} block {lo}..{hi} len{hi-lo} xml/open",
              (len(seg), seg[:5], d[hi:hi + 17]) == (hi - lo, b"<?xml", b"<DSIInitSequence>"), (len(seg), seg[:5]))
        pairs_by_block[name] = parse_pairs(seg.decode(errors="replace"), lo)
        tag, to, vo, v = BITCLOCK[name]
        check(f"{name} DSIBitClockFrequency exact no-drift (tag@,val@,value)",
              pairs_by_block[name].get(tag) == (to, vo, v), pairs_by_block[name].get(tag))
        check(f"audit bitclock row {name}", f"| {to} | {vo} | {v} |" in audit_text)
        runs = ci_offsets(seg, lo, "DSIBitClockFrequency")
        check(f"{name} DSIBitClockFrequency name runs x2", len(runs) == 2 and runs[0] == to + 1, runs)
    check("hdr4 tag = hdr3 tag +5001 (block delta)", BITCLOCK["hdr4"][1] - BITCLOCK["hdr3"][1] == 5001)

    # porch sums from live hdr3 tags
    xi = {t: int(pairs_by_block["hdr3"][t][2]) for t, _ in PORCH}
    check("live porch values exact", xi == dict(PORCH), xi)
    htotal = xi["HorizontalActive"] + xi["HorizontalFrontPorch"] + xi["HorizontalBackPorch"] + xi["HorizontalSyncPulse"]
    vtotal = xi["VerticalActive"] + xi["VerticalFrontPorch"] + xi["VerticalBackPorch"] + xi["VerticalSyncPulse"]
    frame = htotal * vtotal
    check("H total 1443 V total 2666 frame 3847038 (live)",
          (htotal, vtotal, frame) == (1443, 2666, 3847038), (htotal, vtotal, frame))
    for frag in ("1080+120+122+121=1443", "2400+248+16+2=2666", "1443*2666=3847038"):
        check(f"audit arithmetic {frag}", frag in audit_text)

    # DTS framerate 60 (quoted divisor input)
    lines = DTS.read_text(errors="replace").splitlines() if DTS.exists() else []
    badl = [(n, lines[n-1].strip() if n <= len(lines) else None, exp) for n, exp in DTS_LINES.items()
            if n > len(lines) or lines[n-1].strip() != exp]
    check("DTS lines exact (:34/:1209 framerate60, :35/:1211 clockrate)", not badl, badl)
    framerate60 = int(re.search(r"<(\d+)>", lines[33]).group(1)) if len(lines) > 33 else None
    check("DTS framerate divisor =60 live", framerate60 == 60, framerate60)
    check("audit DTS framerate frag", "qcom,mdss-dsi-panel-framerate = <60>;" in audit_text)

    # refresh census hdr3 (ASCII CI) + tag-pair values
    lo3, hi3 = BLOCKS["hdr3"]; seg3 = d[lo3:hi3]
    for tok, exp in CENSUS.items():
        got = ci_offsets(seg3, lo3, tok)
        check(f"census CI {tok} x{len(exp)} offsets exact", got == exp, got)
    for frag in ("RefreshRate | ×2 | 231745, 231770", "FrameRate | ×0", "Refresh | ×6 | 231745, 231770, 231991, 232031, 232048, 232093",
                 "Fps/FPS | ×0", "ColorDepth` ×0", "bpp` ×1 @230169"):
        check(f"audit census frag {frag[:28]}", frag in audit_text)
    badt = [(t, pairs_by_block["hdr3"].get(t), exp) for t, *exp0 in REFRESH_TAGS
            if pairs_by_block["hdr3"].get(t) != (exp := tuple(exp0))]
    check("hdr3 refresh tag-pairs exact (tag@,val@,value)", not badt, badt)
    for t, to, vo, v in REFRESH_TAGS:
        check(f"audit refresh row {t}", f"| {t} | {to} | {vo} | {v} |" in audit_text)
    check("hdr4/hdr5 DSIRefreshRate value same 0x3C0000",
          pairs_by_block["hdr4"]["DSIRefreshRate"][2] == pairs_by_block["hdr5"]["DSIRefreshRate"][2] == "0x3C0000",
          (pairs_by_block["hdr4"]["DSIRefreshRate"], pairs_by_block["hdr5"]["DSIRefreshRate"]))

    # arithmetic from live parsed actuals (BitClock ints, porch frame, DTS 60)
    bc = {n: int(pairs_by_block[n]["DSIBitClockFrequency"][2]) for n in BLOCKS}
    exp = {"hdr3": ("305.819698", "5.096995", Fraction(45250000, 147963), Fraction(2262500, 443889)),
           "hdr4": ("311.928294", "5.198805", Fraction(200000000, 641173), Fraction(10000000, 1923519)),
           "hdr5": ("311.928294", "5.198805", Fraction(200000000, 641173), Fraction(10000000, 1923519))}
    for n, (s1, s2, f1, f2) in exp.items():
        q1, q2 = Fraction(bc[n], frame), Fraction(bc[n], frame * framerate60)
        check(f"{n} per-frame exact fraction + 6dp", q1 == f1 and f"{float(q1):.6f}" == s1, (str(q1), f"{float(q1):.6f}"))
        check(f"{n} per-frame60 exact fraction + 6dp", q2 == f2 and f"{float(q2):.6f}" == s2, (str(q2), f"{float(q2):.6f}"))
    ratio = Fraction(bc["hdr4"], bc["hdr3"])
    check("ratio hdr4/hdr3 =2400/2353 =1.019975 (6dp)", ratio == Fraction(2400, 2353) and f"{float(ratio):.6f}" == "1.019975",
          (str(ratio), f"{float(ratio):.6f}"))
    check("hdr5 bitclock == hdr4 bitclock", bc["hdr5"] == bc["hdr4"] == 1200000000, bc)
    for frag in ("1176500000/3847038=305.819698", "1176500000/(3847038*60)=5.096995",
                 "1200000000/3847038=311.928294", "1200000000/(3847038*60)=5.198805",
                 "1200000000/1176500000=2400/2353=1.019975", "45250000/147963", "200000000/641173"):
        check(f"audit formula {frag}", frag in audit_text)
    check("no-bpp-claim boundary stated", "No bpp claim" in audit_text and "ColorDepth` ×0" in audit_text)

    for tok in ["REFRESHCLK-ARITHMETIC-NAMED", f"REFRESHCLK_EFI_SHA={PE_SHA}", "REFRESHCLK_EFI_SIZE=323584",
                "REFRESHCLK_HDR3_BITCLOCK_TAG=231783", "REFRESHCLK_HDR3_BITCLOCK_VAL_AT=231821", "REFRESHCLK_HDR3_BITCLOCK=1176500000",
                "REFRESHCLK_HDR4_BITCLOCK_TAG=236784", "REFRESHCLK_HDR4_BITCLOCK_VAL_AT=236822", "REFRESHCLK_HDR4_BITCLOCK=1200000000",
                "REFRESHCLK_HTOTAL=1443", "REFRESHCLK_VTOTAL=2666", "REFRESHCLK_FRAME=3847038", "REFRESHCLK_REF60=60",
                "REFRESHCLK_REFRESHRATE_CI=2", "REFRESHCLK_FRAMERATE_CI=0", "REFRESHCLK_REFRESH_CI=6", "REFRESHCLK_FPS_CI=0",
                "REFRESHCLK_DSIREFRESHRATE_VAL=0x3C0000", "REFRESHCLK_HDR3_PER_FRAME=305.819698",
                "REFRESHCLK_HDR4_PER_FRAME=311.928294", "REFRESHCLK_RATIO_HDR4_HDR3=2400/2353", "REFRESHCLK_RATIO_DEC6=1.019975"]:
        check(f"audit token {tok}", tok in audit_text)

    if SCRATCH.exists(): shutil.rmtree(SCRATCH)
    check("scratch absent after run", not SCRATCH.exists(), str(SCRATCH))
    failed = [n for n, ok, _ in CHECKS if not ok]
    print(f"RESULT {'PASS' if not failed else 'FAIL'} checks={len(CHECKS)} failed={len(failed)} {failed}")
    return 1 if failed else 0

if __name__ == "__main__":
    try:
        sys.exit(main())
    finally:
        if SCRATCH.exists(): shutil.rmtree(SCRATCH, ignore_errors=True)
