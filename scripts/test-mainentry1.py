#!/usr/bin/env python3
"""MAINENTRY1 harness: stdlib only, live re-read asserts. --seed flips tmp copy."""
import hashlib, pathlib, re, sys
ROOT = pathlib.Path("/home/signalss/galaxy-a71-win11arm")
SRC = pathlib.Path("/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Sec/AArch64/ModuleEntryPoint.S")
TMP = ROOT / "tmp/phase-mainentry1"
SHA = "1cb5a13059605947d4b8998279d054a68d788824407f2a19f6a8178509139e39"
SEG = {
 42:"ASM_PFX (MainEntryPoint):",43:"  // Get Stack Details",
 44:"  MOV64 (x0, FixedPcdGet64 (PcdCPUCoresStackBase))",
 45:"  MOV32 (x1, FixedPcdGet32 (PcdCPUCorePrimaryStackSize))",
 46:"",47:"  // Set Stack End Address",48:"  add   x2, x0, x1",
 49:"",50:"  // Set Stack Pointer"}
fails = []
def ck(ok, label, detail=""):
    print(("PASS " if ok else "FAIL ") + label + (f" :: {detail}" if detail and not ok else ""))
    if not ok: fails.append(label)
def main():
    seed = "--seed" in sys.argv
    target = SRC
    if seed:
        TMP.mkdir(parents=True, exist_ok=True)
        buf = SRC.read_bytes().replace(b"MainEntryPoint", b"MainEntryPoins")
        target = TMP / "seed-ModuleEntryPoint.S"
        target.write_bytes(buf)
        print(f"seed copy -> {target} (MainEntryPoint->MainEntryPoins flip)")
    raw = target.read_bytes(); lines = raw.decode().splitlines()
    sha = hashlib.sha256(raw).hexdigest()
    ck(len(raw) == 1885, "size 1885", str(len(raw)))
    ck(len(lines) == 73, "lines 73", str(len(lines)))
    ck(sha == SHA, "sha256 spot", sha)
    ck(hashlib.sha256(target.read_bytes()).hexdigest() == sha, "hash stable in-run")
    for n, want in SEG.items():
        got = lines[n-1] if len(lines) >= n else "<missing>"
        ck(got == want, f"segment :{n} verbatim", repr(got))
    # token census: word-boundary, case-sensitive, segment :42-:50 only
    seg = lines[41:50]
    for tok in ["sp", "mrs", "msr", "bl", "b", "mov"]:
        hits = [(i, l) for i, l in enumerate(seg, 42) if re.search(r"\b" + tok + r"\b", l)]
        cnt = sum(len(re.findall(r"\b" + tok + r"\b", l)) for l in seg)
        ck(cnt == 0 and hits == [], f"token {tok!r} x0 in :42-:50", f"cnt={cnt} hits={hits!r}")
    setup = [(i, l) for i, l in enumerate(seg, 42)
             if l.strip() and not l.strip().startswith("//") and not l.rstrip().endswith(":")]
    ck(setup == [(44, "  MOV64 (x0, FixedPcdGet64 (PcdCPUCoresStackBase))"),
                 (45, "  MOV32 (x1, FixedPcdGet32 (PcdCPUCorePrimaryStackSize))"),
                 (48, "  add   x2, x0, x1")], "setup-class lines exact", repr(setup))
    # fallthrough
    ck(lines[49] == "  // Set Stack Pointer", ":50 verbatim")
    ck(lines[49].strip().startswith("//") and not lines[49].rstrip().endswith(":"),
       ":50 comment-class (not label/instruction)")
    ck(lines[50] == "  mov   sp, x2", ":51 fallthrough instruction verbatim")
    # branch contexts +-2
    ctx38 = [(i, lines[i-1]) for i in range(36, 41)]
    ctx40 = [(i, lines[i-1]) for i in range(38, 43)]
    ck(ctx38 == [(36, "  EL1_OR_EL2 (x0)"), (37, "1:bl    ASM_PFX (SetupExceptionLevel1)"),
                 (38, "  b     ASM_PFX (MainEntryPoint)"),
                 (39, "2:bl    ASM_PFX (SetupExceptionLevel2)"),
                 (40, "  b     ASM_PFX (MainEntryPoint)")], ":38 +-2 context exact", repr(ctx38))
    ck(ctx40 == [(38, "  b     ASM_PFX (MainEntryPoint)"),
                 (39, "2:bl    ASM_PFX (SetupExceptionLevel2)"),
                 (40, "  b     ASM_PFX (MainEntryPoint)"), (41, ""),
                 (42, "ASM_PFX (MainEntryPoint):")], ":40 +-2 context exact", repr(ctx40))
    # read-first audits quoted tokens
    for name, toks in [("SECENTRYLD1-AUDIT.md", ["1cb5a13059605947d4b8998279d054a68d788824407f2a19f6a8178509139e39",
                        "ASM_PFX (MainEntryPoint):", "mov   sp, x2", "SECENTRYLD-SEGMENT-NAMED"]),
                       ("MODENTRY1-AUDIT.md", ["bl    ASM_PFX (SetupExceptionLevel1)",
                        "b     ASM_PFX (MainEntryPoint)", "MODENTRY-ORDER-NAMED"])]:
        txt = (ROOT / name).read_text(errors="ignore")
        for t in toks: ck(t in txt, f"{name} quotes {t!r}")
    aud = (ROOT / "MAINENTRY1-AUDIT.md").read_text(errors="ignore")
    ck("MAINENTRY-BODY-NAMED" in aud, "verdict token in audit")
    for t in ["ASM_PFX (MainEntryPoint):", "  // Set Stack Pointer", "  mov   sp, x2",
              "  add   x2, x0, x1", "1cb5a13059605947d4b8998279d054a68d788824407f2a19f6a8178509139e39"]:
        ck(t in aud, f"audit quotes {t!r}")
    print(f"RESULT {'PASS' if not fails else 'FAIL'} fails={len(fails)} target={target}")
    return 1 if fails else 0
if __name__ == "__main__":
    sys.exit(main())
