#!/usr/bin/env python3
"""DXESEQ lane harness: DxeCore entry sequence + GCD-vs-MemoryProtection order.

Stdlib only, host-only, writes nothing. Exit 0 PASS, 1 FAIL.

Parses live Basecore DxeMain.c (feed snapshot; embedded fallback labelled
when absent or --fallback): asserts the ordered DxeMain() call/print token
sequence from InitializeCpuExceptionHandlers through gBds->Entry, the key
live line numbers (:275 MemoryServices, :297 GcdServices, :475
MemoryProtection register, :550 CoreDispatcher), and the
GCD-vs-memprot order
  CoreInitializeMemoryServices < CoreInitializeGcdServices
    < CoreInitializeMemoryProtection < CoreDispatcher
i.e. the CpuArch-protocol MemoryProtection notify is *registered* only
after both GCD stages, and can only *fire* later, during CpuDxe dispatch
inside CoreDispatcher.

Seed: --dxemain-c <tmp copy> with the CoreInitializeMemoryProtection ()
call line swapped before CoreInitializeMemoryServices () must FAIL
exit 1 (see logs/phase-dxeseq-seed.log). --seed-swap does the same swap
in memory (no file written) and must likewise FAIL.
"""
import argparse, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FEED = Path("/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c")
DXEMAIN = FEED / "MdeModulePkg/Core/Dxe/DxeMain/DxeMain.c"

# Ordered DxeMain() tokens (whitespace-normalized). Prints included so a
# sequence regression that drops/moves a visible line also fails here.
TOKENS = [
    "InitializeCpuExceptionHandlers (VectorInfoList);",
    "InitializeSeparateExceptionStacks (NULL, NULL);",
    "InitializeDebugAgent (DEBUG_AGENT_INIT_DXE_CORE, HobStart, NULL);",
    "CoreInitializeMemoryServices (&HobStart, &MemoryBaseAddress, &MemoryLength);",
    "MemoryProfileInit (HobStart);",
    "CoreInitializeHandleServices ();",
    "CoreInitializeImageServices (HobStart);",
    "CoreInitializeGcdServices (&HobStart, MemoryBaseAddress, MemoryLength);",
    "ProcessLibraryConstructorList (gDxeCoreImageHandle, gDxeCoreST);",
    '"%a: MemoryBaseAddress=0x%Lx MemoryLength=0x%Lx\\n"',
    '"HOBLIST address in DXE = 0x%p\\n"',
    "CoreInitializeEventServices ();",
    "CoreInitializeMemoryAttributesTable ();",
    "CoreInitializeMemoryProtection ();",
    "CoreNotifyOnProtocolInstallation ();",
    "FwVolBlockDriverInit (gDxeCoreImageHandle, gDxeCoreST);",
    "FwVolDriverInit (gDxeCoreImageHandle, gDxeCoreST);",
    "InitializeSectionExtraction (gDxeCoreImageHandle, gDxeCoreST);",
    "CoreInitializeDispatcher ();",
    "CoreDispatcher ();",
    "gBds->Entry (gBds);",
]
# Live-feed line numbers (snapshot-FD10 DxeMain.c byte-identical, verified lane).
KEY_LINES = {
    "CoreInitializeMemoryServices (&HobStart, &MemoryBaseAddress, &MemoryLength);": 275,
    "MemoryProfileInit (HobStart);": 277,
    "CoreInitializeGcdServices (&HobStart, MemoryBaseAddress, MemoryLength);": 297,
    "CoreInitializeMemoryProtection ();": 475,
    "CoreNotifyOnProtocolInstallation ();": 525,
    "CoreDispatcher ();": 550,
}
FALLBACK = "\n".join(TOKENS)

FAILURES = []
def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond: FAILURES.append(label)

def swap_memprot_before_memservices(text):
    """Seed: move the MemProt-register call before MemoryServices call."""
    lines = text.splitlines()
    mi = next(i for i, l in enumerate(lines) if "CoreInitializeMemoryProtection ();" in l)
    moved = lines.pop(mi)
    si = next(i for i, l in enumerate(lines) if "CoreInitializeMemoryServices (&HobStart" in l)
    lines.insert(si, moved)
    return "\n".join(lines) + "\n"

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dxemain-c", help="explicit DxeMain.c to parse (seed copies)")
    ap.add_argument("--fallback", action="store_true", help="force embedded fallback")
    ap.add_argument("--seed-swap", action="store_true", help="seed: swap MemProt before MemoryServices in memory, must FAIL")
    args = ap.parse_args()
    norm = lambda t: re.sub(r"\s+", " ", t)

    if args.dxemain_c:
        p = Path(args.dxemain_c); check(p.exists(), f"explicit --dxemain-c exists: {p}")
        text = p.read_text(errors="ignore") if p.exists() else ""; kind = "explicit"
    elif args.fallback or not DXEMAIN.exists():
        if not args.fallback:
            print(f"FALLBACK DxeMain.c absent ({DXEMAIN}); using embedded constants")
        text, kind = FALLBACK, "fallback"
    else:
        text, kind = DXEMAIN.read_text(errors="ignore"), "live"
    if args.seed_swap:
        text = swap_memprot_before_memservices(text)
        print("SEED swap-memprot-before-memoryservices applied (in memory)")
        kind += "+seed"

    n = norm(text)
    pos = []
    for tok in TOKENS:
        i = n.find(norm(tok))
        pos.append(i)
        check(i >= 0, f"{kind} token present: {tok}")
    check(all(a >= 0 for a in pos) and pos == sorted(pos) and len(set(pos)) == len(pos),
          f"{kind} DxeMain sequence strictly increasing ({len(TOKENS)} tokens)")

    def at(tok): return n.find(norm(tok))
    mem = at("CoreInitializeMemoryServices (&HobStart, &MemoryBaseAddress, &MemoryLength);")
    gcd = at("CoreInitializeGcdServices (&HobStart, MemoryBaseAddress, MemoryLength);")
    prot = at("CoreInitializeMemoryProtection ();")
    disp = at("CoreDispatcher ();")
    check(0 <= mem < gcd < prot < disp,
          f"{kind} GCD-vs-memprot order: MemoryServices < GcdServices < MemoryProtectionRegister < CoreDispatcher "
          f"({mem} < {gcd} < {prot} < {disp}) -- notify registered after GCD, fires in dispatch")
    check(0 <= at("MemoryProfileInit (HobStart);") < gcd,
          f"{kind} MemoryProfileInit (post-length-assert proof) before GcdServices priming")
    check(0 <= gcd < at('"%a: MemoryBaseAddress=0x%Lx MemoryLength=0x%Lx\\n"'),
          f"{kind} GcdServices before DxeMain MemoryBaseAddress print (earliest full-GCD-pass proof)")

    if kind.startswith("live") and not args.seed_swap:
        lines = text.splitlines()
        for tok, want in KEY_LINES.items():
            got = [i + 1 for i, l in enumerate(lines) if norm(tok) in norm(l)]
            check(got == [want], f"live DxeMain.c line {want}: {tok} (got {got})")

    print("RESULT " + ("FAIL" if FAILURES else "PASS"))
    return 1 if FAILURES else 0

if __name__ == "__main__":
    sys.exit(main())
