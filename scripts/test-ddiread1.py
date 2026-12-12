#!/usr/bin/env python3
"""DDIREAD1 harness: live strings re-extract asserts DDIREAD1-AUDIT.md actuals (stdlib only).
--seed flips DDIREAD-GAP-NAMED in a scratch copy of the audit -> FAIL rc1 (expected).
Scratch tmp/phase-ddiread1/ self-cleaned every run.
"""
import argparse, hashlib, pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-ddiread1"
AUDIT = ROOT / "DDIREAD1-AUDIT.md"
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

GAP_LO, GAP_HI = 196822, 197880
BOUND_BEFORE = (196818, "display on read E3 : 0x%02x")
BOUND_AFTER = (197898, "Default init function")
GAP_START = [
    (196847, "send_display_off_cmd ++"),
    (196872, "send_display_off_cmd --"),
    (196897, "%a ++: ndx=%d"),
    (196912, "displaydriverlib_init"),
    (196934, "%a QUEST HW_REV : 0x%x"),
    (196958, "%a HW_REV : 0x%x, ndx=%d"),
    (196984, "%a --: ndx=%d"),
    (196999, "%a : failed get gEfiSMEMProtocolGuid Protocol"),
    (197046, "Dispaly_Get_Hw_Revsion"),
    (197069, "%a : failed get SMEM_ID_VENDOR0 from smem"),
    (197112, "Display Power Control protocol not available"),
    (197159, "Successfully turned OFF display"),
    (197193, "Display turne OFF Failed"),
    (197220, "%a addr : 0x%x size : 0x%x"),
    (197248, "Samsung_FB_Set_Red_Color"),
    (197273, "%a [R%02xh] SIZE : %d START_ADDR : 0x%x"),
    (197314, "debug_read_register"),
    (197334, "0x%02x "),
    (197342, "%a [R%02xh] END"),
    (197359, "%a Do not send slef mask in ramdump mode.. "),
    (197404, "samsung_send_self_mask"),
    (197427, "%a Do not send slef mask (PBA booting).. "),
    (197470, "%a ++ "),
    (197478, "%a No self mask function. "),
    (197506, "Failed to send max package command"),
    (197542, "Sent max package command"),
    (197568, "0x%08x "),
    (197576, "[R%02xh] response_size: %d"),
    (197604, "--ERROR-- "),
    (197616, "VDD_DATA is null"),
    (197634, "Invalid panel number"),
    (197656, "read_ddi_id ++: num_panel=%d"),
    (197686, "read_ddi_id[%d]: id1: 0x%02x, id2: 0x%02x, id3: 0x%02x type: 0x%02x color: 0x%02x"),
    (197769, "read_ddi_id --"),
    (197785, "read_ddi_id_cont ++: num_panel=%d"),
    (197820, "read_ddi_id_cont: id1: 0x%02x, id2: 0x%02x, id3: 0x%02x"),
    (197877, "read_ddi_id_cont --"),
]
EXP_BEFORE_OFFS = [196695, 196708, 196716, 196726, 196741, 196765, 196789, 196818]
EXP_AFTER_OFFS = [197898, 197921, 197952, 197979]
EXP_UNQUOTED = [196695, 196708, 196716, 196726, 196741, 196765, 196789, 197921, 197952, 197979]
EXP_0X_GAP = [(196952, "0x%x"), (196970, "0x%x"), (197230, "0x%x"), (197242, "0x%x"),
              (197308, "0x%x"), (197334, "0x%02x"), (197568, "0x%08x"),
              (197708, "0x%02x"), (197721, "0x%02x"), (197734, "0x%02x"),
              (197747, "0x%02x"), (197761, "0x%02x"), (197843, "0x%02x"),
              (197856, "0x%02x"), (197869, "0x%02x")]

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true"); args = ap.parse_args()
    audit_text = AUDIT.read_text(errors="replace") if AUDIT.exists() else ""
    if args.seed:
        seed = SCRATCH / "seed" / "DDIREAD1-AUDIT.md"; seed.parent.mkdir(parents=True, exist_ok=True)
        seed.write_text(audit_text.replace("DDIREAD-GAP-NAMED", "DDIREAD-SEEDFLIP"))
        audit_text = seed.read_text(errors="replace")
        print(f"SEED flipped DDIREAD-GAP-NAMED in {seed}")

    d = BIN.read_bytes() if BIN.exists() else b""
    sha = hashlib.sha256(d).hexdigest()
    check("efi size 323584 sha MATCH", len(d) == 323584 and sha == PE_SHA, f"len={len(d)} sha={sha[:12]}")

    exp_toks = {b"read_ddi_id": [197656, 197686, 197769, 197785, 197820, 197877],
                b"read_ddi_id_cont": [197785, 197820, 197877],
                b"[R%02xh]": [196686, 196696, 196716, 197276, 197345, 197576],
                b"display on read": [196789, 196818], b"debug_read_register": [197314],
                b"lcd_id": [196397, 198136, 198249, 198269],
                b"samsung_panel_select_xml_data": [196532], b"Selected": [196566],
                b"PanelId": [255742]}
    for tok, exp in exp_toks.items():
        check(f"census {tok.decode()} count={len(exp)} offsets", offs(d, tok) == exp, offs(d, tok))
    check("0A in-gap bytes =0 (196805 pre-gap)", [o for o in offs(d, b"0A") if GAP_LO <= o < GAP_HI] == [] and 196805 in offs(d, b"0A"))
    check("E3 in-gap bytes =[196834]", [o for o in offs(d, b"E3") if GAP_LO <= o < GAP_HI] == [196834])
    check("[R%02xh] gap tokens", [o for o in offs(d, b"[R%02xh]") if GAP_LO <= o < GAP_HI] == [197276, 197345, 197576])
    check("selection tokens x0 in gap bytes",
          all([o for o in offs(d, t) if GAP_LO <= o < GAP_HI] == [] for t in [b"lcd_id", b"samsung_panel_select_xml_data", b"Selected", b"PanelId"]))

    runs = runs_of(d)
    gap_start = [(o, s) for o, s in runs if GAP_LO <= o < GAP_HI]
    check("gap-start runs exact 37", len(gap_start) == 37 and gap_start == GAP_START, f"runs={len(gap_start)}")
    overlap = [(o, s) for o, s in runs if o < GAP_HI and o + len(s) > GAP_LO]
    check("gap-overlap runs exact 38 =bound_before+gap_start", overlap == [BOUND_BEFORE] + GAP_START, f"runs={len(overlap)}")
    before = [r for r in runs if r[0] < GAP_LO][-1]; after = [r for r in runs if r[0] >= GAP_HI][0]
    check("boundaries exact last-before/first-after-by-start", (before, after) == (BOUND_BEFORE, BOUND_AFTER), f"{before} / {after}")
    check("boundary ends cross gap bounds",
          BOUND_BEFORE[0] + len(BOUND_BEFORE[1]) == 196845 < GAP_HI
          and GAP_START[-1][0] + len(GAP_START[-1][1]) == 197896 > GAP_HI
          and BOUND_AFTER[0] + len(BOUND_AFTER[1]) == 197919,
          (BOUND_BEFORE[0] + len(BOUND_BEFORE[1]), GAP_START[-1][0] + len(GAP_START[-1][1])))

    exp = [(o, s) for o, s in runs if o < GAP_HI + 128 and o + len(s) > GAP_LO - 128]
    check("expanded [196694,198008) 1314B exact 49 runs", GAP_HI + 128 - (GAP_LO - 128) == 1314 and len(exp) == 49, f"runs={len(exp)}")
    check("expanded partition before8/after4 by start",
          [o for o, _ in exp if o < GAP_LO] == EXP_BEFORE_OFFS and [o for o, _ in exp if o >= GAP_HI] == EXP_AFTER_OFFS,
          ([o for o, _ in exp if o < GAP_LO], [o for o, _ in exp if o >= GAP_HI]))
    check("expanded unquoted offsets exact 10 (cap adjustment)", [o for o, _ in exp if o not in {BOUND_BEFORE[0], BOUND_AFTER[0]} and not (GAP_LO <= o < GAP_HI)] == EXP_UNQUOTED, EXP_UNQUOTED)
    quoted = [BOUND_BEFORE] + GAP_START + [BOUND_AFTER]
    check("quoted runs 39 <=40", len(quoted) == 39 and len(quoted) <= 40, len(quoted))

    ddi = [o for o, s in GAP_START if "read_ddi_id" in s]
    regfmt = [o for o, s in GAP_START if "[R%02xh]" in s]
    regname = [o for o, s in GAP_START if "debug_read_register" in s]
    check("class ddi6 exact", ddi == [197656, 197686, 197769, 197785, 197820, 197877], ddi)
    check("class regfmt3 exact", regfmt == [197273, 197342, 197576], regfmt)
    check("class regname1 exact", regname == [197314], regname)
    check("class other27 disjoint", not ({*ddi} & {*regfmt, *regname}) and 37 - len(ddi) - len(regfmt) - len(regname) == 27)
    check("0A/E3 literals x0 in gap-start run texts", [(o, s) for o, s in GAP_START if "0A" in s or "E3" in s] == [])

    got_0x = [(o + m.start(), m.group()) for o, s in GAP_START for m in re.finditer(r"0x[0-9a-fA-F%x]*", s)]
    check("0x gap-start list exact 15", got_0x == EXP_0X_GAP, got_0x)
    concrete_gap = [(o, v) for o, v in got_0x if re.fullmatch(r"0x[0-9a-fA-F]{2,}", v)]
    got_0x_q = [(o + m.start(), m.group()) for o, s in quoted for m in re.finditer(r"0x[0-9a-fA-F%x]*", s)]
    concrete_q = [(o, v) for o, v in got_0x_q if re.fullmatch(r"0x[0-9a-fA-F]{2,}", v)]
    check("concrete 0x constants x0 gap-start and quoted39", concrete_gap == [] and concrete_q == [] and len(got_0x_q) == 16, f"quoted0x={len(got_0x_q)}")

    for tok in ["DDIREAD-GAP-NAMED", f"DISPLAYDXE_EFI_SHA={PE_SHA}", "DISPLAYDXE_EFI_SIZE=323584",
                "DDIREAD_OFFS=read_ddi_id:197656,197686,197769,197785,197820,197877;read_ddi_id_cont:197785,197820,197877",
                "DDIREAD_R02XH=all:196686,196696,196716,197276,197345,197576;gap:197276,197345,197576",
                "DDIREAD_GAP=[196822,197880):1058B:start37:overlap38:expanded49:quoted39",
                "DDIREAD_CLASS=ddi6,regfmt3,regname1,other27",
                "DDIREAD_0X=gapstart15:0x%02x9,0x%x5,0x%08x1,concrete0:quoted39total16",
                "196818 display on read E3 : 0x%02x", "197898 Default init function",
                "197686 read_ddi_id[%d]: id1: 0x%02x, id2: 0x%02x, id3: 0x%02x type: 0x%02x color: 0x%02x",
                "197273 %a [R%02xh] SIZE : %d START_ADDR : 0x%x", "197314 debug_read_register",
                "197769 read_ddi_id --", "197877 read_ddi_id_cont --",
                "197576 [R%02xh] response_size: %d"]:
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
