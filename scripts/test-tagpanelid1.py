#!/usr/bin/env python3
"""TAGPANELID1 harness: live re-decode/re-scan asserts TAGPANELID1-AUDIT.md (stdlib only).
--seed flips TAGPANELID-CONTEXT-NAMED in a scratch copy of the audit -> FAIL rc1 (expected).
Scratch tmp/phase-tagpanelid1/ self-cleaned every run.
Census: case-sensitive ASCII whole-file; class tag-table-slot (254776+46*i, i 0..141)
vs XML-body envelope [<?xml_i, close_i+18) paired in file order.
"""
import argparse, ast, hashlib, pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-tagpanelid1"
AUDIT = ROOT / "TAGPANELID1-AUDIT.md"
TAGPANEL1 = ROOT / "TAGPANEL1-AUDIT.md"
TAGTABLE1 = ROOT / "TAGTABLE1-AUDIT.md"
HDR3 = ROOT / "HDR3TIMING1-AUDIT.md"
DSIXML1 = ROOT / "DSIXML1-AUDIT.md"
BIN = pathlib.Path("/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi")
PE_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
FIRST, END, STRIDE, CLOSE_TAG = 254776, 261262, 46, b"</DSIInitSequence>"
EXPECTED_SLOTS = {18: (255604, "InvertDataPolarity"), 19: (255650, "InvertVsyncPolairty"),
                  20: (255696, "InvertHsyncPolarity"), 21: (255742, "PanelId"),
                  22: (255788, "DSIRefreshRate"), 23: (255834, "DSIDynamicRefreshRates"),
                  24: (255880, "DSIBitClockFrequency")}
EXPECTED_STARTS = [211892, 224460, 230033, 235034, 239958, 244854]
EXPECTED_OPENS = [213822, 228737, 234218, 239219, 244143, 249037]
EXPECTED_CLOSES = [213856, 228784, 234517, 239461, 244379, 249189]
EXPECTED_ENDS = [c + len(CLOSE_TAG) for c in EXPECTED_CLOSES]
EXPECTED_HITS = [255742]
CHECKS = []

def check(name, cond, detail=""):
    CHECKS.append((name, bool(cond), str(detail)))
    print(f"{'PASS' if cond else 'FAIL'} {name} {detail}".rstrip())

def section(text, start, end):
    return text.split(start, 1)[1].split(end, 1)[0] if start in text and end in text.split(start, 1)[1] else ""

def hits(d, needle):
    out, i = [], 0
    while (j := d.find(needle, i)) >= 0:
        out.append(j); i = j + 1
    return out

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true"); args = ap.parse_args()
    audit_text = AUDIT.read_text(errors="replace") if AUDIT.exists() else ""
    if args.seed:
        seed = SCRATCH / "seed" / "TAGPANELID1-AUDIT.md"; seed.parent.mkdir(parents=True, exist_ok=True)
        seed.write_text(audit_text.replace("TAGPANELID-CONTEXT-NAMED", "TAGPANELID-SEEDFLIP"))
        audit_text = seed.read_text(errors="replace")
        print(f"SEED flipped TAGPANELID-CONTEXT-NAMED in {seed}")

    d = BIN.read_bytes() if BIN.exists() else b""
    sha = hashlib.sha256(d).hexdigest()
    check("efi size 323584 sha MATCH", len(d) == 323584 and sha == PE_SHA, f"len={len(d)} sha={sha[:12]}")

    def dec(i):
        o = FIRST + STRIDE * i
        return o, d[o:o + STRIDE].split(b"\x00", 1)[0].decode("ascii", "replace")

    for i, (o, s) in EXPECTED_SLOTS.items():
        lo, ls = dec(i)
        check(f"slot {i} live offset/string/repr exact no-trailing-space",
              (lo, ls) == (o, s) and repr(ls) == repr(s) and not ls.endswith(" ")
              and lo == FIRST + STRIDE * i and d[lo + len(ls)] == 0
              and all(32 <= ord(c) < 127 for c in ls), (lo, repr(ls)))

    tagpanel1_text = TAGPANEL1.read_text(errors="replace") if TAGPANEL1.exists() else ""
    tagtable1_text = TAGTABLE1.read_text(errors="replace") if TAGTABLE1.exists() else ""
    check("slot21 MATCH TAGPANEL1 selected row verbatim",
          "|21|255742|'PanelId'|Panel|NO-MATCH|" in tagpanel1_text
          and dec(21) == (255742, "PanelId"), "")
    check("TAGTABLE1 bounds tokens present",
          all(t in tagtable1_text for t in ["TAGTABLE_FIRST=254776", "TAGTABLE_END_EXCL=261262",
                                             "TAGTABLE_STRIDE=46"]), "")

    sec_slots = section(audit_text, "<!--SLOTS-BEGIN-->", "<!--SLOTS-END-->")
    rows_slots = [(int(a), int(b), ast.literal_eval(c)) for a, b, c in
                  re.findall(r"^\|(\d+)\|(\d+)\|('[^']*')\|$", sec_slots, re.M)]
    exp_slots = [(i, o, s) for i, (o, s) in sorted(EXPECTED_SLOTS.items())]
    check("audit slots table == live x7 (slot/offset/repr)", rows_slots == exp_slots, len(rows_slots))

    starts, opens, closes = hits(d, b"<?xml"), hits(d, b"<DSIInitSequence>"), hits(d, CLOSE_TAG)
    check("DSIXML <?xml starts/opens/closes live exact x6",
          starts == EXPECTED_STARTS and opens == EXPECTED_OPENS and closes == EXPECTED_CLOSES,
          (starts, opens, closes))
    segments = [(starts[i], closes[i] + len(CLOSE_TAG)) for i in range(6)] if len(starts) == len(closes) == 6 else []
    check("XML-body envelopes S_i ends exact, all before tag table",
          [e for _, e in segments] == EXPECTED_ENDS and bool(segments)
          and all(e <= FIRST for _, e in segments)
          and all(s <= o < e for (s, e), o in zip(segments, opens)), segments)
    dsixml_text = DSIXML1.read_text(errors="replace") if DSIXML1.exists() else ""
    check("DSIXML1 opens token present",
          "DSIXML_OPENS=213822,228737,234218,239219,244143,249037" in dsixml_text, "")
    hdr3_text = HDR3.read_text(errors="replace") if HDR3.exists() else ""
    check("HDR3TIMING1 no-PanelID basis present",
          "No `PanelID`/`PanelId`/`panel_id` token exists in the block" in hdr3_text, "")

    panel_hits = hits(d, b"PanelId")
    slot_starts = {FIRST + STRIDE * i for i in range(142)}
    def classify(o):
        if o in slot_starts:
            return "tag-table-slot"
        if any(s <= o < e for s, e in segments):
            return "XML-body"
        return "other"
    classes = [classify(o) for o in panel_hits]
    counts = {c: classes.count(c) for c in ("tag-table-slot", "XML-body", "other")}
    check("PanelId whole-file hits x1 @255742 class 1/0/0",
          panel_hits == EXPECTED_HITS and counts == {"tag-table-slot": 1, "XML-body": 0, "other": 0},
          (panel_hits, counts))

    runs = [(m.start(), m.group(0).decode("ascii")) for m in re.finditer(rb"[\x20-\x7e]{4,}", d) if b"PanelId" in m.group(0)]
    check("sole printable run containing PanelId == 'PanelId' @255742",
          runs == [(255742, "PanelId")], runs)

    sec_c = section(audit_text, "<!--CENSUS-BEGIN-->", "<!--CENSUS-END-->")
    rows_c = [(int(a), int(b), cc, int(dd), ast.literal_eval(e)) for a, b, cc, dd, e in
              re.findall(r"^\|(\d+)\|(\d+)\|([^|]+)\|(\d+)\|('[^']*')\|$", sec_c, re.M)]
    exp_c = [(idx, o, classify(o), runs[0][0] if runs else -1, runs[0][1] if runs else "")
             for idx, o in enumerate(EXPECTED_HITS)] if runs else []
    check("audit census table == live x1 (hit/offset/class/run@run)", rows_c == exp_c, len(rows_c))

    check("value tokens x0: PanelId= / <PanelId> / </PanelId> / PanelID / panel_id",
          hits(d, b"PanelId=") == [] and hits(d, b"<PanelId>") == [] and hits(d, b"</PanelId>") == []
          and hits(d, b"PanelID") == [] and hits(d, b"panel_id") == [], "")
    per_body = [d[s:e].count(b"PanelId") for s, e in segments]
    check("per-body PanelId counts [0,0,0,0,0,0] bodies_with=0",
          per_body == [0] * 6, per_body)

    for tok in ["TAGPANELID-CONTEXT-NAMED", f"DISPLAYDXE_EFI_SHA={PE_SHA}", "DISPLAYDXE_EFI_SIZE=323584",
                "TAGPANELID1_SHA=MATCH", "TAGPANELID1_STRIDE=46", "TAGPANELID1_FIRST=254776",
                "TAGPANELID1_END_EXCL=261262", "TAGPANELID1_SLOTS=18,19,20,21,22,23,24",
                "TAGPANELID1_SLOT21_AT=255742", "TAGPANELID1_SLOT21_MATCH=MATCH",
                "TAGPANELID1_PANELID_HITS=1", "TAGPANELID1_PANELID_AT=255742",
                "TAGPANELID1_CLASS_TAGTABLE=1", "TAGPANELID1_CLASS_XMLBODY=0", "TAGPANELID1_CLASS_OTHER=0",
                "TAGPANELID1_PANELID_EQ=0", "TAGPANELID1_PANELID_XMLTAG=0", "TAGPANELID1_PANELID_CAPS=0",
                "TAGPANELID1_PANEL_ID_LOWER=0", "TAGPANELID1_BODIES=6", "TAGPANELID1_BODIES_WITH_PANELID=0",
                "TAGPANELID1_XML_STARTS=211892,224460,230033,235034,239958,244854",
                "TAGPANELID1_XML_OPENS=213822,228737,234218,239219,244143,249037",
                "TAGPANELID1_XML_CLOSES=213856,228784,234517,239461,244379,249189"]:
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
