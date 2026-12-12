#!/usr/bin/env python3
"""DISPLAYLANE25 harness (stdlib only, read-only, nice -n 10, fuzz <=45s).

AMB->AMS667 gap first run closing-tag detail + DSITiming runs in gap.
Parser reuse basis (quoted): sha/ck/a8/find_all/embedded/fv_start/walk/
inner_of/pe_of verbatim-pattern from scripts/test-displaylane24.py:75-127
(itself based on scripts/test-displaylane23.py:108-159 <- lane22:87-138 <-
lane21:76-127 <- lane20:73-124 <- lane19:91-142 <- lane18:99-150 <-
lane17:71-122 <- lane16:79-130 <- lane15:80-131 <- lane14:73-124 <-
lane13:76-127 <- lane12:114-165 <- lane11:63-114 <- lane10:111-162 <-
lane9:63-114 <- lane8:65-110 <- lane7:64-103 / lane6:58-97 /
test-fd2bin1.py:81-131: Android boot header v1 kernel@gzip2048, BootShim
464B + FD, LZMA FORMAT_ALONE FV_IMAGE 9E21FD93-... decompress, FFS walk
base 8, UI name section 0x15, PE32 section 0x10). Gap/run basis (quoted):
extract_hits/panels_of/a_runs/xml_runs_of/gap_census_of/gap_runs_of from
scripts/test-displaylane24.py:128-170 (maximal A-runs>=4; gap slice
A-runs>=8). Fuzz reuse basis (quoted): CaseTimeout + signal.setitimer
per-case <=2s pattern from scripts/test-displaylane24.py:70-73,231-275
(Random(0xD24) lane24; here Random(0xD25)).
Task2 method: whole-PE maximal A-runs>=4 containing the literal
</DSIControllerMapping> with runstart inside gap [AMBend,AMSstart);
pre-bytes = PE[AMBend:runstart].
Task3 method: gap-slice A-runs>=8 whose text contains 'DSITiming';
tag names via <([A-Za-z]+) findall over those run texts.
Task4 method: gap A-runs>=8 classified by '<' in text (containing-'<'
vs plain-text), sum==total.
--seed expectation-flip: patch scratch closing-run '<' byte at 232381
to 'x', assert seeded closing-run offset==baseline(232380) -> FAIL rc1.
Scratch tmp/phase-displaylane25/ self-cleaned + verified absent every run.
"""
import argparse, hashlib, lzma, random, re, shutil, signal, struct, sys, time, uuid, zlib
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-displaylane25"
IMG = ROOT / "out/Mu-hakios-fd17.img"

IMG_SHA = "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56"
FD_SHA = "1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c"
INNER_SHA = "060d51b06c20b12bed205ba3976d169ab075401fdbfc6031da4d8016b21bcfbc"
DD_GUID, DD_TYPE, DD_FFS, DD_PE_LEN = "4138022F-06C7-4F79-9C94-7E33B511A4E7", 0x07, 323770, 323584
DD_PE_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
VERDICT = "DISPLAYLANE25-DD323584B-D4C6D9B0-CLOSERUN232380-TIMING1X1838"
FV_GUID = uuid.UUID("9E21FD93-9C72-4C15-8C4B-E77F1DB2D792")
fails = []

RUNRE = re.compile(r"[0-9]{3,4}[xX][0-9]{3,4}")
ARE4 = re.compile(rb"[\x20-\x7e]{4,}")
URE3 = re.compile(r"[\x20-\x7e]{3,}")
PANELRE = re.compile(r"<PanelName>([^<]*)</PanelName>")
ARE8 = re.compile(rb"[\x20-\x7e]{8,}")
URE4 = re.compile(r"[\x20-\x7e]{4,}")
TAGNAME_RE = re.compile(r"<([A-Za-z]+)")
AMB_START_EXPECT, AMS_START_EXPECT, AMB_END_EXPECT = 230033, 235034, 232374
CLOSE_NEEDLE = "</DSIControllerMapping>"
CLOSE_OFF_EXPECT, CLOSE_END_EXPECT, CLOSE_TEXT_EXPECT = 232380, 232404, " </DSIControllerMapping>"
PRE_BYTES_EXPECT = bytes.fromhex("0a202030300a")
TIMING_RUN_EXPECT = (232405, 234243)
TIMING_HEAD160_EXPECT = (' <DSITimingCLKZeroOverride units="Bool">True</DSITimingCLKZeroOverride> '
    '<DSITimingCLKPrepareOverride units="Bool">True</DSITimingCLKPrepareOverride> <DSITimingC')
TIMING_TAGS_HEAD10_EXPECT = ["DSIInitSequence", "DSITimingCLKPostOverride", "DSITimingCLKPostValue",
    "DSITimingCLKPreOverride", "DSITimingCLKPreValue", "DSITimingCLKPrepareOverride",
    "DSITimingCLKPrepareValue", "DSITimingCLKTrailOverride", "DSITimingCLKTrailValue", "DSITimingCLKZeroOverride"]
PLAIN5_EXPECT = ["29 F0 5A 5A", "29 35 00", "29 F0 A5 A5", "29 2A 00 00 04 37", "29 2B 00 00 09 5F"]
WITHLT_EXPECT, PLAIN_EXPECT, GAP_ARUNS_EXPECT = 6, 26, 32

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
def extract_hits(blob):
    """Hits: (scan, matchoff, runstart, form, runlen, runtext) sorted by matchoff (lane24 basis)."""
    hits = []
    for mm in ARE4.finditer(blob):
        t = mm.group().decode("ascii")
        for rm in RUNRE.finditer(t):
            hits.append(("A", mm.start() + rm.start(), mm.start(), rm.group(), len(t), t))
    ut = blob.decode("utf-16-le", "ignore")
    for mm in URE3.finditer(ut):
        t = mm.group()
        for rm in RUNRE.finditer(t):
            hits.append(("U", (mm.start() + rm.start()) * 2, mm.start() * 2, rm.group(), len(t), t))
    hits.sort(key=lambda h: h[1])
    return hits
def panels_of(blob):
    offs = find_all(blob, b"<PanelName>")
    vals = [(mm.start(), mm.group(1)) for mm in PANELRE.finditer(blob.decode("latin-1"))]
    return offs, vals
def a_runs(blob):
    return [(mm.start(), mm.end(), mm.group().decode("ascii")) for mm in ARE4.finditer(blob)]
def xml_runs_of(blob):
    out = []
    for s, e, t in a_runs(blob):
        if e - s >= 500 and "<?xml" in t:
            pm = PANELRE.search(t)
            out.append((s, e, pm.group(1) if pm else None))
    return sorted(out)
def gap_runs_of(blob, a, b):
    gap = blob[a:b]
    aruns = [(a + mm.start(), a + mm.end(), mm.group().decode("ascii")) for mm in ARE8.finditer(gap)]
    ut = gap.decode("utf-16-le", "ignore")
    uruns = [(a + mm.start() * 2, a + mm.end() * 2, mm.group()) for mm in URE4.finditer(ut)]
    return aruns, uruns, gap.count(0)
def closing_runs_of(blob, a, b):
    return [(s, e, t) for s, e, t in a_runs(blob) if CLOSE_NEEDLE in t and a <= s < b]
def gap_census_of(blob):
    """(xmlruns, main-gap (a,b)|None, gap A-runs tuple, closing-runs tuple)."""
    xr = xml_runs_of(blob)
    byname = {n: (s, e) for s, e, n in xr}
    if "AMB667UM06" in byname and "AMS667UK01" in byname:
        a, b = byname["AMB667UM06"][1], byname["AMS667UK01"][0]
        aruns, _, _ = gap_runs_of(blob, a, b)
        return tuple(xr), (a, b), tuple(aruns), tuple(closing_runs_of(blob, a, b))
    return tuple(xr), None, (), ()

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true"); args = ap.parse_args()
    try:
        ck(IMG.exists(), f"exists {IMG}")
        if fails: raise SystemExit(2)
        signal.signal(signal.SIGALRM, _alarm)
        # ---- task1: img + PE + AMBend/gap drift ----
        img = IMG.read_bytes()
        ck(len(img) == 1564672 and sha(img) == IMG_SHA, f"FD17 img MATCH size=1564672 sha={sha(img)}")
        plain, fd, dec = embedded(img)
        ck(len(fd) == 3145728 and sha(fd) == FD_SHA and dec.eof, f"FD sha={sha(fd)} size=3145728 gzipEOF={dec.eof}")
        inn = inner_of(fd)
        ck(len(inn) == 9232392 and sha(inn) == INNER_SHA, f"inner FV sha={sha(inn)} size=9232392")
        rows = walk(inn, 8)
        ck(len(rows) == 97, f"inner FFS count={len(rows)} (expect 97)")
        r = next(x for x in rows if x["name"] == "DisplayDxe")
        pe, pe_off = pe_of(r)
        match = (r["guid"] == DD_GUID and r["type"] == DD_TYPE and r["size"] == DD_FFS
                 and len(pe) == DD_PE_LEN and sha(pe) == DD_PE_SHA)
        print(f"PE-EXTRACT DisplayDxe guid={r['guid']} type={hex(r['type'])} FFS={r['size']} row_inner_off={r['off']} PElen={len(pe)} PEsha={sha(pe)} PEinneroff={pe_off} MATCH-lane24={match} drift=MATCH-no-drift")
        ck(match, f"DisplayDxe PE len=323584 sha={DD_PE_SHA} vs lane24 MATCH={match} (drift headline)")
        xr = xml_runs_of(pe)
        byname = {n: (s, e) for s, e, n in xr}
        amb_s, amb_e = byname["AMB667UM06"]; ams_s, ams_e = byname["AMS667UK01"]
        print(f"DRIFT AMB runstart={amb_s} AMBend={amb_e} expect={AMB_END_EXPECT} ok={amb_e == AMB_END_EXPECT} AMS667 runstart={ams_s} gap=[{amb_e},{ams_s}) size={ams_s - amb_e}")
        ck(amb_s == AMB_START_EXPECT and amb_e == AMB_END_EXPECT and ams_s == AMS_START_EXPECT,
           f"AMBend/gap-start drift-check AMBend={amb_e} expect={AMB_END_EXPECT} (headline on change)")
        a, b = amb_e, ams_s
        # ---- task2: closing-tag run + pre-bytes ----
        closers = closing_runs_of(pe, a, b)
        cs, ce, ctxt = closers[0] if closers else (None, None, None)
        pre = pe[a:cs] if cs is not None else b""
        print(f"CLOSERUN count={len(closers)} start={cs} end={ce} len={ce - cs if cs is not None else None} text={ctxt!r}")
        print(f"PREBYTES len={len(pre)} arithmetic {cs}-{a}={len(pre) if cs is not None else None} hex={pre.hex()} bytes={pre!r}")
        ck(len(closers) == 1 and cs == CLOSE_OFF_EXPECT and ce == CLOSE_END_EXPECT and ctxt == CLOSE_TEXT_EXPECT and pre == PRE_BYTES_EXPECT,
           f"closing run verbatim start={cs} expect={CLOSE_OFF_EXPECT} text={ctxt!r} pre={pre.hex()} expect={PRE_BYTES_EXPECT.hex()} (drift headline on mismatch)")
        # ---- task3: DSITiming runs ----
        aruns, uruns, zero_n = gap_runs_of(pe, a, b)
        timing = [x for x in aruns if "DSITiming" in x[2]]
        for s, e, txt in timing[:3]:
            print(f"TIMINGRUN start={s} end={e} len={e - s} text_head160={txt[:160]!r} text_full={txt!r}" if e - s <= 200 else f"TIMINGRUN start={s} end={e} len={e - s} text_head160={txt[:160]!r}")
        ttags = sorted(set(TAGNAME_RE.findall("".join(t for _, _, t in timing))))
        print(f"TIMING-TAGS distinct_count={len(ttags)} head10={ttags[:10]}")
        ck(len(timing) == 1 and (timing[0][0], timing[0][1]) == TIMING_RUN_EXPECT and timing[0][2][:160] == TIMING_HEAD160_EXPECT
           and len(ttags) == 27 and ttags[:10] == TIMING_TAGS_HEAD10_EXPECT,
           f"DSITiming runs verbatim count={len(timing)} run={(timing[0][0], timing[0][1]) if timing else None} tagsdistinct={len(ttags)} head10={ttags[:10]}")
        # ---- task4: gap-run classes + longest ----
        withlt = [x for x in aruns if "<" in x[2]]
        plain = [x for x in aruns if "<" not in x[2]]
        longest = max(aruns, key=lambda x: x[1] - x[0]) if aruns else None
        print(f"GAPCLASSES containing-lt count={len(withlt)} offsets={[s for s, _, _ in withlt]} plain-text count={len(plain)} sum={len(withlt) + len(plain)} total={len(aruns)}")
        for s, e, txt in plain[:5]:
            print(f"PLAINRUN start={s} end={e} text={txt!r}")
        print(f"LONGEST-GAPRUN start={longest[0]} end={longest[1]} len={longest[1] - longest[0]} head80={longest[2][:80]!r}" if longest else "LONGEST-GAPRUN none")
        ck(len(aruns) == GAP_ARUNS_EXPECT and len(withlt) == WITHLT_EXPECT and len(plain) == PLAIN_EXPECT
           and len(withlt) + len(plain) == len(aruns) and [t for _, _, t in plain[:5]] == PLAIN5_EXPECT
           and longest[0] == TIMING_RUN_EXPECT[0] and longest[1] - longest[0] == 1838,
           f"gap classes verbatim lt={len(withlt)} plain={len(plain)} sum={len(withlt) + len(plain)} plain5={[t for _, _, t in plain[:5]]} longest={(longest[0], longest[1] - longest[0]) if longest else None}")
        # ---- task5 baseline: closing-run offset ----
        base = gap_census_of(pe)
        b_close = base[3][0][0] if base[3] else None
        print(f"FUZZ-BASELINE closing-run offset={b_close} expect={CLOSE_OFF_EXPECT} panels={len(base[0])} gap={base[1]}")
        ck(b_close == CLOSE_OFF_EXPECT and len(base[0]) == 6, "fuzz baseline reproduces closing-run offset(232380) verbatim")
        # ---- task5: fuzz Random(0xD25) region 232000-235500 ----
        SCRATCH.mkdir(parents=True, exist_ok=True)
        master = random.Random(0xD25)
        print(f"FUZZ-START Random(0xD25)=Random({0xD25}) cases=12 (cap12) per-case-timeout=2s wall<=45s region=232000-235500 scratch={SCRATCH}")
        violations, ok_cases, t0 = [], 0, time.monotonic()
        for idx in range(12):
            case_seed = master.getrandbits(32); crng = random.Random(case_seed)
            kind = ["flip1", "flipN", "trunc", "flip1"][idx % 4]
            mut = bytearray(pe); offsets, trunc_to = [], None
            if kind == "trunc":
                trunc_to = crng.randrange(232001, 235501); mut = mut[:trunc_to]; offsets = [trunc_to]
            else:
                nflip = 1 if kind == "flip1" else crng.randrange(2, 9)
                offsets = sorted(crng.sample(range(232000, 235500), nflip))
                for o in offsets: mut[o] = (mut[o] + crng.randrange(1, 256)) & 0xFF
            mut = bytes(mut)
            sp = SCRATCH / f"fuzz-{idx:02d}-DisplayDxePE.bin"; sp.write_bytes(mut)
            signal.setitimer(signal.ITIMER_REAL, 2.0)
            try:
                back = sp.read_bytes()
                f1, f2 = gap_census_of(back), gap_census_of(back)
                checks = {
                    "scratch_sha_stable": back == mut and sha(back) == sha(mut),
                    "rescan_stable": f1 == f2,
                    "panels_le_len100": len(f1[0]) <= len(back) // 100,
                    "gapruns_le_gaplen8": (len(f1[2]) * 8 <= (f1[1][1] - f1[1][0]) if f1[1] else True),
                }
                bad = [k for k, v in checks.items() if not v]
                if bad: violations.append(dict(case=idx, kind=kind, seed=case_seed, offsets=offsets, trunc_to=trunc_to, error=f"invariant:{bad}"))
                else: ok_cases += 1
                print(f"FUZZ-CASE idx={idx} kind={kind} seed={case_seed} offsets={offsets} trunc_to={trunc_to} mut_len={len(mut)} sha={sha(mut)} checks={checks} panels={len(f1[0])} names={[n for _, _, n in f1[0]]} gap={f1[1]} gapruns={len(f1[2])} status={'VIOLATION:' + str(bad) if bad else 'ok'}")
            except CaseTimeout:
                violations.append(dict(case=idx, kind=kind, seed=case_seed, offsets=offsets, trunc_to=trunc_to, error="HANG>2s FINDING"))
                print(f"FUZZ-CASE idx={idx} kind={kind} seed={case_seed} offsets={offsets} trunc_to={trunc_to} status=HANG-FINDING")
            except Exception as e:
                violations.append(dict(case=idx, kind=kind, seed=case_seed, offsets=offsets, trunc_to=trunc_to, error=f"EXCEPTION {type(e).__name__}: {e}"))
                print(f"FUZZ-CASE idx={idx} kind={kind} seed={case_seed} offsets={offsets} trunc_to={trunc_to} status=EXCEPTION-FINDING {type(e).__name__}: {e}")
            finally:
                signal.setitimer(signal.ITIMER_REAL, 0)
        elapsed = time.monotonic() - t0
        print(f"FUZZ-SUMMARY cases=12 ok={ok_cases} violations={len(violations)} records={violations} elapsed={elapsed:.3f}s budget<=45s master=Random(0xD25)")
        ck(elapsed <= 45.0, f"fuzz wall elapsed={elapsed:.3f}s <=45s")
        ck(violations == [], f"fuzz gap-extractor invariants no-crash/no-hang/bounded violations={violations}")
        ck(ok_cases == 12, f"fuzz ok cases={ok_cases}/12")
        ck(sha(IMG.read_bytes()) == IMG_SHA, "production FD17 img untouched by fuzz")
        # ---- seed ----
        if args.seed:
            soff = CLOSE_OFF_EXPECT + 1
            orig = bytes(pe[soff:soff + 1])
            seeded = bytearray(pe); seeded[soff:soff + 1] = b"x"
            sp = SCRATCH / "seed-DisplayDxePE.bin"; sp.write_bytes(bytes(seeded))
            sxr, sgap, saruns, sclosers = gap_census_of(sp.read_bytes())
            soff2 = sclosers[0][0] if sclosers else None
            print(f"SEED expectation-flip patched closing-run '<' @{soff} orig={orig!r}->b'x' in {sp}; seeded closing-run offset={soff2} baseline={CLOSE_OFF_EXPECT} seeded_closers={sclosers}")
            ck(orig == b"<" and soff2 == CLOSE_OFF_EXPECT, "seeded closing-run offset==baseline(232380) expectation-flip (must FAIL; orig-anchor also asserted)")
            ck(sha(IMG.read_bytes()) == IMG_SHA, "production FD17 img untouched by seed")
        print(f"VERDICT={VERDICT}")
        print(f"IMG_SHA={IMG_SHA} DD_PE={DD_PE_SHA} DD_PE_LEN={len(pe)} CLOSE_OFF={cs} TIMING_RUNS={len(timing)} FUZZMASTER=Random(0xD25)")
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
