#!/usr/bin/env python3
"""DISPLAYLANE10 harness (stdlib only, read-only, nice -n 10, <=90s).

GraphicsConsoleDxe/ConSplitter mode-selection source path + GC PE u16 census.
Parser reuse basis (quoted): find_all/sha/ck/embedded/fv_start/walk/inner_of/
pe_of verbatim-pattern from scripts/test-displaylane9.py:63-114 (itself based
on scripts/test-displaylane8.py:65-110, itself based on
scripts/test-displaylane7.py:64-103 / test-displaylane6.py:58-97 /
test-fd2bin1.py:81-131: Android boot header v1 kernel@gzip2048, BootShim
464B + FD, LZMA FORMAT_ALONE FV_IMAGE 9E21FD93-... decompress, FFS walk
base 8, UI name from section 0x15, PE32 section 0x10).
Source tree used: /home/signalss/a71/uefi/Mu_Basecore/MdeModulePkg/Universal/
Console/{GraphicsConsoleDxe,ConSplitterDxe} (read-only). Hakios clone
/home/signalss/a71/hakios contains no GraphicsConsole.c/ConSplitter.c
(rglob asserted x0 below), so no hakios-copy file is used.
Task3 census: regex 800|600|640|480|4096|1080|1024|768 (substring, no word
boundaries) over *.c/*.h in the two located dirs only; <=30 lines quoted.
Task4 census: GC PE whole file, u16LE every offset step1,
range(0,len(pe)-1) unpack '<H'; counts+first5 offsets only, no datum claim.
Coincidence baseline arithmetic only: windows(len-1)/65536 per value.
--seed injects u16LE 1080 (3804) into scratch GC PE copy at offset 4096 ->
1080 count==0 assert must FAIL rc1. Scratch tmp/phase-displaylane10/
self-cleaned + verified absent every run.
"""
import argparse, hashlib, lzma, re, shutil, struct, sys, uuid, zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-displaylane10"
IMG = ROOT / "out/Mu-hakios-fd17.img"
GC_DIR = Path("/home/signalss/a71/uefi/Mu_Basecore/MdeModulePkg/Universal/Console/GraphicsConsoleDxe")
CS_DIR = Path("/home/signalss/a71/uefi/Mu_Basecore/MdeModulePkg/Universal/Console/ConSplitterDxe")
GC_C = GC_DIR / "GraphicsConsole.c"
CS_C = CS_DIR / "ConSplitter.c"
CSG_C = CS_DIR / "ConSplitterGraphics.c"
HAKIOS = Path("/home/signalss/a71/hakios")

IMG_SHA = "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56"
FD_SHA = "1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c"
INNER_SHA = "060d51b06c20b12bed205ba3976d169ab075401fdbfc6031da4d8016b21bcfbc"
GC_PE_SHA = "7c050fe967e91ec8942804ae5cab74c8f391e0705101a3e4e9c80b98d013b335"
GC_GUID, GC_FFS, GC_PE_LEN = "CCCB0C28-4B24-11D5-9A5A-0090273FC14D", 88134, 88064
VERDICT = "DISPLAYLANE10-GC-PCDREAD-EXACT800X600FALLBACK-ADOPT-CS-INTERSECT800X600-U16-1080ZERO"
FV_GUID = uuid.UUID("9E21FD93-9C72-4C15-8C4B-E77F1DB2D792")
fails = []

# task4: value -> (count, first5 offsets), step1 whole-PE u16LE
U16_EXPECT = {
    800: (13, [2037, 4665, 4669, 4673, 4677]),
    600: (1, [11156]),
    640: (4, [1637, 6808, 30010, 33682]),
    480: (2, [1237, 10056]),
    1080: (0, []),
    4096: (120, [176, 251, 296, 471, 716]),
}
CONST_RE = r"800|600|640|480|4096|1080|1024|768"
# task3 expected: (basename, line, stripped text) across *.c/*.h in both dirs
CONST_EXPECT = [
    ("GraphicsConsole.c", 43, "{ 100, 31 },  //  800 x 600"),
    ("GraphicsConsole.c", 44, "{ 128, 40 },  // 1024 x 768"),
    ("GraphicsConsole.c", 45, "{ 160, 42 },  // 1280 x 800"),
    ("GraphicsConsole.c", 46, "{ 240, 56 },  // 1920 x 1080"),
    ("GraphicsConsole.c", 468, "// if not supporting current mode, try 800x600 which is required by UEFI/EFI spec"),
    ("GraphicsConsole.c", 470, "HorizontalResolution = 800;"),
    ("GraphicsConsole.c", 471, "VerticalResolution   = 600;"),
    ("ConSplitter.c", 784, "// Setup the DevNullGraphicsOutput to 800 x 600 x 32 bits per pixel"),
    ("ConSplitter.c", 793, "Info->HorizontalResolution = 800;"),
    ("ConSplitter.c", 794, "Info->VerticalResolution   = 600;"),
    ("ConSplitter.c", 796, "Info->PixelsPerScanLine    = 800;"),
    ("ConSplitter.c", 2842, "// if user defined mode is not found, set to default mode 800x600"),
    ("ConSplitter.c", 2846, "if ((Mode->HorizontalResolution == 800) && (Mode->VerticalResolution == 600)) {"),
    ("ConSplitter.c", 2902, "// If user defined mode is not valid for display device, set to the default mode 800x600."),
    ("ConSplitter.c", 2904, "(Private->GraphicsOutputModeBuffer[0]).HorizontalResolution = 800;"),
    ("ConSplitter.c", 2905, "(Private->GraphicsOutputModeBuffer[0]).VerticalResolution   = 600;"),
]
# task2 selection quotes: abspath label -> {lineno: stripped verbatim}
GC_SEL = {
    417: "HorizontalResolution = PcdGet32 (PcdVideoHorizontalResolution);",
    418: "VerticalResolution   = PcdGet32 (PcdVideoVerticalResolution);",
    426: "if ((HorizontalResolution == 0x0) || (VerticalResolution == 0x0)) {",
    468: "// if not supporting current mode, try 800x600 which is required by UEFI/EFI spec",
    470: "HorizontalResolution = 800;",
    471: "VerticalResolution   = 600;",
    479: "if (EFI_ERROR (Status) && (Mode->MaxMode != 0)) {",
    483: "HorizontalResolution = Mode->Info->HorizontalResolution;",
    484: "VerticalResolution   = Mode->Info->VerticalResolution;",
    485: "ModeNumber           = Mode->Mode;",
    721: "if ((Info->HorizontalResolution == HorizontalResolution) &&",
    722: "(Info->VerticalResolution == VerticalResolution))",
    724: "if ((GraphicsOutput->Mode->Info->HorizontalResolution == HorizontalResolution) &&",
    725: "(GraphicsOutput->Mode->Info->VerticalResolution == VerticalResolution))",
}
CS_SEL = {
    793: "Info->HorizontalResolution = 800;",
    794: "Info->VerticalResolution   = 600;",
    796: "Info->PixelsPerScanLine    = 800;",
    2763: "if ((Info->HorizontalResolution == Mode->HorizontalResolution) &&",
    2764: "(Info->VerticalResolution == Mode->VerticalResolution))",
    2832: "if ((Mode->HorizontalResolution == GraphicsOutput->Mode->Info->HorizontalResolution) &&",
    2833: "(Mode->VerticalResolution == GraphicsOutput->Mode->Info->VerticalResolution))",
    2842: "// if user defined mode is not found, set to default mode 800x600",
    2846: "if ((Mode->HorizontalResolution == 800) && (Mode->VerticalResolution == 600)) {",
    2902: "// If user defined mode is not valid for display device, set to the default mode 800x600.",
    2904: "(Private->GraphicsOutputModeBuffer[0]).HorizontalResolution = 800;",
    2905: "(Private->GraphicsOutputModeBuffer[0]).VerticalResolution   = 600;",
}
CSG_SEL = {
    147: "if ((Info->HorizontalResolution == Mode->HorizontalResolution) && (Info->VerticalResolution == Mode->VerticalResolution)) {",
}

def sha(b): return hashlib.sha256(b).hexdigest()
def ck(cond, msg):
    print(("ok   " if cond else "FAIL ") + msg)
    if not cond: fails.append(msg)
    return cond
def a8(x): return (x + 7) & ~7
def find_all(b, pat):
    out, i = [], 0
    while True:
        j = b.find(pat, i)
        if j < 0: return out
        out.append(j); i = j + 1
def embedded(img):
    ks = struct.unpack_from("<I", img, 8)[0]
    d = zlib.decompressobj(31)
    plain = d.decompress(img[2048:2048 + ks])
    return plain, plain[464:], d
def fv_start(blob, base):
    fvlen, = struct.unpack_from("<Q", blob, base + 0x20)
    hlen, = struct.unpack_from("<H", blob, base + 0x30)
    ext, = struct.unpack_from("<H", blob, base + 0x34)
    if ext: return fvlen, a8(base + ext + struct.unpack_from("<I", blob, base + ext + 16)[0])
    return fvlen, a8(base + hlen)
def walk(blob, base):
    fvlen, start = fv_start(blob, base)
    rows, p, end = [], start, base + fvlen
    while p + 24 <= end:
        g = blob[p:p + 16]
        if g in (b"\xff" * 16, b"\x00" * 16): break
        size = int.from_bytes(blob[p + 0x14:p + 0x17], "little")
        if size < 24 or p + size > end: break
        name, secs, q = "", [], p + 24
        while q + 4 <= p + size:
            ss = int.from_bytes(blob[q:q + 3], "little"); st = blob[q + 3]
            if ss < 4 or q + ss > p + size: break
            pl = blob[q + 4:q + ss]; secs.append((st, q + 4, pl))
            if st == 0x15: name = pl.decode("utf-16-le", "replace").rstrip("\x00")
            q = (q + ss + 3) & ~3
        rows.append(dict(off=p, guid=str(uuid.UUID(bytes_le=g)).upper(),
                         type=blob[p + 0x12], size=size, name=name, secs=secs,
                         raw=blob[p:p + size]))
        p = a8(p + size)
    return rows
def inner_of(fd):
    i = fd.find(FV_GUID.bytes_le); sec = i + 24
    size = int.from_bytes(fd[sec:sec + 3], "little")
    doff, = struct.unpack_from("<H", fd, sec + 20)
    return lzma.LZMADecompressor(format=lzma.FORMAT_ALONE).decompress(fd[sec + doff:sec + size])
def pe_of(row):
    for s, o, d in row["secs"]:
        if s == 0x10: return d, o
    return None, None
def u16_hits(pe, value):
    # whole-file u16LE, every offset step1: range(0,len(pe)-1), full 2B inside PE
    return [o for o in range(0, len(pe) - 1) if struct.unpack_from("<H", pe, o)[0] == value]
def line(path, n): return path.read_text(errors="replace").splitlines()[n - 1]

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true"); args = ap.parse_args()
    try:
        for p in (IMG, GC_C, CS_C, CSG_C):
            ck(p.exists(), f"exists {p}")
        if fails: raise SystemExit(2)
        # ---- task1: FD17 img + GC PE extract ----
        img = IMG.read_bytes()
        ck(len(img) == 1564672 and sha(img) == IMG_SHA, f"FD17 img MATCH size=1564672 sha={sha(img)}")
        plain, fd, dec = embedded(img)
        ck(len(fd) == 3145728 and sha(fd) == FD_SHA and dec.eof, f"FD sha={sha(fd)} size=3145728 gzipEOF={dec.eof}")
        inn = inner_of(fd)
        ck(len(inn) == 9232392 and sha(inn) == INNER_SHA, f"inner FV sha={sha(inn)} size=9232392")
        rows = walk(inn, 8)
        ck(len(rows) == 97, f"inner FFS count={len(rows)} (expect 97)")
        by = {r["name"]: r for r in rows}
        r = by["GraphicsConsoleDxe"]; pe, _ = pe_of(r)
        match = (r["guid"] == GC_GUID and r["type"] == 0x07 and r["size"] == GC_FFS
                 and len(pe) == GC_PE_LEN and sha(pe) == GC_PE_SHA)
        print(f"PE-EXTRACT GraphicsConsoleDxe guid={r['guid']} type={hex(r['type'])} FFS={r['size']} PElen={len(pe)} PEsha={sha(pe)} MATCH={match}")
        ck(match, f"GraphicsConsoleDxe guid/type/FFS/pe_len/pe_sha MATCH len={len(pe)} sha={sha(pe)}")
        # ---- task1: source trees ----
        ck(HAKIOS.exists(), f"hakios clone exists {HAKIOS}")
        hk = sorted(str(p) for p in HAKIOS.rglob("GraphicsConsole.c")) + sorted(str(p) for p in HAKIOS.rglob("ConSplitter.c"))
        print(f"HAKIOS-COPY GraphicsConsole.c/ConSplitter.c under {HAKIOS}: {hk} (x0 -> uefi Mu_Basecore tree used for every source file)")
        ck(hk == [], f"hakios clone distinct GraphicsConsole.c/ConSplitter.c x0 found={hk} (uefi tree used)")
        for p in (GC_C, CS_C, CSG_C):
            print(f"SRC-TREE used={p} size={p.stat().st_size}")
        # ---- task2: selection path quotes verbatim file:line ----
        for path, sel, tag in [(GC_C, GC_SEL, "GC"), (CS_C, CS_SEL, "CS"), (CSG_C, CSG_SEL, "CSG")]:
            lines = path.read_text(errors="replace").splitlines()
            for n, exp in sel.items():
                got = lines[n - 1].strip()
                print(f"{tag}-SEL {path}:{n}: {got}")
                ck(got == exp, f"{tag} {path}:{n} verbatim == {exp!r}")
        cs_text = "\n".join(p.read_text(errors="replace") for p in sorted(CS_DIR.glob("*.c")) + sorted(CS_DIR.glob("*.h")))
        gc_text = "\n".join(p.read_text(errors="replace") for p in sorted(GC_DIR.glob("*.c")) + sorted(GC_DIR.glob("*.h")))
        print(f"OWNERSHIP GC has PcdVideoHorizontalResolution={'PcdVideoHorizontalResolution' in gc_text} PcdVideoVerticalResolution={'PcdVideoVerticalResolution' in gc_text}; CS has either={'PcdVideoHorizontalResolution' in cs_text or 'PcdVideoVerticalResolution' in cs_text} (CS owns intersection/common-mode+fallback quotes above, GC owns PCD read+CheckModeSupported)")
        ck("PcdGet32 (PcdVideoHorizontalResolution)" in gc_text and "PcdGet32 (PcdVideoVerticalResolution)" in gc_text, "GC owns PcdGet32(PcdVideoH/V) reads")
        ck("PcdVideoHorizontalResolution" not in cs_text and "PcdVideoVerticalResolution" not in cs_text, "CS x0 PcdVideo reads (no PCD-driven selection in ConSplitter)")
        # ---- task3: source constant census, located dirs only, *.c/*.h ----
        pat = re.compile(CONST_RE)
        found = []
        for d in (GC_DIR, CS_DIR):
            for p in sorted(d.glob("*.c")) + sorted(d.glob("*.h")):
                for i, l in enumerate(p.read_text(errors="replace").splitlines(), 1):
                    if pat.search(l):
                        found.append((p.name, i, l.strip()))
                        print(f"CONST {p}:{i}: {l.strip()}")
        print(f"CONST-CENSUS regex={CONST_RE} (substring) files=*.c/*.h in {GC_DIR} + {CS_DIR} total={len(found)} (cap 30)")
        ck(found == CONST_EXPECT and len(found) <= 30, f"source constant census total={len(found)} expect={len(CONST_EXPECT)} lines {found}")
        # ---- task4: GC PE whole-file u16LE every-offset step1 ----
        wins = len(pe) - 1
        print(f"U16-METHOD GC PE whole file step1 range(0,len(pe)-1) len={len(pe)} windows={wins} baseline expected-per-value windows/65536={wins}/65536={wins / 65536:.6g} filesize/65536={len(pe) / 65536:.6g} arithmetic-only counts/no-datum-claim-either-way")
        for v, (expn, exp5) in U16_EXPECT.items():
            hits = u16_hits(pe, v)
            print(f"U16-CENSUS value={v} LEhex={struct.pack('<H', v).hex()} count={len(hits)} first5={hits[:5]}")
            ck(len(hits) == expn and hits[:5] == exp5, f"GC PE u16 {v} count={len(hits)} first5={hits[:5]} expect count={expn} first5={exp5}")
        zeros = [v for v in U16_EXPECT if not u16_hits(pe, v)]
        print(f"U16-ZERO values with count==0: {zeros} (explicit: {['%d count=0' % v for v in zeros]})")
        ck(zeros == [1080], f"u16 zero-count values={zeros} expect=[1080] explicit")
        # ---- seed ----
        if args.seed:
            SCRATCH.mkdir(parents=True, exist_ok=True)
            seeded = bytearray(pe); seeded[4096:4098] = struct.pack("<H", 1080)
            sp = SCRATCH / "seed-gc-pe.bin"; sp.write_bytes(bytes(seeded))
            shits = u16_hits(sp.read_bytes(), 1080)
            print(f"SEED injected u16LE 1080 pattern={struct.pack('<H', 1080).hex()} at GraphicsConsoleDxe PE copy offset 4096 in {sp}; seeded 1080 hits={shits} count={len(shits)}")
            ck(shits == u16_hits(pe, 1080), "seeded GC PE copy 1080-unchanged (must FAIL: count==0 assert)")
            ck(sha(IMG.read_bytes()) == IMG_SHA, "production FD17 img untouched by seed")
        print(f"VERDICT={VERDICT}")
        print(f"IMG_SHA={IMG_SHA} GC_PE={GC_PE_SHA} GC_SRC={GC_C} CS_SRC={CS_C}")
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
        absent = not SCRATCH.exists()
        print(f"scratch {SCRATCH} absent={absent}")
        if not absent: fails.append("scratch not absent")
    if fails:
        print(f"RESULT FAIL ({len(fails)} failures): {fails}"); return 1
    print("RESULT PASS"); return 0

if __name__ == "__main__":
    sys.exit(main())
