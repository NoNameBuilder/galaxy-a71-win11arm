#!/usr/bin/env python3
"""BODY3HDR1 harness: live strings/parse re-extract asserts BODY3HDR1-AUDIT.md actuals (stdlib only).
--seed flips BODY3HDR-PARTIAL in a scratch copy of the audit -> FAIL rc1 (expected).
Scratch tmp/phase-body3hdr1/ self-cleaned every run.
"""
import argparse, hashlib, pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-body3hdr1"
AUDIT = ROOT / "BODY3HDR1-AUDIT.md"
BIN = pathlib.Path("/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi")
PE_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
CHECKS = []

def check(name, cond, detail=""):
    CHECKS.append((name, bool(cond), str(detail)))
    print(f"{'PASS' if cond else 'FAIL'} {name} {detail}".rstrip())

def offs(d, tok):
    return [m.start() for m in re.finditer(re.escape(tok), d)]

EXP_RUNS = [
    (234218, "<DSIInitSequence>05 11 00"), (234244, "FF 0A"), (234250, "29 F0 5A 5A"),
    (234262, "29 35 00"), (234271, "29 F0 A5 A5"), (234283, "29 2A 00 00 04 37"),
    (234301, "29 2B 00 00 09 5F"), (234319, "29 F0 5A 5A"), (234331, "29 FC 5A 5A"),
    (234343, "29 E5 13"), (234352, "29 ED 00 4C"), (234364, "29 F0 A5 A5"),
    (234376, "29 FC A5 A5"), (234388, "29 F0 5A 5A"), (234400, "29 53 20"),
    (234409, "29 51 03 FF"), (234421, "29 F0 A5 A5"), (234433, "29 F0 5A 5A"),
    (234445, "29 B9 00 80 E8 09 00 00 00 11 03"), (234478, "29 F0 A5 A5"),
    (234490, "FF 6E"), (234496, "FE 00 00 00"), (234508, "29 29 00"),
    (234517, "</DSIInitSequence><DSITermSequence> 05 28 00"), (234562, " FF 14"),
    (234569, " 05 10 00"), (234579, " FF 78"),
    (234586, "</DSITermSequence><Group id='Backlight Configuration'> <BacklightType units='MDP_Panel_BacklightType'>0</BacklightType>"),
    (234706, " <BacklightPmicControlType units='MDP_PmicBacklightControlType'>0</BacklightPmicControlType>"),
    (234799, "</Group>"),
]
EXP_NUMS = [
    (234235, "05"), (234238, "11"), (234241, "00"), (234250, "29"), (234262, "29"),
    (234265, "35"), (234268, "00"), (234271, "29"), (234283, "29"), (234289, "00"),
    (234292, "00"), (234295, "04"), (234298, "37"), (234301, "29"), (234307, "00"),
    (234310, "00"), (234313, "09"), (234319, "29"), (234331, "29"), (234343, "29"),
    (234349, "13"), (234352, "29"), (234358, "00"), (234364, "29"), (234376, "29"),
    (234388, "29"), (234400, "29"), (234403, "53"), (234406, "20"), (234409, "29"),
    (234412, "51"), (234415, "03"), (234421, "29"), (234433, "29"), (234445, "29"),
    (234451, "00"), (234454, "80"), (234460, "09"), (234463, "00"), (234466, "00"),
    (234469, "00"), (234472, "11"), (234475, "03"), (234478, "29"), (234499, "00"),
    (234502, "00"), (234505, "00"), (234508, "29"), (234511, "29"), (234514, "00"),
    (234553, "05"), (234556, "28"), (234559, "00"), (234566, "14"), (234570, "05"),
    (234573, "10"), (234576, "00"), (234583, "78"), (234688, "0"), (234770, "0"),
]
NUM_COMPACT = ",".join(f"{v}@{o}" for o, v in EXP_NUMS)

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true"); args = ap.parse_args()
    audit_text = AUDIT.read_text(errors="replace") if AUDIT.exists() else ""
    if args.seed:
        seed = SCRATCH / "seed" / "BODY3HDR1-AUDIT.md"; seed.parent.mkdir(parents=True, exist_ok=True)
        seed.write_text(audit_text.replace("BODY3HDR-PARTIAL", "BODY3HDR-SEEDFLIP"))
        audit_text = seed.read_text(errors="replace")
        print(f"SEED flipped BODY3HDR-PARTIAL in {seed}")

    d = BIN.read_bytes() if BIN.exists() else b""
    sha = hashlib.sha256(d).hexdigest()
    check("efi size 323584 sha MATCH", len(d) == 323584 and sha == PE_SHA, f"len={len(d)} sha={sha[:12]}")

    opens = offs(d, b"<DSIInitSequence>")
    check("opens exact + body3 open/gap", opens == [213822, 228737, 234218, 239219, 244143, 249037]
          and opens[2] == 234218 and opens[3] - opens[2] == 5001, opens)
    check("body3 close", offs(d, b"</DSIInitSequence>")[2] == 234517)

    o = opens[2] if len(opens) > 2 else 234218
    seg = d[o:o + 600]
    check("window bounds len600", o == 234218 and len(seg) == 600)

    runs = [(o + m.start(), m.group().decode()) for m in re.finditer(rb"[\x20-\x7e]{4,}", seg)]
    check("runs 30 exact <=30", runs == EXP_RUNS and len(runs) == 30, len(runs))
    for off, txt in EXP_RUNS:
        check(f"audit run line {off}", f"{off} `{txt}`" in audit_text)

    check("timing names ci=0 all", all(len(re.findall(re.escape(t), seg, re.I)) == 0
          for t in (b"Active", b"Timing", b"Width", b"Height", b"Clock")))

    attrs = [(o + m.start(), m.group()) for m in re.finditer(rb"(?:id|units)='[^']*'", seg)]
    check("attr tokens exact", attrs == [
        (234611, b"id='Backlight Configuration'"), (234656, b"units='MDP_Panel_BacklightType'"),
        (234733, b"units='MDP_PmicBacklightControlType'")], attrs)

    nums = []
    for off, s in runs:
        nums += [(off + m.start(), m.group()) for m in re.finditer(r"(?<![A-Za-z0-9])\d+(?![A-Za-z0-9])", s)]
    check("pure-number tokens 60 exact", nums == EXP_NUMS and len(nums) == 60, len(nums))
    check("audit compact num list", NUM_COMPACT in audit_text)

    check("1080/2400/4096 absent window", seg.count(b"1080") == 0 and seg.count(b"2400") == 0
          and seg.count(b"4096") == 0)
    check("PanelId/DisplayPrimaryFlags absent window", seg.count(b"PanelId") == 0
          and seg.count(b"DisplayPrimaryFlags") == 0)

    for tok in ["BODY3HDR-PARTIAL", f"DISPLAYDXE_EFI_SHA={PE_SHA}", "DISPLAYDXE_EFI_SIZE=323584",
                "BODY3HDR_OPENS=213822,228737,234218,239219,244143,249037", "BODY3HDR_OPEN3=234218",
                "BODY3HDR_GAP3=5001", "BODY3HDR_CLOSE3=234517", "BODY3HDR_WIN=234218..234818",
                "BODY3HDR_RUNS=30", "BODY3HDR_NUMTOK=60", "BODY3HDR_TIMINGNAME=0",
                "BODY3HDR_1080=N", "BODY3HDR_2400=N", "BODY3HDR_4096=N",
                "BODY3HDR_PANELID=0", "BODY3HDR_DPF=0",
                "234611 id='Backlight Configuration'", "234656 units='MDP_Panel_BacklightType'",
                "234733 units='MDP_PmicBacklightControlType'"]:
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
