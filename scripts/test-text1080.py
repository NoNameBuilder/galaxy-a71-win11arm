#!/usr/bin/env python3
"""TEXT1080_1 harness: live re-scan asserts TEXT1080_1-AUDIT.md actuals (stdlib only).
--seed flips TEXT1080-PERBODY-NAMED in a scratch copy -> FAIL rc1 (expected).
Scratch tmp/phase-text1080/ self-cleaned every run.
"""
import argparse, hashlib, pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-text1080"
AUDIT = ROOT / "TEXT1080_1-AUDIT.md"
GOPMODE1 = ROOT / "GOPMODE1-AUDIT.md"
BIN = pathlib.Path("/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi")
PE_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
TOKS = [b"1080", b"2400", b"4096"]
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
        seed = SCRATCH / "seed" / "TEXT1080_1-AUDIT.md"; seed.parent.mkdir(parents=True, exist_ok=True)
        seed.write_text(audit_text.replace("TEXT1080-PERBODY-NAMED", "TEXT1080-SEEDFLIP"))
        audit_text = seed.read_text(errors="replace")
        print(f"SEED flipped TEXT1080-PERBODY-NAMED in {seed}")

    d = BIN.read_bytes() if BIN.exists() else b""
    sha = hashlib.sha256(d).hexdigest()
    check("efi size 323584 sha MATCH", len(d) == 323584 and sha == PE_SHA, f"len={len(d)} sha={sha[:12]}")

    whole = [d.count(t) for t in TOKS]
    gm = GOPMODE1.read_text(errors="replace") if GOPMODE1.exists() else ""
    check("whole counts 12/16/0 MATCH GOPMODE1", whole == [12, 16, 0]
          and "BIN_1080=12" in gm and "BIN_2400=16" in gm and "BIN_4096_TEXT=0" in gm, whole)

    opens = offs(d, b"<DSIInitSequence>"); xmls = offs(d, b"<?xml")
    closes = offs(d, b"</DSIInitSequence>")
    check("opens/xmls/closes exact", opens == [213822, 228737, 234218, 239219, 244143, 249037]
          and xmls == [211892, 224460, 230033, 235034, 239958, 244854]
          and closes == [213856, 228784, 234517, 239461, 244379, 249189], f"{opens} / {xmls}")

    # slices: [open_i, open_{i+1}), last [open6, EOF); cap2048 cross-check on slice6
    slices = [(opens[i], opens[i + 1] if i + 1 < len(opens) else len(d)) for i in range(6)]
    segs = [d[a:b] for a, b in slices]
    cap_seg = d[opens[5]:opens[5] + 2048]
    cnt = [[s.count(t) for t in TOKS] for s in segs]
    check("slice lens EOF-last", [b - a for a, b in slices] == [14915, 5481, 5001, 4924, 4894, 74547],
          [b - a for a, b in slices])
    check("per-slice counts 1080/2400/4096", cnt == [[2,0,0],[2,4,0],[2,4,0],[2,4,0],[2,4,0],[0,0,0]], cnt)
    check("slice6 cap2048 counts 0,0,0", [cap_seg.count(t) for t in TOKS] == [0, 0, 0])
    check("slice3 (A71 open) counts 2,4,0", cnt[2] == [2, 4, 0], cnt[2])

    exp1080 = [[224582,224681],[230157,230256],[235158,235257],[240082,240181],[244978,245077],[]]
    exp2400 = [[],[230162,230711,232233,232278],[235163,235712,237234,237279],
               [240087,240636,242158,242203],[244983,245532,247052,247097],[]]
    got1080 = [[a + m.start() for m in re.finditer(b"1080", s)] for (a, _), s in zip(slices, segs)]
    got2400 = [[a + m.start() for m in re.finditer(b"2400", s)] for (a, _), s in zip(slices, segs)]
    check("per-slice 1080 offsets", got1080 == exp1080, got1080)
    check("per-slice 2400 offsets", got2400 == exp2400, got2400)
    check("per-slice 4096 offsets all empty", [offs(s, b"4096") for s in segs] == [[]] * 6)

    pre = d[:opens[0]]
    check("pre-open1 counts 2,0,0 + 1080 offsets", [pre.count(t) for t in TOKS] == [2, 0, 0]
          and offs(pre, b"1080") == [203898, 203934], [pre.count(t) for t in TOKS])
    sums = [sum(c[i] for c in cnt) for i in range(3)]
    check("slice sums 10,16,0 + pre = whole 12,16,0", sums == [10, 16, 0]
          and [sums[i] + pre.count(TOKS[i]) for i in range(3)] == whole, sums)

    names = [(m.start(), m.group(1).decode()) for m in re.finditer(rb"<PanelName>([^<]{1,80})</PanelName>", d)]
    check("PanelName offsets/values", names == [(211934,"VirtioDSI"),(224498,"AMS622MR01"),(230071,"AMB667UM06"),
          (235072,"AMS667UK01"),(239996,"AMS646UJ01"),(244892,"AMS670TA01")], names)
    hdrs = [d[x:o] for x, o in zip(xmls, opens)]
    bodies = [d[o + 17:c] for o, c in zip(opens, closes)]
    check("own-header counts", [[h.count(t) for t in TOKS] for h in hdrs] ==
          [[0,0,0],[2,0,0],[2,4,0],[2,4,0],[2,4,0],[2,4,0]], [[h.count(t) for t in TOKS] for h in hdrs])
    check("inner bodies zero all tokens", all(bd.count(t) == 0 for bd in bodies for t in TOKS))
    # ownership: every slice hit lies in the NEXT body header (shifted-by-one), slice6 none
    check("slice hits owned by next header", all(xmls[i+1] <= o < opens[i+1]
          for i in range(5) for o in exp1080[i] + exp2400[i]) and opens[2] <= 235034 < opens[3])

    # contexts: +-32B around both 1080 hits in slice#3 (<=10 quoted)
    ctxs = []
    for o in exp1080[2]:
        ctxs.append(d[o - 32:o + 36].decode())
    check("slice3 1080 contexts exact (2 runs)", ctxs == [
        ' Single DSI Command Mode Panel (1080x2400 24bpp)</PanelDescription><',
        'zontalActive units="Dot Clocks">1080</HorizontalActive> <HorizontalF'] and len(ctxs) <= 10, ctxs)
    check("slice3 first hit plain PanelDescription / second HorizontalActive",
          "(1080x2400 24bpp)" in ctxs[0] and "HorizontalActive" not in ctxs[0]
          and 'zontalActive units="Dot Clocks">1080</HorizontalActive>' in ctxs[1])
    check("slice3 ctxs quoted in audit", all(c in audit_text for c in ctxs))
    a71_ctx = d[230157 - 32:230157 + 36].decode()
    check("A71 own hdr first ctx in slice2 (shifted ownership)", "AMB667UM06" not in a71_ctx
          and "(1080x2400 24bpp)" in a71_ctx and 230033 <= 230157 < opens[3], a71_ctx)

    for tok in ["TEXT1080-PERBODY-NAMED", f"DISPLAYDXE_EFI_SHA={PE_SHA}", "DISPLAYDXE_EFI_SIZE=323584",
                "BIN_1080=12", "BIN_2400=16", "BIN_4096_TEXT=0",
                "TEXT1080_OPENS=213822,228737,234218,239219,244143,249037",
                "TEXT1080_SLICE_1080=2,2,2,2,2,0", "TEXT1080_SLICE_2400=0,4,4,4,4,0",
                "TEXT1080_SLICE_4096=0,0,0,0,0,0", "TEXT1080_PREOPEN=2,0,0",
                "TEXT1080_SLICE_SUM=10,16,0", "TEXT1080_SLICE6_EOF_LEN=74547",
                "TEXT1080_SLICE6_CAP=2048", "TEXT1080_SLICE6_CAP_COUNTS=0,0,0",
                "TEXT1080_SLICE3_1080_AT=235158,235257",
                "TEXT1080_SLICE3_2400_AT=235163,235712,237234,237279",
                "TEXT1080_A71_OWN_HDR_1080_AT=230157,230256",
                "TEXT1080_A71_OWN_HDR_2400_AT=230162,230711,232233,232278",
                "TEXT1080_OWN_HDR_1080=0,2,2,2,2,2", "TEXT1080_OWN_HDR_2400=0,0,4,4,4,4",
                "TEXT1080_OWN_HDR_4096=0,0,0,0,0,0", "235158", "235257"]:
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
