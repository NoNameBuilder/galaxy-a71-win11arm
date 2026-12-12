#!/usr/bin/env python3
"""DISPLAYLANE32 harness (stdlib only, read-only, nice -n 10, fuzz <=45s).

Gap0 zero-density/coverage arithmetic + DSITiming lens x4 + gap0 typo counts.
Parser reuse basis (quoted): sha/ck/a8/find_all/embedded/fv_start/walk/
inner_of/pe_of verbatim-pattern from scripts/test-displaylane31.py:73-124
(itself based on scripts/test-displaylane30.py:75-126 <- lane29:73-124 <-
lane28:86-137 <- lane27:92-143 <- lane26:102-154 <- lane25:73-125 <-
lane24:75-127 <- lane23:108-159 <- lane22:87-138 <- lane21:76-127 <-
lane20:73-124 <- lane19:91-142 <- lane18:99-150 <- lane17:71-122 <-
lane16:79-130 <- lane15:80-131 <- lane14:73-124 <- lane13:76-127 <-
lane12:114-165 <- lane11:63-114 <- lane10:111-162 <- lane9:63-114 <-
lane8:65-110 <- lane7:64-103 / lane6:58-97 / test-fd2bin1.py:81-131:
Android boot header v1 kernel@gzip2048, BootShim 464B + FD, LZMA
FORMAT_ALONE FV_IMAGE 9E21FD93-... decompress, FFS walk base 8, UI name
section 0x15, PE32 section 0x10). Gap/run basis (quoted):
a_runs/xml_runs_of/gap_runs_of/gap_census_of/longest_text_of from
scripts/test-displaylane31.py:125-160 (gap slice A-runs>=8 lane24/29/30
method). Fuzz reuse basis (quoted): CaseTimeout + signal.setitimer
per-case <=2s pattern from scripts/test-displaylane31.py:68-71,234-281
(Random(0xD31) lane31; here Random(0xD32)).
Task2 method: gap0 slice fraction zero/size (float division, printed
6dp); nonzero=size-zero; cover=sum(len of 68 gap0 A-runs>=8);
uncovered=size-cover.
Task3 method: gap-slice A-runs>=8 containing 'DSITiming' CS sorted by
start (lane31); lens per offset; consecutive start diffs.
Task4 method: CS str.count in gap0 longest-run text (sic spellings).
Task5 method: gap slice bytes.count(0) ea (lane25/31 method).
--seed expectation-flip: patch scratch AMS622 '<?xml' '<' byte at 224460
to 'x', assert seeded gap0 (Virtio->AMS622) zero-count==baseline(5598)
-> must FAIL rc1 (gap0 merged).
Scratch tmp/phase-displaylane32/ self-cleaned + verified absent every run.
"""
import argparse, hashlib, lzma, random, re, shutil, signal, struct, sys, time, uuid, zlib
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-displaylane32"
IMG = ROOT / "out/Mu-hakios-fd17.img"

IMG_SHA = "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56"
FD_SHA = "1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c"
INNER_SHA = "060d51b06c20b12bed205ba3976d169ab075401fdbfc6031da4d8016b21bcfbc"
DD_GUID, DD_TYPE, DD_FFS, DD_PE_LEN = "4138022F-06C7-4F79-9C94-7E33B511A4E7", 0x07, 323770, 323584
DD_PE_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
VERDICT = "DISPLAYLANE32-DD323584B-D4C6D9B0-GAP0ZERO5598-COVER3018-DTM4"
FV_GUID = uuid.UUID("9E21FD93-9C72-4C15-8C4B-E77F1DB2D792")
fails = []

ARE4 = re.compile(rb"[\x20-\x7e]{4,}")
URE3 = re.compile(r"[\x20-\x7e]{3,}")
PANELRE = re.compile(r"<PanelName>([^<]*)</PanelName>")
ARE8 = re.compile(rb"[\x20-\x7e]{8,}")
URE4 = re.compile(r"[\x20-\x7e]{4,}")
XML_RUNS_EXPECT = [(211892, 213851, "VirtioDSI"), (224460, 226558, "AMS622MR01"),
    (230033, 232374, "AMB667UM06"), (235034, 237375, "AMS667UK01"),
    (239958, 242299, "AMS646UJ01"), (244854, 247193, "AMS670TA01")]
GAP_BOUNDS_EXPECT = [(213851, 224460, 10609), (226558, 230033, 3475), (232374, 235034, 2660),
    (237375, 239958, 2583), (242299, 244854, 2555)]
ARUN_COUNTS_EXPECT = [68, 39, 32, 26, 25]
ZERO_EXPECT = [5598, 55, 41, 48, 27]
GAP0_NONZERO_EXPECT, GAP0_COVER_EXPECT, GAP0_UNCOVERED_EXPECT = 5011, 3018, 7591
DTM_EXPECT = [(226720, 2040), (232405, 1838), (237406, 1838), (242330, 1838)]
DTM_DIFFS_EXPECT = [5685, 5001, 4924]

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
        # ---- task1: img + PE + drift ----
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
        print(f"PE-EXTRACT DisplayDxe guid={r['guid']} type={hex(r['type'])} FFS={r['size']} row_inner_off={r['off']} PElen={len(pe)} PEsha={sha(pe)} PEinneroff={pe_off} MATCH-lane31={match} drift=MATCH-no-drift")
        ck(match, f"DisplayDxe PE len=323584 sha={DD_PE_SHA} vs lane31 MATCH={match} (drift headline)")
        xr0, gaps0 = gap_census_of(pe)
        bounds0 = [(g[2], g[3], g[4]) for g in gaps0]
        counts0 = [g[6] for g in gaps0]
        zeros0 = [g[5] for g in gaps0]
        print(f"DRIFT xmlruns_ok={list(xr0) == XML_RUNS_EXPECT} bounds={bounds0} Aruns={counts0} zeros={zeros0} gap0zero={zeros0[0] if zeros0 else None} expect5598")
        ck(list(xr0) == XML_RUNS_EXPECT and bounds0 == GAP_BOUNDS_EXPECT and counts0 == ARUN_COUNTS_EXPECT and zeros0 == ZERO_EXPECT,
           f"gaps/run-counts/zero-gap0 drift-check counts={counts0} zeros={zeros0} (headline on mismatch vs lane29-31)")
        # ---- task2: gap0 density/coverage ----
        g0 = gaps0[0]
        aruns0, _, zc0 = gap_runs_of(pe, g0[2], g0[3])
        cover0 = sum(e - s for s, e, _ in aruns0)
        frac0 = zc0 / g0[4] if g0[4] else 0.0
        print(f"GAP0DENSITY size={g0[4]} zero={zc0} fraction={frac0:.6f} method=zero/size float6dp nonzero={g0[4]}-{zc0}={g0[4] - zc0} cover={cover0} (sum {len(aruns0)} runlens) uncovered={g0[4]}-{cover0}={g0[4] - cover0}")
        ck(zc0 == 5598 and g0[4] == 10609 and round(frac0, 6) == 0.527665 and g0[4] - zc0 == GAP0_NONZERO_EXPECT
           and cover0 == GAP0_COVER_EXPECT and g0[4] - cover0 == GAP0_UNCOVERED_EXPECT and len(aruns0) == 68,
           f"gap0 density verbatim frac={frac0:.6f} nonzero={g0[4] - zc0} cover={cover0} uncovered={g0[4] - cover0}")
        # ---- task3: DSITiming lens x4 ----
        dtm_all = []
        for gi, g in enumerate(gaps0):
            a, _, _ = gap_runs_of(pe, g[2], g[3])
            for s, e, t in a:
                if "DSITiming" in t: dtm_all.append((s, e - s))
        dtm_all.sort()
        diffs = [dtm_all[i + 1][0] - dtm_all[i][0] for i in range(len(dtm_all) - 1)]
        mi = diffs.index(min(diffs)) if diffs else None
        print(f"DTMLENS runs={dtm_all} lens={[ln for _, ln in dtm_all]} diffs={diffs} smallest_diff={min(diffs) if diffs else None} smallest_pair={(dtm_all[mi][0], dtm_all[mi+1][0]) if mi is not None else None}")
        ck(dtm_all == DTM_EXPECT and diffs == DTM_DIFFS_EXPECT,
           f"DSITiming lens/diffs verbatim lens={[ln for _,ln in dtm_all]} diffs={diffs} smallest_pair={(dtm_all[mi][0], dtm_all[mi+1][0]) if mi is not None else None}")
        # ---- task4: gap0-longest typo substrings ----
        ls0, le0, lt0 = longest_text_of(pe, g0[2], g0[3])
        n_def = lt0.count("defalting")
        n_inc = lt0.count("Incorrect Lane remap parameter")
        n_dix = lt0.count("DixplayDxe")
        n_disp = lt0.count("DisplayDxe")
        print(f"GAP0TYPO len={le0 - ls0} defalting={n_def} IncorrectLaneRemapParameter={n_inc} DixplayDxe={n_dix} DisplayDxe_correct={n_disp} text={lt0!r}")
        ck((ls0, le0 - ls0) == (215450, 78) and n_def == 1 and n_inc == 1 and n_dix == 1 and n_disp == 0,
           f"gap0 typo counts verbatim defalting={n_def} incorrect={n_inc} DixplayDxe={n_dix} (sic verbatim)")
        # ---- task5: zero counts gaps2-4 ----
        for gi in (2, 3, 4):
            g = gaps0[gi]
            print(f"ZEROCOUNT idx={gi} {g[0]}->{g[1]} zero={g[5]} size={g[4]}")
        min_gi = zeros0.index(min(zeros0)) if zeros0 else None
        print(f"ZERORANGE gaps2-4={[zeros0[i] for i in (2,3,4)]} all={zeros0} min_zero_gap_idx={min_gi} min_gap={gaps0[min_gi][0]}->{gaps0[min_gi][1] if min_gi is not None else None} min={min(zeros0) if zeros0 else None}")
        ck(zeros0[2:] == [41, 48, 27] and min_gi == 4 and min(zeros0) == 27,
           f"zero gaps2-4 verbatim {[zeros0[i] for i in (2,3,4)]} min=gap{min_gi} AMS646->AMS670 value27")
        # ---- task6 baseline: gap0 zero ----
        print(f"FUZZ-BASELINE gap0-zero={zeros0[0] if zeros0 else None} expect=5598 gaps={len(gaps0)} panels={len(xr0)}")
        ck(zeros0 and zeros0[0] == 5598 and len(gaps0) == 5, "fuzz baseline reproduces gap0-zero(5598) verbatim")
        # ---- task6: fuzz Random(0xD32) region 210000-250000 ----
        SCRATCH.mkdir(parents=True, exist_ok=True)
        master = random.Random(0xD32)
        print(f"FUZZ-START Random(0xD32)=Random({0xD32}) cases=12 (cap12) per-case-timeout=2s wall<=45s region=210000-250000 scratch={SCRATCH}")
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
                print(f"FUZZ-CASE idx={idx} kind={kind} seed={case_seed} offsets={offsets} trunc_to={trunc_to} mut_len={len(mut)} sha={sha(mut)} checks={checks} panels={len(f1[0])} gaps={len(f1[1])} zeros={[g[5] for g in f1[1]]} status={'VIOLATION:' + str(bad) if bad else 'ok'}")
            except CaseTimeout:
                violations.append(dict(case=idx, kind=kind, seed=case_seed, offsets=offsets, trunc_to=trunc_to, error="HANG>2s FINDING"))
                print(f"FUZZ-CASE idx={idx} kind={kind} seed={case_seed} offsets={offsets} trunc_to={trunc_to} status=HANG-FINDING")
            except Exception as e:
                violations.append(dict(case=idx, kind=kind, seed=case_seed, offsets=offsets, trunc_to=trunc_to, error=f"EXCEPTION {type(e).__name__}: {e}"))
                print(f"FUZZ-CASE idx={idx} kind={kind} seed={case_seed} offsets={offsets} trunc_to={trunc_to} status=EXCEPTION-FINDING {type(e).__name__}: {e}")
            finally:
                signal.setitimer(signal.ITIMER_REAL, 0)
        elapsed = time.monotonic() - t0
        print(f"FUZZ-SUMMARY cases=12 ok={ok_cases} violations={len(violations)} records={violations} elapsed={elapsed:.3f}s budget<=45s master=Random(0xD32)")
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
            sgap0 = next((g for g in sgaps if g[0] == "VirtioDSI" and g[1] == "AMS622MR01"), None)
            szero = sgap0[5] if sgap0 else None
            merged = next((g for g in sgaps if g[0] == "VirtioDSI"), None)
            print(f"SEED expectation-flip patched AMS622 '<?xml' '<' @{soff} orig={orig!r}->b'x' in {sp}; seeded gap0-zero={szero} baseline=5598 seeded_gap0={sgap0} merged_Virtio_gap_zero={merged[5] if merged else None} merged_to={merged[1] if merged else None}")
            ck(orig == b"<" and szero == 5598, "seeded gap0-zero==baseline(5598) expectation-flip (must FAIL; orig-anchor also asserted)")
            ck(sha(IMG.read_bytes()) == IMG_SHA, "production FD17 img untouched by seed")
        print(f"VERDICT={VERDICT}")
        print(f"IMG_SHA={IMG_SHA} DD_PE={DD_PE_SHA} DD_PE_LEN={len(pe)} GAP0FRAC={frac0:.6f} COVER={cover0} DTM={dtm_all} ZEROS={zeros0} FUZZMASTER=Random(0xD32)")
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
