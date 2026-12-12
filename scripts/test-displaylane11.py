#!/usr/bin/env python3
"""DISPLAYLANE11 harness (stdlib only, read-only, nice -n 10, fuzz <=45s).

ConSplitter intersect/fallback source detail + ConSplitterDxe PE census + fuzz.
Parser reuse basis (quoted): sha/ck/a8/find_all/embedded/fv_start/walk/
inner_of/pe_of verbatim-pattern from scripts/test-displaylane10.py:111-162
(itself based on scripts/test-displaylane9.py:63-114 <- lane8:65-110 <-
lane7:64-103 / lane6:58-97 / test-fd2bin1.py:81-131: Android boot header
v1 kernel@gzip2048, BootShim 464B + FD, LZMA FORMAT_ALONE FV_IMAGE
9E21FD93-... decompress, FFS walk base 8, UI name section 0x15, PE32 0x10).
Fuzz reuse basis (quoted): CaseTimeout/signal.setitimer per-case <=2s,
census + run_case pattern from scripts/test-displaylane10-fuzz.py:56-149
(scratch write/read-back sha stable, flip-splice through walk()->pe_of(),
trunc PE-slice-only to pe_of/census: spliced-trunc FV walk IndexError at
blob[q+3] is the lane10 dev-finding, scoped out here by design).
Task3 census: u32-aligned stride4 range(0,len(pe)-3,4) from PE start +
u16LE step1 range(0,len(pe)-1); counts+first5 only, no datum claim.
Coincidence baseline arithmetic only: u32 windows/2^32, u16 windows/65536.
--seed expectation-flip: inject tokenH u32 into scratch CS PE copy @4096,
assert tokenH==baseline[] -> must FAIL rc1.
Scratch tmp/phase-displaylane11/ self-cleaned + verified absent every run.
"""
import argparse, hashlib, lzma, random, shutil, signal, struct, sys, time, uuid, zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-displaylane11"
IMG = ROOT / "out/Mu-hakios-fd17.img"
CS_C = Path("/home/signalss/a71/uefi/Mu_Basecore/MdeModulePkg/Universal/Console/ConSplitterDxe/ConSplitter.c")
GC_C = Path("/home/signalss/a71/uefi/Mu_Basecore/MdeModulePkg/Universal/Console/GraphicsConsoleDxe/GraphicsConsole.c")
DEC = Path("/home/signalss/a71/uefi/Mu_Basecore/MdeModulePkg/MdeModulePkg.dec")
DSC_INC = Path("/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc")
A71_DSC = Path("/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/a71.dsc")

IMG_SHA = "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56"
FD_SHA = "1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c"
INNER_SHA = "060d51b06c20b12bed205ba3976d169ab075401fdbfc6031da4d8016b21bcfbc"
CS_PE_SHA = "60dc10b012944aed66b11d68ec199555bd748d27c49ae627163aaac0a1cfac23"
CS_GUID, CS_FFS, CS_PE_LEN = "408EDCEC-CF6D-477C-A5A8-B4844E3DE281", 93758, 93696
MDE_GUID = uuid.UUID("A1AFF049-FDEB-442A-B320-13AB4CB72BBC")
TOKEN_H, TOKEN_V = 0x40000009, 0x4000000A
VALUES = [800, 600, 640, 480, 1080, 4096, 1024, 768]
# v -> (u32aligned count, first5, u16step1 count, first5)
CENSUS_EXPECT = {
    800: (0, [], 12, [2037, 4665, 4669, 4673, 4677]),
    600: (0, [], 0, []),
    640: (0, [], 9, [1637, 6012, 18800, 22044, 22068]),
    480: (0, [], 6, [1237, 7600, 10612, 13224, 18933]),
    1080: (0, [], 0, []),
    4096: (15, [176, 35376, 35736, 35952, 37248], 106, [176, 251, 296, 716, 1356]),
    1024: (51, [520, 32872, 34096, 34168, 34240], 71, [520, 2484, 2597, 12904, 16932]),
    768: (0, [], 4, [1957, 13624, 36601, 38689]),
}
VERDICT = "DISPLAYLANE11-CS60DC10B0-INTERSECT-CURRENT-ELSE800-ELSEIDX0-FORCE800-ONSETMODEERR-GC800ELSEADOPT"
FV_GUID = uuid.UUID("9E21FD93-9C72-4C15-8C4B-E77F1DB2D792")
fails = []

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
def census_all(blob):
    """Single-pass each method: u32-aligned stride4 + u16LE step1 over blob."""
    out = {v: [0, [], 0, []] for v in VALUES}  # u32n, u32first5(<=5 kept), u16n, u16first5
    for o in range(0, len(blob) - 3, 4):
        v = struct.unpack_from("<I", blob, o)[0]
        if v in out:
            out[v][0] += 1
            if len(out[v][1]) < 5: out[v][1].append(o)
    for o in range(0, len(blob) - 1):
        v = struct.unpack_from("<H", blob, o)[0]
        if v in out:
            out[v][2] += 1
            if len(out[v][3]) < 5: out[v][3].append(o)
    return {v: tuple(x) for v, x in out.items()}
def line(path, n): return path.read_text(errors="replace").splitlines()[n - 1]
def ctx(path, anchor):
    lines = path.read_text(errors="replace").splitlines()
    for n in range(anchor - 10, anchor + 11):
        print(f"CTX {path}:{n}: {lines[n - 1]}")

def run_case(idx, inn, pe_off, orig_pe, mut, kind, case_seed, offsets, trunc_to):
    sp = SCRATCH / f"fuzz-{idx:02d}-ConSplitterDxe.bin"
    sp.write_bytes(mut)
    back = sp.read_bytes()
    s1, s2 = sha(mut), sha(back)
    syn, _ = pe_of({"secs": [(0x10, 0, back)]})
    cen_mut = census_all(back)
    if len(mut) == len(orig_pe):
        buf = bytearray(inn); buf[pe_off:pe_off + len(mut)] = mut; blob = bytes(buf)
        rows2 = walk(blob, 8)
        tgt = [r for r in rows2 if r["guid"] == CS_GUID]
        pe2, _ = pe_of(tgt[0]) if tgt else (None, None)
        cen = census_all(pe2) if pe2 is not None else None
        fv_note = "fv_walk=spliced-flip"
    else:
        pe2, cen, fv_note = back, cen_mut, "fv_walk=skipped-trunc-PEslice-only"
    w32 = len(range(0, len(back) - 3, 4)); w16 = max(len(back) - 1, 0)
    bounded = cen is not None and all(0 <= cen[v][0] <= w32 and 0 <= cen[v][2] <= w16 for v in VALUES)
    checks = {
        "scratch_sha_stable": back == mut and s1 == s2,
        "pe_of_synthetic": syn == mut,
        "fv_walk_found_module": cen is not None,
        "pe_of_spliced_eq_mutated": pe2 == mut,
        "census_counts_bounds": bounded,
        "census_spliced_eq_direct": cen == cen_mut,
        "sha_recompute_stable": pe2 is not None and sha(pe2) == sha(pe2) == s1,
    }
    bad = [k for k, v in checks.items() if not v]
    detail = (f"kind={kind} seed={case_seed} offsets={offsets} trunc_to={trunc_to} {fv_note} "
              f"mut_len={len(mut)} sha={s1} checks={checks} census_u16counts={ {v: cen_mut[v][2] for v in VALUES} }")
    return detail, bad

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true"); args = ap.parse_args()
    try:
        for p in (IMG, CS_C, GC_C, DEC, DSC_INC, A71_DSC):
            ck(p.exists(), f"exists {p}")
        if fails: raise SystemExit(2)
        signal.signal(signal.SIGALRM, _alarm)
        # ---- task1: img + CS PE extract ----
        img = IMG.read_bytes()
        ck(len(img) == 1564672 and sha(img) == IMG_SHA, f"FD17 img MATCH size=1564672 sha={sha(img)}")
        plain, fd, dec = embedded(img)
        ck(len(fd) == 3145728 and sha(fd) == FD_SHA and dec.eof, f"FD sha={sha(fd)} size=3145728 gzipEOF={dec.eof}")
        inn = inner_of(fd)
        ck(len(inn) == 9232392 and sha(inn) == INNER_SHA, f"inner FV sha={sha(inn)} size=9232392")
        rows = walk(inn, 8)
        ck(len(rows) == 97, f"inner FFS count={len(rows)} (expect 97)")
        by = {r["name"]: r for r in rows}
        r = by["ConSplitterDxe"]; pe, pe_off = pe_of(r)
        match = (r["guid"] == CS_GUID and r["type"] == 0x07 and r["size"] == CS_FFS
                 and len(pe) == CS_PE_LEN and sha(pe) == CS_PE_SHA)
        print(f"PE-EXTRACT ConSplitterDxe guid={r['guid']} type={hex(r['type'])} FFS={r['size']} row_inner_off={r['off']} PElen={len(pe)} PEsha={sha(pe)} PEinneroff={pe_off} secs={[(hex(s), o, len(d)) for s, o, d in r['secs']]} MATCH={match}")
        ck(match, f"ConSplitterDxe guid/type/FFS/pe_len/pe_sha MATCH len={len(pe)} sha={sha(pe)}")
        # ---- task2: function containment + context +-10 + deciding lines ----
        print(f"FUNC {CS_C}:2672: {line(CS_C, 2672).strip()} | {CS_C}:2673: {line(CS_C, 2673).strip()} contains anchors 2763,2832,2846,2904")
        ck(line(CS_C, 2672).strip() == "EFI_STATUS" and line(CS_C, 2673).strip() == "ConSplitterAddGraphicsOutputMode (", "CS anchors contained in ConSplitterAddGraphicsOutputMode :2673")
        print(f"FUNC {GC_C}:365: {line(GC_C, 365).strip()} | :367: {line(GC_C, 367).strip()} contains anchors 470,483")
        ck(line(GC_C, 365).strip() == "EFI_STATUS" and line(GC_C, 367).strip() == "GraphicsConsoleControllerDriverStart (", "GC anchors contained in GraphicsConsoleControllerDriverStart :367")
        for a in (2763, 2832, 2846, 2904): ctx(CS_C, a)
        for a in (470, 483): ctx(GC_C, a)
        cs_decide = {
            2696: "CurrentIndex = 0;",
            2704: "CurrentGraphicsOutputMode->MaxMode = GraphicsOutput->Mode->MaxMode;",
            2705: "CurrentGraphicsOutputMode->Mode    = GraphicsOutput->Mode->Mode;",
            2763: "if ((Info->HorizontalResolution == Mode->HorizontalResolution) &&",
            2764: "(Info->VerticalResolution == Mode->VerticalResolution))",
            2832: "if ((Mode->HorizontalResolution == GraphicsOutput->Mode->Info->HorizontalResolution) &&",
            2833: "(Mode->VerticalResolution == GraphicsOutput->Mode->Info->VerticalResolution))",
            2835: "CurrentIndex = Index;",
            2840: "if (Index >= CurrentGraphicsOutputMode->MaxMode) {",
            2846: "if ((Mode->HorizontalResolution == 800) && (Mode->VerticalResolution == 600)) {",
            2847: "CurrentIndex = Index;",
            2867: "CurrentGraphicsOutputMode->Mode = (UINT32)CurrentIndex;",
            2889: "Status = GraphicsOutput->SetMode (GraphicsOutput, (UINT32)NumberIndex);",
            2895: "CurrentGraphicsOutputMode->Mode = 0xffff;",
            2899: "Status = Private->GraphicsOutput.SetMode (&Private->GraphicsOutput, (UINT32)CurrentIndex);",
            2900: "if (EFI_ERROR (Status)) {",
            2904: "(Private->GraphicsOutputModeBuffer[0]).HorizontalResolution = 800;",
            2905: "(Private->GraphicsOutputModeBuffer[0]).VerticalResolution   = 600;",
        }
        for n, exp in cs_decide.items():
            got = line(CS_C, n).strip()
            print(f"CS-DECIDE {CS_C}:{n}: {got}")
            ck(got == exp, f"CS {CS_C}:{n} verbatim == {exp!r}")
        got2906 = line(CS_C, 2906).strip()
        print(f"CS-DECIDE {CS_C}:2906: {got2906}")
        ck("Private->GraphicsOutput.SetMode (&Private->GraphicsOutput, 0)" in got2906, "CS :2906 splitter SetMode(0) after forced 800x600")
        gc_decide = {
            466: "if (EFI_ERROR (Status)) {",
            470: "HorizontalResolution = 800;",
            471: "VerticalResolution   = 600;",
            479: "if (EFI_ERROR (Status) && (Mode->MaxMode != 0)) {",
            483: "HorizontalResolution = Mode->Info->HorizontalResolution;",
            484: "VerticalResolution   = Mode->Info->VerticalResolution;",
            485: "ModeNumber           = Mode->Mode;",
        }
        for n, exp in gc_decide.items():
            got = line(GC_C, n).strip()
            print(f"GC-DECIDE {GC_C}:{n}: {got}")
            ck(got == exp, f"GC {GC_C}:{n} verbatim == {exp!r}")
        print("CS-WINNER-TEXT intersect(2nd+ device,else-branch 2740-2825): CurrentIndex-init0(:2696) -> exact-match new-GOP-current wins (:2832-2835) -> else 800x600-in-buffer wins (:2840-2847) -> else stays idx0 first-intersected-mode; first-device branch copies first-GOP MaxMode/Mode/Info (:2704-2705); splitter-current==chosen: Mode=CurrentIndex(:2867)+SetMode(new-device,:2889) if differs, else splitter SetMode(CurrentIndex)(:2899) and ONLY on its error force buffer[0]=800x600+SetMode(0)(:2900-2906)")
        print("GC-WINNER-TEXT PCD-mode CheckModeSupported fails(:466) -> 800x600 retry(:470-471) -> if still error && MaxMode!=0 adopt-current Mode->Info/Mode(:479-485)")
        # ---- task3: DSC chain re-quote ----
        dsc_expect = [
            (DEC, 1986, "gEfiMdeModulePkgTokenSpaceGuid.PcdVideoHorizontalResolution|800|UINT32|0x40000009"),
            (DEC, 1991, "gEfiMdeModulePkgTokenSpaceGuid.PcdVideoVerticalResolution|600|UINT32|0x4000000a"),
            (DSC_INC, 108, "gEfiMdeModulePkgTokenSpaceGuid.PcdVideoHorizontalResolution|0"),
            (DSC_INC, 109, "gEfiMdeModulePkgTokenSpaceGuid.PcdVideoVerticalResolution|0"),
            (A71_DSC, 116, "gEfiMdeModulePkgTokenSpaceGuid.PcdVideoHorizontalResolution|4096"),
            (A71_DSC, 117, "gEfiMdeModulePkgTokenSpaceGuid.PcdVideoVerticalResolution|1080"),
        ]
        for p, n, exp in dsc_expect:
            got = line(p, n).strip()
            print(f"DSC {p}:{n}: {got}")
            ck(got == exp, f"DSC {p}:{n} verbatim == {exp!r}")
        print("DSC-CHAIN DEC defaults 800/600 -> SiliciumPkg.dsc.inc 0/0 -> a71.dsc 4096/1080 (text of lines above only)")
        # ---- task3: CS PE constant census ----
        w32n = len(range(0, len(pe) - 3, 4)); w16n = len(pe) - 1
        print(f"CENSUS-METHOD CS PE len={len(pe)} u32aligned windows={w32n} expected/value={w32n}/4294967296={w32n / 2**32:.6g} u16step1 windows={w16n} expected/value={w16n}/65536={w16n / 65536:.6g} arithmetic-only counts/no-datum-claim")
        cen = census_all(pe)
        for v in VALUES:
            exp = CENSUS_EXPECT[v]
            print(f"CENSUS CS-PE value={v} u32aligned_count={cen[v][0]} u32first5={cen[v][1]} u16step1_count={cen[v][2]} u16first5={cen[v][3]}")
            ck(cen[v] == exp, f"CS PE census {v} u32n={cen[v][0]} u32first5={cen[v][1]} u16n={cen[v][2]} u16first5={cen[v][3]} expect={exp}")
        base_token = find_all(pe, struct.pack("<I", TOKEN_H))
        print(f"BASELINE-CENSUS CS guidMDE={find_all(pe, MDE_GUID.bytes_le)} tokenH={base_token} tokenV={find_all(pe, struct.pack(chr(60)+'I', TOKEN_V))} census==task3-expect:{cen == CENSUS_EXPECT}")
        ck(find_all(pe, MDE_GUID.bytes_le) == [] and base_token == [], "CS baseline GUID/tokenH x0 (fuzz baseline + seed basis)")
        # ---- task4: fuzz Random(0xD11), CS PE, <=20 cases ----
        SCRATCH.mkdir(parents=True, exist_ok=True)
        master = random.Random(0xD11)
        print(f"FUZZ-START Random(0xD11)=Random({0xD11}) cases=20 (cap20) per-case-timeout=2s wall-budget=45s scratch={SCRATCH}")
        violations, ok_cases, t0 = [], 0, time.monotonic()
        for idx in range(20):
            case_seed = master.getrandbits(32); crng = random.Random(case_seed)
            kind = ["flip1", "flipN", "trunc", "flip1"][idx % 4]
            mut = bytearray(pe); offsets, trunc_to = [], None
            if kind == "trunc":
                trunc_to = crng.randrange(1, len(pe)); mut = mut[:trunc_to]; offsets = [trunc_to]
            else:
                nflip = 1 if kind == "flip1" else crng.randrange(2, 9)
                offsets = sorted(crng.sample(range(len(pe)), nflip))
                for o in offsets: mut[o] = (mut[o] + crng.randrange(1, 256)) & 0xFF
            mut = bytes(mut)
            signal.setitimer(signal.ITIMER_REAL, 2.0)
            try:
                detail, bad = run_case(idx, inn, pe_off, pe, mut, kind, case_seed, offsets, trunc_to)
                if bad: violations.append(dict(case=idx, kind=kind, seed=case_seed, offsets=offsets, trunc_to=trunc_to, error=f"invariant:{bad}"))
                else: ok_cases += 1
                print(f"FUZZ-CASE idx={idx} module=ConSplitterDxe {detail} status={'VIOLATION:' + str(bad) if bad else 'ok'}")
            except CaseTimeout:
                violations.append(dict(case=idx, kind=kind, seed=case_seed, offsets=offsets, trunc_to=trunc_to, error="HANG>2s FINDING"))
                print(f"FUZZ-CASE idx={idx} kind={kind} seed={case_seed} offsets={offsets} trunc_to={trunc_to} status=HANG-FINDING")
            except Exception as e:
                violations.append(dict(case=idx, kind=kind, seed=case_seed, offsets=offsets, trunc_to=trunc_to, error=f"EXCEPTION {type(e).__name__}: {e}"))
                print(f"FUZZ-CASE idx={idx} kind={kind} seed={case_seed} offsets={offsets} trunc_to={trunc_to} status=EXCEPTION-FINDING {type(e).__name__}: {e}")
            finally:
                signal.setitimer(signal.ITIMER_REAL, 0)
        elapsed = time.monotonic() - t0
        breakdown = {}
        for v in violations: breakdown[v["error"].split(":")[0]] = breakdown.get(v["error"].split(":")[0], 0) + 1
        print(f"FUZZ-SUMMARY cases=20 ok={ok_cases} violations={len(violations)} breakdown={breakdown} violation_records={violations} elapsed={elapsed:.3f}s budget<=45s master=Random(0xD11)")
        ck(elapsed <= 45.0, f"fuzz wall elapsed={elapsed:.3f}s <=45s")
        ck(violations == [], f"fuzz CS invariants no-exception/no-hang/bounds violations={violations}")
        ck(ok_cases == 20, f"fuzz ok cases={ok_cases}/20")
        ck(sha(IMG.read_bytes()) == IMG_SHA, "production FD17 img untouched by fuzz")
        # ---- seed ----
        if args.seed:
            seeded = bytearray(pe); seeded[4096:4100] = struct.pack("<I", TOKEN_H)
            sp = SCRATCH / "seed-cs-pe.bin"; sp.write_bytes(bytes(seeded))
            shits = find_all(sp.read_bytes(), struct.pack("<I", TOKEN_H))
            print(f"SEED expectation-flip injected tokenH {hex(TOKEN_H)} at CS PE copy offset 4096 in {sp}; seeded tokenH hits={shits} baseline={base_token}")
            ck(shits == base_token, "seeded CS PE copy tokenH==baseline[] expectation-flip (must FAIL)")
            ck(sha(IMG.read_bytes()) == IMG_SHA, "production FD17 img untouched by seed")
        print(f"VERDICT={VERDICT}")
        print(f"IMG_SHA={IMG_SHA} CS_PE={CS_PE_SHA} CS_PE_LEN={len(pe)}")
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
