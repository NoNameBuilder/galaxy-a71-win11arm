#!/usr/bin/env python3
"""HDR12TIMING1 harness: live re-extract asserts HDR12TIMING1-AUDIT.md actuals (stdlib only).
--seed flips HDR12TIMING-COMPARED in a scratch copy of the audit -> FAIL rc1 (expected).
Scratch tmp/phase-hdr12timing1/ self-cleaned every run.
"""
import argparse, hashlib, pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-hdr12timing1"
AUDIT = ROOT / "HDR12TIMING1-AUDIT.md"
BIN = pathlib.Path("/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi")
PE_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
CHECKS = []

def check(name, cond, detail=""):
    CHECKS.append((name, bool(cond), str(detail)))
    print(f"{'PASS' if cond else 'FAIL'} {name} {detail}".rstrip())

def parse_pairs(text, lo):
    return {m.group(1): (lo+m.start(), lo+m.start(3), m.group(3))
            for m in re.finditer(r"<([A-Za-z][A-Za-z0-9_]*)((?:\s+[^>]*)?)>([^<]*)</\1>", text)}

# tag order: hdr3 triple, hdr1 triple-or-None, hdr2 triple-or-None -- (tag@, val@, value)
CORE = [
    ("HorizontalActive", (230219,230256,"1080"), (212070,212088,"640"), (224644,224681,"1080")),
    ("HorizontalFrontPorch", (230280,230321,"120"), (212118,212140,"13"), (224705,224746,"92")),
    ("HorizontalBackPorch", (230348,230388,"122"), (212173,212194,"14"), (224772,224812,"36")),
    ("HorizontalSyncPulse", (230414,230454,"121"), (212226,212247,"15"), (224837,224877,"12")),
    ("HorizontalSyncSkew", (230480,230519,"0"), (212279,212299,"0"), (224902,224941,"0")),
    ("HorizontalLeftBorder", (230542,230583,"0"), (212329,212351,"0"), (224964,225005,"0")),
    ("HorizontalRightBorder", (230608,230650,"0"), (212383,212406,"0"), (225030,225072,"0")),
    ("VerticalActive", (230676,230711,"2400"), (212439,212455,"480"), (225098,225133,"1920")),
    ("VerticalFrontPorch", (230733,230767,"248"), (212483,212503,"11"), (225155,225189,"7")),
    ("VerticalBackPorch", (230792,230825,"16"), (212534,212553,"12"), (225212,225245,"7")),
    ("VerticalSyncPulse", (230848,230881,"2"), (212583,212602,"13"), (225267,225300,"2")),
    ("VerticalSyncSkew", (230903,230935,"0"), (212632,212650,"0"), (225322,225354,"0")),
    ("VerticalTopBorder", (230956,230989,"0"), (212678,212697,"0"), (225375,225408,"0")),
    ("VerticalBottomBorder", (231011,231047,"0"), (212726,212748,"0"), (225430,225466,"0")),
    ("DSIRefreshRate", (231741,231757,"0x3C0000"), (213711,213727,"0x3c0000"), (226160,226176,"0x3C0000")),
    ("DSIBitClockFrequency", (231783,231821,"1176500000"), None, None),
    ("DSITEvSyncStartPos", (232213,232233,"2400"), None, (228631,228651,"1920")),
    ("DSITEvSyncInitVal", (232259,232278,"2400"), None, None),
]
DSI2 = {"DSITimingCLKZeroValue":(227541,"0x19"),"DSITimingCLKPrepareValue":(227612,"0x8"),
 "DSITimingCLKTrailValue":(227683,"0x8"),"DSITimingHSExitValue":(227750,"0x23"),
 "DSITimingHSZeroValue":(227816,"0x1F"),"DSITimingHSPrepareValue":(227885,"0x7"),
 "DSITimingHSTrailValue":(227954,"0x9"),"DSITimingHSRequestValue":(228023,"0x5"),
 "DSITimingTASureValue":(228091,"0x0"),"DSITimingTAGoValue":(228154,"0x03"),
 "DSITimingTAGetValue":(228217,"0x04"),"DSITimingCLKPreValue":(228422,"0x30"),
 "DSITimingCLKPostValue":(228489,"0x0D")}
CTX = {211971: 'lName>VirtioDSI</PanelName>    <PanelDescription>DSI Model (640x',
       224532: 'anelName>AMS622MR01</PanelName><PanelDescription>LSI Single DSI '}

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true"); args = ap.parse_args()
    audit_text = AUDIT.read_text(errors="replace") if AUDIT.exists() else ""
    if args.seed:
        seed = SCRATCH / "seed" / "HDR12TIMING1-AUDIT.md"; seed.parent.mkdir(parents=True, exist_ok=True)
        seed.write_text(audit_text.replace("HDR12TIMING-COMPARED", "HDR12TIMING-SEEDFLIP"))
        audit_text = seed.read_text(errors="replace")
        print(f"SEED flipped HDR12TIMING-COMPARED in {seed}")

    d = BIN.read_bytes() if BIN.exists() else b""
    sha = hashlib.sha256(d).hexdigest()
    check("efi size 323584 sha MATCH", len(d)==323584 and sha==PE_SHA, f"len={len(d)} sha={sha[:12]}")

    xmls = [m.start() for m in re.finditer(rb"<\?xml", d)]
    check("xml x6 exact, nearest <=211971 is 211892, nearest <=224532 is 224460",
          xmls==[211892,224460,230033,235034,239958,244854]
          and max(x for x in xmls if x<=211971)==211892 and max(x for x in xmls if x<=224532)==224460, xmls)
    check("opens <DSIInitSequence> @213822/@228737/@234218",
          d[213822:213822+17]==b"<DSIInitSequence>" and d[228737:228737+17]==b"<DSIInitSequence>"
          and d[234218:234218+17]==b"<DSIInitSequence>")

    lo1,hi1,lo2,hi2,lo3,hi3 = 211892,213822,224460,228737,230033,234218
    seg1,seg2,seg3 = d[lo1:hi1], d[lo2:hi2], d[lo3:hi3]
    check("hdr1 block [211892,213822) len1930 xml/open",
          (len(seg1), seg1[:5], d[hi1:hi1+17])==(1930, b"<?xml", b"<DSIInitSequence>"), (len(seg1), seg1[:5]))
    check("hdr2 block [224460,228737) len4277 xml/open",
          (len(seg2), seg2[:5], d[hi2:hi2+17])==(4277, b"<?xml", b"<DSIInitSequence>"), (len(seg2), seg2[:5]))
    check("hdr3 block [230033,234218) len4185 (reference)", len(seg3)==4185 and seg3[:5]==b"<?xml")
    p1 = parse_pairs(seg1.decode(errors="replace"), lo1)
    p2 = parse_pairs(seg2.decode(errors="replace"), lo2)
    p3 = parse_pairs(seg3.decode(errors="replace"), lo3)
    check("whole-block pair counts hdr1/hdr2/hdr3 = 35/67/65",
          (len(p1),len(p2),len(p3))==(35,67,65), (len(p1),len(p2),len(p3)))

    check("PanelDescription open hits 211971/224532 + values verbatim",
          p1["PanelDescription"]==(211970,211988,"DSI Model (640x480 24bpp)")
          and p2["PanelDescription"]==(224531,224549,"LSI Single DSI Vidoe Mode Panel (1080x1920 24bpp)")
          and [lo1+m.start() for m in re.finditer(rb"PanelDescription", seg1)]==[211971,212015]
          and [lo2+m.start() for m in re.finditer(rb"PanelDescription", seg2)]==[224532,224600],
          (p1.get("PanelDescription"), p2.get("PanelDescription")))
    for hit,ctx in CTX.items():
        live = d[hit-32:hit+32].decode()
        check(f"ctx +-32 @{hit} exact+quoted", live==ctx and ctx in audit_text, repr(live))
    check("PanelName triples hdr1/hdr2/hdr3",
          p1.get("PanelName")==(211934,211945,"VirtioDSI")
          and p2.get("PanelName")==(224498,224509,"AMS622MR01")
          and p3.get("PanelName")==(230071,230082,"AMB667UM06"),
          (p1.get("PanelName"), p2.get("PanelName"), p3.get("PanelName")))

    def triple_ok(pairs, idx):
        bad = []
        for row in CORE:
            t = row[0]; exp = row[idx]
            if exp is None:
                if t in pairs: bad.append((t, pairs[t], exp))
            elif pairs.get(t) != exp:
                bad.append((t, pairs.get(t), exp))
        return bad
    bad3 = triple_ok(p3,1); bad1 = triple_ok(p1,2); bad2 = triple_ok(p2,3)
    check("core 18 hdr3 triples exact (reference)", not bad3, bad3)
    check("core hdr1 15 present triples exact + 3 ABSENT (BitClock/EvSyncStart/EvSyncInit)", not bad1, bad1)
    check("core hdr2 16 present triples exact + 2 ABSENT (BitClock/EvSyncInit)", not bad2, bad2)
    for t,h3,h1,h2 in CORE:
        c3 = f"{h3[2]} ({h3[1]})"; c1 = "ABSENT" if h1 is None else f"{h1[2]} ({h1[1]})"
        c2 = "ABSENT" if h2 is None else f"{h2[2]} ({h2[1]})"
        check(f"audit core row {t}", f"| {t} | {c3} | {c1} | {c2} |" in audit_text)

    # BitClock / DSITiming / CLKPost presence
    check("DSIBitClockFrequency substring x0 hdr1/hdr2, x2 hdr3",
          seg1.count(b"DSIBitClockFrequency")==0 and seg2.count(b"DSIBitClockFrequency")==0
          and seg3.count(b"DSIBitClockFrequency")==2)
    check("hdr1 DSITiming ABSENT x0 substring + 0 pairs (no CLKPost)",
          seg1.count(b"DSITiming")==0 and not any(t.startswith("DSITiming") for t in p1)
          and "DSITimingCLKPostValue" not in p1)
    dsi2 = {t:p2[t] for t in p2 if t.startswith("DSITiming")}
    ovr2 = [t for t in dsi2 if t.endswith("Override")]
    badv2 = [(t,dsi2.get(t),e) for t,e in DSI2.items() if t not in dsi2 or (dsi2[t][1],dsi2[t][2])!=e]
    check("hdr2 DSITiming 26 (13ovr=True+13val) exact incl CLKPost 0x0D@228489",
          len(dsi2)==26 and len(ovr2)==13 and all(dsi2[t][2]=="True" for t in ovr2) and not badv2
          and p2["DSITimingCLKPostValue"]==(228450,228489,"0x0D"), (len(dsi2),len(ovr2),badv2))
    check("hdr3 CLKPost ref 0x0F@234182", p3["DSITimingCLKPostValue"]==(234143,234182,"0x0F"))
    for frag in ("DSITimingCLKPostValue=0x0D` @228489", "DSITimingCLKZeroValue=0x19` @227541",
                 "DSITimingTAGetValue=0x04` @228217"):
        check(f"audit DSITiming frag {frag[:24]}", frag in audit_text)

    # same/differ/absent counts on 44-tag universe, present-in-both basis
    core_tags = [t for t,_,_,_ in CORE]
    dsi_tags = sorted(t for t in p3 if t.startswith("DSITiming"))
    check("hdr3 DSITiming universe 26", len(dsi_tags)==26, len(dsi_tags))
    def counts(pairs):
        core = {"same":0,"differ":0,"absent":0}; dsi = {"same":0,"differ":0,"absent":0}
        for t in core_tags:
            if t not in pairs: core["absent"] += 1
            elif pairs[t][2]==p3[t][2]: core["same"] += 1
            else: core["differ"] += 1
        for t in dsi_tags:
            if t not in pairs: dsi["absent"] += 1
            elif pairs[t][2]==p3[t][2]: dsi["same"] += 1
            else: dsi["differ"] += 1
        tot = {k: core[k]+dsi[k] for k in core}
        return core, dsi, tot
    c1,d1,t1 = counts(p1); c2,d2,t2 = counts(p2)
    check("hdr1 counts same/differ/absent = 6/9/29 (core 6/9/3, DSITiming 0/0/26)",
          t1=={"same":6,"differ":9,"absent":29} and c1=={"same":6,"differ":9,"absent":3}
          and d1=={"same":0,"differ":0,"absent":26}, (c1,d1,t1))
    check("hdr2 counts same/differ/absent = 23/19/2 (core 9/7/2, DSITiming 14/12/0)",
          t2=={"same":23,"differ":19,"absent":2} and c2=={"same":9,"differ":7,"absent":2}
          and d2=={"same":14,"differ":12,"absent":0}, (c2,d2,t2))
    check("H/V verdicts: hdr1 640x480 both DIFFER, hdr2 1080 same / 1920 DIFFER vs hdr3 1080x2400",
          p1["HorizontalActive"][2]=="640" and p3["HorizontalActive"][2]=="1080"
          and p1["VerticalActive"][2]=="480" and p3["VerticalActive"][2]=="2400"
          and p2["HorizontalActive"][2]=="1080" and p2["VerticalActive"][2]=="1920"
          and "640x480vs1080x2400" in audit_text and "1080x1920vs1080x2400" in audit_text)
    check("hdr1/hdr2 Horizontal/Vertical substring x14 each",
          seg1.count(b"Horizontal")==14 and seg1.count(b"Vertical")==14
          and seg2.count(b"Horizontal")==14 and seg2.count(b"Vertical")==14)

    for tok in ["HDR12TIMING-COMPARED", f"DISPLAYDXE_EFI_SHA={PE_SHA}", "DISPLAYDXE_EFI_SIZE=323584",
                "HDR12TIMING_B1_BLOCK_START=211892", "HDR12TIMING_B1_BLOCK_END=213822", "HDR12TIMING_B1_BLOCK_LEN=1930",
                "HDR12TIMING_B2_BLOCK_START=224460", "HDR12TIMING_B2_BLOCK_END=228737", "HDR12TIMING_B2_BLOCK_LEN=4277",
                "HDR12TIMING_B1_PANELNAME_TAG=211934", "HDR12TIMING_B1_PANELNAME_AT=211945", "HDR12TIMING_B1_PANELNAME_VAL=VirtioDSI",
                "HDR12TIMING_B2_PANELNAME_TAG=224498", "HDR12TIMING_B2_PANELNAME_AT=224509", "HDR12TIMING_B2_PANELNAME_VAL=AMS622MR01",
                "HDR12TIMING_B1_HACT_VAL=212088", "HDR12TIMING_B1_HACT=640", "HDR12TIMING_B1_VACT_VAL=212455", "HDR12TIMING_B1_VACT=480",
                "HDR12TIMING_B2_HACT_VAL=224681", "HDR12TIMING_B2_HACT=1080", "HDR12TIMING_B2_VACT_VAL=225133", "HDR12TIMING_B2_VACT=1920",
                "HDR12TIMING_B1_CORE_TAGS=15", "HDR12TIMING_B1_DSITIMING_TAGS=0", "HDR12TIMING_B1_TIMING_PRESENT=15",
                "HDR12TIMING_B2_CORE_TAGS=16", "HDR12TIMING_B2_DSITIMING_TAGS=26", "HDR12TIMING_B2_TIMING_PRESENT=42",
                "HDR12TIMING_B1_SAME=6", "HDR12TIMING_B1_DIFFER=9", "HDR12TIMING_B1_ABSENT=29",
                "HDR12TIMING_B2_SAME=23", "HDR12TIMING_B2_DIFFER=19", "HDR12TIMING_B2_ABSENT=2",
                "HDR12TIMING_B1_BITCLOCK=ABSENT", "HDR12TIMING_B2_BITCLOCK=ABSENT",
                "HDR12TIMING_B1_CLKPOST=ABSENT", "HDR12TIMING_B2_CLKPOST=0x0D",
                "HDR12TIMING_B1_HV=640x480vs1080x2400", "HDR12TIMING_B2_HV=1080x1920vs1080x2400"]:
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
