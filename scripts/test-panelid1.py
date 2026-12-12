#!/usr/bin/env python3
"""PANELID1 harness: live strings re-extract asserts PANELID1-AUDIT.md actuals (stdlib only).
--seed flips PANELID-SELECTION-EVIDENCED in a scratch copy of the audit -> FAIL rc1 (expected).
Scratch tmp/phase-panelid1/ self-cleaned every run.
"""
import argparse, hashlib, pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-panelid1"
AUDIT = ROOT / "PANELID1-AUDIT.md"
DSIINIT1 = ROOT / "DSIINIT1-AUDIT.md"
BIN = pathlib.Path("/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi")
PE_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
CHECKS = []

def check(name, cond, detail=""):
    CHECKS.append((name, bool(cond), str(detail)))
    print(f"{'PASS' if cond else 'FAIL'} {name} {detail}".rstrip())

def offs(d, tok):
    return [m.start() for m in re.finditer(re.escape(tok), d)]

def runs_of(d):
    return [(m.start(), m.group().decode()) for m in re.finditer(rb"[\x20-\x7e]{4,}", d)]

def window(runs, center):
    return [(o, s) for o, s in runs if o < center + 128 and o + len(s) > center - 128]

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true"); args = ap.parse_args()
    audit_text = AUDIT.read_text(errors="replace") if AUDIT.exists() else ""
    if args.seed:
        seed = SCRATCH / "seed" / "PANELID1-AUDIT.md"; seed.parent.mkdir(parents=True, exist_ok=True)
        seed.write_text(audit_text.replace("PANELID-SELECTION-EVIDENCED", "PANELID-SEEDFLIP"))
        audit_text = seed.read_text(errors="replace")
        print(f"SEED flipped PANELID-SELECTION-EVIDENCED in {seed}")

    d = BIN.read_bytes() if BIN.exists() else b""
    sha = hashlib.sha256(d).hexdigest()
    check("efi size 323584 sha MATCH DSIINIT1", len(d) == 323584 and sha == PE_SHA
          and PE_SHA in DSIINIT1.read_text(errors="replace"), f"len={len(d)} sha={sha[:12]}")

    exp_counts = {b"read_id": [], b"panel_id": [], b"PanelId": [255742], b"id_read": [],
                  b"AMB667UM06": [210344, 210425, 229256, 229334, 229518, 229707, 230082],
                  b"UM06": [210350, 210431, 229262, 229340, 229524, 229713, 230088],
                  b"get_panel": [], b"match": [190608, 196374, 250861, 251373, 251642],
                  b"detect": [174749, 180816, 181291, 183332]}
    for tok, exp in exp_counts.items():
        check(f"census {tok.decode()} count={len(exp)} offsets", offs(d, tok) == exp, offs(d, tok))

    amb = offs(d, b"AMB667UM06")
    check("AMB dist to open3 234218", [a - 234218 for a in amb] == [-23874, -23793, -4962, -4884, -4700, -4511, -4136])
    check("AMB in body3 header [230033,234218) only 230082",
          [a for a in amb if 230033 <= a < 234218] == [230082])
    check("first AMB outside hdr3 = 210344",
          next(a for a in amb if not (230033 <= a < 234218)) == 210344)
    check("lcd_id/Panel ID corroboration", offs(d, b"lcd_id")[:1] == [196397] and offs(d, b"Panel ID") == [196577]
          and offs(d, b"panel id") == [183345])

    runs = runs_of(d)
    win_a = window(runs, 210344)
    check("winA AMB-outside 2 runs exact", win_a == [
        (210336, "S6E3FA9_AMB667UM06_FHD_cmd"),
        (210404, "ss_dsi_panel_S6E3FA9_AMB667UM06_FHD:")], win_a)
    win_b = window(runs, 255742)
    check("winB PanelId 6 runs exact", win_b == [
        (255604, "InvertDataPolarity"), (255650, "InvertVsyncPolairty"),
        (255696, "InvertHsyncPolarity"), (255742, "PanelId"),
        (255788, "DSIRefreshRate"), (255834, "DSIDynamicRefreshRates")], win_b)
    win_c = window(runs, 196532)
    check("winC select cluster 11 runs exact", win_c == [
        (196393, "%a: lcd_id : 0x%06x"),
        (196414, "%a: found supported panel: %d"),
        (196445, "%a: can not find supported panel, NEXT..: %d"),
        (196491, "%a: choose last panel %d"),
        (196517, "%a -- "), (196525, "%a ++"),
        (196532, "samsung_panel_select_xml_data"),
        (196562, "%a: Selected - Panel ID : %d "),
        (196593, "%a --"), (196606, "get_display_pmic_type"),
        (196628, "DisplayDriverLib: Type: 0x%02x, Mode : %d, ")], win_c)
    adj = [(o, s) for o, s in runs if o == 196361]
    check("adjacent match run exact", adj == [(196361, "%a: panel is matched : num(%d)")], adj)
    check("S2 quoted runs total 20 <=20", len(win_a) + len(win_b) + len(win_c) + len(adj) == 20)
    det_run = [s for o, s in runs if o <= 183332 < o + len(s)]
    check("detect 183332 run @183307 contains 'panel id'", det_run
          and det_run[0] == "DisplayDxe: Invalid mode detected for panel id %i!", det_run)

    opens = offs(d, b"<DSIInitSequence>"); xmls = offs(d, b"<?xml")
    check("opens/xmls", opens == [213822, 228737, 234218, 239219, 244143, 249037]
          and xmls == [211892, 224460, 230033, 235034, 239958, 244854], f"{opens} / {xmls}")
    names = [(m.start(), m.group(1).decode()) for m in re.finditer(rb"<PanelName>([^<]{1,80})</PanelName>", d)]
    check("PanelName tag offsets/values", names == [(211934, "VirtioDSI"), (224498, "AMS622MR01"),
          (230071, "AMB667UM06"), (235072, "AMS667UK01"), (239996, "AMS646UJ01"), (244892, "AMS670TA01")], names)
    check("open minus PanelName-value distances",
          [o - (t + 11) for o, (t, _) in zip(opens, names)] == [1877, 4228, 4136, 4136, 4136, 4134])
    pre64 = [d[o - 64:o].decode() for o in opens]
    tail = 'LKPostValue units="integer">0x{BA}</DSITimingCLKPostValue></Group>'
    check("pre-open64 exact strings", pre64 == [
        "Group>        <DisplayPrimaryFlags>0x2</DisplayPrimaryFlags>    ",
        "os></Group><DisplayPrimaryFlags>0x01000000</DisplayPrimaryFlags>",
        tail.format(BA="0F"), tail.format(BA="10"), tail.format(BA="10"), tail.format(BA="10")], pre64)
    check("PanelId=0 in all headers", all(d[x:o].count(b"PanelId") == 0 for x, o in zip(xmls, opens)))

    for tok in ["PANELID-SELECTION-EVIDENCED", f"DISPLAYDXE_EFI_SHA={PE_SHA}", "DISPLAYDXE_EFI_SIZE=323584",
                "PANELID_COUNTS=read_id:0,panel_id:0,PanelId:1,id_read:0,AMB667UM06:7,UM06:7,get_panel:0,match:5,detect:4",
                "PANELID_AMB_OFFS=210344,210425,229256,229334,229518,229707,230082",
                "PANELID_AMB_DIST_OPEN3=-23874,-23793,-4962,-4884,-4700,-4511,-4136",
                "PANELID_PANELID_OFF=255742",
                "PANELID_MATCH_OFFS=190608,196374,250861,251373,251642",
                "PANELID_DETECT_OFFS=174749,180816,181291,183332",
                "PANELID_OPENS=213822,228737,234218,239219,244143,249037",
                "PANELID_TRUE_PANELS=VirtioDSI,AMS622MR01,AMB667UM06,AMS667UK01,AMS646UJ01,AMS670TA01",
                "210336 S6E3FA9_AMB667UM06_FHD_cmd", "255742 PanelId",
                "196532 samsung_panel_select_xml_data", "196361 %a: panel is matched : num(%d)"]:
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
