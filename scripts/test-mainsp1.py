#!/usr/bin/env python3
"""MAINSP1 harness: stdlib only, live re-read asserts. --seed flips tmp copy."""
import hashlib, pathlib, re, sys
ROOT = pathlib.Path("/home/signalss/galaxy-a71-win11arm")
SRC = pathlib.Path("/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Sec/AArch64/ModuleEntryPoint.S")
TMP = ROOT / "tmp/phase-mainsp1"
SHA = "1cb5a13059605947d4b8998279d054a68d788824407f2a19f6a8178509139e39"
SEG = {
 51:"  mov   sp, x2",52:"",53:"  // Clear Stack",54:"  mov   x3, xzr",
 55:"0:stp   x3, x3, [x0], #16",56:"  cmp   x0, x2",57:"  b.lt  0b",58:"",
 59:"  // Set Jump Location. SecEntry takes the previous stage's argument in x0,",
 60:"  // which is where the PCS puts the first parameter: it was being passed in x1",
 61:"  // and SecEntry then published the address of SecEntry itself as the device",
 62:"  // tree, so UniXNURamDiskDxe rejected it and no initrd volume ever appeared."}
LDR63 = "  ldr   x1, =ASM_PFX (SecEntry)"
CENSUS = {"mov": (2, [51, 54]), "sp": (1, [51]), "mrs": (0, []),
          "msr": (0, []), "bl": (0, []), "b": (1, [57]), "add": (0, [])}
fails = []
def ck(ok, label, detail=""):
    print(("PASS " if ok else "FAIL ") + label + (f" :: {detail}" if detail and not ok else ""))
    if not ok: fails.append(label)
def main():
    seed = "--seed" in sys.argv
    target = SRC
    if seed:
        TMP.mkdir(parents=True, exist_ok=True)
        buf = SRC.read_bytes().replace(b"mov   sp, x2", b"mov   sp, x9")
        target = TMP / "seed-ModuleEntryPoint.S"
        target.write_bytes(buf)
        print(f"seed copy -> {target} (mov sp,x2 -> mov sp,x9 flip)")
    raw = target.read_bytes(); lines = raw.decode().splitlines()
    sha = hashlib.sha256(raw).hexdigest()
    ck(len(raw) == 1885, "size 1885", str(len(raw)))
    ck(len(lines) == 73, "lines 73", str(len(lines)))
    ck(sha == SHA, "sha256 spot", sha)
    ck(hashlib.sha256(target.read_bytes()).hexdigest() == sha, "hash stable in-run")
    for n, want in SEG.items():
        got = lines[n-1] if len(lines) >= n else "<missing>"
        ck(got == want, f"segment :{n} verbatim", repr(got))
    # predecessor fallthrough token (MAINENTRY1 :50 comment -> :51)
    ck(lines[49] == "  // Set Stack Pointer", ":50 predecessor comment verbatim")
    # token census: word-boundary \b<tok>\b, case-sensitive, segment :51-:62 only
    seg = lines[50:62]
    for tok, (want_cnt, want_lines) in CENSUS.items():
        hits = [i for i, l in enumerate(seg, 51) if re.search(r"\b" + tok + r"\b", l)]
        cnt = sum(len(re.findall(r"\b" + tok + r"\b", l)) for l in seg)
        ck(cnt == want_cnt and hits == want_lines, f"token {tok!r} x{want_cnt} lines={want_lines}",
           f"cnt={cnt} hits={hits!r}")
    setup = [(i, l) for i, l in enumerate(seg, 51)
             if l.strip() and not l.strip().startswith("//") and not l.rstrip().endswith(":")]
    ck(setup == [(51, "  mov   sp, x2"), (54, "  mov   x3, xzr"),
                 (55, "0:stp   x3, x3, [x0], #16"), (56, "  cmp   x0, x2"),
                 (57, "  b.lt  0b")], "setup-class lines exact (5)", repr(setup))
    # boundary :62 -> :63
    ck(lines[61] == SEG[62], ":62 last segment line verbatim")
    ck(lines[61].strip().startswith("//") and not lines[61].rstrip().endswith(":"),
       ":62 comment-class (not label/instruction)")
    ck(lines[62] == LDR63, ":63 ldr SecEntry verbatim")
    ck(63 == 62 + 1 and 63 - 51 == 12 and 62 - 51 + 1 == 12,
       "boundary arithmetic 62+1=63, 63-51=12, len=12")
    # read-first audits quoted tokens
    for name, toks in [("MAINENTRY1-AUDIT.md", ["MAINENTRY-BODY-NAMED",
                         "ASM_PFX (MainEntryPoint):", "  mov   sp, x2",
                         "1cb5a13059605947d4b8998279d054a68d788824407f2a19f6a8178509139e39"]),
                       ("SECENTRYLD1-AUDIT.md", ["SECENTRYLD-SEGMENT-NAMED",
                         "  ldr   x1, =ASM_PFX (SecEntry)", SEG[62], "  mov   sp, x2"])]:
        txt = (ROOT / name).read_text(errors="ignore")
        for t in toks: ck(t in txt, f"{name} quotes {t!r}")
    aud = (ROOT / "MAINSP1-AUDIT.md").read_text(errors="ignore")
    ck("MAINSP-SEGMENT-NAMED" in aud, "verdict token in audit")
    for t in [SEG[n] for n in SEG if SEG[n]] + [LDR63, SHA]:
        ck(t in aud, f"audit quotes {t!r}")
    print(f"RESULT {'PASS' if not fails else 'FAIL'} fails={len(fails)} target={target}")
    return 1 if fails else 0
if __name__ == "__main__":
    sys.exit(main())
