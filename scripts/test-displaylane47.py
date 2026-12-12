#!/usr/bin/env python3
"""DISPLAYLANE47 harness (stdlib only, read-only, nice -n 10, fuzz <=45s).

Run@217152 FULL + I2CDriver_Init/eStatus/DSI_Display_ClientWrite censuses.
Parser reuse basis (quoted): sha/ck/a8/find_all/embedded/fv_start/walk/
inner_of/pe_of verbatim-pattern from scripts/test-displaylane46.py:87-138
(itself based on scripts/test-displaylane45.py:86-137 <- lane44:84-135 <-
lane34:75-126 <- lane33:75-126 <- lane32:72-123 <- lane31:73-124 <-
lane30:75-126 <- lane29:73-124 <- lane28:86-137 <- lane27:92-143 <-
lane26:102-154 <- lane25:73-125 <- lane24:75-127 <- lane23:108-159 <-
lane22:87-138 <- lane21:76-127 <- lane20:73-124 <- lane19:91-142 <-
lane18:99-150 <- lane17:71-122 <- lane16:79-130 <- lane15:80-131 <-
lane14:73-124 <- lane13:76-127 <- lane12:114-165 <- lane11:63-114 <-
lane10:111-162 <- lane9:63-114 <- lane8:65-110 <- lane7:64-103 /
lane6:58-97 / test-fd2bin1.py:81-131: Android boot header v1
kernel@gzip2048, BootShim 464B + FD, LZMA FORMAT_ALONE FV_IMAGE
9E21FD93-... decompress, FFS walk base 8, UI name section 0x15, PE32
section 0x10). Gap/run basis (quoted): a_runs/xml_runs_of/gap_runs_of/
gap_census_of/spell_census_of/occ_offsets_of from
scripts/test-displaylane46.py:139-199 (gap slice A-runs>=8 lane24/29/30
method; spell lane33/34; %d census lane37).
Fuzz reuse basis (quoted): CaseTimeout + signal.setitimer per-case <=2s
pattern from scripts/test-displaylane46.py:82-85,263-311 (Random(0xD46)
lane46; here Random(0xD47), region 217100-217300).
Task2 method: gap0 run @217152 lookup; prev Display run = last disp_runs0
offset <217152; gap = 217152-prevEnd.
Task3/4/5 method: gap0 A-runs>=8 containing needle CS (lane34 method);
run-count + offsets; occ = sum str.count.
--seed expectation-flip: patch scratch 'I' byte at 215241+find('I2CDriver_Init')
to 'x', assert seeded I2C occ==baseline(2) -> FAIL rc1 (actual 1).
Scratch tmp/phase-displaylane47/ self-cleaned + verified absent every run.
"""
import argparse, hashlib, lzma, random, re, shutil, signal, struct, sys, time, uuid, zlib
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-displaylane47"
IMG = ROOT / "out/Mu-hakios-fd17.img"

IMG_SHA = "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56"
FD_SHA = "1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c"
INNER_SHA = "060d51b06c20b12bed205ba3976d169ab075401fdbfc6031da4d8016b21bcfbc"
DD_GUID, DD_TYPE, DD_FFS, DD_PE_LEN = "4138022F-06C7-4F79-9C94-7E33B511A4E7", 0x07, 323770, 323584
DD_PE_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
VERDICT = "DISPLAYLANE47-DD323584B-D4C6D9B0-DCWRITE2-ESTAT1"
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
RUN214001_FULL_EXPECT = 'DisplayDxe: PmicGpioProtocol fialed to set gpio LOW ! err = %d'
RUN214065_FULL_EXPECT = 'DisplayDxe: PmicGpioProtocol fialed to set gpio HIGH ! err = %d '
RUN214558_FULL_EXPECT = 'DisplayDxe: Failed to initialize handle for External (HDMI) display NPA node.'
RUN214928_FULL_EXPECT = 'DisplayDxe: Failed to send max return size packet!'
RUN214980_FULL_EXPECT = 'DisplayDxe: DSIDriver_Write: pPanelConfig is NULL!'
RUN215622_FULL_EXPECT = 'DisplayDxe: Failed to send I2C command '
RUN215032_FULL_EXPECT = 'DisplayDxe: DSIDriver_Write: DSI_Display_ClientWrite failed! DSI Status: 0x%x'
RUN217384_FULL_EXPECT = 'DSIDriver: DSI Write command is too long for FIFO (Use DMA backed packets).'
RUN215241_FULL_EXPECT = 'DixplayDxe: I2CDriver_Init() failed eStatus=%d '
RUN217152_FULL_EXPECT = 'DSI_Display_ClientWrite %d, Do not use DSI. return!'
RUN214829_FULL_EXPECT = 'DisplayDxe: NULL Handle for HDMI NPA node.'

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
        print(f"PE-EXTRACT DisplayDxe guid={r['guid']} type={hex(r['type'])} FFS={r['size']} row_inner_off={r['off']} PElen={len(pe)} PEsha={sha(pe)} PEinneroff={pe_off} MATCH-lane46={match} drift=MATCH-no-drift")
        ck(match, f"DisplayDxe PE len=323584 sha={DD_PE_SHA} vs lane46 MATCH={match} (drift headline)")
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
           f"covers/spelling-offsets drift-check covers={covers0} dix_n={len(dix_runs0)} disp_n={len(disp_runs0)} (headline on mismatch vs lane34/46)")
        # ---- task2: run@217152 FULL + prev-Display gap ----
        aruns0, _, _ = gap_runs_of(pe, gaps0[0][2], gaps0[0][3])
        by_start = {s: (e, t) for s, e, t in aruns0}
        e152, t152 = by_start.get(217152, (None, None))
        cw152 = t152.count("ClientWrite") if t152 else None
        prev_disp = max([s for s in disp_runs0 if s < 217152], default=None)
        e_prev, t_prev = by_start.get(prev_disp, (None, None)) if prev_disp else (None, None)
        len_prev = e_prev - prev_disp if e_prev and prev_disp else None
        gap_prev = 217152 - e_prev if e_prev else None
        print(f"RUN217152 len={e152 - 217152 if e152 else None} full={(t152)!r} ClientWrite={cw152} prev_disp={prev_disp} prev_len={len_prev} prev_end={e_prev} gap_prevdisp 217152-{e_prev}={gap_prev}")
        ck(e152 is not None and e152 - 217152 == 51 and t152 == RUN217152_FULL_EXPECT and cw152 == 1 and prev_disp == 216322 and len_prev == 55 and e_prev == 216377 and gap_prev == 775,
           f"run@217152 FULL verbatim len={e152 - 217152 if e152 else None} ClientWrite={cw152} prev_disp={prev_disp} gap_prevdisp={gap_prev} text={t152!r}")
        # ---- task3: I2CDriver_Init census ----
        i2ci_hits = [(s, t.count("I2CDriver_Init")) for s, e, t in aruns0 if "I2CDriver_Init" in t]
        print(f"I2CDRIVERINITCENSUS runs={i2ci_hits} run_count={len(i2ci_hits)} occ={sum(c for _, c in i2ci_hits)} membership_215241={215241 in [s for s, _ in i2ci_hits]} offsets={[s for s, _ in i2ci_hits]}")
        ck(i2ci_hits == [(215241, 1)],
           f"I2CDriver_Init census verbatim runs={len(i2ci_hits)} offsets={[s for s,_ in i2ci_hits]} occ={sum(c for _,c in i2ci_hits)} membership215241=True")
        # ---- task4: eStatus=%d + eStatus censuses ----
        epd_hits = [(s, t.count("eStatus=%d")) for s, e, t in aruns0 if "eStatus=%d" in t]
        ep_hits = [(s, t.count("eStatus")) for s, e, t in aruns0 if "eStatus" in t]
        print(f"ESTATUSPCTD runs={epd_hits} run_count={len(epd_hits)} occ={sum(c for _, c in epd_hits)}")
        print(f"ESTATUSCENSUS runs={ep_hits} run_count={len(ep_hits)} occ={sum(c for _, c in ep_hits)}")
        ck(epd_hits == [(215241, 1)] and ep_hits == [(215241, 1)],
           f"eStatus censuses verbatim eStatus_pctd_runs={len(epd_hits)} eStatus_runs={len(ep_hits)} offsets={[s for s,_ in ep_hits]}")
        # ---- task5: DSI_Display_ClientWrite census ----
        dcw_hits = [(s, t.count("DSI_Display_ClientWrite")) for s, e, t in aruns0 if "DSI_Display_ClientWrite" in t]
        print(f"DCWCENSUS runs={dcw_hits} run_count={len(dcw_hits)} occ={sum(c for _, c in dcw_hits)} membership_215032={215032 in [s for s, _ in dcw_hits]} offsets={[s for s, _ in dcw_hits]}")
        ck(dcw_hits == [(215032, 1), (217152, 1)],
           f"DSI_Display_ClientWrite census verbatim runs={len(dcw_hits)} offsets={[s for s,_ in dcw_hits]} occ={sum(c for _,c in dcw_hits)} membership215032=True")
        # ---- task6 baseline: I2C run count ----
        i2c_hits = [(s, t.count("I2C")) for s, e, t in aruns0 if "I2C" in t]
        print(f"FUZZ-BASELINE I2C-run-count={len(i2c_hits)} expect=2 runs={i2c_hits} gaps={len(sp0)} panels={len(xr0)}")
        ck(len(i2c_hits) == 2 and len(sp0) == 5, "fuzz baseline reproduces I2C-run-count(2) verbatim")
        # ---- task6: fuzz Random(0xD47) region 217100-217300 ----
        SCRATCH.mkdir(parents=True, exist_ok=True)
        master = random.Random(0xD47)
        print(f"FUZZ-START Random(0xD47)=Random({0xD47}) cases=12 (cap12) per-case-timeout=2s wall<=45s region=217100-217300 scratch={SCRATCH}")
        violations, ok_cases, t0 = [], 0, time.monotonic()
        for idx in range(12):
            case_seed = master.getrandbits(32); crng = random.Random(case_seed)
            kind = ["flip1", "flipN", "trunc", "flip1"][idx % 4]
            mut = bytearray(pe); offsets, trunc_to = [], None
            if kind == "trunc":
                trunc_to = crng.randrange(217101, 217301); mut = mut[:trunc_to]; offsets = [trunc_to]
            else:
                nflip = 1 if kind == "flip1" else crng.randrange(2, 9)
                offsets = sorted(crng.sample(range(217100, 217300), nflip))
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
        print(f"FUZZ-SUMMARY cases=12 ok={ok_cases} violations={len(violations)} records={violations} elapsed={elapsed:.3f}s budget<=45s master=Random(0xD47)")
        ck(elapsed <= 45.0, f"fuzz wall elapsed={elapsed:.3f}s <=45s")
        ck(violations == [], f"fuzz spell-extractor invariants no-crash/no-hang/bounded violations={violations}")
        ck(ok_cases == 12, f"fuzz ok cases={ok_cases}/12")
        ck(sha(IMG.read_bytes()) == IMG_SHA, "production FD17 img untouched by fuzz")
        # ---- seed ----
        if args.seed:
            t241 = by_start.get(215241, (None, None))[1]
            soff = 215241 + t241.find("I2CDriver_Init")
            orig = bytes(pe[soff:soff + 1])
            seeded = bytearray(pe); seeded[soff:soff + 1] = b"x"
            sp = SCRATCH / "seed-DisplayDxePE.bin"; sp.write_bytes(bytes(seeded))
            socc = occ_offsets_of(sp.read_bytes(), "I2C")
            print(f"SEED expectation-flip patched I2CDriver_Init 'I' @{soff} orig={orig!r}->b'x' in {sp}; seeded I2C-occ={len(socc)} occ_offsets={socc} baseline=2")
            ck(orig == b"I" and len(socc) == 2, "seeded I2C-occ==baseline(2) expectation-flip (must FAIL; orig-anchor also asserted)")
            ck(sha(IMG.read_bytes()) == IMG_SHA, "production FD17 img untouched by seed")
        print(f"VERDICT={VERDICT}")
        print(f"IMG_SHA={IMG_SHA} DD_PE={DD_PE_SHA} DD_PE_LEN={len(pe)} I2CINIT={len(i2ci_hits)} EPDRUNS={len(epd_hits)} DCWRUNS={len(dcw_hits)} PREVDISP={prev_disp} FUZZMASTER=Random(0xD47)")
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
