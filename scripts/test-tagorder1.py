#!/usr/bin/env python3
"""TAGORDER1 harness: live re-decode asserts TAGORDER1-AUDIT.md actuals (stdlib only).
--seed flips TAGORDER-ORDER-NAMED in a scratch copy of the audit -> FAIL rc1 (expected).
Scratch tmp/phase-tagorder1/ self-cleaned every run.
Slot method: off=254776+46*i; string=d[off:off+46].split(NUL,1)[0] ASCII.
XML order: live <DSITiming...> open tags in hdr3 block [230033,234218), first occurrence each.
"""
import argparse, hashlib, pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-tagorder1"
AUDIT = ROOT / "TAGORDER1-AUDIT.md"
TAGDSI = ROOT / "TAGDSI1-AUDIT.md"
HDR3 = ROOT / "HDR3TIMING1-AUDIT.md"
BIN = pathlib.Path("/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi")
PE_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
FIRST, STRIDE = 254776, 46
HDR3_LO, HDR3_HI = 230033, 234218
EXPECTED_SLOTS = ["DSITimingHSZeroOverride","DSITimingHSZeroValue","DSITimingHSExitOverride","DSITimingHSExitValue","DSITimingHSPrepareOverride","DSITimingHSPrepareValue","DSITimingHSTrailOverride","DSITimingHSTrailValue","DSITimingHSRequestOverride","DSITimingHSRequestValue","DSITimingCLKZeroOverride","DSITimingCLKZeroValue","DSITimingCLKTrailOverride","DSITimingCLKTrailValue","DSITimingCLKPrepareOverride","DSITimingCLKPrepareValue","DSITimingCLKPreOverride","DSITimingCLKPreValue","DSITimingCLKPostOverride","DSITimingCLKPostValue","DSITimingTASureOverride","DSITimingTASureValue","DSITimingTAGoOverride","DSITimingTAGoValue","DSITimingTAGetOverride","DSITimingTAGetValue"]
EXPECTED_XML = ["DSITimingCLKZeroOverride","DSITimingCLKPrepareOverride","DSITimingCLKTrailOverride","DSITimingHSExitOverride","DSITimingHSZeroOverride","DSITimingHSPrepareOverride","DSITimingHSTrailOverride","DSITimingHSRequestOverride","DSITimingTASureOverride","DSITimingTAGoOverride","DSITimingTAGetOverride","DSITimingCLKZeroValue","DSITimingCLKPrepareValue","DSITimingCLKTrailValue","DSITimingHSExitValue","DSITimingHSZeroValue","DSITimingHSPrepareValue","DSITimingHSTrailValue","DSITimingHSRequestValue","DSITimingTASureValue","DSITimingTAGoValue","DSITimingTAGetValue","DSITimingCLKPreOverride","DSITimingCLKPostOverride","DSITimingCLKPreValue","DSITimingCLKPostValue"]
CHECKS = []

def check(name, cond, detail=""):
    CHECKS.append((name, bool(cond), str(detail)))
    print(f"{'PASS' if cond else 'FAIL'} {name} {detail}".rstrip())

def section(text, start, end):
    if start not in text: return ""
    rest = text.split(start, 1)[1]
    return rest.split(end, 1)[0] if end in rest else rest

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true"); args = ap.parse_args()
    audit_text = AUDIT.read_text(errors="replace") if AUDIT.exists() else ""
    if args.seed:
        seed = SCRATCH / "seed" / "TAGORDER1-AUDIT.md"; seed.parent.mkdir(parents=True, exist_ok=True)
        seed.write_text(audit_text.replace("TAGORDER-ORDER-NAMED", "TAGORDER-SEEDFLIP"))
        audit_text = seed.read_text(errors="replace")
        print(f"SEED flipped TAGORDER-ORDER-NAMED in {seed}")

    d = BIN.read_bytes() if BIN.exists() else b""
    sha = hashlib.sha256(d).hexdigest()
    check("efi size 323584 sha MATCH", len(d) == 323584 and sha == PE_SHA, f"len={len(d)} sha={sha[:12]}")

    def dec(i):
        o = FIRST + STRIDE * i
        return o, d[o:o+STRIDE].split(b"\x00", 1)[0].decode("ascii", "replace")
    live_slots = [(i, *dec(i)) for i in range(53, 79)]  # (slot, offset, string)
    check("live slots 53-78 x26 == TAGDSI1 strings, offsets 254776+46*slot",
          [(i, s) for i, _, s in live_slots] == list(zip(range(53, 79), EXPECTED_SLOTS))
          and [o for _, o, _ in live_slots] == [FIRST + STRIDE * i for i in range(53, 79)]
          and live_slots[0] == (53, 257214, "DSITimingHSZeroOverride")
          and live_slots[-1] == (78, 258364, "DSITimingTAGetValue"), len(live_slots))
    check("slots 53-78 non-empty unique printable NUL-terminated",
          all(s and all(32 <= ord(c) < 127 for c in s) and d[o+len(s)] == 0 for _, o, s in live_slots)
          and len({s for _, _, s in live_slots}) == 26, "")

    s1 = section(audit_text, "## 1.", "## 2.")
    rows1 = [(int(a), int(b), c) for a, b, c in re.findall(r"^\|(\d+)\|(\d+)\|([A-Za-z0-9]+)\|$", s1, re.M)]
    check("audit S1 slot table == live x26", rows1 == live_slots, len(rows1))

    blk = d[HDR3_LO:HDR3_HI]
    xml_order, xml_off = [], {}
    for mm in re.finditer(rb"<(DSITiming[A-Za-z0-9]+)", blk):
        n = mm.group(1).decode("ascii")
        if n not in xml_off:
            xml_order.append(n); xml_off[n] = HDR3_LO + mm.start()
    check("hdr3 live DSITiming open tags x26 exact XML order", xml_order == EXPECTED_XML, len(xml_order))

    slot_names = [s for _, _, s in live_slots]
    exp_pos = [(p, 53+p, slot_names[p], xml_order[p], xml_off[xml_order[p]],
                "MATCH" if slot_names[p] == xml_order[p] else "differ") for p in range(26)]
    match_pos = [e[0] for e in exp_pos if e[5] == "MATCH"]
    prefix = 0
    for a, b in zip(slot_names, xml_order):
        if a == b: prefix += 1
        else: break
    check("live positional matches x3 pos 6,11,13 slots 59,64,66 prefix 0",
          match_pos == [6, 11, 13] and [53+p for p in match_pos] == [59, 64, 66] and prefix == 0,
          f"matches={match_pos} prefix={prefix}")

    s2 = section(audit_text, "## 2.", "## 3.")
    rows2 = [(int(a), int(b), c, e, int(f), g) for a, b, c, e, f, g in
             re.findall(r"^\|(\d+)\|(\d+)\|([A-Za-z0-9]+)\|([A-Za-z0-9]+)\|(\d+)\|(MATCH|differ)\|$", s2, re.M)]
    check("audit S2 positional table == live compare x26", rows2 == exp_pos, len(rows2))

    check("first divergence pos0 slot53 verbatim",
          exp_pos[0] == (0, 53, "DSITimingHSZeroOverride", "DSITimingCLKZeroOverride", 232406, "differ")
          and "position: `0`" in audit_text and "slot: `53` @`257214`, slot string `DSITimingHSZeroOverride`" in audit_text
          and "XML tag name @232406: `DSITimingCLKZeroOverride`" in audit_text, exp_pos[0])
    check("sorted-set equal 26/26 unique each unmatched 0",
          len(set(slot_names)) == 26 and len(set(xml_order)) == 26
          and sorted(slot_names) == sorted(xml_order)
          and not (set(slot_names) - set(xml_order)) and not (set(xml_order) - set(slot_names)), "")

    td = TAGDSI.read_text(errors="replace") if TAGDSI.exists() else ""
    hd = HDR3.read_text(errors="replace") if HDR3.exists() else ""
    check("source TAGDSI1 method + flagged slots 53-78 present",
          "254776" in td and "TAGDSI_TIMING_SLOTS=53-78" in td and "TAGDSI_DSI_TIMING=26" in td
          and all(f"{i}:{s}" in td for i, s in zip(range(53, 79), EXPECTED_SLOTS)), "")
    check("source HDR3TIMING1 token + 13 Value names + TAGDSI1 XML order names present",
          "HDR3TIMING_DSITIMING_PAIRS=26" in hd
          and all(n in hd for n in EXPECTED_XML if n.endswith("Value"))
          and all(n in td for n in EXPECTED_XML), "")

    for tok in ["TAGORDER-ORDER-NAMED", f"DISPLAYDXE_EFI_SHA={PE_SHA}", "DISPLAYDXE_EFI_SIZE=323584",
                "TAGORDER_SHA=MATCH", "TAGORDER_STRIDE=46", "TAGORDER_FIRST=254776",
                "TAGORDER_SLOTS=53-78", "TAGORDER_SLOT_COUNT=26", "TAGORDER_SLOTS_MATCH_TAGDSI1=MATCH",
                "TAGORDER_PREFIX_IDENTICAL=0", "TAGORDER_POSITIONAL_MATCHES=3",
                "TAGORDER_POSITIONAL_MATCH_POSITIONS=6,11,13", "TAGORDER_POSITIONAL_MATCH_SLOTS=59,64,66",
                "TAGORDER_FIRST_DIVERGENCE_POS=0", "TAGORDER_FIRST_DIVERGENCE_SLOT=53",
                "TAGORDER_SORTED_SET_EQUAL=26/26", "TAGORDER_SET_COUNTS=26,26", "TAGORDER_HDR3_DSITIMING=26"]:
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
