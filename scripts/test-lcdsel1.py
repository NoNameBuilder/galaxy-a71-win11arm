#!/usr/bin/env python3
"""LCDSEL1 harness: live strings re-extract asserts LCDSEL1-AUDIT.md actuals (stdlib only).
--seed flips LCDSEL-SEQUENCE-NAMED in a scratch copy of the audit -> FAIL rc1 (expected).
Scratch tmp/phase-lcdsel1/ self-cleaned every run.
"""
import argparse, hashlib, pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-lcdsel1"
AUDIT = ROOT / "LCDSEL1-AUDIT.md"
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
    return [(o, s) for o, s in runs if o < center + 256 and o + len(s) > center - 256]

def span_runs(runs, lo, hi):
    return [(o, s) for o, s in runs if o < hi and o + len(s) > lo]

PRIMARY = [
    (196143, "%a: power_down function is null"),
    (196176, "%a panel_list_max : %d ++ "),
    (196204, "samsung_check_support_panel"),
    (196232, "%a DSIDriver_MinimalInit fail"),
    (196263, "%a mipi_error_flag fail. PBA booting."),
    (196302, "ddi_id: 0x%x"),
    (196316, "%a: valid_bit_mask(%06x) expect_data(%06x) "),
    (196361, "%a: panel is matched : num(%d)"),
    (196393, "%a: lcd_id : 0x%06x"),
    (196414, "%a: found supported panel: %d"),
    (196445, "%a: can not find supported panel, NEXT..: %d"),
    (196491, "%a: choose last panel %d"),
    (196517, "%a -- "),
    (196525, "%a ++"),
    (196532, "samsung_panel_select_xml_data"),
    (196562, "%a: Selected - Panel ID : %d "),
    (196593, "%a --"),
    (196606, "get_display_pmic_type"),
    (196628, "DisplayDriverLib: Type: 0x%02x, Mode : %d, "),
    (196672, " [PPS] %02x "),
    (196685, " [R%02xh]"),
    (196695, " [R%02xh] : "),
    (196708, "%02x "),
    (196716, "[R%02xh] "),
    (196726, "NULL Function"),
    (196741, "send_display_on_cmd ++"),
    (196765, "send_display_on_cmd --"),
    (196789, "display on read 0A : 0x%02x"),
    (196818, "display on read E3 : 0x%02x"),
]
SECOND_FULL = [
    (197877, "read_ddi_id_cont --"),
    (197898, "Default init function"),
    (197921, "Default prepare read function"),
    (197952, "Default power up function"),
    (197979, "Default power down function"),
    (198008, "%a: failed MDP_GetBootServiceVariable"),
    (198047, "update_cmdline"),
    (198062, "%a: Failed to set boot service variable <>. Returned "),
    (198117, "%a: ndx=%d, Append lcd_id :%a"),
    (198148, "update_cmdline_ddi_id"),
    (198248, " lcd_id=0x"),
    (198268, " lcd_id2=0x"),
    (198300, "DevicePathUtilities.c"),
    (198322, "DevicePath != ((void *) 0)"),
    (198349, "Node != ((void *) 0)"),
    (198370, "(Length >= sizeof (EFI_DEVICE_PATH_PROTOCOL)) && (Length < 0x00010000)"),
    (198441, "Size != ((void *) 0)"),
    (198462, "PrintLib.c"),
    (198473, "(((UINTN) (StartOfBuffer)) & 0x01) == 0"),
    (198513, "(((UINTN) (FormatString)) & 0x01) == 0"),
]
ID_SUBSET = [
    (197656, "read_ddi_id ++: num_panel=%d"),
    (197686, "read_ddi_id[%d]: id1: 0x%02x, id2: 0x%02x, id3: 0x%02x type: 0x%02x color: 0x%02x"),
    (197785, "read_ddi_id_cont ++: num_panel=%d"),
    (197820, "read_ddi_id_cont: id1: 0x%02x, id2: 0x%02x, id3: 0x%02x"),
    (197877, "read_ddi_id_cont --"),
    (197921, "Default prepare read function"),
    (198062, "%a: Failed to set boot service variable <>. Returned "),
    (198117, "%a: ndx=%d, Append lcd_id :%a"),
    (198148, "update_cmdline_ddi_id"),
    (198248, " lcd_id=0x"),
    (198268, " lcd_id2=0x"),
]
EXP_0X = [(196310, "0x%x"), (196406, "0x%06x"), (196652, "0x%02x"), (196810, "0x%02x"),
          (196839, "0x%02x"), (197708, "0x%02x"), (197721, "0x%02x"), (197734, "0x%02x"),
          (197747, "0x%02x"), (197761, "0x%02x"), (197843, "0x%02x"), (197856, "0x%02x"),
          (197869, "0x%02x"), (198256, "0x"), (198277, "0x")]

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true"); args = ap.parse_args()
    audit_text = AUDIT.read_text(errors="replace") if AUDIT.exists() else ""
    if args.seed:
        seed = SCRATCH / "seed" / "LCDSEL1-AUDIT.md"; seed.parent.mkdir(parents=True, exist_ok=True)
        seed.write_text(audit_text.replace("LCDSEL-SEQUENCE-NAMED", "LCDSEL-SEEDFLIP"))
        audit_text = seed.read_text(errors="replace")
        print(f"SEED flipped LCDSEL-SEQUENCE-NAMED in {seed}")

    d = BIN.read_bytes() if BIN.exists() else b""
    sha = hashlib.sha256(d).hexdigest()
    check("efi size 323584 sha MATCH", len(d) == 323584 and sha == PE_SHA, f"len={len(d)} sha={sha[:12]}")

    exp_toks = {b"lcd_id": [196397, 198136, 198249, 198269],
                b"samsung_panel_select_xml_data": [196532],
                b"Selected - Panel ID": [196566], b"Selected-Panel-ID": [],
                b"Selected": [196566], b"Panel ID": [196577], b"PanelId": [255742],
                b"matched": [196374], b"NEXT": [196479], b"choose last": [196495]}
    for tok, exp in exp_toks.items():
        check(f"census {tok.decode()} count={len(exp)} offsets", offs(d, tok) == exp, offs(d, tok))

    runs = runs_of(d)
    w_lcd, w_sel, w_pd = window(runs, 196397), window(runs, 196532), window(runs, 196566)
    check("win counts lcd196397=19 samsung196532=23 selected196566=24",
          (len(w_lcd), len(w_sel), len(w_pd)) == (19, 23, 24), (len(w_lcd), len(w_sel), len(w_pd)))
    union = span_runs(runs, 196141, 196822)
    check("combined span [196141,196822) 681B <=8KiB exact 29 runs", 196822 - 196141 == 681 and union == PRIMARY,
          f"span={196822-196141} runs={len(union)}")
    check("primary window runs subset of union", set(w_lcd) <= set(union) and set(w_sel) <= set(union) and set(w_pd) <= set(union))

    second = span_runs(runs, 197880, 198525)
    check("second union [197880,198525) 645B exact 20 runs", 198525 - 197880 == 645 and second == SECOND_FULL,
          f"span={198525-197880} runs={len(second)}")
    check("ID subset exact (gap4+second7)", ID_SUBSET == [r for r in runs if r[0] in {o for o, _ in ID_SUBSET}])
    gap_quoted = [r for r in ID_SUBSET if r[0] in (197656, 197686, 197785, 197820)]
    check("gap [196822,197880) quoted 4 in no token window",
          [o for o, _ in gap_quoted] == [197656, 197686, 197785, 197820]
          and all(o not in {x for x, _ in w_lcd + w_sel + w_pd} for o, _ in gap_quoted))
    sec_quoted = {o for o, _ in ID_SUBSET}
    omitted = [o for o, _ in second if o not in sec_quoted]
    check("second omitted 13 offsets exact",
          omitted == [197898, 197952, 197979, 198008, 198047, 198300, 198322, 198349, 198370, 198441, 198462, 198473, 198513],
          omitted)
    check("total quoted runs 40 <=40", len(PRIMARY) + len(ID_SUBSET) == 40)

    got_0x = [(o + m.start(), m.group()) for o, s in PRIMARY + ID_SUBSET
              for m in re.finditer(r"0x[0-9a-fA-F%x]*", s)]
    check("0x list exact 15 in quoted runs", got_0x == EXP_0X, got_0x)
    concrete = [(o, m.group()) for o, s in PRIMARY + ID_SUBSET
                for m in re.finditer(r"0x[0-9a-fA-F]{2,}", s)]
    check("concrete 0x constants x0 in quoted runs", concrete == [], concrete)

    opens = offs(d, b"<DSIInitSequence>"); xmls = offs(d, b"<?xml")
    check("opens/xmls", opens == [213822, 228737, 234218, 239219, 244143, 249037]
          and xmls == [211892, 224460, 230033, 235034, 239958, 244854], f"{opens} / {xmls}")
    check("PanelId=0 in all headers", all(d[x:o].count(b"PanelId") == 0 for x, o in zip(xmls, opens)))

    for tok in ["LCDSEL-SEQUENCE-NAMED", f"DISPLAYDXE_EFI_SHA={PE_SHA}", "DISPLAYDXE_EFI_SIZE=323584",
                "LCDSEL_OFFS=lcd_id=196397,198136,198249,198269;samsung_panel_select_xml_data=196532;Selected=196566;PanelId=255742",
                "LCDSEL_SPAN=196141-196822:681B:runs29", "LCDSEL_QUOTED=29+11=40",
                "LCDSEL_0X=0x%x:1,0x%06x:1,0x%02x:11,0xbare:2,total15,concrete0",
                "LCDSEL_SECOND_UNION=197880-198525:645B:runs20:quoted7:omitted13",
                "LCDSEL_GAP=196822-197880:1058B",
                "196532 samsung_panel_select_xml_data", "196393 %a: lcd_id : 0x%06x",
                "196361 %a: panel is matched : num(%d)", "196302 ddi_id: 0x%x",
                "197686 read_ddi_id[%d]: id1: 0x%02x, id2: 0x%02x, id3: 0x%02x type: 0x%02x color: 0x%02x",
                "198248  lcd_id=0x", "198117 %a: ndx=%d, Append lcd_id :%a"]:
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
