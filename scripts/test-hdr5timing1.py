#!/usr/bin/env python3
"""HDR5TIMING1 harness: live re-extract asserts HDR5TIMING1-AUDIT.md actuals (stdlib only).
--seed flips HDR5TIMING-COMPARED in a scratch copy of the audit -> FAIL rc1 (expected).
Scratch tmp/phase-hdr5timing1/ self-cleaned every run.
"""
import argparse, hashlib, pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-hdr5timing1"
AUDIT = ROOT / "HDR5TIMING1-AUDIT.md"
BIN = pathlib.Path("/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi")
PE_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
CHECKS = []

def check(name, cond, detail=""):
    CHECKS.append((name, bool(cond), str(detail)))
    print(f"{'PASS' if cond else 'FAIL'} {name} {detail}".rstrip())

def offs(d, tok):
    return [m.start() for m in re.finditer(re.escape(tok), d)]

# tag, hdr3 (tag@, val@, value), hdr4 (tag@, val@, value), hdr5 (tag@, val@, value)
CORE = [
    ("HorizontalActive", (230219,230256,"1080"), (235220,235257,"1080"), (240144,240181,"1080")),
    ("HorizontalFrontPorch", (230280,230321,"120"), (235281,235322,"120"), (240205,240246,"120")),
    ("HorizontalBackPorch", (230348,230388,"122"), (235349,235389,"122"), (240273,240313,"122")),
    ("HorizontalSyncPulse", (230414,230454,"121"), (235415,235455,"121"), (240339,240379,"121")),
    ("HorizontalSyncSkew", (230480,230519,"0"), (235481,235520,"0"), (240405,240444,"0")),
    ("HorizontalLeftBorder", (230542,230583,"0"), (235543,235584,"0"), (240467,240508,"0")),
    ("HorizontalRightBorder", (230608,230650,"0"), (235609,235651,"0"), (240533,240575,"0")),
    ("VerticalActive", (230676,230711,"2400"), (235677,235712,"2400"), (240601,240636,"2400")),
    ("VerticalFrontPorch", (230733,230767,"248"), (235734,235768,"248"), (240658,240692,"248")),
    ("VerticalBackPorch", (230792,230825,"16"), (235793,235826,"16"), (240717,240750,"16")),
    ("VerticalSyncPulse", (230848,230881,"2"), (235849,235882,"2"), (240773,240806,"2")),
    ("VerticalSyncSkew", (230903,230935,"0"), (235904,235936,"0"), (240828,240860,"0")),
    ("VerticalTopBorder", (230956,230989,"0"), (235957,235990,"0"), (240881,240914,"0")),
    ("VerticalBottomBorder", (231011,231047,"0"), (236012,236048,"0"), (240936,240972,"0")),
    ("DSIRefreshRate", (231741,231757,"0x3C0000"), (236742,236758,"0x3C0000"), (241666,241682,"0x3C0000")),
    ("DSIBitClockFrequency", (231783,231821,"1176500000"), (236784,236822,"1200000000"), (241708,241746,"1200000000")),
    ("DSITEvSyncStartPos", (232213,232233,"2400"), (237214,237234,"2400"), (242138,242158,"2400")),
    ("DSITEvSyncInitVal", (232259,232278,"2400"), (237260,237279,"2400"), (242184,242203,"2400")),
]
DSI3 = {"DSITimingCLKZeroValue":(233226,"0x27"),"DSITimingCLKPrepareValue":(233297,"0x0A"),
 "DSITimingCLKTrailValue":(233369,"0x0A"),"DSITimingHSExitValue":(233437,"0x27"),
 "DSITimingHSZeroValue":(233503,"0x25"),"DSITimingHSPrepareValue":(233572,"0x0A"),
 "DSITimingHSTrailValue":(233642,"0x0B"),"DSITimingHSRequestValue":(233712,"0x07 "),
 "DSITimingTASureValue":(233782,"0x00 "),"DSITimingTAGoValue":(233847,"0x02"),
 "DSITimingTAGetValue":(233910,"0x04"),"DSITimingCLKPreValue":(234115,"0x3B"),
 "DSITimingCLKPostValue":(234182,"0x0F")}
DSI4 = {"DSITimingCLKZeroValue":(238227,"0x27"),"DSITimingCLKPrepareValue":(238298,"0x0A"),
 "DSITimingCLKTrailValue":(238370,"0x0A"),"DSITimingHSExitValue":(238438,"0x27"),
 "DSITimingHSZeroValue":(238504,"0x25"),"DSITimingHSPrepareValue":(238573,"0x0A"),
 "DSITimingHSTrailValue":(238643,"0x0B"),"DSITimingHSRequestValue":(238713,"0x07 "),
 "DSITimingTASureValue":(238783,"0x00 "),"DSITimingTAGoValue":(238848,"0x02"),
 "DSITimingTAGetValue":(238911,"0x04"),"DSITimingCLKPreValue":(239116,"0x3B"),
 "DSITimingCLKPostValue":(239183,"0x10")}
DSI5 = {"DSITimingCLKZeroValue":(243151,"0x27"),"DSITimingCLKPrepareValue":(243222,"0x0A"),
 "DSITimingCLKTrailValue":(243294,"0x0A"),"DSITimingHSExitValue":(243362,"0x27"),
 "DSITimingHSZeroValue":(243428,"0x25"),"DSITimingHSPrepareValue":(243497,"0x0A"),
 "DSITimingHSTrailValue":(243567,"0x0B"),"DSITimingHSRequestValue":(243637,"0x07 "),
 "DSITimingTASureValue":(243707,"0x00 "),"DSITimingTAGoValue":(243772,"0x02"),
 "DSITimingTAGetValue":(243835,"0x04"),"DSITimingCLKPreValue":(244040,"0x3B"),
 "DSITimingCLKPostValue":(244107,"0x10")}
CTX32_240082 = " Single DSI Command Mode Panel (1080x2400 24bpp)</PanelDescripti"

def parse_pairs(text, lo):
    return {m.group(1): (lo+m.start(), lo+m.start(3), m.group(3))
            for m in re.finditer(r"<([A-Za-z][A-Za-z0-9_]*)((?:\s+[^>]*)?)>([^<]*)</\1>", text)}

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true"); args = ap.parse_args()
    audit_text = AUDIT.read_text(errors="replace") if AUDIT.exists() else ""
    if args.seed:
        seed = SCRATCH / "seed" / "HDR5TIMING1-AUDIT.md"; seed.parent.mkdir(parents=True, exist_ok=True)
        seed.write_text(audit_text.replace("HDR5TIMING-COMPARED", "HDR5TIMING-SEEDFLIP"))
        audit_text = seed.read_text(errors="replace")
        print(f"SEED flipped HDR5TIMING-COMPARED in {seed}")

    d = BIN.read_bytes() if BIN.exists() else b""
    sha = hashlib.sha256(d).hexdigest()
    check("efi size 323584 sha MATCH", len(d)==323584 and sha==PE_SHA, f"len={len(d)} sha={sha[:12]}")

    xmls = [m.start() for m in re.finditer(rb"<\?xml", d)]
    check("xml x6 exact, nearest <=240082 is 239958",
          xmls==[211892,224460,230033,235034,239958,244854] and max(x for x in xmls if x<=240082)==239958, xmls)
    check("open#5 <DSIInitSequence> @244143", d[244143:244143+17]==b"<DSIInitSequence>", d[244143:244143+17])

    lo5, hi5 = 239958, 244143
    lo3, hi3 = 230033, 234218
    lo4, hi4 = 235034, 239219
    seg5, seg3, seg4 = d[lo5:hi5], d[lo3:hi3], d[lo4:hi4]
    check("hdr5 block [239958,244143) len4185 xml/open",
          (len(seg5), seg5[:5], d[hi5:hi5+17])==(4185, b"<?xml", b"<DSIInitSequence>"), (len(seg5), seg5[:5]))
    check("hdr3 block [230033,234218) len4185 (reference)",
          len(seg3)==4185 and seg3[:5]==b"<?xml")
    check("hdr4 block [235034,239219) len4185 (reference)",
          len(seg4)==4185 and seg4[:5]==b"<?xml")
    p5, p3, p4 = (parse_pairs(s.decode(errors="replace"), lo)
                  for s, lo in ((seg5, lo5), (seg3, lo3), (seg4, lo4)))

    bad3 = [(t,p3.get(t),e) for t,e,_,_ in CORE if p3.get(t)!=e]
    bad4 = [(t,p4.get(t),e) for t,_,e,_ in CORE if p4.get(t)!=e]
    bad5 = [(t,p5.get(t),e) for t,_,_,e in CORE if p5.get(t)!=e]
    check("core 18 hdr3 triples exact", len(CORE)==18 and not bad3, bad3)
    check("core 18 hdr4 triples exact (reference)", not bad4, bad4)
    check("core 18 hdr5 triples exact (HAct1080@240181 VAct2400@240636)", not bad5, bad5)
    for t,h3,h4,h5 in CORE:
        verdict = "same" if h3[2]==h5[2] else "DIFFER"
        check(f"audit compare row {t}", f"| {t} | {h3[2]} ({h3[1]}) | {h5[2]} ({h5[1]}) | {verdict} |" in audit_text)

    def dsi_ok(pairs, exp):
        dsi = {t:pairs[t] for t in pairs if t.startswith("DSITiming")}
        ovr = [t for t in dsi if t.endswith("Override")]
        badv = [(t,dsi.get(t),e) for t,e in exp.items() if t not in dsi or (dsi[t][1],dsi[t][2])!=e]
        return len(dsi)==26 and len(exp)==13 and len(ovr)==13 and all(dsi[t][2]=="True" for t in ovr) and not badv, (len(dsi),len(ovr),badv)
    ok3, det3 = dsi_ok(p3, DSI3); check("hdr3 DSITiming 26 (13ovr=True+13val) exact", ok3, det3)
    ok4, det4 = dsi_ok(p4, DSI4); check("hdr4 DSITiming 26 (13ovr=True+13val) exact", ok4, det4)
    ok5, det5 = dsi_ok(p5, DSI5); check("hdr5 DSITiming 26 (13ovr=True+13val) exact", ok5, det5)
    for frag in ("DSITimingCLKZeroValue=0x27` @243151", "DSITimingCLKPostValue=0x10` @244107",
                 "DSITimingHSRequestValue=`0x07 `", "DSITimingTASureValue=`0x00 `"):
        check(f"audit DSITiming frag {frag[:24]}", frag in audit_text)
    check("audit DSITimingCLKZero/CLKPost compare rows",
          "| DSITimingCLKZeroValue | 0x27 (233226) | 0x27 (243151) | same |" in audit_text
          and "| DSITimingCLKPostValue | 0x0F (234182) | 0x10 (244107) | DIFFER |" in audit_text)

    # compare verdicts live vs hdr3
    core_diff3 = [t for t,h3,h4,h5 in CORE if p3[t][2]!=p5[t][2]]
    dsi3v = {t:p3[t][2] for t in p3 if t.startswith("DSITiming")}
    dsi5v = {t:p5[t][2] for t in p5 if t.startswith("DSITiming")}
    dsi_diff3 = sorted(t for t in dsi3v if dsi3v[t]!=dsi5v.get(t))
    timing_diff3 = core_diff3 + dsi_diff3
    check("vs hdr3 core differ == [DSIBitClockFrequency] only (17 same/1 differ)",
          core_diff3==["DSIBitClockFrequency"] and p3["DSIBitClockFrequency"][2]=="1176500000" and p5["DSIBitClockFrequency"][2]=="1200000000", core_diff3)
    check("vs hdr3 DSITiming differ == [CLKPostValue 0Fvs10] only (25 same/1 differ)",
          dsi_diff3==["DSITimingCLKPostValue"] and dsi3v["DSITimingCLKPostValue"]=="0x0F" and dsi5v["DSITimingCLKPostValue"]=="0x10", dsi_diff3)
    check("vs hdr3 timing total 44 = 42 same / 2 differ", len(CORE)+26==44 and 44-len(timing_diff3)==42 and len(timing_diff3)==2, timing_diff3)
    # vs hdr4: 0 timing differs
    core_diff4 = [t for t,h3,h4,h5 in CORE if p4[t][2]!=p5[t][2]]
    dsi4v = {t:p4[t][2] for t in p4 if t.startswith("DSITiming")}
    dsi_diff4 = sorted(t for t in dsi4v if dsi4v[t]!=dsi5v.get(t))
    check("vs hdr4 timing 44 = 44 same / 0 differ", not core_diff4 and not dsi_diff4, (core_diff4, dsi_diff4))
    # whole-block census
    all_diff3 = sorted(t for t in p3 if t in p5 and p3[t][2]!=p5[t][2])
    check("whole-block vs hdr3 65 pairs/side, exactly 3 differ (PanelName+BitClock+CLKPost), no one-sided tags",
          len(p3)==65 and len(p5)==65 and set(p3)==set(p5)
          and all_diff3==["DSIBitClockFrequency","DSITimingCLKPostValue","PanelName"]
          and p3["PanelName"][2]=="AMB667UM06" and p5["PanelName"]==(239996,240007,"AMS646UJ01"),
          (len(p3),len(p5),all_diff3,p5.get("PanelName")))
    all_diff4 = sorted(t for t in p4 if t in p5 and p4[t][2]!=p5[t][2])
    check("whole-block vs hdr4 65 pairs/side, exactly 1 differ (PanelName only)",
          len(p4)==65 and set(p4)==set(p5) and all_diff4==["PanelName"]
          and p4["PanelName"]==(235072,235083,"AMS667UK01") and p5["PanelName"][2]=="AMS646UJ01",
          (len(p4),all_diff4))

    check("hdr5 1080 hits exact", [lo5+o for o in offs(seg5,b"1080")]==[240082,240181], [lo5+o for o in offs(seg5,b"1080")])
    check("hdr5 2400 hits exact", [lo5+o for o in offs(seg5,b"2400")]==[240087,240636,242158,242203], [lo5+o for o in offs(seg5,b"2400")])
    live32 = d[240082-32:240082+32].decode()
    check("ctx +-32 @240082 exact+quoted, owner PanelDescription span",
          live32==CTX32_240082 and CTX32_240082 in audit_text
          and p5["PanelDescription"][1] <= 240082 < p5["PanelDescription"][1]+len(p5["PanelDescription"][2])
          and p5["PanelDescription"][2]=="LSI Single DSI Command Mode Panel (1080x2400 24bpp)", repr(live32))
    owners5 = {240181:"HorizontalActive",240636:"VerticalActive",242158:"DSITEvSyncStartPos",242203:"DSITEvSyncInitVal"}
    check("hdr5 hit owners contain hits (value spans)",
          all(p5[o][1]<=off<p5[o][1]+len(p5[o][2]) for off,o in owners5.items()), owners5)

    for tok in ["HDR5TIMING-COMPARED", f"DISPLAYDXE_EFI_SHA={PE_SHA}", "DISPLAYDXE_EFI_SIZE=323584",
                "HDR5TIMING_BLOCK_START=239958", "HDR5TIMING_BLOCK_END=244143", "HDR5TIMING_BLOCK_LEN=4185",
                "HDR5TIMING_CORE_TAGS=18", "HDR5TIMING_DSITIMING_PAIRS=26", "HDR5TIMING_TIMING_TAGS=44",
                "HDR5TIMING_SAME=42", "HDR5TIMING_DIFFER=2", "HDR5TIMING_VS4_SAME=44", "HDR5TIMING_VS4_DIFFER=0",
                "HDR5TIMING_PANELNAME_TAG=239996", "HDR5TIMING_PANELNAME_AT=240007",
                "HDR5TIMING_PANELNAME_VAL=AMS646UJ01", "HDR5TIMING_HACT_VAL=240181", "HDR5TIMING_VACT_VAL=240636",
                "HDR5TIMING_1080_AT=240082,240181", "HDR5TIMING_2400_AT=240087,240636,242158,242203",
                "HDR5TIMING_DIFF_BITCLOCK=1176500000vs1200000000", "HDR5TIMING_DIFF_CLKPOST=0Fvs10"]:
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
