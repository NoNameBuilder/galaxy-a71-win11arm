#!/usr/bin/env python3
"""DISPLAYLANE12 harness (stdlib only, read-only, nice -n 10, fuzz <=45s).

GOP-producer locate + DisplayDxe/FrameBuffer source check + GC adopt-current.
Parser reuse basis (quoted): sha/ck/a8/find_all/embedded/fv_start/walk/
inner_of/pe_of verbatim-pattern from scripts/test-displaylane11.py:63-114
(itself based on scripts/test-displaylane10.py:111-162 <- lane9:63-114 <-
lane8:65-110 <- lane7:64-103 / lane6:58-97 / test-fd2bin1.py:81-131:
Android boot header v1 kernel@gzip2048, BootShim 464B + FD, LZMA
FORMAT_ALONE FV_IMAGE 9E21FD93-... decompress, FFS walk base 8, UI name
section 0x15, PE32 section 0x10). Fuzz basis quoted: CaseTimeout +
signal.setitimer per-case <=2s pattern from scripts/test-displaylane11.py
(fuzz section, Random(0xD11) in lane11; here Random(0xD12)).
Task1 method: roots [uefi/Mu_Basecore, uefi/Common, uefi/Silicon,
uefi/Platforms], *.c only, exclude .git/Build parts; candidate iff text
has EFI_GRAPHICS_OUTPUT_PROTOCOL + gEfiGraphicsOutputProtocolGuid +
Install and >=1 line matches MaxMode-set regex
(->|.)MaxMode\\s*=|^\\s*\\d+,\\s*//\\s*MaxMode (per-line). <=10 candidates.
Task2 scope for 1080x2400: roots [Platforms/Samsung, Silicon/Silicium,
Silicon/Qualcomm], exts .c/.h/.inc/.xml/.inf/.dsc/.dec excl Build/.git,
same-line regex 1080[^0-9]{0,30}2400|2400[^0-9]{0,30}1080, quote <=10.
--seed expectation-flip: delete pair-assignment lines from scratch SimpleFb
copy, assert pair-line-count==baseline(2) -> must FAIL rc1.
Scratch tmp/phase-displaylane12/ self-cleaned + verified absent every run.
"""
import argparse, hashlib, lzma, random, re, shutil, signal, struct, sys, time, uuid, zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-displaylane12"
IMG = ROOT / "out/Mu-hakios-fd17.img"
UEFI = Path("/home/signalss/a71/uefi")
SEARCH_ROOTS = [UEFI / "Mu_Basecore", UEFI / "Common", UEFI / "Silicon", UEFI / "Platforms"]
DISPLAY_DIR = UEFI / "Binaries/a71/QcomPkg/Drivers/DisplayDxe"
SIMPLEFB_C = UEFI / "Silicon/Silicium/SiliciumPkg/Drivers/SimpleFbDxe/SimpleFb.c"
LCD_C = UEFI / "Mu_Basecore/ArmPlatformPkg/Drivers/LcdGraphicsOutputDxe/LcdGraphicsOutputDxe.c"
GO_C = UEFI / "Mu_Basecore/MdeModulePkg/Universal/Console/GraphicsOutputDxe/GraphicsOutput.c"
GC_C = UEFI / "Mu_Basecore/MdeModulePkg/Universal/Console/GraphicsConsoleDxe/GraphicsConsole.c"
PANEL_ROOTS = [UEFI / "Platforms/Samsung", UEFI / "Silicon/Silicium", UEFI / "Silicon/Qualcomm"]
A71_DSC = UEFI / "Platforms/Samsung/a71Pkg/a71.dsc"
PANEL_XML = UEFI / "Platforms/Samsung/a71Pkg/RawFiles/Panel_ss_a71_S6E3FA9_fhd_cmd.xml"

IMG_SHA = "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56"
FD_SHA = "1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c"
INNER_SHA = "060d51b06c20b12bed205ba3976d169ab075401fdbfc6031da4d8016b21bcfbc"
VERDICT = "DISPLAYLANE12-GOP-BINARY-DISPLAYDXE-SRCX0-SIMPLEFB-PAIR1-GC-ADOPT-SETMODECURRENT"
FV_GUID = uuid.UUID("9E21FD93-9C72-4C15-8C4B-E77F1DB2D792")
fails = []

SETRE = re.compile(r"(->|\.)MaxMode\s*=|^\s*\d+,\s*//\s*MaxMode")
HVRE = re.compile(r"HorizontalResolution|VerticalResolution")
PAIRRE = re.compile(r"Mode->Info->(HorizontalResolution|VerticalResolution)\s*=")
PANELRE = re.compile(r"1080[^0-9]{0,30}2400|2400[^0-9]{0,30}1080")
# candidate path -> (<=3 MaxMode-set lines (lineno, stripped))
CAND_EXPECT = {
    "/home/signalss/a71/uefi/Mu_Basecore/ArmPlatformPkg/Drivers/LcdGraphicsOutputDxe/LcdGraphicsOutputDxe.c":
        [(38, "0,    // MaxMode;"), (89, "Instance->Gop.Mode->MaxMode = LcdPlatformGetMaxMode ();")],
    "/home/signalss/a71/uefi/Mu_Basecore/MdeModulePkg/Universal/Console/ConSplitterDxe/ConSplitter.c":
        [(807, "ConOutPrivate->GraphicsOutput.Mode->MaxMode = 1;"),
         (2277, "Private->TextOutMode.MaxMode = MaxMode;"),
         (2704, "CurrentGraphicsOutputMode->MaxMode = GraphicsOutput->Mode->MaxMode;")],
    "/home/signalss/a71/uefi/Mu_Basecore/MdeModulePkg/Universal/Console/GraphicsConsoleDxe/GraphicsConsole.c":
        [(525, "Private->SimpleTextOutputMode.MaxMode = (INT32)MaxMode;")],
    "/home/signalss/a71/uefi/Mu_Basecore/MdeModulePkg/Universal/Console/GraphicsOutputDxe/GraphicsOutput.c":
        [(187, "1,                                             // MaxMode")],
    "/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Drivers/SimpleFbDxe/SimpleFb.c":
        [(164, "mFrameBuffer.Mode->MaxMode = 1;")],
}
# module inf path -> (BASE_NAME, FILE_GUID) for task4 FD17 check (<=6 candidates incl DisplayDxe)
INF_EXPECT = {
    UEFI / "Mu_Basecore/ArmPlatformPkg/Drivers/LcdGraphicsOutputDxe/LcdGraphicsOutputDxe.inf":
        ("LcdGraphicsOutputDxe", "89464DAE-8DAA-41FE-A4C8-40D2175AF1E9"),
    UEFI / "Mu_Basecore/MdeModulePkg/Universal/Console/ConSplitterDxe/ConSplitterDxe.inf":
        ("ConSplitterDxe", "408EDCEC-CF6D-477C-A5A8-B4844E3DE281"),
    UEFI / "Mu_Basecore/MdeModulePkg/Universal/Console/GraphicsConsoleDxe/GraphicsConsoleDxe.inf":
        ("GraphicsConsoleDxe", "CCCB0C28-4B24-11D5-9A5A-0090273FC14D"),
    UEFI / "Mu_Basecore/MdeModulePkg/Universal/Console/GraphicsOutputDxe/GraphicsOutputDxe.inf":
        ("GraphicsOutputDxe", "20830080-CC28-4169-9836-7F42B8D0C8C9"),
    UEFI / "Silicon/Silicium/SiliciumPkg/Drivers/SimpleFbDxe/SimpleFbDxe.inf":
        ("SimpleFbDxe", "DCFD1E6D-788D-4FFC-8E1B-CA2F75651A92"),
    DISPLAY_DIR / "DisplayDxe.inf":
        ("DisplayDxe", "4138022F-06C7-4F79-9C94-7E33B511A4E7"),
}
FD17_PRESENT = {  # guid -> (name, PE len, PE sha)
    "408EDCEC-CF6D-477C-A5A8-B4844E3DE281": ("ConSplitterDxe", 93696, "60dc10b012944aed66b11d68ec199555bd748d27c49ae627163aaac0a1cfac23"),
    "CCCB0C28-4B24-11D5-9A5A-0090273FC14D": ("GraphicsConsoleDxe", 88064, "7c050fe967e91ec8942804ae5cab74c8f391e0705101a3e4e9c80b98d013b335"),
    "4138022F-06C7-4F79-9C94-7E33B511A4E7": ("DisplayDxe", 323584, "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"),
}
HV_EXPECT = {  # SimpleFb.c every HorizontalResolution|VerticalResolution line
    36: "(*Info)->HorizontalResolution = This->Mode->Info->HorizontalResolution;",
    37: "(*Info)->VerticalResolution   = This->Mode->Info->VerticalResolution;",
    175: "mFrameBuffer.Mode->Info->HorizontalResolution = Width;",
    176: "mFrameBuffer.Mode->Info->VerticalResolution   = Height;",
}
PANEL_EXPECT = [  # sorted by (path, line): RawFiles/... < a71.dsc in ASCII
    (str(PANEL_XML), 2, "<PanelDescription>ss a71 S6E3FA9 AMB667UM06 Command Mode Panel (1080x2400 24bpp)</PanelDescription>"),
    (str(A71_DSC), 106, "# NOT the panel's native 1080x2400: the driver's internal mode entry is"),
    (str(A71_DSC), 111, "# see HRes=4096, VRes=width(1080), PixelFormat=height(2400). For this"),
    (str(A71_DSC), 112, "# panel (embedded XML HorizontalActive 1080 / VerticalActive 2400, no"),
    (str(A71_DSC), 113, "# rotation: 1080*2400 < table[0] 4096*2160) QueryMode(0) = {4096,1080}."),
]
FUZZ_FILES = [SIMPLEFB_C, LCD_C, GO_C]
BASELINE_EXTRACT = {  # file -> (hv_lines, pair_lines, maxset_lines) unmutated
    str(SIMPLEFB_C): (4, 2, 1),
    str(LCD_C): (5, 0, 2),
    str(GO_C): (2, 0, 1),
}

class CaseTimeout(Exception):
    pass

def _alarm(signum, frame): raise CaseTimeout()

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
def line(path, n): return path.read_text(errors="replace").splitlines()[n - 1]
def lines_of(path): return path.read_text(errors="replace").splitlines()
def extract_counts(lines):
    return (sum(bool(HVRE.search(l)) for l in lines),
            sum(bool(PAIRRE.search(l)) for l in lines),
            sum(bool(SETRE.search(l)) for l in lines))
def inf_parse(inf):
    t = inf.read_text(errors="ignore")
    bn = re.search(r"BASE_NAME\s*=\s*(\S+)", t); fg = re.search(r"FILE_GUID\s*=\s*([0-9A-Fa-f-]+)", t)
    return (bn.group(1) if bn else None, fg.group(1).upper() if fg else None)

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true"); args = ap.parse_args()
    try:
        for p in [IMG, SIMPLEFB_C, LCD_C, GO_C, GC_C, A71_DSC, PANEL_XML, DISPLAY_DIR / "DisplayDxe.inf"]:
            ck(p.exists(), f"exists {p}")
        if fails: raise SystemExit(2)
        signal.signal(signal.SIGALRM, _alarm)
        img = IMG.read_bytes()
        ck(len(img) == 1564672 and sha(img) == IMG_SHA, f"FD17 img MATCH size=1564672 sha={sha(img)}")
        # ---- task1: GOP-producer candidate search ----
        print(f"GOP-SEARCH roots={[str(r) for r in SEARCH_ROOTS]} ext=*.c excl=.git/Build method=EFI_GRAPHICS_OUTPUT_PROTOCOL+gEfiGraphicsOutputProtocolGuid+Install+MaxMode-set-regex per-line")
        found = {}
        for root in SEARCH_ROOTS:
            for p in root.rglob("*.c"):
                if ".git" in p.parts or "Build" in p.parts: continue
                t = p.read_text(errors="ignore")
                if "EFI_GRAPHICS_OUTPUT_PROTOCOL" in t and "gEfiGraphicsOutputProtocolGuid" in t and "Install" in t:
                    q = [(i, l.strip()) for i, l in enumerate(t.splitlines(), 1) if SETRE.search(l)][:3]
                    if q: found[str(p)] = q
        found = dict(sorted(found.items()))
        for pth, q in found.items():
            for n, txt in q: print(f"GOP-CANDIDATE {pth}:{n}: {txt}")
        print(f"GOP-CANDIDATE-TOTAL count={len(found)} (cap10) paths={list(found)}")
        ck(found == CAND_EXPECT and len(found) <= 10, f"GOP candidates count={len(found)} expect={len(CAND_EXPECT)} quoted-first3set-lines verbatim")
        # ---- task4 prep: FD17 rows (used here + task4 section below) ----
        plain, fd, dec = embedded(img)
        ck(len(fd) == 3145728 and sha(fd) == FD_SHA and dec.eof, f"FD sha={sha(fd)} size=3145728 gzipEOF={dec.eof}")
        inn = inner_of(fd)
        ck(len(inn) == 9232392 and sha(inn) == INNER_SHA, f"inner FV sha={sha(inn)} size=9232392")
        rows = walk(inn, 8)
        ck(len(rows) == 97, f"inner FFS count={len(rows)} (expect 97)")
        by_guid = {r["guid"]: r for r in rows}; by_name = {r["name"]: r for r in rows}
        # ---- task2: DisplayDxe binary-only + SimpleFb pair census ----
        d_files = sorted(p.name for p in DISPLAY_DIR.iterdir() if p.is_file())
        d_c = sorted(str(p) for p in DISPLAY_DIR.rglob("*.c"))
        print(f"DISPLAYDXE dir={DISPLAY_DIR} files={d_files} *.c={d_c} (x0 source .c, binary-only)")
        ck(d_files == ["DisplayDxe.depex", "DisplayDxe.efi", "DisplayDxe.inf"] and d_c == [], "DisplayDxe source .c x0-not-found (Binaries inf+PE32 only)")
        for n, exp in [(9, "[Binaries.AARCH64]"), (11, "PE32|DisplayDxe.efi|*")]:
            got = line(DISPLAY_DIR / "DisplayDxe.inf", n).strip()
            print(f"DISPLAYDXE-INF {DISPLAY_DIR/'DisplayDxe.inf'}:{n}: {got}")
            ck(got == exp, f"DisplayDxe.inf:{n} verbatim == {exp!r}")
        sf = lines_of(SIMPLEFB_C)
        hv_found = {i: l.strip() for i, l in enumerate(sf, 1) if HVRE.search(l)}
        print(f"SIMPLEFB-HV regex=HorizontalResolution|VerticalResolution file={SIMPLEFB_C} count={len(hv_found)} (cap15)")
        for n, txt in hv_found.items(): print(f"SIMPLEFB-HV {SIMPLEFB_C}:{n}: {txt}")
        ck(hv_found == HV_EXPECT and len(hv_found) <= 15, f"SimpleFb HV lines count={len(hv_found)} expect={len(HV_EXPECT)} verbatim")
        pair_lines = [i for i, l in enumerate(sf, 1) if PAIRRE.search(l)]
        print(f"SIMPLEFB-PAIR Mode->Info->H/V= lines={pair_lines} pairs={len(pair_lines)//2} Width/Height-src :107={sf[106].strip()!r} :108={sf[107].strip()!r}")
        ck(pair_lines == [175, 176] and sf[106].strip() == "*Width      = FixedPcdGet32 (PcdFrameBufferWidth);"
           and sf[107].strip() == "*Height     = FixedPcdGet32 (PcdFrameBufferHeight);",
           "SimpleFb pair assignments exactly :175-176 (1 pair, Width/Height from PCD :107-108)")
        # ---- task2: 1080x2400 same-line refs, a71 scope ----
        panel_hits = []
        for root in PANEL_ROOTS:
            for p in root.rglob("*"):
                if p.is_file() and p.suffix.lower() in {".c", ".h", ".inc", ".xml", ".inf", ".dsc", ".dec"} and "Build" not in p.parts and ".git" not in p.parts:
                    for i, l in enumerate(p.read_text(errors="ignore").splitlines(), 1):
                        if PANELRE.search(l): panel_hits.append((str(p), i, l.strip()))
        panel_hits.sort()
        print(f"PANEL1080x2400 regex={PANELRE.pattern} roots={[str(r) for r in PANEL_ROOTS]} exts=.c/.h/.inc/.xml/.inf/.dsc/.dec total={len(panel_hits)} (quote cap10)")
        for pth, n, txt in panel_hits[:10]: print(f"PANEL-HIT {pth}:{n}: {txt}")
        ck(panel_hits == PANEL_EXPECT and len(panel_hits) <= 10, f"1080x2400 same-line hits total={len(panel_hits)} expect={len(PANEL_EXPECT)} verbatim")
        # ---- task3: GC adopt-current window 483-510 + retry condensed ----
        gc = lines_of(GC_C)
        for n in range(483, 511): print(f"GC-ADOPTWIN {GC_C}:{n}: {gc[n-1]}")
        retry = {466: "if (EFI_ERROR (Status)) {", 470: "HorizontalResolution = 800;", 471: "VerticalResolution   = 600;",
                 479: "if (EFI_ERROR (Status) && (Mode->MaxMode != 0)) {",
                 483: "HorizontalResolution = Mode->Info->HorizontalResolution;",
                 484: "VerticalResolution   = Mode->Info->VerticalResolution;", 485: "ModeNumber           = Mode->Mode;"}
        for n, exp in retry.items():
            got = gc[n - 1].strip()
            print(f"GC-RETRYCOND {GC_C}:{n}: {got}")
            ck(got == exp, f"GC retry/adopt {GC_C}:{n} verbatim == {exp!r}")
        pcdset_win = [n for n in range(483, 511) if "PcdSet" in gc[n - 1]]
        print(f"GC-ADOPTWIN PcdSet lines in 483-510: {pcdset_win} (x0) following SetMode :495={gc[494].strip()!r} cond :490={gc[489].strip()!r}")
        ck(pcdset_win == [] and gc[489].strip() == "if (EFI_ERROR (Status) || (ModeNumber != Private->GraphicsOutput->Mode->Mode)) {"
           and gc[494].strip() == "Status = Private->GraphicsOutput->SetMode (Private->GraphicsOutput, ModeNumber);",
           "adopt-current window: no PcdSet; writes locals :483-485, then :490/:495 SetMode(ModeNumber) (Status still error from failed 800 retry)")
        print(f"GC-ADOPT-EFFECT adopt writes H/V/ModeNumber locals only (:483-485); :490 fires on lingering EFI_ERROR(Status) -> SetMode(:495) to adopted current ModeNumber, then InitializeGraphicsConsoleTextMode(:510-516); PcdSet x0 in window+file=GCall")
        ck("PcdSet" not in GC_C.read_text(errors="ignore"), "GC file PcdSet x0 whole file")
        # ---- task4: FD17 match per candidate (<=6) ----
        checked = 0
        for inf, (bn, fg) in INF_EXPECT.items():
            got_inf = inf_parse(inf); checked += 1
            print(f"FD17-CHECK idx={checked} inf={inf} BASE/GUID parsed={got_inf} expect=({bn},{fg})")
            ck(got_inf == (bn, fg), f"inf parse {inf} == ({bn},{fg})")
            r = by_guid.get(fg)
            if fg in FD17_PRESENT:
                nm, plen, psha = FD17_PRESENT[fg]
                pe, _ = pe_of(r) if r else (None, None)
                ok = r is not None and r["name"] == nm and pe is not None and len(pe) == plen and sha(pe) == psha
                print(f"FD17-MATCH {nm} guid={fg} FFS={r['size'] if r else None} PElen={len(pe) if pe else None} PEsha={sha(pe) if pe else None} MATCH={ok}")
                ck(ok, f"FD17 {nm} present PE len={plen} sha={psha} MATCH")
            else:
                print(f"FD17-MATCH {bn} guid={fg} x0-not-in-FD17 (by_guid={fg in by_guid} by_name={bn in by_name})")
                ck(r is None and bn not in by_name, f"FD17 {bn} x0-not-in-FD17 statement")
        ck(checked <= 6, f"FD17 candidates checked={checked} <=6")
        # ---- task5: fuzz Random(0xD12) source-line mutations <=15 cases ----
        base_extract = {}
        for fp in FUZZ_FILES:
            base_extract[str(fp)] = extract_counts(lines_of(fp))
            print(f"FUZZ-BASELINE {fp} hv/pair/maxset={base_extract[str(fp)]} expect={BASELINE_EXTRACT[str(fp)]}")
            ck(base_extract[str(fp)] == BASELINE_EXTRACT[str(fp)], f"fuzz baseline {fp} hv/pair/maxset verbatim (pair-count basis)")
        SCRATCH.mkdir(parents=True, exist_ok=True)
        master = random.Random(0xD12)
        print(f"FUZZ-START Random(0xD12) cases=12 (cap15) files={FUZZ_FILES}")
        violations, ok_cases, t0 = [], 0, time.monotonic()
        idx = 0
        for fp in FUZZ_FILES:
            orig = lines_of(fp)
            for i in range(4):
                case_seed = master.getrandbits(32); crng = random.Random(case_seed)
                kind = ["replace", "delete", "insert", "truncate"][i]
                mut = list(orig); detail_off = None
                if kind == "replace":
                    detail_off = crng.randrange(len(mut)); mut[detail_off] = "/* fuzz-replaced-line */"
                elif kind == "delete":
                    s = crng.randrange(len(mut)); k = crng.randrange(1, 6); detail_off = (s, k); del mut[s:s + k]
                elif kind == "insert":
                    detail_off = crng.randrange(len(mut) + 1); mut.insert(detail_off, "/* fuzz HorizontalResolution VerticalResolution MaxMode= */")
                else:
                    detail_off = crng.randrange(1, len(mut)); mut = mut[:detail_off]
                data = ("\n".join(mut) + "\n").encode()
                sp = SCRATCH / f"fuzz-{idx:02d}-{fp.name}.txt"; sp.write_bytes(data)
                signal.setitimer(signal.ITIMER_REAL, 2.0)
                try:
                    back = sp.read_bytes().decode(errors="replace").splitlines()
                    cnt = extract_counts(back)
                    bounded = all(0 <= c <= len(back) for c in cnt)
                    sha_ok = sha(sp.read_bytes()) == sha(data)
                    bad = [] if (bounded and sha_ok) else ["bounds_or_sha"]
                    if bad: violations.append(dict(case=idx, file=str(fp), kind=kind, seed=case_seed, offset=detail_off, error=f"invariant:{bad} cnt={cnt}"))
                    else: ok_cases += 1
                    print(f"FUZZ-CASE idx={idx} file={fp.name} kind={kind} seed={case_seed} offset={detail_off} mut_lines={len(back)} hv_pair_maxset={cnt} sha_stable={sha_ok} status={'VIOLATION' if bad else 'ok'}")
                except CaseTimeout:
                    violations.append(dict(case=idx, file=str(fp), kind=kind, seed=case_seed, offset=detail_off, error="HANG>2s FINDING"))
                    print(f"FUZZ-CASE idx={idx} file={fp.name} kind={kind} seed={case_seed} offset={detail_off} status=HANG-FINDING")
                except Exception as e:
                    violations.append(dict(case=idx, file=str(fp), kind=kind, seed=case_seed, offset=detail_off, error=f"EXCEPTION {type(e).__name__}: {e}"))
                    print(f"FUZZ-CASE idx={idx} file={fp.name} kind={kind} seed={case_seed} offset={detail_off} status=EXCEPTION-FINDING {type(e).__name__}: {e}")
                finally:
                    signal.setitimer(signal.ITIMER_REAL, 0)
                idx += 1
        elapsed = time.monotonic() - t0
        print(f"FUZZ-SUMMARY cases={idx} ok={ok_cases} violations={len(violations)} records={violations} elapsed={elapsed:.3f}s budget<=45s master=Random(0xD12)")
        ck(idx <= 15, f"fuzz cases={idx} <=15")
        ck(elapsed <= 45.0, f"fuzz wall elapsed={elapsed:.3f}s <=45s")
        ck(violations == [], f"fuzz source-line invariants no-crash/no-hang/bounded violations={violations}")
        ck(ok_cases == idx, f"fuzz ok cases={ok_cases}/{idx}")
        if args.seed:
            seeded = [l for l in lines_of(SIMPLEFB_C) if not PAIRRE.search(l)]
            sp = SCRATCH / "seed-SimpleFb.c.txt"; sp.write_text("\n".join(seeded) + "\n")
            scnt = extract_counts(sp.read_text(errors="replace").splitlines())
            print(f"SEED expectation-flip deleted pair-lines from scratch SimpleFb copy {sp}; seeded hv/pair/maxset={scnt} baseline={BASELINE_EXTRACT[str(SIMPLEFB_C)]}")
            ck(scnt == BASELINE_EXTRACT[str(SIMPLEFB_C)], "seeded SimpleFb pair-count==baseline expectation-flip (must FAIL)")
        print(f"VERDICT={VERDICT}")
        print(f"IMG_SHA={IMG_SHA} CANDIDATES={len(found)} PANELHITS={len(panel_hits)} FUZZCASES={idx}")
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        shutil.rmtree(SCRATCH, ignore_errors=True)
        absent = not SCRATCH.exists()
        print(f"scratch {SCRATCH} absent={absent}")
        if not absent: fails.append("scratch not absent")
    if fails:
        print(f"RESULT FAIL ({len(fails)} failures): {fails}"); return 1
    print("RESULT PASS"); return 0

if __name__ == "__main__":
    sys.exit(main())
