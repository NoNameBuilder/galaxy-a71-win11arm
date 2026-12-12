#!/usr/bin/env python3
"""PAIRTABLE1 harness: live uint32-LE re-scan re-asserts PAIRTABLE1-AUDIT.md (stdlib only).
--seed flips PAIR_COUNT in a scratch copy under tmp/phase-pairtable1/ -> FAIL rc1 (expected).
Scratch self-cleaned + verified absent every run.
"""
import argparse, hashlib, pathlib, re, shutil, struct, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-pairtable1"
AUDIT = ROOT / "PAIRTABLE1-AUDIT.md"
BIN = pathlib.Path("/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi")
CHECKS = []

EXP_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
EXP_SIZE = 323584
TOP_OFF = 0x2A6B0
EXP_TOP_WORDS = [9312, 0, 9432, 0, 4096, 2160, 3840, 2160, 2560, 1440, 1920, 1280, 1920, 1080, 1280, 720]
TABLE_START = 0x2A6C0
EXP_BREAK = 0x2A6F0
EXP_BREAK_WORDS = [1886611780, 1148805484]
EXP_PAIRS = [(4096, 2160), (3840, 2160), (2560, 1440), (1920, 1280), (1920, 1080), (1280, 720)]
EXP_STRINGS = [(0x2A69E, b"cc,#"),
               (0x2A6F0, b"DisplayDxe: Failed to Close event UI_Active"),
               (0x2A71D, b"DisplayDxe: Failed ")]
EXP_VERDICT = "PAIRTABLE-EXTRACTED"

def check(name, cond, detail=""):
    CHECKS.append((name, bool(cond)))
    print(f"{'PASS' if cond else 'FAIL'} {name} {detail}".rstrip())

def word(data, off):
    return struct.unpack_from("<I", data, off)[0]

def derive(data):
    # break: first offset >= TABLE_START with two consecutive words outside 240..5000
    off = TABLE_START
    while off < TOP_OFF + 256:
        if not (240 <= word(data, off) <= 5000) and not (240 <= word(data, off + 4) <= 5000):
            break
        off += 4
    table_words = [word(data, TABLE_START + 4 * i) for i in range((off - TABLE_START) // 4)]
    pairs = [(table_words[i], table_words[i + 1]) for i in range(0, len(table_words), 2)]
    lo, hi = TABLE_START - 64, off + 64
    runs = [(lo + m.start(), m.group()) for m in re.finditer(rb"[\x20-\x7e]{4,}", data[lo:hi])]
    return off, pairs, runs

def tokens(text):
    m = re.search(r"`BIN_SIZE=.*VERDICT=([A-Z\-]+)`", text, re.S)
    line = m.group(0) if m else ""
    return dict(re.findall(r"(\w+)=([^\s`]+)", line))

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true"); args = ap.parse_args()
    audit_path = AUDIT
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed = SCRATCH / "PAIRTABLE1-AUDIT.md"
        flipped, n = re.subn(r"PAIR_COUNT=\d+", "PAIR_COUNT=7", AUDIT.read_text(errors="replace"), count=1)
        assert n == 1, "seed: PAIR_COUNT token not found"
        seed.write_text(flipped); audit_path = seed
        print(f"SEED flipped PAIR_COUNT in {seed}")
    tok = tokens(audit_path.read_text(errors="replace") if audit_path.exists() else "")

    data = BIN.read_bytes()
    sha = hashlib.sha256(data).hexdigest()
    check("binary size+sha MATCH", len(data) == EXP_SIZE and sha == EXP_SHA, f"size={len(data)} sha={sha[:8]}..{sha[-6:]}")
    top = [word(data, TOP_OFF + 4 * i) for i in range(16)]
    check("top words @0x2a6b0", top == EXP_TOP_WORDS, str(top))
    brk, pairs, runs = derive(data)
    check("break offset (2 consec outside 240..5000 from 0x2a6c0)", brk == EXP_BREAK, hex(brk))
    check("break words", [word(data, brk), word(data, brk + 4)] == EXP_BREAK_WORDS)
    check("pair list/count (actuals)", pairs == EXP_PAIRS and len(pairs) == 6, str(pairs))
    check("no (1080,2400) pair", (1080, 2400) not in pairs)
    check("no (4096,1080) pair", (4096, 1080) not in pairs)
    check("strings adjacency +-64B start/end union", runs == EXP_STRINGS, str(runs))
    verdict = EXP_VERDICT if (brk == EXP_BREAK and pairs == EXP_PAIRS) else "PAIRTABLE-PARTIAL"
    check("derived verdict", verdict == EXP_VERDICT, verdict)

    check("audit BIN_SIZE/BIN_SHA", tok.get("BIN_SIZE") == str(EXP_SIZE) and tok.get("BIN_SHA") == EXP_SHA)
    check("audit TABLE_START/TABLE_END/BREAK_OFF", tok.get("TABLE_START") == hex(TABLE_START)
          and tok.get("TABLE_END") == hex(brk) and tok.get("BREAK_OFF") == hex(brk))
    check("audit BREAK_WORDS", tok.get("BREAK_WORDS") == ",".join(str(w) for w in EXP_BREAK_WORDS))
    check("audit PAIR_COUNT/PAIRS", tok.get("PAIR_COUNT") == str(len(pairs))
          and tok.get("PAIRS") == ",".join(f"{h}x{v}" for h, v in pairs))
    check("audit HAS_1080X2400/HAS_4096X1080", tok.get("HAS_1080X2400") == "N" and tok.get("HAS_4096X1080") == "N")
    check("audit TOP_WORDS", tok.get("TOP_WORDS") == ",".join(str(w) for w in top))
    check("audit STR_ADJ_COUNT", tok.get("STR_ADJ_COUNT") == str(len(runs)))
    check("audit VERDICT", tok.get("VERDICT") == verdict, str(tok.get("VERDICT")))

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
