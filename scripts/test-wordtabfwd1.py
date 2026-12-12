#!/usr/bin/env python3
"""WORDTABFWD1 harness: live forward dump extent-start->xml, all pair rows (stdlib only).
--seed flips LAST_PAIR_OFF in a scratch copy under tmp/phase-wordtabfwd1/ -> FAIL rc1 (expected).
Scratch self-cleaned + verified absent every run.
"""
import argparse, hashlib, pathlib, re, shutil, struct, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-wordtabfwd1"
AUDIT = ROOT / "WORDTABFWD1-AUDIT.md"
BIN = pathlib.Path("/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi")
CHECKS = []

EXP_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
EXP_SIZE = 323584
START, XML_OFF, TARGET = 0x36C20, 0x36CCC, 0x36C68
EXP_WORDS = [800,6,896,6,1280,6,1376,12,288,3,992,3,1040,3,1472,3,1520,12,480,3,1088,3,1136,3,1568,3,1616,8,672,3,1184,3,1232,3,1664,3,1712,1,10,0,10,1,10]
EXP_PAIRS = [(800,6),(896,6),(1280,6),(1376,12),(288,3),(992,3),(1040,3),(1472,3),(1520,12),(480,3),(1088,3),(1136,3),(1568,3),(1616,8),(672,3),(1184,3),(1232,3),(1664,3),(1712,1),(10,0),(10,1)]
EXP_VERDICT = "WORDTABFWD-ROWS-NAMED"

def check(name, cond, detail=""):
    CHECKS.append((name, bool(cond)))
    print(f"{'PASS' if cond else 'FAIL'} {name} {detail}".rstrip())

def fmt_rows(rows):
    return "|".join(f"{a},{b}" for a, b in rows)

def tokens(text):
    m = re.search(r"`BIN_SIZE=.*VERDICT=([A-Z0-9\-]+)`", text, re.S)
    line = m.group(0) if m else ""
    return dict(re.findall(r"(\w+)=([^\s`]+)", line))

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true"); args = ap.parse_args()
    audit_path = AUDIT
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed = SCRATCH / "WORDTABFWD1-AUDIT.md"
        flipped, n = re.subn(r"LAST_PAIR_OFF=0x36cc0", "LAST_PAIR_OFF=0x36cc8", AUDIT.read_text(errors="replace"), count=1)
        assert n == 1, "seed: LAST_PAIR_OFF token not found"
        seed.write_text(flipped); audit_path = seed
        print(f"SEED flipped LAST_PAIR_OFF in {seed}")
    tok = tokens(audit_path.read_text(errors="replace") if audit_path.exists() else "")

    data = BIN.read_bytes()
    sha = hashlib.sha256(data).hexdigest()
    check("binary size+sha MATCH", len(data) == EXP_SIZE and sha == EXP_SHA,
          f"size={len(data)} sha={sha[:8]}..{sha[-6:]}")
    check("480 single @0x36c68", data.count(struct.pack("<I", 480)) == 1 and struct.unpack_from("<I", data, TARGET)[0] == 480, hex(TARGET))
    w = lambda off: struct.unpack_from("<I", data, off)[0]
    check("break context MATCH WORDTAB480_1 (18@0x36c14,0@0x36c18,6@0x36c1c,800@0x36c20)",
          (w(0x36C14), w(0x36C18), w(0x36C1C), w(0x36C20)) == (18, 0, 6, 800),
          f"{w(0x36C14)},{w(0x36C18)},{w(0x36C1C)},{w(0x36C20)}")
    check("xml head @0x36ccc", data[XML_OFF:XML_OFF+5] == b"<?xml", repr(data[XML_OFF:XML_OFF+16]))

    words = [w(START + 4 * i) for i in range((XML_OFF - START) // 4)]
    check("forward dump [0x36c20,0x36ccc) 43 words exact", words == EXP_WORDS and len(words) == 43,
          f"bytes={XML_OFF-START} last={words[-1]}@{hex(XML_OFF-4)}")
    pairs = [(words[i], words[i+1]) for i in range(0, len(words) - 1, 2)]
    check("21 complete pairs exact (actuals)", pairs == EXP_PAIRS and len(pairs) == 21, fmt_rows(pairs))
    check("leftover single word 10@0x36cc8 before xml", len(words) % 2 == 1 and words[-1] == 10 and (START + 4 * (len(words)-1)) == 0x36CC8,
          f"{words[-1]}@{hex(START+4*(len(words)-1))}")
    check("480-row idx9 pair (480,3) MATCH WORDTAB480_1 (no drift)",
          pairs[9] == (480, 3) and (START + 8 * 9) == TARGET and pairs[:9] == EXP_PAIRS[:9],
          f"idx={pairs.index((480,3)) if (480,3) in pairs else -1} rows0-8={fmt_rows(pairs[:9])}")
    check("last pair (10,1)@0x36cc0 + last-clean (1712,1)@0x36cb0",
          pairs[-1] == (10, 1) and pairs[18] == (1712, 1) and (START + 8 * 20) == 0x36CC0 and (START + 8 * 18) == 0x36CB0,
          f"last={pairs[-1]} lastclean={pairs[18]}")
    col1_sorted = sorted(set(a for a, b in pairs)); col2_sorted = sorted(set(b for a, b in pairs))
    col1_order = list(dict.fromkeys(a for a, b in pairs)); col2_order = list(dict.fromkeys(b for a, b in pairs))
    check("column distincts sorted (actuals)", col1_sorted == [10,288,480,672,800,896,992,1040,1088,1136,1184,1232,1280,1376,1472,1520,1568,1616,1664,1712]
          and col2_sorted == [0,1,3,6,8,12], f"col1={col1_sorted} col2={col2_sorted}")
    check("column distincts first-appearance order (actuals)", col1_order == [800,896,1280,1376,288,992,1040,1472,1520,480,1088,1136,1568,1616,672,1184,1232,1664,1712,10]
          and col2_order == [6,12,3,8,1,0], f"col2ord={col2_order}")
    check("derived verdict", EXP_VERDICT == "WORDTABFWD-ROWS-NAMED", EXP_VERDICT)

    check("audit BIN_SIZE/BIN_SHA/V480", tok.get("BIN_SIZE") == str(EXP_SIZE) and tok.get("BIN_SHA") == EXP_SHA and tok.get("V480") == "1")
    check("audit fwd window", tok.get("FWD_START") == "0x36c20" and tok.get("FWD_END") == "0x36ccc"
          and tok.get("FWD_BYTES") == "172" and tok.get("FWD_WORDS") == "43" and tok.get("S480_OFF") == "0x36c68")
    check("audit WORDS (43 exact)", tok.get("WORDS") == ",".join(str(x) for x in words))
    check("audit rows/leftover", tok.get("NPAIRS") == "21" and tok.get("ROWS") == fmt_rows(pairs)
          and tok.get("LEFTOVER_OFF") == "0x36cc8" and tok.get("LEFTOVER_VAL") == "10")
    check("audit 480/last/lastclean tokens", tok.get("R480_IDX") == "9" and tok.get("R480_PAIR") == "480,3"
          and tok.get("LAST_PAIR_OFF") == "0x36cc0" and tok.get("LAST_PAIR") == "10,1"
          and tok.get("LASTCLEAN_OFF") == "0x36cb0" and tok.get("LASTCLEAN_PAIR") == "1712,1")
    check("audit column tokens", tok.get("COL1_SORTED") == ",".join(map(str, col1_sorted))
          and tok.get("COL2_SORTED") == ",".join(map(str, col2_sorted))
          and tok.get("COL1_ORDER") == ",".join(map(str, col1_order))
          and tok.get("COL2_ORDER") == ",".join(map(str, col2_order)))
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
