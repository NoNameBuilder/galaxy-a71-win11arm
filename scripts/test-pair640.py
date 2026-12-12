#!/usr/bin/env python3
"""PAIR640_1 harness: live uint32-LE re-scan re-asserts PAIR640_1-AUDIT.md (stdlib only).
--seed flips P640_480 in a scratch copy under tmp/phase-pair640/ -> FAIL rc1 (expected).
Scratch self-cleaned + verified absent every run.
"""
import argparse, hashlib, pathlib, re, shutil, struct, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-pair640"
AUDIT = ROOT / "PAIR640_1-AUDIT.md"
BIN = pathlib.Path("/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi")
CHECKS = []

EXP_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
EXP_SIZE = 323584
CAP = 20
TABLE_START = 0x2A6C0
TABLE_END = 0x2A6F0
EXP_TABLE_PAIRS = [(4096, 2160), (3840, 2160), (2560, 1440), (1920, 1280), (1920, 1080), (1280, 720)]
EXP_COUNTS = {640: 0, 480: 1, 1920: 2, 1080: 1}
EXP_SINGLES = {640: [], 480: [0x36C68], 1920: [0x2A6D8, 0x2A6E0], 1080: [0x2A6E4]}
EXP_PAIRS = {(640, 480): [], (480, 640): [], (1080, 1920): [], (1920, 1080): [0x2A6E0]}
EXP_VERDICT = "PAIR640-ONLY-TABLE"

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

def in_table(off):
    return TABLE_START <= off < TABLE_END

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
        seed = SCRATCH / "PAIR640_1-AUDIT.md"
        flipped, n = re.subn(r"P640_480=0", "P640_480=1", AUDIT.read_text(errors="replace"), count=1)
        assert n == 1, "seed: P640_480 token not found"
        seed.write_text(flipped); audit_path = seed
        print(f"SEED flipped P640_480 in {seed}")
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

    pairs = {p: occ(data, struct.pack("<II", *p)) for p in EXP_PAIRS}
    check("adjacent pair offsets (actuals)", pairs == EXP_PAIRS,
          str({p: [hex(o) for o in o_list] for p, o_list in pairs.items()}))
    check("pair/single lists within cap20, shown complete", all(len(x) <= CAP for x in list(pairs.values()) + list(singles.values())))

    # Control: PAIRTABLE1 pair list read live from table proper [0x2a6c0,0x2a6f0)
    words = [struct.unpack_from("<I", data, TABLE_START + 4 * i)[0] for i in range((TABLE_END - TABLE_START) // 4)]
    table_pairs = [(words[i], words[i + 1]) for i in range(0, len(words), 2)]
    check("control table pairs MATCH PAIRTABLE1", table_pairs == EXP_TABLE_PAIRS, str(table_pairs))
    check("control (1920,1080) offset 0x2a6e0 in table", pairs[(1920, 1080)] == [0x2A6E0]
          and table_pairs[4] == (1920, 1080) and TABLE_START + 8 * 4 == 0x2A6E0 and in_table(0x2A6E0),
          f"off={fmt_offs(pairs[(1920, 1080)])} membership=Y")
    check("targeted pairs absent from table+file", not pairs[(640, 480)] and not pairs[(480, 640)]
          and not pairs[(1080, 1920)] and (640, 480) not in table_pairs and (1080, 1920) not in table_pairs)

    targeted = pairs[(640, 480)] + pairs[(480, 640)] + pairs[(1080, 1920)]
    verdict = "PAIR640-PAIRS-NAMED" if targeted else EXP_VERDICT
    check("derived verdict", verdict == EXP_VERDICT, verdict)

    check("audit BIN_SIZE/BIN_SHA", tok.get("BIN_SIZE") == str(EXP_SIZE) and tok.get("BIN_SHA") == EXP_SHA)
    check("audit counts V640/V480/V1920/V1080", tok.get("V640") == str(counts[640])
          and tok.get("V480") == str(counts[480]) and tok.get("V1920") == str(counts[1920])
          and tok.get("V1080") == str(counts[1080]))
    check("audit single offsets", tok.get("S640_OFFS") == fmt_offs(singles[640])
          and tok.get("S480_OFFS") == fmt_offs(singles[480])
          and tok.get("S1920_OFFS") == fmt_offs(singles[1920])
          and tok.get("S1080_OFFS") == fmt_offs(singles[1080]))
    check("audit pair counts", tok.get("P640_480") == str(len(pairs[(640, 480)]))
          and tok.get("P480_640") == str(len(pairs[(480, 640)]))
          and tok.get("P1080_1920") == str(len(pairs[(1080, 1920)]))
          and tok.get("P1920_1080") == str(len(pairs[(1920, 1080)])))
    check("audit pair offsets", tok.get("OFF640_480") == fmt_offs(pairs[(640, 480)])
          and tok.get("OFF480_640") == fmt_offs(pairs[(480, 640)])
          and tok.get("OFF1080_1920") == fmt_offs(pairs[(1080, 1920)])
          and tok.get("OFF1920_1080") == fmt_offs(pairs[(1920, 1080)]))
    check("audit control/table/verdict", tok.get("CTRL_OFF") == hex(0x2A6E0) and tok.get("CTRL_MATCH") == "Y"
          and tok.get("TABLE_START") == hex(TABLE_START) and tok.get("TABLE_END") == hex(TABLE_END)
          and tok.get("CTRL_IN_TABLE") == "Y" and tok.get("PAIR_CAP") == str(CAP)
          and tok.get("VERDICT") == verdict, str(tok.get("VERDICT")))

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
