#!/usr/bin/env python3
"""ALLPREFIX1 harness: live stdlib re-parse asserts ALLPREFIX1-AUDIT.md actuals.
--seed flips ALLPREFIX-TABLE-NAMED in scratch copy of audit -> FAIL rc1 (expected).
Scratch tmp/phase-allprefix1/ self-cleaned every run.
"""
import argparse, hashlib, pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-allprefix1"
AUDIT = ROOT / "ALLPREFIX1-AUDIT.md"
BIN = pathlib.Path("/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi")
SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
CHECKS = []

def check(name, cond, detail=""):
    CHECKS.append((name, bool(cond), str(detail)))
    print(f"{'PASS' if cond else 'FAIL'} {name} {detail}".rstrip())

def offs(d, tok):
    return [m.start() for m in re.finditer(re.escape(tok), d)]

def parse_rows(d, open_off, close_off):
    # ROWPARSE1 method: inner=[open+17,close); non-empty lines; ln verbatim.
    inner = d[open_off+17:close_off].decode()
    rows, pos = [], open_off+17
    for ln in inner.splitlines():
        if ln.split():
            rows.append((pos, ln))
        pos += len(ln) + 1
    return rows

def prefix_len(a, b):
    # full-line identical: verbatim ln strings, positional from row1.
    n = 0
    for x, y in zip(a, b):
        if x == y: n += 1
        else: break
    return n

CLAIM = [1, 3, 23, 18, 17, 12]
INNERS = [17, 30, 282, 225, 219, 135]
HEXBYTES = [3, 9, 94, 75, 73, 45]
PANELS = ["VirtioDSI", "AMS622MR01", "AMB667UM06", "AMS667UK01", "AMS646UJ01", "AMS670TA01"]
PN_OFFS = [211934, 224498, 230071, 235072, 239996, 244892]
# index: 0=b1 1=b2 2=b3 3=b4 4=b5 5=b6 ; prefix vs body#3 (index2), full-line verbatim
PREFIX_EXP = {0: 0, 1: 0, 2: 23, 3: 8, 4: 8, 5: 5}
DIV_ROW = {0: 1, 1: 1, 3: 9, 4: 9, 5: 6}  # 1-based, vs body#3
EXP_B1 = [(213839, "    32 00 00")]
EXP_B2 = [(228754, " FF a0"), (228761, " FE 00 00 00"), (228774, " 29 29 00")]
EXP_B3_FIRST9 = ["05 11 00", "FF 0A", "29 F0 5A 5A", "29 35 00", "29 F0 A5 A5",
                 "29 2A 00 00 04 37", "29 2B 00 00 09 5F", "29 F0 5A 5A", "29 FC 5A 5A"]
EXP_B4_FIRST9 = EXP_B3_FIRST9[:8] + ["29 B9 00 00 14 18 00 00 00 10"]
EXP_B5_FIRST9 = EXP_B3_FIRST9[:8] + ["29 D7 00 00 0D 0A 0C 01"]
EXP_B6_FIRST6 = EXP_B3_FIRST9[:5] + ["29 F0 5A 5A"]

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true"); args = ap.parse_args()
    audit_text = AUDIT.read_text(errors="replace") if AUDIT.exists() else ""
    if args.seed:
        seed = SCRATCH / "seed" / "ALLPREFIX1-AUDIT.md"; seed.parent.mkdir(parents=True, exist_ok=True)
        seed.write_text(audit_text.replace("ALLPREFIX-TABLE-NAMED", "ALLPREFIX-SEEDFLIP"))
        audit_text = seed.read_text(errors="replace")
        print(f"SEED flipped ALLPREFIX-TABLE-NAMED in {seed}")

    d = BIN.read_bytes() if BIN.exists() else b""
    sha = hashlib.sha256(d).hexdigest()
    check("efi size 323584 sha MATCH", len(d) == 323584 and sha == SHA, f"len={len(d)} sha={sha}")
    if len(d) != 323584 or sha != SHA:
        print("MISMATCH HEADLINE sha/size mismatch")

    opens = offs(d, b"<DSIInitSequence>"); closes = offs(d, b"</DSIInitSequence>"); xmls = offs(d, b"<?xml")
    check("opens/closes/xmls", opens == [213822,228737,234218,239219,244143,249037]
          and closes == [213856,228784,234517,239461,244379,249189]
          and xmls == [211892,224460,230033,235034,239958,244854], opens)

    panels = [m.group(1).decode() for m in re.finditer(rb"<PanelName>([^<]+)</PanelName>", d)]
    pn_offs = offs(d, b"<PanelName>")
    check("panels + preceding PanelName offsets", panels == PANELS and pn_offs == PN_OFFS
          and all(xmls[i] < pn_offs[i] < opens[i] for i in range(6)), panels)

    allrows = [parse_rows(d, opens[i], closes[i]) for i in range(6)] if len(opens) == 6 and len(closes) == 6 else []
    inners = [closes[i] - (opens[i]+17) for i in range(6)] if len(opens) == 6 else []
    check("inners MATCH", inners == INNERS, inners)
    for i in range(6):
        actual = len(allrows[i]) if i < len(allrows) else -1
        check(f"body{i+1} rows actual==DSIXML1 claim {CLAIM[i] if i < len(CLAIM) else '?'}", actual == CLAIM[i], f"actual={actual}")
        if actual != CLAIM[i]:
            print(f"DRIFT HEADLINE body{i+1} row count actual={actual} != DSIXML1 claim {CLAIM[i]}")
    hexbytes = [sum(len(ln.split()) for _, ln in r) for r in allrows]
    check("hexbytes per body MATCH", hexbytes == HEXBYTES, hexbytes)

    if len(allrows) == 6:
        lines = [[ln for _, ln in r] for r in allrows]
        check("body1 rows verbatim MATCH", allrows[0] == EXP_B1, allrows[0])
        check("body2 rows verbatim MATCH", allrows[1] == EXP_B2, allrows[1])
        check("body1 first-bytes list", ",".join(ln.split()[0] for ln in lines[0]) == "32",
              ",".join(ln.split()[0] for ln in lines[0]))
        check("body2 first-bytes list", ",".join(ln.split()[0] for ln in lines[1]) == "FF,FE,29",
              ",".join(ln.split()[0] for ln in lines[1]))
        check("body3 first9 lines MATCH", lines[2][:9] == EXP_B3_FIRST9)
        check("body4 first9 lines MATCH", lines[3][:9] == EXP_B4_FIRST9)
        check("body5 first9 lines MATCH", lines[4][:9] == EXP_B5_FIRST9)
        check("body6 first6 lines MATCH", lines[5][:6] == EXP_B6_FIRST6)

        prefixes = {i: prefix_len(lines[i], lines[2]) for i in range(6)}
        for i in (0, 1, 3, 4, 5):
            check(f"body{i+1} full-line prefix vs body3 ={PREFIX_EXP[i]}", prefixes.get(i) == PREFIX_EXP[i], prefixes.get(i))
        check("body3 prefix vs itself ref=23", prefixes.get(2) == 23, prefixes.get(2))
        check("body4 prefix reproduces BODY4REG1 8", prefixes.get(3) == 8, prefixes.get(3))
        if prefixes.get(3) != 8:
            print("DRIFT HEADLINE body4 prefix != BODY4REG1 8")
        for i, div in DIV_ROW.items():
            check(f"body{i+1} divergence row{div} differs from body3",
                  lines[i][div-1] != lines[2][div-1], f"b{i+1}={lines[i][div-1]!r} b3={lines[2][div-1]!r}")
        check("divergence lines b4row9/b5row9/b6row6 vs b3",
              lines[3][8] == "29 B9 00 00 14 18 00 00 00 10" and lines[4][8] == "29 D7 00 00 0D 0A 0C 01"
              and lines[5][5] == "29 F0 5A 5A" and lines[2][8] == "29 FC 5A 5A" and lines[2][5] == "29 2A 00 00 04 37",
              f"b4={lines[3][8]!r} b5={lines[4][8]!r} b6={lines[5][5]!r} b3r9={lines[2][8]!r} b3r6={lines[2][5]!r}")

    for tok in ["ALLPREFIX-TABLE-NAMED", "DISPLAYDXE_EFI_SIZE=323584", f"DISPLAYDXE_EFI_SHA={SHA}",
                "ALLPREFIX_OPENS=213822,228737,234218,239219,244143,249037",
                "ALLPREFIX_CLOSES=213856,228784,234517,239461,244379,249189",
                "ALLPREFIX_XMLS=211892,224460,230033,235034,239958,244854",
                "ALLPREFIX_PANELS=VirtioDSI,AMS622MR01,AMB667UM06,AMS667UK01,AMS646UJ01,AMS670TA01",
                "ALLPREFIX_PANELNAME_OFFS=211934,224498,230071,235072,239996,244892",
                "ALLPREFIX_INNERS=17,30,282,225,219,135",
                "ALLPREFIX_ROWS_ACTUAL=1,3,23,18,17,12", "ALLPREFIX_ROWS_CLAIM=1,3,23,18,17,12",
                "ALLPREFIX_HEXBYTES=3,9,94,75,73,45",
                "ALLPREFIX_PREFIX_B1=0", "ALLPREFIX_PREFIX_B2=0", "ALLPREFIX_PREFIX_B3_REF=23",
                "ALLPREFIX_PREFIX_B4=8", "ALLPREFIX_PREFIX_B5=8", "ALLPREFIX_PREFIX_B6=5",
                "ALLPREFIX_DIVERGENCE_B1=1", "ALLPREFIX_DIVERGENCE_B2=1",
                "ALLPREFIX_DIVERGENCE_B4=9", "ALLPREFIX_DIVERGENCE_B5=9", "ALLPREFIX_DIVERGENCE_B6=6",
                "ALLPREFIX_B1_FIRST=32", "ALLPREFIX_B2_FIRST=FF,FE,29",
                "ALLPREFIX_B1_ROW1_TOKENS=32,00,00", "ALLPREFIX_B2_ROW1_TOKENS=FF,a0",
                "ALLPREFIX_B2_ROW2_TOKENS=FE,00,00,00", "ALLPREFIX_B2_ROW3_TOKENS=29,29,00",
                "29 B9 00 00 14 18 00 00 00 10", "29 D7 00 00 0D 0A 0C 01",
                "29 FC 5A 5A", "29 2A 00 00 04 37", "29 F0 5A 5A"]:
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
