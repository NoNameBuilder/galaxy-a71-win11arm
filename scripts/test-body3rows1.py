#!/usr/bin/env python3
"""BODY3ROWS1 harness: live strings/parse re-extract asserts BODY3ROWS1-AUDIT.md actuals (stdlib only).
--seed flips BODY3ROWS-STRUCTURE-NAMED in a scratch copy of the audit -> FAIL rc1 (expected).
Scratch tmp/phase-body3rows1/ self-cleaned every run.
"""
import argparse, hashlib, pathlib, re, shutil, sys
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-body3rows1"
AUDIT = ROOT / "BODY3ROWS1-AUDIT.md"
BIN = pathlib.Path("/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi")
PE_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
CHECKS = []

def check(name, cond, detail=""):
    CHECKS.append((name, bool(cond), str(detail)))
    print(f"{'PASS' if cond else 'FAIL'} {name} {detail}".rstrip())

def offs(d, tok):
    return [m.start() for m in re.finditer(re.escape(tok), d)]

EXP_ROWS = [  # (offset, hexlen, textlen, first4)
    (234235,3,8,"05 11 00"),(234244,2,5,"FF 0A"),(234250,4,11,"29 F0 5A 5A"),
    (234262,3,8,"29 35 00"),(234271,4,11,"29 F0 A5 A5"),(234283,6,17,"29 2A 00 00"),
    (234301,6,17,"29 2B 00 00"),(234319,4,11,"29 F0 5A 5A"),(234331,4,11,"29 FC 5A 5A"),
    (234343,3,8,"29 E5 13"),(234352,4,11,"29 ED 00 4C"),(234364,4,11,"29 F0 A5 A5"),
    (234376,4,11,"29 FC A5 A5"),(234388,4,11,"29 F0 5A 5A"),(234400,3,8,"29 53 20"),
    (234409,4,11,"29 51 03 FF"),(234421,4,11,"29 F0 A5 A5"),(234433,4,11,"29 F0 5A 5A"),
    (234445,11,32,"29 B9 00 80"),(234478,4,11,"29 F0 A5 A5"),(234490,2,5,"FF 6E"),
    (234496,4,11,"FE 00 00 00"),(234508,3,8,"29 29 00")]
EXP_LENS = [3,2,4,3,4,6,6,4,4,3,4,4,4,4,3,4,4,4,11,4,2,4,3]

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true"); args = ap.parse_args()
    audit_text = AUDIT.read_text(errors="replace") if AUDIT.exists() else ""
    if args.seed:
        seed = SCRATCH / "seed" / "BODY3ROWS1-AUDIT.md"; seed.parent.mkdir(parents=True, exist_ok=True)
        seed.write_text(audit_text.replace("BODY3ROWS-STRUCTURE-NAMED", "BODY3ROWS-SEEDFLIP"))
        audit_text = seed.read_text(errors="replace")
        print(f"SEED flipped BODY3ROWS-STRUCTURE-NAMED in {seed}")

    d = BIN.read_bytes() if BIN.exists() else b""
    sha = hashlib.sha256(d).hexdigest()
    check("efi size 323584 sha MATCH", len(d) == 323584 and sha == PE_SHA, f"len={len(d)} sha={sha[:12]}")

    opens = offs(d, b"<DSIInitSequence>"); closes = offs(d, b"</DSIInitSequence>"); xmls = offs(d, b"<?xml")
    check("opens/closes/xmls", opens == [213822,228737,234218,239219,244143,249037]
          and closes == [213856,228784,234517,239461,244379,249189]
          and xmls == [211892,224460,230033,235034,239958,244854], opens)
    S, E, X0 = opens[2], opens[3], xmls[2]
    sl = d[S:E]; hdr = d[X0:S]; inner_s = S + 17; close_s = closes[2]; inner = d[inner_s:close_s]
    check("slice/header bounds", (S, E, len(sl), X0, len(hdr)) == (234218, 239219, 5001, 230033, 4185)
          and b"<PanelName>AMB667UM06</PanelName>" in hdr, f"slice={len(sl)} hdr={len(hdr)}")
    check("hdr first200 verbatim", hdr[:200].decode() ==
          '<?xml version="1.0" encoding="utf-8"?><PanelName>AMB667UM06</PanelName>'
          '<PanelDescription>LSI Single DSI Command Mode Panel (1080x2400 24bpp)</PanelDescription>'
          '<Group id="Active Timing"> <HorizontalAct')
    check("slice first200 verbatim", sl[:200].decode() ==
          '<DSIInitSequence>05 11 00\nFF 0A\n29 F0 5A 5A\n29 35 00\n29 F0 A5 A5\n'
          '29 2A 00 00 04 37\n29 2B 00 00 09 5F\n29 F0 5A 5A\n29 FC 5A 5A\n29 E5 13\n'
          '29 ED 00 4C\n29 F0 A5 A5\n29 FC A5 A5\n29 F0 5A 5A\n29 53 20\n29 51 03 ')

    lines = inner.decode().splitlines()
    rows, pos = [], inner_s
    for ln in lines:
        toks = ln.split(); rows.append((pos, len(toks), len(ln), " ".join(toks[:4]))); pos += len(ln) + 1
    check("rows 23 offsets/lens/first4", rows == EXP_ROWS, f"rows={len(rows)}")
    check("row token lengths", [r[1] for r in rows] == EXP_LENS, [r[1] for r in rows])
    check("row19 full", lines[18] == "29 B9 00 80 E8 09 00 00 00 11 03", lines[18])
    fc = Counter(ln.split()[0] for ln in lines)
    check("first-token counts 29x19 FFx2 05x1 FEx1", fc == Counter({"29":19,"FF":2,"05":1,"FE":1}), dict(fc))
    check("second-token F0 x8", Counter(ln.split()[1] for ln in lines)["F0"] == 8)
    check("hex/text/LF sums", sum(r[1] for r in rows) == 94 and sum(r[2] for r in rows) == 259
          and inner.count(b"\n") == 23 and len(inner) == 282, f"hex={sum(r[1] for r in rows)} text={sum(r[2] for r in rows)}")

    post = xmls[3] - (close_s + 18)  # next <?xml minus close-tag end
    segs = [17, len(inner), 18, post, E - xmls[3]]
    check("accounting 17+282+18+499+4185=5001", segs == [17,282,18,499,4185] and sum(segs) == len(sl), segs)
    check("own XML extent 4502", (close_s + 18) - X0 == 4502, (close_s + 18) - X0)
    check("post-close term+strings segment", d[close_s+18:close_s+18+17] == b"<DSITermSequence>"
          and d.find(b"S6E3FA9_AMS667UK01_FHD_octa_init", close_s+18) == 234864
          and xmls[3] == 235034, d[close_s+18:close_s+18+17])

    for tok in ["BODY3ROWS-STRUCTURE-NAMED", f"DISPLAYDXE_EFI_SHA={PE_SHA}", "DISPLAYDXE_EFI_SIZE=323584",
                "BODY3ROWS_OPEN=234218", "BODY3ROWS_CLOSE=234517", "BODY3ROWS_SLICE=5001",
                "BODY3ROWS_INNER=282", "BODY3ROWS_ROWS=23", "BODY3ROWS_HEXBYTES=94",
                "BODY3ROWS_LENS=3,2,4,3,4,6,6,4,4,3,4,4,4,4,3,4,4,4,11,4,2,4,3",
                "BODY3ROWS_TOK29=19", "BODY3ROWS_TOKFF=2", "BODY3ROWS_PANEL=AMB667UM06",
                "BODY3ROWS_XML=230033", "BODY3ROWS_NEXTOPEN=239219", "17+282+18+499+4185=5001"]:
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
