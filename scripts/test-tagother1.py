#!/usr/bin/env python3
"""TAGOTHER1 harness: live re-decode asserts TAGOTHER1-AUDIT.md actuals (stdlib only).
--seed flips TAGOTHER-SLOTS-NAMED in a scratch copy of the audit -> FAIL rc1 (expected).
Scratch tmp/phase-tagother1/ self-cleaned every run.
Slot method: off=254776+46*i; string=d[off:off+46].split(NUL,1)[0] ASCII.
Other filter: not startswith DSI and not startswith EDP. Heads: first 4 / first 6 chars.
Active-class: 'Active' in string. Panel-class: any of Panel/Direction/Color/Format in string.
"""
import argparse, collections, hashlib, pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-tagother1"
AUDIT = ROOT / "TAGOTHER1-AUDIT.md"
TAGDSI1 = ROOT / "TAGDSI1-AUDIT.md"
BIN = pathlib.Path("/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi")
PE_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
FIRST, END, STRIDE = 254776, 261262, 46
EXPECTED_SLOTS = """InterfaceType PanelOrientation InterfaceColorFormat HorizontalFrontPorch HorizontalBackPorch HorizontalSyncPulse HorizontalSyncSkew HorizontalActive VerticalActive VerticalFrontPorch VerticalBackPorch VerticalSyncPulse HorizontalLeftBorder HorizontalRightBorder VerticalTopBorder VerticalBottomBorder BorderColor UnderflowColor InvertDataPolarity InvertVsyncPolairty InvertHsyncPolarity PanelId DSIRefreshRate DSIDynamicRefreshRates DSIBitClockFrequency DSILanes DSICPhyMode DSIChannelId DSIVirtualId DSIColorFormat DSIPacketTransferHS DSIClockHSForceRequest DSIHostLaneMapping DSILP11AtInit DSIPhyDCDCMode DSIDisableEoTAfterHSXfer DSIControllerMapping DSIInterfaceMaster DSIFlags DSIDSCEnable DSIDSCMajor DSIDSCMinor DSIDSCScr DSIDSCProfileID DSIDSCSliceHeight DSIDSCSliceWidth DSIAutoRefreshFrameNumDiv DSIEnableAutoRefresh DSIInitMasterTime DisplayResetGpio DisplayResetInfo DSIEscapeClockDivisor DSIEscapeClockFrequency DSITimingHSZeroOverride DSITimingHSZeroValue DSITimingHSExitOverride DSITimingHSExitValue DSITimingHSPrepareOverride DSITimingHSPrepareValue DSITimingHSTrailOverride DSITimingHSTrailValue DSITimingHSRequestOverride DSITimingHSRequestValue DSITimingCLKZeroOverride DSITimingCLKZeroValue DSITimingCLKTrailOverride DSITimingCLKTrailValue DSITimingCLKPrepareOverride DSITimingCLKPrepareValue DSITimingCLKPreOverride DSITimingCLKPreValue DSITimingCLKPostOverride DSITimingCLKPostValue DSITimingTASureOverride DSITimingTASureValue DSITimingTAGoOverride DSITimingTAGoValue DSITimingTAGetOverride DSITimingTAGetValue DSITrafficMode DSIHsaHseAfterVsVe DSILowPowerModeInHFP DSILowPowerModeInHBP DSILowPowerModeInHSA DSILowPowerModeInBLLPEOF DSILowPowerModeInBLLP DSIForceCmdInVideoHS DSICmdModeIdleTime DSICMDSwapInterface DSICMDUsingTrigger DSISlaveControllerSkewLines DSICmdModePixelAlignment DSITECheckEnable DSITEUsingDedicatedTEPin DSITEvSyncStartPos DSITEvSyncContinueLines DSITEvSyncStartLineDivisor DSITEvSyncPosSafetyMargin DSITEvSyncBelowSafetyMargin DSITEPercentVariance DSITEvSyncRdPtrIrqLine DSITEvSyncSelect DSITEvSyncInitVal DSIDataStrengthLP DSIDataStrengthHS DSIClockStrengthHS DSIInitSequence DSITermSequence DSII2CSlaveAddressList DSII2CI2CNumOfSlaves DSII2CFrequency DSII2CGSBIPort DSII2COffsetLength I2CInitSequence I2CTermSequence DynamicEDIDEnabled DynamicEDIDI2CSlaveAddress DynamicEDIDI2CFrequency DynamicEDIDI2CGSBIPort DynamicEDIDPTM DynamicEDIDStartAddress BacklightType BacklightPmicControlType BacklightDefault BacklightBitWidth DisplayPrimaryFlags TLMMGPIODefaultLow TLMMGPIODefaultHigh PMICGPIODefaultLow PMICGPIODefaultHigh EDPRefreshRate EDPVoltageSwingLevel EDPPreemphasisLevel EDPNumberOfLanes EDPLinkRate EDPMaxLinkRate EDPTraining EDPDPCDRead EDPEDIDRead EDPHPDActiveLow EDPPowerUpWaitInMs""".split() + ["EDPMaxAuxRetry "]
EXPECTED_OTHER_IDX = list(range(0, 22)) + [49, 50] + list(range(113, 130))
PANEL_TOKENS = ["Panel", "Direction", "Color", "Format"]
CHECKS = []

def check(name, cond, detail=""):
    CHECKS.append((name, bool(cond), str(detail)))
    print(f"{'PASS' if cond else 'FAIL'} {name} {detail}".rstrip())

def section(text, start, end):
    return text.split(start, 1)[1].split(end, 1)[0] if start in text and end in text.split(start, 1)[1] else ""

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true"); args = ap.parse_args()
    audit_text = AUDIT.read_text(errors="replace") if AUDIT.exists() else ""
    if args.seed:
        seed = SCRATCH / "seed" / "TAGOTHER1-AUDIT.md"; seed.parent.mkdir(parents=True, exist_ok=True)
        seed.write_text(audit_text.replace("TAGOTHER-SLOTS-NAMED", "TAGOTHER-SEEDFLIP"))
        audit_text = seed.read_text(errors="replace")
        print(f"SEED flipped TAGOTHER-SLOTS-NAMED in {seed}")

    d = BIN.read_bytes() if BIN.exists() else b""
    sha = hashlib.sha256(d).hexdigest()
    check("efi size 323584 sha MATCH", len(d) == 323584 and sha == PE_SHA, f"len={len(d)} sha={sha[:12]}")

    def dec(off):
        return d[off:off + STRIDE].split(b"\x00", 1)[0].decode("ascii", "replace")

    slots_lt = [(i, FIRST + STRIDE * i, dec(FIRST + STRIDE * i)) for i in range(1000) if FIRST + STRIDE * i < END]
    slots_incl = [(i, FIRST + STRIDE * i, dec(FIRST + STRIDE * i)) for i in range(1000) if FIRST + STRIDE * i <= END]
    check("strict <261262 slots x141 MATCH TAGDSI1", len(slots_lt) == 141, len(slots_lt))
    check("inclusive <=261262 slots x142 MATCH TAGDSI1", len(slots_incl) == 142, len(slots_incl))
    tagdsi1_text = TAGDSI1.read_text(errors="replace") if TAGDSI1.exists() else ""
    check("TAGDSI1 audit tokens 141/142/89/12/41 present",
          all(t in tagdsi1_text for t in ["TAGDSI_SLOTS_LT_END=141", "TAGDSI_SLOTS_INCLUSIVE=142",
          "TAGDSI_DSI_INCLUSIVE=89", "TAGDSI_EDP_INCLUSIVE=12", "TAGDSI_OTHER=41"]), "")
    check("live slot strings == expected x142", [s for _, _, s in slots_incl] == EXPECTED_SLOTS, "")
    check("anchors 0/7/8/22/24/140/141 exact",
          slots_incl[0] == (0, 254776, "InterfaceType") and slots_incl[7] == (7, 255098, "HorizontalActive")
          and slots_incl[8] == (8, 255144, "VerticalActive")
          and slots_incl[22] == (22, 255788, "DSIRefreshRate") and slots_incl[24] == (24, 255880, "DSIBitClockFrequency")
          and slots_lt[-1] == (140, 261216, "EDPPowerUpWaitInMs")
          and slots_incl[141] == (141, 261262, "EDPMaxAuxRetry "), (slots_incl[0], slots_incl[141]))
    check("all incl non-empty unique printable NUL-terminated max27",
          all(s and all(32 <= ord(c) < 127 for c in s) and d[o + len(s)] == 0 for _, o, s in slots_incl)
          and len({s for _, _, s in slots_incl}) == 142 and max(len(s) for _, _, s in slots_incl) == 27, "")

    dsi = [(i, s) for i, _, s in slots_incl if s.startswith("DSI")]
    edp = [(i, o, s) for i, o, s in slots_incl if s.startswith("EDP")]
    edp_lt = [(i, o, s) for i, o, s in slots_lt if s.startswith("EDP")]
    other = [(i, o, s) for i, o, s in slots_incl if not s.startswith("DSI") and not s.startswith("EDP")]
    other_lt = [(i, o, s) for i, o, s in slots_lt if not s.startswith("DSI") and not s.startswith("EDP")]
    check("DSI x89 EDP x12incl/x11strict other x41 strict==incl",
          len(dsi) == 89 and len(edp) == 12 and len(edp_lt) == 11 and len(other) == 41 and other_lt == other,
          f"dsi={len(dsi)} edp={len(edp)} other={len(other)}")
    check("other indices 0-21,49-50,113-129 == expected strings",
          [i for i, _, _ in other] == EXPECTED_OTHER_IDX
          and [s for _, _, s in other] == [EXPECTED_SLOTS[i] for i in EXPECTED_OTHER_IDX], len(other))

    active = [(i, s) for i, _, s in other if "Active" in s]
    check("Active-class x2 slots 7,8",
          active == [(7, "HorizontalActive"), (8, "VerticalActive")], active)

    head4 = collections.Counter(s[:4] for _, _, s in other)
    head6 = collections.Counter(s[:6] for _, _, s in other)
    exp_head4 = {"Inte": 2, "Pane": 2, "Hori": 7, "Vert": 6, "Bord": 1, "Unde": 1, "Inve": 3,
                 "Disp": 3, "I2CI": 1, "I2CT": 1, "Dyna": 6, "Back": 4, "TLMM": 2, "PMIC": 2}
    exp_head6 = {"Interf": 2, "PanelO": 1, "Horizo": 7, "Vertic": 6, "Border": 1, "Underf": 1,
                 "Invert": 3, "PanelI": 1, "Displa": 3, "I2CIni": 1, "I2CTer": 1, "Dynami": 6,
                 "Backli": 4, "TLMMGP": 2, "PMICGP": 2}
    check("head4 classes x14 (<=20) counts actual sum41", dict(head4) == exp_head4 and len(head4) == 14 and len(head4) <= 20 and sum(head4.values()) == 41, dict(head4))
    check("head6 classes x15 counts actual sum41", dict(head6) == exp_head6 and len(head6) == 15 and sum(head6.values()) == 41, dict(head6))
    check("head4 Hori/Vert/Dyna/Back top counts 7/6/6/4",
          head4["Hori"] == 7 and head4["Vert"] == 6 and head4["Dyna"] == 6 and head4["Back"] == 4, "")

    panel = [(i, s, [t for t in PANEL_TOKENS if t in s]) for i, _, s in other if any(t in s for t in PANEL_TOKENS)]
    tok_counts = {t: sum(t in s for _, _, s in other) for t in PANEL_TOKENS}
    check("panel-class x5 slots 1,2,16,17,21 token totals 2/0/3/1",
          [i for i, _, _ in panel] == [1, 2, 16, 17, 21] and len(panel) == 5 and len(panel) <= 15
          and tok_counts == {"Panel": 2, "Direction": 0, "Color": 3, "Format": 1}, (panel, tok_counts))

    sec2 = section(audit_text, "## 2.", "## 3.")
    rows2 = [(int(a), int(b), c, dd, e, f) for a, b, c, dd, e, f in
             re.findall(r"^\|(\d+)\|(\d+)\|([^|]+)\|([^|]+)\|([^|]+)\|([^|]*)\|$", sec2, re.M)]
    exp2 = [(i, o, s, s[:4], s[:6], "ACT" if "Active" in s else "-") for i, o, s in other]
    check("audit other table == live other x41 (slot/offset/string/head4/head6/flag)", rows2 == exp2, len(rows2))

    sec4 = section(audit_text, "<!--HEAD4-BEGIN-->", "<!--HEAD4-END-->")
    rows4 = [(a, int(b), [int(x) for x in c.split(",") if x.strip()], dd.strip()) for a, b, c, dd in
             re.findall(r"^\|([^|]+)\|(\d+)\|([^|]+)\|([^|]*)\|$", sec4, re.M) if a.strip() != "head4" and not set(a.strip()) <= {"-", ":"}]
    exp4 = []
    for h in dict.fromkeys(s[:4] for _, _, s in other):
        idx = [i for i, _, s in other if s[:4] == h]
        note = "ACT slot7" if h == "Hori" else "ACT slot8" if h == "Vert" else ""
        exp4.append((h, exp_head4[h], idx, note))
    check("audit head4 table == live x14 (<=20) Hori/Vert ACT flagged", rows4 == exp4 and len(rows4) <= 20, len(rows4))

    sec6 = section(audit_text, "<!--HEAD6-BEGIN-->", "<!--HEAD6-END-->")
    rows6 = [(a, int(b), [int(x) for x in c.split(",") if x.strip()]) for a, b, c in
             re.findall(r"^\|([^|]+)\|(\d+)\|([^|]+)\|$", sec6, re.M) if a.strip() != "head6" and not set(a.strip()) <= {"-", ":"}]
    exp6 = [(h, exp_head6[h], [i for i, _, s in other if s[:6] == h]) for h in dict.fromkeys(s[:6] for _, _, s in other)]
    check("audit head6 table == live x15", rows6 == exp6, len(rows6))

    secp = section(audit_text, "<!--PANEL-BEGIN-->", "<!--PANEL-END-->")
    rowsp = [(int(a), b, c.split(",")) for a, b, c in
             re.findall(r"^\|(\d+)\|([^|]+)\|([^|]+)\|$", secp, re.M)]
    check("audit panel-class table == live x5 (<=15)", rowsp == panel and len(rowsp) <= 15, len(rowsp))

    for tok in ["TAGOTHER-SLOTS-NAMED", f"DISPLAYDXE_EFI_SHA={PE_SHA}", "DISPLAYDXE_EFI_SIZE=323584",
                "TAGOTHER_SHA=MATCH", "TAGOTHER_STRIDE=46", "TAGOTHER_FIRST=254776", "TAGOTHER_END_EXCL=261262",
                "TAGOTHER_SLOTS_LT_END=141", "TAGOTHER_SLOTS_INCLUSIVE=142", "TAGOTHER_COUNT_MATCH=MATCH",
                "TAGOTHER_DSI=89", "TAGOTHER_EDP_INCLUSIVE=12", "TAGOTHER_EDP_STRICT=11", "TAGOTHER_OTHER=41",
                "TAGOTHER_OTHER_INDICES=0-21,49-50,113-129",
                "TAGOTHER_HEAD4_CLASSES=14", "TAGOTHER_HEAD6_CLASSES=15",
                "TAGOTHER_HEAD4_HORI=7", "TAGOTHER_HEAD4_VERT=6", "TAGOTHER_HEAD4_DYNA=6", "TAGOTHER_HEAD4_BACK=4",
                "TAGOTHER_HORIZONTALACTIVE_SLOT0=7", "TAGOTHER_VERTICALACTIVE_SLOT0=8", "TAGOTHER_ACTIVE_CLASS=7,8",
                "TAGOTHER_PANELCLASS=5", "TAGOTHER_PANELCLASS_SLOTS=1,2,16,17,21",
                "TAGOTHER_PANEL_TOKEN=2", "TAGOTHER_DIRECTION_TOKEN=0", "TAGOTHER_COLOR_TOKEN=3", "TAGOTHER_FORMAT_TOKEN=1"]:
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
