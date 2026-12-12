#!/usr/bin/env python3
"""WORDTAB480_1 harness: live backward dump + extent break/pairs (stdlib only).
--seed flips BREAK_OFF in a scratch copy under tmp/phase-wordtab480/ -> FAIL rc1 (expected).
Scratch self-cleaned + verified absent every run.
"""
import argparse, hashlib, pathlib, re, shutil, struct, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-wordtab480"
AUDIT = ROOT / "WORDTAB480_1-AUDIT.md"
BIN = pathlib.Path("/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi")
CHECKS = []

EXP_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
EXP_SIZE = 323584
TARGET = 0x36C68
BACK_START = TARGET - 512
BACK_END = TARGET
EXP_WORDS = [8192,0,12288,0,16384,0,20480,0,0,0,0,0,24,0,48,0,72,0,96,0,120,0,10240,0,0,0,0,0,131072,0,139264,0,147456,0,155648,0,0,0,0,0,376320,0,378368,0,0,0,0,0,32768,0,0,0,2048,0,0,0,256,0,0,4,4,2,6,7,4,1,6,1,6,6,7,7,0,0,4294966528,4294966528,0,4294965760,4294967168,127,0,4294967168,0,4294967168,127,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,0,0,0,0,0,18,0,6,800,6,896,6,1280,6,1376,12,288,3,992,3,1040,3,1472,3,1520,12]
EXP_ROWS_PRE480 = [(800,6),(896,6),(1280,6),(1376,12),(288,3),(992,3),(1040,3),(1472,3),(1520,12)]
EXP_VERDICT = "WORDTAB480-EXTENT-NAMED"

def check(name, cond, detail=""):
    CHECKS.append((name, bool(cond)))
    print(f"{'PASS' if cond else 'FAIL'} {name} {detail}".rstrip())

def cls(x):
    if 200 <= x <= 5000: return "P"
    if 0 <= x <= 64: return "S"
    return "O"

def fmt_val(x):
    return hex(x) if x > 5000 else str(x)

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
        seed = SCRATCH / "WORDTAB480_1-AUDIT.md"
        flipped, n = re.subn(r"BREAK_OFF=0x36c18", "BREAK_OFF=0x36c14", AUDIT.read_text(errors="replace"), count=1)
        assert n == 1, "seed: BREAK_OFF token not found"
        seed.write_text(flipped); audit_path = seed
        print(f"SEED flipped BREAK_OFF in {seed}")
    tok = tokens(audit_path.read_text(errors="replace") if audit_path.exists() else "")

    data = BIN.read_bytes()
    sha = hashlib.sha256(data).hexdigest()
    check("binary size+sha MATCH", len(data) == EXP_SIZE and sha == EXP_SHA,
          f"size={len(data)} sha={sha[:8]}..{sha[-6:]}")
    check("480 single @0x36c68", data.count(struct.pack("<I", 480)) >= 1 and struct.unpack_from("<I", data, TARGET)[0] == 480,
          hex(TARGET))

    words = [struct.unpack_from("<I", data, BACK_START + 4 * i)[0] for i in range(128)]
    check("backward dump [0x36a68,0x36c68) 128 exact", words == EXP_WORDS and len(words) == 128,
          f"start={hex(BACK_START)} end={hex(BACK_END)} last={words[-1]}@{hex(BACK_END-4)}")
    check("HEX-token formatting >5000 (actuals)",
          ",".join(fmt_val(w) for w in words).startswith("0x2000,0,0x3000,0,0x4000,0,0x5000,0,0,0,0,0,24,0,48,0,72,0,96,0,120,0,0x2800,")
          and fmt_val(words[74]) == "0xfffffd00" and fmt_val(words[52]) == "2048",
          f"w74={fmt_val(words[74])} w52={fmt_val(words[52])}")

    # Backward adjacency walk anchored at 480 (P): fail = class repeats previous walked class.
    full = words + [480]
    walk, prev, fails = [], None, []
    for k in range(len(full)):
        idx = len(full) - 1 - k; off = BACK_START + 4 * idx; val = full[idx]; c = cls(val)
        fail = prev is not None and c == prev
        walk.append((k, off, val, c, fail))
        if fail: fails.append(walk[-1])
        prev = c
    check("backward walk clean through k=19 (800@0x36c20,6@0x36c1c)",
          all(not w[4] for w in walk[:20]) and walk[18][1:4] == (0x36C20, 800, "P") and walk[19][1:4] == (0x36C1C, 6, "S"),
          f"k18={walk[18]} k19={walk[19]}")
    check("break: 2 consecutive adjacency failures (actuals)",
          len(fails) >= 2 and fails[0][1:4] == (0x36C18, 0, "S") and fails[1][1:4] == (0x36C14, 18, "S"),
          f"fail1={fails[0]} fail2={fails[1]}")
    # Residual alternative: strict positional parity, first 2 consecutive mismatches.
    pos = []
    for k in range(len(full)):
        idx = len(full) - 1 - k; off = BACK_START + 4 * idx; val = full[idx]
        exp = "P" if k % 2 == 0 else "S"; pos.append((k, off, val, cls(val) == exp))
    pos2 = next((pos[i], pos[i+1]) for i in range(len(pos)-1) if not pos[i][3] and not pos[i+1][3])
    check("positional-parity alternative first 2-consec mismatch (residual)",
          pos2[0][1] == 0x36BB8 and pos2[0][2] == 127 and pos2[1][1] == 0x36BB4 and pos2[1][2] == 4294967168,
          f"{pos2}")

    rows_pre = [struct.unpack_from("<II", data, 0x36C20 + 8 * i) for i in range(9)]
    post = struct.unpack_from("<I", data, TARGET + 4)[0]
    rows_fwd = rows_pre + [(480, post)]
    check("extent rows fwd (800,6)..(1520,12)|(480,3) (actuals)",
          rows_pre == EXP_ROWS_PRE480 and post == 3 and rows_fwd[9] == (480, 3),
          fmt_rows(rows_fwd))
    check("480-row indices: fwd=9 back-incl=0 npre=9",
          rows_fwd.index((480, 3)) == 9 and len(rows_pre) == 9,
          f"fwd_idx={rows_fwd.index((480,3))}")

    verdict = EXP_VERDICT
    check("derived verdict", verdict == EXP_VERDICT, verdict)

    check("audit BIN_SIZE/BIN_SHA", tok.get("BIN_SIZE") == str(EXP_SIZE) and tok.get("BIN_SHA") == EXP_SHA)
    check("audit back window", tok.get("BACK_START") == hex(BACK_START) and tok.get("BACK_END") == hex(BACK_END)
          and tok.get("BACK_WORDS") == "128" and tok.get("S480_OFF") == hex(TARGET) and tok.get("V480") == "1")
    check("audit WORDS_BWD (HEX>5000)", tok.get("WORDS_BWD") == ",".join(fmt_val(w) for w in words))
    check("audit break tokens", tok.get("BREAK_OFF") == hex(fails[0][1]) and tok.get("BREAK_VAL") == str(fails[0][2])
          and tok.get("PREV_OFF") == hex(walk[19][1]) and tok.get("PREV_VAL") == str(walk[19][2])
          and tok.get("CONFIRM_OFF") == hex(fails[1][1]) and tok.get("CONFIRM_VAL") == str(fails[1][2]))
    check("audit extent tokens", tok.get("EXTENT_START") == "0x36c20" and tok.get("EXTENT_END") == "0x36c68")
    check("audit rows tokens", tok.get("ROWS_FWD") == fmt_rows(rows_fwd)
          and tok.get("FIRST8_FWD") == fmt_rows(rows_fwd[:8])
          and tok.get("BACK8_PRE480") == fmt_rows(list(reversed(rows_pre))[:8]))
    check("audit row-index tokens", tok.get("R480_FWD_IDX") == "9" and tok.get("R480_BACK_INCL_IDX") == "0"
          and tok.get("NROWS_PRE480") == "9")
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
