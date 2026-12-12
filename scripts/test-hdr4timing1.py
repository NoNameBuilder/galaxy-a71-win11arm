#!/usr/bin/env python3
"""HDR4TIMING1 harness: live re-extract asserts HDR4TIMING1-AUDIT.md actuals (stdlib only).
--seed flips HDR4TIMING-COMPARED in a scratch copy of the audit -> FAIL rc1 (expected).
Scratch tmp/phase-hdr4timing1/ self-cleaned every run.
"""
import argparse, hashlib, pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-hdr4timing1"
AUDIT = ROOT / "HDR4TIMING1-AUDIT.md"
BIN = pathlib.Path("/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi")
PE_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
CHECKS = []

def check(name, cond, detail=""):
    CHECKS.append((name, bool(cond), str(detail)))
    print(f"{'PASS' if cond else 'FAIL'} {name} {detail}".rstrip())

def offs(d, tok):
    return [m.start() for m in re.finditer(re.escape(tok), d)]

# tag, hdr3 (tag@, val@, value), hdr4 (tag@, val@, value) -- from HDR3TIMING1 §1 + live hdr4
CORE = [
    ("HorizontalActive", (230219,230256,"1080"), (235220,235257,"1080")),
    ("HorizontalFrontPorch", (230280,230321,"120"), (235281,235322,"120")),
    ("HorizontalBackPorch", (230348,230388,"122"), (235349,235389,"122")),
    ("HorizontalSyncPulse", (230414,230454,"121"), (235415,235455,"121")),
    ("HorizontalSyncSkew", (230480,230519,"0"), (235481,235520,"0")),
    ("HorizontalLeftBorder", (230542,230583,"0"), (235543,235584,"0")),
    ("HorizontalRightBorder", (230608,230650,"0"), (235609,235651,"0")),
    ("VerticalActive", (230676,230711,"2400"), (235677,235712,"2400")),
    ("VerticalFrontPorch", (230733,230767,"248"), (235734,235768,"248")),
    ("VerticalBackPorch", (230792,230825,"16"), (235793,235826,"16")),
    ("VerticalSyncPulse", (230848,230881,"2"), (235849,235882,"2")),
    ("VerticalSyncSkew", (230903,230935,"0"), (235904,235936,"0")),
    ("VerticalTopBorder", (230956,230989,"0"), (235957,235990,"0")),
    ("VerticalBottomBorder", (231011,231047,"0"), (236012,236048,"0")),
    ("DSIRefreshRate", (231741,231757,"0x3C0000"), (236742,236758,"0x3C0000")),
    ("DSIBitClockFrequency", (231783,231821,"1176500000"), (236784,236822,"1200000000")),
    ("DSITEvSyncStartPos", (232213,232233,"2400"), (237214,237234,"2400")),
    ("DSITEvSyncInitVal", (232259,232278,"2400"), (237260,237279,"2400")),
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
CTX32_235158 = " Single DSI Command Mode Panel (1080x2400 24bpp)</PanelDescripti"

def parse_pairs(text, lo):
    return {m.group(1): (lo+m.start(), lo+m.start(3), m.group(3))
            for m in re.finditer(r"<([A-Za-z][A-Za-z0-9_]*)((?:\s+[^>]*)?)>([^<]*)</\1>", text)}

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true"); args = ap.parse_args()
    audit_text = AUDIT.read_text(errors="replace") if AUDIT.exists() else ""
    if args.seed:
        seed = SCRATCH / "seed" / "HDR4TIMING1-AUDIT.md"; seed.parent.mkdir(parents=True, exist_ok=True)
        seed.write_text(audit_text.replace("HDR4TIMING-COMPARED", "HDR4TIMING-SEEDFLIP"))
        audit_text = seed.read_text(errors="replace")
        print(f"SEED flipped HDR4TIMING-COMPARED in {seed}")

    d = BIN.read_bytes() if BIN.exists() else b""
    sha = hashlib.sha256(d).hexdigest()
    check("efi size 323584 sha MATCH", len(d)==323584 and sha==PE_SHA, f"len={len(d)} sha={sha[:12]}")

    xmls = [m.start() for m in re.finditer(rb"<\?xml", d)]
    check("xml x6 exact, nearest <=235158 is 235034",
          xmls==[211892,224460,230033,235034,239958,244854] and max(x for x in xmls if x<=235158)==235034, xmls)
    check("open#4 <DSIInitSequence> @239219", d[239219:239219+17]==b"<DSIInitSequence>", d[239219:239219+17])

    lo4, hi4 = 235034, 239219
    lo3, hi3 = 230033, 234218
    seg4, seg3 = d[lo4:hi4], d[lo3:hi3]
    check("hdr4 block [235034,239219) len4185 xml/open",
          (len(seg4), seg4[:5], d[hi4:hi4+17])==(4185, b"<?xml", b"<DSIInitSequence>"), (len(seg4), seg4[:5]))
    check("hdr3 block [230033,234218) len4185 (reference)",
          len(seg3)==4185 and seg3[:5]==b"<?xml")
    p4, p3 = parse_pairs(seg4.decode(errors="replace"), lo4), parse_pairs(seg3.decode(errors="replace"), lo3)

    bad3 = [(t,p3.get(t),e) for t,e,_ in [(t,h3,h4) for t,h3,h4 in CORE] if p3.get(t)!=e]
    bad4 = [(t,p4.get(t),e) for t,_,e in CORE if p4.get(t)!=e]
    check("core 18 hdr3 triples exact", len(CORE)==18 and not bad3, bad3)
    check("core 18 hdr4 triples exact (HAct1080@235257 VAct2400@235712)", not bad4, bad4)
    for t,h3,h4 in CORE:
        check(f"audit compare row {t}", f"| {t} | {h3[2]} ({h3[1]}) | {h4[2]} ({h4[1]}) |" in audit_text)

    def dsi_ok(pairs, exp):
        dsi = {t:pairs[t] for t in pairs if t.startswith("DSITiming")}
        ovr = [t for t in dsi if t.endswith("Override")]
        badv = [(t,dsi.get(t),e) for t,e in exp.items() if t not in dsi or (dsi[t][1],dsi[t][2])!=e]
        return len(dsi)==26 and len(exp)==13 and len(ovr)==13 and all(dsi[t][2]=="True" for t in ovr) and not badv, (len(dsi),len(ovr),badv)
    ok3, det3 = dsi_ok(p3, DSI3); check("hdr3 DSITiming 26 (13ovr=True+13val) exact", ok3, det3)
    ok4, det4 = dsi_ok(p4, DSI4); check("hdr4 DSITiming 26 (13ovr=True+13val) exact", ok4, det4)
    for frag in ("DSITimingCLKZeroValue=0x27` @238227", "DSITimingCLKPostValue=0x10` @239183",
                 "DSITimingHSRequestValue=`0x07 `", "DSITimingTASureValue=`0x00 `"):
        check(f"audit DSITiming frag {frag[:24]}", frag in audit_text)

    # compare verdicts live
    core_diff = [t for t,h3,h4 in CORE if p3[t][2]!=p4[t][2]]
    dsi3v = {t:p3[t][2] for t in p3 if t.startswith("DSITiming")}
    dsi4v = {t:p4[t][2] for t in p4 if t.startswith("DSITiming")}
    dsi_diff = sorted(t for t in dsi3v if dsi3v[t]!=dsi4v.get(t))
    timing_diff = core_diff + dsi_diff
    check("core differ == [DSIBitClockFrequency] only (17 same/1 differ)",
          core_diff==["DSIBitClockFrequency"] and p3["DSIBitClockFrequency"][2]=="1176500000" and p4["DSIBitClockFrequency"][2]=="1200000000", core_diff)
    check("DSITiming differ == [CLKPostValue 0Fvs10] only (25 same/1 differ)",
          dsi_diff==["DSITimingCLKPostValue"] and dsi3v["DSITimingCLKPostValue"]=="0x0F" and dsi4v["DSITimingCLKPostValue"]=="0x10", dsi_diff)
    check("timing total 44 = 42 same / 2 differ", len(CORE)+26==44 and 44-len(timing_diff)==42 and len(timing_diff)==2, timing_diff)
    # whole-block census: 65 pairs each, exactly 3 differing tags incl PanelName
    all_diff = sorted(t for t in p3 if t in p4 and p3[t][2]!=p4[t][2])
    check("whole-block 65 pairs/side, exactly 3 differ (PanelName+BitClock+CLKPost), no one-sided tags",
          len(p3)==65 and len(p4)==65 and set(p3)==set(p4)
          and all_diff==["DSIBitClockFrequency","DSITimingCLKPostValue","PanelName"]
          and p3["PanelName"][2]=="AMB667UM06" and p4["PanelName"]==(235072,235083,"AMS667UK01"),
          (len(p3),len(p4),all_diff,p4.get("PanelName")))

    check("hdr4 1080 hits exact", [lo4+o for o in offs(seg4,b"1080")]==[235158,235257], [lo4+o for o in offs(seg4,b"1080")])
    check("hdr4 2400 hits exact", [lo4+o for o in offs(seg4,b"2400")]==[235163,235712,237234,237279], [lo4+o for o in offs(seg4,b"2400")])
    live32 = d[235158-32:235158+32].decode()
    check("ctx +-32 @235158 exact+quoted, owner PanelDescription span",
          live32==CTX32_235158 and CTX32_235158 in audit_text
          and p4["PanelDescription"][1] <= 235158 < p4["PanelDescription"][1]+len(p4["PanelDescription"][2])
          and p4["PanelDescription"][2]=="LSI Single DSI Command Mode Panel (1080x2400 24bpp)", repr(live32))
    owners4 = {235257:"HorizontalActive",235712:"VerticalActive",237234:"DSITEvSyncStartPos",237279:"DSITEvSyncInitVal"}
    check("hdr4 hit owners contain hits (value spans)",
          all(p4[o][1]<=off<p4[o][1]+len(p4[o][2]) for off,o in owners4.items()), owners4)

    for tok in ["HDR4TIMING-COMPARED", f"DISPLAYDXE_EFI_SHA={PE_SHA}", "DISPLAYDXE_EFI_SIZE=323584",
                "HDR4TIMING_BLOCK_START=235034", "HDR4TIMING_BLOCK_END=239219", "HDR4TIMING_BLOCK_LEN=4185",
                "HDR4TIMING_CORE_TAGS=18", "HDR4TIMING_DSITIMING_PAIRS=26", "HDR4TIMING_TIMING_TAGS=44",
                "HDR4TIMING_SAME=42", "HDR4TIMING_DIFFER=2",
                "HDR4TIMING_PANELNAME_TAG=235072", "HDR4TIMING_PANELNAME_AT=235083",
                "HDR4TIMING_PANELNAME_VAL=AMS667UK01", "HDR4TIMING_HACT_VAL=235257", "HDR4TIMING_VACT_VAL=235712",
                "HDR4TIMING_1080_AT=235158,235257", "HDR4TIMING_2400_AT=235163,235712,237234,237279",
                "HDR4TIMING_DIFF_BITCLOCK=1176500000vs1200000000", "HDR4TIMING_DIFF_CLKPOST=0Fvs10"]:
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
