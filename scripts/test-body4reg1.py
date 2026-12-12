#!/usr/bin/env python3
"""BODY4REG1 harness: live stdlib re-extract asserts BODY4REG1-AUDIT.md actuals.
--seed flips BODY4REG-COMPARE-NAMED in scratch copy of audit -> FAIL rc1 (expected).
Scratch tmp/phase-body4reg1/ self-cleaned every run.
"""
import argparse, hashlib, pathlib, re, shutil, sys
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-body4reg1"
AUDIT = ROOT / "BODY4REG1-AUDIT.md"
BIN = pathlib.Path("/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi")
SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
CHECKS = []

def check(name, cond, detail=""):
    CHECKS.append((name, bool(cond), str(detail)))
    print(f"{'PASS' if cond else 'FAIL'} {name} {detail}".rstrip())

def offs(d, tok):
    return [m.start() for m in re.finditer(re.escape(tok), d)]

def parse_rows(d, open_off, close_off):
    inner = d[open_off+17:close_off].decode()
    rows, pos = [], open_off+17
    for ln in inner.splitlines():
        if ln.split():
            rows.append((pos, ln))
        pos += len(ln) + 1
    return rows

# (offset, full row line verbatim) — live-verified vs REGSET1 EXP (body3) / DSIXML1 body4 bounds
EXP_B4 = [
 (239236, "05 11 00"), (239245, "FF 0A"), (239251, "29 F0 5A 5A"), (239263, "29 35 00"),
 (239272, "29 F0 A5 A5"), (239284, "29 2A 00 00 04 37"), (239302, "29 2B 00 00 09 5F"),
 (239320, "29 F0 5A 5A"), (239332, "29 B9 00 00 14 18 00 00 00 10"), (239362, "29 F0 A5 A5"),
 (239374, "29 F0 5A 5A"), (239386, "29 53 20"), (239395, "29 B5 00 89 10"), (239410, "29 51 03 FF"),
 (239422, "29 F0 A5 A5"), (239434, "FF 6E"), (239440, "FE 00 00 00"), (239452, "29 29 00")]
EXP_B3 = [
 (234235, "05 11 00"), (234244, "FF 0A"), (234250, "29 F0 5A 5A"), (234262, "29 35 00"),
 (234271, "29 F0 A5 A5"), (234283, "29 2A 00 00 04 37"), (234301, "29 2B 00 00 09 5F"),
 (234319, "29 F0 5A 5A"), (234331, "29 FC 5A 5A"), (234343, "29 E5 13"), (234352, "29 ED 00 4C"),
 (234364, "29 F0 A5 A5"), (234376, "29 FC A5 A5"), (234388, "29 F0 5A 5A"), (234400, "29 53 20"),
 (234409, "29 51 03 FF"), (234421, "29 F0 A5 A5"), (234433, "29 F0 5A 5A"),
 (234445, "29 B9 00 80 E8 09 00 00 00 11 03"), (234478, "29 F0 A5 A5"), (234490, "FF 6E"),
 (234496, "FE 00 00 00"), (234508, "29 29 00")]
B4_FIRST = "05,FF,29,29,29,29,29,29,29,29,29,29,29,29,29,FF,FE,29"
B4_REGS = "11,0A,F0,35,F0,2A,2B,F0,B9,F0,F0,53,B5,51,F0,6E,00,29"
B4_LEN = "3,2,4,3,4,6,6,4,10,4,4,3,5,4,4,2,4,3"
B4_PAYLEN = "1,0,2,1,2,4,4,2,8,2,2,1,3,2,2,0,2,1"
B3_FIRST = "05,FF,29,29,29,29,29,29,29,29,29,29,29,29,29,29,29,29,29,29,FF,FE,29"
B3_REGS = "11,0A,F0,35,F0,2A,2B,F0,FC,E5,ED,F0,FC,F0,53,51,F0,F0,B9,F0,6E,00,29"
B3_LEN = "3,2,4,3,4,6,6,4,4,3,4,4,4,4,3,4,4,4,11,4,2,4,3"
B3_PAYLEN = "1,0,2,1,2,4,4,2,2,1,2,2,2,2,1,2,2,2,9,2,0,2,1"
B4_FREQ_ALL = {"00":1,"0A":1,"11":1,"29":1,"2A":1,"2B":1,"35":1,"51":1,"53":1,"6E":1,"B5":1,"B9":1,"F0":6}
B4_F0_ROWS = [3,5,8,10,11,15]
B4_F0_PAYLOADS = ["5A5A","A5A5","5A5A","A5A5","5A5A","A5A5"]

def tup(ln):
    t = ln.split()
    return (t[0], t[1], len(t)-2)

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true"); args = ap.parse_args()
    audit_text = AUDIT.read_text(errors="replace") if AUDIT.exists() else ""
    if args.seed:
        seed = SCRATCH / "seed" / "BODY4REG1-AUDIT.md"; seed.parent.mkdir(parents=True, exist_ok=True)
        seed.write_text(audit_text.replace("BODY4REG-COMPARE-NAMED", "BODY4REG-SEEDFLIP"))
        audit_text = seed.read_text(errors="replace")
        print(f"SEED flipped BODY4REG-COMPARE-NAMED in {seed}")

    d = BIN.read_bytes() if BIN.exists() else b""
    sha = hashlib.sha256(d).hexdigest()
    check("efi size 323584 sha MATCH", len(d) == 323584 and sha == SHA, f"len={len(d)} sha={sha}")
    if len(d) != 323584 or sha != SHA:
        print("MISMATCH HEADLINE sha/size mismatch")

    opens = offs(d, b"<DSIInitSequence>"); closes = offs(d, b"</DSIInitSequence>"); xmls = offs(d, b"<?xml")
    check("opens/closes/xmls", opens == [213822,228737,234218,239219,244143,249037]
          and closes == [213856,228784,234517,239461,244379,249189]
          and xmls == [211892,224460,230033,235034,239958,244854], opens)

    # DSIXML1 body4: open 239219 slice 4924 inner 225 / 18 rows. ROWPARSE1 method.
    check("body4 bounds+accounting", (opens[3], closes[3]) == (239219, 239461)
          and closes[3] - (opens[3]+17) == 225
          and [17,225,18,479,4185] == [17, closes[3]-(opens[3]+17), 18, xmls[4]-(closes[3]+18), opens[4]-xmls[4]]
          and sum([17,225,18,479,4185]) == 4924 == opens[4]-opens[3])
    check("body3 bounds+accounting", (opens[2], closes[2]) == (234218, 234517)
          and closes[2] - (opens[2]+17) == 282
          and [17,282,18,499,4185] == [17, closes[2]-(opens[2]+17), 18, xmls[3]-(closes[2]+18), opens[3]-xmls[3]]
          and sum([17,282,18,499,4185]) == 5001 == opens[3]-opens[2])

    rows4 = parse_rows(d, opens[3], closes[3])
    rows3 = parse_rows(d, opens[2], closes[2])
    check("body4 rows 18 full-hex MATCH (DSIXML1=18)", rows4 == EXP_B4, f"rows={len(rows4)}")
    if len(rows4) != 18:
        print("MISMATCH HEADLINE body4 row count !=18 (DSIXML1 claim)")
    check("body3 rows 23 full-hex MATCH REGSET1", rows3 == EXP_B3, f"rows={len(rows3)}")
    check("body4 first-byte counts", Counter(ln.split()[0] for _, ln in rows4) == Counter({"29":14,"FF":2,"05":1,"FE":1}),
          dict(Counter(ln.split()[0] for _, ln in rows4)))
    check("hex bytes body4=75 body3=94",
          sum(len(ln.split()) for _, ln in rows4) == 75 and sum(len(ln.split()) for _, ln in rows3) == 94)
    check("body4 first5 = ROWPARSE1", [tup(ln) for _, ln in rows4[:5]] ==
          [("05","11",1),("FF","0A",0),("29","F0",2),("29","35",1),("29","F0",2)])

    def seqs(rows):
        toks = [ln.split() for _, ln in rows]
        return (",".join(t[0] for t in toks), ",".join(t[1] for t in toks),
                ",".join(str(len(t)) for t in toks), ",".join(str(len(t)-2) for t in toks), toks)
    f4, r4, l4, p4, toks4 = seqs(rows4)
    f3, r3, l3, p3, toks3 = seqs(rows3)
    check("body4 sequence first MATCH", f4 == B4_FIRST, f4)
    check("body4 sequence regs MATCH", r4 == B4_REGS, r4)
    check("body4 sequence len MATCH", l4 == B4_LEN, l4)
    check("body4 sequence paylen MATCH", p4 == B4_PAYLEN, p4)
    check("body3 sequence first MATCH REGSET1", f3 == B3_FIRST, f3)
    check("body3 sequence regs MATCH REGSET1", r3 == B3_REGS, r3)
    check("body3 sequence len MATCH REGSET1", l3 == B3_LEN, l3)
    check("body3 sequence paylen MATCH REGSET1", p3 == B3_PAYLEN, p3)

    freq4 = dict(Counter(t[1] for t in toks4))
    check("body4 register freq 13 distinct F0x6", freq4 == B4_FREQ_ALL and len(freq4) == 13, sorted(freq4.items()))

    f0 = [(i+1, "".join(t[2:])) for i, t in enumerate(toks4) if t[1] == "F0"]
    check("body4 F0 rows MATCH", [i for i, _ in f0] == B4_F0_ROWS, f0)
    check("body4 F0 payloads MATCH", [p for _, p in f0] == B4_F0_PAYLOADS, [p for _, p in f0])
    check("body4 F0 rows all first=29 payload-len2", all(toks4[i-1][0] == "29" and len(toks4[i-1])-2 == 2 for i in B4_F0_ROWS))

    # Compare: tuple (first, reg, payload-len), positional rows 1..18
    t3 = [tup(ln) for _, ln in rows3]; t4 = [tup(ln) for _, ln in rows4]
    prefix = 0
    for a, b in zip(t3, t4):
        if a == b: prefix += 1
        else: break
    check("identical-prefix = 8", prefix == 8, f"prefix={prefix}")
    check("prefix rows 1-8 full lines identical", [ln for _, ln in rows4[:8]] == [ln for _, ln in rows3[:8]])
    check("prefix offsets differ by +5001", all(rows4[i][0] - rows3[i][0] == 5001 for i in range(8)))
    check("first divergence row9 values", t3[8] == ("29","FC",2) and t4[8] == ("29","B9",8), f"b3={t3[8]} b4={t4[8]}")
    check("first divergence full rows", rows3[8][1] == "29 FC 5A 5A" and rows4[8][1] == "29 B9 00 00 14 18 00 00 00 10",
          f"b3={rows3[8][1]!r} b4={rows4[8][1]!r}")
    same = sum(1 for i in range(min(len(t3), len(t4))) if t3[i] == t4[i])
    check("total positional same-rows (1..18) = 8", same == 8 and len(rows4) == 18, f"same={same}")
    check("no positional match rows 10-18", all(t3[i] != t4[i] for i in range(9, 18)))
    check("tail shifted b4 16-18 = b3 21-23 (tuples+lines)",
          t4[15:18] == t3[20:23] and [ln for _, ln in rows4[15:18]] == [ln for _, ln in rows3[20:23]],
          f"b4={t4[15:18]} b3={t3[20:23]}")

    for tok in ["BODY4REG-COMPARE-NAMED", f"DISPLAYDXE_EFI_SHA={SHA}", "DISPLAYDXE_EFI_SIZE=323584",
                "BODY4REG_BODY4_OPEN=239219", "BODY4REG_BODY4_CLOSE=239461", "BODY4REG_BODY4_INNER=225",
                "BODY4REG_BODY4_SLICE=4924", "BODY4REG_BODY4_ROWS=18", "BODY4REG_BODY4_HEXBYTES=75",
                "BODY4REG_BODY3_OPEN=234218", "BODY4REG_BODY3_CLOSE=234517", "BODY4REG_BODY3_INNER=282",
                "BODY4REG_BODY3_ROWS=23", "BODY4REG_BODY3_HEXBYTES=94",
                "BODY4REG_B4_FIRST_29=14", "BODY4REG_B4_FIRST_FF=2", "BODY4REG_B4_FIRST_05=1", "BODY4REG_B4_FIRST_FE=1",
                f"BODY4REG_B4_SEQ_FIRST={B4_FIRST}", f"BODY4REG_B4_SEQ_REGS={B4_REGS}",
                f"BODY4REG_B4_SEQ_LEN={B4_LEN}", f"BODY4REG_B4_SEQ_PAYLEN={B4_PAYLEN}",
                f"BODY4REG_B3_SEQ_FIRST={B3_FIRST}", f"BODY4REG_B3_SEQ_REGS={B3_REGS}",
                f"BODY4REG_B3_SEQ_LEN={B3_LEN}", f"BODY4REG_B3_SEQ_PAYLEN={B3_PAYLEN}",
                "BODY4REG_B4_DISTINCT=13", "BODY4REG_B4_REG_F0=6",
                "BODY4REG_B4_FREQ_ALL=00x1,0Ax1,11x1,29x1,2Ax1,2Bx1,35x1,51x1,53x1,6Ex1,B5x1,B9x1,F0x6",
                "BODY4REG_B4_F0_ROWS=3,5,8,10,11,15", "BODY4REG_B4_F0_PAYLOADS=5A5A,A5A5,5A5A,A5A5,5A5A,A5A5",
                "BODY4REG_PREFIX_IDENTICAL=8", "BODY4REG_FIRST_DIVERGENCE_ROW=9", "BODY4REG_TOTAL_SAME_ROWS=8",
                "BODY4REG_DIVERGENCE_B3=29,FC,2", "BODY4REG_DIVERGENCE_B4=29,B9,8",
                "BODY4REG_TAIL_B4_ROWS=16,17,18", "BODY4REG_TAIL_B3_ROWS=21,22,23",
                "17+225+18+479+4185=4924", "17+282+18+499+4185=5001"]:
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
