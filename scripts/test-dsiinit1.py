#!/usr/bin/env python3
"""DSIINIT1 harness: live strings re-extract asserts DSIINIT1-AUDIT.md actuals (stdlib only).
--seed flips DSIINIT-SEQUENCE-EVIDENCED in a scratch copy of the audit -> FAIL rc1 (expected).
Scratch tmp/phase-dsiinit1/ self-cleaned every run.
"""
import argparse, hashlib, pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-dsiinit1"
AUDIT = ROOT / "DSIINIT1-AUDIT.md"
BIN = pathlib.Path("/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi")
SIMPLEFB1 = ROOT / "SIMPLEFB1-AUDIT.md"
PE_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
CHECKS = []

def check(name, cond, detail=""):
    CHECKS.append((name, bool(cond), str(detail)))
    print(f"{'PASS' if cond else 'FAIL'} {name} {detail}".rstrip())

def offs(d, tok):
    return [m.start() for m in re.finditer(re.escape(tok), d)]

def win_runs(d, tok):
    hit = d.find(tok.encode()); lo, hi = max(0, hit - 128), min(len(d), hit + 128)
    runs = [(m.start(), m.group().decode()) for m in re.finditer(rb"[\x20-\x7e]{4,}", d)
            if m.start() < hi and m.end() > lo]
    return hit, lo, hi, runs

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true"); args = ap.parse_args()
    audit_text = AUDIT.read_text(errors="replace") if AUDIT.exists() else ""
    if args.seed:
        seed = SCRATCH / "seed" / "DSIINIT1-AUDIT.md"; seed.parent.mkdir(parents=True, exist_ok=True)
        seed.write_text(audit_text.replace("DSIINIT-SEQUENCE-EVIDENCED", "DSIINIT-SEEDFLIP"))
        audit_text = seed.read_text(errors="replace")
        print(f"SEED flipped DSIINIT-SEQUENCE-EVIDENCED in {seed}")

    d = BIN.read_bytes() if BIN.exists() else b""
    sha = hashlib.sha256(d).hexdigest()
    check("efi size 323584 sha MATCH SIMPLEFB1", len(d) == 323584 and sha == PE_SHA
          and PE_SHA in SIMPLEFB1.read_text(errors="replace"), f"len={len(d)} sha={sha[:12]}")

    exp = {"DSIInitSequence": (14, 0), "samsung_panel": (3, 0), "mdp": (3, 0), "dsi": (34, 0),
           "panel_": (34, 0), "init_sequence": (0, 0), "S6E3FA9": (14, 0)}
    for tok, (a, u) in exp.items():
        check(f"count {tok} ascii={a} utf16le={u}", d.count(tok.encode()) == a
              and d.count(tok.encode("utf-16le")) == u,
              f"ascii={d.count(tok.encode())} utf16le={d.count(tok.encode('utf-16le'))}")

    check("DSIInitSequence all offsets", offs(d, b"DSIInitSequence") == [
        183020, 213823, 213858, 228738, 228786, 234219, 234519, 239220, 239463, 244144, 244381, 249038, 249191, 259652])
    check("samsung_panel offsets", offs(d, b"samsung_panel") == [195554, 196089, 196532])
    check("mdp offsets", offs(d, b"mdp") == [191765, 192101, 192437])
    check("dsi first/last", offs(d, b"dsi")[0] == 188748 and offs(d, b"dsi")[-1] == 211303)
    check("panel_ first/last", offs(d, b"panel_")[0] == 195562 and offs(d, b"panel_")[-1] == 244829)
    check("S6E3FA9 first/last GOP1=14", offs(d, b"S6E3FA9")[0] == 210112 and offs(d, b"S6E3FA9")[-1] == 235015)

    h1, lo1, hi1, r1 = win_runs(d, "DSIInitSequence")
    check("window1 DSIInitSequence@183020 [182892,183148)", (h1, lo1, hi1) == (183020, 182892, 183148) and r1 == [
        (183020, "DSIInitSequence"), (183036, "DSITermSequence"), (183052, "I2CInitSequence"),
        (183068, "I2CTermSequence"),
        (183084, "MDPLib: MDPPlatformConfigure(MDPPLATFORM_CONFIG_GETPANELCONFIG) failed!")], r1)
    h2, lo2, hi2, r2 = win_runs(d, "samsung_panel")
    check("window2 samsung_panel@195554 [195426,195682)", (h2, lo2, hi2) == (195554, 195426, 195682) and r2 == [
        (195421, "[%04x] : %08x %08x %08x %08x"),
        (195451, "=============[END] DSI Reg DUMP=============="),
        (195498, "%a print_out_cnt : %d ERROR"), (195527, "dump_dsi"), (195536, "%a enable : %d++"),
        (195554, "samsung_panel_reset"), (195574, " %a : No reset gpio.."),
        (195597, "DisplayDxe: Locate TLMM protocol failed!"),
        (195639, "DisplayDxe: Locate PMIC_GPIO protocol failed!")], r2)
    check("window runs total <=25", len(r1) + len(r2) <= 25, f"{len(r1)}+{len(r2)}")

    opens = offs(d, b"<DSIInitSequence>"); closes = offs(d, b"</DSIInitSequence>")
    check("XML opens/closes 6+6", opens == [213822, 228737, 234218, 239219, 244143, 249037]
          and closes == [213856, 228784, 234517, 239461, 244379, 249189], f"{opens} / {closes}")
    bodies = [d[o + 17:c] for o, c in zip(opens, closes)]
    check("XML body bytes", [len(b) for b in bodies] == [17, 30, 282, 225, 219, 135],
          [len(b) for b in bodies])
    check("XML body lines", [len([l for l in b.decode().splitlines() if l.strip()]) for b in bodies] == [1, 3, 23, 18, 17, 12])
    check("XML open gaps", [b - a for a, b in zip(opens, opens[1:])] == [14915, 5481, 5001, 4924, 4894])
    check("last4 body head identical", all(bodies[i].startswith(b"05 11 00\nFF 0A\n29 F0 5A 5A\n") for i in range(2, 6)))
    names = [(m.start(), m.group(1).decode()) for m in re.finditer(rb"<PanelName>([^<]{1,80})</PanelName>", d)]
    check("preceding panels", [[n for n in names if n[0] < o][-1][1] for o in opens] ==
          ["VirtioDSI", "AMS622MR01", "AMB667UM06", "AMS667UK01", "AMS646UJ01", "AMS670TA01"])
    terms = offs(d, b"<DSITermSequence>")
    tbodies = [d[o + 17:d.find(b"</DSITermSequence>", o)] for o in terms]
    check("term opens + identical bodies", terms == [234535, 239479, 244397, 249207]
          and len(set(tbodies)) == 1 and len(tbodies[0]) == 34, f"{terms} len={len(tbodies[0]) if tbodies else None}")
    check("samsung gaps", [b - a for a, b in zip(offs(d, b"samsung_panel"), offs(d, b"samsung_panel")[1:])] == [535, 443])

    for tok in ["DSIINIT-SEQUENCE-EVIDENCED", f"DISPLAYDXE_EFI_SHA={PE_SHA}", "DISPLAYDXE_EFI_SIZE=323584",
                "DSIInitSequence ascii=14 utf16le=0", "samsung_panel ascii=3 utf16le=0",
                "mdp ascii=3 utf16le=0", "dsi ascii=34 utf16le=0", "panel_ ascii=34 utf16le=0",
                "init_sequence ascii=0 utf16le=0", "S6E3FA9 ascii=14 utf16le=0",
                "DSIINIT_XML_OPEN=6", "DSIINIT_XML_CLOSE=6", "DSITERM_XML_OPEN=4",
                "14915, 5481, 5001, 4924, 4894", "183020 DSIInitSequence", "195554 samsung_panel_reset"]:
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
