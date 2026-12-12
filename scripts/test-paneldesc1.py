#!/usr/bin/env python3
"""PANELDESC1 harness: live re-scan asserts PANELDESC1-AUDIT.md actuals (stdlib only).
--seed flips PANELDESC-LINES-NAMED in a scratch copy -> FAIL rc1 (expected).
Scratch tmp/phase-paneldesc1/ self-cleaned every run.
"""
import argparse, hashlib, pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-paneldesc1"
AUDIT = ROOT / "PANELDESC1-AUDIT.md"
BIN = pathlib.Path("/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi")
PE_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
CHECKS = []

def check(name, cond, detail=""):
    CHECKS.append((name, bool(cond), str(detail)))
    print(f"{'PASS' if cond else 'FAIL'} {name} {detail}".rstrip())

def offs(d, tok):
    return [m.start() for m in re.finditer(re.escape(tok), d)]

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true"); args = ap.parse_args()
    audit_text = AUDIT.read_text(errors="replace") if AUDIT.exists() else ""
    if args.seed:
        seed = SCRATCH / "seed" / "PANELDESC1-AUDIT.md"; seed.parent.mkdir(parents=True, exist_ok=True)
        seed.write_text(audit_text.replace("PANELDESC-LINES-NAMED", "PANELDESC-SEEDFLIP"))
        audit_text = seed.read_text(errors="replace")
        print(f"SEED flipped PANELDESC-LINES-NAMED in {seed}")

    d = BIN.read_bytes() if BIN.exists() else b""
    sha = hashlib.sha256(d).hexdigest()
    check("efi size 323584 sha MATCH", len(d) == 323584 and sha == PE_SHA, f"len={len(d)} sha={sha[:12]}")

    hits = offs(d, b"PanelDescription")
    exp_hits = [211971,212015,224532,224600,230105,230175,235106,235176,240030,240100,244926,244996]
    check("PanelDescription hits 12 exact", hits == exp_hits and len(hits) == 12, hits)
    opens_tag = [m.start() for m in re.finditer(rb"<PanelDescription>", d)]
    closes_tag = [m.start() for m in re.finditer(rb"</PanelDescription>", d)]
    check("6 open + 6 close tags", opens_tag == [211970,224531,230104,235105,240029,244925]
          and closes_tag == [212013,224598,230173,235174,240098,244994]
          and [o+1 for o in opens_tag] == hits[0::2] and [c+2 for c in closes_tag] == hits[1::2],
          f"{opens_tag} / {closes_tag}")

    xmls = offs(d, b"<?xml"); opens = offs(d, b"<DSIInitSequence>")
    check("<?xml x6 + opens exact", xmls == [211892,224460,230033,235034,239958,244854]
          and opens == [213822,228737,234218,239219,244143,249037], f"{xmls} / {opens}")

    # ownership: nearest preceding <?xml; all hits in that body's header [xml_i, open_i)
    owners = [max(i for i, x in enumerate(xmls) if x <= h) for h in hits]
    check("nearest-<?xml owners 0,0,1,1,2,2,3,3,4,4,5,5", owners == [0,0,1,1,2,2,3,3,4,4,5,5], owners)
    check("all hits inside headers", all(xmls[o] <= h < opens[o] for h, o in zip(hits, owners)))

    pairs = [(m.start(), m.group(1).decode(), m.end()) for m in re.finditer(rb"<PanelDescription>([^<]*)</PanelDescription>", d)]
    exp_vals = ["DSI Model (640x480 24bpp)",
                "LSI Single DSI Vidoe Mode Panel (1080x1920 24bpp)",
                "LSI Single DSI Command Mode Panel (1080x2400 24bpp)",
                "LSI Single DSI Command Mode Panel (1080x2400 24bpp)",
                "LSI Single DSI Command Mode Panel (1080x2400 24bpp)",
                "LSI Single DSI Command Mode Panel (1080x2400 24bpp)"]
    check("per-body values verbatim (6 pairs)", [v for _, v, _ in pairs] == exp_vals, [v for _, v, _ in pairs])
    names = [m.group(1).decode() for m in re.finditer(rb"<PanelName>([^<]{1,80})</PanelName>", d)]
    check("PanelName owners", names == ["VirtioDSI","AMS622MR01","AMB667UM06","AMS667UK01","AMS646UJ01","AMS670TA01"], names)

    ctxs = [d[o-48:o+16+48].decode() for o in hits]
    check("12 +-48B contexts exact", ctxs == [
        'tf-8"?>    <PanelName>VirtioDSI</PanelName>    <PanelDescription>DSI Model (640x480 24bpp)</PanelDescription>   ',
        '   <PanelDescription>DSI Model (640x480 24bpp)</PanelDescription>    <Group id="Active Timing">        <Horizont',
        'ding="utf-8"?><PanelName>AMS622MR01</PanelName><PanelDescription>LSI Single DSI Vidoe Mode Panel (1080x1920 24bp',
        ' Single DSI Vidoe Mode Panel (1080x1920 24bpp)</PanelDescription><Group id="Active Timing"> <HorizontalActive un',
        'ding="utf-8"?><PanelName>AMB667UM06</PanelName><PanelDescription>LSI Single DSI Command Mode Panel (1080x2400 24',
        'ingle DSI Command Mode Panel (1080x2400 24bpp)</PanelDescription><Group id="Active Timing"> <HorizontalActive un',
        'ding="utf-8"?><PanelName>AMS667UK01</PanelName><PanelDescription>LSI Single DSI Command Mode Panel (1080x2400 24',
        'ingle DSI Command Mode Panel (1080x2400 24bpp)</PanelDescription><Group id="Active Timing"> <HorizontalActive un',
        'ding="utf-8"?><PanelName>AMS646UJ01</PanelName><PanelDescription>LSI Single DSI Command Mode Panel (1080x2400 24',
        'ingle DSI Command Mode Panel (1080x2400 24bpp)</PanelDescription><Group id="Active Timing"> <HorizontalActive un',
        'ding="utf-8"?><PanelName>AMS670TA01</PanelName><PanelDescription>LSI Single DSI Command Mode Panel (1080x2400 24',
        'ingle DSI Command Mode Panel (1080x2400 24bpp)</PanelDescription><Group id="Active Timing"> <HorizontalActive un'] and len(ctxs) <= 12, len(ctxs))
    check("all 12 contexts quoted in audit", all(c in audit_text for c in ctxs))

    res = offs(d, b"1080x2400")
    check("1080x2400 hits 4 exact", res == [230157,235158,240082,244978], res)
    check("offset overlap 0", not set(res) & set(hits), set(res) & set(hits))
    nested = []
    for r in res:
        o = max(i for i, x in enumerate(xmls) if x <= r)
        nested.append(o)
        check(f"1080x2400 @{r} value-nested body{o+1}", opens_tag[o] + 18 < r < closes_tag[o] and "1080x2400" in exp_vals[o])
    check("nested bodies 2,3,4,5 (0-based) arithmetic 4+8=12", nested == [2,3,4,5] and 4 + 8 == 12
          and [exp_vals[o].count("1080x2400") for o in range(6)] == [0,0,1,1,1,1], nested)
    check("235158 in body4 value (TEXT1080_1)", 235106 + 16 < 235158 < 235176 and opens_tag[3] < 235158 < closes_tag[3])

    for tok in ["PANELDESC-LINES-NAMED", f"DISPLAYDXE_EFI_SHA={PE_SHA}", "DISPLAYDXE_EFI_SIZE=323584",
                "PANELDESC_HITS=12", "PANELDESC_OPEN=6", "PANELDESC_CLOSE=6",
                "PANELDESC_AT=211971,212015,224532,224600,230105,230175,235106,235176,240030,240100,244926,244996",
                "PANELDESC_XML=211892,224460,230033,235034,239958,244854",
                "PANELDESC_OPEN_TAG_AT=211970,224531,230104,235105,240029,244925",
                "RES1080X2400_HITS=4", "RES1080X2400_AT=230157,235158,240082,244978"] + exp_vals:
        check(f"audit token {tok[:40]}", tok in audit_text)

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
