#!/usr/bin/env python3
"""HDR3TIMING1 harness: live re-extract asserts HDR3TIMING1-AUDIT.md actuals (stdlib only).
--seed flips HDR3TIMING-VALUES-NAMED in a scratch copy of the audit -> FAIL rc1 (expected).
Scratch tmp/phase-hdr3timing1/ self-cleaned every run.
"""
import argparse, hashlib, pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-hdr3timing1"
AUDIT = ROOT / "HDR3TIMING1-AUDIT.md"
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

CORE = [  # tag, tag_off, val_off, value
    ("HorizontalActive", 230219, 230256, "1080"),
    ("HorizontalFrontPorch", 230280, 230321, "120"),
    ("HorizontalBackPorch", 230348, 230388, "122"),
    ("HorizontalSyncPulse", 230414, 230454, "121"),
    ("HorizontalSyncSkew", 230480, 230519, "0"),
    ("HorizontalLeftBorder", 230542, 230583, "0"),
    ("HorizontalRightBorder", 230608, 230650, "0"),
    ("VerticalActive", 230676, 230711, "2400"),
    ("VerticalFrontPorch", 230733, 230767, "248"),
    ("VerticalBackPorch", 230792, 230825, "16"),
    ("VerticalSyncPulse", 230848, 230881, "2"),
    ("VerticalSyncSkew", 230903, 230935, "0"),
    ("VerticalTopBorder", 230956, 230989, "0"),
    ("VerticalBottomBorder", 231011, 231047, "0"),
    ("DSIRefreshRate", 231741, 231757, "0x3C0000"),
    ("DSIBitClockFrequency", 231783, 231821, "1176500000"),
    ("DSITEvSyncStartPos", 232213, 232233, "2400"),
    ("DSITEvSyncInitVal", 232259, 232278, "2400"),
]
DSITIMING_VALUES = {  # val_off: value (overrides all True checked separately)
    "DSITimingCLKZeroValue": (233226, "0x27"), "DSITimingCLKPrepareValue": (233297, "0x0A"),
    "DSITimingCLKTrailValue": (233369, "0x0A"), "DSITimingHSExitValue": (233437, "0x27"),
    "DSITimingHSZeroValue": (233503, "0x25"), "DSITimingHSPrepareValue": (233572, "0x0A"),
    "DSITimingHSTrailValue": (233642, "0x0B"), "DSITimingHSRequestValue": (233712, "0x07 "),
    "DSITimingTASureValue": (233782, "0x00 "), "DSITimingTAGoValue": (233847, "0x02"),
    "DSITimingTAGetValue": (233910, "0x04"), "DSITimingCLKPreValue": (234115, "0x3B"),
    "DSITimingCLKPostValue": (234182, "0x0F"),
}
CTX16 = {
    230157: "and Mode Panel (1080x2400 24bpp)</Pa",
    230162: "ode Panel (1080x2400 24bpp)</PanelDe",
    230256: 'ts="Dot Clocks">1080</HorizontalActi',
    230711: 'ts="Dot Clocks">2400</VerticalActive',
    232233: "TEvSyncStartPos>2400</DSITEvSyncStar",
    232278: "ITEvSyncInitVal>2400</DSITEvSyncInit",
}
OWNERS = {230157: "PanelDescription", 230162: "PanelDescription", 230256: "HorizontalActive",
          230711: "VerticalActive", 232233: "DSITEvSyncStartPos", 232278: "DSITEvSyncInitVal"}

def parse_pairs(text, lo):
    out = {}
    for m in re.finditer(r"<([A-Za-z][A-Za-z0-9_]*)((?:\s+[^>]*)?)>([^<]*)</\1>", text):
        out[m.group(1)] = (lo + m.start(), lo + m.start(3), m.group(3))
    return out

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true"); args = ap.parse_args()
    audit_text = AUDIT.read_text(errors="replace") if AUDIT.exists() else ""
    if args.seed:
        seed = SCRATCH / "seed" / "HDR3TIMING1-AUDIT.md"; seed.parent.mkdir(parents=True, exist_ok=True)
        seed.write_text(audit_text.replace("HDR3TIMING-VALUES-NAMED", "HDR3TIMING-SEEDFLIP"))
        audit_text = seed.read_text(errors="replace")
        print(f"SEED flipped HDR3TIMING-VALUES-NAMED in {seed}")

    d = BIN.read_bytes() if BIN.exists() else b""
    sha = hashlib.sha256(d).hexdigest()
    check("efi size 323584 sha MATCH", len(d) == 323584 and sha == PE_SHA, f"len={len(d)} sha={sha[:12]}")

    lo, hi = 230033, 234218
    seg = d[lo:hi]; text = seg.decode(errors="replace")
    check("block bounds 230033..234218 len4185 xml/open",
          (len(seg), seg[:5], d[hi:hi + 17]) == (4185, b"<?xml", b"<DSIInitSequence>"), (len(seg), seg[:5]))
    pairs = parse_pairs(text, lo)

    bad = [(t, pairs.get(t), exp) for t, to, vo, v in CORE if pairs.get(t) != (to, vo, v)]
    check("core 18 timing tags exact (tag@,val@,value)", len(CORE) == 18 and not bad, bad)
    for t, to, vo, v in CORE:
        check(f"audit core row {t}", f"| {t} | {to} | {vo} | {v} |" in audit_text)

    dsi = {t: pairs[t] for t in pairs if t.startswith("DSITiming")}
    badv = [(t, dsi.get(t), exp) for t, exp in DSITIMING_VALUES.items()
            if t not in dsi or (dsi[t][1], dsi[t][2]) != exp]
    ovr = [t for t in dsi if t.endswith("Override")]
    check("DSITiming 26 pairs: 13 Override=True + 13 values exact",
          len(dsi) == 26 and len(DSITIMING_VALUES) == 13 and len(ovr) == 13
          and all(dsi[t][2] == "True" for t in ovr) and not badv, (len(dsi), len(ovr), badv))
    for frag in ("DSITimingCLKZeroValue=0x27` @233226", "DSITimingCLKPostValue=0x0F` @234182",
                 "DSITimingHSRequestValue=`0x07 `", "DSITimingTASureValue=`0x00 `"):
        check(f"audit DSITiming frag {frag[:24]}", frag in audit_text)

    check("1080 hits exact", [lo + o for o in offs(seg, b"1080")] == [230157, 230256],
          [lo + o for o in offs(seg, b"1080")])
    check("2400 hits exact", [lo + o for o in offs(seg, b"2400")] == [230162, 230711, 232233, 232278],
          [lo + o for o in offs(seg, b"2400")])
    for off, ctx in CTX16.items():
        live = d[off - 16:off + 4 + 16].decode()
        check(f"ctx16 @{off} exact+quoted owner={OWNERS[off]}", live == ctx and ctx in audit_text, repr(live))
    # owner containment: hit inside owner's value span (or PanelDescription value span)
    span_ok = all(pairs[o][1] <= off < pairs[o][1] + len(pairs[o][2]) for off, o in OWNERS.items())
    check("hit owners contain hits (value spans)", span_ok,
          {off: pairs[o] for off, o in OWNERS.items()})

    check("PanelName tag230071 val230082 AMB667UM06 single",
          offs(seg, b"<PanelName>") == [38] and lo + 38 == 230071
          and [lo + o for o in offs(seg, b"AMB667UM06")] == [230082]
          and pairs.get("PanelName") == (230071, 230082, "AMB667UM06"), pairs.get("PanelName"))
    for center, exp_runs in [
        (230071, [(230007, "dlen (%d), data_idx (%d)"),
                  (230033, '<?xml version="1.0" encoding="utf-8"?><PanelName>AMB667UM06</PanelName><PanelDescription>LSI Single DS')]),
        (230082, [(230018, "data_idx (%d)"),
                  (230033, '<?xml version="1.0" encoding="utf-8"?><PanelName>AMB667UM06</PanelName><PanelDescription>LSI Single DSI Command M')]),
    ]:
        got = [(o, s) for o, _, s in runs_of(d[center - 64:center + 64], center - 64)]
        check(f"panel +-64 runs @{center} exact+quoted <=10", got == exp_runs and all(s in audit_text for _, s in got), got)
    check("panel +-64 separator \\n\\x00 @230031,230032", d[230031:230033] == b"\n\x00", d[230031:230033])
    for frag in ('<Group id="Active Timing">` @230192', '<Group id="Display Interface">` @231255',
                 '<Group id="DSI Interface">` @231432', '<DSIChannelId units="DSI_Channel_IDType">2</DSIChannelId>` @231459',
                 '<DSIVirtualId units="DSI_Display_VCType">0</DSIVirtualId>` @231517'):
        check(f"audit name/id line {frag[:30]}", frag in audit_text)
    for tok in (b"PanelID", b"PanelId", b"panel_id"):
        check(f"block {tok.decode()} x0", seg.count(tok) == 0, seg.count(tok))
    check("Group ids exact", [lo + m.start() for m in re.finditer(r"<Group id=", text)] == [230192, 231255, 231432])

    for tok in ["HDR3TIMING-VALUES-NAMED", f"DISPLAYDXE_EFI_SHA={PE_SHA}", "DISPLAYDXE_EFI_SIZE=323584",
                "HDR3TIMING_BLOCK_START=230033", "HDR3TIMING_BLOCK_END=234218", "HDR3TIMING_BLOCK_LEN=4185",
                "HDR3TIMING_CORE_TAGS=18", "HDR3TIMING_DSITIMING_PAIRS=26",
                "HDR3TIMING_1080_AT=230157,230256", "HDR3TIMING_2400_AT=230162,230711,232233,232278",
                "HDR3TIMING_PANELNAME_TAG=230071", "HDR3TIMING_PANELNAME_AT=230082",
                "HDR3TIMING_PANELNAME_VAL=AMB667UM06", "HDR3TIMING_HACT_VAL=230256", "HDR3TIMING_VACT_VAL=230711"]:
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
