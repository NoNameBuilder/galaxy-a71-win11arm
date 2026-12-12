#!/usr/bin/env python3
"""TAGDSI1 harness: live re-decode asserts TAGDSI1-AUDIT.md actuals (stdlib only).
--seed flips TAGDSI-CLASSES-NAMED in a scratch copy of the audit -> FAIL rc1 (expected).
Scratch tmp/phase-tagdsi1/ self-cleaned every run.
Slot method: off=254776+46*i; string=d[off:off+46].split(NUL,1)[0] ASCII.
Overlap method: slot-string exact-match (case-sensitive equality) vs hdr3 XML tag name.
"""
import argparse, hashlib, pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-tagdsi1"
AUDIT = ROOT / "TAGDSI1-AUDIT.md"
HDR3AUDIT = ROOT / "HDR3TIMING1-AUDIT.md"
BIN = pathlib.Path("/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi")
PE_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
FIRST, END, STRIDE = 254776, 261262, 46
HDR3_LO, HDR3_HI = 230033, 234218
EXPECTED_SLOTS = """InterfaceType PanelOrientation InterfaceColorFormat HorizontalFrontPorch HorizontalBackPorch HorizontalSyncPulse HorizontalSyncSkew HorizontalActive VerticalActive VerticalFrontPorch VerticalBackPorch VerticalSyncPulse HorizontalLeftBorder HorizontalRightBorder VerticalTopBorder VerticalBottomBorder BorderColor UnderflowColor InvertDataPolarity InvertVsyncPolairty InvertHsyncPolarity PanelId DSIRefreshRate DSIDynamicRefreshRates DSIBitClockFrequency DSILanes DSICPhyMode DSIChannelId DSIVirtualId DSIColorFormat DSIPacketTransferHS DSIClockHSForceRequest DSIHostLaneMapping DSILP11AtInit DSIPhyDCDCMode DSIDisableEoTAfterHSXfer DSIControllerMapping DSIInterfaceMaster DSIFlags DSIDSCEnable DSIDSCMajor DSIDSCMinor DSIDSCScr DSIDSCProfileID DSIDSCSliceHeight DSIDSCSliceWidth DSIAutoRefreshFrameNumDiv DSIEnableAutoRefresh DSIInitMasterTime DisplayResetGpio DisplayResetInfo DSIEscapeClockDivisor DSIEscapeClockFrequency DSITimingHSZeroOverride DSITimingHSZeroValue DSITimingHSExitOverride DSITimingHSExitValue DSITimingHSPrepareOverride DSITimingHSPrepareValue DSITimingHSTrailOverride DSITimingHSTrailValue DSITimingHSRequestOverride DSITimingHSRequestValue DSITimingCLKZeroOverride DSITimingCLKZeroValue DSITimingCLKTrailOverride DSITimingCLKTrailValue DSITimingCLKPrepareOverride DSITimingCLKPrepareValue DSITimingCLKPreOverride DSITimingCLKPreValue DSITimingCLKPostOverride DSITimingCLKPostValue DSITimingTASureOverride DSITimingTASureValue DSITimingTAGoOverride DSITimingTAGoValue DSITimingTAGetOverride DSITimingTAGetValue DSITrafficMode DSIHsaHseAfterVsVe DSILowPowerModeInHFP DSILowPowerModeInHBP DSILowPowerModeInHSA DSILowPowerModeInBLLPEOF DSILowPowerModeInBLLP DSIForceCmdInVideoHS DSICmdModeIdleTime DSICMDSwapInterface DSICMDUsingTrigger DSISlaveControllerSkewLines DSICmdModePixelAlignment DSITECheckEnable DSITEUsingDedicatedTEPin DSITEvSyncStartPos DSITEvSyncContinueLines DSITEvSyncStartLineDivisor DSITEvSyncPosSafetyMargin DSITEvSyncBelowSafetyMargin DSITEPercentVariance DSITEvSyncRdPtrIrqLine DSITEvSyncSelect DSITEvSyncInitVal DSIDataStrengthLP DSIDataStrengthHS DSIClockStrengthHS DSIInitSequence DSITermSequence DSII2CSlaveAddressList DSII2CI2CNumOfSlaves DSII2CFrequency DSII2CGSBIPort DSII2COffsetLength I2CInitSequence I2CTermSequence DynamicEDIDEnabled DynamicEDIDI2CSlaveAddress DynamicEDIDI2CFrequency DynamicEDIDI2CGSBIPort DynamicEDIDPTM DynamicEDIDStartAddress BacklightType BacklightPmicControlType BacklightDefault BacklightBitWidth DisplayPrimaryFlags TLMMGPIODefaultLow TLMMGPIODefaultHigh PMICGPIODefaultLow PMICGPIODefaultHigh EDPRefreshRate EDPVoltageSwingLevel EDPPreemphasisLevel EDPNumberOfLanes EDPLinkRate EDPMaxLinkRate EDPTraining EDPDPCDRead EDPEDIDRead EDPHPDActiveLow EDPPowerUpWaitInMs""".split() + ["EDPMaxAuxRetry "]
EXPECTED_HDR3_ORDER = ["DSITimingCLKZeroOverride", "DSITimingCLKPrepareOverride", "DSITimingCLKTrailOverride", "DSITimingHSExitOverride", "DSITimingHSZeroOverride", "DSITimingHSPrepareOverride", "DSITimingHSTrailOverride", "DSITimingHSRequestOverride", "DSITimingTASureOverride", "DSITimingTAGoOverride", "DSITimingTAGetOverride", "DSITimingCLKZeroValue", "DSITimingCLKPrepareValue", "DSITimingCLKTrailValue", "DSITimingHSExitValue", "DSITimingHSZeroValue", "DSITimingHSPrepareValue", "DSITimingHSTrailValue", "DSITimingHSRequestValue", "DSITimingTASureValue", "DSITimingTAGoValue", "DSITimingTAGetValue", "DSITimingCLKPreOverride", "DSITimingCLKPostOverride", "DSITimingCLKPreValue", "DSITimingCLKPostValue"]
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
        seed = SCRATCH / "seed" / "TAGDSI1-AUDIT.md"; seed.parent.mkdir(parents=True, exist_ok=True)
        seed.write_text(audit_text.replace("TAGDSI-CLASSES-NAMED", "TAGDSI-SEEDFLIP"))
        audit_text = seed.read_text(errors="replace")
        print(f"SEED flipped TAGDSI-CLASSES-NAMED in {seed}")

    d = BIN.read_bytes() if BIN.exists() else b""
    sha = hashlib.sha256(d).hexdigest()
    check("efi size 323584 sha MATCH", len(d) == 323584 and sha == PE_SHA, f"len={len(d)} sha={sha[:12]}")

    def dec(off):
        return d[off:off + STRIDE].split(b"\x00", 1)[0].decode("ascii", "replace")

    slots_lt = [(i, FIRST + STRIDE * i, dec(FIRST + STRIDE * i)) for i in range(1000) if FIRST + STRIDE * i < END]
    slots_incl = [(i, FIRST + STRIDE * i, dec(FIRST + STRIDE * i)) for i in range(1000) if FIRST + STRIDE * i <= END]
    check("strict <261262 slots x141 MATCH TAGTABLE1", len(slots_lt) == 141, len(slots_lt))
    check("inclusive <=261262 slots x142 MATCH TAGTABLE1 claim 142", len(slots_incl) == 142, len(slots_incl))
    check("live slot strings == expected x142", [s for _, _, s in slots_incl] == EXPECTED_SLOTS, "")
    check("anchors 0/7/22/24/140/141 exact",
          slots_incl[0] == (0, 254776, "InterfaceType") and slots_incl[7] == (7, 255098, "HorizontalActive")
          and slots_incl[22] == (22, 255788, "DSIRefreshRate") and slots_incl[24] == (24, 255880, "DSIBitClockFrequency")
          and slots_lt[-1] == (140, 261216, "EDPPowerUpWaitInMs")
          and slots_incl[141] == (141, 261262, "EDPMaxAuxRetry "), (slots_incl[0], slots_incl[141]))
    check("all incl non-empty unique printable NUL-terminated max27",
          all(s and all(32 <= ord(c) < 127 for c in s) and d[o + len(s)] == 0 for _, o, s in slots_incl)
          and len({s for _, _, s in slots_incl}) == 142 and max(len(s) for _, _, s in slots_incl) == 27, "")

    m = re.search(r"SLOTLIST-BEGIN.*?```(.*?)```", audit_text, re.S)
    parsed = []
    if m:
        for tok in re.split(r"[|\n]", m.group(1)):
            tok = tok.strip()
            mm = re.fullmatch(r"(\d+):(.*)", tok, re.S)
            if mm: parsed.append((int(mm.group(1)), mm.group(2).strip().replace("␣", " ")))
    check("audit slot-list block == live inclusive x142", parsed == [(i, s) for i, _, s in slots_incl], f"rows={len(parsed)}")

    dsi = [(i, s) for i, _, s in slots_incl if s.startswith("DSI")]
    dsi_lt = [(i, s) for i, _, s in slots_lt if s.startswith("DSI")]
    edp = [(i, o, s) for i, o, s in slots_incl if s.startswith("EDP")]
    edp_lt = [(i, o, s) for i, o, s in slots_lt if s.startswith("EDP")]
    timing = [(i, s) for i, s in dsi if "Timing" in s]
    timing_any = [(i, s) for i, _, s in slots_incl if "Timing" in s]
    other = [(i, s) for i, _, s in slots_incl if not s.startswith("DSI") and not s.startswith("EDP")]
    check("DSI inclusive x89 strict x89 runs 22-48,51-112",
          len(dsi) == 89 and dsi_lt == dsi and [i for i, _ in dsi] == list(range(22, 49)) + list(range(51, 113)), len(dsi))
    check("EDP inclusive x12 strict x11 slots 130-141",
          len(edp) == 12 and len(edp_lt) == 11 and [i for i, _, _ in edp] == list(range(130, 142))
          and [i for i, _, _ in edp_lt] == list(range(130, 141)), len(edp))
    check("DSI+Timing x26 slots 53-78 contiguous, Timing-anywhere same",
          len(timing) == 26 and timing == timing_any and [i for i, _ in timing] == list(range(53, 79)), len(timing))
    check("other-prefix x41 indices 0-21,49-50,113-129",
          len(other) == 41 and [i for i, _ in other] == list(range(0, 22)) + [49, 50] + list(range(113, 130)), len(other))

    dsi_sec = section(audit_text, "### 2.1", "### 2.2")
    dsi_parsed = [(int(a), b, bool(c)) for a, b, c in re.findall(r"(\d+):(DSI[A-Za-z0-9]+)(†?)", dsi_sec)]
    check("audit DSI packed table == live DSI x89",
          [(i, s) for i, s, _ in dsi_parsed] == dsi, f"rows={len(dsi_parsed)}")
    check("audit DSI Timing flags dagger == Timing-containing",
          [i for i, _, f in dsi_parsed if f] == [i for i, _ in timing], "")
    tbl_lines = [ln for ln in dsi_sec.splitlines() if ln.startswith("|")]
    check("audit DSI packed table rows <=40 (30 data + header/sep)", len(tbl_lines) - 2 == 30 and len(tbl_lines) <= 40, len(tbl_lines) - 2)

    edp_sec = section(audit_text, "### 2.2", "## 3.")
    edp_rows = [(int(a), int(b), c) for a, b, c in re.findall(r"^\|(\d+)\|(\d+)\|(.*)\|$", edp_sec, re.M)]
    check("audit EDP table == live EDP x12 (<=25 rows)", edp_rows == edp and len(edp_rows) <= 25, len(edp_rows))

    blk = d[HDR3_LO:HDR3_HI]
    hdr3_order, hdr3_off = [], {}
    for mm in re.finditer(rb"<(DSITiming[A-Za-z0-9]+)", blk):
        name = mm.group(1).decode("ascii")
        if name not in hdr3_off:
            hdr3_order.append(name); hdr3_off[name] = HDR3_LO + mm.start()
    check("hdr3 live DSITiming open tags x26 exact XML order", hdr3_order == EXPECTED_HDR3_ORDER, len(hdr3_order))
    hdr3_text = HDR3AUDIT.read_text(errors="replace") if HDR3AUDIT.exists() else ""
    check("HDR3TIMING1 audit token + 13 Value names present",
          "HDR3TIMING_DSITIMING_PAIRS=26" in hdr3_text
          and all(n in hdr3_text for n in hdr3_order if n.endswith("Value")), "")

    dsi_names = [s for _, s in dsi]
    overlap = [(i, s) for i, s in timing if s in set(hdr3_order) and s in dsi_names]
    check("hdr3 DSITiming x26 exact-match DSI slots x26 unmatched 0/0",
          len(set(hdr3_order)) == 26 and set(hdr3_order) == {s for _, s in timing}
          and len(overlap) == 26 and set(hdr3_order) - set(dsi_names) == set()
          and {s for _, s in timing} - set(hdr3_order) == set(), f"overlap={len(overlap)}")
    ov_sec = section(audit_text, "## 3.", "## 4.")
    ov_rows = [(int(a), b, int(c)) for a, b, c in re.findall(r"^\|(\d+)\|([A-Za-z]+)\|(\d+)\|$", ov_sec, re.M)]
    exp_ov = [(i, s, hdr3_off[s]) for i, s in timing]
    check("audit overlap table == slot-order intersection x26 + hdr3 offsets", ov_rows == exp_ov, len(ov_rows))

    for tok in ["TAGDSI-CLASSES-NAMED", f"DISPLAYDXE_EFI_SHA={PE_SHA}", "DISPLAYDXE_EFI_SIZE=323584",
                "TAGDSI_SHA=MATCH", "TAGDSI_STRIDE=46", "TAGDSI_FIRST=254776", "TAGDSI_END_EXCL=261262",
                "TAGDSI_SLOTS_LT_END=141", "TAGDSI_SLOTS_INCLUSIVE=142", "TAGDSI_CLAIM=142", "TAGDSI_COUNT_MATCH=MATCH",
                "TAGDSI_DSI_INCLUSIVE=89", "TAGDSI_DSI_STRICT=89", "TAGDSI_DSI_RUNS=22-48,51-112",
                "TAGDSI_EDP_INCLUSIVE=12", "TAGDSI_EDP_STRICT=11", "TAGDSI_EDP_SLOTS=130-141",
                "TAGDSI_DSI_TIMING=26", "TAGDSI_TIMING_SLOTS=53-78", "TAGDSI_OTHER=41",
                "TAGDSI_HDR3_DSITIMING=26", "TAGDSI_OVERLAP=26", "TAGDSI_OVERLAP_UNMATCHED=0",
                "TAGDSI_HORIZONTAL_SLOT0=7", "TAGTABLE_HORIZONTAL_AT=255098",
                "TAGDSI_REFRESH_SLOT0=22", "TAGDSI_BITCLOCK_SLOT0=24"]:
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
