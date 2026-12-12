#!/usr/bin/env python3
"""DISPLAYLANE26 harness (stdlib only, read-only, nice -n 10, fuzz <=45s).

DSITiming gap run @232405 len1838: token census + paired values + tail runs.
Parser reuse basis (quoted): sha/ck/a8/find_all/embedded/fv_start/walk/
inner_of/pe_of verbatim-pattern from scripts/test-displaylane25.py:73-125
(itself based on scripts/test-displaylane24.py:75-127 <- lane23:108-159 <-
lane22:87-138 <- lane21:76-127 <- lane20:73-124 <- lane19:91-142 <-
lane18:99-150 <- lane17:71-122 <- lane16:79-130 <- lane15:80-131 <-
lane14:73-124 <- lane13:76-127 <- lane12:114-165 <- lane11:63-114 <-
lane10:111-162 <- lane9:63-114 <- lane8:65-110 <- lane7:64-103 /
lane6:58-97 / test-fd2bin1.py:81-131: Android boot header v1
kernel@gzip2048, BootShim 464B + FD, LZMA FORMAT_ALONE FV_IMAGE
9E21FD93-... decompress, FFS walk base 8, UI name section 0x15, PE32
section 0x10). Gap/run basis (quoted): a_runs/xml_runs_of/gap_runs_of/
closing_runs_of from scripts/test-displaylane25.py:143-169. Token basis
(quoted): TOKRE <[^>]*> + classify_tokens precedence closing>self-closing>
attr(=)>paired(VALRE-set)>plain from scripts/test-displaylane22.py
(token classes lane22); PAIRRE <(Tag)( attrs)?>(value)</Tag> + units parse
from opener token from scripts/test-displaylane23.py (PWA method).
Fuzz reuse basis (quoted): CaseTimeout + signal.setitimer per-case <=2s
pattern from scripts/test-displaylane25.py:68-71,233-277 (Random(0xD25)
lane25; here Random(0xD26)).
Task2 method: tokens = <[^>]*> findall in DSITiming run text; classes as
lane22; distinct names via lane25 method <([A-Za-z]+) findall (opener names
only: '</' closings do not match) AND token-opener NAMERE set (must agree;
union incl closings adds Group -> 28, stated).
Task3 method: paired-with-attributes = PAIRRE pair (attr-aware
<tag[^>]*>([^<]*)</tag>) whose opener token contains '='; units from
opener units="..."|units='...'; rows in PAIRRE occurrence order.
Task4 method: tail = PE[234243:235034]; A-runs>=8 on slice starting in tail.
--seed expectation-flip: patch scratch DSITiming first '<' byte at 232406
to 'x', assert seeded DSITiming distinct-tag count==baseline(27) -> FAIL rc1.
Scratch tmp/phase-displaylane26/ self-cleaned + verified absent every run.
"""
import argparse, hashlib, lzma, random, re, shutil, signal, struct, sys, time, uuid, zlib
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-displaylane26"
IMG = ROOT / "out/Mu-hakios-fd17.img"

IMG_SHA = "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56"
FD_SHA = "1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c"
INNER_SHA = "060d51b06c20b12bed205ba3976d169ab075401fdbfc6031da4d8016b21bcfbc"
DD_GUID, DD_TYPE, DD_FFS, DD_PE_LEN = "4138022F-06C7-4F79-9C94-7E33B511A4E7", 0x07, 323770, 323584
DD_PE_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
VERDICT = "DISPLAYLANE26-DD323584B-D4C6D9B0-TIMING232405-TOK54-DIST27-TAIL791"
FV_GUID = uuid.UUID("9E21FD93-9C72-4C15-8C4B-E77F1DB2D792")
fails = []

RUNRE = re.compile(r"[0-9]{3,4}[xX][0-9]{3,4}")
ARE4 = re.compile(rb"[\x20-\x7e]{4,}")
URE3 = re.compile(r"[\x20-\x7e]{3,}")
PANELRE = re.compile(r"<PanelName>([^<]*)</PanelName>")
ARE8 = re.compile(rb"[\x20-\x7e]{8,}")
URE4 = re.compile(r"[\x20-\x7e]{4,}")
TOKRE = re.compile(r"<[^>]*>")
NAMERE = re.compile(r"<([A-Za-z][A-Za-z0-9]*)")
VALRE = re.compile(r"<([A-Za-z][A-Za-z0-9]*)>([^<]*)</")
PAIRRE = re.compile(r"<([A-Za-z][A-Za-z0-9]*)(?:\s[^>]*)?>([^<]*)</\1>")
TAGNAME_RE = re.compile(r"<([A-Za-z]+)")
UNITSRE = re.compile(r"units\s*=\s*(?:\"([^\"]*)\"|'([^']*)')")
AMB_END_EXPECT = 232374
TIMING_START_EXPECT, TIMING_END_EXPECT = 232405, 234243
TOKEN_TOTAL_EXPECT = 54
CLASSES_EXPECT = {"closing": 27, "opener-with-attributes": 26, "plain-opener": 1}
DISTINCT_NAMES_EXPECT = ["DSIInitSequence", "DSITimingCLKPostOverride", "DSITimingCLKPostValue",
    "DSITimingCLKPreOverride", "DSITimingCLKPreValue", "DSITimingCLKPrepareOverride",
    "DSITimingCLKPrepareValue", "DSITimingCLKTrailOverride", "DSITimingCLKTrailValue",
    "DSITimingCLKZeroOverride", "DSITimingCLKZeroValue", "DSITimingHSExitOverride",
    "DSITimingHSExitValue", "DSITimingHSPrepareOverride", "DSITimingHSPrepareValue",
    "DSITimingHSRequestOverride", "DSITimingHSRequestValue", "DSITimingHSTrailOverride",
    "DSITimingHSTrailValue", "DSITimingHSZeroOverride", "DSITimingHSZeroValue",
    "DSITimingTAGetOverride", "DSITimingTAGetValue", "DSITimingTAGoOverride",
    "DSITimingTAGoValue", "DSITimingTASureOverride", "DSITimingTASureValue"]
PWA_ROWS_EXPECT = [
    ("DSITimingCLKZeroOverride", "Bool", "True"), ("DSITimingCLKPrepareOverride", "Bool", "True"),
    ("DSITimingCLKTrailOverride", "Bool", "True"), ("DSITimingHSExitOverride", "Bool", "True"),
    ("DSITimingHSZeroOverride", "Bool", "True"), ("DSITimingHSPrepareOverride", "Bool", "True"),
    ("DSITimingHSTrailOverride", "Bool", "True"), ("DSITimingHSRequestOverride", "Bool", "True"),
    ("DSITimingTASureOverride", "Bool", "True"), ("DSITimingTAGoOverride", "Bool", "True"),
    ("DSITimingTAGetOverride", "Bool", "True"), ("DSITimingCLKZeroValue", "integer", "0x27"),
    ("DSITimingCLKPrepareValue", "integer", "0x0A"), ("DSITimingCLKTrailValue", "integer", "0x0A"),
    ("DSITimingHSExitValue", "integer", "0x27"), ("DSITimingHSZeroValue", "integer", "0x25"),
    ("DSITimingHSPrepareValue", "integer", "0x0A"), ("DSITimingHSTrailValue", "integer", "0x0B"),
    ("DSITimingHSRequestValue", "integer", "0x07 "), ("DSITimingTASureValue", "integer", "0x00 "),
    ("DSITimingTAGoValue", "integer", "0x02"), ("DSITimingTAGetValue", "integer", "0x04"),
    ("DSITimingCLKPreOverride", "Bool", "True"), ("DSITimingCLKPostOverride", "Bool", "True"),
    ("DSITimingCLKPreValue", "integer", "0x3B"), ("DSITimingCLKPostValue", "integer", "0x0F"),
]
TAIL_START_EXPECT, TAIL_END_EXPECT = 234243, 235034
TAIL_RUNS_EXPECT, TAIL_ZERO_EXPECT = 30, 41
TAIL5_EXPECT = ["29 F0 5A 5A", "29 35 00", "29 F0 A5 A5", "29 2A 00 00 04 37", "29 2B 00 00 09 5F"]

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
def pwa_rows_of(text):
    """(tag, units|None, value) PAIRRE-occurrence order, opener token has '='."""
    opener = {}
    for x in TOKRE.findall(text):
        nm = NAMERE.match(x)
        if nm and not x.startswith("</") and not x.startswith("<?"):
            opener.setdefault(nm.group(1), []).append(x)
    rows = []
    for tg, val in PAIRRE.findall(text):
        toks = [x for x in opener.get(tg, []) if "=" in x]
        if not toks: continue
        units = None
        for x in toks:
            mm = UNITSRE.search(x)
            if mm: units = mm.group(1) if mm.group(2) is None else mm.group(2); break
        rows.append((tg, units, val))
    return rows
def timing_run_texts_of(blob):
    return [(mm.start(), mm.end(), mm.group().decode("ascii")) for mm in ARE8.finditer(blob)
            if "DSITiming" in mm.group().decode("ascii", "ignore")]
def timing_census_of(blob):
    """Tuple per DSITiming gap A>=8 run: (s,e,toktotal,classes-tuple,distinct-tuple,pwa-tuple).
    Gap-scoped (AMB end -> AMS667 start) so other panels' XML runs mentioning
    DSITiming elsewhere in PE (31 whole-PE hits) are excluded; [] if gap absent."""
    byname = {n: (s, e) for s, e, n in xml_runs_of(blob)}
    if "AMB667UM06" not in byname or "AMS667UK01" not in byname:
        return ()
    gap_aruns, _, _ = gap_runs_of(blob, byname["AMB667UM06"][1], byname["AMS667UK01"][0])
    out = []
    for s, e, t in [x for x in gap_aruns if "DSITiming" in x[2]]:
        toks = TOKRE.findall(t)
        valset = set(dict(VALRE.findall(t)))
        distinct = tuple(sorted(set(TAGNAME_RE.findall(t))))
        out.append((s, e, len(toks), tuple(classify_tokens(toks, valset)), distinct, tuple(pwa_rows_of(t))))
    return tuple(out)

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true"); args = ap.parse_args()
    try:
        ck(IMG.exists(), f"exists {IMG}")
        if fails: raise SystemExit(2)
        signal.signal(signal.SIGALRM, _alarm)
        # ---- task1: img + PE + DSITiming drift ----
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
        print(f"PE-EXTRACT DisplayDxe guid={r['guid']} type={hex(r['type'])} FFS={r['size']} row_inner_off={r['off']} PElen={len(pe)} PEsha={sha(pe)} PEinneroff={pe_off} MATCH-lane25={match} drift=MATCH-no-drift")
        ck(match, f"DisplayDxe PE len=323584 sha={DD_PE_SHA} vs lane25 MATCH={match} (drift headline)")
        xr = xml_runs_of(pe)
        byname = {n: (s, e) for s, e, n in xr}
        amb_e = byname["AMB667UM06"][1]
        aruns_all, _, _ = gap_runs_of(pe, amb_e, byname["AMS667UK01"][0])
        truns = [(s, e, t) for s, e, t in aruns_all if "DSITiming" in t]
        ts0, te0, ttxt = truns[0] if truns else (None, None, "")
        print(f"DRIFT DSITiming start={ts0} expect={TIMING_START_EXPECT} ok={ts0 == TIMING_START_EXPECT} len={te0 - ts0 if ts0 is not None else None} expect={TIMING_END_EXPECT - TIMING_START_EXPECT} ok={(te0 - ts0 if ts0 is not None else None) == TIMING_END_EXPECT - TIMING_START_EXPECT} AMBend={amb_e} ok={amb_e == AMB_END_EXPECT}")
        ck(len(truns) == 1 and ts0 == TIMING_START_EXPECT and te0 == TIMING_END_EXPECT and amb_e == AMB_END_EXPECT,
           f"DSITiming drift-check start={ts0}/len={te0 - ts0 if ts0 is not None else None} expect={TIMING_START_EXPECT}/1838 (headline on mismatch)")
        # ---- task2: token census ----
        toks = TOKRE.findall(ttxt)
        valset = set(dict(VALRE.findall(ttxt)))
        classes = classify_tokens(toks, valset)
        counts = Counter(classes)
        print(f"TOKENCLASS closing={counts.get('closing',0)} self-closing={counts.get('self-closing',0)} opener-with-attributes={counts.get('opener-with-attributes',0)} paired-opener={counts.get('paired-opener',0)} plain-opener={counts.get('plain-opener',0)}")
        print(f"TOKENCENSUS token_total={len(toks)} sum={sum(counts.values())} counts={dict(counts)} VALREset={sorted(valset)} first={toks[:2]} last={toks[-2:] if toks else []}")
        distinct_lane25 = sorted(set(TAGNAME_RE.findall(ttxt)))
        opener_names = sorted(set(NAMERE.match(x).group(1) for x in toks if not x.startswith("</") and NAMERE.match(x)))
        union_names = sorted(set(distinct_lane25) | set(re.findall(r"</([A-Za-z]+)", ttxt)))
        print(f"DISTINCT lane25method_count={len(distinct_lane25)} tokenopener_count={len(opener_names)} union_incl_closing_count={len(union_names)} union_extra={[n for n in union_names if n not in distinct_lane25]} names={distinct_lane25}")
        ck(len(toks) == TOKEN_TOTAL_EXPECT and all(counts.get(k, 0) == v for k, v in CLASSES_EXPECT.items())
           and counts.get("self-closing", 0) == 0 and counts.get("paired-opener", 0) == 0 and sum(counts.values()) == len(toks)
           and distinct_lane25 == DISTINCT_NAMES_EXPECT and opener_names == DISTINCT_NAMES_EXPECT and len(union_names) == 28,
           f"token census verbatim total={len(toks)} counts={dict(counts)} distinct={len(distinct_lane25)} (lane25 method==token-opener; union28 incl Group closing)")
        # ---- task3: paired values ----
        prows = pwa_rows_of(ttxt)
        for tg, units, val in prows[:10]:
            print(f"PWA24ROW tag={tg} units={units!r} value={val!r}")
        units_distinct = sorted(set(u for _, u, _ in prows))
        print(f"PWA24 distinct_units={units_distinct} count={len(units_distinct)} rows_total={len(prows)} units_counts={dict(Counter(u for _,u,_ in prows))}")
        ck(prows == PWA_ROWS_EXPECT and len(prows) == 26 and units_distinct == ["Bool", "integer"],
           f"paired values verbatim rows10={prows[:10]} units_distinct={units_distinct}")
        # ---- task4: tail gap ----
        tail = pe[TAIL_START_EXPECT:TAIL_END_EXPECT]
        truns_tail = [(TAIL_START_EXPECT + mm.start(), TAIL_START_EXPECT + mm.end(), mm.group().decode("ascii")) for mm in ARE8.finditer(tail)]
        print(f"TAILREGION [{TAIL_START_EXPECT},{TAIL_END_EXPECT}) size={TAIL_END_EXPECT - TAIL_START_EXPECT} arithmetic {TAIL_END_EXPECT}-{TAIL_START_EXPECT}={TAIL_END_EXPECT - TAIL_START_EXPECT} zero={tail.count(0)} A-runs>=8={len(truns_tail)}")
        for s, e, txt in truns_tail[:5]:
            print(f"TAILRUN start={s} end={e} len={e - s} text={txt!r}")
        ck(TAIL_END_EXPECT - TAIL_START_EXPECT == 791 and len(truns_tail) == TAIL_RUNS_EXPECT and tail.count(0) == TAIL_ZERO_EXPECT
           and [t for _, _, t in truns_tail[:5]] == TAIL5_EXPECT and te0 == TAIL_START_EXPECT,
           f"tail verbatim size=791 runs={len(truns_tail)} zero={tail.count(0)} head5={[t for _,_,t in truns_tail[:5]]}")
        # ---- task5 baseline: distinct-tag count ----
        base = timing_census_of(pe)
        b_run = base[0] if len(base) == 1 else None
        b_distinct = len(b_run[4]) if b_run else None
        print(f"FUZZ-BASELINE DSITiming distinct-tag count={b_distinct} expect={len(DISTINCT_NAMES_EXPECT)} runs={len(base)} span={b_run[:3] if b_run else None}")
        ck(b_distinct == len(DISTINCT_NAMES_EXPECT) and len(base) == 1 and b_run[0] == TIMING_START_EXPECT,
           "fuzz baseline reproduces DSITiming distinct-tag count(27) verbatim")
        # ---- task5: fuzz Random(0xD26) region 232000-235500 ----
        SCRATCH.mkdir(parents=True, exist_ok=True)
        master = random.Random(0xD26)
        print(f"FUZZ-START Random(0xD26)=Random({0xD26}) cases=12 (cap12) per-case-timeout=2s wall<=45s region=232000-235500 scratch={SCRATCH}")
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
                f1, f2 = timing_census_of(back), timing_census_of(back)
                checks = {
                    "scratch_sha_stable": back == mut and sha(back) == sha(mut),
                    "rescan_stable": f1 == f2,
                    "runs_le_len100": len(f1) <= len(back) // 100,
                    "distinct_le_tokens": all(len(d) <= tt for _, _, tt, _, d, _ in f1),
                    "classes_sum_eq_total": all(len(cs) == tt for _, _, tt, cs, _, _ in f1),
                    "pwa_le_tokens": all(len(rws) <= tt for _, _, tt, _, _, rws in f1),
                }
                bad = [k for k, v in checks.items() if not v]
                if bad: violations.append(dict(case=idx, kind=kind, seed=case_seed, offsets=offsets, trunc_to=trunc_to, error=f"invariant:{bad}"))
                else: ok_cases += 1
                print(f"FUZZ-CASE idx={idx} kind={kind} seed={case_seed} offsets={offsets} trunc_to={trunc_to} mut_len={len(mut)} sha={sha(mut)} checks={checks} timingruns={len(f1)} distinct={[len(d) for _,_,_,_,d,_ in f1]} status={'VIOLATION:' + str(bad) if bad else 'ok'}")
            except CaseTimeout:
                violations.append(dict(case=idx, kind=kind, seed=case_seed, offsets=offsets, trunc_to=trunc_to, error="HANG>2s FINDING"))
                print(f"FUZZ-CASE idx={idx} kind={kind} seed={case_seed} offsets={offsets} trunc_to={trunc_to} status=HANG-FINDING")
            except Exception as e:
                violations.append(dict(case=idx, kind=kind, seed=case_seed, offsets=offsets, trunc_to=trunc_to, error=f"EXCEPTION {type(e).__name__}: {e}"))
                print(f"FUZZ-CASE idx={idx} kind={kind} seed={case_seed} offsets={offsets} trunc_to={trunc_to} status=EXCEPTION-FINDING {type(e).__name__}: {e}")
            finally:
                signal.setitimer(signal.ITIMER_REAL, 0)
        elapsed = time.monotonic() - t0
        print(f"FUZZ-SUMMARY cases=12 ok={ok_cases} violations={len(violations)} records={violations} elapsed={elapsed:.3f}s budget<=45s master=Random(0xD26)")
        ck(elapsed <= 45.0, f"fuzz wall elapsed={elapsed:.3f}s <=45s")
        ck(violations == [], f"fuzz token-extractor invariants no-crash/no-hang/bounded violations={violations}")
        ck(ok_cases == 12, f"fuzz ok cases={ok_cases}/12")
        ck(sha(IMG.read_bytes()) == IMG_SHA, "production FD17 img untouched by fuzz")
        # ---- seed ----
        if args.seed:
            soff = TIMING_START_EXPECT + 1
            orig = bytes(pe[soff:soff + 1])
            seeded = bytearray(pe); seeded[soff:soff + 1] = b"x"
            sp = SCRATCH / "seed-DisplayDxePE.bin"; sp.write_bytes(bytes(seeded))
            sbase = timing_census_of(sp.read_bytes())
            sdistinct = len(sbase[0][4]) if len(sbase) == 1 else None
            sfirst = sbase[0][4][:3] if sbase else None
            print(f"SEED expectation-flip patched DSITiming first '<' @{soff} orig={orig!r}->b'x' in {sp}; seeded DSITiming distinct={sdistinct} baseline={len(DISTINCT_NAMES_EXPECT)} seeded_runs={len(sbase)} first_distinct={sfirst}")
            ck(orig == b"<" and sdistinct == len(DISTINCT_NAMES_EXPECT), "seeded DSITiming distinct-tag==baseline(27) expectation-flip (must FAIL; orig-anchor also asserted)")
            ck(sha(IMG.read_bytes()) == IMG_SHA, "production FD17 img untouched by seed")
        print(f"VERDICT={VERDICT}")
        print(f"IMG_SHA={IMG_SHA} DD_PE={DD_PE_SHA} DD_PE_LEN={len(pe)} TIMING_SPAN=({ts0},{te0}) TOKENS={len(toks)} DISTINCT={len(distinct_lane25)} TAILRUNS={len(truns_tail)} FUZZMASTER=Random(0xD26)")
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
