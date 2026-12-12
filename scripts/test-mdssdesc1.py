#!/usr/bin/env python3
"""MDSSDESC1 harness (stdlib only, read-only trees, nice -n 10, <=30s).

Live re-grep: both scoped MemoryMapLib dirs (uefi a71 + hakios
vendored), per-name exact definition lines at pinned line numbers,
base/size parsed from live lines, per-pair arithmetic (delta,
next-base-inside-prev, excess), OVERLAP4_1/QTIMERUSE1 tokens,
audit tokens. --seed: scratch copy, "MDSS"->"MDSSx" flip, FAIL rc1.
Exit 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import argparse, hashlib, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-mdssdesc1"
UEFI_DIR = Path("/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/Library/MemoryMapLib")
HAKIOS_DIR = Path("/home/signalss/a71/hakios/arch/arm64/boot/dts/a71/uefi/Platforms/Samsung/a71Pkg/Library/MemoryMapLib")
DEF = UEFI_DIR / "MemoryMapLib.c"
C_SHA = "3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99"
INF_SHA = "159424f05f845ecb993029636bd30ac167784697855a654bf95c7a202a3378ae"
AUDIT = ROOT / "MDSSDESC1-AUDIT.md"
OVERLAP = ROOT / "OVERLAP4_1-AUDIT.md"
QTUSE = ROOT / "QTIMERUSE1-AUDIT.md"

# name -> (line_no, base_literal, size_literal, exact_line)
EXPECTED = {
 "GPU_CC": (76, "0x05090000", "0x00010000",
   '  {"GPU_CC", 0x05090000, 0x00010000, AddDev, MMAP_IO, UNCACHEABLE, MmIO, NS_DEVICE},'),
 "GPU_CPR": (77, "0x0509A000", "0x00004000",
   '  {"GPU_CPR", 0x0509A000, 0x00004000, AddDev, MMAP_IO, UNCACHEABLE, MmIO, NS_DEVICE},'),
 "MDSS": (107, "0x0AE00000", "0x00134000",
   '  {"MDSS", 0x0AE00000, 0x00134000, AddDev, MMAP_IO, UNCACHEABLE, MmIO, NS_DEVICE},'),
 "DISP_CC": (97, "0x0AF00000", "0x00020000",
   '  {"DISP_CC", 0x0AF00000, 0x00020000, AddDev, MMAP_IO, UNCACHEABLE, MmIO, NS_DEVICE},'),
 "IMEM Base": (62, "0x14680000", "0x0002B000",
   '  {"IMEM Base", 0x14680000, 0x0002B000, NoHob, MMAP_IO, INITIALIZED, Conv, NS_DEVICE},'),
 "IMEM Cookie Base": (63, "0x146AA000", "0x00001000",
   '  {"IMEM Cookie Base", 0x146AA000, 0x00001000, AddDev, MMAP_IO, INITIALIZED, Conv, NS_DEVICE},'),
 "QTIMER": (104, "0x17C00000", "0x00110000",
   '  {"QTIMER", 0x17C00000, 0x00110000, AddDev, MMAP_IO, UNCACHEABLE, MmIO, NS_DEVICE},'),
 "APSS_WDT_TMR1": (105, "0x17C10000", "0x00001000",
   '  {"APSS_WDT_TMR1", 0x17C10000, 0x00001000, AddDev, MMAP_IO, UNCACHEABLE, MmIO, NS_DEVICE},'),
}
# (prev, next, delta, excess_live, excess_fd18)
PAIRS = [
 ("GPU_CC", "GPU_CPR", 0xA000, 0x6000, 0x6000),
 ("MDSS", "DISP_CC", 0x100000, 0x34000, 0x34000),
 ("IMEM Base", "IMEM Cookie Base", 0x2A000, 0x1000, 0x1000),
 ("QTIMER", "APSS_WDT_TMR1", 0x10000, 0x100000, 0xF0000),
]
fails = []

def check(label, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {label}" + (f"  {detail}" if detail else ""))
    if not ok: fails.append(label)
    return ok

def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def lines_of(p): return Path(p).read_text(errors="ignore").splitlines()

def parse(line, name):
    m = re.search(r'\{"' + re.escape(name) + r'",\s*(0x[0-9A-Fa-f]+),\s*(0x[0-9A-Fa-f]+),', line)
    return (int(m.group(1), 16), int(m.group(2), 16)) if m else (None, None)

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true")
    args = ap.parse_args()
    if not DEF.exists():
        print("BLOCKED  def file absent"); return 2
    target = DEF
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed = SCRATCH / "seed-MemoryMapLib.c"
        seed.write_text(DEF.read_text().replace('"MDSS"', '"MDSSx"'))
        target = seed
        print(f'SEED  scratch copy {seed} "MDSS"->"MDSSx"')
    # hash spot (read-only trees, identical every run)
    for d, tag in [(UEFI_DIR, "uefi"), (HAKIOS_DIR, "hakios-vendored")]:
        for fn in ["MemoryMapLib.c", "MemoryMapLib.inf"]:
            p = d / fn
            print(f"HASH  {tag} {fn} {p.stat().st_size} {sha(p)}")
    check("hash uefi .c sha pin", sha(DEF) == C_SHA, sha(DEF)[:16])
    check("hash uefi .inf sha pin", sha(UEFI_DIR / "MemoryMapLib.inf") == INF_SHA)
    check("hash hakios vendored .c identical", sha(HAKIOS_DIR / "MemoryMapLib.c") == C_SHA)
    check("hash hakios vendored .inf identical", sha(HAKIOS_DIR / "MemoryMapLib.inf") == INF_SHA)
    # scoped walk: 2 files per dir, each name x1 in .c, x0 in .inf
    for d, tag in [(UEFI_DIR, "uefi"), (HAKIOS_DIR, "hakios-vendored")]:
        files = sorted(p for p in d.iterdir() if p.is_file())
        ctext = (d / "MemoryMapLib.c").read_text(errors="ignore")
        itext = (d / "MemoryMapLib.inf").read_text(errors="ignore")
        print(f"SCOPE {tag} dir={d} files={len(files)} {[p.name for p in files]}")
        check(f"scope {tag} files==2", len(files) == 2)
        for name in EXPECTED:
            check(f"scope {tag} {name!r} plain x1 in .c / x0 in .inf",
                  ctext.count(name) == 1 and itext.count(name) == 0,
                  f"c={ctext.count(name)} inf={itext.count(name)}")
    # live definition lines (target = live file, or seed copy in --seed)
    dl = lines_of(target); dtext = "\n".join(dl)
    parsed = {}
    missing = []
    for name, (ln, bl, sl, exact) in EXPECTED.items():
        got = dl[ln - 1] if len(dl) >= ln else ""
        check(f"def {name} :{ln} exact verbatim line", got == exact, got.strip()[:70])
        check(f"def {name} literals base {bl} size {sl}", bl in got and sl in got)
        check(f'def {name} quoted count==1 in target', dtext.count(f'"{name}"') == 1,
              str(dtext.count(f'"{name}"')))
        b, s = parse(got, name); parsed[name] = (b, s)
        check(f"def {name} parsed base/size == literals",
              b == int(bl, 16) and s == int(sl, 16))
        if dtext.count(f'"{name}"') == 0: missing.append(name)
        if b is not None:
            check(f"def {name} base < 0x80000000", b < 0x80000000, hex(b))
    print(f"MISSING x{len(missing)} {missing}")
    check("missing names x0 (8/8 found)", len(missing) == 0)
    # per-pair arithmetic from parsed live literals
    for prev, nxt, delta_exp, excess_exp, excess_fd in PAIRS:
        pb, ps = parsed.get(prev, (None, None)); nb, ns = parsed.get(nxt, (None, None))
        if pb is None or nb is None:
            check(f"arith {prev}/{nxt} parsed", False); continue
        delta = nb - pb; excess = (pb + ps) - nb
        cls = "next-base-inside-prev" if ps > delta else "no-overlap"
        print(f"ARITH {prev}/{nxt} prev={hex(pb)}+{hex(ps)} next={hex(nb)} "
              f"delta={hex(delta)} size>delta={ps>delta} excess_live={hex(excess)} excess_fd18={hex(excess_fd)} class={cls}")
        check(f"arith {prev}/{nxt} delta=={hex(delta_exp)}", delta == delta_exp)
        check(f"arith {prev}/{nxt} size>delta class next-base-inside-prev",
              ps > delta and cls == "next-base-inside-prev")
        check(f"arith {prev}/{nxt} excess_live=={hex(excess_exp)}", excess == excess_exp)
    def _ok(fn):
        try: return bool(fn())
        except Exception: return False
    check("arith MDSS size 0x134000 > delta 0x100000 by 0x34000",
          _ok(lambda: parsed["MDSS"][1] - (parsed["DISP_CC"][0] - parsed["MDSS"][0]) == 0x34000))
    check("arith IMEM delta 0x2a000, size-delta==0x1000",
          _ok(lambda: parsed["IMEM Cookie Base"][0] - parsed["IMEM Base"][0] == 0x2A000 and
          parsed["IMEM Base"][1] - 0x2A000 == 0x1000))
    check("arith QTIMER live excess 0x100000 != FD18 0xf0000 (pre-D4 gap)",
          _ok(lambda: (parsed["QTIMER"][0] + parsed["QTIMER"][1]) - parsed["APSS_WDT_TMR1"][0] == 0x100000))
    # source audits (READ FIRST tokens)
    ov = OVERLAP.read_text(errors="ignore"); qt = QTUSE.read_text(errors="ignore")
    check("OVERLAP4 pair1 GPU_CC/GPU_CPR 0x6000", "`GPU_CC` `0x05090000`" in ov and "`0x6000`" in ov)
    check("OVERLAP4 pair2 MDSS/DISP_CC 0x34000", "`MDSS` `0x0ae00000`" in ov and "`0x34000`" in ov)
    check("OVERLAP4 pair3 IMEM Base/Cookie 0x1000", "`IMEM Base` `0x14680000`" in ov and "`IMEM Cookie Base`" in ov)
    check("OVERLAP4 pair4 QTIMER FD18 0xf0000", "`QTIMER` `0x17c00000`" in ov and "`0xf0000`" in ov)
    check("OVERLAP4 FD18DESC1 parser quote SEC DEBUG stride 0x48",
          "SEC DEBUG/LOG" in ov and "0x48=72" in ov)
    check("QTIMERUSE1 MemoryMapLib.c:104 method", "MemoryMapLib.c:104" in qt)
    # audit tokens (actuals must match live lines above)
    au = AUDIT.read_text(errors="ignore")
    check("audit verdict MDSSDESC-DEFINITIONS-NAMED", "MDSSDESC-DEFINITIONS-NAMED" in au)
    check("audit 8/8 missing x0 token", "8/8" in au)
    for name, (ln, bl, sl, exact) in EXPECTED.items():
        check(f"audit verbatim line {name} :{ln}", exact.strip() in au)
    check("audit class token next-base-inside-prev", "next-base-inside-prev" in au)
    check("audit MDSS delta token 0x100000 computed", "0x0AF00000-0x0AE00000 = 0x100000" in au)
    check("audit IMEM delta token 0x2A000 computed", "0x146AA000-0x14680000 = 0x2A000" in au)
    check("audit quoted-lines cap token", "8 (≤16 cap)" in au or "8 (<=16 cap)" in au)
    print(f"RESULT {'PASS' if not fails else 'FAIL'} fails={len(fails)} seed={args.seed}")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())
