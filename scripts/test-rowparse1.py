#!/usr/bin/env python3
"""ROWPARSE1 harness: live stdlib re-extract asserts ROWPARSE1-AUDIT.md actuals.
--seed flips ROWPARSE-FIRSTBYTES-NAMED in scratch copy of audit -> FAIL rc1 (expected).
Scratch tmp/phase-rowparse1/ self-cleaned every run.
"""
import argparse, hashlib, pathlib, re, shutil, sys
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-rowparse1"
AUDIT = ROOT / "ROWPARSE1-AUDIT.md"
BIN = pathlib.Path("/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi")
SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
CHECKS = []

def check(name, cond, detail=""):
    CHECKS.append((name, bool(cond), str(detail)))
    print(f"{'PASS' if cond else 'FAIL'} {name} {detail}".rstrip())

def offs(d, tok):
    return [m.start() for m in re.finditer(re.escape(tok), d)]

def rows_at(d, start):
    close = d.find(b"</DSIInitSequence>", start)
    inner = d[start+17:close].decode()
    out, pos = [], start+17
    for ln in inner.splitlines():
        t = ln.split()
        if t:
            out.append((pos, t[0], t[1] if len(t) > 1 else "-", len(t), ln))
        pos += len(ln) + 1
    return close, inner, out

# (offset, first, second, len)
EXP3 = [
 (234235,"05","11",3),(234244,"FF","0A",2),(234250,"29","F0",4),(234262,"29","35",3),
 (234271,"29","F0",4),(234283,"29","2A",6),(234301,"29","2B",6),(234319,"29","F0",4),
 (234331,"29","FC",4),(234343,"29","E5",3),(234352,"29","ED",4),(234364,"29","F0",4),
 (234376,"29","FC",4),(234388,"29","F0",4),(234400,"29","53",3),(234409,"29","51",4),
 (234421,"29","F0",4),(234433,"29","F0",4),(234445,"29","B9",11),(234478,"29","F0",4),
 (234490,"FF","6E",2),(234496,"FE","00",4),(234508,"29","29",3)]
EXP4_FIRST5 = [
 (239236,"05","11",3),(239245,"FF","0A",2),(239251,"29","F0",4),(239263,"29","35",3),
 (239272,"29","F0",4)]

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true"); args = ap.parse_args()
    audit_text = AUDIT.read_text(errors="replace") if AUDIT.exists() else ""
    if args.seed:
        seed = SCRATCH / "seed" / "ROWPARSE1-AUDIT.md"; seed.parent.mkdir(parents=True, exist_ok=True)
        seed.write_text(audit_text.replace("ROWPARSE-FIRSTBYTES-NAMED", "ROWPARSE-SEEDFLIP"))
        audit_text = seed.read_text(errors="replace")
        print(f"SEED flipped ROWPARSE-FIRSTBYTES-NAMED in {seed}")

    d = BIN.read_bytes() if BIN.exists() else b""
    sha = hashlib.sha256(d).hexdigest()
    check("efi size 323584 sha MATCH", len(d) == 323584 and sha == SHA, f"len={len(d)} sha={sha}")
    if len(d) != 323584 or sha != SHA:
        print("MISMATCH HEADLINE sha/size mismatch")

    opens = offs(d, b"<DSIInitSequence>"); closes = offs(d, b"</DSIInitSequence>"); xmls = offs(d, b"<?xml")
    check("opens/closes/xmls", opens == [213822,228737,234218,239219,244143,249037]
          and closes == [213856,228784,234517,239461,244379,249189]
          and xmls == [211892,224460,230033,235034,239958,244854], opens)

    # BODY3ROWS1 §3 live bounds: open17 [234218,234235), inner282 [234235,234517),
    # close18 [234517,234535), post-close499 [234535,235034), next-hdr4185 [235034,239219).
    # Rows live in inner282, NOT post-close499 (499 = <DSITermSequence>+code strings).
    close3, inner3, r3 = rows_at(d, opens[2])
    got3 = [(o, f, s, n) for o, f, s, n, _ in r3]
    check("body3 rows 23 MATCH audit", len(r3) == 23 and got3 == EXP3, f"rows={len(r3)}")
    if len(r3) != 23:
        print("MISMATCH HEADLINE row count !=23")
    check("body3 first-byte counts", Counter(f for _,f,_,_,_ in r3) == Counter({"29":19,"FF":2,"05":1,"FE":1}),
          dict(Counter(f for _,f,_,_,_ in r3)))
    check("body3 second-bytes spot", [s for _,_,s,_,_ in r3] ==
          [x[2] for x in EXP3] and Counter(s for _,_,s,_,_ in r3)["F0"] == 8)
    check("body3 lens sum", [n for *_, n, _ln in [(o,f,s,n,l) for o,f,s,n,l in r3]] ==
          [3,2,4,3,4,6,6,4,4,3,4,4,4,4,3,4,4,4,11,4,2,4,3] and sum(n for _,_,_,n,_ in r3) == 94)
    check("body3 bounds+accounting", (opens[2], close3, len(inner3.encode())) == (234218, 234517, 282)
          and [17,282,18,499,4185] == [17, len(inner3.encode()), 18, xmls[3]-(close3+18), opens[3]-xmls[3]]
          and sum([17,282,18,499,4185]) == 5001 == opens[3]-opens[2])
    check("post-close499 is not rows", d[close3+18:close3+18+17] == b"<DSITermSequence>"
          and xmls[3]-(close3+18) == 499)

    close4, inner4, r4 = rows_at(d, opens[3])
    got4 = [(o, f, s, n) for o, f, s, n, _ in r4[:5]]
    check("body4 open/close/inner", (opens[3], close4, len(inner4.encode())) == (239219, 239461, 225), f"close={close4}")
    check("body4 first5 rows", got4 == EXP4_FIRST5, got4)
    check("body4 first5 == body3 first5 (first/second/len)", got4 == [(o+5001, f, s, n) for o, f, s, n in EXP3[:5]])
    check("body4 first5 first-bytes", [f for _,f,_,_ in got4] == ["05","FF","29","29","29"])

    for tok in ["ROWPARSE-FIRSTBYTES-NAMED", f"DISPLAYDXE_EFI_SHA={SHA}", "DISPLAYDXE_EFI_SIZE=323584",
                "ROWPARSE_BODY3_OPEN=234218", "ROWPARSE_BODY3_CLOSE=234517", "ROWPARSE_BODY3_INNER=282",
                "ROWPARSE_BODY3_ROWS=23", "ROWPARSE_BODY3_HEXBYTES=94",
                "ROWPARSE_FIRST_29=19", "ROWPARSE_FIRST_FF=2", "ROWPARSE_BODY4_OPEN=239219",
                "ROWPARSE_BODY4_FIRST5=05,FF,29,29,29", "17+282+18+499+4185=5001"]:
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
