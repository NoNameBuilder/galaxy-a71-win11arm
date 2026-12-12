#!/usr/bin/env python3
"""PREOPEN3_1 harness: live re-extract asserts PREOPEN3_1-AUDIT.md actuals (stdlib only).
--seed flips PREOPEN3-A71HDR-NAMED in a scratch copy of the audit -> FAIL rc1 (expected).
Scratch tmp/phase-preopen3/ self-cleaned every run.
"""
import argparse, hashlib, pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-preopen3"
AUDIT = ROOT / "PREOPEN3_1-AUDIT.md"
BIN = pathlib.Path("/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi")
PE_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
CHECKS = []

def check(name, cond, detail=""):
    CHECKS.append((name, bool(cond), str(detail)))
    print(f"{'PASS' if cond else 'FAIL'} {name} {detail}".rstrip())

def offs(d, tok):
    return [m.start() for m in re.finditer(re.escape(tok), d)]

def runs_of(seg, base):
    return [(base + m.start(), len(m.group()), m.group().decode()) for m in re.finditer(rb"[\x20-\x7e]{4,}", seg)]

W1_FIRST = 'nteger">0x27</DSITimingCLKZeroValue> <DSITimingCLKPrepareValue units="integer">0x0A</DSITimingCLKPrepareValue> <DSITimin'
W1_LAST = ' units="integer">0x3B</DSITimingCLKPreValue> <DSITimingCLKPostValue units="integer">0x0F</DSITimingCLKPostValue></Group>'
W4_LAST = ' units="integer">0x3B</DSITimingCLKPreValue> <DSITimingCLKPostValue units="integer">0x10</DSITimingCLKPostValue></Group>'

def val_off(d, name, val, lo, hi):
    m = re.search(rf"<{name}(?:[^>]*)>({re.escape(val)})</{name}>", d[lo:hi].decode(errors="replace"))
    return (lo + m.start(1)) if m else None

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true"); args = ap.parse_args()
    audit_text = AUDIT.read_text(errors="replace") if AUDIT.exists() else ""
    if args.seed:
        seed = SCRATCH / "seed" / "PREOPEN3_1-AUDIT.md"; seed.parent.mkdir(parents=True, exist_ok=True)
        seed.write_text(audit_text.replace("PREOPEN3-A71HDR-NAMED", "PREOPEN3-SEEDFLIP"))
        audit_text = seed.read_text(errors="replace")
        print(f"SEED flipped PREOPEN3-A71HDR-NAMED in {seed}")

    d = BIN.read_bytes() if BIN.exists() else b""
    sha = hashlib.sha256(d).hexdigest()
    check("efi size 323584 sha MATCH", len(d) == 323584 and sha == PE_SHA, f"len={len(d)} sha={sha[:12]}")

    opens = offs(d, b"<DSIInitSequence>"); xmls = offs(d, b"<?xml")
    check("opens/xmls exact", opens == [213822, 228737, 234218, 239219, 244143, 249037]
          and xmls == [211892, 224460, 230033, 235034, 239958, 244854], f"{opens} / {xmls}")

    open3, open4 = opens[2], opens[3]
    wa, wb = open3 - 1000, open3
    seg = d[wa:wb]
    check("window bounds 233218..234218 len1000", (wa, wb, len(seg)) == (233218, 234218, 1000), (wa, wb, len(seg)))
    print_ = sum(1 for x in seg if 0x20 <= x <= 0x7E)
    check("window profile print1000 zero0 lf0", (print_, seg.count(0), seg.count(b"\n")) == (1000, 0, 0),
          (print_, seg.count(0), seg.count(b"\n")))
    runs = runs_of(seg, wa)
    check("window 1 run exact meta/first120/last120 <=40",
          len(runs) == 1 and runs[0][0] == 233218 and runs[0][1] == 1000
          and runs[0][2][:120] == W1_FIRST and runs[0][2][-120:] == W1_LAST, runs[:1])
    check("window run strings quoted in audit", W1_FIRST in audit_text and W1_LAST in audit_text)
    for tok in (b"AMB667UM06", b"PanelName", b"HorizontalActive", b"VerticalActive", b"1080", b"2400", b"<?xml", b"<DSIInitSequence>"):
        check(f"in-window {tok.decode()} x0", seg.count(tok) == 0, seg.count(tok))
    check("in-window </Group> @234210 + seg ends </Group>",
          offs(seg, b"</Group>") == [992] and wa + 992 == 234210 and seg[-8:] == b"</Group>", wa + 992 if seg.count(b"</Group>") else None)
    tags = re.findall(r"</?([A-Za-z][A-Za-z0-9_]*)", seg.decode())
    check("window tag names DSITiming*/Group only",
          set(tags) <= {"Group"} | {t for t in tags if t.startswith("DSITiming")} and "Group" in tags and "DSITimingCLKPostValue" in tags, sorted(set(tags)))

    # extended hdr3 run census: window run is run#4 subsegment (start+813)
    hdr = d[xmls[2]:open3]
    hruns = [(o, ln) for o, ln, _ in runs_of(hdr, xmls[2])]
    check("hdr3 runs 4 exact (230033/2341,232375/4,232380/24,232405/1813)",
          hruns == [(230033, 2341), (232375, 4), (232380, 24), (232405, 1813)], hruns)
    check("window = hdr3 run#4 last1000 (run4+813..open3)",
          hruns[3][0] + 813 == wa and hruns[3][0] + hruns[3][1] == wb
          and hdr[(hruns[3][0] - xmls[2]) + 813:] == seg)
    check("block start <?xml @230033 + PanelName tag230071 val230082",
          xmls[2] == 230033 and offs(d[230033:open3], b"<PanelName>") == [38] and 230033 + 38 == 230071
          and offs(d[230033:open3], b"AMB667UM06") == [49] and 230033 + 49 == 230082,
          (offs(d[230033:open3], b"<PanelName>"), offs(d[230033:open3], b"AMB667UM06")))
    check("hdr3 name is AMB667UM06", d[230082:230082 + 10] == b"AMB667UM06")
    check("hdr3 1080/2400 offsets exact",
          [xmls[2] + o for o in offs(hdr, b"1080")] == [230157, 230256]
          and [xmls[2] + o for o in offs(hdr, b"2400")] == [230162, 230711, 232233, 232278],
          ([xmls[2] + o for o in offs(hdr, b"1080")], [xmls[2] + o for o in offs(hdr, b"2400")]))
    check("hdr3 HAct val230256 VAct val230711",
          val_off(d, "HorizontalActive", "1080", xmls[2], open3) == 230256
          and val_off(d, "VerticalActive", "2400", xmls[2], open3) == 230711,
          (val_off(d, "HorizontalActive", "1080", xmls[2], open3), val_off(d, "VerticalActive", "2400", xmls[2], open3)))
    check("window start mid-word nteger (cut inside run#4)",
          runs[0][2].startswith("nteger") and wa - hruns[3][0] == 813, runs[0][2][:12])

    # preceding segment class before block start
    pre = d[228802:230033]
    check("pre-block segment prev-body tail: first run @228802 TLMMGPIODefaultHigh",
          runs_of(pre, 228802)[:1] and runs_of(pre, 228802)[0][0] == 228802
          and runs_of(pre, 228802)[0][2].startswith("<TLMMGPIODefaultHigh"), runs_of(pre, 228802)[:1])
    check("pre-block </Group> @229064 + last code run @230007 dlen",
          228802 + offs(pre, b"</Group>")[0] == 229064 and d[230007:230007 + 24] == b"dlen (%d), data_idx (%d)",
          (228802 + offs(pre, b"</Group>")[0] if offs(pre, b"</Group>") else None, d[230007:230031]))

    # symmetry window before open#4
    sa, sb = open4 - 1000, open4
    sseg = d[sa:sb]; sruns = runs_of(sseg, sa)
    check("sym window bounds 238219..239219 len1000 print1000 zero0 lf0",
          (sa, sb, len(sseg)) == (238219, 239219, 1000)
          and sum(1 for x in sseg if 0x20 <= x <= 0x7E) == 1000 and sseg.count(0) == 0 and sseg.count(b"\n") == 0, (sa, sb))
    check("sym 1 run exact meta/first120/last120 <=10",
          len(sruns) == 1 and sruns[0][0] == 238219 and sruns[0][1] == 1000
          and sruns[0][2][:120] == W1_FIRST and sruns[0][2][-120:] == W4_LAST, sruns[:1])
    check("sym run strings quoted in audit", W4_LAST in audit_text)
    for tok in (b"AMS667UK01", b"1080", b"2400", b"HorizontalActive", b"PanelName"):
        check(f"sym in-window {tok.decode()} x0", sseg.count(tok) == 0, sseg.count(tok))
    check("sym </Group> @239211 + ends </Group>",
          offs(sseg, b"</Group>") == [992] and sa + 992 == 239211 and sseg[-8:] == b"</Group>", sa + 992)
    diffs = [i for i in range(1000) if seg[i] != sseg[i]]
    check("windows diff exactly rel966,967 abs234184,234185 bytes 0Fvs10",
          diffs == [966, 967] and [wa + i for i in diffs] == [234184, 234185]
          and seg[966:968] == b"0F" and sseg[966:968] == b"10", (diffs, seg[966:968], sseg[966:968]))
    hdr4 = d[xmls[3]:open4]
    check("hdr4 mirror: xml235034 name235083 HActVal235257 VActVal235712",
          xmls[3] == 235034 and [xmls[3] + o for o in offs(hdr4, b"AMS667UK01")] == [235083]
          and val_off(d, "HorizontalActive", "1080", xmls[3], open4) == 235257
          and val_off(d, "VerticalActive", "2400", xmls[3], open4) == 235712,
          ([xmls[3] + o for o in offs(hdr4, b"AMS667UK01")],
           val_off(d, "HorizontalActive", "1080", xmls[3], open4), val_off(d, "VerticalActive", "2400", xmls[3], open4)))
    check("both windows end exactly at opens (</Group>|<DSIInitSequence>)",
          hruns[3][0] + hruns[3][1] == open3 and d[open3:open3 + 17] == b"<DSIInitSequence>"
          and d[sb:sb + 17] == b"<DSIInitSequence>" and runs_of(d[open3:open3 + 30], open3)[0][2].startswith("<DSIInitSequence>05 11 00"))

    for tok in ["PREOPEN3-A71HDR-NAMED", f"DISPLAYDXE_EFI_SHA={PE_SHA}", "DISPLAYDXE_EFI_SIZE=323584",
                "PREOPEN3_OPEN3=234218", "PREOPEN3_WIN_START=233218", "PREOPEN3_WIN_END=234218", "PREOPEN3_WIN_LEN=1000",
                "PREOPEN3_RUNS=1", "PREOPEN3_RUN_AT=233218", "PREOPEN3_RUN_LEN=1000", "PREOPEN3_PRINT=1000",
                "PREOPEN3_ZERO=0", "PREOPEN3_LF=0", "PREOPEN3_INWIN_AMB667UM06=0", "PREOPEN3_INWIN_PANELNAME=0",
                "PREOPEN3_INWIN_HACT=0", "PREOPEN3_INWIN_VACT=0", "PREOPEN3_INWIN_1080=0", "PREOPEN3_INWIN_2400=0",
                "PREOPEN3_BLOCK_START=230033", "PREOPEN3_HDR3_PANELNAME_TAG=230071", "PREOPEN3_HDR3_PANELNAME_AT=230082",
                "PREOPEN3_GROUP_CLOSE_AT=234210", "PREOPEN3_HDR3_1080_AT=230157,230256",
                "PREOPEN3_HDR3_2400_AT=230162,230711,232233,232278", "PREOPEN3_HDR3_HACT_VAL=230256",
                "PREOPEN3_HDR3_VACT_VAL=230711", "PREOPEN3_SYM_WIN_START=238219", "PREOPEN3_SYM_WIN_END=239219",
                "PREOPEN3_SYM_RUNS=1", "PREOPEN3_SYM_RUN_AT=238219", "PREOPEN3_SYM_GROUP_CLOSE_AT=239211",
                "PREOPEN3_SYM_INWIN_AMS667UK01=0", "PREOPEN3_SYM_INWIN_1080=0", "PREOPEN3_SYM_INWIN_2400=0",
                "PREOPEN3_SYM_INWIN_HACT=0", "PREOPEN3_SYM_HDR4_XML=235034", "PREOPEN3_SYM_PANELNAME_AT=235083",
                "PREOPEN3_SYM_HACT_VAL=235257", "PREOPEN3_SYM_VACT_VAL=235712",
                "PREOPEN3_WIN_DIFF_AT=234184,234185", "PREOPEN3_WIN_DIFF_BYTES=0Fvs10"]:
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
