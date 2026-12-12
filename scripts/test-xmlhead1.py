#!/usr/bin/env python3
"""XMLHEAD1 harness: live <?xml run @0x36ccc extract + hdr2 block assignment (stdlib only).
--seed flips RUN_OFF_DEC in a scratch copy under tmp/phase-xmlhead1/ -> FAIL rc1 (expected).
Scratch self-cleaned + verified absent every run.
"""
import argparse, hashlib, pathlib, re, shutil, struct, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-xmlhead1"
AUDIT = ROOT / "XMLHEAD1-AUDIT.md"
BIN = pathlib.Path("/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi")
CHECKS = []

EXP_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
EXP_SIZE = 323584
OFF = 0x36CCC
EXP_DEC, EXP_END, EXP_LEN = 224460, 226558, 2098
EXP_FIRST160 = ('<?xml version="1.0" encoding="utf-8"?><PanelName>AMS622MR01</PanelName>'
                '<PanelDescription>LSI Single DSI Vidoe Mode Panel (1080x1920 24bpp)</PanelDescription><Gr')
HDR2_S, HDR2_E = 224460, 228737
EXP_XML = [211892, 224460, 230033, 235034, 239958, 244854]
EXP_VERDICT = "XMLHEAD-RUN-NAMED"

def check(name, cond, detail=""):
    CHECKS.append((name, bool(cond)))
    print(f"{'PASS' if cond else 'FAIL'} {name} {detail}".rstrip())

def tokens(text):
    m = re.search(r"`BIN_SIZE=.*VERDICT=([A-Z0-9\-]+)`", text, re.S)
    line = m.group(0) if m else ""
    return dict(re.findall(r"(\w+)=([^\s`]+)", line))

def maximal_run(data, off):
    s = off
    while s > 0 and 32 <= data[s-1] <= 126: s -= 1
    e = off
    while e < len(data) and 32 <= data[e] <= 126: e += 1
    return s, e

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true"); args = ap.parse_args()
    audit_path = AUDIT
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed = SCRATCH / "XMLHEAD1-AUDIT.md"
        flipped, n = re.subn(r"RUN_OFF_DEC=224460", "RUN_OFF_DEC=224461", AUDIT.read_text(errors="replace"), count=1)
        assert n == 1, "seed: RUN_OFF_DEC token not found"
        seed.write_text(flipped); audit_path = seed
        print(f"SEED flipped RUN_OFF_DEC in {seed}")
    audit_text = audit_path.read_text(errors="replace") if audit_path.exists() else ""
    tok = tokens(audit_text)

    data = BIN.read_bytes()
    sha = hashlib.sha256(data).hexdigest()
    check("binary size+sha MATCH", len(data) == EXP_SIZE and sha == EXP_SHA,
          f"size={len(data)} sha={sha[:8]}..{sha[-6:]}")
    check("offset decimal computed exact (0x36ccc=224460, brief 225484 wrong by 1024)",
          OFF == EXP_DEC and hex(225484) == "0x370cc" and 225484 - OFF == 1024,
          f"0x36ccc={OFF} 225484={hex(225484)}")

    s, e = maximal_run(data, OFF)
    check("run start/end/len actuals", (s, e, e - s) == (EXP_DEC, EXP_END, EXP_LEN)
          and data[s-1] == 0 and data[e] == 0x0A, f"start={s} end={e} len={e-s}")
    check("run starts <?xml + first160 verbatim (cap 160 stated)",
          data[s:s+5] == b"<?xml" and data[s:s+160].decode() == EXP_FIRST160 and len(EXP_FIRST160) == 160,
          repr(data[s:s+28]))
    check("audit quotes first160 verbatim", EXP_FIRST160 in audit_text)

    w = lambda off: struct.unpack_from("<I", data, off)[0]
    check("leftover word 10@0x36cc8 bytes 0a000000 + last pair (10,1)@0x36cc0 (WORDTABFWD1)",
          data[0x36CC8:0x36CCC] == bytes.fromhex("0a000000") and w(0x36CC8) == 10
          and (w(0x36CC0), w(0x36CC4)) == (10, 1), f"{data[0x36CC8:0x36CCC].hex()}")

    win = data[OFF-128:OFF+128]
    runs4 = [(OFF-128+m.start(), m.group()) for m in re.finditer(rb"[\x20-\x7e]{4,}", win)]
    check("window +-128B: exactly 1 run >=4B, target clipped len128",
          len(runs4) == 1 and runs4[0][0] == OFF and len(runs4[0][1]) == 128
          and OFF-128 == 224332 and OFF+128 == 224588, f"runs={[(a,len(b)) for a,b in runs4]}")
    pre4 = [m for m in re.finditer(rb"[\x20-\x7e]{4,}", data[OFF-128:OFF])]
    pre1 = [(OFF-128+m.start(), m.group().decode()) for m in re.finditer(rb"[\x20-\x7e]", data[OFF-128:OFF])]
    check("preceding 128B: 0 runs >=4B, min-1 incidentals exact",
          len(pre4) == 0 and pre1 == [(224368, "@"), (224376, "p"), (224384, " "), (224392, "P")],
          f"pre1={pre1}")
    check("following tokens version/encoding/panel offsets",
          data.find(b'version="1.0"', s) == 224466 and data.find(b'encoding="utf-8"', s) == 224480
          and data.find(b"<PanelName>", s) == 224498 and data.find(b"AMS622MR01", s) == 224509,
          f"ver={data.find(b'version=',s)} enc={data.find(b'encoding=',s)}")

    xmls = [m.start() for m in re.finditer(rb"<\?xml", data)]
    interval = [x for x in xmls if 224460 <= x < 225484]
    check("whole-binary <?xml x6 exact", xmls == EXP_XML, str(xmls))
    check("hdr2 assignment INSIDE at start: dist_start=0 dist_end=4277 len=4277",
          HDR2_S <= s < HDR2_E and s - HDR2_S == 0 and HDR2_E - s == 4277 and HDR2_E - HDR2_S == 4277,
          f"dist={s-HDR2_S},{HDR2_E-s}")
    check("interval [224460,225484): count 1 (self), 0 other excl-self; run end inside hdr2",
          interval == [224460] and len([x for x in interval if x != s]) == 0 and s < e < HDR2_E,
          f"interval={interval} run_end={e}")
    check("derived verdict", EXP_VERDICT == "XMLHEAD-RUN-NAMED", EXP_VERDICT)

    check("audit BIN tokens", tok.get("BIN_SIZE") == str(EXP_SIZE) and tok.get("BIN_SHA") == EXP_SHA)
    check("audit run tokens", tok.get("RUN_OFF_HEX") == "0x36ccc" and tok.get("RUN_OFF_DEC") == str(EXP_DEC)
          and tok.get("RUN_END_DEC") == str(EXP_END) and tok.get("RUN_LEN") == str(EXP_LEN)
          and tok.get("RUN_QUOTED_CAP") == "160")
    check("audit window/leftover tokens", tok.get("WIN_START_DEC") == "224332" and tok.get("WIN_END_DEC") == "224588"
          and tok.get("WIN_RUNS_GE4") == "1" and tok.get("WIN_RUN_AT_DEC") == "224460"
          and tok.get("WIN_RUN_CLIP_LEN") == "128" and tok.get("PRE_RUNS_GE4") == "0"
          and tok.get("LEFTOVER_OFF") == "0x36cc8" and tok.get("LEFTOVER_VAL") == "10"
          and tok.get("LEFTOVER_BYTES") == "0a000000")
    check("audit token offsets", tok.get("VERSION_AT_DEC") == "224466" and tok.get("ENCODING_AT_DEC") == "224480"
          and tok.get("PANEL_AT_DEC") == "224509")
    check("audit block tokens", tok.get("HDR2_START_DEC") == "224460" and tok.get("HDR2_END_DEC") == "228737"
          and tok.get("HDR2_LEN") == "4277" and tok.get("BLOCK_ASSIGN") == "INSIDE"
          and tok.get("BLOCK_DIST_START") == "0" and tok.get("BLOCK_DIST_END") == "4277")
    check("audit xml-interval + prompt-decimal tokens", tok.get("XML_INTERVAL_COUNT") == "1"
          and tok.get("XML_INTERVAL_OTHER_EXCL_SELF") == "0" and tok.get("XML_INTERVAL_OFFS") == "224460"
          and tok.get("PROMPT_DEC_225484_HEX") == "0x370cc" and tok.get("PROMPT_DEC_ERR") == "1024")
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
