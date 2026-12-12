#!/usr/bin/env python3
"""REGSET1 harness: live stdlib re-extract asserts REGSET1-AUDIT.md actuals.
--seed flips REGSET-SEQUENCE-NAMED in scratch copy of audit -> FAIL rc1 (expected).
Scratch tmp/phase-regset1/ self-cleaned every run.
"""
import argparse, hashlib, pathlib, re, shutil, sys
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-regset1"
AUDIT = ROOT / "REGSET1-AUDIT.md"
BIN = pathlib.Path("/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi")
SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
CHECKS = []

def check(name, cond, detail=""):
    CHECKS.append((name, bool(cond), str(detail)))
    print(f"{'PASS' if cond else 'FAIL'} {name} {detail}".rstrip())

def offs(d, tok):
    return [m.start() for m in re.finditer(re.escape(tok), d)]

# (offset, full row line verbatim) — ROWFF1 EXP verbatim recap, live-verified
EXP = [
 (234235, "05 11 00"), (234244, "FF 0A"), (234250, "29 F0 5A 5A"), (234262, "29 35 00"),
 (234271, "29 F0 A5 A5"), (234283, "29 2A 00 00 04 37"), (234301, "29 2B 00 00 09 5F"),
 (234319, "29 F0 5A 5A"), (234331, "29 FC 5A 5A"), (234343, "29 E5 13"), (234352, "29 ED 00 4C"),
 (234364, "29 F0 A5 A5"), (234376, "29 FC A5 A5"), (234388, "29 F0 5A 5A"), (234400, "29 53 20"),
 (234409, "29 51 03 FF"), (234421, "29 F0 A5 A5"), (234433, "29 F0 5A 5A"),
 (234445, "29 B9 00 80 E8 09 00 00 00 11 03"), (234478, "29 F0 A5 A5"), (234490, "FF 6E"),
 (234496, "FE 00 00 00"), (234508, "29 29 00")]
EXP_SEQ_FIRST = "05,FF,29,29,29,29,29,29,29,29,29,29,29,29,29,29,29,29,29,29,FF,FE,29"
EXP_SEQ_REGS = "11,0A,F0,35,F0,2A,2B,F0,FC,E5,ED,F0,FC,F0,53,51,F0,F0,B9,F0,6E,00,29"
EXP_SEQ_LEN = "3,2,4,3,4,6,6,4,4,3,4,4,4,4,3,4,4,4,11,4,2,4,3"
EXP_SEQ_PAYLEN = "1,0,2,1,2,4,4,2,2,1,2,2,2,2,1,2,2,2,9,2,0,2,1"
EXP_FREQ_ALL = {"00":1,"0A":1,"11":1,"29":1,"2A":1,"2B":1,"35":1,"51":1,"53":1,"6E":1,"B9":1,"E5":1,"ED":1,"F0":8,"FC":2}
EXP_FREQ_29 = {"29":1,"2A":1,"2B":1,"35":1,"51":1,"53":1,"B9":1,"E5":1,"ED":1,"F0":8,"FC":2}
EXP_F0_ROWS = [3,5,8,12,14,17,18,20]
EXP_F0_PAYLOADS = ["5A5A","A5A5","5A5A","A5A5","5A5A","A5A5","5A5A","A5A5"]

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true"); args = ap.parse_args()
    audit_text = AUDIT.read_text(errors="replace") if AUDIT.exists() else ""
    if args.seed:
        seed = SCRATCH / "seed" / "REGSET1-AUDIT.md"; seed.parent.mkdir(parents=True, exist_ok=True)
        seed.write_text(audit_text.replace("REGSET-SEQUENCE-NAMED", "REGSET-SEEDFLIP"))
        audit_text = seed.read_text(errors="replace")
        print(f"SEED flipped REGSET-SEQUENCE-NAMED in {seed}")

    d = BIN.read_bytes() if BIN.exists() else b""
    sha = hashlib.sha256(d).hexdigest()
    check("efi size 323584 sha MATCH", len(d) == 323584 and sha == SHA, f"len={len(d)} sha={sha}")
    if len(d) != 323584 or sha != SHA:
        print("MISMATCH HEADLINE sha/size mismatch")

    opens = offs(d, b"<DSIInitSequence>"); closes = offs(d, b"</DSIInitSequence>"); xmls = offs(d, b"<?xml")
    check("opens/closes/xmls", opens == [213822,228737,234218,239219,244143,249037]
          and closes == [213856,228784,234517,239461,244379,249189]
          and xmls == [211892,224460,230033,235034,239958,244854], opens)

    # ROWPARSE1 §1: inner282 [234235,234517), NOT post-close499.
    check("body3 bounds+accounting", (opens[2], closes[2]) == (234218, 234517)
          and closes[2] - (opens[2]+17) == 282
          and [17,282,18,499,4185] == [17, closes[2]-(opens[2]+17), 18, xmls[3]-(closes[2]+18), opens[3]-xmls[3]]
          and sum([17,282,18,499,4185]) == 5001 == opens[3]-opens[2])
    check("post-close499 is not rows", d[closes[2]+18:closes[2]+18+17] == b"<DSITermSequence>"
          and xmls[3]-(closes[2]+18) == 499)

    inner = d[234235:234517].decode()
    rows, pos = [], 234235
    for ln in inner.splitlines():
        if ln.split():
            rows.append((pos, ln))
        pos += len(ln) + 1
    check("inner rows 23 full-hex MATCH ROWFF1/ROWPARSE1", rows == EXP, f"rows={len(rows)}")
    if len(rows) != 23:
        print("MISMATCH HEADLINE row count !=23")
    check("first-byte counts", Counter(ln.split()[0] for _, ln in rows) == Counter({"29":19,"FF":2,"05":1,"FE":1}),
          dict(Counter(ln.split()[0] for _, ln in rows)))
    check("hex bytes sum 94", sum(len(ln.split()) for _, ln in rows) == 94)

    toks = [ln.split() for _, ln in rows]
    seq_first = ",".join(t[0] for t in toks)
    seq_regs = ",".join(t[1] for t in toks)
    seq_len = ",".join(str(len(t)) for t in toks)
    seq_paylen = ",".join(str(len(t)-2) for t in toks)
    check("sequence first-bytes MATCH", seq_first == EXP_SEQ_FIRST, seq_first)
    check("sequence registers MATCH", seq_regs == EXP_SEQ_REGS, seq_regs)
    check("sequence total-lens MATCH", seq_len == EXP_SEQ_LEN, seq_len)
    check("sequence payload-lens MATCH", seq_paylen == EXP_SEQ_PAYLEN, seq_paylen)

    freq_all = dict(Counter(t[1] for t in toks))
    freq_29 = dict(Counter(t[1] for t in toks if t[0] == "29"))
    check("register freq all23 15 distinct", freq_all == EXP_FREQ_ALL and len(freq_all) == 15, sorted(freq_all.items()))
    check("register freq 29-only 11 distinct", freq_29 == EXP_FREQ_29 and len(freq_29) == 11, sorted(freq_29.items()))

    f0 = [(i+1, "".join(t[2:])) for i, t in enumerate(toks) if t[1] == "F0"]
    check("F0 rows MATCH", [i for i, _ in f0] == EXP_F0_ROWS, f0)
    check("F0 payload sequence MATCH", [p for _, p in f0] == EXP_F0_PAYLOADS, [p for _, p in f0])
    check("F0 rows all first=29 payload-len2", all(toks[i-1][0] == "29" and len(toks[i-1])-2 == 2 for i in EXP_F0_ROWS))

    r29 = [(i+1, o, ln.split()) for i, (o, ln) in enumerate(rows) if ln.split()[0] == "29"]
    first3 = [(i, t[1], len(t), len(t)-2) for i, o, t in r29[:3]]
    check("29 first3 regs/payload(len-2)", first3 == [(3,"F0",4,2),(4,"35",3,1),(5,"F0",4,2)], first3)
    long3 = [(i, t[1], len(t), len(t)-2) for i, o, t in r29 if len(t) >= 4][:3]
    check("29 first3 long(len>=4) regs/payload(len-2)", long3 == [(3,"F0",4,2),(5,"F0",4,2),(6,"2A",6,4)], long3)

    for tok in ["REGSET-SEQUENCE-NAMED", f"DISPLAYDXE_EFI_SHA={SHA}", "DISPLAYDXE_EFI_SIZE=323584",
                "REGSET_BODY3_OPEN=234218", "REGSET_BODY3_CLOSE=234517", "REGSET_BODY3_INNER=282",
                "REGSET_BODY3_ROWS=23", "REGSET_FIRST_29=19", "REGSET_FIRST_FF=2", "REGSET_FIRST_05=1", "REGSET_FIRST_FE=1",
                f"REGSET_SEQ_FIRST={EXP_SEQ_FIRST}", f"REGSET_SEQ_REGS={EXP_SEQ_REGS}",
                f"REGSET_SEQ_LEN={EXP_SEQ_LEN}", f"REGSET_SEQ_PAYLEN={EXP_SEQ_PAYLEN}",
                "REGSET_DISTINCT_ALL=15", "REGSET_DISTINCT_29=11", "REGSET_REG_F0=8", "REGSET_REG_FC=2",
                "REGSET_FREQ_ALL=00x1,0Ax1,11x1,29x1,2Ax1,2Bx1,35x1,51x1,53x1,6Ex1,B9x1,E5x1,EDx1,F0x8,FCx2",
                "REGSET_F0_ROWS=3,5,8,12,14,17,18,20", "REGSET_F0_PAYLOADS=5A5A,A5A5,5A5A,A5A5,5A5A,A5A5,5A5A,A5A5",
                "REGSET_SPOT_FIRST3_ROWS=3,4,5", "REGSET_SPOT_FIRST3_REGS=F0,35,F0", "REGSET_SPOT_FIRST3_PAYLOAD=2,1,2",
                "REGSET_SPOT_LONG3_ROWS=3,5,6", "REGSET_SPOT_LONG3_REGS=F0,F0,2A", "REGSET_SPOT_LONG3_PAYLOAD=2,2,4",
                "17+282+18+499+4185=5001"]:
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
