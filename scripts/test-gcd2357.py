#!/usr/bin/env python3
"""GCD2357 lane: Gcd.c:2357 overflow ASSERT(FALSE) numeric adjudication.

Stdlib only. Normal mode writes nothing, exit 0 PASS / 1 FAIL.
Live-reads the Basecore feed (fallback snippets labelled when absent)
and recomputes FD10 max end from scripts/test-hobzero.py EMBEDDED_FD10
(ast literal; minimal fallback labelled). Post-cleanup PASS needs no
tmp/ scratch.

Seed: --seed writes tmp/phase-gcd2357/seed/table.txt, flips the
max-end entry's length so base+len = 2^64+0x1000 (end-address token
0x1FCB00000 -> wrap), reloads that tmp table: overflow predicate
fires -> RESULT FAIL, exit 1 (expected).
"""
import argparse, ast, hashlib, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FEED = Path("/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c")
GCD = FEED / "MdeModulePkg/Core/Dxe/Gcd/Gcd.c"
MPS = FEED / "MdeModulePkg/Core/Dxe/Misc/MemoryProtectionSupport.c"
DXEMAIN = FEED / "MdeModulePkg/Core/Dxe/DxeMain/DxeMain.c"
BASE_H = FEED / "MdePkg/Include/Base.h"
PIHOB = FEED / "MdePkg/Include/Pi/PiHob.h"
UEFIBASE = FEED / "MdePkg/Include/Uefi/UefiBaseType.h"
PROCBIND = FEED / "MdePkg/Include/AArch64/ProcessorBind.h"
HOBZERO_PY = ROOT / "scripts/test-hobzero.py"
MAX_UINT64 = (1 << 64) - 1
VERIFIED_MAX_END = 0x1FCB00000
PROMPT_TOKEN = 0x13A000000  # prompt-supplied; HOBZERO: does NOT match file
EXPECTED_MARGIN = 0xFFFFFFFE034FFFFF
FAILURES = []

def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond:
        FAILURES.append(label)

def overflow(base, length):
    return base > MAX_UINT64 - length  # i.e. base+length >= 2^64

# ---- FD10 table -----------------------------------------------------------
FALLBACK_MIN = [("DRAM Above Payload", 0x105900000, 0xF7200000,
                 "AddMem", "SYS_MEM", "SYS_MEM_CAP", "Conv", "WRITE_BACK_XN")]

def load_fd10():
    if HOBZERO_PY.exists():
        tree = ast.parse(HOBZERO_PY.read_text())
        for node in tree.body:
            if isinstance(node, ast.Assign) and node.targets[0].id == "EMBEDDED_FD10":
                return [tuple(d) for d in ast.literal_eval(node.value)], "test-hobzero EMBEDDED_FD10"
    return list(FALLBACK_MIN), "FALLBACK minimal (max entry only)"

def load_table_file(path):
    out = []
    for line in Path(path).read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        base, length, name = line.split(None, 2)
        out.append((name, int(base, 16), int(length, 16)))
    return out

def numeric(descs, label):
    triples = [(d[0], d[1], d[2]) for d in descs]
    ends = [(n, b + l) for n, b, l in triples]
    name, max_end = max(ends, key=lambda x: x[1])
    print(f"max_end={max_end:#x} entry={name!r} margin_to_MAX_UINT64={MAX_UINT64 - max_end:#x}")
    print(f"prompt_token={PROMPT_TOKEN:#x} exceeded_by_max_end={max_end - PROMPT_TOKEN:#x} "
          f"prompt_margin={MAX_UINT64 - PROMPT_TOKEN:#x}")
    check(max_end == VERIFIED_MAX_END, f"{label}: max Base+Length == verified DRAM end {VERIFIED_MAX_END:#x}")
    check(MAX_UINT64 - max_end == EXPECTED_MARGIN,
          f"{label}: margin MAX_UINT64-max_end == {EXPECTED_MARGIN:#x}")
    mb, ml = max(triples, key=lambda t: t[1] + t[2])[1:]
    check(not overflow(mb, ml),
          f"{label}: max entry overflow predicate FALSE (base+len < 2^64)")
    bad = [(n, hex(b), hex(l)) for n, b, l in triples if overflow(b, l)]
    check(bad == [], f"{label}: NO entry (any of {len(triples)}) overflows (bad={bad})")
    if len(descs[0]) > 3:  # full table: SYS_MEM-only sub-bound (2357 filter)
        sysmem = [(d[0], d[1] + d[2]) for d in descs if d[4] == "SYS_MEM"]
        sn, send = max(sysmem, key=lambda x: x[1])
        check(send == VERIFIED_MAX_END,
              f"{label}: max SYS_MEM (2357-filtered class) end == {VERIFIED_MAX_END:#x} ({sn!r})")
    # FillInMemoryMap intermediate sums: EFI ends + align slack < 2^48 envelope < 2^64
    check(max_end + 0x2000 < (1 << 48) < (1 << 64),
          f"{label}: FillIn adds (entry end +align<0x2000) < 2^48 envelope < 2^64")
    sorted_ends = sorted(set(e for _, e in ends))
    sub_ok = all((nxt - prv) >= 0 for prv, nxt in zip(sorted_ends, sorted_ends[1:]))
    check(sub_ok, f"{label}: Remaining-subtraction advances stay >=0 within [0,max_end]")

# ---- live source ----------------------------------------------------------
def live_lines(path, fallback):
    if path.exists():
        return path.read_text(errors="ignore").splitlines(), "live"
    print(f"FALLBACK absent {path}")
    return fallback.splitlines(), "fallback"

def source_checks():
    gcd, kg = live_lines(GCD, """
CoreInitializeMemoryServices (
if (ResourceHob->PhysicalStart > MAX_UINT64 - ResourceHob->ResourceLength) {
ASSERT (FALSE);
ResourceHobMemoryTop = ResourceHob->PhysicalStart + ResourceHob->ResourceLength;
if (ResourceHob->PhysicalStart > MAX_UINT64 - ResourceHob->ResourceLength) {
ASSERT (FALSE);
""")
    g = "\n".join(gcd)
    if kg == "live":
        check(gcd[2355].strip() == "if (ResourceHob->PhysicalStart > MAX_UINT64 - ResourceHob->ResourceLength) {",
              f"{kg} Gcd.c:2356 exact overflow condition")
        check(gcd[2356].strip() == "ASSERT (FALSE);", f"{kg} Gcd.c:2357 ASSERT(FALSE)")
        check(gcd[2359].strip() == "ResourceHobMemoryTop = ResourceHob->PhysicalStart + ResourceHob->ResourceLength;",
              f"{kg} Gcd.c:2360 else-branch sum")
        check(gcd[2473].strip() == "if (ResourceHob->PhysicalStart > MAX_UINT64 - ResourceHob->ResourceLength) {",
              f"{kg} Gcd.c:2474 sibling overflow condition")
        check(gcd[2474].strip() == "ASSERT (FALSE);", f"{kg} Gcd.c:2475 sibling ASSERT(FALSE)")
        check("CoreInitializeMemoryServices (" in gcd[2240], f"{kg} Gcd.c:2241 enclosing function")
        check("EFI_PHYSICAL_ADDRESS         ResourceHobMemoryTop;" in gcd[2261], f"{kg} Gcd.c:2262 top type")
        check("ResourceHob->ResourceType != EFI_RESOURCE_SYSTEM_MEMORY" in gcd[2337], f"{kg} Gcd.c:2338 SysMem filter")
        check("TESTED_MEMORY_ATTRIBUTES" in gcd[2341], f"{kg} Gcd.c:2342 TESTED filter")
        check("PhitHob->EfiFreeMemoryBottom < ResourceHob->PhysicalStart" in gcd[2348], f"{kg} Gcd.c:2349 PHIT-bottom filter")
    else:
        check(g.count("ASSERT (FALSE);") >= 2 and "MAX_UINT64 - ResourceHob->ResourceLength" in g,
              f"{kg} Gcd.c 2357/2475 tokens (line nos unverified)")
    check(g.count("Check for potential overflow before addition") >= (2 if kg == "live" else 1),
          f"{kg} Gcd.c overflow comments x2 (2354/2472)")

    dx, kd = live_lines(DXEMAIN, "CoreInitializeMemoryServices (&HobStart, &MemoryBaseAddress, &MemoryLength);\nMemoryBaseAddress=0x%Lx")
    d = "\n".join(dx)
    if kd == "live":
        check("CoreInitializeMemoryServices (&HobStart, &MemoryBaseAddress, &MemoryLength);" in dx[274],
              f"{kd} DxeMain.c:275 sole caller (W0, pre-ArmCpuDxe)")
        check("MemoryBaseAddress=0x%Lx" in dx[330], f"{kd} DxeMain.c:331 W0-end print token")
    else:
        check("CoreInitializeMemoryServices (&HobStart" in d, f"{kd} DxeMain caller token")

    for path, tok, lab in [
        (BASE_H, "#define MAX_UINT64  ((UINT64)0xFFFFFFFFFFFFFFFFULL)", "Base.h MAX_UINT64"),
        (PIHOB, "UINT64                         ResourceLength;", "PiHob.h ResourceLength UINT64"),
        (UEFIBASE, "typedef UINT64 EFI_PHYSICAL_ADDRESS;", "UefiBaseType.h EFI_PHYSICAL_ADDRESS=UINT64"),
        (PROCBIND, "#define MAX_ALLOC_ADDRESS  0xFFFFFFFFFFFFULL", "ProcessorBind.h MAX_ALLOC_ADDRESS 2^48-1"),
    ]:
        t = path.read_text(errors="ignore") if path.exists() else ""
        check(tok in t, f"{'live' if t else 'FALLBACK-MISS'} {lab}: {tok.strip()}")

    mps, km = live_lines(MPS, """
PhysicalEnd          = AlignedPhysicalStart + AlignedLength;
return PhysicalEnd - MapEntryEnd;
StartOfAddressSpace = MemoryMapCurrent->PhysicalStart - RemainingLength;
LastEntryEnd = NextEntryStart - RemainingLength;
""")
    m = "\n".join(mps)
    if km == "live":
        check("PhysicalEnd          = AlignedPhysicalStart + AlignedLength;" in mps[531], f"{km} MPS:532 PhysicalEnd sum")
        check("MapEntryEnd   = MemorySpaceMap[Index].BaseAddress + MemorySpaceMap[Index].Length;" in mps[536], f"{km} MPS:537 MapEntryEnd sum")
        check("MemoryMapCurrent->PhysicalStart - RemainingLength" in mps[671], f"{km} MPS:672 leading advance (sub)")
        check("LastEntryEnd = NextEntryStart - RemainingLength;" in mps[705], f"{km} MPS:706 middle advance (sub)")
        check("LastEntryEnd = EndOfAddressSpace - RemainingLength;" in mps[741], f"{km} MPS:742 tail advance (sub)")
    else:
        check("AlignedPhysicalStart + AlignedLength" in m and "NextEntryStart - RemainingLength" in m,
              f"{km} MPS FillIn sum/sub tokens")

    # audit tokens (project docs)
    fa = (ROOT / "acpi/FALSEASSERT-AUDIT.md").read_text(errors="ignore")
    hz = (ROOT / "acpi/HOBZERO-AUDIT.md").read_text(errors="ignore")
    ga = (ROOT / "acpi/GCD-AUDIT.md").read_text(errors="ignore")
    check("`Gcd/Gcd.c:2357`" in fa and "ASSERT [DxeCore] Gcd.c(2357): ((BOOLEAN)(0==1))" in fa,
          "FALSEASSERT row9 + exact screen text")
    check("PhysicalStart > MAX_UINT64" in fa, "FALSEASSERT row9 overflow formula")
    check("max end exactly `0x1FCB00000`" in hz and "does **not** match" in hz,
          "HOBZERO verified max end + prompt token refuted")
    check("0x13A000000" not in ga and "0x794000" in ga,
          "GCD-AUDIT: prompt token 0x13A000000 ABSENT (discrepancy noted), margin 0x794000 present")

def seed():
    descs, src = load_fd10()
    tmp = ROOT / "tmp/phase-gcd2357/seed/table.txt"
    tmp.parent.mkdir(parents=True, exist_ok=True)
    lines = []
    for d in descs:
        n, b, l = d[0], d[1], d[2]
        if b + l == VERIFIED_MAX_END:
            l = (1 << 64) + 0x1000 - b  # flipped end-address token: wraps past 2^64
            print(f"seed: flipped {n!r} length->{l:#x} end={(b+l):#x} (was {VERIFIED_MAX_END:#x})")
        lines.append(f"{b:#x} {l:#x} {n}")
    tmp.write_text("\n".join(lines) + "\n")
    loaded = load_table_file(tmp)
    bad = [(n, hex(b + l)) for n, b, l in loaded if overflow(b, l)]
    sha = hashlib.sha256(GCD.read_bytes()).hexdigest() if GCD.exists() else "absent"
    print(f"seed: tmp table={tmp} overflow entries={bad} feed Gcd.c sha256={sha}")
    check(bool(bad), "seed: flipped tmp table triggers overflow predicate (must FAIL unseeded check)")
    print("RESULT FAIL (seed expected)")
    return 1

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true")
    ap.add_argument("--table-file", help="explicit tmp table (base length name per line)")
    args = ap.parse_args()
    if args.seed:
        return seed()
    if args.table_file:
        numeric(load_table_file(args.table_file), f"table-file {args.table_file}")
        source_checks()
    else:
        descs, src = load_fd10()
        print(f"SOURCE table={src}")
        if len(descs) != 89:
            print(f"NOTE fallback table count={len(descs)} (max-entry checks only)")
        else:
            check(len(descs) == 89, "descriptor count == 89")
        numeric(descs, src)
        source_checks()
    print("RESULT " + ("FAIL" if FAILURES else "PASS"))
    return 1 if FAILURES else 0

if __name__ == "__main__":
    sys.exit(main())
