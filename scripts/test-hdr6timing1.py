#!/usr/bin/env python3
"""HDR6TIMING1 harness: live re-extract asserts HDR6TIMING1-AUDIT.md actuals (stdlib only).
--seed flips HDR6TIMING-COMPARED in a scratch copy of the audit -> FAIL rc1 (expected).
Scratch tmp/phase-hdr6timing1/ self-cleaned every run.
"""
import argparse, hashlib, pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-hdr6timing1"
AUDIT = ROOT / "HDR6TIMING1-AUDIT.md"
BIN = pathlib.Path("/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi")
PE_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
CHECKS = []

def check(name, cond, detail=""):
    CHECKS.append((name, bool(cond), str(detail)))
    print(f"{'PASS' if cond else 'FAIL'} {name} {detail}".rstrip())

def offs(d, tok):
    return [m.start() for m in re.finditer(re.escape(tok), d)]

# tag, hdr3 (tag@, val@, value), hdr6 (tag@, val@, value) -- from HDR3TIMING1 §1 + live hdr6
CORE = [
    ("HorizontalActive", (230219,230256,"1080"), (245040,245077,"1080")),
    ("HorizontalFrontPorch", (230280,230321,"120"), (245101,245142,"120")),
    ("HorizontalBackPorch", (230348,230388,"122"), (245169,245209,"122")),
    ("HorizontalSyncPulse", (230414,230454,"121"), (245235,245275,"121")),
    ("HorizontalSyncSkew", (230480,230519,"0"), (245301,245340,"0")),
    ("HorizontalLeftBorder", (230542,230583,"0"), (245363,245404,"0")),
    ("HorizontalRightBorder", (230608,230650,"0"), (245429,245471,"0")),
    ("VerticalActive", (230676,230711,"2400"), (245497,245532,"2400")),
    ("VerticalFrontPorch", (230733,230767,"248"), (245554,245588,"16")),
    ("VerticalBackPorch", (230792,230825,"16"), (245612,245645,"2")),
    ("VerticalSyncPulse", (230848,230881,"2"), (245667,245700,"2")),
    ("VerticalSyncSkew", (230903,230935,"0"), (245722,245754,"0")),
    ("VerticalTopBorder", (230956,230989,"0"), (245775,245808,"0")),
    ("VerticalBottomBorder", (231011,231047,"0"), (245830,245866,"0")),
    ("DSIRefreshRate", (231741,231757,"0x3C0000"), (246560,246576,"0x3C0000")),
    ("DSIBitClockFrequency", (231783,231821,"1176500000"), (246602,246640,"1200000000")),
    ("DSITEvSyncStartPos", (232213,232233,"2400"), (247032,247052,"2400")),
    ("DSITEvSyncInitVal", (232259,232278,"2400"), (247078,247097,"2400")),
]
DSI3 = {"DSITimingCLKZeroValue":(233226,"0x27"),"DSITimingCLKPrepareValue":(233297,"0x0A"),
 "DSITimingCLKTrailValue":(233369,"0x0A"),"DSITimingHSExitValue":(233437,"0x27"),
 "DSITimingHSZeroValue":(233503,"0x25"),"DSITimingHSPrepareValue":(233572,"0x0A"),
 "DSITimingHSTrailValue":(233642,"0x0B"),"DSITimingHSRequestValue":(233712,"0x07 "),
 "DSITimingTASureValue":(233782,"0x00 "),"DSITimingTAGoValue":(233847,"0x02"),
 "DSITimingTAGetValue":(233910,"0x04"),"DSITimingCLKPreValue":(234115,"0x3B"),
 "DSITimingCLKPostValue":(234182,"0x0F")}
DSI6 = {"DSITimingCLKZeroValue":(248045,"0x27"),"DSITimingCLKPrepareValue":(248116,"0x0A"),
 "DSITimingCLKTrailValue":(248188,"0x0A"),"DSITimingHSExitValue":(248256,"0x27"),
 "DSITimingHSZeroValue":(248322,"0x25"),"DSITimingHSPrepareValue":(248391,"0x0A"),
 "DSITimingHSTrailValue":(248461,"0x0B"),"DSITimingHSRequestValue":(248531,"0x07 "),
 "DSITimingTASureValue":(248601,"0x00 "),"DSITimingTAGoValue":(248666,"0x02"),
 "DSITimingTAGetValue":(248729,"0x04"),"DSITimingCLKPreValue":(248934,"0x3B"),
 "DSITimingCLKPostValue":(249001,"0x10")}
CTX32_244978 = " Single DSI Command Mode Panel (1080x2400 24bpp)</PanelDescripti"

def parse_pairs(text, lo):
    return {m.group(1): (lo+m.start(), lo+m.start(3), m.group(3))
            for m in re.finditer(r"<([A-Za-z][A-Za-z0-9_]*)((?:\s+[^>]*)?)>([^<]*)</\1>", text)}

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true"); args = ap.parse_args()
    audit_text = AUDIT.read_text(errors="replace") if AUDIT.exists() else ""
    if args.seed:
        seed = SCRATCH / "seed" / "HDR6TIMING1-AUDIT.md"; seed.parent.mkdir(parents=True, exist_ok=True)
        seed.write_text(audit_text.replace("HDR6TIMING-COMPARED", "HDR6TIMING-SEEDFLIP"))
        audit_text = seed.read_text(errors="replace")
        print(f"SEED flipped HDR6TIMING-COMPARED in {seed}")

    d = BIN.read_bytes() if BIN.exists() else b""
    sha = hashlib.sha256(d).hexdigest()
    check("efi size 323584 sha MATCH", len(d)==323584 and sha==PE_SHA, f"len={len(d)} sha={sha[:12]}")

    xmls = [m.start() for m in re.finditer(rb"<\?xml", d)]
    check("xml x6 exact, nearest <=244978 is 244854",
          xmls==[211892,224460,230033,235034,239958,244854] and max(x for x in xmls if x<=244978)==244854, xmls)
    check("open#6 <DSIInitSequence> @249037", d[249037:249037+17]==b"<DSIInitSequence>", d[249037:249037+17])

    lo6, hi6 = 244854, 249037
    lo3, hi3 = 230033, 234218
    seg6, seg3 = d[lo6:hi6], d[lo3:hi3]
    check("hdr6 block [244854,249037) len4183 xml/open",
          (len(seg6), seg6[:5], d[hi6:hi6+17])==(4183, b"<?xml", b"<DSIInitSequence>"), (len(seg6), seg6[:5]))
    check("hdr3 block [230033,234218) len4185 (reference)",
          len(seg3)==4185 and seg3[:5]==b"<?xml")
    p6, p3 = parse_pairs(seg6.decode(errors="replace"), lo6), parse_pairs(seg3.decode(errors="replace"), lo3)

    bad3 = [(t,p3.get(t),e) for t,e,_ in [(t,h3,h6) for t,h3,h6 in CORE] if p3.get(t)!=e]
    bad6 = [(t,p6.get(t),e) for t,_,e in CORE if p6.get(t)!=e]
    check("core 18 hdr3 triples exact", len(CORE)==18 and not bad3, bad3)
    check("core 18 hdr6 triples exact (HAct1080@245077 VAct2400@245532)", not bad6, bad6)
    for t,h3,h6 in CORE:
        check(f"audit compare row {t}", f"| {t} | {h3[2]} ({h3[1]}) | {h6[2]} ({h6[1]}) |" in audit_text)

    def dsi_ok(pairs, exp):
        dsi = {t:pairs[t] for t in pairs if t.startswith("DSITiming")}
        ovr = [t for t in dsi if t.endswith("Override")]
        badv = [(t,dsi.get(t),e) for t,e in exp.items() if t not in dsi or (dsi[t][1],dsi[t][2])!=e]
        return len(dsi)==26 and len(exp)==13 and len(ovr)==13 and all(dsi[t][2]=="True" for t in ovr) and not badv, (len(dsi),len(ovr),badv)
    ok3, det3 = dsi_ok(p3, DSI3); check("hdr3 DSITiming 26 (13ovr=True+13val) exact", ok3, det3)
    ok6, det6 = dsi_ok(p6, DSI6); check("hdr6 DSITiming 26 (13ovr=True+13val) exact", ok6, det6)
    for frag in ("DSITimingCLKZeroValue=0x27` @248045", "DSITimingCLKPostValue=0x10` @249001",
                 "DSITimingHSRequestValue=`0x07 `", "DSITimingTASureValue=`0x00 `"):
        check(f"audit DSITiming frag {frag[:24]}", frag in audit_text)

    # compare verdicts live
    core_diff = [t for t,h3,h6 in CORE if p3[t][2]!=p6[t][2]]
    dsi3v = {t:p3[t][2] for t in p3 if t.startswith("DSITiming")}
    dsi6v = {t:p6[t][2] for t in p6 if t.startswith("DSITiming")}
    dsi_diff = sorted(t for t in dsi3v if dsi3v[t]!=dsi6v.get(t))
    timing_diff = core_diff + dsi_diff
    check("core differ == [VFrontPorch 248vs16, VBackPorch 16vs2, BitClock] only (15 same/3 differ)",
          core_diff==["VerticalFrontPorch","VerticalBackPorch","DSIBitClockFrequency"]
          and p3["VerticalFrontPorch"][2]=="248" and p6["VerticalFrontPorch"][2]=="16"
          and p3["VerticalBackPorch"][2]=="16" and p6["VerticalBackPorch"][2]=="2"
          and p3["DSIBitClockFrequency"][2]=="1176500000" and p6["DSIBitClockFrequency"][2]=="1200000000", core_diff)
    check("DSITiming differ == [CLKPostValue 0Fvs10] only (25 same/1 differ)",
          dsi_diff==["DSITimingCLKPostValue"] and dsi3v["DSITimingCLKPostValue"]=="0x0F" and dsi6v["DSITimingCLKPostValue"]=="0x10", dsi_diff)
    check("timing total 44 = 40 same / 4 differ", len(CORE)+26==44 and 44-len(timing_diff)==40 and len(timing_diff)==4, timing_diff)
    # whole-block census: 65 pairs each, exactly 5 differing tags incl PanelName
    all_diff = sorted(t for t in p3 if t in p6 and p3[t][2]!=p6[t][2])
    check("whole-block 65 pairs/side, exactly 5 differ (PanelName+BitClock+CLKPost+VFront+VBack), no one-sided tags",
          len(p3)==65 and len(p6)==65 and set(p3)==set(p6)
          and all_diff==["DSIBitClockFrequency","DSITimingCLKPostValue","PanelName","VerticalBackPorch","VerticalFrontPorch"]
          and p3["PanelName"][2]=="AMB667UM06" and p6["PanelName"]==(244892,244903,"AMS670TA01"),
          (len(p3),len(p6),all_diff,p6.get("PanelName")))

    check("hdr6 1080 hits exact", [lo6+o for o in offs(seg6,b"1080")]==[244978,245077], [lo6+o for o in offs(seg6,b"1080")])
    check("hdr6 2400 hits exact", [lo6+o for o in offs(seg6,b"2400")]==[244983,245532,247052,247097], [lo6+o for o in offs(seg6,b"2400")])
    live32 = d[244978-32:244978+32].decode()
    check("ctx +-32 @244978 exact+quoted, owner PanelDescription span",
          live32==CTX32_244978 and CTX32_244978 in audit_text
          and p6["PanelDescription"][1] <= 244978 < p6["PanelDescription"][1]+len(p6["PanelDescription"][2])
          and p6["PanelDescription"][2]=="LSI Single DSI Command Mode Panel (1080x2400 24bpp)", repr(live32))
    owners6 = {245077:"HorizontalActive",245532:"VerticalActive",247052:"DSITEvSyncStartPos",247097:"DSITEvSyncInitVal"}
    check("hdr6 hit owners contain hits (value spans)",
          all(p6[o][1]<=off<p6[o][1]+len(p6[o][2]) for off,o in owners6.items()), owners6)

    for tok in ["HDR6TIMING-COMPARED", f"DISPLAYDXE_EFI_SHA={PE_SHA}", "DISPLAYDXE_EFI_SIZE=323584",
                "HDR6TIMING_BLOCK_START=244854", "HDR6TIMING_BLOCK_END=249037", "HDR6TIMING_BLOCK_LEN=4183",
                "HDR6TIMING_CORE_TAGS=18", "HDR6TIMING_DSITIMING_PAIRS=26", "HDR6TIMING_TIMING_TAGS=44",
                "HDR6TIMING_SAME=40", "HDR6TIMING_DIFFER=4",
                "HDR6TIMING_PANELNAME_TAG=244892", "HDR6TIMING_PANELNAME_AT=244903",
                "HDR6TIMING_PANELNAME_VAL=AMS670TA01", "HDR6TIMING_HACT_VAL=245077", "HDR6TIMING_VACT_VAL=245532",
                "HDR6TIMING_1080_AT=244978,245077", "HDR6TIMING_2400_AT=244983,245532,247052,247097",
                "HDR6TIMING_DIFF_BITCLOCK=1176500000vs1200000000", "HDR6TIMING_DIFF_CLKPOST=0Fvs10",
                "HDR6TIMING_DIFF_VFRONTPORCH=248vs16", "HDR6TIMING_DIFF_VBACKPORCH=16vs2"]:
        check(f"audit token {tok}", tok in audit_text)

    if SCRATCH.exists(): shutil.rmtree(SCRATCH)
    check("scratch absent after run", not SCRATCH.exists(), str(SCRATCH))
    failed = [n for n,ok,_ in CHECKS if not ok]
    print(f"RESULT {'PASS' if not failed else 'FAIL'} checks={len(CHECKS)} failed={len(failed)} {failed}")
    return 1 if failed else 0

if __name__ == "__main__":
    try:
        sys.exit(main())
    finally:
        if SCRATCH.exists(): shutil.rmtree(SCRATCH, ignore_errors=True)
