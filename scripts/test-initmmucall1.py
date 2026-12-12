#!/usr/bin/env python3
"""INITMMUCALL1 harness (stdlib only, read-only, nice -n 10, <=30s).

Live re-read MemoryInitPeiLib.c:195-215 InitMmu call segment verbatim,
MemoryPeim signature :58-64 / span to :215, while :106/:142, EOF :215
total 215 lines. --seed: scratch copy tmp/phase-initmmucall1/,
InitMmu ( -> InitMmuX ( at :207, FAIL rc1 (seed+scratch deleted in-run).
Exit 0 pass / 1 fail / 2 blocked.
"""
import argparse, hashlib, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-initmmucall1"
SRC = Path("/home/signalss/a71/uefi/Mu_Basecore/ArmPlatformPkg/MemoryInitPei/MemoryInitPeiLib.c")
SHA = "dc5e6ff9d3ae922d1e3b26daee38a4bbab7065754de791232090f13a4ed97af2"
AUDIT = ROOT / "INITMMUCALL1-AUDIT.md"
fails = []

SEG = [  # :195-215 incl blanks (harness actuals; audit quotes nonblank)
    '',                                                                                  # 195
    '        Found = TRUE;',                                                             # 196
    '        break;',                                                                    # 197
    '      }',                                                                           # 198
    '',                                                                                  # 199
    '      NextHob.Raw = GET_NEXT_HOB (NextHob);',                                       # 200
    '    }',                                                                             # 201
    '',                                                                                  # 202
    '    ASSERT (Found);',                                                               # 203
    '  }',                                                                               # 204
    '',                                                                                  # 205
    '  // Build Memory Allocation Hob',                                                 # 206
    '  InitMmu (MemoryTable);',                                                          # 207
    '',                                                                                  # 208
    '  if (FeaturePcdGet (PcdPrePiProduceMemoryTypeInformationHob)) {',                 # 209
    '    // Optional feature that helps prevent EFI memory map fragmentation.',         # 210
    '    BuildMemoryTypeInformationHob ();',                                             # 211
    '  }',                                                                               # 212
    '',                                                                                  # 213
    '  return EFI_SUCCESS;',                                                             # 214
    '}',                                                                                 # 215
]
SIG = ['EFI_STATUS', 'EFIAPI', 'MemoryPeim (',
       '  IN EFI_PHYSICAL_ADDRESS  UefiMemoryBase,', '  IN UINT64                UefiMemorySize', '  )', '{']  # :58-64
W106 = '  while ((NextHob.Raw = GetNextResourceHob (NextHob.Raw)) != NULL) {'
W142 = '    while ((NextHob.Raw = GetNextResourceHob (NextHob.Raw)) != NULL) {'
CALL207 = '  InitMmu (MemoryTable);'

def check(label, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {label}" + (f"  {detail}" if detail else ""))
    if not ok: fails.append(label)
    return ok

def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def lines(p): return Path(p).read_text(errors="ignore").splitlines()
def norm(p): return re.sub(r"\s+", " ", Path(p).read_text(errors="ignore"))
def at(ls, n): return ls[n-1] if 1 <= n <= len(ls) else "<OOB>"

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true")
    a = ap.parse_args()
    if not SRC.exists():
        print(f"BLOCKED absent {SRC}"); return 2
    target, seed_path = SRC, None
    if a.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "seed-MemoryInitPeiLib.c"
        txt = SRC.read_text(errors="ignore")
        assert txt.count("InitMmu (MemoryTable);") == 1
        seed_path.write_text(txt.replace("InitMmu (MemoryTable);", "InitMmuX (MemoryTable);", 1))
        target = seed_path
        print(f"SEED scratch {seed_path} InitMmu->InitMmuX at :207 FAIL-by-design")

    print(f"HASH {SRC} {SRC.stat().st_size} {sha(SRC)}")
    check("sha MATCH dc5e6ff9..af2", sha(SRC) == SHA)
    check("bytes 7325", SRC.stat().st_size == 7325, str(SRC.stat().st_size))

    ls = lines(target)
    check("segment :195-215 verbatim incl blanks (21 lines)", ls[194:215] == SEG,
          f"diff={[(195+i,x,y) for i,(x,y) in enumerate(zip(ls[194:215],SEG)) if x!=y][:4]}")
    nonblank = [x for x in SEG if x.strip()]
    check("segment nonblank 15 / blank 6", len(nonblank) == 15 and SEG.count('') == 6, f"{len(nonblank)}/6")
    check(":207 MATCH ARMPLATMMU1 token", at(ls, 207) == CALL207, repr(at(ls, 207)))
    seg_text = "\n".join(ls[194:215])
    check("InitMmu call count in segment ==1", seg_text.count("InitMmu (MemoryTable);") == 1)
    inside = at(ls, 207)[at(ls, 207).index("(")+1: at(ls, 207).rindex(")")]
    cargs = [x.strip() for x in inside.split(",")]
    check("InitMmu call arg lines ==1 verbatim ['MemoryTable']", cargs == ['MemoryTable'], str(cargs))

    check("MemoryPeim signature :58-64 verbatim", ls[57:64] == SIG, repr(at(ls, 60)))
    check("MemoryPeim open :64 { close :215 } span :58-215 (prior :60-215)", at(ls, 64) == '{' and at(ls, 215) == '}')
    check("while :106 verbatim MATCH", at(ls, 106) == W106, repr(at(ls, 106)))
    check("while :142 verbatim MATCH", at(ls, 142) == W142, repr(at(ls, 142)))

    check("EOF last line :215 } verbatim", ls[-1] == '}', repr(ls[-1]))
    check("total lines 215 arithmetic", len(ls) == 215 and 215 - 195 + 1 == 21, str(len(ls)))

    check("audit exists", AUDIT.exists(), str(AUDIT))
    if AUDIT.exists():
        t = norm(AUDIT)
        for tok in ["INITMMUCALL-SEGMENT-NAMED", SHA[:12], "InitMmu (MemoryTable);",
                    "Found = TRUE;", "BuildMemoryTypeInformationHob ();", "return EFI_SUCCESS;",
                    "MemoryPeim (", W106.strip(), W142.strip()]:
            check(f"audit token {tok[:60]!r}", tok in t)
    for prior, toks in [
        ("ARMPLATMMU1-AUDIT.md", ["InitMmu (MemoryTable);", "MemoryPeim", "dc5e6ff9d3ae922d", "while ((NextHob.Raw = GetNextResourceHob (NextHob.Raw)) != NULL)"]),
        ("ARMMMU1-AUDIT.md", ["MemoryInitPeiLib.c:36", "ArmConfigureMmu (MemoryTable, &TranslationTableBase, &TranslationTableSize);", "dc5e6ff9"]),
    ]:
        p = ROOT / prior
        check(f"prior {prior} exists", p.exists())
        if p.exists():
            t = norm(p)
            for tok in toks: check(f"prior {prior} token {tok[:50]!r}", tok in t)

    if seed_path is not None:
        print(f"SEED-CLEANUP {seed_path}")
        seed_path.unlink(missing_ok=True)
        try: SCRATCH.rmdir()
        except OSError: pass
    print("RESULT " + ("PASS" if not fails else f"FAIL n={len(fails)} {fails}"))
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())
