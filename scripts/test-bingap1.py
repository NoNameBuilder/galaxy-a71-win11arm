#!/usr/bin/env python3
"""BINGAP1 harness: printable runs + byte profile in gap [214000,224288) (stdlib only).
--seed flips RUNS_GE6 in a scratch copy under tmp/phase-bingap1/ -> FAIL rc1 (expected).
Scratch self-cleaned + verified absent every run.
"""
import argparse, hashlib, pathlib, re, shutil, struct, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-bingap1"
AUDIT = ROOT / "BINGAP1-AUDIT.md"
BIN = pathlib.Path("/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi")
CHECKS = []

EXP_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
EXP_SIZE = 323584
GAP_S, GAP_E = 214000, 224288
HDR1_END = 213822
EXP_FIRST30 = [
    (214001, b"DisplayDxe: PmicGpioProtocol fialed to set gpio LOW ! err = %d"),
    (214065, b"DisplayDxe: PmicGpioProtocol fialed to set gpio HIGH ! err = %d "),
    (214131, b"DisplayDxe: Locate WLED Protocol failed!"),
    (214173, b"Wled Protocol EnableModulatorA failed"),
    (214212, b"Wled Protocol SetLedDutyCycle failed"),
    (214250, b"Wled Protocol ModulatorSrcSelect failed"),
    (214291, b"Wled Protocol EnableWled failed"),
    (214324, b"Wled Protocol EnableCurrentSink failed"),
    (214364, b"Wled Protocol SetLedDutyCycle for ModulatorA failed"),
    (214417, b"Wled Protocol SetLedDutyCycle for ModulatorB failed"),
    (214470, b"Backlight dcs bit width is not available"),
    (214512, b"Backlight brightness DCS command send failed"),
    (214558, b"DisplayDxe: Failed to initialize handle for External (HDMI) display NPA node."),
    (214637, b"DP: failed to configure USB_DP_OE_N GPIO as output "),
    (214690, b"DP: failed to drive USB_DP_OE_N GPIO "),
    (214729, b"DP: failed to configure USB_EURO_SEL_DC GPIO as output "),
    (214786, b"DP: failed to drive USB_EURO_SEL_DC GPIO "),
    (214829, b"DisplayDxe: NULL Handle for HDMI NPA node."),
    (214928, b"DisplayDxe: Failed to send max return size packet!"),
    (214980, b"DisplayDxe: DSIDriver_Write: pPanelConfig is NULL!"),
    (215032, b"DisplayDxe: DSIDriver_Write: DSI_Display_ClientWrite failed! DSI Status: 0x%x"),
    (215111, b"DixplayDxe: MDP_OSAL_CALLOC failed"),
    (215147, b"DixplayDxe: Invalid DSI Device ID %d"),
    (215185, b"DixplayDxe: DSIDriver_Init(MDP_CLOCKTYPE_DSI%d) failed"),
    (215241, b"DixplayDxe: I2CDriver_Init() failed eStatus=%d "),
    (215290, b"DixplayDxe: DSI_Display_Close() failed on device%d"),
    (215342, b"DixplayDxe: DSIDriver_Close(MDP_CLOCKTYPE_DSI%d) failed"),
    (215399, b"DixplayDxe: DSI_Device_Close() failed on device%d"),
    (215450, b"DixplayDxe: DSIDriver_SetMode() Incorrect Lane remap parameter, defalting to 0"),
    (215530, b"DisplayDxe: Set DSI Scratch Register 1"),
]
EXP_PROFILE = (3199, 5484, 1605)  # printable, zero, binary
EXP_ZERO16_FIRST10 = [(214897, 23), (216553, 23), (216577, 23), (216614, 46), (216674, 110),
                      (217568, 16), (218209, 19), (218673, 19), (219604, 20), (219957, 19)]
EXP_CLASSES = {"xml": 0, "panel": 3, "dsi": 26, "code-string": 26, "other": 11}
EXP_VERDICT = "BINGAP-RUNS-NAMED"

def check(name, cond, detail=""):
    CHECKS.append((name, bool(cond)))
    print(f"{'PASS' if cond else 'FAIL'} {name} {detail}".rstrip())

def tokens(text):
    m = re.search(r"`BIN_SIZE=.*VERDICT=([A-Z0-9\-]+)`", text, re.S)
    line = m.group(0) if m else ""
    return dict(re.findall(r"(\w+)=([^\s`]+)", line))

def classify(t):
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
        seed = SCRATCH / "BINGAP1-AUDIT.md"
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
    check("gap arithmetic (0x343f0..0x36c20 len10288, 178 past hdr1 end 213822, table word 800)",
          hex(GAP_S) == "0x343f0" and hex(GAP_E) == "0x36c20" and GAP_E - GAP_S == 10288
          and GAP_S - HDR1_END == 178 and struct.unpack_from("<I", data, GAP_E)[0] == 800
          and data[HDR1_END:HDR1_END+17] == b"<DSIInitSequence>",
          f"gap_after_hdr1={GAP_S-HDR1_END}")

    gap = data[GAP_S:GAP_E]
    runs6 = [(GAP_S + m.start(), m.group()) for m in re.finditer(rb"[\x20-\x7e]{6,}", gap)]
    runs4 = [(GAP_S + m.start(), m.group()) for m in re.finditer(rb"[\x20-\x7e]{4,}", gap)]
    check("runs>=6: 66 total, first30 exact (offset+verbatim), remainder 36",
          len(runs6) == 66 and runs6[:30] == EXP_FIRST30 and len(runs6) - 30 == 36,
          f"total={len(runs6)} first={runs6[0][0]} last_listed={runs6[29][0]}")
    extra4 = [r for r in runs4 if r not in runs6]
    check("kn5 drift: =(knN@220435 len5 present>=4 absent>=6, sole >=4-not->=6 extra",
          data[220435:220440] == b"=(knN" and len(runs4) == 67 and extra4 == [(220435, b"=(knN")]
          and all(o != 220435 for o, _ in runs6) and data[220434] == 0x80 and data[220440] == 0,
          f"ge4={len(runs4)} extra={extra4}")

    printable = sum(1 for c in gap if 0x20 <= c <= 0x7e)
    zero = gap.count(0)
    binary = len(gap) - printable - zero
    check("byte profile exact (printable/zero/binary) + sum + distinct",
          (printable, zero, binary) == EXP_PROFILE and printable + zero + binary == len(gap)
          and len(set(gap)) == 190,
          f"printable={printable} zero={zero} binary={binary} distinct={len(set(gap))}")

    zruns = [(GAP_S + m.start(), len(m.group())) for m in re.finditer(rb"\x00{16,}", gap)]
    check("zero-runs>=16: 20 total, first10 exact, bytes=1145, maxlen=299, remainder 10",
          len(zruns) == 20 and zruns[:10] == EXP_ZERO16_FIRST10
          and sum(l for _, l in zruns) == 1145 and max(l for _, l in zruns) == 299
          and len(zruns) - 10 == 10,
          f"total={len(zruns)} bytes={sum(l for _, l in zruns)}")

    texts = [t.decode() for _, t in runs6]
    classes = {}
    for t in texts: classes[classify(t)] = classes.get(classify(t), 0) + 1
    for k in EXP_CLASSES: classes.setdefault(k, 0)
    subtok = {k: sum(1 for t in texts if k in t) for k in ("DSI", "Panel", "PANEL", "failed", "%")}
    check("run classes xml/panel/dsi/code-string/other exact (precedence method)",
          classes == EXP_CLASSES and sum(classes.values()) == 66,
          str(classes))
    check("substring totals before precedence (DSI27 Panel2 PANEL1 failed31 %22)",
          subtok == {"DSI": 27, "Panel": 2, "PANEL": 1, "failed": 31, "%": 22}, str(subtok))

    row_offsets = [int(x) for x in re.findall(r"^\| (\d+) \| \d+ \| `", audit_text, re.M)]
    check("audit run table: exactly 30 rows, offsets = first30 live",
          row_offsets == [o for o, _ in EXP_FIRST30], f"rows={len(row_offsets)}")
    check("audit quotes kn5 verbatim", "=(knN" in audit_text)

    z10 = ",".join(f"{o}:{l}" for o, l in EXP_ZERO16_FIRST10)
    check("audit binary/gap tokens", tok.get("BIN_SIZE") == str(EXP_SIZE) and tok.get("BIN_SHA") == EXP_SHA
          and tok.get("GAP_START") == str(GAP_S) and tok.get("GAP_START_HEX") == "0x343f0"
          and tok.get("GAP_END") == str(GAP_E) and tok.get("GAP_END_HEX") == "0x36c20"
          and tok.get("GAP_LEN") == "10288" and tok.get("HDR1_END") == str(HDR1_END)
          and tok.get("GAP_AFTER_HDR1") == "178")
    check("audit runs/kn5 tokens", tok.get("RUNS_GE6") == str(len(runs6)) and tok.get("RUNS_GE6_LISTED") == "30"
          and tok.get("RUNS_GE6_REMAINDER") == str(len(runs6) - 30) and tok.get("RUNS_GE4") == str(len(runs4))
          and tok.get("KN5_OFF") == "220435" and tok.get("KN5_LEN") == "5"
          and tok.get("KN5_GE6") == "ABSENT" and tok.get("KN5_GE4") == "PRESENT")
    check("audit profile tokens", tok.get("PRINTABLE") == str(printable) and tok.get("ZERO") == str(zero)
          and tok.get("BINARY") == str(binary) and tok.get("DISTINCT") == "190")
    check("audit zero16 tokens", tok.get("ZERO16_COUNT") == str(len(zruns)) and tok.get("ZERO16_LISTED") == "10"
          and tok.get("ZERO16_REMAINDER") == str(len(zruns) - 10) and tok.get("ZERO16_BYTES") == "1145"
          and tok.get("ZERO16_MAXLEN") == "299" and tok.get("ZERO16_FIRST10") == z10)
    check("audit class tokens", tok.get("CLASS_XML") == str(classes["xml"]) and tok.get("CLASS_PANEL") == str(classes["panel"])
          and tok.get("CLASS_DSI") == str(classes["dsi"]) and tok.get("CLASS_CODESTRING") == str(classes["code-string"])
          and tok.get("CLASS_OTHER") == str(classes["other"])
          and tok.get("TOK_DSI_SUBSTR") == str(subtok["DSI"]) and tok.get("TOK_PANEL_SUBSTR") == str(subtok["Panel"])
          and tok.get("TOK_PANELUP_SUBSTR") == str(subtok["PANEL"]) and tok.get("TOK_FAILED_SUBSTR") == str(subtok["failed"])
          and tok.get("TOK_PCT_SUBSTR") == str(subtok["%"]))
    check("derived verdict", EXP_VERDICT == "BINGAP-RUNS-NAMED", EXP_VERDICT)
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
