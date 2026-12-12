#!/usr/bin/env python3
"""ROWFF1 harness: live stdlib re-extract asserts ROWFF1-AUDIT.md actuals.
--seed flips ROWFF-ROWS-NAMED in scratch copy of audit -> FAIL rc1 (expected).
Scratch tmp/phase-rowff1/ self-cleaned every run.
"""
import argparse, hashlib, pathlib, re, shutil, sys
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-rowff1"
AUDIT = ROOT / "ROWFF1-AUDIT.md"
BIN = pathlib.Path("/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi")
SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
CHECKS = []

def check(name, cond, detail=""):
    CHECKS.append((name, bool(cond), str(detail)))
    print(f"{'PASS' if cond else 'FAIL'} {name} {detail}".rstrip())

def offs(d, tok):
    return [m.start() for m in re.finditer(re.escape(tok), d)]

# (offset, full row line verbatim)
EXP = [
 (234235, "05 11 00"), (234244, "FF 0A"), (234250, "29 F0 5A 5A"), (234262, "29 35 00"),
 (234271, "29 F0 A5 A5"), (234283, "29 2A 00 00 04 37"), (234301, "29 2B 00 00 09 5F"),
 (234319, "29 F0 5A 5A"), (234331, "29 FC 5A 5A"), (234343, "29 E5 13"), (234352, "29 ED 00 4C"),
 (234364, "29 F0 A5 A5"), (234376, "29 FC A5 A5"), (234388, "29 F0 5A 5A"), (234400, "29 53 20"),
 (234409, "29 51 03 FF"), (234421, "29 F0 A5 A5"), (234433, "29 F0 5A 5A"),
 (234445, "29 B9 00 80 E8 09 00 00 00 11 03"), (234478, "29 F0 A5 A5"), (234490, "FF 6E"),
 (234496, "FE 00 00 00"), (234508, "29 29 00")]
# target 1-based row -> (prev (first,len) or None, next (first,len) or None)
EXP_NEIGH = {
 1: (None, ("FF", 2)), 2: (("05", 3), ("29", 4)),
 21: (("29", 4), ("FE", 4)), 22: (("FF", 2), ("29", 3))}

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true"); args = ap.parse_args()
    audit_text = AUDIT.read_text(errors="replace") if AUDIT.exists() else ""
    if args.seed:
        seed = SCRATCH / "seed" / "ROWFF1-AUDIT.md"; seed.parent.mkdir(parents=True, exist_ok=True)
        seed.write_text(audit_text.replace("ROWFF-ROWS-NAMED", "ROWFF-SEEDFLIP"))
        audit_text = seed.read_text(errors="replace")
        print(f"SEED flipped ROWFF-ROWS-NAMED in {seed}")

    d = BIN.read_bytes() if BIN.exists() else b""
    sha = hashlib.sha256(d).hexdigest()
    check("efi size 323584 sha MATCH", len(d) == 323584 and sha == SHA, f"len={len(d)} sha={sha}")
    if len(d) != 323584 or sha != SHA:
        print("MISMATCH HEADLINE sha/size mismatch")

    opens = offs(d, b"<DSIInitSequence>"); closes = offs(d, b"</DSIInitSequence>"); xmls = offs(d, b"<?xml")
    check("opens/closes/xmls", opens == [213822,228737,234218,239219,244143,249037]
          and closes == [213856,228784,234517,239461,244379,249189]
          and xmls == [211892,224460,230033,235034,239958,244854], opens)

    # BODY3ROWS1 §3 / ROWPARSE1 §1: inner282 [234235,234517), NOT post-close499.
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
    check("inner rows 23 full-hex MATCH ROWPARSE1/BODY3ROWS1", rows == EXP, f"rows={len(rows)}")
    if len(rows) != 23:
        print("MISMATCH HEADLINE row count !=23")
    check("first-byte counts", Counter(ln.split()[0] for _, ln in rows) == Counter({"29":19,"FF":2,"05":1,"FE":1}),
          dict(Counter(ln.split()[0] for _, ln in rows)))
    check("hex bytes sum 94", sum(len(ln.split()) for _, ln in rows) == 94)

    for n in (1, 2, 21, 22):
        off, ln = rows[n-1]; toks = ln.split()
        prev = (rows[n-2][1].split()[0], len(rows[n-2][1].split())) if n > 1 else None
        nxt = (rows[n][1].split()[0], len(rows[n][1].split())) if n < 23 else None
        check(f"row{n} full-hex+neighbours", (off, ln) == EXP[n-1] and (prev, nxt) == EXP_NEIGH[n],
              f"off={off} hex={ln} prev={prev} next={nxt}")

    r29 = [(i+1, o, ln.split()) for i, (o, ln) in enumerate(rows) if ln.split()[0] == "29"]
    first3 = [(i, t[1], len(t), len(t)-2) for i, o, t in r29[:3]]
    check("29 first3 regs/payload(len-2)", first3 == [(3,"F0",4,2),(4,"35",3,1),(5,"F0",4,2)], first3)
    long3 = [(i, t[1], len(t), len(t)-2) for i, o, t in r29 if len(t) >= 4][:3]
    check("29 first3 long(len>=4) regs/payload(len-2)", long3 == [(3,"F0",4,2),(5,"F0",4,2),(6,"2A",6,4)], long3)

    for tok in ["ROWFF-ROWS-NAMED", f"DISPLAYDXE_EFI_SHA={SHA}", "DISPLAYDXE_EFI_SIZE=323584",
                "ROWFF_BODY3_OPEN=234218", "ROWFF_BODY3_CLOSE=234517", "ROWFF_BODY3_INNER=282",
                "ROWFF_BODY3_ROWS=23", "ROWFF_FIRST_29=19", "ROWFF_FIRST_FF=2", "ROWFF_FIRST_05=1", "ROWFF_FIRST_FE=1",
                "ROWFF_R1=05 11 00", "ROWFF_R2=FF 0A", "ROWFF_R21=FF 6E", "ROWFF_R22=FE 00 00 00",
                "ROWFF_29_FIRST3_ROWS=3,4,5", "ROWFF_29_FIRST3_REGS=F0,35,F0", "ROWFF_29_FIRST3_PAYLOAD=2,1,2",
                "ROWFF_29_LONG3_ROWS=3,5,6", "ROWFF_29_LONG3_REGS=F0,F0,2A", "ROWFF_29_LONG3_PAYLOAD=2,2,4",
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
