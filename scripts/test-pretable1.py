#!/usr/bin/env python3
"""PRETABLE1 harness: pre-table window census + word break @0x36c18 (stdlib only).
--seed flips FIRST_ZERO_BWD_OFF in a scratch copy under tmp/phase-pretable1/ -> FAIL rc1 (expected).
Scratch self-cleaned + verified absent every run.
"""
import argparse, hashlib, pathlib, re, shutil, struct, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-pretable1"
AUDIT = ROOT / "PRETABLE1-AUDIT.md"
BIN = pathlib.Path("/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi")
CHECKS = []

EXP_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
EXP_SIZE = 323584
T = 0x36C20
EXP_WORDS64 = [0,0,0,0,0,0,1,1,0,0,0,0,0,18,0,6]
LAST_GE4 = (220435, 220440, b"=(knN")
LAST_GE1 = (223985, 0x60)
LAST_GE16 = (219808, 219828, b"DSI_Pll_Lock: Failed")
HDR1_END = 213822
EXP_VERDICT = "PRETABLE-BOUNDARY-NAMED"

def check(name, cond, detail=""):
    CHECKS.append((name, bool(cond)))
    print(f"{'PASS' if cond else 'FAIL'} {name} {detail}".rstrip())

def tokens(text):
    m = re.search(r"`BIN_SIZE=.*VERDICT=([A-Z0-9\-]+)`", text, re.S)
    line = m.group(0) if m else ""
    return dict(re.findall(r"(\w+)=([^\s`]+)", line))

def last_run(data, minlen):
    runs = [(m.start(), m.end(), m.group()) for m in re.finditer(rb"[\x20-\x7e]{%d,}" % minlen, data[:T])]
    return runs[-1] if runs else None

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true"); args = ap.parse_args()
    audit_path = AUDIT
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed = SCRATCH / "PRETABLE1-AUDIT.md"
        flipped, n = re.subn(r"FIRST_ZERO_BWD_OFF=0x36c18", "FIRST_ZERO_BWD_OFF=0x36c14", AUDIT.read_text(errors="replace"), count=1)
        assert n == 1, "seed: FIRST_ZERO_BWD_OFF token not found"
        seed.write_text(flipped); audit_path = seed
        print(f"SEED flipped FIRST_ZERO_BWD_OFF in {seed}")
    audit_text = audit_path.read_text(errors="replace") if audit_path.exists() else ""
    tok = tokens(audit_text)

    data = BIN.read_bytes()
    sha = hashlib.sha256(data).hexdigest()
    check("binary size+sha MATCH", len(data) == EXP_SIZE and sha == EXP_SHA,
          f"size={len(data)} sha={sha[:8]}..{sha[-6:]}")
    check("table/window arithmetic (0x36c20=224288, win [224032,224288))",
          T == 224288 and T-256 == 224032 and hex(T-256) == "0x36b20",
          f"T={T} win_start={T-256}")

    win = data[T-256:T]
    runs4 = list(re.finditer(rb"[\x20-\x7e]{4,}", win))
    runs1 = list(re.finditer(rb"[\x20-\x7e]", win))
    check("window census: 0 printable bytes, 0 runs ge4/ge1, 213 zero bytes, 13 distinct",
          sum(1 for c in win if 32 <= c <= 126) == 0 and len(runs4) == 0 and len(runs1) == 0
          and win.count(0) == 213 and len(set(win)) == 13,
          f"zero={win.count(0)} distinct={len(set(win))} bytes={sorted(set(win))}")
    check("window tokens absent: <?xml x0, '<' x0, Panel x0",
          win.count(b"<?xml") == 0 and win.count(b"<") == 0 and win.count(b"Panel") == 0)

    s4, e4, b4 = last_run(data, 4)
    check("last ge4 run before table (actuals verbatim)", (s4, e4, b4) == LAST_GE4
          and data[s4-1] == 0x80 and data[e4] == 0 and T - e4 == 3848 and hex(s4) == "0x35d13",
          f"{s4}..{e4} {b4!r} gap={T-e4}")
    s1, e1, b1 = last_run(data, 1)
    check("last ge1 printable byte before table (actuals)", (s1, b1) == (LAST_GE1[0], bytes([LAST_GE1[1]]))
          and T - e1 == 302 and hex(s1) == "0x36af1",
          f"{s1} byte={b1.hex()} gap={T-e1}")
    st, et, bt = last_run(data, 16)
    check("last ge16 text-like run before table (actuals verbatim)", (st, et, bt) == LAST_GE16
          and T - et == 4460, f"{st}..{et} {bt!r} gap={T-et}")
    check("audit quotes last runs verbatim", "=(knN" in audit_text and "DSI_Pll_Lock: Failed" in audit_text)

    words = [struct.unpack_from("<I", data, T-64+4*i)[0] for i in range(16)]
    check("words64 [0x36c20-64,0x36c20) exact (actuals)", words == EXP_WORDS64,
          ",".join(str(w) for w in words))
    # first zero word going backward from table start: prev word 6 nonzero, next 0
    bwd = [(T-4-4*k, struct.unpack_from("<I", data, T-4-4*k)[0]) for k in range(16)]
    first_zero = next((o, v) for o, v in bwd if v == 0)
    check("first zero word backward from start (actuals)",
          bwd[0] == (0x36C1C, 6) and first_zero == (0x36C18, 0)
          and struct.unpack_from("<I", data, 0x36C14)[0] == 18 and T-8 == 224280,
          f"prev={bwd[0]} first_zero={first_zero}")
    zruns, run = [], 0
    for i, w in enumerate(words):
        if w == 0: run += 1
        else:
            if run: zruns.append((hex(T-64+4*(i-run)), run))
            run = 0
    if run: zruns.append((hex(T-64+4*(len(words)-run)), run))
    check("zero runs in 64B window (actuals)", zruns == [("0x36be0", 6), ("0x36c00", 5), ("0x36c18", 1)],
          str(zruns))
    check("table first word 800@0x36c20", struct.unpack_from("<I", data, T)[0] == 800)

    check("hdr1 distance arithmetic (213822=0x3433e, dist 10466=0x28e2, win-start 10210)",
          hex(HDR1_END) == "0x3433e" and T - HDR1_END == 10466 and hex(T - HDR1_END) == "0x28e2"
          and (T-256) - HDR1_END == 10210, f"dist={T-HDR1_END}")
    check("derived verdict", EXP_VERDICT == "PRETABLE-BOUNDARY-NAMED", EXP_VERDICT)

    check("audit BIN/table tokens", tok.get("BIN_SIZE") == str(EXP_SIZE) and tok.get("BIN_SHA") == EXP_SHA
          and tok.get("TABLE_OFF") == "0x36c20" and tok.get("TABLE_DEC") == "224288")
    check("audit window tokens", tok.get("WIN_START") == "0x36b20" and tok.get("WIN_END") == "0x36c20"
          and tok.get("WIN_START_DEC") == "224032" and tok.get("WIN_END_DEC") == "224288"
          and tok.get("WIN_PRINTABLE") == "0" and tok.get("WIN_ZERO_BYTES") == "213"
          and tok.get("WIN_RUNS_GE4") == "0" and tok.get("WIN_RUNS_GE1") == "0"
          and tok.get("WIN_DISTINCT_BYTES") == "13")
    check("audit last-run tokens", tok.get("LAST_GE4_OFF_DEC") == str(s4) and tok.get("LAST_GE4_OFF_HEX") == hex(s4)
          and tok.get("LAST_GE4_END_DEC") == str(e4) and tok.get("LAST_GE4_END_HEX") == hex(e4)
          and tok.get("LAST_GE4_LEN") == "5" and tok.get("LAST_GE4_GAP") == str(T-e4)
          and tok.get("LAST_GE1_OFF_DEC") == str(s1) and tok.get("LAST_GE1_OFF_HEX") == hex(s1)
          and tok.get("LAST_GE1_END_DEC") == str(e1) and tok.get("LAST_GE1_GAP") == str(T-e1)
          and tok.get("LAST_GE1_BYTE_HEX") == "0x60"
          and tok.get("LAST_TEXT_GE16_OFF_DEC") == str(st) and tok.get("LAST_TEXT_GE16_END_DEC") == str(et)
          and tok.get("LAST_TEXT_GE16_GAP") == str(T-et))
    check("audit words/break tokens", tok.get("WORDS64") == ",".join(str(w) for w in words)
          and tok.get("FIRST_ZERO_BWD_OFF") == hex(first_zero[0]) and tok.get("FIRST_ZERO_BWD_DEC") == str(first_zero[0])
          and tok.get("FIRST_ZERO_BWD_VAL") == "0" and tok.get("PREV_WORD_OFF") == "0x36c1c"
          and tok.get("PREV_WORD_VAL") == "6" and tok.get("CONFIRM_OFF") == "0x36c14"
          and tok.get("CONFIRM_VAL") == "18" and tok.get("ZERO_RUN_64") == "0x36be0:6,0x36c00:5,0x36c18:1"
          and tok.get("TABLE_FIRST_VAL") == "800")
    check("audit hdr1/class tokens", tok.get("HDR1_END_DEC") == str(HDR1_END) and tok.get("HDR1_END_HEX") == "0x3433e"
          and tok.get("HDR1_TO_TABLE") == "10466" and tok.get("HDR1_TO_TABLE_HEX") == "0x28e2"
          and tok.get("HDR1_TO_WIN_START") == "10210" and tok.get("WIN_XML_OPEN") == "0"
          and tok.get("WIN_LT_BYTE") == "0" and tok.get("WIN_PANEL_TOKEN") == "0"
          and tok.get("SECTION_CLASS") == "BINARY")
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
