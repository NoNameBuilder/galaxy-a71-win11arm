#!/usr/bin/env python3
"""DISPLAYLANE23 harness (stdlib only, read-only, nice -n 10, fuzz <=45s).

AMB 27 paired-with-attributes tags units values + DSIControllerMapping context.
Parser reuse basis (quoted): sha/ck/a8/find_all/embedded/fv_start/walk/
inner_of/pe_of verbatim-pattern from scripts/test-displaylane22.py:87-138
(itself based on scripts/test-displaylane21.py:76-127 <- lane20:73-124 <-
lane19:91-142 <- lane18:99-150 <- lane17:71-122 <- lane16:79-130 <-
lane15:80-131 <- lane14:73-124 <- lane13:76-127 <- lane12:114-165 <-
lane11:63-114 <- lane10:111-162 <- lane9:63-114 <- lane8:65-110 <-
lane7:64-103 / lane6:58-97 / test-fd2bin1.py:81-131: Android boot header
v1 kernel@gzip2048, BootShim 464B + FD, LZMA FORMAT_ALONE FV_IMAGE
9E21FD93-... decompress, FFS walk base 8, UI name section 0x15, PE32
section 0x10). Token/PWA reuse basis (quoted): PAIRRE/ATTRVALRE/
classify_tokens/census_of/amb_runtext from
scripts/test-displaylane22.py:56-61,167-195 (PWA = PAIRRE pair + opener
token containing '='; units parsed from opener token). Fuzz reuse basis
(quoted): CaseTimeout + signal.setitimer per-case <=2s pattern from
scripts/test-displaylane22.py:82-85,276-321 (Random(0xD22) lane22;
here Random(0xD23)).
Task2 method: rows sorted by tag name; units from opener token
units="..."|units='...'; element value from PAIRRE pair text.
Task4 method: substring occurrences of <DSIControllerMapping> in AMB
run text; context = runtext[i-80 : i+len+80] clipped; next token via
<[^>]*> spans; close-exists = count of </DSIControllerMapping>.
--seed expectation-flip: patch scratch AMB first units="integer" 'i'
byte to 'x', assert seeded AMB units-distinct==baseline(10) -> FAIL rc1.
Scratch tmp/phase-displaylane23/ self-cleaned + verified absent every run.
"""
import argparse, hashlib, lzma, random, re, shutil, signal, struct, sys, time, uuid, zlib
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-displaylane23"
IMG = ROOT / "out/Mu-hakios-fd17.img"

IMG_SHA = "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56"
FD_SHA = "1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c"
INNER_SHA = "060d51b06c20b12bed205ba3976d169ab075401fdbfc6031da4d8016b21bcfbc"
DD_GUID, DD_TYPE, DD_FFS, DD_PE_LEN = "4138022F-06C7-4F79-9C94-7E33B511A4E7", 0x07, 323770, 323584
DD_PE_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
VERDICT = "DISPLAYLANE23-DD323584B-D4C6D9B0-PWA27-UNITS10-DCMNOCLOSE"
FV_GUID = uuid.UUID("9E21FD93-9C72-4C15-8C4B-E77F1DB2D792")
fails = []

RUNRE = re.compile(r"[0-9]{3,4}[xX][0-9]{3,4}")
ARE4 = re.compile(rb"[\x20-\x7e]{4,}")
URE3 = re.compile(r"[\x20-\x7e]{3,}")
PANELRE = re.compile(r"<PanelName>([^<]*)</PanelName>")
VALRE = re.compile(r"<([A-Za-z][A-Za-z0-9]*)>([^<]*)</")
PAIRRE = re.compile(r"<([A-Za-z][A-Za-z0-9]*)(?:\s[^>]*)?>([^<]*)</\1>")
TOKRE = re.compile(r"<[^>]*>")
NAMERE = re.compile(r"<([A-Za-z][A-Za-z0-9]*)")
ATTRRE = re.compile(r"([A-Za-z]+)=")
ATTRVALRE = re.compile(r"([A-Za-z]+)\s*=\s*(?:\"([^\"]*)\"|'([^']*)')")
UNITSRE = re.compile(r"units\s*=\s*(?:\"([^\"]*)\"|'([^']*)')")
AMB_START_EXPECT, TOKEN_TOTAL_EXPECT = 230033, 83
PANEL_EXPECT = [(211934, "VirtioDSI"), (224498, "AMS622MR01"), (230071, "AMB667UM06"),
                (235072, "AMS667UK01"), (239996, "AMS646UJ01"), (244892, "AMS670TA01")]
# (tagname, units-value, element-value) sorted by tagname
PWA_ROWS_EXPECT = [
    ("DSIAutoRefreshFrameNumDiv", "integer", "2"),
    ("DSIBitClockFrequency", "integer", "1176500000"),
    ("DSIChannelId", "DSI_Channel_IDType", "2"),
    ("DSICmdSwapInterface", "Bool", "False"),
    ("DSICmdUsingTrigger", "Bool", "False"),
    ("DSIColorFormat", "DSI_ColorFormatType", "36"),
    ("DSIEnableAutoRefresh", "Bool", "True"),
    ("DSILP11AtInit", "Bool", "True"),
    ("DSILanes", "integer", "4"),
    ("DSITrafficMode", "DSI_TrafficModeType", "2"),
    ("DSIVirtualId", "DSI_Display_VCType", "0"),
    ("HorizontalActive", "Dot Clocks", "1080"),
    ("HorizontalBackPorch", "Dot Clocks", "122"),
    ("HorizontalFrontPorch", "Dot Clocks", "120"),
    ("HorizontalLeftBorder", "Dot Clocks", "0"),
    ("HorizontalRightBorder", "Dot Clocks", "0"),
    ("HorizontalSyncPulse", "Dot Clocks", "121"),
    ("HorizontalSyncSkew", "Dot Clocks", "0"),
    ("InterfaceColorFormat", "QDI_PixelFormatType", "3"),
    ("InterfaceType", "QDI_DisplayConnectType", "9"),
    ("VerticalActive", "Dot Clocks", "2400"),
    ("VerticalBackPorch", "Lines", "16"),
    ("VerticalBottomBorder", "Lines", "0"),
    ("VerticalFrontPorch", "Lines", "248"),
    ("VerticalSyncPulse", "Lines", "2"),
    ("VerticalSyncSkew", "Lines", "0"),
    ("VerticalTopBorder", "Lines", "0"),
]
UNITS_TOP4_EXPECT = [("Dot Clocks", 8), ("Lines", 6), ("Bool", 4), ("integer", 3)]
UNITS_COUNT1_EXPECT = ["DSI_Channel_IDType", "DSI_ColorFormatType", "DSI_Display_VCType",
                       "DSI_TrafficModeType", "QDI_DisplayConnectType", "QDI_PixelFormatType"]
LINES_NAMES_EXPECT = ["VerticalBackPorch", "VerticalBottomBorder", "VerticalFrontPorch",
                      "VerticalSyncPulse", "VerticalSyncSkew", "VerticalTopBorder"]
DOTCLOCKS_NAMES_EXPECT = ["HorizontalActive", "HorizontalBackPorch", "HorizontalFrontPorch",
    "HorizontalLeftBorder", "HorizontalRightBorder", "HorizontalSyncPulse", "HorizontalSyncSkew", "VerticalActive"]
BOOL_NAMES_EXPECT = ["DSICmdSwapInterface", "DSICmdUsingTrigger", "DSIEnableAutoRefresh", "DSILP11AtInit"]
UNITS_DISTINCT_EXPECT = 10
DCM_NEEDLE = "<DSIControllerMapping>"
DCM_CLOSE = "</DSIControllerMapping>"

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
    """Hits: (scan, matchoff, runstart, form, runlen, runtext) sorted by matchoff (lane22 basis)."""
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
def classify_tokens(toks, valset):
    classes = []
    for tok in toks:
        if tok.startswith("</"):
            classes.append("closing")
        elif tok.endswith("/>"):
            classes.append("self-closing")
        elif "=" in tok:
            classes.append("opener-with-attributes")
        else:
            nm = NAMERE.match(tok)
            classes.append("paired-opener" if nm and nm.group(1) in valset else "plain-opener")
    return classes
def amb_runtext(blob):
    for s, e, t in a_runs(blob):
        if e - s >= 500 and "<?xml" in t and "<PanelName>AMB667UM06</PanelName>" in t:
            return s, t
    return None, None
def pwa_rows(text):
    """Sorted [(tag, units|None, element-value)] paired-with-attributes (lane22 method)."""
    pairdict = dict(PAIRRE.findall(text))
    opener = {}
    for x in TOKRE.findall(text):
        nm = NAMERE.match(x)
        if nm and not x.startswith("</") and not x.startswith("<?"):
            opener.setdefault(nm.group(1), []).append(x)
    rows = []
    for tg in sorted(pairdict):
        toks = [x for x in opener.get(tg, []) if "=" in x]
        if not toks: continue
        units = None
        for x in toks:
            mm = UNITSRE.search(x)
            if mm: units = mm.group(1) if mm.group(2) is None else mm.group(2); break
        rows.append((tg, units, pairdict[tg]))
    return rows
def units_census_of(blob):
    """Per XML run: (runstart, name, runlen, token_total, tuple(pwa_rows))."""
    out = []
    for s, e, t in a_runs(blob):
        if e - s >= 500 and "<?xml" in t:
            pm = PANELRE.search(t)
            out.append((s, pm.group(1) if pm else None, e - s, len(TOKRE.findall(t)), tuple(pwa_rows(t))))
    return out

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true"); args = ap.parse_args()
    try:
        ck(IMG.exists(), f"exists {IMG}")
        if fails: raise SystemExit(2)
        signal.signal(signal.SIGALRM, _alarm)
        # ---- task1: img + PE + token-total drift ----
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
        print(f"PE-EXTRACT DisplayDxe guid={r['guid']} type={hex(r['type'])} FFS={r['size']} row_inner_off={r['off']} PElen={len(pe)} PEsha={sha(pe)} PEinneroff={pe_off} MATCH-lane22={match} drift=MATCH-no-drift")
        ck(match, f"DisplayDxe PE len=323584 sha={DD_PE_SHA} vs lane22 MATCH={match} (drift headline)")
        amb_start, amb_text = amb_runtext(pe)
        toks = TOKRE.findall(amb_text)
        offs0, vals0 = panels_of(pe)
        print(f"DRIFT AMB runstart={amb_start} expect={AMB_START_EXPECT} ok={amb_start == AMB_START_EXPECT} AMB token_total={len(toks)} expect={TOKEN_TOTAL_EXPECT} ok={len(toks) == TOKEN_TOTAL_EXPECT} PanelName-eq={vals0 == PANEL_EXPECT}")
        ck(amb_start == AMB_START_EXPECT and len(toks) == TOKEN_TOTAL_EXPECT and vals0 == PANEL_EXPECT,
           f"AMB token-total drift-check total={len(toks)} expect={TOKEN_TOTAL_EXPECT} (headline on mismatch)")
        # ---- task2: units table 27 rows + distinct counts ----
        rows27 = pwa_rows(amb_text)
        for tg, units, val in rows27:
            print(f"UNITROW tag={tg} units={units!r} element_value={val!r}")
        ucnt = Counter(u for _, u, _ in rows27)
        print(f"UNITS-DISTINCT distinct={len(ucnt)} top5={ucnt.most_common(5)} all_counts={dict(ucnt)}")
        ck(rows27 == PWA_ROWS_EXPECT and len(rows27) == 27 and all(u is not None for _, u, _ in rows27),
           f"units table 27 rows verbatim rows={rows27[:3]}... count={len(rows27)}")
        ck(ucnt.most_common(4) == UNITS_TOP4_EXPECT and sorted(u for u, c in ucnt.items() if c == 1) == UNITS_COUNT1_EXPECT
           and len(ucnt) == UNITS_DISTINCT_EXPECT,
           f"units distinct counts verbatim distinct={len(ucnt)} top4={ucnt.most_common(4)} count1={sorted(u for u, c in ucnt.items() if c == 1)} (5th-place tie: six count1 values, most_common encounter-first=DSI_Channel_IDType)")
        # ---- task3: grouping Lines / Dot Clocks / Bool ----
        groups = {key: [tg for tg, u, _ in rows27 if u == key] for key in ("Lines", "Dot Clocks", "Bool", "integer")}
        print(f"GROUPS Lines count={len(groups['Lines'])} names={groups['Lines'][:10]}")
        print(f"GROUPS DotClocks count={len(groups['Dot Clocks'])} names={groups['Dot Clocks']}")
        print(f"GROUPS Bool count={len(groups['Bool'])} names={groups['Bool']}")
        print(f"GROUPS integer count={len(groups['integer'])} names={groups['integer']}")
        ck(groups["Lines"] == LINES_NAMES_EXPECT and groups["Dot Clocks"] == DOTCLOCKS_NAMES_EXPECT
           and groups["Bool"] == BOOL_NAMES_EXPECT,
           f"units subgroups verbatim Lines={groups['Lines']} DotClocks={groups['Dot Clocks']} Bool={groups['Bool']}")
        # ---- task4: DSIControllerMapping context ----
        idxs = [m.start() for m in re.finditer(re.escape(DCM_NEEDLE), amb_text)]
        spans = [(m.group(), m.start(), m.end()) for m in TOKRE.finditer(amb_text)]
        close_n = amb_text.count(DCM_CLOSE)
        for i in idxs[:2]:
            ctx = amb_text[max(0, i - 80): i + len(DCM_NEEDLE) + 80]
            nxt = None
            for j, (tok, a, b) in enumerate(spans):
                if a == i and tok == DCM_NEEDLE:
                    nxt = spans[j + 1][0] if j + 1 < len(spans) else None
                    break
            print(f"DCM-CONTEXT runidx={i} PEoff={amb_start + i} ctx80={ctx!r} next_token={nxt!r}")
        print(f"DCM-TOTAL opener_count={len(idxs)} close_count={close_n} close_exists={close_n > 0} runlen={len(amb_text)} opener_end={idxs[0] + len(DCM_NEEDLE) if idxs else None}")
        ck(len(idxs) == 1 and idxs[0] == 2319 and close_n == 0,
           f"DSIControllerMapping verbatim opener_count={len(idxs)} close_count={close_n} (no close in run; opener at run end)")
        # ---- task5 baseline: units distinct ----
        base_census = units_census_of(pe)
        b_amb = next((c for c in base_census if c[1] == "AMB667UM06"), None)
        b_distinct = len(set(u for _, u, _ in b_amb[4])) if b_amb else None
        print(f"FUZZ-BASELINE AMB units-distinct={b_distinct} expect={UNITS_DISTINCT_EXPECT} panels={len(base_census)} AMB_pwa={len(b_amb[4]) if b_amb else None}")
        ck(b_distinct == UNITS_DISTINCT_EXPECT and len(base_census) == 6, "fuzz baseline reproduces units-distinct count(10) verbatim")
        # ---- task5: fuzz Random(0xD23) XML region ----
        SCRATCH.mkdir(parents=True, exist_ok=True)
        master = random.Random(0xD23)
        print(f"FUZZ-START Random(0xD23)=Random({0xD23}) cases=12 (cap12) per-case-timeout=2s wall<=45s region=200000-250000 scratch={SCRATCH}")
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
                f1, f2 = units_census_of(back), units_census_of(back)
                checks = {
                    "scratch_sha_stable": back == mut and sha(back) == sha(mut),
                    "rescan_stable": f1 == f2,
                    "panels_le_len100": len(f1) <= len(back) // 100,
                    "tokens_le_runlen_half": all(tt * 2 <= rl for _, _, rl, tt, _ in f1),
                    "pwa_le_tokens": all(len(rws) <= tt for _, _, _, tt, rws in f1),
                }
                bad = [k for k, v in checks.items() if not v]
                if bad: violations.append(dict(case=idx, kind=kind, seed=case_seed, offsets=offsets, trunc_to=trunc_to, error=f"invariant:{bad}"))
                else: ok_cases += 1
                print(f"FUZZ-CASE idx={idx} kind={kind} seed={case_seed} offsets={offsets} trunc_to={trunc_to} mut_len={len(mut)} sha={sha(mut)} checks={checks} panels={len(f1)} names={[n for _, n, _, _, _ in f1]} status={'VIOLATION:' + str(bad) if bad else 'ok'}")
            except CaseTimeout:
                violations.append(dict(case=idx, kind=kind, seed=case_seed, offsets=offsets, trunc_to=trunc_to, error="HANG>2s FINDING"))
                print(f"FUZZ-CASE idx={idx} kind={kind} seed={case_seed} offsets={offsets} trunc_to={trunc_to} status=HANG-FINDING")
            except Exception as e:
                violations.append(dict(case=idx, kind=kind, seed=case_seed, offsets=offsets, trunc_to=trunc_to, error=f"EXCEPTION {type(e).__name__}: {e}"))
                print(f"FUZZ-CASE idx={idx} kind={kind} seed={case_seed} offsets={offsets} trunc_to={trunc_to} status=EXCEPTION-FINDING {type(e).__name__}: {e}")
            finally:
                signal.setitimer(signal.ITIMER_REAL, 0)
        elapsed = time.monotonic() - t0
        print(f"FUZZ-SUMMARY cases=12 ok={ok_cases} violations={len(violations)} records={violations} elapsed={elapsed:.3f}s budget<=45s master=Random(0xD23)")
        ck(elapsed <= 45.0, f"fuzz wall elapsed={elapsed:.3f}s <=45s")
        ck(violations == [], f"fuzz units-extractor invariants no-crash/no-hang/bounded violations={violations}")
        ck(ok_cases == 12, f"fuzz ok cases={ok_cases}/12")
        ck(sha(IMG.read_bytes()) == IMG_SHA, "production FD17 img untouched by fuzz")
        # ---- seed ----
        if args.seed:
            rel = amb_text.find('units="integer"')
            soff = amb_start + rel + len('units="')
            orig = bytes(pe[soff:soff + 1])
            seeded = bytearray(pe); seeded[soff:soff + 1] = b"x"
            sp = SCRATCH / "seed-DisplayDxePE.bin"; sp.write_bytes(bytes(seeded))
            scensus = units_census_of(sp.read_bytes())
            samb = next((c for c in scensus if c[1] == "AMB667UM06"), None)
            sdistinct = len(set(u for _, u, _ in samb[4])) if samb else None
            print(f"SEED expectation-flip patched AMB first units=\"integer\" 'i' @{soff} (rel={rel}) orig={orig!r}->b'x' in {sp}; seeded AMB units-distinct={sdistinct} baseline={UNITS_DISTINCT_EXPECT} seeded_units={sorted(set(u for _, u, _ in samb[4])) if samb else None}")
            ck(orig == b"i" and rel > 0 and sdistinct == UNITS_DISTINCT_EXPECT, "seeded AMB units-distinct==baseline(10) expectation-flip (must FAIL; orig-anchor also asserted)")
            ck(sha(IMG.read_bytes()) == IMG_SHA, "production FD17 img untouched by seed")
        print(f"VERDICT={VERDICT}")
        print(f"IMG_SHA={IMG_SHA} DD_PE={DD_PE_SHA} DD_PE_LEN={len(pe)} AMB_TOKENS={len(toks)} PWA={len(rows27)} UNITS_DISTINCT={len(ucnt)} FUZZMASTER=Random(0xD23)")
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
