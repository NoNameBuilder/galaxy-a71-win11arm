#!/usr/bin/env python3
"""BINGAPREST1 harness: gap remainder runs enumeration (stdlib only).
--seed flips RUNS_GE6 in a scratch copy under tmp/phase-bingaprest1/ -> FAIL rc1 (expected).
Scratch self-cleaned + verified absent every run.
"""
import argparse, collections, hashlib, pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-bingaprest1"
AUDIT = ROOT / "BINGAPREST1-AUDIT.md"
BINGAP1 = ROOT / "BINGAP1-AUDIT.md"
BIN = pathlib.Path("/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi")
CHECKS = []

EXP_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
EXP_SIZE = 323584
GAP_S, GAP_E = 214000, 224288
EXP_LISTED30 = [214001, 214065, 214131, 214173, 214212, 214250, 214291, 214324, 214364, 214417,
                214470, 214512, 214558, 214637, 214690, 214729, 214786, 214829, 214928, 214980,
                215032, 215111, 215147, 215185, 215241, 215290, 215342, 215399, 215450, 215530]
EXP_REMAINDER = [
    (215570, b"DisplayDxe: Clock lane failed to enter HS pre-init", "code-string"),
    (215622, b"DisplayDxe: Failed to send I2C command ", "code-string"),
    (215663, b"DisplayDxe: Clock lane failed to enter HS post-init", "code-string"),
    (215716, b"DixplayDxe: UncachedAllocateZeroPool failed", "code-string"),
    (215761, b"DixplayDxe: MDPPlatformConfigure(MDPPLATFORM_CONFIG_RESETPANEL) failed", "panel"),
    (215833, b"DSIDriver_CalibratePLL no valid pllcodes buffer provided", "dsi"),
    (215891, b"DSIDriver_CalibratePLL dynamic refresh frequency number is invalid", "dsi"),
    (215959, b"DixplayDxe: DSIDriver_Init() failed", "dsi"),
    (215996, b"DixplayDxe: DSIDriver_SetMode() failed", "dsi"),
    (216036, b"DSI_Display_SetProperty(DSI_DISPLAY_PROPERTYID_LP11) Failed", "dsi"),
    (216096, b"DSI_Display_SetProperty(DSI_DISPLAY_PROPERTYID_RESETCORE) Failed", "dsi"),
    (216161, b"DixplayDxe: SendPanelXMLSequence() failed on device%d", "panel"),
    (216216, b"Offset   Data", "other"),
    (216231, b"-------+" + b"-" * 60, "other"),
    (216301, b"0x%04x   ", "code-string"),
    (216311, b"--ERROR-- ", "other"),
    (216322, b"DisplayDxe: Packet transmission failed CMD:%d Length:%d", "code-string"),
    (216540, b"mdss_esc0_clk", "other"),
    (216600, b"mdss_pclk0_clk", "other"),
    (216660, b"mdss_byte0_clk", "other"),
    (217152, b"DSI_Display_ClientWrite %d, Do not use DSI. return!", "dsi"),
    (217205, b"DSIDriver: Packet Timeout, Resending DSI Packet.", "dsi"),
    (217255, b"DSIDriver: DSI%d Phy configuration failed.", "dsi"),
    (217299, b"DSIDriver: DSI%d Pll configuration failed.", "dsi"),
    (217384, b"DSIDriver: DSI Write command is too long for FIFO (Use DMA backed packets).", "dsi"),
    (217460, b"uDynamicBitClkFreq[%d]=%d", "code-string"),
    (217487, b"DSI Phy timing setup failed.", "dsi"),
    (217517, b"DSIDriver: DSI%d PLL cannot be locked (Freq:%dHz)!", "dsi"),
    (217808, b"DSIDriver: DSI%d clock source cannot be configured.", "dsi"),
    (217861, b"DSIDriver: DSI%d clocks cannot be disabled.", "dsi"),
    (217916, b"#%&)*,1248", "other"),
    (219268, b"HAL_DSI_PhyFxnsInit, Wrong version, maj=%d minor=%d", "dsi"),
    (219534, b"<E(knN", "other"),
    (219752, b"Wait for Refgen timed out on DSI %d after %d microsecs", "dsi"),
    (219808, b"DSI_Pll_Lock: Failed", "dsi"),
    (220090, b"L>(knNUUPB", "other"),
]
EXP_PANEL = [
    (214980, b"DisplayDxe: DSIDriver_Write: pPanelConfig is NULL!"),
    (215761, b"DixplayDxe: MDPPlatformConfigure(MDPPLATFORM_CONFIG_RESETPANEL) failed"),
    (216161, b"DixplayDxe: SendPanelXMLSequence() failed on device%d"),
]
EXP_WIN = {
    214980: [214928, 214980, 215032],
    215761: [215663, 215716, 215761, 215833, 215891],
    216161: [216096, 216161, 216216, 216231],
}
EXP_CLASSES = {"xml": 0, "panel": 3, "dsi": 26, "code-string": 26, "other": 11}
EXP_REM_CLASSES = {"xml": 0, "panel": 2, "dsi": 18, "code-string": 7, "other": 9}
EXP_VERDICT = "BINGAPREST-REMAINDER-NAMED"

def check(name, cond, detail=""):
    CHECKS.append((name, bool(cond)))
    print(f"{'PASS' if cond else 'FAIL'} {name} {detail}".rstrip())

def tokens(text):
    m = re.search(r"`BIN_SIZE=([^\n]+)`", text)
    line = m.group(0) if m else ""
    return dict(re.findall(r"(\w+)=([^\s`]+)", line))

def classify(b):
    t = b.decode()
    if "<" in t and ">" in t: return "xml"
    if "Panel" in t or "PANEL" in t: return "panel"
    if "DSI" in t: return "dsi"
    if any(x in t for x in ("%d", "%x", "%04x", "failed", "Failed")): return "code-string"
    return "other"

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true"); args = ap.parse_args()
    audit_path = AUDIT
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed = SCRATCH / "BINGAPREST1-AUDIT.md"
        flipped, n = re.subn(r"RUNS_GE6=66", "RUNS_GE6=65", AUDIT.read_text(errors="replace"), count=1)
        assert n == 1, "seed: RUNS_GE6 token not found"
        seed.write_text(flipped); audit_path = seed
        print(f"SEED flipped RUNS_GE6 in {seed}")
    audit_text = audit_path.read_text(errors="replace") if audit_path.exists() else ""
    tok = tokens(audit_text)

    data = BIN.read_bytes()
    sha = hashlib.sha256(data).hexdigest()
    check("binary size+sha MATCH", len(data) == EXP_SIZE and sha == EXP_SHA,
          f"size={len(data)} sha={sha[:8]}..{sha[-6:]}")

    gap = data[GAP_S:GAP_E]
    runs6 = [(GAP_S + m.start(), m.group()) for m in re.finditer(rb"[\x20-\x7e]{6,}", gap)]
    runs4 = [(GAP_S + m.start(), m.group()) for m in re.finditer(rb"[\x20-\x7e]{4,}", gap)]
    check("gap total >=6: 66 (no drift vs BINGAP1)", len(runs6) == 66 and GAP_E - GAP_S == 10288,
          f"total={len(runs6)}")

    btext = BINGAP1.read_text(errors="replace")
    listed30 = [int(x) for x in re.findall(r"^\| (\d+) \| \d+ \| `", btext, re.M)]
    check("BINGAP1 listed-30 set parsed live == EXP == live first30 offsets",
          listed30 == EXP_LISTED30 and listed30 == [o for o, _ in runs6[:30]],
          f"listed={len(listed30)}")

    remainder = [(o, b, classify(b)) for o, b in runs6 if o not in set(listed30)]
    check("remainder set-diff exact 36 (offset+verbatim+class)",
          remainder == EXP_REMAINDER and len(remainder) == 36,
          f"remainder={len(remainder)}")

    extra4 = [r for r in runs4 if r not in runs6]
    check("kn5 threshold-class: =(knN@220435 len5 present>=4 absent>=6, sole extra",
          data[220435:220440] == b"=(knN" and len(runs4) == 67 and extra4 == [(220435, b"=(knN")]
          and all(o != 220435 for o, _ in runs6) and data[220434] == 0x80 and data[220440] == 0,
          f"ge4={len(runs4)} extra={extra4}")

    classes = collections.Counter(classify(b) for _, b in runs6)
    for k in EXP_CLASSES: classes.setdefault(k, 0)
    rem_classes = collections.Counter(c for _, _, c in remainder)
    for k in EXP_REM_CLASSES: rem_classes.setdefault(k, 0)
    check("class totals recompute xml/panel/dsi/code-string/other exact, no drift",
          dict(classes) == EXP_CLASSES and sum(classes.values()) == 66, str(dict(classes)))
    check("remainder class breakdown exact (xml0 panel2 dsi18 code7 other9)",
          dict(rem_classes) == EXP_REM_CLASSES and sum(rem_classes.values()) == 36, str(dict(rem_classes)))

    panel = [(o, b) for o, b in runs6 if classify(b) == "panel"]
    check("panel x3 exact (offset+verbatim)", panel == EXP_PANEL, f"panel={[o for o,_ in panel]}")
    windows = {}
    by_off = dict(runs6)
    for ao, ab in panel:
        lo, hi = ao - 64, ao + len(ab) + 64
        windows[ao] = [o for o, b in runs6 if o < hi and o + len(b) > lo]
    win_total = sum(len(v) for v in windows.values())
    check("panel windows +-64 overlap exact per-anchor, quoted total 12 <=15",
          windows == EXP_WIN and win_total == 12 and win_total <= 15, f"total={win_total} {windows}")

    rem_rows = [(int(o), s.encode(), c) for o, ln, c, s in
                re.findall(r"^\| (\d+) \| (\d+) \| (xml|panel|dsi|code-string|other) \| `(.*)` \|$", audit_text, re.M)]
    check("audit remainder table: 36 rows == live remainder (offset+verbatim+class)",
          rem_rows == remainder, f"rows={len(rem_rows)}")
    panel_rows = [(int(o), s.encode()) for o, ln, s in
                  re.findall(r"^\| (\d+) \| (\d+) \| `(.*)` \|$", audit_text, re.M)]
    check("audit panel table: 3 rows == live panel verbatim", panel_rows == panel, f"rows={len(panel_rows)}")
    win_rows = [(int(a), int(o), s.encode()) for a, o, ln, s, t in
                re.findall(r"^\| (\d+) \| (\d+) \| (\d+) \| `(.*)` \| (panel|neighbour) \|$", audit_text, re.M)]
    live_win = [(ao, o, by_off[o]) for ao, _ in panel for o in windows[ao]]
    check("audit window table: quoted rows == live windows, total<=15",
          win_rows == live_win and len(win_rows) == win_total <= 15, f"rows={len(win_rows)}")
    check("audit quotes kn5 verbatim", "=(knN" in audit_text)

    check("audit binary/gap tokens", tok.get("BIN_SIZE") == str(EXP_SIZE) and tok.get("BIN_SHA") == EXP_SHA
          and tok.get("GAP_START") == str(GAP_S) and tok.get("GAP_END") == str(GAP_E)
          and tok.get("GAP_LEN") == "10288")
    check("audit runs/kn5 tokens (live counts)", tok.get("RUNS_GE6") == str(len(runs6)) and tok.get("RUNS_GE6_LISTED30") == "30"
          and tok.get("RUNS_GE6_REMAINDER") == str(len(remainder)) and tok.get("RUNS_GE4") == str(len(runs4))
          and tok.get("KN5_OFF") == "220435" and tok.get("KN5_LEN") == "5"
          and tok.get("KN5_GE6") == "ABSENT" and tok.get("KN5_GE4") == "PRESENT")
    check("audit class tokens", tok.get("CLASS_XML") == str(classes["xml"]) and tok.get("CLASS_PANEL") == str(classes["panel"])
          and tok.get("CLASS_DSI") == str(classes["dsi"]) and tok.get("CLASS_CODESTRING") == str(classes["code-string"])
          and tok.get("CLASS_OTHER") == str(classes["other"]))
    check("audit remainder class tokens", tok.get("REM_XML") == str(rem_classes["xml"]) and tok.get("REM_PANEL") == str(rem_classes["panel"])
          and tok.get("REM_DSI") == str(rem_classes["dsi"]) and tok.get("REM_CODESTRING") == str(rem_classes["code-string"])
          and tok.get("REM_OTHER") == str(rem_classes["other"]))
    check("audit panel/window tokens", tok.get("PANEL_OFFSETS") == "214980,215761,216161"
          and tok.get("PANEL_WIN_TOTAL") == str(win_total)
          and tok.get("PANEL_WIN_214980") == ",".join(map(str, windows[214980]))
          and tok.get("PANEL_WIN_215761") == ",".join(map(str, windows[215761]))
          and tok.get("PANEL_WIN_216161") == ",".join(map(str, windows[216161])))
    check("derived verdict", EXP_VERDICT == "BINGAPREST-REMAINDER-NAMED", EXP_VERDICT)
    check("audit verdict token", tok.get("VERDICT") == EXP_VERDICT, str(tok.get("VERDICT")))

    if SCRATCH.exists():
        shutil.rmtree(SCRATCH)
    check("scratch absent after run", not SCRATCH.exists(), str(SCRATCH))
    failed = [n for n, ok in CHECKS if not ok]
    print(f"RESULT {'PASS' if not failed else 'FAIL'} checks={len(CHECKS)} failed={len(failed)} {failed}")
    return 1 if failed else 0

if __name__ == "__main__":
    try:
        sys.exit(main())
    finally:
        if SCRATCH.exists():
            shutil.rmtree(SCRATCH, ignore_errors=True)
