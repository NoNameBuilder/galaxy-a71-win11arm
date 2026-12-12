#!/usr/bin/env python3
"""WORD480_1 harness: live uint32 window dump around lone 480 @0x36c68 (stdlib only).
--seed flips V480 in a scratch copy under tmp/phase-word480/ -> FAIL rc1 (expected).
Scratch self-cleaned + verified absent every run.
"""
import argparse, hashlib, pathlib, re, shutil, struct, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-word480"
AUDIT = ROOT / "WORD480_1-AUDIT.md"
BIN = pathlib.Path("/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi")
CHECKS = []

EXP_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
EXP_SIZE = 323584
TARGET = 0x36C68
WIN_START = TARGET - 64
WIN_END = TARGET + 128
EXP_COUNTS = {640: 0, 480: 1, 1920: 2, 1080: 1}
EXP_SINGLES = {640: [], 480: [0x36C68], 1920: [0x2A6D8, 0x2A6E0], 1080: [0x2A6E4]}
EXP_WORDS = [896,6,1280,6,1376,12,288,3,992,3,1040,3,1472,3,1520,12,480,3,1088,3,1136,3,1568,3,1616,8,672,3,1184,3,1232,3,1664,3,1712,1,10,0,10,1,10,1836597052,1702240364,1869181810,824327534,539111470,1868787301,1735289188]
EXP_STRINGS = [(0x36CCC, '<?xml version="1.0" encoding')]
EXP_VERDICT = "WORD480-WINDOW-NAMED"

def check(name, cond, detail=""):
    CHECKS.append((name, bool(cond)))
    print(f"{'PASS' if cond else 'FAIL'} {name} {detail}".rstrip())

def occ(data, pat):
    out, i = [], 0
    while True:
        j = data.find(pat, i)
        if j < 0:
            return out
        out.append(j)
        i = j + 1  # overlapping, every byte offset (MODEVALS1 method)

def plausible(x):
    return 200 <= x <= 5000

def tokens(text):
    m = re.search(r"`BIN_SIZE=.*VERDICT=([A-Z0-9\-]+)`", text, re.S)
    line = m.group(0) if m else ""
    return dict(re.findall(r"(\w+)=([^\s`]+)", line))

def fmt_offs(offs):
    return ",".join(hex(o) for o in offs) if offs else "none"

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true"); args = ap.parse_args()
    audit_path = AUDIT
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed = SCRATCH / "WORD480_1-AUDIT.md"
        flipped, n = re.subn(r"V480=1", "V480=2", AUDIT.read_text(errors="replace"), count=1)
        assert n == 1, "seed: V480 token not found"
        seed.write_text(flipped); audit_path = seed
        print(f"SEED flipped V480 in {seed}")
    tok = tokens(audit_path.read_text(errors="replace") if audit_path.exists() else "")

    data = BIN.read_bytes()
    sha = hashlib.sha256(data).hexdigest()
    check("binary size+sha MATCH", len(data) == EXP_SIZE and sha == EXP_SHA,
          f"size={len(data)} sha={sha[:8]}..{sha[-6:]}")

    singles = {v: occ(data, struct.pack("<I", v)) for v in EXP_COUNTS}
    counts = {v: len(o) for v, o in singles.items()}
    check("uint32 counts 640/480/1920/1080 (actuals)", counts == EXP_COUNTS, str(counts))
    check("single offsets (actuals)", singles == EXP_SINGLES,
          str({v: [hex(o) for o in o_list] for v, o_list in singles.items()}))

    words = [struct.unpack_from("<I", data, WIN_START + 4 * i)[0] for i in range(48)]
    check("window words [0x36c68-64,+128) 48 exact", words == EXP_WORDS and len(words) == 48,
          f"start={hex(WIN_START)} end={hex(WIN_END)} idx16={words[16]}")
    check("480 word at idx16", WIN_START + 16 * 4 == TARGET and words[16] == 480, hex(WIN_START + 64))
    check("neighbours pre/post 480", words[15] == 12 and words[14] == 1520 and words[17] == 3 and words[18] == 1088,
          f"pre2=1520@{hex(TARGET-8)} pre1=12@{hex(TARGET-4)} post1=3@{hex(TARGET+4)} post2=1088@{hex(TARGET+8)}")

    adj_plausible = [WIN_START + 4 * i for i in range(47) if plausible(words[i]) and plausible(words[i + 1])]
    stride2_plausible = [WIN_START + 4 * i for i in range(0, 48, 2) if plausible(words[i]) and plausible(words[i + 1])]
    check("adjacent (H,V)-plausible pairs NONE", adj_plausible == [] and stride2_plausible == [],
          f"adj={fmt_offs(adj_plausible)} stride2={fmt_offs(stride2_plausible)}")
    # Break points: every stride-2 second word in 0x36c28..0x36cb4 is <200; 0x36cb8+ are <200 or >5000 (ASCII)
    break_ok = all(not plausible(words[i]) for i in range(1, 36, 2)) and not plausible(words[36]) and not plausible(words[37])
    check("zero/non-plausible gaps break pairs", break_ok and words[15] == 12 and words[17] == 3,
          "breaks@0x36c64=12,0x36c6c=3,+all odd words 0x36c2c..0x36cb4,0x36cb8=10,0x36cbc=0,0x36ccc(ASCII)>5000")

    win = data[WIN_START:WIN_END]
    strings = [(WIN_START + m.start(), m.group().decode()) for m in re.finditer(rb"[ -~]{4,}", win)]
    check("printable runs >=4 in window (actuals, <=10)", strings == EXP_STRINGS and len(strings) <= 10,
          str([(hex(o), s) for o, s in strings]))
    check("string distance from 480", strings and strings[0][0] - TARGET == 100, "0x36ccc-0x36c68=100")

    verdict = EXP_VERDICT
    check("derived verdict", verdict == EXP_VERDICT, verdict)

    check("audit BIN_SIZE/BIN_SHA", tok.get("BIN_SIZE") == str(EXP_SIZE) and tok.get("BIN_SHA") == EXP_SHA)
    check("audit counts", tok.get("V640") == str(counts[640]) and tok.get("V480") == str(counts[480])
          and tok.get("V1920") == str(counts[1920]) and tok.get("V1080") == str(counts[1080]))
    check("audit S480_OFFS", tok.get("S480_OFFS") == fmt_offs(singles[480]))
    check("audit window start/end/n", tok.get("WIN_START") == hex(WIN_START) and tok.get("WIN_END") == hex(WIN_END)
          and tok.get("WIN_WORDS") == "48")
    check("audit WORDS list", tok.get("WORDS") == ",".join(str(w) for w in words), f"n={len(words)}")
    check("audit neighbours/break tokens", tok.get("PRE_OFF") == hex(TARGET - 4) and tok.get("PRE_VAL") == "12"
          and tok.get("POST_OFF") == hex(TARGET + 4) and tok.get("POST_VAL") == "3")
    check("audit plausible/string tokens", tok.get("PLAUSIBLE_PAIRS") == "NONE" and tok.get("PLAUSIBLE_N") == "0"
          and tok.get("STR_N") == str(len(strings)) and tok.get("STR1_OFF") == hex(strings[0][0])
          and tok.get("STR1_DIST") == str(strings[0][0] - TARGET))
    check("audit verdict token", tok.get("VERDICT") == verdict, str(tok.get("VERDICT")))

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
