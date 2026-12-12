#!/usr/bin/env python3
"""SECENTRYLD1 harness: stdlib only, live re-read asserts. --seed flips tmp copy."""
import hashlib, pathlib, sys
ROOT = pathlib.Path("/home/signalss/galaxy-a71-win11arm")
SRC = pathlib.Path("/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Sec/AArch64/ModuleEntryPoint.S")
SEC = pathlib.Path("/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Sec")
TMP = ROOT / "tmp/phase-secentryld1"
SHA = "1cb5a13059605947d4b8998279d054a68d788824407f2a19f6a8178509139e39"
SEG = {
50:"  // Set Stack Pointer",51:"  mov   sp, x2",52:"",53:"  // Clear Stack",
54:"  mov   x3, xzr",55:"0:stp   x3, x3, [x0], #16",56:"  cmp   x0, x2",
57:"  b.lt  0b",58:"",
59:"  // Set Jump Location. SecEntry takes the previous stage's argument in x0,",
60:"  // which is where the PCS puts the first parameter: it was being passed in x1",
61:"  // and SecEntry then published the address of SecEntry itself as the device",
62:"  // tree, so UniXNURamDiskDxe rejected it and no initrd volume ever appeared.",
63:"  ldr   x1, =ASM_PFX (SecEntry)",64:"  mov   x0, x19",65:"",
66:"  // Clear Frame Pointer",67:"  mov   x29, xzr",68:"",
69:"  // Jump to C Code",70:"  blr   x1",71:"",72:"  // Do Infinite Spin",
73:"  b     ."}
fails = []
def ck(ok, label, detail=""):
    print(("PASS " if ok else "FAIL ") + label + (f" :: {detail}" if detail and not ok else ""))
    if not ok: fails.append(label)
def main():
    seed = "--seed" in sys.argv
    target = SRC
    if seed:
        TMP.mkdir(parents=True, exist_ok=True)
        buf = SRC.read_bytes().replace(b"SecEntry", b"SecEntr9")
        target = TMP / "seed-ModuleEntryPoint.S"
        target.write_bytes(buf)
        print(f"seed copy -> {target} (SecEntry->SecEntr9 flip)")
    raw = target.read_bytes(); lines = raw.decode().splitlines()
    sha = hashlib.sha256(raw).hexdigest()
    ck(len(raw) == 1885, "size 1885", str(len(raw)))
    ck(len(lines) == 73, "lines 73", str(len(lines)))
    ck(sha == SHA, "sha256 spot", sha)
    ck(hashlib.sha256(target.read_bytes()).hexdigest() == sha, "hash stable in-run")
    for n, want in SEG.items():
        got = lines[n-1] if len(lines) >= n else "<missing>"
        ck(got == want, f"segment :{n} verbatim", repr(got))
    ck(lines[62] == "  ldr   x1, =ASM_PFX (SecEntry)", ":63 ldr =-form verbatim")
    ck("=ASM_PFX (SecEntry)" in lines[62] and "[x" not in lines[62], ":63 =-symbol, no [reg] operand")
    ck(lines[69] == "  blr   x1", ":70 blr x1 verbatim")
    ck(lines[37] == "  b     ASM_PFX (MainEntryPoint)", ":38 branch verbatim")
    ck(lines[39] == "  b     ASM_PFX (MainEntryPoint)", ":40 branch verbatim")
    ck(lines[41] == "ASM_PFX (MainEntryPoint):", ":42 definition label verbatim")
    ck(lines[42] == "  // Get Stack Details", ":43 first line after def")
    ck(lines[43] == "  MOV64 (x0, FixedPcdGet64 (PcdCPUCoresStackBase))", ":44 MOV64 line")
    ck(lines[44] == "  MOV32 (x1, FixedPcdGet32 (PcdCPUCorePrimaryStackSize))", ":45 MOV32 line")
    ck(lines[45] == "", ":46 blank after def block")
    # Sec scope grep (live tree; in seed mode segment checks above must fail anyway)
    files = sorted(f for f in SEC.rglob("*") if f.is_file())
    hits = []
    for f in files:
        for i, l in enumerate(f.read_text(errors="ignore").splitlines(), 1):
            if "MainEntryPoint" in l: hits.append((str(f.relative_to(SEC)), i, l))
    ck(len(files) == 7, "Sec scope files 7", str(len(files)))
    ck(len(hits) == 3, "MainEntryPoint hits 3", repr(hits))
    ck(len({h[0] for h in hits}) == 1, "MainEntryPoint hit files 1")
    ck(hits == [("AArch64/ModuleEntryPoint.S", 38, "  b     ASM_PFX (MainEntryPoint)"),
                ("AArch64/ModuleEntryPoint.S", 40, "  b     ASM_PFX (MainEntryPoint)"),
                ("AArch64/ModuleEntryPoint.S", 42, "ASM_PFX (MainEntryPoint):")],
       "MainEntryPoint sites exact", repr(hits))
    # x19 flow
    x19_all = [(i, l) for i, l in enumerate(lines, 1) if "x19" in l]
    x19_span = [(i, l) for i, l in x19_all if 23 <= i <= 73]
    ck(x19_all == [(20, "  mov   x19, x0"), (64, "  mov   x0, x19")], "x19 whole-file tokens", repr(x19_all))
    ck(x19_span == [(64, "  mov   x0, x19")], "x19 in :23-:73 span x1", repr(x19_span))
    ck(lines[19] == "  mov   x19, x0", ":20 save verbatim")
    ck(lines[63] == "  mov   x0, x19", ":64 arg restore verbatim")
    ck(lines[66] == "  mov   x29, xzr", ":67 frame-pointer clear verbatim")
    ck(63 < 64 < 70 and lines[62].startswith("  ldr") and lines[69].startswith("  blr"), "arg order :63<:64<:70")
    movs_59_70 = [(i, l) for i, l in enumerate(lines, 1) if 59 <= i <= 70 and "mov" in l]
    ck(movs_59_70 == [(64, "  mov   x0, x19"), (67, "  mov   x29, xzr")], "mov lines :59-:70 exact", repr(movs_59_70))
    # read-first audits quoted tokens
    for name, toks in [("MODENTRY1-AUDIT.md", ["1cb5a13059605947d4b8998279d054a68d788824407f2a19f6a8178509139e39",
                        "ldr   x1, =ASM_PFX (SecEntry)", "blr   x1", "MODENTRY-ORDER-NAMED"]),
                       ("PLATASM1-AUDIT.md", ["PlatformAssemblyInitialize", ":23", ":63", ":70", "ASM_FUNC (_ModuleEntryPoint)"])]:
        txt = (ROOT / name).read_text(errors="ignore")
        for t in toks: ck(t in txt, f"{name} quotes {t!r}")
    aud = (ROOT / "SECENTRYLD1-AUDIT.md").read_text(errors="ignore")
    ck("SECENTRYLD-SEGMENT-NAMED" in aud, "verdict token in audit")
    for t in ["=ASM_PFX (SecEntry)", "ASM_PFX (MainEntryPoint):", "mov   x0, x19"]:
        ck(t in aud, f"audit quotes {t!r}")
    print(f"RESULT {'PASS' if not fails else 'FAIL'} fails={len(fails)} target={target}")
    return 1 if fails else 0
if __name__ == "__main__":
    sys.exit(main())
