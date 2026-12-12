#!/usr/bin/env python3
"""TAGPANEL1 harness: live re-decode asserts TAGPANEL1-AUDIT.md actuals (stdlib only).
--seed flips TAGPANEL1-SLOTS-NAMED in a scratch copy of the audit -> FAIL rc1 (expected).
Scratch tmp/phase-tagpanel1/ self-cleaned every run.
Slot method: off=254776+46*i; string=d[off:off+46].split(NUL,1)[0] ASCII; repr-quoted in audit.
Overlap: exact whole-string equality vs HDR3TIMING1 §1 core list (18 tags).
"""
import argparse, ast, hashlib, pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-tagpanel1"
AUDIT = ROOT / "TAGPANEL1-AUDIT.md"
TAGOTHER1 = ROOT / "TAGOTHER1-AUDIT.md"
HDR3 = ROOT / "HDR3TIMING1-AUDIT.md"
BIN = pathlib.Path("/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi")
PE_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
FIRST, END, STRIDE = 254776, 261262, 46
EXPECTED_SELECTED = {1: (254822, "PanelOrientation", "Panel"), 2: (254868, "InterfaceColorFormat", "Panel"),
                     7: (255098, "HorizontalActive", "Active"), 8: (255144, "VerticalActive", "Active"),
                     16: (255512, "BorderColor", "Panel"), 17: (255558, "UnderflowColor", "Panel"),
                     21: (255742, "PanelId", "Panel")}
EXPECTED_NEIGHBOURS = [(7, "pred", 6, 255052, "HorizontalSyncSkew", -46), (7, "succ", 8, 255144, "VerticalActive", 46),
                       (16, "pred", 15, 255466, "VerticalBottomBorder", -46), (16, "succ", 17, 255558, "UnderflowColor", 46)]
EXPECTED_HDR3_CORE = ["HorizontalActive", "HorizontalFrontPorch", "HorizontalBackPorch", "HorizontalSyncPulse",
                      "HorizontalSyncSkew", "HorizontalLeftBorder", "HorizontalRightBorder", "VerticalActive",
                      "VerticalFrontPorch", "VerticalBackPorch", "VerticalSyncPulse", "VerticalSyncSkew",
                      "VerticalTopBorder", "VerticalBottomBorder",
                      "DSIRefreshRate", "DSIBitClockFrequency", "DSITEvSyncStartPos", "DSITEvSyncInitVal"]
PANEL_TOKENS = ["Panel", "Direction", "Color", "Format"]
CHECKS = []

def check(name, cond, detail=""):
    CHECKS.append((name, bool(cond), str(detail)))
    print(f"{'PASS' if cond else 'FAIL'} {name} {detail}".rstrip())

def section(text, start, end):
    return text.split(start, 1)[1].split(end, 1)[0] if start in text and end in text.split(start, 1)[1] else ""

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true"); args = ap.parse_args()
    audit_text = AUDIT.read_text(errors="replace") if AUDIT.exists() else ""
    if args.seed:
        seed = SCRATCH / "seed" / "TAGPANEL1-AUDIT.md"; seed.parent.mkdir(parents=True, exist_ok=True)
        seed.write_text(audit_text.replace("TAGPANEL1-SLOTS-NAMED", "TAGPANEL1-SEEDFLIP"))
        audit_text = seed.read_text(errors="replace")
        print(f"SEED flipped TAGPANEL1-SLOTS-NAMED in {seed}")

    d = BIN.read_bytes() if BIN.exists() else b""
    sha = hashlib.sha256(d).hexdigest()
    check("efi size 323584 sha MATCH", len(d) == 323584 and sha == PE_SHA, f"len={len(d)} sha={sha[:12]}")

    def dec(i):
        o = FIRST + STRIDE * i
        return o, d[o:o + STRIDE].split(b"\x00", 1)[0].decode("ascii", "replace")

    slots_lt = [dec(i) for i in range(1000) if FIRST + STRIDE * i < END]
    slots_incl = [dec(i) for i in range(1000) if FIRST + STRIDE * i <= END]
    check("strict <261262 slots x141 MATCH TAGOTHER1", len(slots_lt) == 141, len(slots_lt))
    check("inclusive <=261262 slots x142 MATCH TAGOTHER1", len(slots_incl) == 142, len(slots_incl))
    tagother_text = TAGOTHER1.read_text(errors="replace") if TAGOTHER1.exists() else ""
    check("TAGOTHER1 audit tokens 141/142 present",
          all(t in tagother_text for t in ["TAGOTHER_SLOTS_LT_END=141", "TAGOTHER_SLOTS_INCLUSIVE=142"]), "")

    other = [(i, o, s) for i, (o, s) in enumerate(slots_incl) if not s.startswith("DSI") and not s.startswith("EDP")]
    check("other slots x41 indices 0-21,49-50,113-129",
          [i for i, _, _ in other] == list(range(0, 22)) + [49, 50] + list(range(113, 130)), len(other))
    active = [i for i, _, s in other if "Active" in s]
    panel = [(i, s) for i, _, s in other if any(t in s for t in PANEL_TOKENS)]
    tok_counts = {t: sum(t in s for _, _, s in other) for t in PANEL_TOKENS}
    check("Active-class == [7,8]", active == [7, 8], active)
    check("panel-class == [1,2,16,17,21] tokens 2/0/3/1",
          [i for i, _ in panel] == [1, 2, 16, 17, 21]
          and tok_counts == {"Panel": 2, "Direction": 0, "Color": 3, "Format": 1}, (panel, tok_counts))

    for i, (o, s, cls) in EXPECTED_SELECTED.items():
        lo, ls = dec(i)
        exp_cls = "Active" if i in active else "Panel"
        check(f"slot {i} live offset/string/repr exact no-trailing-space",
              (lo, ls) == (o, s) and repr(ls) == repr(s) and not ls.endswith(" ")
              and lo == FIRST + STRIDE * i and d[lo + len(ls)] == 0
              and all(32 <= ord(c) < 127 for c in ls) and cls == exp_cls, (lo, repr(ls)))

    hdr3_text = HDR3.read_text(errors="replace") if HDR3.exists() else ""
    sec1 = section(hdr3_text, "## 1.", "## 2.")
    core_parsed = [a.strip() for a, _, _, _ in re.findall(r"^\|([^|]+)\|\s*(\d+)\s*\|\s*(\d+)\s*\|([^|]+)\|$", sec1, re.M)
                   if a.strip() != "tag"]
    check("HDR3TIMING1 §1 core list parsed == expected x18", core_parsed == EXPECTED_HDR3_CORE, len(core_parsed))
    overlap = {i: ("MATCH" if EXPECTED_SELECTED[i][1] in set(core_parsed) else "NO-MATCH") for i in EXPECTED_SELECTED}
    check("selected∩core == [7,8] count 2", [i for i, t in overlap.items() if t == "MATCH"] == [7, 8], overlap)

    sec_sel = section(audit_text, "<!--SELECTED-BEGIN-->", "<!--SELECTED-END-->")
    rows_sel = [(int(a), int(b), ast.literal_eval(c), dd, e) for a, b, c, dd, e in
                re.findall(r"^\|(\d+)\|(\d+)\|('[^']*')\|([^|]+)\|([^|]+)\|$", sec_sel, re.M)]
    exp_sel = [(i, o, s, cls, overlap[i]) for i, (o, s, cls) in sorted(EXPECTED_SELECTED.items())]
    check("audit selected table == live x7 (slot/offset/repr/class/hdr3 MATCH-NO-MATCH)", rows_sel == exp_sel, len(rows_sel))

    sec_n = section(audit_text, "<!--NEIGHBOUR-BEGIN-->", "<!--NEIGHBOUR-END-->")
    rows_n = [(int(a), b, int(c), int(dd), ast.literal_eval(e), int(f)) for a, b, c, dd, e, f in
              re.findall(r"^\|(\d+)\|([^|]+)\|(\d+)\|(\d+)\|('[^']*')\|(-?\d+)\|$", sec_n, re.M)]
    check("audit neighbour table == expected x4 (anchor/relation/slot/offset/repr/delta)", rows_n == EXPECTED_NEIGHBOURS, len(rows_n))
    for anchor, rel, i, o, s, delta in EXPECTED_NEIGHBOURS:
        lo, ls = dec(i); ao, _ = dec(anchor)
        check(f"neighbour anchor{anchor} {rel} slot{i} live+arithmetic 254776+46*i delta{delta}",
              (lo, ls) == (o, s) and lo == FIRST + STRIDE * i and lo - ao == delta and abs(delta) == STRIDE
              and (rel == "pred" and i == anchor - 1 or rel == "succ" and i == anchor + 1)
              and repr(ls) == repr(s) and not ls.endswith(" "), (lo, repr(ls), lo - ao))

    for tok in ["TAGPANEL1-SLOTS-NAMED", f"DISPLAYDXE_EFI_SHA={PE_SHA}", "DISPLAYDXE_EFI_SIZE=323584",
                "TAGPANEL1_SHA=MATCH", "TAGPANEL1_STRIDE=46", "TAGPANEL1_FIRST=254776", "TAGPANEL1_END_EXCL=261262",
                "TAGPANEL1_SLOTS_LT_END=141", "TAGPANEL1_SLOTS_INCLUSIVE=142", "TAGPANEL1_COUNT_MATCH=MATCH",
                "TAGPANEL1_SELECTED=1,2,7,8,16,17,21", "TAGPANEL1_PANEL_SLOTS=1,2,16,17,21",
                "TAGPANEL1_ACTIVE_SLOTS=7,8", "TAGPANEL1_PANEL_TOKEN=2", "TAGPANEL1_DIRECTION_TOKEN=0",
                "TAGPANEL1_COLOR_TOKEN=3", "TAGPANEL1_FORMAT_TOKEN=1", "TAGPANEL1_HDR3_CORE=18",
                "TAGPANEL1_OVERLAP=2", "TAGPANEL1_OVERLAP_SLOTS=7,8", "TAGPANEL1_NEIGHBOURS=6,8,15,17",
                "TAGPANEL1_NEIGHBOUR_STRIDE=46"]:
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
