#!/usr/bin/env python3
"""DISPLAYLANE21 harness (stdlib only, read-only, nice -n 10, fuzz <=45s).

AMB667UM06 vs AMS667UK01 FULL tag-value diff (panel runs in DisplayDxe PE).
Parser reuse basis (quoted): sha/ck/a8/find_all/embedded/fv_start/walk/
inner_of/pe_of verbatim-pattern from scripts/test-displaylane20.py:73-124
(itself based on scripts/test-displaylane19.py:91-142 <- lane18:99-150 <-
lane17:71-122 <- lane16:79-130 <- lane15:80-131 <- lane14:73-124 <-
lane13:76-127 <- lane12:114-165 <- lane11:63-114 <- lane10:111-162 <-
lane9:63-114 <- lane8:65-110 <- lane7:64-103 / lane6:58-97 /
test-fd2bin1.py:81-131: Android boot header v1 kernel@gzip2048, BootShim
464B + FD, LZMA FORMAT_ALONE FV_IMAGE 9E21FD93-... decompress, FFS walk
base 8, UI name section 0x15, PE32 section 0x10). Panel/run reuse basis
(quoted): extract_hits/panels_of/a_runs/table_of from
scripts/test-displaylane20.py:125-154. Fuzz reuse basis (quoted):
CaseTimeout + signal.setitimer per-case <=2s pattern from
scripts/test-displaylane20.py:68-71,230-274 (Random(0xD20) in lane20;
here Random(0xD21)).
Task2 method (as tasked): tag->value map via regex
<([A-Za-z][A-Za-z0-9]*)>([^<]*)</ findall on run text, dict last-wins
(no dup tags baseline), values verbatim captured text. LIMIT (plain):
attr-bearing tags (e.g. <HorizontalActive units=...>, <DSIBitClock-
Frequency units=...>) and self-closing/Group tags are MISSED by this
regex; lane18 opening-tag census (TAGRE <([A-Za-z][A-Za-z0-9]*)) on same
runs gives distinct40/panel as cross-check, logged not substituted.
Task4 method: numeric iff stripped value matches ^-?[0-9]+$; a differing
tag is non-numeric-diff iff AMB or AMS667 value is non-numeric.
--seed expectation-flip: patch scratch AMB '<BorderColor>' '<' byte to
'x', assert seeded AMB distinct-tag count==baseline(11) -> must FAIL rc1.
Scratch tmp/phase-displaylane21/ self-cleaned + verified absent every run.
"""
import argparse, hashlib, lzma, random, re, shutil, signal, struct, sys, time, uuid, zlib
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-displaylane21"
IMG = ROOT / "out/Mu-hakios-fd17.img"

IMG_SHA = "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56"
FD_SHA = "1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c"
INNER_SHA = "060d51b06c20b12bed205ba3976d169ab075401fdbfc6031da4d8016b21bcfbc"
DD_GUID, DD_TYPE, DD_FFS, DD_PE_LEN = "4138022F-06C7-4F79-9C94-7E33B511A4E7", 0x07, 323770, 323584
DD_PE_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
VERDICT = "DISPLAYLANE21-DD323584B-D4C6D9B0-VALRE11-DIFF1PANELNAME"
FV_GUID = uuid.UUID("9E21FD93-9C72-4C15-8C4B-E77F1DB2D792")
fails = []

RUNRE = re.compile(r"[0-9]{3,4}[xX][0-9]{3,4}")
ARE4 = re.compile(rb"[\x20-\x7e]{4,}")
URE3 = re.compile(r"[\x20-\x7e]{3,}")
PANELRE = re.compile(r"<PanelName>([^<]*)</PanelName>")
VALRE = re.compile(r"<([A-Za-z][A-Za-z0-9]*)>([^<]*)</")
TAGRE = re.compile(r"<([A-Za-z][A-Za-z0-9]*)")
NUMRE = re.compile(r"^-?[0-9]+$")
PANEL_EXPECT = [(211934, "VirtioDSI"), (224498, "AMS622MR01"), (230071, "AMB667UM06"),
                (235072, "AMS667UK01"), (239996, "AMS646UJ01"), (244892, "AMS670TA01")]
RUN_OFFSETS_EXPECT = {"AMB667UM06": 230033, "AMS667UK01": 235034}
AMB_MAP_EXPECT = {"PanelName": "AMB667UM06", "PanelDescription": "LSI Single DSI Command Mode Panel (1080x2400 24bpp)",
    "InvertDataPolarity": "False", "InvertVsyncPolairty": "False", "InvertHsyncPolarity": "False",
    "BorderColor": "0x0", "DSIRefreshRate": "0x3C0000", "DSITECheckEnable": "True",
    "DSITEUsingDedicatedTEPin": "True", "DSITEvSyncStartPos": "2400", "DSITEvSyncInitVal": "2400"}
AMS_MAP_EXPECT = dict(AMB_MAP_EXPECT, PanelName="AMS667UK01")
AMB_DISTINCT_BASELINE = 11
IDENTICAL_EXPECT = ["BorderColor", "DSIRefreshRate", "DSITECheckEnable", "DSITEUsingDedicatedTEPin",
    "DSITEvSyncInitVal", "DSITEvSyncStartPos", "InvertDataPolarity", "InvertHsyncPolarity",
    "InvertVsyncPolairty", "PanelDescription"]
DIFF_EXPECT = [("PanelName", "AMB667UM06", "AMS667UK01")]
NONNUM_DIFF_EXPECT = DIFF_EXPECT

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
    """Hits: (scan, matchoff, runstart, form, runlen, runtext) sorted by matchoff (lane20 basis)."""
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
def tagmaps_of(blob):
    """Per XML run: (runstart, panelname|None, {tag:value} tasked-VALRE map, occ_count)."""
    out = []
    for s, e, t in a_runs(blob):
        if e - s >= 500 and "<?xml" in t:
            pm = PANELRE.search(t)
            pairs = VALRE.findall(t)
            out.append((s, pm.group(1) if pm else None, dict(pairs), len(pairs)))
    return out
def tagcensus_of(text):
    occ = TAGRE.findall(text)
    return len(occ), sorted(set(occ))

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true"); args = ap.parse_args()
    try:
        ck(IMG.exists(), f"exists {IMG}")
        if fails: raise SystemExit(2)
        signal.signal(signal.SIGALRM, _alarm)
        # ---- task1: img + PE + AMB/AMS667 offset drift ----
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
        print(f"PE-EXTRACT DisplayDxe guid={r['guid']} type={hex(r['type'])} FFS={r['size']} row_inner_off={r['off']} PElen={len(pe)} PEsha={sha(pe)} PEinneroff={pe_off} MATCH-lane20={match} drift=MATCH-no-drift")
        ck(match, f"DisplayDxe PE len=323584 sha={DD_PE_SHA} vs lane20 MATCH={match} (drift headline)")
        maps = tagmaps_of(pe)
        byname = {name: (s, mp, occ) for s, name, mp, occ in maps}
        amb_off_ok = byname["AMB667UM06"][0] == RUN_OFFSETS_EXPECT["AMB667UM06"]
        ams_off_ok = byname["AMS667UK01"][0] == RUN_OFFSETS_EXPECT["AMS667UK01"]
        offs0, vals0 = panels_of(pe)
        print(f"DRIFT AMB runstart={byname['AMB667UM06'][0]} expect={RUN_OFFSETS_EXPECT['AMB667UM06']} ok={amb_off_ok} AMS667UK01 runstart={byname['AMS667UK01'][0]} expect={RUN_OFFSETS_EXPECT['AMS667UK01']} ok={ams_off_ok} PanelName-eq-lane17={vals0 == PANEL_EXPECT}")
        ck(amb_off_ok and ams_off_ok and vals0 == PANEL_EXPECT,
           "AMB/AMS667 run offsets vs lane17/19 drift-check (headline on mismatch)")
        # ---- task2: tasked-VALRE extraction + TAGRE cross-check ----
        print(f"VALRE-METHOD regex={VALRE.pattern} dict-last-wins values-verbatim LIMIT attr/self-closing/Group tags missed by design")
        amb_map, ams_map = byname["AMB667UM06"][1], byname["AMS667UK01"][1]
        for nm, (s, mp, occ) in (("AMB667UM06", byname["AMB667UM06"]), ("AMS667UK01", byname["AMS667UK01"])):
            print(f"TAGMAP panel={nm} runstart={s} occ={occ} distinct={len(mp)} tags_sorted={sorted(mp)}")
        print(f"DRIFT-HEADLINE AMB tasked-VALRE distinct={len(amb_map)} != lane18 TAGRE distinct40 (method-limit attr-blind; PE sha MATCH above = no PE drift)")
        ck(amb_map == AMB_MAP_EXPECT and ams_map == AMS_MAP_EXPECT and byname["AMB667UM06"][2] == 11 and byname["AMS667UK01"][2] == 11,
           f"tasked-VALRE maps verbatim AMB={amb_map} AMS667={ams_map}")
        runs_by_name = {}
        for s, e, t in a_runs(pe):
            if e - s >= 500 and "<?xml" in t:
                pm = PANELRE.search(t)
                if pm: runs_by_name[pm.group(1)] = t
        for nm in ("AMB667UM06", "AMS667UK01"):
            occ_c, distinct_c = tagcensus_of(runs_by_name[nm])
            missed = sorted(set(distinct_c) - set(byname[nm][1]))
            print(f"TAGRE-XCHECK panel={nm} opening-tag occ={occ_c} distinct={len(distinct_c)} missed-by-VALRE count={len(missed)} first10={missed[:10]}")
            ck(occ_c == 42 and len(distinct_c) == 40, f"TAGRE cross-check {nm} occ={occ_c} distinct={len(distinct_c)} expect 42/40 (lane18 basis)")
        # ---- task3: diff table ----
        both = sorted(set(amb_map) & set(ams_map))
        diff = [(tg, amb_map[tg], ams_map[tg]) for tg in both if amb_map[tg] != ams_map[tg]]
        identical = [tg for tg in both if amb_map[tg] == ams_map[tg]]
        only_amb = sorted(set(amb_map) - set(ams_map))
        only_ams = sorted(set(ams_map) - set(amb_map))
        for tg, av, sv in diff:
            print(f"FULLDIFF tag={tg} AMB={av!r} AMS667UK01={sv!r}")
        print(f"FULLDIFF-TOTAL both={len(both)} differing_count={len(diff)} differing={diff} identical_count={len(identical)} identical={identical}")
        print(f"ONLYIN only_AMB={only_amb[:10]} (count={len(only_amb)}) only_AMS667UK01={only_ams[:10]} (count={len(only_ams)})")
        ck(diff == DIFF_EXPECT and identical == IDENTICAL_EXPECT and only_amb == [] and only_ams == [],
           f"full diff verbatim diff={diff} identical={identical} onlyAMB={only_amb} onlyAMS={only_ams}")
        # ---- task4: non-numeric differing subset ----
        def is_num(v): return bool(NUMRE.match(v.strip()))
        nonnum = [(tg, av, sv) for tg, av, sv in diff if not (is_num(av) and is_num(sv))]
        numdiff = [tg for tg, av, sv in diff if is_num(av) and is_num(sv)]
        for tg, av, sv in nonnum[:10]:
            print(f"NONNUMDIFF tag={tg} AMB={av!r} AMS667UK01={sv!r}")
        print(f"NUMDIFF-SPLIT numeric-test=^-?[0-9]+$-on-stripped nonnumeric_diff_count={len(nonnum)} numeric_diff_count={len(numdiff)} numeric_tags={numdiff}")
        ck(nonnum == NONNUM_DIFF_EXPECT and len(numdiff) == 0,
           f"non-numeric differing subset verbatim {nonnum} numeric-diff count={len(numdiff)} expect=0")
        # ---- task5 baseline: AMB distinct count ----
        base_maps = tagmaps_of(pe)
        b_amb = next((mp for _, name, mp, _ in base_maps if name == "AMB667UM06"), None)
        b_distinct = len(b_amb) if b_amb else None
        print(f"FUZZ-BASELINE AMB tasked-VALRE distinct-tag-count={b_distinct} expect={AMB_DISTINCT_BASELINE} panels={len(base_maps)}")
        ck(b_distinct == AMB_DISTINCT_BASELINE and len(base_maps) == 6, "fuzz baseline reproduces AMB distinct-tag count(11) verbatim")
        # ---- task5: fuzz Random(0xD21) XML region ----
        SCRATCH.mkdir(parents=True, exist_ok=True)
        master = random.Random(0xD21)
        print(f"FUZZ-START Random(0xD21)=Random({0xD21}) cases=12 (cap12) per-case-timeout=2s wall<=45s region=200000-250000 scratch={SCRATCH}")
        violations, ok_cases, t0 = [], 0, time.monotonic()
        for idx in range(12):
            case_seed = master.getrandbits(32); crng = random.Random(case_seed)
            kind = ["flip1", "flipN", "trunc", "flip1"][idx % 4]
            mut = bytearray(pe); offsets, trunc_to = [], None
            if kind == "trunc":
                trunc_to = crng.randrange(200001, 250001); mut = mut[:trunc_to]; offsets = [trunc_to]
            else:
                nflip = 1 if kind == "flip1" else crng.randrange(2, 9)
                offsets = sorted(crng.sample(range(200000, 250000), nflip))
                for o in offsets: mut[o] = (mut[o] + crng.randrange(1, 256)) & 0xFF
            mut = bytes(mut)
            sp = SCRATCH / f"fuzz-{idx:02d}-DisplayDxePE.bin"; sp.write_bytes(mut)
            signal.setitimer(signal.ITIMER_REAL, 2.0)
            try:
                back = sp.read_bytes()
                f1, f2 = tagmaps_of(back), tagmaps_of(back)
                checks = {
                    "scratch_sha_stable": back == mut and sha(back) == sha(mut),
                    "rescan_stable": f1 == f2,
                    "panels_le_len100": len(f1) <= len(back) // 100,
                    "distinct_le_occ": all(len(mp) <= occ for _, _, mp, occ in f1),
                }
                bad = [k for k, v in checks.items() if not v]
                if bad: violations.append(dict(case=idx, kind=kind, seed=case_seed, offsets=offsets, trunc_to=trunc_to, error=f"invariant:{bad}"))
                else: ok_cases += 1
                print(f"FUZZ-CASE idx={idx} kind={kind} seed={case_seed} offsets={offsets} trunc_to={trunc_to} mut_len={len(mut)} sha={sha(mut)} checks={checks} panels={len(f1)} names={[n for _, n, _, _ in f1]} status={'VIOLATION:' + str(bad) if bad else 'ok'}")
            except CaseTimeout:
                violations.append(dict(case=idx, kind=kind, seed=case_seed, offsets=offsets, trunc_to=trunc_to, error="HANG>2s FINDING"))
                print(f"FUZZ-CASE idx={idx} kind={kind} seed={case_seed} offsets={offsets} trunc_to={trunc_to} status=HANG-FINDING")
            except Exception as e:
                violations.append(dict(case=idx, kind=kind, seed=case_seed, offsets=offsets, trunc_to=trunc_to, error=f"EXCEPTION {type(e).__name__}: {e}"))
                print(f"FUZZ-CASE idx={idx} kind={kind} seed={case_seed} offsets={offsets} trunc_to={trunc_to} status=EXCEPTION-FINDING {type(e).__name__}: {e}")
            finally:
                signal.setitimer(signal.ITIMER_REAL, 0)
        elapsed = time.monotonic() - t0
        print(f"FUZZ-SUMMARY cases=12 ok={ok_cases} violations={len(violations)} records={violations} elapsed={elapsed:.3f}s budget<=45s master=Random(0xD21)")
        ck(elapsed <= 45.0, f"fuzz wall elapsed={elapsed:.3f}s <=45s")
        ck(violations == [], f"fuzz tagmap-extractor invariants no-crash/no-hang/bounded violations={violations}")
        ck(ok_cases == 12, f"fuzz ok cases={ok_cases}/12")
        ck(sha(IMG.read_bytes()) == IMG_SHA, "production FD17 img untouched by fuzz")
        # ---- seed ----
        if args.seed:
            amb_run = next((s, t) for s, e, t in a_runs(pe) if e - s >= 500 and "<?xml" in t and "<PanelName>AMB667UM06</PanelName>" in t)
            rel = amb_run[1].find("<BorderColor>")
            soff = amb_run[0] + rel
            orig = bytes(pe[soff:soff + 1])
            seeded = bytearray(pe); seeded[soff:soff + 1] = b"x"
            sp = SCRATCH / "seed-DisplayDxePE.bin"; sp.write_bytes(bytes(seeded))
            smaps = tagmaps_of(sp.read_bytes())
            samb = next((mp for _, name, mp, _ in smaps if name == "AMB667UM06"), None)
            sdistinct = len(samb) if samb else None
            print(f"SEED expectation-flip patched AMB '<BorderColor>' '<' @{soff} (rel={rel}) orig={orig!r}->b'x' in {sp}; seeded AMB distinct={sdistinct} baseline={AMB_DISTINCT_BASELINE} seeded_has_BorderColor={'BorderColor' in samb if samb else None}")
            ck(orig == b"<" and rel > 0 and sdistinct == AMB_DISTINCT_BASELINE, "seeded AMB distinct-tag count==baseline(11) expectation-flip (must FAIL; orig-anchor also asserted)")
            ck(sha(IMG.read_bytes()) == IMG_SHA, "production FD17 img untouched by seed")
        print(f"VERDICT={VERDICT}")
        print(f"IMG_SHA={IMG_SHA} DD_PE={DD_PE_SHA} DD_PE_LEN={len(pe)} AMB_DISTINCT={len(amb_map)} AMS_DISTINCT={len(ams_map)} DIFF={len(diff)} FUZZMASTER=Random(0xD21)")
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
