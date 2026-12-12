#!/usr/bin/env python3
"""DSIXML1 harness: live strings/parse re-extract asserts DSIXML1-AUDIT.md actuals (stdlib only).
--seed flips DSIXML-BODIES-NAMED in a scratch copy of the audit -> FAIL rc1 (expected).
Scratch tmp/phase-dsixml1/ self-cleaned every run.
"""
import argparse, hashlib, pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-dsixml1"
AUDIT = ROOT / "DSIXML1-AUDIT.md"
DSIINIT1 = ROOT / "DSIINIT1-AUDIT.md"
BIN = pathlib.Path("/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi")
PE_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
CHECKS = []

def check(name, cond, detail=""):
    CHECKS.append((name, bool(cond), str(detail)))
    print(f"{'PASS' if cond else 'FAIL'} {name} {detail}".rstrip())

def offs(d, tok):
    return [m.start() for m in re.finditer(re.escape(tok), d)]

def slice_toks(seg):
    out, seen = [], set()
    for m in re.finditer(rb"[A-Za-z][A-Za-z0-9_]{3,}", seg):
        t = m.group().decode()
        if ("S6E3FA9" in t or "samsung_panel" in t or "_panel_" in t or "panel_" in t
                or re.match(r"^(AMS\d|AMB\d|ANA\d|SW\d|PBA_|VirtioDSI)", t) or "AMS" in t or "AMB" in t):
            if t not in seen:
                seen.add(t); out.append(t)
    return out

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true"); args = ap.parse_args()
    audit_text = AUDIT.read_text(errors="replace") if AUDIT.exists() else ""
    if args.seed:
        seed = SCRATCH / "seed" / "DSIXML1-AUDIT.md"; seed.parent.mkdir(parents=True, exist_ok=True)
        seed.write_text(audit_text.replace("DSIXML-BODIES-NAMED", "DSIXML-SEEDFLIP"))
        audit_text = seed.read_text(errors="replace")
        print(f"SEED flipped DSIXML-BODIES-NAMED in {seed}")

    d = BIN.read_bytes() if BIN.exists() else b""
    sha = hashlib.sha256(d).hexdigest()
    check("efi size 323584 sha MATCH DSIINIT1", len(d) == 323584 and sha == PE_SHA
          and PE_SHA in DSIINIT1.read_text(errors="replace"), f"len={len(d)} sha={sha[:12]}")

    opens = offs(d, b"<DSIInitSequence>"); closes = offs(d, b"</DSIInitSequence>")
    xmls = offs(d, b"<?xml")
    check("opens/closes/xmls", opens == [213822, 228737, 234218, 239219, 244143, 249037]
          and closes == [213856, 228784, 234517, 239461, 244379, 249189]
          and xmls == [211892, 224460, 230033, 235034, 239958, 244854], f"{opens} / {closes} / {xmls}")
    check("gaps + slice6 cap", [b - a for a, b in zip(opens, opens[1:])] == [14915, 5481, 5001, 4924, 4894])

    names = [(m.start(), m.group(1).decode()) for m in re.finditer(rb"<PanelName>([^<]{1,80})</PanelName>", d)]
    check("PanelName offsets/values", names == [(211934, "VirtioDSI"), (224498, "AMS622MR01"), (230071, "AMB667UM06"),
          (235072, "AMS667UK01"), (239996, "AMS646UJ01"), (244892, "AMS670TA01")], names)
    descs = [m.group(1).decode() for m in re.finditer(rb"<PanelDescription>([^<]{1,120})</PanelDescription>", d)]
    check("descriptions", descs == ["DSI Model (640x480 24bpp)", "LSI Single DSI Vidoe Mode Panel (1080x1920 24bpp)"]
          + ["LSI Single DSI Command Mode Panel (1080x2400 24bpp)"] * 4, descs)
    check("header lens", [o - x for o, x in zip(opens, xmls)] == [1930, 4277, 4185, 4185, 4185, 4183])

    bodies = [d[o + 17:c] for o, c in zip(opens, closes)]
    check("inner sizes", [len(b) for b in bodies] == [17, 30, 282, 225, 219, 135], [len(b) for b in bodies])
    check("inner hex rows", [len([l for l in b.decode().splitlines() if l.strip()]) for b in bodies] == [1, 3, 23, 18, 17, 12])
    check("xml-to-close tags", [len(re.findall(rb"<[^>]+>", d[x:c + 18])) for x, c in zip(xmls, closes)] == [79, 143, 139, 139, 139, 139])

    slices = [(o, opens[i + 1] if i + 1 < len(opens) else o + 2048) for i, o in enumerate(opens)]
    slice_segs = [d[a:b] for a, b in slices]
    check("slice lens", [b - a for a, b in slices] == [14915, 5481, 5001, 4924, 4894, 2048])
    check("slice tag counts", [len(re.findall(rb"<[^>]+>", s)) for s in slice_segs] == [145, 147, 147, 147, 147, 10],
          [len(re.findall(rb"<[^>]+>", s)) for s in slice_segs])
    s6e_all = offs(d, b"S6E3FA9")
    check("S6E3FA9 all 14 offsets", s6e_all == [210112, 210193, 210336, 210417, 210560, 210641, 229248, 229326,
          229510, 229699, 234864, 234920, 234976, 235015], s6e_all)
    check("slice S6E offsets", [[s6 for s6 in s6e_all if a <= s6 < b] for i, (a, b) in enumerate(slices)] == [
          [], [229248, 229326, 229510, 229699], [234864, 234920, 234976, 235015], [], [], []])
    check("slice S6E counts", [s.count(b"S6E3FA9") for s in slice_segs] == [0, 4, 4, 0, 0, 0])
    exp_toks = [
        ["AMS622MR01"],
        ["PBA_BOOTING_FHD_init", "display_panel_power_up_PBA_BOOTING", "PBA_BOOTING",
         "S6E3FA9_AMB667UM06_FHD_octa_init", "display_panel_power_up_S6E3FA9_AMB667UM06",
         "display_panel_power_down_S6E3FA9_AMB667UM06", "check_support_panel_S6E3FA9_AMB667UM06",
         "panel_type", "panel_color", "AMB667UM06"],
        ["S6E3FA9_AMS667UK01_FHD_octa_init", "display_panel_power_up_S6E3FA9_AMS667UK01",
         "display_panel_power_down_S6E3FA9_AMS667UK01", "check_support_panel_S6E3FA9_AMS667UK01", "AMS667UK01"],
        ["ANA6705_AMS667UK01_FHD_octa_init", "display_panel_power_up_ANA6705_AMS667UK01",
         "display_panel_power_down_ANA6705_AMS667UK01", "check_support_panel_ANA6705_AMS667UK01", "AMS646UJ01"],
        ["ANA6705_AMS670TD01_FHD_octa_init", "display_panel_power_up_ANA6705_AMS670TD01",
         "display_panel_power_down_ANA6705_AMS670TD01", "check_support_panel_ANA6705_AMS670TD01", "AMS670TA01"],
        []]
    got_toks = [slice_toks(s) for s in slice_segs]
    check("slice panel tokens exact (<=12/body)", got_toks == exp_toks and all(len(t) <= 12 for t in got_toks), got_toks)
    check("slice token counts", [len(t) for t in got_toks] == [1, 10, 5, 5, 5, 0])

    runs = [(m.start(), m.group().decode()) for m in re.finditer(rb"[\x20-\x7e]{4,}", d)]
    s6e_runs = [(s, t) for s, t in runs if "S6E3FA9" in t]
    check("S6E runs 14 exact", s6e_runs == [
        (210112, "S6E3FA9_AMS667UK01_FHD_cmd"), (210180, "ss_dsi_panel_S6E3FA9_AMS667UK01_FHD:"),
        (210336, "S6E3FA9_AMB667UM06_FHD_cmd"), (210404, "ss_dsi_panel_S6E3FA9_AMB667UM06_FHD:"),
        (210560, "S6E3FA9_AMB667UM07_FHD_cmd"), (210628, "ss_dsi_panel_S6E3FA9_AMB667UM07_FHD:"),
        (229248, "S6E3FA9_AMB667UM06_FHD_octa_init"), (229303, "display_panel_power_up_S6E3FA9_AMB667UM06"),
        (229485, "display_panel_power_down_S6E3FA9_AMB667UM06"), (229679, "check_support_panel_S6E3FA9_AMB667UM06"),
        (234864, "S6E3FA9_AMS667UK01_FHD_octa_init"), (234897, "display_panel_power_up_S6E3FA9_AMS667UK01"),
        (234951, "display_panel_power_down_S6E3FA9_AMS667UK01"), (234995, "check_support_panel_S6E3FA9_AMS667UK01")], len(s6e_runs))
    check("samsung_panel global + slices 0", offs(d, b"samsung_panel") == [195554, 196089, 196532]
          and [s.count(b"samsung_panel") for s in slice_segs] == [0] * 6)

    hdrs = [d[x:o] for x, o in zip(xmls, opens)]
    check("S6E/samsung in hdr+inner =0 all", all(h.count(b"S6E3FA9") == 0 and h.count(b"samsung_panel") == 0
          and b.count(b"S6E3FA9") == 0 and b.count(b"samsung_panel") == 0 for h, b in zip(hdrs, bodies)))
    check("hdr default/first/selected absent (ci)", all(h.lower().count(t) == 0 for h in hdrs
          for t in (b"default", b"first", b"selected")))
    check("hdr Active=5 timing all", [h.count(b"Active") for h in hdrs] == [5] * 6
          and all(b'<Group id="Active Timing">' in h for h in hdrs))
    check("DisplayPrimaryFlags hdr values", [
          (re.search(rb"<DisplayPrimaryFlags>([^<]+)</DisplayPrimaryFlags>", h).group(1).decode()
           if re.search(rb"<DisplayPrimaryFlags>([^<]+)</DisplayPrimaryFlags>", h) else None) for h in hdrs]
          == ["0x2", "0x01000000", None, None, None, None])

    for tok in ["DSIXML-BODIES-NAMED", f"DISPLAYDXE_EFI_SHA={PE_SHA}", "DISPLAYDXE_EFI_SIZE=323584",
                "DSIXML_OPEN=6", "DSIXML_CLOSE=6", "DSIXML_PANELNAME=6", "DSIXML_S6E3FA9=14",
                "DSIXML_SAMSUNG_PANEL=3", "DSIXML_OPENS=213822,228737,234218,239219,244143,249037",
                "DSIXML_GAPS=14915,5481,5001,4924,4894", "DSIXML_SLICE6_CAP=2048",
                "DSIXML_INNER_ROWS=1,3,23,18,17,12", "DSIXML_XML_TO_CLOSE_TAGS=79,143,139,139,139,139",
                "DSIXML_SLICE_S6E=0,4,4,0,0,0", "DSIXML_SLICE_PANELTOK=1,10,5,5,5,0",
                "DSIXML_TRUE_PANELS=VirtioDSI,AMS622MR01,AMB667UM06,AMS667UK01,AMS646UJ01,AMS670TA01",
                "210112 S6E3FA9_AMS667UK01_FHD_cmd", "234864 S6E3FA9_AMS667UK01_FHD_octa_init"]:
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
