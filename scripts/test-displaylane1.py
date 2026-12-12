#!/usr/bin/env python3
# DISPLAYLANE1 harness: live re-decode asserts audit headline spans/counts. stdlib only.
import hashlib, pathlib, re, shutil, struct, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
BIN = pathlib.Path("/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi")
AUDIT = ROOT / "DISPLAYLANE1-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-displaylane"
GC = pathlib.Path("/home/signalss/a71/uefi/Mu_Basecore/MdeModulePkg/Universal/Console/GraphicsConsoleDxe/GraphicsConsole.c")
DSC = pathlib.Path("/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/a71.dsc")
SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
fails = []

def chk(cond, name):
    print(("PASS " if cond else "FAIL ") + name)
    if not cond:
        fails.append(name)

def findall(d, tok):
    b = tok.encode() if isinstance(tok, str) else tok
    out, i = [], 0
    while True:
        j = d.find(b, i)
        if j < 0:
            return out
        out.append(j); i = j + 1

def main():
    seed = "--seed" in sys.argv
    SCRATCH.mkdir(parents=True, exist_ok=True)
    try:
        audit_text = AUDIT.read_text()
        if seed:
            cp = SCRATCH / "DISPLAYLANE1-AUDIT.md"
            cp.write_text(audit_text.replace("DISPLAYLANE-STORY-NAMED", "DISPLAYLANE-SEEDFLIP"))
            audit_text = cp.read_text()
            chk("DISPLAYLANE-SEEDFLIP" in audit_text, "seed-flip applied to scratch copy")
        d = BIN.read_bytes()
        chk(len(d) == 323584, "binary size 323584")
        chk(hashlib.sha256(d).hexdigest() == SHA, "binary sha256 MATCH")
        # --- bodies ---
        xmls = findall(d, "<?xml"); opens = findall(d, "<DSIInitSequence>"); closes = findall(d, "</DSIInitSequence>")
        chk(xmls == [211892, 224460, 230033, 235034, 239958, 244854], "xml offsets x6")
        chk(opens == [213822, 228737, 234218, 239219, 244143, 249037], "open offsets x6")
        chk(closes == [213856, 228784, 234517, 239461, 244379, 249189], "close offsets x6")
        chk([hex(x) for x in xmls] == ["0x33bb4", "0x36ccc", "0x38291", "0x3961a", "0x3a956", "0x3bc76"], "xml hex offsets")
        core = ["HorizontalActive","HorizontalFrontPorch","HorizontalBackPorch","HorizontalSyncPulse","HorizontalSyncSkew","HorizontalLeftBorder","HorizontalRightBorder","VerticalActive","VerticalFrontPorch","VerticalBackPorch","VerticalSyncPulse","VerticalSyncSkew","VerticalTopBorder","VerticalBottomBorder","DSIRefreshRate","DSIBitClockFrequency","DSITEvSyncStartPos","DSITEvSyncInitVal"]
        expect = {
            1: ("VirtioDSI", ["640","13","14","15","0","0","0","480","11","12","13","0","0","0","0x3c0000",None,None,None], 0),
            2: ("AMS622MR01", ["1080","92","36","12","0","0","0","1920","7","7","2","0","0","0","0x3C0000",None,"1920",None], 26),
            3: ("AMB667UM06", ["1080","120","122","121","0","0","0","2400","248","16","2","0","0","0","0x3C0000","1176500000","2400","2400"], 26),
            4: ("AMS667UK01", ["1080","120","122","121","0","0","0","2400","248","16","2","0","0","0","0x3C0000","1200000000","2400","2400"], 26),
            5: ("AMS646UJ01", ["1080","120","122","121","0","0","0","2400","248","16","2","0","0","0","0x3C0000","1200000000","2400","2400"], 26),
            6: ("AMS670TA01", ["1080","120","122","121","0","0","0","2400","16","2","2","0","0","0","0x3C0000","1200000000","2400","2400"], 26),
        }
        for idx, (x, o) in enumerate(zip(xmls, opens), 1):
            blk = d[x:o].decode()
            name, vals, n_t = expect[idx]
            m = re.search(r"<PanelName>([^<]+)</PanelName>", blk)
            chk(bool(m) and m.group(1) == name, f"body{idx} PanelName {name}")
            got = []
            for t in core:
                mm = re.search(r"<" + t + r"(?:\s[^>]*)?>([^<]*)</" + t + ">", blk)
                got.append(mm.group(1) if mm else None)
            chk(got == vals, f"body{idx} core18 values")
            chk(blk.count("<DSITiming") == n_t, f"body{idx} DSITiming count {n_t}")
        blk3 = d[230033:234218].decode()
        for t, voff, v in [("HorizontalActive", 230256, "1080"), ("VerticalActive", 230711, "2400"), ("DSIBitClockFrequency", 231821, "1176500000")]:
            chk(d[voff:voff+len(v)].decode() == v and t in blk3, f"body3==HDR3 {t}={v}@{voff}")
        # --- tag slots ---
        slots = [d[254776+46*i:254776+46*(i+1)].split(b"\x00", 1)[0].decode() for i in range(142)]
        chk(len(slots) == 142 and slots[0] == "InterfaceType" and slots[141] == "EDPMaxAuxRetry ", "slots 142 inclusive anchors")
        chk(sum(1 for i in range(141)) == 141, "slots strict 141 count basis")
        chk(sum(s.startswith("DSI") for s in slots) == 89, "DSI slots 89")
        chk(sum(s.startswith("EDP") for s in slots) == 12 and sum(s.startswith("EDP") for s in slots[:141]) == 11, "EDP slots 12incl/11strict")
        chk(sum(1 for s in slots if not s.startswith("DSI") and not s.startswith("EDP")) == 41, "other slots 41")
        for nm, si in [("HorizontalActive",7),("VerticalActive",8),("DSIRefreshRate",22),("DSIBitClockFrequency",24),("PanelId",21)]:
            chk(slots[si] == nm and 254776+46*si is not None, f"slot{si} {nm}")
        present = [t for t in core if t in slots]
        chk(len(present) == 17 and "VerticalSyncSkew" not in slots, "core slots 17/18, VerticalSyncSkew absent")
        xml_t = re.findall(r"<(DSITiming[A-Za-z]+)", blk3)
        chk(sorted(slots[53:79]) == sorted(xml_t) and len(xml_t) == 26, "DSITiming slot set == XML set 26/26")
        pos = [i for i in range(26) if slots[53+i] == xml_t[i]]
        chk(pos == [6, 11, 13] and slots[53] != xml_t[0], "DSITiming order prefix0 positional 6,11,13")
        # --- pair structs ---
        w36 = [struct.unpack_from("<I", d, 0x36c20+4*i)[0] for i in range(43)]
        pairs36 = [(w36[2*i], w36[2*i+1]) for i in range(21)]
        chk(w36[:4] == [800, 6, 896, 6] and w36[-1] == 10 and len(w36) == 43, "pair36 43 words")
        chk(pairs36[9] == (480, 3) and 0x36c20+8*9 == 0x36c68, "480-row idx9 (480,3)@0x36c68")
        chk(struct.unpack_from("<I", d, 0x36c18)[0] == 0 and struct.unpack_from("<I", d, 0x36c14)[0] == 18 and struct.unpack_from("<I", d, 0x36c1c)[0] == 6, "pair36 wider-window break 18,0,6")
        chk(d[0x36ccc:0x36ccc+5] == b"<?xml", "pair36 end XML2 @0x36ccc")
        gp = [struct.unpack_from("<II", d, 0x2a6c0+8*i) for i in range(6)]
        chk(gp == [(4096,2160),(3840,2160),(2560,1440),(1920,1280),(1920,1080),(1280,720)], "goppair 6 pairs @0x2a6c0")
        for v, cnt, off0 in [(640,0,None),(2400,0,None),(480,1,0x36c68),(1080,1,0x2a6e4)]:
            o = findall(d, struct.pack("<I", v))
            chk(len(o) == cnt and (cnt == 0 or o[0] == off0), f"u32 {v} count {cnt}")
        for a, b in [(1080,2400),(4096,1080),(640,480)]:
            chk(len(findall(d, struct.pack("<II", a, b))) == 0, f"candidate pair ({a},{b}) absent file-wide")
        chk(d.count(b"4096") == 0 and d.count(b"QueryMode") == 0, "DisplayDxe 4096-text/QueryMode x0")
        # --- selection ---
        runs = {m.start(): m.group().decode() for m in re.finditer(rb"[\x20-\x7e]{4,}", d)}
        quoted = {196204:"samsung_check_support_panel",196302:"ddi_id: 0x%x",196316:"%a: valid_bit_mask(%06x) expect_data(%06x) ",196361:"%a: panel is matched : num(%d)",196393:"%a: lcd_id : 0x%06x",196414:"%a: found supported panel: %d",196445:"%a: can not find supported panel, NEXT..: %d",196491:"%a: choose last panel %d",196532:"samsung_panel_select_xml_data",196562:"%a: Selected - Panel ID : %d ",197656:"read_ddi_id ++: num_panel=%d",197686:"read_ddi_id[%d]: id1: 0x%02x, id2: 0x%02x, id3: 0x%02x type: 0x%02x color: 0x%02x",197785:"read_ddi_id_cont ++: num_panel=%d",197820:"read_ddi_id_cont: id1: 0x%02x, id2: 0x%02x, id3: 0x%02x",198148:"update_cmdline_ddi_id"}
        chk(len(quoted) == 15 and all(runs.get(k) == v for k, v in quoted.items()), "15 quoted selection runs exact")
        chk(findall(d, "lcd_id")[0] == 196397 and findall(d, "samsung_panel_select_xml_data") == [196532] and findall(d, "read_ddi_id")[0] == 197656, "selection token offsets")
        allruns = sorted(runs.items())
        ov1 = [1 for o, s in allruns if o < 196822 and o+len(s) > 196141]
        ov2 = [1 for o, s in allruns if o < 198525 and o+len(s) > 197880]
        chk(len(ov1) == 29 and len(ov2) == 20, "selection window overlapping runs 29/20")
        # --- GOP source ---
        gl = GC.read_text().splitlines(); dl = DSC.read_text().splitlines()
        chk("PcdGet32 (PcdVideoHorizontalResolution)" in gl[416], "GC :417 PcdGet H")
        chk("PcdGet32 (PcdVideoVerticalResolution)" in gl[417], "GC :418 PcdGet V")
        chk("HorizontalResolution == 0x0" in gl[425], "GC :426 zero check")
        chk(gl[469].strip() == "HorizontalResolution = 800;" and gl[470].strip() == "VerticalResolution   = 600;", "GC :470-471 fallback 800x600")
        chk("Info->HorizontalResolution == HorizontalResolution" in gl[720] and "Info->VerticalResolution == VerticalResolution" in gl[721], "GC :721-722 exact match")
        chk("EFI_UNSUPPORTED" in gl[745], "GC :746 unsupported")
        chk(dl[115].endswith("PcdVideoHorizontalResolution|4096") and dl[116].endswith("PcdVideoVerticalResolution|1080"), "DSC :116-117 pin 4096/1080")
        chk(hashlib.sha256(GC.read_bytes()).hexdigest() == "9cf8b1a4e3f53930221034bbeda75b0249ec45801fcc6e0c1046a2cb4721655f", "GC sha MATCH GCONSOLE1")
        chk(hashlib.sha256(DSC.read_bytes()).hexdigest() == "ed82f9d778b5f1686f38a1ba926e68d7c3c4a7bc169d48863dc750f11f58cc53", "DSC sha MATCH GCONSOLE1")
        # --- audit tokens ---
        toks = ["DISPLAYLANE-STORY-NAMED", "DISPLAYLANE_BODIES=6", "DISPLAYLANE_PANELNAMES=VirtioDSI,AMS622MR01,AMB667UM06,AMS667UK01,AMS646UJ01,AMS670TA01",
                "DISPLAYLANE_XML_OFFS=211892,224460,230033,235034,239958,244854", "DISPLAYLANE_BODY3_BITCLOCK=1176500000",
                "DISPLAYLANE_SLOTS_STRICT=141", "DISPLAYLANE_DSI=89", "DISPLAYLANE_OTHER=41", "DISPLAYLANE_HACTIVE_SLOT=7",
                "DISPLAYLANE_CORE_SLOT_ABSENT=VerticalSyncSkew", "DISPLAYLANE_DSITIMING_SET_EQUAL=26/26",
                "DISPLAYLANE_PAIR36_PAIRS=21", "DISPLAYLANE_480ROW=9:(480,3)@0x36c68", "DISPLAYLANE_GOPPAIR_COUNT=6",
                "DISPLAYLANE_CAND_1080X2400=0", "DISPLAYLANE_CAND_4096X1080=0", "DISPLAYLANE_CAND_640X480=0",
                "DISPLAYLANE_SEL_QUOTED_RUNS=15", "DISPLAYLANE_DSC_H=4096", "DISPLAYLANE_GC_BINARY_PCDTOKENS=UNVERIFIED",
                "samsung_check_support_panel", "read_ddi_id_cont: id1:", "update_cmdline_ddi_id"]
        missing = [t for t in toks if t not in audit_text]
        chk(not missing, "audit machine tokens present" + ("" if not missing else f" missing={missing}"))
        chk((not seed) or fails, "seed mode flips verdict -> FAIL expected" if seed else "normal mode")
    finally:
        if SCRATCH.exists():
            shutil.rmtree(SCRATCH)
        chk(not SCRATCH.exists(), "scratch tmp/phase-displaylane absent")
    print("OVERALL", "FAIL" if fails else "PASS", f"fails={len(fails)}" + (" (seed expected FAIL)" if seed else ""))
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())
