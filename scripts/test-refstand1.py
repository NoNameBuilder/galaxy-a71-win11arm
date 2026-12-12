#!/usr/bin/env python3
"""REFSTAND1 harness: live re-scan asserts REFSTAND1-AUDIT.md actuals (stdlib only).
--seed flips REFSTAND-CONTEXT-NAMED in a scratch copy of the audit -> FAIL rc1 (expected).
Scratch tmp/phase-refstand1/ self-cleaned every run.
"""
import argparse, hashlib, pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-refstand1"
AUDIT = ROOT / "REFSTAND1-AUDIT.md"
BIN = pathlib.Path("/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi")
PE_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
TOKEN = b"DSIRefreshRate"; STANDALONE = 255788; EOF = 323584
CHECKS = []

def check(name, cond, detail=""):
    CHECKS.append((name, bool(cond), str(detail)))
    print(f"{'PASS' if cond else 'FAIL'} {name} {detail}".rstrip())

def hits(d, tok):
    out, i = [], 0
    while (j := d.find(tok.encode(), i)) >= 0:
        out.append(j); i = j + 1
    return out

def runs_in(d, lo, hi):
    return [(lo + m.start(), m.group(0).decode()) for m in re.finditer(rb"[\x20-\x7e]{4,}", d[lo:hi])]

# +-192B window d[255788-192:255788+192], runs on window bytes (last run window-truncated)
WINDOW_RUNS = [(255604, "InvertDataPolarity"), (255650, "InvertVsyncPolairty"),
               (255696, "InvertHsyncPolarity"), (255742, "PanelId"),
               (255788, "DSIRefreshRate"), (255834, "DSIDynamicRefreshRates"),
               (255880, "DSIBitClockFrequency"), (255926, "DSILanes"),
               (255972, "DSICPhyM")]
FOLLOWING3 = [(255834, "DSIDynamicRefreshRates"), (255880, "DSIBitClockFrequency"),
              (255926, "DSILanes")]
# tag-name-only census, method: W=[hit-24, hit+len+24); eq-free = no b"=" in W;
# XML member = byte before hit is "<" (open) or "</" (close) => value run in W.
# tag-only = eq-free AND not XML member.
CENSUS = {  # token: (total hits, eq-free hits, tag-only hits)
    "DSIBitClockFrequency": (9, [255880], [255880]),
    "HorizontalActive": (13, [212071, 212093, 255098], [255098]),
    "DSIRefreshRate": (13, [213712, 213737, 226161, 226186, 231742, 231767,
                            236743, 236768, 241667, 241692, 246561, 246586, 255788],
                       [255788])}

def census(d, tok):
    L = len(tok); eqfree, tagonly = [], []
    for h in hits(d, tok):
        if b"=" not in d[max(0, h - 24):h + L + 24]:
            eqfree.append(h)
            if not (d[h - 1:h] == b"<" or d[h - 2:h] == b"</"):
                tagonly.append(h)
    return eqfree, tagonly

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true"); args = ap.parse_args()
    audit_text = AUDIT.read_text(errors="replace") if AUDIT.exists() else ""
    if args.seed:
        seed = SCRATCH / "seed" / "REFSTAND1-AUDIT.md"; seed.parent.mkdir(parents=True, exist_ok=True)
        seed.write_text(audit_text.replace("REFSTAND-CONTEXT-NAMED", "REFSTAND-SEEDFLIP"))
        audit_text = seed.read_text(errors="replace")
        print(f"SEED flipped REFSTAND-CONTEXT-NAMED in {seed}")

    d = BIN.read_bytes() if BIN.exists() else b""
    sha = hashlib.sha256(d).hexdigest()
    check("efi size 323584 sha MATCH", len(d) == EOF and sha == PE_SHA, f"len={len(d)} sha={sha[:12]}")

    # standalone re-location, drift vs quoted 255788
    got = hits(d, "DSIRefreshRate")
    check("DSIRefreshRate census x13, standalone last @255788 drift 0",
          len(got) == 13 and got[-1] == STANDALONE and got[-1] - 255788 == 0, got)

    # +-192B window runs exact (x9 <=25) + quoted + 46B stride gaps
    wruns = runs_in(d, STANDALONE - 192, STANDALONE + 192)
    check("window [255596,255980) runs x9 exact (<=25)", wruns == WINDOW_RUNS, wruns)
    check("window runs 46B stride", all(b[0] - a[0] == 46 for a, b in zip(WINDOW_RUNS, WINDOW_RUNS[1:])))
    check("audit quotes window runs", all(t in audit_text for _, t in WINDOW_RUNS))
    check("standalone slot NUL pad", d[STANDALONE + 14] == 0 and d[STANDALONE - 1] == 0,
          d[STANDALONE:STANDALONE + 46].hex())

    # 46-stride table run chain InterfaceType..EDPMaxAuxRetry
    allruns = runs_in(d, 0, len(d)); idx = [i for i, (o, s) in enumerate(allruns) if o == 254776]
    chain = []
    if idx:
        j = idx[0]
        while j + 1 < len(allruns) and allruns[j + 1][0] - allruns[j][0] == 46:
            j += 1
        chain = allruns[idx[0]:j + 1]
    check("table chain x142 gaps 46 first/last exact",
          len(chain) == 142 and chain[0] == (254776, "InterfaceType") and chain[-1][0] == 261262, chain[:1] + chain[-1:])
    check("audit quotes table first/last runs",
          "InterfaceType" in audit_text and "EDPMaxAuxRetry" in audit_text)

    # tag-name-only census per token
    for tok, (total, eqfree_exp, tagonly_exp) in CENSUS.items():
        th = hits(d, tok); eqfree, tagonly = census(d, tok)
        check(f"{tok} total x{total} eq-free {eqfree_exp} tag-only {tagonly_exp}",
              len(th) == total and eqfree == eqfree_exp and tagonly == tagonly_exp, (len(th), eqfree, tagonly))
        for h in tagonly_exp:
            check(f"audit tag-only row {tok}@{h}", str(h) in audit_text)
    check("hdr1 HorizontalActive pair is XML value 640 (eq-free trap)",
          d[212071:212093 + 16] == b"HorizontalActive>640</HorizontalActive", d[212070:212110])

    # EOF distance arithmetic + following runs
    check("EOF dist 323584-255788=67796", EOF - STANDALONE == 67796, EOF - STANDALONE)
    check("after-name dist 323584-255802=67782", EOF - (STANDALONE + 14) == 67782, EOF - (STANDALONE + 14))
    check("after body6 open#6 255788-249037=6751", STANDALONE - 249037 == 6751, STANDALONE - 249037)
    after = [r for r in allruns if r[0] > STANDALONE]
    check("following 3 runs exact (table slots)", after[:3] == FOLLOWING3, after[:3])
    check("audit quotes following runs", all(t in audit_text for _, t in FOLLOWING3))

    for tok in ["REFSTAND-CONTEXT-NAMED", f"DISPLAYDXE_EFI_SHA={PE_SHA}", "DISPLAYDXE_EFI_SIZE=323584",
                "REFSTAND_SHA=MATCH", "REFSTAND_STANDALONE_AT=255788", "REFSTAND_STANDALONE_DRIFT=0",
                "REFSTAND_TABLE_STRIDE=46", "REFSTAND_TABLE_RUNS=142", "REFSTAND_EOF_DIST=67796",
                "REFSTAND_AFTER_NAME_DIST=67782", "REFSTAND_DSIBITCLOCK_TOTAL=9",
                "REFSTAND_DSIBITCLOCK_TAGONLY=255880", "REFSTAND_HORIZONTAL_TOTAL=13",
                "REFSTAND_HORIZONTAL_TAGONLY=255098"]:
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
