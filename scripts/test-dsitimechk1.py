#!/usr/bin/env python3
"""DSITIMECHK1 harness: live re-extract asserts DSITIMECHK1-AUDIT.md actuals (stdlib only).
--seed flips DSITIMECHK-PORCHES-COMPARED in a scratch copy of the audit -> FAIL rc1 (expected).
Scratch tmp/phase-dsitimechk1/ self-cleaned every run.
"""
import argparse, hashlib, pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-dsitimechk1"
AUDIT = ROOT / "DSITIMECHK1-AUDIT.md"
BIN = pathlib.Path("/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi")
DTS = pathlib.Path("/home/signalss/a71-mainline/linux-android/drivers/gpu/drm/msm/samsung/S6E3FA9_AMB667UM06/dsi_panel_S6E3FA9_AMB667UM06_fhd_octa_cmd.dtsi")
PE_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
CHECKS = []

def check(name, cond, detail=""):
    CHECKS.append((name, bool(cond), str(detail)))
    print(f"{'PASS' if cond else 'FAIL'} {name} {detail}".rstrip())

# porch-relevant (front/back/sync/start-pos) + active inputs: tag, tag_off, val_off, value
CORE = [
    ("HorizontalActive", 230219, 230256, "1080"),
    ("HorizontalFrontPorch", 230280, 230321, "120"),
    ("HorizontalBackPorch", 230348, 230388, "122"),
    ("HorizontalSyncPulse", 230414, 230454, "121"),
    ("HorizontalSyncSkew", 230480, 230519, "0"),
    ("VerticalActive", 230676, 230711, "2400"),
    ("VerticalFrontPorch", 230733, 230767, "248"),
    ("VerticalBackPorch", 230792, 230825, "16"),
    ("VerticalSyncPulse", 230848, 230881, "2"),
    ("VerticalSyncSkew", 230903, 230935, "0"),
    ("DSITEvSyncStartPos", 232213, 232233, "2400"),
    ("DSITEvSyncInitVal", 232259, 232278, "2400"),
]
# all 26 DSITiming* tags: val_off, value
DSITIMING = {
    "DSITimingCLKZeroOverride": (232445, "True"), "DSITimingCLKPrepareOverride": (232519, "True"),
    "DSITimingCLKTrailOverride": (232594, "True"), "DSITimingHSExitOverride": (232665, "True"),
    "DSITimingHSZeroOverride": (232734, "True"), "DSITimingHSPrepareOverride": (232806, "True"),
    "DSITimingHSTrailOverride": (232879, "True"), "DSITimingHSRequestOverride": (232952, "True"),
    "DSITimingTASureOverride": (233024, "True"), "DSITimingTAGoOverride": (233091, "True"),
    "DSITimingTAGetOverride": (233157, "True"), "DSITimingCLKPreOverride": (233975, "True"),
    "DSITimingCLKPostOverride": (234045, "True"),
    "DSITimingCLKZeroValue": (233226, "0x27"), "DSITimingCLKPrepareValue": (233297, "0x0A"),
    "DSITimingCLKTrailValue": (233369, "0x0A"), "DSITimingHSExitValue": (233437, "0x27"),
    "DSITimingHSZeroValue": (233503, "0x25"), "DSITimingHSPrepareValue": (233572, "0x0A"),
    "DSITimingHSTrailValue": (233642, "0x0B"), "DSITimingHSRequestValue": (233712, "0x07 "),
    "DSITimingTASureValue": (233782, "0x00 "), "DSITimingTAGoValue": (233847, "0x02"),
    "DSITimingTAGetValue": (233910, "0x04"), "DSITimingCLKPreValue": (234115, "0x3B"),
    "DSITimingCLKPostValue": (234182, "0x0F"),
}
# DTS 1-based line -> expected stripped line
DTS_LINES = {
    20: "qcom,mdss-dsi-h-pulse-width = <121>;",
    21: "qcom,mdss-dsi-h-back-porch = <122>;",
    22: "qcom,mdss-dsi-h-front-porch = <120>;",
    23: "qcom,mdss-dsi-h-sync-skew = <0>;",
    25: "qcom,mdss-dsi-v-pulse-width = <2>;",
    26: "qcom,mdss-dsi-v-back-porch = <16>;",
    27: "qcom,mdss-dsi-v-front-porch = <248>;",
    1197: "qcom,mdss-dsi-panel-width = <1080>;",
    1198: "qcom,mdss-dsi-panel-height = <2400>;",
    1200: "qcom,mdss-dsi-h-pulse-width = <121>;",
    1201: "qcom,mdss-dsi-h-back-porch = <122>;",
    1202: "qcom,mdss-dsi-h-front-porch = <120>;",
    1203: "qcom,mdss-dsi-h-sync-skew = <0>;",
    1205: "qcom,mdss-dsi-v-pulse-width = <2>;",
    1206: "qcom,mdss-dsi-v-back-porch = <16>;",
    1207: "qcom,mdss-dsi-v-front-porch = <248>;",
}
# direct counterparts: (label, xml tag, dts fhd line)
DIRECT = [
    ("H active", "HorizontalActive", 1197), ("H front", "HorizontalFrontPorch", 1202),
    ("H back", "HorizontalBackPorch", 1201), ("H pulse", "HorizontalSyncPulse", 1200),
    ("H skew", "HorizontalSyncSkew", 1203), ("V active", "VerticalActive", 1198),
    ("V front", "VerticalFrontPorch", 1207), ("V back", "VerticalBackPorch", 1206),
    ("V pulse", "VerticalSyncPulse", 1205),
]

def parse_pairs(text, lo):
    out = {}
    for m in re.finditer(r"<([A-Za-z][A-Za-z0-9_]*)((?:\s+[^>]*)?)>([^<]*)</\1>", text):
        out[m.group(1)] = (lo + m.start(), lo + m.start(3), m.group(3))
    return out

def dts_int(line):
    m = re.search(r"<(\d+)>", line)
    return int(m.group(1)) if m else None

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true"); args = ap.parse_args()
    audit_text = AUDIT.read_text(errors="replace") if AUDIT.exists() else ""
    if args.seed:
        seed = SCRATCH / "seed" / "DSITIMECHK1-AUDIT.md"; seed.parent.mkdir(parents=True, exist_ok=True)
        seed.write_text(audit_text.replace("DSITIMECHK-PORCHES-COMPARED", "DSITIMECHK-SEEDFLIP"))
        audit_text = seed.read_text(errors="replace")
        print(f"SEED flipped DSITIMECHK-PORCHES-COMPARED in {seed}")

    d = BIN.read_bytes() if BIN.exists() else b""
    sha = hashlib.sha256(d).hexdigest()
    check("efi size 323584 sha MATCH", len(d) == 323584 and sha == PE_SHA, f"len={len(d)} sha={sha[:12]}")

    lo, hi = 230033, 234218
    seg = d[lo:hi]; text = seg.decode(errors="replace")
    check("block bounds 230033..234218 len4185 xml/open",
          (len(seg), seg[:5], d[hi:hi + 17]) == (4185, b"<?xml", b"<DSIInitSequence>"), (len(seg), seg[:5]))
    pairs = parse_pairs(text, lo)

    bad = [(t, pairs.get(t), exp) for t, to, vo, v in CORE if pairs.get(t) != (to, vo, v)]
    check("porch/active 12 tags exact (tag@,val@,value)", len(CORE) == 12 and not bad, bad)
    for t, to, vo, v in CORE:
        check(f"audit core row {t}", f"| {t} | {to} | {vo} | {v} |" in audit_text)
    # porch-relevant class by tag name: FrontPorch/BackPorch/Sync/StartPos substrings
    porch_tags = [t for t in pairs if any(k in t for k in ("FrontPorch", "BackPorch", "Sync", "StartPos"))]
    check("porch-class tags (Front/Back/Sync/StartPos) =10 exact set",
          sorted(porch_tags) == sorted(t for t, *_ in CORE if t not in ("HorizontalActive", "VerticalActive")),
          sorted(porch_tags))

    dsi = {t: pairs[t] for t in pairs if t.startswith("DSITiming")}
    badv = [(t, dsi.get(t), exp) for t, exp in DSITIMING.items()
            if t not in dsi or (dsi[t][1], dsi[t][2]) != exp]
    ovr = [t for t in dsi if t.endswith("Override")]
    check("DSITiming 26 exact: 13 Override=True + 13 values",
          len(dsi) == 26 and len(DSITIMING) == 26 and len(ovr) == 13
          and all(dsi[t][2] == "True" for t in ovr) and not badv, (len(dsi), len(ovr), badv))
    for frag in ("DSITimingCLKZeroValue=0x27` @233226", "DSITimingCLKPostValue=0x0F` @234182",
                 "DSITimingHSRequestValue=`0x07 `", "DSITimingTASureValue=`0x00 `",
                 "DSITimingCLKZeroOverride=True` @232445", "DSITimingCLKPostOverride=True` @234045"):
        check(f"audit DSITiming frag {frag[:24]}", frag in audit_text)

    dts_text = DTS.read_text(errors="replace") if DTS.exists() else ""
    lines = dts_text.splitlines()
    badl = [(n, lines[n-1].strip() if n <= len(lines) else None, exp) for n, exp in DTS_LINES.items()
            if n > len(lines) or lines[n-1].strip() != exp]
    check("DTS lines exact (top :20-27 + fhd :1197-1207)", not badl, badl)
    for n, exp in DTS_LINES.items():
        check(f"audit DTS line :{n}", exp in audit_text)
    check("DTS v-sync-skew x0 whole file", dts_text.count("v-sync-skew") == 0 and dts_text.count("sync-skew") == 2,
          (dts_text.count("v-sync-skew"), dts_text.count("sync-skew")))

    # arithmetic from live parsed actuals (not copies)
    xi = {t: int(pairs[t][2]) for t, *_ in CORE}
    di = {label: dts_int(lines[ln-1]) for label, _, ln in DIRECT}
    deltas = {label: xi[tag] - di[label] for label, tag, _ in DIRECT}
    check("direct porch deltas all EQ 0 (9 rows incl active)", len(deltas) == 9 and all(v == 0 for v in deltas.values()), deltas)
    for label, tag, _ in DIRECT:
        check(f"audit compare row {label}", f"| {label} |" in audit_text and f"{tag}={xi[tag]}" in audit_text)
    check("V skew NO-COUNTERPART (xml 0, dts absent)",
          xi["VerticalSyncSkew"] == 0 and "v-sync-skew" not in dts_text and "NO-COUNTERPART" in audit_text)

    xh = xi["HorizontalActive"] + xi["HorizontalFrontPorch"] + xi["HorizontalBackPorch"] + xi["HorizontalSyncPulse"]
    dh = di["H active"] + di["H front"] + di["H back"] + di["H pulse"]
    xv = xi["VerticalActive"] + xi["VerticalFrontPorch"] + xi["VerticalBackPorch"] + xi["VerticalSyncPulse"]
    dv = di["V active"] + di["V front"] + di["V back"] + di["V pulse"]
    check("H total 1443 both MATCH", xh == dh == 1443, (xh, dh))
    check("V total 2666 both MATCH", xv == dv == 2666, (xv, dv))
    check("frame 3847038 both MATCH", xh * xv == dh * dv == 3847038, (xh * xv, dh * dv))
    for frag in ("1080+120+122+121=1443", "2400+248+16+2=2666", "1443*2666=3847038"):
        check(f"audit arithmetic {frag}", frag in audit_text)

    for tok in ["DSITIMECHK-PORCHES-COMPARED", f"DSITIMECHK_EFI_SHA={PE_SHA}", "DSITIMECHK_EFI_SIZE=323584",
                "DSITIMECHK_BLOCK_START=230033", "DSITIMECHK_BLOCK_END=234218", "DSITIMECHK_DSITIMING_PAIRS=26",
                "DSITIMECHK_XML_HTOTAL=1443", "DSITIMECHK_DTS_HTOTAL=1443",
                "DSITIMECHK_XML_VTOTAL=2666", "DSITIMECHK_DTS_VTOTAL=2666",
                "DSITIMECHK_XML_FRAME=3847038", "DSITIMECHK_DTS_FRAME=3847038",
                "DSITIMECHK_H_AXIS=MATCH", "DSITIMECHK_V_AXIS=MATCH"]:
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
