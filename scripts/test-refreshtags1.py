#!/usr/bin/env python3
"""REFRESHTAGS1 harness: live re-scan asserts REFRESHTAGS1-AUDIT.md actuals (stdlib only).
--seed flips REFRESHTAGS-VALUES-NAMED in a scratch copy of the audit -> FAIL rc1 (expected).
Scratch tmp/phase-refreshtags1/ self-cleaned every run.
"""
import argparse, hashlib, pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-refreshtags1"
AUDIT = ROOT / "REFRESHTAGS1-AUDIT.md"
BIN = pathlib.Path("/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi")
PE_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
CHECKS = []

def check(name, cond, detail=""):
    CHECKS.append((name, bool(cond), str(detail)))
    print(f"{'PASS' if cond else 'FAIL'} {name} {detail}".rstrip())

BLOCKS = {"hdr3": (230033, 234218), "hdr4": (235034, 239219),
          "hdr5": (239958, 244143), "hdr6": (244854, 249037)}
HITS = [213712, 213737, 226161, 226186, 231742, 231767, 236743, 236768,
        241667, 241692, 246561, 246586, 255788]
# tag_off (<), val_off, value -- whole-binary <DSIRefreshRate>value</DSIRefreshRate> pairs
PAIRS = [(213711, 213727, "0x3c0000"), (226160, 226176, "0x3C0000"),
         (231741, 231757, "0x3C0000"), (236742, 236758, "0x3C0000"),
         (241666, 241682, "0x3C0000"), (246560, 246576, "0x3C0000")]
RUNS = {  # hit -> [(run_off, run_text)] in window d[hit-32:hit+32], [\x20-\x7e]{4,}
    213712: [(213680, "/DSILowPowerModeInBLLP>        <DSIRefreshRate>0x3c0000</DSIRefr")],
    213737: [(213705, "      <DSIRefreshRate>0x3c0000</DSIRefreshRate>    </Group>     ")],
    226161: [(226129, 's units="integer">4</DSILanes> <DSIRefreshRate>0x3C0000</DSIRefr')],
    226186: [(226154, 'anes> <DSIRefreshRate>0x3C0000</DSIRefreshRate> <DSICmdSwapInter')],
    231742: [(231710, 's units="integer">4</DSILanes> <DSIRefreshRate>0x3C0000</DSIRefr')],
    231767: [(231735, 'anes> <DSIRefreshRate>0x3C0000</DSIRefreshRate> <DSIBitClockFreq')],
    236743: [(236711, 's units="integer">4</DSILanes> <DSIRefreshRate>0x3C0000</DSIRefr')],
    236768: [(236736, 'anes> <DSIRefreshRate>0x3C0000</DSIRefreshRate> <DSIBitClockFreq')],
    241667: [(241635, 's units="integer">4</DSILanes> <DSIRefreshRate>0x3C0000</DSIRefr')],
    241692: [(241660, 'anes> <DSIRefreshRate>0x3C0000</DSIRefreshRate> <DSIBitClockFreq')],
    246561: [(246529, 's units="integer">4</DSILanes> <DSIRefreshRate>0x3C0000</DSIRefr')],
    246586: [(246554, 'anes> <DSIRefreshRate>0x3C0000</DSIRefreshRate> <DSIBitClockFreq')],
    255788: [(255788, "DSIRefreshRate")],
}

def ci_offsets(seg, lo, tok):
    low, needle, out, i = seg.lower(), tok.lower().encode(), [], 0
    while (j := low.find(needle, i)) >= 0:
        out.append(lo + j); i = j + 1
    return out

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true"); args = ap.parse_args()
    audit_text = AUDIT.read_text(errors="replace") if AUDIT.exists() else ""
    if args.seed:
        seed = SCRATCH / "seed" / "REFRESHTAGS1-AUDIT.md"; seed.parent.mkdir(parents=True, exist_ok=True)
        seed.write_text(audit_text.replace("REFRESHTAGS-VALUES-NAMED", "REFRESHTAGS-SEEDFLIP"))
        audit_text = seed.read_text(errors="replace")
        print(f"SEED flipped REFRESHTAGS-VALUES-NAMED in {seed}")

    d = BIN.read_bytes() if BIN.exists() else b""
    sha = hashlib.sha256(d).hexdigest()
    check("efi size 323584 sha MATCH", len(d) == 323584 and sha == PE_SHA, f"len={len(d)} sha={sha[:12]}")

    # whole-binary ASCII census
    hits, i = [], 0
    while (j := d.find(b"DSIRefreshRate", i)) >= 0:
        hits.append(j); i = j + 1
    check("DSIRefreshRate census x13 offsets exact", hits == HITS, hits)

    # whole-binary pair parse
    got = [(m.start(), m.start(1), m.group(1).decode()) for m in
           re.finditer(rb"<DSIRefreshRate>([^<]*)</DSIRefreshRate>", d)]
    check("tag pairs x6 (tag@,val@,value) exact", got == PAIRS, got)

    # per-block containment + hdr3 re-verify vs REFRESHCLK1
    for name, (lo, hi) in BLOCKS.items():
        inside = [h for h in hits if lo <= h < hi]
        pair = [p for p in PAIRS if lo <= p[0] < hi]
        check(f"{name} [{lo},{hi}) hits x2 pair value 0x3C0000",
              len(inside) == 2 and len(pair) == 1 and pair[0][2] == "0x3C0000"
              and inside == [pair[0][0] + 1, pair[0][1] + 10], (inside, pair))
        check(f"audit {name} tag/val row",
              f"| {pair[0][0]} | {pair[0][1]} | `<DSIRefreshRate>0x3C0000</DSIRefreshRate>` |" in audit_text
              if pair else False)
    hdr3_pair = [p for p in PAIRS if p[0] == 231741][0]
    check("hdr3 re-verify MATCH REFRESHCLK1 (val@231757 0x3C0000)",
          hdr3_pair == (231741, 231757, "0x3C0000"), hdr3_pair)
    lo3, hi3 = BLOCKS["hdr3"]
    check("hdr3 RefreshRate CI x2 @231745,231770 (REFRESHCLK1 census)",
          ci_offsets(d[lo3:hi3], lo3, "RefreshRate") == [231745, 231770],
          ci_offsets(d[lo3:hi3], lo3, "RefreshRate"))

    # +-32B window runs per hit (<=4/hit), exact + quoted in audit
    for h in HITS:
        lo = max(0, h - 32)
        runs = [(lo + m.start(), m.group(0).decode()) for m in
                re.finditer(rb"[\x20-\x7e]{4,}", d[lo:h + 32])]
        check(f"hit@{h} +-32 runs exact x{len(RUNS[h])} (<=4)",
              runs == RUNS[h] and len(runs) <= 4, runs)
        check(f"audit quotes hit@{h} runs", all(t in audit_text for _, t in RUNS[h]))

    # standalone @255788: no pair, NUL right after name
    check("standalone @255788 no pair + NUL after name",
          all(not (t <= 255788 < v + len(val)) for t, v, val in PAIRS)
          and d[255788 + 14] == 0, d[255788:255788 + 16])

    # distinct values + hex-int parse
    vals = sorted({v for _, _, v in got})
    check("distinct values x2 exact", vals == ["0x3C0000", "0x3c0000"], vals)
    check("distinct counts 5 uppercase / 1 lowercase",
          sum(v == "0x3C0000" for _, _, v in got) == 5 and sum(v == "0x3c0000" for _, _, v in got) == 1)
    for v in vals:
        check(f"int({v},16)=3932160", int(v, 16) == 3932160, int(v, 16))
        check(f"audit parse row {v}", f"| `{v}` | `int(\"{v}\", 16)` | `0x3C0000` | 3932160 |" in audit_text)

    for tok in ["REFRESHTAGS-VALUES-NAMED", f"DISPLAYDXE_EFI_SHA={PE_SHA}", "DISPLAYDXE_EFI_SIZE=323584",
                "REFRESHTAGS_HITS=13", "REFRESHTAGS_PAIRS=6", "REFRESHTAGS_STANDALONE=1",
                "REFRESHTAGS_HDR3_TAG=231741", "REFRESHTAGS_HDR3_VAL_AT=231757", "REFRESHTAGS_HDR3_VAL=0x3C0000",
                "REFRESHTAGS_HDR4_TAG=236742", "REFRESHTAGS_HDR4_VAL_AT=236758",
                "REFRESHTAGS_HDR5_TAG=241666", "REFRESHTAGS_HDR5_VAL_AT=241682",
                "REFRESHTAGS_HDR6_TAG=246560", "REFRESHTAGS_HDR6_VAL_AT=246576",
                "REFRESHTAGS_DISTINCT_INT=3932160"]:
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
