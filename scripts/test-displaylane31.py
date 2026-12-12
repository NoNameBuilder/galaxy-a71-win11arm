#!/usr/bin/env python3
"""DISPLAYLANE31 harness (stdlib only, read-only, nice -n 10, fuzz <=45s).

Gap1-longest tail/tag counts + 4 DSITiming-run start gaps + zero-byte counts.
Parser reuse basis (quoted): sha/ck/a8/find_all/embedded/fv_start/walk/
inner_of/pe_of verbatim-pattern from scripts/test-displaylane30.py:75-126
(itself based on scripts/test-displaylane29.py:73-124 <- lane28:86-137 <-
lane27:92-143 <- lane26:102-154 <- lane25:73-125 <- lane24:75-127 <-
lane23:108-159 <- lane22:87-138 <- lane21:76-127 <- lane20:73-124 <-
lane19:91-142 <- lane18:99-150 <- lane17:71-122 <- lane16:79-130 <-
lane15:80-131 <- lane14:73-124 <- lane13:76-127 <- lane12:114-165 <-
lane11:63-114 <- lane10:111-162 <- lane9:63-114 <- lane8:65-110 <-
lane7:64-103 / lane6:58-97 / test-fd2bin1.py:81-131: Android boot header
v1 kernel@gzip2048, BootShim 464B + FD, LZMA FORMAT_ALONE FV_IMAGE
9E21FD93-... decompress, FFS walk base 8, UI name section 0x15, PE32
section 0x10). Gap/run basis (quoted): a_runs/xml_runs_of/gap_runs_of/
gap_census_of/longest_text_of from scripts/test-displaylane30.py:127-161
(gap slice A-runs>=8 lane24/29 method). Fuzz reuse basis (quoted):
CaseTimeout + signal.setitimer per-case <=2s pattern from
scripts/test-displaylane30.py:70-73,230-277 (Random(0xD30) lane30;
here Random(0xD31)).
Task2 method: CS substring str.count in gap1 longest-run text;
last-tag-token = last <[A-Za-z/]+> findall match; tail60 = text[-60:].
Task3 method: gap-slice A-runs>=8 containing 'DSITiming' CS in 5 gaps,
sorted by start; diffs consecutive starts.
Task4 method: gap0 longest run slice bytes; non-printable = byte<32 or >126.
Task5 method: gap slice bytes.count(0) (lane25 method).
--seed expectation-flip: patch scratch AMS622 '<?xml' '<' byte at 224460
to 'x', assert seeded gap1-longest-len==baseline(2040) -> FAIL rc1.
Scratch tmp/phase-displaylane31/ self-cleaned + verified absent every run.
"""
import argparse, hashlib, lzma, random, re, shutil, signal, struct, sys, time, uuid, zlib
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-displaylane31"
IMG = ROOT / "out/Mu-hakios-fd17.img"

IMG_SHA = "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56"
FD_SHA = "1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c"
INNER_SHA = "060d51b06c20b12bed205ba3976d169ab075401fdbfc6031da4d8016b21bcfbc"
DD_GUID, DD_TYPE, DD_FFS, DD_PE_LEN = "4138022F-06C7-4F79-9C94-7E33B511A4E7", 0x07, 323770, 323584
DD_PE_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
VERDICT = "DISPLAYLANE31-DD323584B-D4C6D9B0-GAP1LEN2040-DTM4-ZEROMAX5598"
FV_GUID = uuid.UUID("9E21FD93-9C72-4C15-8C4B-E77F1DB2D792")
fails = []

ARE4 = re.compile(rb"[\x20-\x7e]{4,}")
URE3 = re.compile(r"[\x20-\x7e]{3,}")
PANELRE = re.compile(r"<PanelName>([^<]*)</PanelName>")
ARE8 = re.compile(rb"[\x20-\x7e]{8,}")
URE4 = re.compile(r"[\x20-\x7e]{4,}")
TAGTOK_RE = re.compile(r"<[A-Za-z/]+>")
XML_RUNS_EXPECT = [(211892, 213851, "VirtioDSI"), (224460, 226558, "AMS622MR01"),
    (230033, 232374, "AMB667UM06"), (235034, 237375, "AMS667UK01"),
    (239958, 242299, "AMS646UJ01"), (244854, 247193, "AMS670TA01")]
GAP_BOUNDS_EXPECT = [(213851, 224460, 10609), (226558, 230033, 3475), (232374, 235034, 2660),
    (237375, 239958, 2583), (242299, 244854, 2555)]
ARUN_COUNTS_EXPECT = [68, 39, 32, 26, 25]
ZERO_EXPECT = [5598, 55, 41, 48, 27]
GAP1_TAIL60_EXPECT = 'lags>0x01000000</DisplayPrimaryFlags><DSIInitSequence> FF a0'
GAP1_LASTTAG_EXPECT = "<DSIInitSequence>"
DTM_EXPECT = [(226720, 2040, 1), (232405, 1838, 2), (237406, 1838, 3), (242330, 1838, 4)]
DTM_DIFFS_EXPECT = [5685, 5001, 4924]
GAP0_FULL_EXPECT = 'DixplayDxe: DSIDriver_SetMode() Incorrect Lane remap parameter, defalting to 0'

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
def gap_census_of(blob):
    xr = xml_runs_of(blob)
    out = []
    for (s1, e1, n1), (s2, e2, n2) in zip(xr, xr[1:]):
        if e1 > s2 or s2 > len(blob):
            continue
        aruns, _, zc = gap_runs_of(blob, e1, s2)
        dtm = tuple((s, e - s) for s, e, t in aruns if "DSITiming" in t)
        clo = tuple(s for s, e, t in aruns if "</DSIControllerMapping>" in t)
        ini = tuple(s for s, e, t in aruns if "DSIInitSequence" in t)
        longest = None
        if aruns:
            ls, le, _ = max(aruns, key=lambda x: x[1] - x[0])
            longest = (ls, le - ls)
        out.append((n1, n2, e1, s2, s2 - e1, zc, len(aruns), dtm, clo, ini, longest))
    return tuple(xr), tuple(out)
def longest_text_of(blob, gs, ge):
    aruns, _, _ = gap_runs_of(blob, gs, ge)
    if not aruns: return None
    return max(aruns, key=lambda x: x[1] - x[0])

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true"); args = ap.parse_args()
    try:
        ck(IMG.exists(), f"exists {IMG}")
        if fails: raise SystemExit(2)
        signal.signal(signal.SIGALRM, _alarm)
        # ---- task1: img + PE + gap/run-count drift ----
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
        print(f"PE-EXTRACT DisplayDxe guid={r['guid']} type={hex(r['type'])} FFS={r['size']} row_inner_off={r['off']} PElen={len(pe)} PEsha={sha(pe)} PEinneroff={pe_off} MATCH-lane30={match} drift=MATCH-no-drift")
        ck(match, f"DisplayDxe PE len=323584 sha={DD_PE_SHA} vs lane30 MATCH={match} (drift headline)")
        xr0, gaps0 = gap_census_of(pe)
        bounds0 = [(g[2], g[3], g[4]) for g in gaps0]
        counts0 = [g[6] for g in gaps0]
        print(f"DRIFT xmlruns_ok={list(xr0) == XML_RUNS_EXPECT} bounds={bounds0} expect={GAP_BOUNDS_EXPECT} Aruns={counts0} expect={ARUN_COUNTS_EXPECT}")
        ck(list(xr0) == XML_RUNS_EXPECT and bounds0 == GAP_BOUNDS_EXPECT and counts0 == ARUN_COUNTS_EXPECT,
           f"gaps/run-counts drift-check counts={counts0} bounds={bounds0} (headline on mismatch vs lane29/30)")
        # ---- task2: gap1 longest tag counts + tail ----
        g1 = gaps0[1]
        ls1, le1, lt1 = longest_text_of(pe, g1[2], g1[3])
        close_n = lt1.count("</DSITimingCLKZeroOverride>")
        open_n = lt1.count("<DSITimingCLKZeroOverride")
        tagtoks = TAGTOK_RE.findall(lt1)
        lasttag = tagtoks[-1] if tagtoks else None
        print(f"GAP1TAG start={ls1} len={le1 - ls1} closeCLKZero={close_n} openCLKZero_substr={open_n} tagtok_matches={len(tagtoks)} last_tag={lasttag!r} tail60={lt1[-60:]!r}")
        ck((ls1, le1 - ls1) == (226720, 2040) and close_n == 1 and open_n == 1 and lasttag == GAP1_LASTTAG_EXPECT and lt1[-60:] == GAP1_TAIL60_EXPECT,
           f"gap1 tag counts verbatim close={close_n} open_substr={open_n} lasttag={lasttag!r} tail60={lt1[-60:]!r}")
        # ---- task3: DSITiming runs sorted ----
        dtm_all = []
        for gi, g in enumerate(gaps0):
            aruns, _, _ = gap_runs_of(pe, g[2], g[3])
            for s, e, t in aruns:
                if "DSITiming" in t:
                    dtm_all.append((s, e - s, gi))
                    print(f"DTMRUN gapidx={gi} {g[0]}->{g[1]} start={s} len={e - s}")
        dtm_all.sort()
        diffs = [dtm_all[i + 1][0] - dtm_all[i][0] for i in range(len(dtm_all) - 1)]
        mi = diffs.index(max(diffs)) if diffs else None
        print(f"DTMSORTED starts={[s for s,_,_ in dtm_all]} diffs={diffs} largest_diff={max(diffs) if diffs else None} largest_pair={(dtm_all[mi][0], dtm_all[mi+1][0]) if mi is not None else None}")
        ck(dtm_all == DTM_EXPECT and diffs == DTM_DIFFS_EXPECT,
           f"DSITiming sorted verbatim runs={dtm_all} diffs={diffs} largest_pair={(dtm_all[mi][0], dtm_all[mi+1][0]) if mi is not None else None}")
        # ---- task4: gap0 longest full ----
        g0 = gaps0[0]
        ls0, le0, lt0 = longest_text_of(pe, g0[2], g0[3])
        raw0 = pe[ls0:le0]
        nonprint = sum(1 for b in raw0 if b < 32 or b > 126)
        n_driver = lt0.count("DSIDriver_SetMode")
        n_incorrect = lt0.count("Incorrect Lane remap")
        print(f"GAP0FULL start={ls0} len={le0 - ls0} full={lt0!r} DSIDriver_SetMode={n_driver} IncorrectLaneRemap={n_incorrect} nonprintable={nonprint}")
        ck((ls0, le0 - ls0) == (215450, 78) and lt0 == GAP0_FULL_EXPECT and n_driver == 1 and n_incorrect == 1 and nonprint == 0,
           f"gap0 longest verbatim len={le0 - ls0} driver={n_driver} incorrect={n_incorrect} nonprint={nonprint}")
        # ---- task5: zero counts per gap ----
        zeros0 = [g[5] for g in gaps0]
        for gi, g in enumerate(gaps0):
            print(f"ZEROCOUNT idx={gi} {g[0]}->{g[1]} zero={g[5]} size={g[4]}")
        max_gi = zeros0.index(max(zeros0)) if zeros0 else None
        print(f"ZEROSUM zeros={zeros0} expect={ZERO_EXPECT} max_gap_idx={max_gi} max_gap={gaps0[max_gi][0]}->{gaps0[max_gi][1] if max_gi is not None else None}")
        ck(zeros0 == ZERO_EXPECT and zeros0[2] == 41,
           f"zero counts verbatim zeros={zeros0} (AMB-gap41 candidate actual) max=gap{max_gi}")
        # ---- task6 baseline: gap1 longest len ----
        b_len = g1[10][1] if g1[10] else None
        print(f"FUZZ-BASELINE gap1-longest-len={b_len} expect=2040 gaps={len(gaps0)} panels={len(xr0)}")
        ck(b_len == 2040 and len(gaps0) == 5, "fuzz baseline reproduces gap1-longest-len(2040) verbatim")
        # ---- task6: fuzz Random(0xD31) region 210000-250000 ----
        SCRATCH.mkdir(parents=True, exist_ok=True)
        master = random.Random(0xD31)
        print(f"FUZZ-START Random(0xD31)=Random({0xD31}) cases=12 (cap12) per-case-timeout=2s wall<=45s region=210000-250000 scratch={SCRATCH}")
        violations, ok_cases, t0 = [], 0, time.monotonic()
        for idx in range(12):
            case_seed = master.getrandbits(32); crng = random.Random(case_seed)
            kind = ["flip1", "flipN", "trunc", "flip1"][idx % 4]
            mut = bytearray(pe); offsets, trunc_to = [], None
            if kind == "trunc":
                trunc_to = crng.randrange(210001, 250001); mut = mut[:trunc_to]; offsets = [trunc_to]
            else:
                nflip = 1 if kind == "flip1" else crng.randrange(2, 9)
                offsets = sorted(crng.sample(range(210000, 250000), nflip))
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
                    "gaps_within_len": all(0 <= g[2] <= g[3] <= len(back) and g[5] <= g[4] for g in f1[1]),
                    "counts_le_aruns": all(len(g[7]) <= g[6] and len(g[8]) <= g[6] and len(g[9]) <= g[6] for g in f1[1]),
                    "aruns_bounded_by_size": all(g[6] * 8 <= g[4] for g in f1[1]),
                    "longest_le_size": all(g[10] is None or g[10][1] <= g[4] for g in f1[1]),
                }
                bad = [k for k, v in checks.items() if not v]
                if bad: violations.append(dict(case=idx, kind=kind, seed=case_seed, offsets=offsets, trunc_to=trunc_to, error=f"invariant:{bad}"))
                else: ok_cases += 1
                print(f"FUZZ-CASE idx={idx} kind={kind} seed={case_seed} offsets={offsets} trunc_to={trunc_to} mut_len={len(mut)} sha={sha(mut)} checks={checks} panels={len(f1[0])} gaps={len(f1[1])} longestlens={[g[10][1] if g[10] else None for g in f1[1]]} status={'VIOLATION:' + str(bad) if bad else 'ok'}")
            except CaseTimeout:
                violations.append(dict(case=idx, kind=kind, seed=case_seed, offsets=offsets, trunc_to=trunc_to, error="HANG>2s FINDING"))
                print(f"FUZZ-CASE idx={idx} kind={kind} seed={case_seed} offsets={offsets} trunc_to={trunc_to} status=HANG-FINDING")
            except Exception as e:
                violations.append(dict(case=idx, kind=kind, seed=case_seed, offsets=offsets, trunc_to=trunc_to, error=f"EXCEPTION {type(e).__name__}: {e}"))
                print(f"FUZZ-CASE idx={idx} kind={kind} seed={case_seed} offsets={offsets} trunc_to={trunc_to} status=EXCEPTION-FINDING {type(e).__name__}: {e}")
            finally:
                signal.setitimer(signal.ITIMER_REAL, 0)
        elapsed = time.monotonic() - t0
        print(f"FUZZ-SUMMARY cases=12 ok={ok_cases} violations={len(violations)} records={violations} elapsed={elapsed:.3f}s budget<=45s master=Random(0xD31)")
        ck(elapsed <= 45.0, f"fuzz wall elapsed={elapsed:.3f}s <=45s")
        ck(violations == [], f"fuzz gap-extractor invariants no-crash/no-hang/bounded violations={violations}")
        ck(ok_cases == 12, f"fuzz ok cases={ok_cases}/12")
        ck(sha(IMG.read_bytes()) == IMG_SHA, "production FD17 img untouched by fuzz")
        # ---- seed ----
        if args.seed:
            soff = 224460
            orig = bytes(pe[soff:soff + 1])
            seeded = bytearray(pe); seeded[soff:soff + 1] = b"x"
            sp = SCRATCH / "seed-DisplayDxePE.bin"; sp.write_bytes(bytes(seeded))
            sxr, sgaps = gap_census_of(sp.read_bytes())
            sgap1 = next((g for g in sgaps if g[0] == "AMS622MR01" and g[1] == "AMB667UM06"), None)
            slen = sgap1[10][1] if sgap1 and sgap1[10] else None
            print(f"SEED expectation-flip patched AMS622 '<?xml' '<' @{soff} orig={orig!r}->b'x' in {sp}; seeded gap1-longest-len={slen} baseline=2040 seeded_gap1={sgap1}")
            ck(orig == b"<" and slen == 2040, "seeded gap1-longest-len==baseline(2040) expectation-flip (must FAIL; orig-anchor also asserted)")
            ck(sha(IMG.read_bytes()) == IMG_SHA, "production FD17 img untouched by seed")
        print(f"VERDICT={VERDICT}")
        print(f"IMG_SHA={IMG_SHA} DD_PE={DD_PE_SHA} DD_PE_LEN={len(pe)} GAP1LEN={b_len} DTM={[s for s,_,_ in dtm_all]} ZEROS={zeros0} FUZZMASTER=Random(0xD31)")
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
