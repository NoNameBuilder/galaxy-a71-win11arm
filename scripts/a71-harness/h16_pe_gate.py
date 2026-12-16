"""H16: BootCheckImage's PE header gate cannot be walked out of its buffer.

The gate reads the first 4096 bytes of \\EFI\\...\\bootmgfw.efi (or bootaa64.efi)
and trusts one number from the file: e_lfanew at offset 0x3C, a 32-bit field. The
gate then reads the PE signature at that offset. If the bound check is done in
32 bits, a corrupt offset near 0xFFFFFFFF wraps:

    0xFFFFFFF0 + 0x60 = 0x50   <= Size   -> the guard passes
    mBootPeek[0xFFFFFFF0]                 -> a read ~4 GiB past the buffer

That read either faults (Synchronous Exception, firmware dies with the storage
published) or lands in unrelated firmware memory. The gate exists to refuse a
bad boot manager, so it must never do that.

This harness compiles the gate's own bound expression, taken verbatim from
WinBoot.h, and fuzzes it with adversarial e_lfanew/Size pairs. A passing guard
must imply that every byte the gate reads afterwards (Pe + 0x5D is the last) is
inside Size. It also pins the reads the gate makes.

--self-test puts each mistake back into a copy of the source and requires a
rejection: the 32-bit addition, a 32-bit cast on a 64-bit variable, and a read
past the PE application header.
"""

import os
import re
import shutil
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib

SOURCE = os.path.join(lib.PKG, "Library/DeviceBootManagerLib/WinBoot.h")
FUNCTION = "BootCheckImage"

# the last byte the gate reads: e_lfanew + 0x5C (Subsystem) + 1
LAST_READ = 0x5D
HEADER_BYTES = 0x60


def read(path):
    with open(path, encoding="utf-8", errors="replace") as f:
        return f.read()


def body(text):
    """BootCheckImage's body, from its opening brace to the closing brace in column 0."""
    at = text.find(FUNCTION + " (")
    if at < 0:
        return None
    open_brace = text.find("{", at)
    if open_brace < 0:
        return None
    end = text.find("\n}\n", open_brace)
    if end < 0:
        return None
    return text[open_brace:end + 3]


def gate_parts(text):
    """(declaration type of Pe, the bound expression as written, the mBootPeek[Pe + N] offsets)."""
    fn = body(text)
    if fn is None:
        raise AssertionError("BootCheckImage not found")
    decl = re.search(r"\b(UINT32|UINT64|UINTN)\s+Pe\s*;", fn)
    if not decl:
        raise AssertionError("no Pe declaration in BootCheckImage")
    read_at = fn.find("mBootPeek[Pe]")
    if read_at < 0:
        raise AssertionError("no mBootPeek[Pe] read in BootCheckImage")
    if_at = fn.rfind("if (", 0, read_at)
    if if_at < 0:
        raise AssertionError("mBootPeek[Pe] is not guarded by an if")
    expr = fn[if_at + len("if ("):].split("||")[0].strip()
    if "Pe" not in expr or "Size" not in expr:
        raise AssertionError("the clause before mBootPeek[Pe] is not a bound check: %r" % expr)
    offsets = {int(v, 16) if v.lower().startswith("0x") else int(v)
               for v in re.findall(r"mBootPeek\s*\[\s*Pe\s*\+\s*(0x[0-9A-Fa-f]+|\d+)\s*\]", fn)}
    return decl.group(1), expr, offsets


C_TEMPLATE = r"""
#include <stdio.h>
typedef unsigned char  UINT8;
typedef unsigned int   UINT32;
typedef unsigned long long UINT64;
typedef unsigned long  UINTN;
static %(type)s Pe;
static UINTN Size;
#define EXPR (%(expr)s)
int main(void)
{
  unsigned long long vals[] = {
    0, 1, 2, 0x3c, 0x3f, 0x40, 0x5f, 0x60, 0x61, 0xE8, 0xF00, 0xF9C, 0xF9D, 0xFA0, 0xFBF, 0xFC0, 0xFF0, 0xFFF, 0x1000,
    0xFFFFF000ull, 0xFFFFF9A0ull, 0xFFFFFF00ull, 0xFFFFFF9Eull, 0xFFFFFF9Full, 0xFFFFFFA0ull, 0xFFFFFFBFull,
    0xFFFFFFC0ull, 0xFFFFFFE0ull, 0xFFFFFFEFull, 0xFFFFFFF0ull, 0xFFFFFFF8ull, 0xFFFFFFFCull, 0xFFFFFFFFull
  };
  unsigned long long sizes[] = { 0, 1, 0x3f, 0x40, 0x5e, 0x5f, 0x60, 0x61, 0xE8, 0xF9F, 0xFA0, 0xFFF, 0x1000 };
  unsigned long long i, j, seed = 0x123456789ABCDEFull, n = 0, bad = 0;
  for (i = 0; i < sizeof (vals) / sizeof (vals[0]); i++) {
    for (j = 0; j < sizeof (sizes) / sizeof (sizes[0]); j++) {
      Pe = (%(type)s)vals[i];
      Size = (UINTN)sizes[j];
      n++;
      if (!EXPR && !((unsigned long long)Pe + %(last)d < (unsigned long long)Size)) {
        if (bad < 5) printf("bad: Pe=0x%%llx Size=0x%%llx\n", vals[i], sizes[j]);
        bad++;
      }
    }
  }
  for (i = 0; i < 200000; i++) {
    seed = seed * 6364136223846793005ull + 1442695040888963407ull;
    Pe = (%(type)s)(seed >> 16);
    seed = seed * 6364136223846793005ull + 1442695040888963407ull;
    Size = (UINTN)(seed >> 54);          /* 0..1023 and the top 10 bits shifted out: mostly small */
    n++;
    if (!EXPR && !((unsigned long long)Pe + %(last)d < (unsigned long long)Size)) {
      if (bad < 5) printf("bad: Pe=0x%%llx Size=0x%%llx\n", (unsigned long long)Pe, (unsigned long long)Size);
      bad++;
    }
  }
  printf("tested %%llu, out-of-buffer %%llu\n", n, bad);
  return bad != 0;
}
"""


def compile_and_fuzz(type_name, expr, workdir):
    cc = shutil.which("cc") or shutil.which("gcc") or shutil.which("clang")
    if cc is None:
        raise AssertionError("no C compiler for the gate test")
    src = os.path.join(workdir, "gate.c")
    exe = os.path.join(workdir, "gate")
    with open(src, "w", encoding="utf-8") as f:
        f.write(C_TEMPLATE % {"type": type_name, "expr": expr, "last": LAST_READ - 1})
    build = subprocess.run([cc, "-O1", "-o", exe, src], capture_output=True, text=True)
    if build.returncode != 0:
        raise AssertionError("the extracted expression does not compile: %s" % build.stderr.strip()[:400])
    run = subprocess.run([exe], capture_output=True, text=True)
    if run.returncode != 0:
        return ["the bound check accepts an e_lfanew past the buffer: %s" % run.stdout.strip().replace("\n", "; ")]
    return []


def check_text(text, workdir, run_fuzz=True):
    fails = []
    try:
        type_name, expr, offsets = gate_parts(text)
    except AssertionError as e:
        return [str(e)]

    # every read of the PE header must stay in the first 0x60 bytes after e_lfanew
    for off in offsets:
        if off + 2 > HEADER_BYTES:
            fails.append("mBootPeek[Pe + 0x%x] reads past the PE application header" % off)
    if 0x3C not in {o for o in offsets} and "mBootPeek[0x3C]" not in body(text):
        fails.append("the gate does not decode e_lfanew from offset 0x3C")

    # the type of the variable is not enough: the addition itself must not wrap (see the compiled fuzz)
    if run_fuzz:
        fails += compile_and_fuzz(type_name, expr, workdir)
    return fails


def run(override=None, run_fuzz=True):
    text = override if override is not None else read(SOURCE)
    with tempfile.TemporaryDirectory() as workdir:
        return check_text(text, workdir, run_fuzz)


def main():
    fails = run()
    if fails:
        for f in fails:
            print("FAIL", f)
        return 1
    print("PASS H16: BootCheckImage's PE bound check cannot wrap past its buffer")

    if "--self-test" in sys.argv:
        real = read(SOURCE)
        bad = 0
        cases = [
            ("32-bit addition", real.replace("if ((UINT64)Pe + 0x60 > Size", "if (Pe + 0x60 > Size", 1)),
            ("32-bit cast on a 64-bit variable",
             real.replace("UINT32              Pe;", "UINT64              Pe;", 1)
                 .replace("if ((UINT64)Pe + 0x60 > Size", "if ((UINT32)Pe + 0x60 > Size", 1)),
            ("read past the header", real.replace("mBootPeek[Pe + 0x5C] | (mBootPeek[Pe + 0x5D] << 8)",
                                                  "mBootPeek[Pe + 0x60] | (mBootPeek[Pe + 0x61] << 8)", 1)),
        ]
        for name, text in cases:
            if text == real:
                print("SELF-TEST FAIL: mutant '%s' did not change the source" % name)
                bad += 1
                continue
            if not run(text):
                print("SELF-TEST FAIL: mutant '%s' passed" % name)
                bad += 1
        print("self-test: %d/%d mutants rejected" % (len(cases) - bad, len(cases)))
        if bad:
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
