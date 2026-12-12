#!/usr/bin/env python3
"""DISPLAYLANE24 harness (stdlib only, read-only, nice -n 10, fuzz <=45s).

PE region between AMB667UM06 run end and AMS667UK01 run start (gap runs).
Parser reuse basis (quoted): sha/ck/a8/find_all/embedded/fv_start/walk/
inner_of/pe_of verbatim-pattern from scripts/test-displaylane23.py:108-159
(itself based on scripts/test-displaylane22.py:87-138 <- lane21:76-127 <-
lane20:73-124 <- lane19:91-142 <- lane18:99-150 <- lane17:71-122 <-
lane16:79-130 <- lane15:80-131 <- lane14:73-124 <- lane13:76-127 <-
lane12:114-165 <- lane11:63-114 <- lane10:111-162 <- lane9:63-114 <-
lane8:65-110 <- lane7:64-103 / lane6:58-97 / test-fd2bin1.py:81-131:
Android boot header v1 kernel@gzip2048, BootShim 464B + FD, LZMA
FORMAT_ALONE FV_IMAGE 9E21FD93-... decompress, FFS walk base 8, UI name
section 0x15, PE32 section 0x10). Run/panel basis (quoted):
extract_hits/panels_of/a_runs/amb_runtext from
scripts/test-displaylane23.py:160-224 (maximal A-runs >=4 printable;
XML panel run = maximal A-run >=500 chars containing <?xml, name via
<PanelName>; runstart/runend are maximal-run boundaries, distinct from
lane16 match offsets). Fuzz reuse basis (quoted): CaseTimeout +
signal.setitimer per-case <=2s pattern from
scripts/test-displaylane23.py:103-106,293-338 (Random(0xD23) lane23;
here Random(0xD24)).
Task2 method: gap = PE bytes slice [AMBend, AMS667runstart); A-runs =
[\\x20-\\x7e]{8,} on slice; U-runs = [\\x20-\\x7e]{4,} on slice
utf-16-le(errors=ignore) decode (U offset=gapstart+charidx*2);
zero-count = slice.count(0).
--seed expectation-flip: patch scratch AMS667 '<?xml' '<' byte at
235034 to 'x', assert seeded AMB->AMS667 gap-size==baseline(2660)
-> must FAIL rc1 (AMS667 XML run no longer detected).
Scratch tmp/phase-displaylane24/ self-cleaned + verified absent every run.
"""
import argparse, hashlib, lzma, random, re, shutil, signal, struct, sys, time, uuid, zlib
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-displaylane24"
IMG = ROOT / "out/Mu-hakios-fd17.img"

IMG_SHA = "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56"
FD_SHA = "1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c"
INNER_SHA = "060d51b06c20b12bed205ba3976d169ab075401fdbfc6031da4d8016b21bcfbc"
DD_GUID, DD_TYPE, DD_FFS, DD_PE_LEN = "4138022F-06C7-4F79-9C94-7E33B511A4E7", 0x07, 323770, 323584
DD_PE_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
VERDICT = "DISPLAYLANE24-DD323584B-D4C6D9B0-ABGAP2660-ZERO41-MIN2555-MAX10609"
FV_GUID = uuid.UUID("9E21FD93-9C72-4C15-8C4B-E77F1DB2D792")
fails = []

RUNRE = re.compile(r"[0-9]{3,4}[xX][0-9]{3,4}")
ARE4 = re.compile(rb"[\x20-\x7e]{4,}")
URE3 = re.compile(r"[\x20-\x7e]{3,}")
PANELRE = re.compile(r"<PanelName>([^<]*)</PanelName>")
ARE8 = re.compile(rb"[\x20-\x7e]{8,}")
URE4 = re.compile(r"[\x20-\x7e]{4,}")
AMB_START_EXPECT, AMS_START_EXPECT = 230033, 235034
AMB_END_EXPECT = 232374
MAIN_GAP_EXPECT = (232374, 235034, 2660, 41)  # start,end,size,zero-count
MAIN_GAP_ARUNS_EXPECT, MAIN_GAP_URUNS_EXPECT = 32, 0
# (name,start,end) by offset order
XML_RUNS_EXPECT = [(211892, 213851, "VirtioDSI"), (224460, 226558, "AMS622MR01"),
    (230033, 232374, "AMB667UM06"), (235034, 237375, "AMS667UK01"),
    (239958, 242299, "AMS646UJ01"), (244854, 247193, "AMS670TA01")]
# (from,to,gapstart,gapend,size,zero)
GAPS_EXPECT = [("VirtioDSI", "AMS622MR01", 213851, 224460, 10609, 5598),
    ("AMS622MR01", "AMB667UM06", 226558, 230033, 3475, 55),
    ("AMB667UM06", "AMS667UK01", 232374, 235034, 2660, 41),
    ("AMS667UK01", "AMS646UJ01", 237375, 239958, 2583, 48),
    ("AMS646UJ01", "AMS670TA01", 242299, 244854, 2555, 27)]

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
        name, secs, q = "", [], p + 4
        q = p + 24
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
    """Hits: (scan, matchoff, runstart, form, runlen, runtext) sorted by matchoff (lane23 basis)."""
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
def gap_census_of(blob):
    """(xmlruns tuple, gaps tuple (n1,n2,gstart,gend,size,zero))."""
    xr = xml_runs_of(blob)
    gaps = []
    for (s1, e1, n1), (s2, e2, n2) in zip(xr, xr[1:]):
        if e1 <= s2 <= len(blob):
            gaps.append((n1, n2, e1, s2, s2 - e1, blob[e1:s2].count(0)))
    return tuple(xr), tuple(gaps)
def gap_runs_of(blob, a, b):
    gap = blob[a:b]
    aruns = [(a + mm.start(), a + mm.end(), mm.group().decode("ascii")) for mm in ARE8.finditer(gap)]
    ut = gap.decode("utf-16-le", "ignore")
    uruns = [(a + mm.start() * 2, a + mm.end() * 2, mm.group()) for mm in URE4.finditer(ut)]
    return aruns, uruns, gap.count(0)

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true"); args = ap.parse_args()
    try:
        ck(IMG.exists(), f"exists {IMG}")
        if fails: raise SystemExit(2)
        signal.signal(signal.SIGALRM, _alarm)
        # ---- task1: img + PE + runstart drift ----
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
        print(f"PE-EXTRACT DisplayDxe guid={r['guid']} type={hex(r['type'])} FFS={r['size']} row_inner_off={r['off']} PElen={len(pe)} PEsha={sha(pe)} PEinneroff={pe_off} MATCH-lane23={match} drift=MATCH-no-drift")
        ck(match, f"DisplayDxe PE len=323584 sha={DD_PE_SHA} vs lane23 MATCH={match} (drift headline)")
        xr = xml_runs_of(pe)
        byname = {n: (s, e) for s, e, n in xr}
        amb_s, amb_e = byname["AMB667UM06"]; ams_s, ams_e = byname["AMS667UK01"]
        print(f"DRIFT AMB runstart={amb_s} expect={AMB_START_EXPECT} ok={amb_s == AMB_START_EXPECT} AMS667UK01 runstart={ams_s} expect={AMS_START_EXPECT} ok={ams_s == AMS_START_EXPECT} AMB runend(exclusive)={amb_e} expect={AMB_END_EXPECT} ok={amb_e == AMB_END_EXPECT} (runstart!=lane16 match-offset AMB230157 stated)")
        ck(amb_s == AMB_START_EXPECT and ams_s == AMS_START_EXPECT and amb_e == AMB_END_EXPECT and xr == XML_RUNS_EXPECT,
           f"runstart drift-check AMB={amb_s} AMS667={ams_s} AMBend={amb_e} xr={xr} (headline on mismatch)")
        # ---- task2: main gap detail ----
        a, b = amb_e, ams_s
        gap_size = b - a
        aruns, uruns, zero_n = gap_runs_of(pe, a, b)
        print(f"MAINGAP region=[{a},{b}) size={gap_size} arithmetic {b}-{a}={gap_size} zero_count={zero_n} all_zero={zero_n == gap_size} A-runs>=8 count={len(aruns)} U-runs>=4 count={len(uruns)}")
        for s, e, txt in aruns[:10]:
            print(f"GAPRUN-A start={s} end={e} len={e - s} text={txt!r}")
        for s, e, txt in uruns[:10]:
            print(f"GAPRUN-U start={s} end={e} len={e - s} text={txt!r}")
        ck((a, b, gap_size, zero_n) == MAIN_GAP_EXPECT and len(aruns) == MAIN_GAP_ARUNS_EXPECT and len(uruns) == MAIN_GAP_URUNS_EXPECT
           and aruns[0][2] == " </DSIControllerMapping>" and aruns[0][0] == 232380,
           f"main gap verbatim size={gap_size} zero={zero_n} A={len(aruns)} U={len(uruns)} firstA={aruns[0] if aruns else None}")
        # ---- task3: boundary runs ----
        allruns = a_runs(pe)
        prev = [(s, e) for s, e, _ in allruns if e <= amb_e]
        last_prev = max(prev, key=lambda x: x[1]) if prev else None
        nxt = [(s, e) for s, e, _ in allruns if s >= ams_s]
        first_next = min(nxt, key=lambda x: x[0]) if nxt else None
        print(f"BOUNDARY last-A-run-ending<=AMBend {last_prev} equals-AMB-run={last_prev == (amb_s, amb_e)} end==AMBend={last_prev[1] == amb_e if last_prev else None} first-A-run-at/after-AMSstart {first_next} diff={first_next[0] - ams_s if first_next else None}")
        ck(last_prev == (amb_s, amb_e) and first_next == (ams_s, ams_e) and first_next[0] - ams_s == 0,
           f"boundary runs verbatim last={last_prev} first={first_next} diff0={first_next[0] - ams_s if first_next else None}")
        # ---- task4: all inter-panel gaps ----
        _, gaps = gap_census_of(pe)
        for n1, n2, gs, ge, size, zc in gaps:
            print(f"INTERGAP {n1}->{n2} [{gs},{ge}) size={size} zero={zc}")
        sizes = [g[4] for g in gaps]
        print(f"INTERGAP-SUMMARY sizes={sizes} min={min(sizes) if sizes else None} max={max(sizes) if sizes else None} expect={GAPS_EXPECT}")
        ck(list(gaps) == GAPS_EXPECT and min(sizes) == 2555 and max(sizes) == 10609,
           f"all gaps verbatim gaps={list(gaps)} min={min(sizes) if sizes else None} max={max(sizes) if sizes else None}")
        # ---- task5 baseline: AMB->AMS667 gap size ----
        base_xr, base_gaps = gap_census_of(pe)
        b_gap = next((g[4] for g in base_gaps if g[0] == "AMB667UM06" and g[1] == "AMS667UK01"), None)
        print(f"FUZZ-BASELINE AMB->AMS667UK01 gap-size={b_gap} expect={MAIN_GAP_EXPECT[2]} panels={len(base_xr)}")
        ck(b_gap == MAIN_GAP_EXPECT[2] and len(base_xr) == 6, "fuzz baseline reproduces AMB->AMS667 gap size(2660) verbatim")
        # ---- task5: fuzz Random(0xD24) region 230000-250000 ----
        SCRATCH.mkdir(parents=True, exist_ok=True)
        master = random.Random(0xD24)
        print(f"FUZZ-START Random(0xD24)=Random({0xD24}) cases=12 (cap12) per-case-timeout=2s wall<=45s region=230000-250000 scratch={SCRATCH}")
        violations, ok_cases, t0 = [], 0, time.monotonic()
        for idx in range(12):
            case_seed = master.getrandbits(32); crng = random.Random(case_seed)
            kind = ["flip1", "flipN", "trunc", "flip1"][idx % 4]
            mut = bytearray(pe); offsets, trunc_to = [], None
            if kind == "trunc":
                trunc_to = crng.randrange(230001, 250001); mut = mut[:trunc_to]; offsets = [trunc_to]
            else:
                nflip = 1 if kind == "flip1" else crng.randrange(2, 9)
                offsets = sorted(crng.sample(range(230000, 250000), nflip))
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
                }
                bad = [k for k, v in checks.items() if not v]
                if bad: violations.append(dict(case=idx, kind=kind, seed=case_seed, offsets=offsets, trunc_to=trunc_to, error=f"invariant:{bad}"))
                else: ok_cases += 1
                print(f"FUZZ-CASE idx={idx} kind={kind} seed={case_seed} offsets={offsets} trunc_to={trunc_to} mut_len={len(mut)} sha={sha(mut)} checks={checks} panels={len(f1[0])} names={[n for _, _, n in f1[0]]} status={'VIOLATION:' + str(bad) if bad else 'ok'}")
            except CaseTimeout:
                violations.append(dict(case=idx, kind=kind, seed=case_seed, offsets=offsets, trunc_to=trunc_to, error="HANG>2s FINDING"))
                print(f"FUZZ-CASE idx={idx} kind={kind} seed={case_seed} offsets={offsets} trunc_to={trunc_to} status=HANG-FINDING")
            except Exception as e:
                violations.append(dict(case=idx, kind=kind, seed=case_seed, offsets=offsets, trunc_to=trunc_to, error=f"EXCEPTION {type(e).__name__}: {e}"))
                print(f"FUZZ-CASE idx={idx} kind={kind} seed={case_seed} offsets={offsets} trunc_to={trunc_to} status=EXCEPTION-FINDING {type(e).__name__}: {e}")
            finally:
                signal.setitimer(signal.ITIMER_REAL, 0)
        elapsed = time.monotonic() - t0
        print(f"FUZZ-SUMMARY cases=12 ok={ok_cases} violations={len(violations)} records={violations} elapsed={elapsed:.3f}s budget<=45s master=Random(0xD24)")
        ck(elapsed <= 45.0, f"fuzz wall elapsed={elapsed:.3f}s <=45s")
        ck(violations == [], f"fuzz gap-extractor invariants no-crash/no-hang/bounded violations={violations}")
        ck(ok_cases == 12, f"fuzz ok cases={ok_cases}/12")
        ck(sha(IMG.read_bytes()) == IMG_SHA, "production FD17 img untouched by fuzz")
        # ---- seed ----
        if args.seed:
            soff = AMS_START_EXPECT
            orig = bytes(pe[soff:soff + 1])
            seeded = bytearray(pe); seeded[soff:soff + 1] = b"x"
            sp = SCRATCH / "seed-DisplayDxePE.bin"; sp.write_bytes(bytes(seeded))
            sxr, sgaps = gap_census_of(sp.read_bytes())
            sgap = next((g for g in sgaps if g[0] == "AMB667UM06" and g[1] == "AMS667UK01"), None)
            ssize = sgap[4] if sgap else None
            print(f"SEED expectation-flip patched AMS667 '<?xml' '<' @{soff} orig={orig!r}->b'x' in {sp}; seeded AMB->AMS667 gap={sgap} size={ssize} baseline={MAIN_GAP_EXPECT[2]} seeded_panels={[n for _, _, n in sxr]}")
            ck(orig == b"<" and ssize == MAIN_GAP_EXPECT[2], "seeded AMB->AMS667 gap-size==baseline(2660) expectation-flip (must FAIL; orig-anchor also asserted)")
            ck(sha(IMG.read_bytes()) == IMG_SHA, "production FD17 img untouched by seed")
        print(f"VERDICT={VERDICT}")
        print(f"IMG_SHA={IMG_SHA} DD_PE={DD_PE_SHA} DD_PE_LEN={len(pe)} AMB_END={amb_e} GAP={gap_size} GAPS={sizes} FUZZMASTER=Random(0xD24)")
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
