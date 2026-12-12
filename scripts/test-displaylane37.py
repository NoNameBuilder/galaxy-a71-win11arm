#!/usr/bin/env python3
"""DISPLAYLANE37 harness (stdlib only, read-only, nice -n 10, fuzz <=45s).

LastDisp@216322/lastDix@216161 FULL + %d census + Display run@213946.
Parser reuse basis (quoted): sha/ck/a8/find_all/embedded/fv_start/walk/
inner_of/pe_of verbatim-pattern from scripts/test-displaylane36.py:76-127
(itself based on scripts/test-displaylane35.py:77-128 <- lane34:75-126 <-
lane33:75-126 <- lane32:72-123 <- lane31:73-124 <- lane30:75-126 <-
lane29:73-124 <- lane28:86-137 <- lane27:92-143 <- lane26:102-154 <-
lane25:73-125 <- lane24:75-127 <- lane23:108-159 <- lane22:87-138 <-
lane21:76-127 <- lane20:73-124 <- lane19:91-142 <- lane18:99-150 <-
lane17:71-122 <- lane16:79-130 <- lane15:80-131 <- lane14:73-124 <-
lane13:76-127 <- lane12:114-165 <- lane11:63-114 <- lane10:111-162 <-
lane9:63-114 <- lane8:65-110 <- lane7:64-103 / lane6:58-97 /
test-fd2bin1.py:81-131: Android boot header v1 kernel@gzip2048, BootShim
464B + FD, LZMA FORMAT_ALONE FV_IMAGE 9E21FD93-... decompress, FFS walk
base 8, UI name section 0x15, PE32 section 0x10). Gap/run basis (quoted):
a_runs/xml_runs_of/gap_runs_of/gap_census_of/spell_census_of/
occ_offsets_of from scripts/test-displaylane36.py:128-188 (gap slice
A-runs>=8 lane24/29/30 method; spell lane33/34).
Fuzz reuse basis (quoted): CaseTimeout + signal.setitimer per-case <=2s
pattern from scripts/test-displaylane36.py:71-74,257-305 (Random(0xD36)
lane36; here Random(0xD37), region 213000-216500).
Task2/3 method: gap0 runs @216322/@216161 lookup by start; CS str.count
for '%d' and marker substrings in run text.
Task4 method: gap0 run @213946; inter-run gap = 213946 - prevEnd
(prev Display run @213875 len69 end213944, lane36).
Task5 method: among gap0 A-runs>=8 containing 'DisplayDxe' resp
'DixplayDxe' CS (lane34 spell lists), count runs containing '%d' CS.
--seed expectation-flip: patch scratch DisplayDxe 'D' byte at 213875 to
'x', assert seeded Display-total==baseline(15) -> FAIL rc1 (actual 14).
Scratch tmp/phase-displaylane37/ self-cleaned + verified absent every run.
"""
import argparse, hashlib, lzma, random, re, shutil, signal, struct, sys, time, uuid, zlib
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-displaylane37"
IMG = ROOT / "out/Mu-hakios-fd17.img"

IMG_SHA = "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56"
FD_SHA = "1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c"
INNER_SHA = "060d51b06c20b12bed205ba3976d169ab075401fdbfc6031da4d8016b21bcfbc"
DD_GUID, DD_TYPE, DD_FFS, DD_PE_LEN = "4138022F-06C7-4F79-9C94-7E33B511A4E7", 0x07, 323770, 323584
DD_PE_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
VERDICT = "DISPLAYLANE37-DD323584B-D4C6D9B0-PCTD-DISP3-DIX7"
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
COVER_EXPECT = [3018, 3371, 2539, 2477, 2472]
COVER_FRAC6_EXPECT = [0.284475, 0.970072, 0.954511, 0.958962, 0.967515]
DIX_RUNS_EXPECT = [215111, 215147, 215185, 215241, 215290, 215342, 215399, 215450, 215716, 215761, 215959, 215996, 216161]
DISP_RUNS_EXPECT = [213875, 213946, 214001, 214065, 214131, 214558, 214829, 214928, 214980, 215032, 215530, 215570, 215622, 215663, 216322]
RUN215450_FULL_EXPECT = 'DixplayDxe: DSIDriver_SetMode() Incorrect Lane remap parameter, defalting to 0'
RUN215716_FULL_EXPECT = 'DixplayDxe: UncachedAllocateZeroPool failed'
RUN213875_FULL_EXPECT = 'DisplayDxe: Failed to initialize handle for Primary display NPA node.'
RUN216161_FULL_EXPECT = 'DixplayDxe: SendPanelXMLSequence() failed on device%d'
RUN216322_FULL_EXPECT = 'DisplayDxe: Packet transmission failed CMD:%d Length:%d'
RUN213946_FULL_EXPECT = 'DisplayDxe: NULL Handle for Primary display NPA node.'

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
def spell_census_of(blob):
    xr = xml_runs_of(blob)
    out = []
    for (s1, e1, n1), (s2, e2, n2) in zip(xr, xr[1:]):
        if e1 > s2 or s2 > len(blob):
            continue
        aruns, _, _ = gap_runs_of(blob, e1, s2)
        cover = sum(e - s for s, e, _ in aruns)
        disp_occ = sum(t.count("DisplayDxe") for _, _, t in aruns)
        dix_occ = sum(t.count("DixplayDxe") for _, _, t in aruns)
        disp_starts = tuple(s for s, e, t in aruns if "DisplayDxe" in t)
        dix_starts = tuple(s for s, e, t in aruns if "DixplayDxe" in t)
        disp_multi = sum(1 for _, _, t in aruns if t.count("DisplayDxe") >= 2)
        dix_multi = sum(1 for _, _, t in aruns if t.count("DixplayDxe") >= 2)
        out.append((n1, n2, e1, s2, s2 - e1, cover, len(aruns), disp_occ, disp_starts, dix_occ, dix_starts, disp_multi, dix_multi))
    return tuple(xr), tuple(out)
def occ_offsets_of(blob, needle):
    xr = xml_runs_of(blob)
    occ = []
    for (s1, e1, n1), (s2, e2, n2) in zip(xr, xr[1:]):
        if e1 > s2 or s2 > len(blob):
            continue
        aruns, _, _ = gap_runs_of(blob, e1, s2)
        for s, e, t in aruns:
            i = t.find(needle)
            while i >= 0:
                occ.append(s + i)
                i = t.find(needle, i + 1)
    return occ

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
        print(f"PE-EXTRACT DisplayDxe guid={r['guid']} type={hex(r['type'])} FFS={r['size']} row_inner_off={r['off']} PElen={len(pe)} PEsha={sha(pe)} PEinneroff={pe_off} MATCH-lane36={match} drift=MATCH-no-drift")
        ck(match, f"DisplayDxe PE len=323584 sha={DD_PE_SHA} vs lane36 MATCH={match} (drift headline)")
        xr0, gaps0 = gap_census_of(pe)
        _, sp0 = spell_census_of(pe)
        bounds0 = [(g[2], g[3], g[4]) for g in sp0]
        counts0 = [g[6] for g in gaps0]
        covers0 = [g[5] for g in sp0]
        dix_runs0 = [s for g in sp0 for s in g[10]]
        disp_runs0 = [s for g in sp0 for s in g[8]]
        print(f"DRIFT xmlruns_ok={list(xr0) == XML_RUNS_EXPECT} bounds_ok={bounds0 == GAP_BOUNDS_EXPECT} Aruns={counts0} covers={covers0} dix_ok={dix_runs0 == DIX_RUNS_EXPECT} disp_ok={disp_runs0 == DISP_RUNS_EXPECT}")
        ck(list(xr0) == XML_RUNS_EXPECT and bounds0 == GAP_BOUNDS_EXPECT and counts0 == ARUN_COUNTS_EXPECT
           and covers0 == COVER_EXPECT and dix_runs0 == DIX_RUNS_EXPECT and disp_runs0 == DISP_RUNS_EXPECT,
           f"covers/spelling-offsets drift-check covers={covers0} dix_n={len(dix_runs0)} disp_n={len(disp_runs0)} (headline on mismatch vs lane34-36)")
        # ---- task2: LastDisp@216322 FULL ----
        aruns0, _, _ = gap_runs_of(pe, gaps0[0][2], gaps0[0][3])
        by_start = {s: (e, t) for s, e, t in aruns0}
        e322, t322 = by_start.get(216322, (None, None))
        p322 = t322.count("%d") if t322 else None
        c322 = t322.count("CMD:") if t322 else None
        l322 = t322.count("Length:") if t322 else None
        print(f"LASTDISP len={e322 - 216322 if e322 else None} full={(t322)!r} pctd={p322} CMDcolon={c322} Lengthcolon={l322}")
        ck(e322 is not None and e322 - 216322 == 55 and t322 == RUN216322_FULL_EXPECT and p322 == 2 and c322 == 1 and l322 == 1,
           f"LastDisp@216322 FULL verbatim len=55 pctd={p322} CMD:={c322} Length:={l322} text={t322!r}")
        # ---- task3: LastDix@216161 FULL ----
        e161, t161 = by_start.get(216161, (None, None))
        p161 = t161.count("%d") if t161 else None
        d161 = t161.count("device%d") if t161 else None
        s161 = t161.count("SendPanelXMLSequence()") if t161 else None
        print(f"LASTDIX len={e161 - 216161 if e161 else None} full={(t161)!r} pctd={p161} device_pctd={d161} SendPanelXMLSequence_parens={s161}")
        ck(e161 is not None and e161 - 216161 == 53 and t161 == RUN216161_FULL_EXPECT and p161 == 1 and d161 == 1 and s161 == 1,
           f"LastDix@216161 FULL verbatim len=53 pctd={p161} device%d={d161} SendPanelXMLSequence()={s161} text={t161!r}")
        # ---- task4: Display run@213946 + inter-run gap ----
        e946, t946 = by_start.get(213946, (None, None))
        e875, t875 = by_start.get(213875, (None, None))
        prev_end = 213875 + (e875 - 213875) if e875 else None
        gap_next = 213946 - prev_end if prev_end is not None else None
        print(f"RUN213946 len={e946 - 213946 if e946 else None} head60={(t946[:60] if t946 else None)!r} full={(t946)!r} prev_end={prev_end} interrun_gap 213946-{prev_end}={gap_next}")
        ck(e946 is not None and e946 - 213946 == 53 and t946 == RUN213946_FULL_EXPECT and prev_end == 213944 and gap_next == 2,
           f"run@213946 verbatim len={e946 - 213946 if e946 else None} head60={(t946[:60] if t946 else None)!r} interrun_gap={gap_next}")
        # ---- task5: %d run census ----
        disp_pctd = [(s, t.count("%d")) for s, e, t in aruns0 if "DisplayDxe" in t and "%d" in t]
        dix_pctd = [(s, t.count("%d")) for s, e, t in aruns0 if "DixplayDxe" in t and "%d" in t]
        print(f"PCTDCENSUS Display_runs_with_pctd={len(disp_pctd)} runs={disp_pctd} total_pctd_occ={sum(c for _, c in disp_pctd)} | Dixplay_runs_with_pctd={len(dix_pctd)} runs={dix_pctd} total_pctd_occ={sum(c for _, c in dix_pctd)}")
        ck(len(disp_pctd) == 3 and len(dix_pctd) == 7 and disp_pctd == [(214001, 1), (214065, 1), (216322, 2)]
           and dix_pctd == [(215147, 1), (215185, 1), (215241, 1), (215290, 1), (215342, 1), (215399, 1), (216161, 1)],
           f"%d census verbatim Display_runs_pctd={len(disp_pctd)} Dixplay_runs_pctd={len(dix_pctd)} occ Disp={sum(c for _, c in disp_pctd)} Dix={sum(c for _, c in dix_pctd)}")
        # ---- task6 baseline: Display count ----
        disp_tot0 = sum(g[7] for g in sp0)
        print(f"FUZZ-BASELINE Display-total={disp_tot0} expect=15 gaps={len(sp0)} panels={len(xr0)}")
        ck(disp_tot0 == 15 and len(sp0) == 5, "fuzz baseline reproduces Display-count(15) verbatim")
        # ---- task6: fuzz Random(0xD37) region 213000-216500 ----
        SCRATCH.mkdir(parents=True, exist_ok=True)
        master = random.Random(0xD37)
        print(f"FUZZ-START Random(0xD37)=Random({0xD37}) cases=12 (cap12) per-case-timeout=2s wall<=45s region=213000-216500 scratch={SCRATCH}")
        violations, ok_cases, t0 = [], 0, time.monotonic()
        for idx in range(12):
            case_seed = master.getrandbits(32); crng = random.Random(case_seed)
            kind = ["flip1", "flipN", "trunc", "flip1"][idx % 4]
            mut = bytearray(pe); offsets, trunc_to = [], None
            if kind == "trunc":
                trunc_to = crng.randrange(213001, 216501); mut = mut[:trunc_to]; offsets = [trunc_to]
            else:
                nflip = 1 if kind == "flip1" else crng.randrange(2, 9)
                offsets = sorted(crng.sample(range(213000, 216500), nflip))
                for o in offsets: mut[o] = (mut[o] + crng.randrange(1, 256)) & 0xFF
            mut = bytes(mut)
            sp = SCRATCH / f"fuzz-{idx:02d}-DisplayDxePE.bin"; sp.write_bytes(mut)
            signal.setitimer(signal.ITIMER_REAL, 2.0)
            try:
                back = sp.read_bytes()
                f1, f2 = spell_census_of(back), spell_census_of(back)
                checks = {
                    "scratch_sha_stable": back == mut and sha(back) == sha(mut),
                    "rescan_stable": f1 == f2,
                    "panels_le_len100": len(f1[0]) <= len(back) // 100,
                    "gaps_within_len": all(0 <= g[2] <= g[3] <= len(back) for g in f1[1]),
                    "cover_le_size": all(0 <= g[5] <= g[4] for g in f1[1]),
                    "spell_le_cover": all(g[7] + g[9] <= g[5] for g in f1[1]),
                    "runs_le_aruns": all(len(g[8]) <= g[6] and len(g[10]) <= g[6] and g[11] <= len(g[8]) and g[12] <= len(g[10]) for g in f1[1]),
                    "starts_in_gap": all(g[2] <= s < g[3] for g in f1[1] for s in (g[8] + g[10])),
                }
                bad = [k for k, v in checks.items() if not v]
                if bad: violations.append(dict(case=idx, kind=kind, seed=case_seed, offsets=offsets, trunc_to=trunc_to, error=f"invariant:{bad}"))
                else: ok_cases += 1
                print(f"FUZZ-CASE idx={idx} kind={kind} seed={case_seed} offsets={offsets} trunc_to={trunc_to} mut_len={len(mut)} sha={sha(mut)} checks={checks} panels={len(f1[0])} gaps={len(f1[1])} disp={[g[7] for g in f1[1]]} dix={[g[9] for g in f1[1]]} status={'VIOLATION:' + str(bad) if bad else 'ok'}")
            except CaseTimeout:
                violations.append(dict(case=idx, kind=kind, seed=case_seed, offsets=offsets, trunc_to=trunc_to, error="HANG>2s FINDING"))
                print(f"FUZZ-CASE idx={idx} kind={kind} seed={case_seed} offsets={offsets} trunc_to={trunc_to} status=HANG-FINDING")
            except Exception as e:
                violations.append(dict(case=idx, kind=kind, seed=case_seed, offsets=offsets, trunc_to=trunc_to, error=f"EXCEPTION {type(e).__name__}: {e}"))
                print(f"FUZZ-CASE idx={idx} kind={kind} seed={case_seed} offsets={offsets} trunc_to={trunc_to} status=EXCEPTION-FINDING {type(e).__name__}: {e}")
            finally:
                signal.setitimer(signal.ITIMER_REAL, 0)
        elapsed = time.monotonic() - t0
        print(f"FUZZ-SUMMARY cases=12 ok={ok_cases} violations={len(violations)} records={violations} elapsed={elapsed:.3f}s budget<=45s master=Random(0xD37)")
        ck(elapsed <= 45.0, f"fuzz wall elapsed={elapsed:.3f}s <=45s")
        ck(violations == [], f"fuzz spell-extractor invariants no-crash/no-hang/bounded violations={violations}")
        ck(ok_cases == 12, f"fuzz ok cases={ok_cases}/12")
        ck(sha(IMG.read_bytes()) == IMG_SHA, "production FD17 img untouched by fuzz")
        # ---- seed ----
        if args.seed:
            soff = 213875
            orig = bytes(pe[soff:soff + 1])
            seeded = bytearray(pe); seeded[soff:soff + 1] = b"x"
            sp = SCRATCH / "seed-DisplayDxePE.bin"; sp.write_bytes(bytes(seeded))
            sxr, ssp = spell_census_of(sp.read_bytes())
            sdisp = sum(g[7] for g in ssp)
            print(f"SEED expectation-flip patched DisplayDxe 'D' @{soff} orig={orig!r}->b'x' in {sp}; seeded Display-total={sdisp} baseline=15 per_gap={[g[7] for g in ssp]}")
            ck(orig == b"D" and sdisp == 15, "seeded Display-total==baseline(15) expectation-flip (must FAIL; orig-anchor also asserted)")
            ck(sha(IMG.read_bytes()) == IMG_SHA, "production FD17 img untouched by seed")
        print(f"VERDICT={VERDICT}")
        print(f"IMG_SHA={IMG_SHA} DD_PE={DD_PE_SHA} DD_PE_LEN={len(pe)} PCTD_DISP_RUNS={len(disp_pctd)} PCTD_DIX_RUNS={len(dix_pctd)} GAPNEXT={gap_next} FUZZMASTER=Random(0xD37)")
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
