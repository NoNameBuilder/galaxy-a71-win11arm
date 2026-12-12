#!/usr/bin/env python3
"""TAGTABLE1 harness: live re-decode asserts TAGTABLE1-AUDIT.md actuals (stdlib only).
--seed flips TAGTABLE-SLOTS-NAMED in a scratch copy of the audit -> FAIL rc1 (expected).
Scratch tmp/phase-tagtable1/ self-cleaned every run.
Slot method: off=254776+46*i; string=d[off:off+46].split(NUL,1)[0] ASCII.
"""
import argparse, hashlib, pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-tagtable1"
AUDIT = ROOT / "TAGTABLE1-AUDIT.md"
BIN = pathlib.Path("/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi")
PE_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
FIRST, END, STRIDE = 254776, 261262, 46
NAMED = {"HorizontalActive": (7, 255098), "DSIRefreshRate": (22, 255788),
         "DSIBitClockFrequency": (24, 255880)}
BND = {254684: "", 254730: "", 261262: "EDPMaxAuxRetry ", 261308: "",
       261354: "sp_cc_mdss_esc0_clk"}
CHECKS = []

def check(name, cond, detail=""):
    CHECKS.append((name, bool(cond), str(detail)))
    print(f"{'PASS' if cond else 'FAIL'} {name} {detail}".rstrip())

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true"); args = ap.parse_args()
    audit_text = AUDIT.read_text(errors="replace") if AUDIT.exists() else ""
    if args.seed:
        seed = SCRATCH / "seed" / "TAGTABLE1-AUDIT.md"; seed.parent.mkdir(parents=True, exist_ok=True)
        seed.write_text(audit_text.replace("TAGTABLE-SLOTS-NAMED", "TAGTABLE-SEEDFLIP"))
        audit_text = seed.read_text(errors="replace")
        print(f"SEED flipped TAGTABLE-SLOTS-NAMED in {seed}")

    d = BIN.read_bytes() if BIN.exists() else b""
    sha = hashlib.sha256(d).hexdigest()
    check("efi size 323584 sha MATCH", len(d) == 323584 and sha == PE_SHA, f"len={len(d)} sha={sha[:12]}")

    def dec(off):
        return d[off:off + STRIDE].split(b"\x00", 1)[0].decode("ascii", "replace")

    slots_lt = [(i, FIRST + STRIDE * i, dec(FIRST + STRIDE * i)) for i in range(1000)
                if FIRST + STRIDE * i < END]
    slots_incl = [(i, FIRST + STRIDE * i, dec(FIRST + STRIDE * i)) for i in range(1000)
                  if FIRST + STRIDE * i <= END]
    check("strict <261262 slots x141 vs claim 142 drift -1",
          len(slots_lt) == 141 and len(slots_lt) - 142 == -1, len(slots_lt))
    check("inclusive <=261262 slots x142", len(slots_incl) == 142, len(slots_incl))
    check("slot141 at end bound", slots_incl[141] == (141, 261262, "EDPMaxAuxRetry "), slots_incl[141:])
    check("first/last-lt exact", slots_incl[0] == (0, 254776, "InterfaceType")
          and slots_lt[-1] == (140, 261216, "EDPPowerUpWaitInMs"), (slots_incl[0], slots_lt[-1]))
    check("all incl non-empty unique printable NUL-terminated",
          all(s and all(32 <= ord(c) < 127 for c in s) and d[o + len(s)] == 0 for _, o, s in slots_incl)
          and len({s for _, _, s in slots_incl}) == 142, "")
    check("max len 27 none >40 capped", max(len(s) for _, _, s in slots_incl) == 27, max(len(s) for _, _, s in slots_incl))

    idx = {s: i for i, _, s in slots_incl}
    for tok, (slot0, at) in NAMED.items():
        check(f"{tok} slot0={slot0} (1-based #{slot0+1}) @{at}",
              idx.get(tok) == slot0 and slots_incl[slot0] == (slot0, at, tok), idx.get(tok))
        check(f"audit named row {tok}", str(at) in audit_text and tok in audit_text)

    # audit section-2 table rows == live inclusive decode (full list)
    rows = [(int(a), int(b), c) for a, b, c in re.findall(r"^\|(\d+)\|(\d+)\|(.*)\|$", audit_text, re.M)]
    check("audit table rows == live inclusive x142", rows == slots_incl, f"rows={len(rows)}")

    for off, exp in BND.items():
        check(f"boundary @{off} == {exp!r}", dec(off) == exp, repr(dec(off)))
    check("empty boundary slots start NUL", d[254684] == 0 and d[254730] == 0 and d[261308] == 0)
    check("261354 is suffix of disp_cc run @261352", d[261352:261354] == b"di", d[261352:261354])

    for tok in ["TAGTABLE-SLOTS-NAMED", f"DISPLAYDXE_EFI_SHA={PE_SHA}", "DISPLAYDXE_EFI_SIZE=323584",
                "TAGTABLE_SHA=MATCH", "TAGTABLE_STRIDE=46", "TAGTABLE_FIRST=254776",
                "TAGTABLE_END_EXCL=261262", "TAGTABLE_SLOTS_LT_END=141",
                "TAGTABLE_SLOTS_INCLUSIVE=142", "TAGTABLE_CLAIM=142", "TAGTABLE_DRIFT_STRICT=-1",
                "TAGTABLE_HORIZONTAL_SLOT0=7", "TAGTABLE_REFRESH_SLOT0=22", "TAGTABLE_BITCLOCK_SLOT0=24",
                "TAGTABLE_FIRST_STR=InterfaceType", "TAGTABLE_LAST_LT_STR=EDPPowerUpWaitInMs"]:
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
