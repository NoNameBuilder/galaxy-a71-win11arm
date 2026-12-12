#!/usr/bin/env python3
"""DISPLAYLANE27 harness (stdlib only, read-only, nice -n 10, fuzz <=45s).

DSITiming run integer-units x13 + Bool x13 values + DSIInitSequence context.
Parser reuse basis (quoted): sha/ck/a8/find_all/embedded/fv_start/walk/
inner_of/pe_of verbatim-pattern from scripts/test-displaylane26.py:102-154
(itself based on scripts/test-displaylane25.py:73-125 <- lane24:75-127 <-
lane23:108-159 <- lane22:87-138 <- lane21:76-127 <- lane20:73-124 <-
lane19:91-142 <- lane18:99-150 <- lane17:71-122 <- lane16:79-130 <-
lane15:80-131 <- lane14:73-124 <- lane13:76-127 <- lane12:114-165 <-
lane11:63-114 <- lane10:111-162 <- lane9:63-114 <- lane8:65-110 <-
lane7:64-103 / lane6:58-97 / test-fd2bin1.py:81-131: Android boot header
v1 kernel@gzip2048, BootShim 464B + FD, LZMA FORMAT_ALONE FV_IMAGE
9E21FD93-... decompress, FFS walk base 8, UI name section 0x15, PE32
section 0x10). Gap/token basis (quoted): a_runs/xml_runs_of/gap_runs_of/
classify_tokens/pwa_rows_of/timing_census_of (gap-scoped AMBend->AMSstart)
from scripts/test-displaylane26.py:157-217 (token method lane22; PAIRRE
+ units-from-opener PWA method lane23/26). Fuzz reuse basis (quoted):
CaseTimeout + signal.setitimer per-case <=2s pattern from
scripts/test-displaylane26.py:97-100,287-333 (Random(0xD26) lane26;
here Random(0xD27)).
Task2 method: pwa_rows_of filtered units=='integer', PAIRRE occurrence
order; numeric iff value matches ^-?[0-9]+$ (fullmatch).
Task3 method: pwa_rows_of filtered units=='Bool'; Override count =
tagname contains 'Override'.
Task4 method: exact '<DSIInitSequence>' substring occurrences in DSITiming
run text; context text[i-60 : i+len+60] clipped at run end; next token =
following <[^>]*> token in run (None if last); close = count of
'</DSIInitSequence>'; run-end distance = runlen - offset.
--seed expectation-flip: patch scratch '<DSIInitSequence>' '<' byte at
PE234218 to 'x', assert seeded distinct-opener-tags==baseline(27) -> FAIL rc1.
Scratch tmp/phase-displaylane27/ self-cleaned + verified absent every run.
"""
import argparse, hashlib, lzma, random, re, shutil, signal, struct, sys, time, uuid, zlib
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-displaylane27"
IMG = ROOT / "out/Mu-hakios-fd17.img"

IMG_SHA = "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56"
FD_SHA = "1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c"
INNER_SHA = "060d51b06c20b12bed205ba3976d169ab075401fdbfc6031da4d8016b21bcfbc"
DD_GUID, DD_TYPE, DD_FFS, DD_PE_LEN = "4138022F-06C7-4F79-9C94-7E33B511A4E7", 0x07, 323770, 323584
DD_PE_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
VERDICT = "DISPLAYLANE27-DD323584B-D4C6D9B0-INT13NUM0-BOOLTRUE13-INITSEQ1813"
FV_GUID = uuid.UUID("9E21FD93-9C72-4C15-8C4B-E77F1DB2D792")
fails = []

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
NUMRE = re.compile(r"-?[0-9]+")
TIMING_START_EXPECT, TIMING_END_EXPECT = 232405, 234243
TOKEN_TOTAL_EXPECT, DISTINCT_EXPECT = 54, 27
INT_ROWS_EXPECT = [
    ("DSITimingCLKZeroValue", "0x27"), ("DSITimingCLKPrepareValue", "0x0A"),
    ("DSITimingCLKTrailValue", "0x0A"), ("DSITimingHSExitValue", "0x27"),
    ("DSITimingHSZeroValue", "0x25"), ("DSITimingHSPrepareValue", "0x0A"),
    ("DSITimingHSTrailValue", "0x0B"), ("DSITimingHSRequestValue", "0x07 "),
    ("DSITimingTASureValue", "0x00 "), ("DSITimingTAGoValue", "0x02"),
    ("DSITimingTAGetValue", "0x04"), ("DSITimingCLKPreValue", "0x3B"),
    ("DSITimingCLKPostValue", "0x0F"),
]
INT_DISTINCT_EXPECT = ["0x00 ", "0x02", "0x04", "0x07 ", "0x0A", "0x0B", "0x0F", "0x25", "0x27", "0x3B"]
BOOL_ROWS_EXPECT = [
    ("DSITimingCLKZeroOverride", "True"), ("DSITimingCLKPrepareOverride", "True"),
    ("DSITimingCLKTrailOverride", "True"), ("DSITimingHSExitOverride", "True"),
    ("DSITimingHSZeroOverride", "True"), ("DSITimingHSPrepareOverride", "True"),
    ("DSITimingHSTrailOverride", "True"), ("DSITimingHSRequestOverride", "True"),
    ("DSITimingTASureOverride", "True"), ("DSITimingTAGoOverride", "True"),
    ("DSITimingTAGetOverride", "True"), ("DSITimingCLKPreOverride", "True"),
    ("DSITimingCLKPostOverride", "True"),
]
INITSEQ_NEEDLE = "<DSIInitSequence>"
INITSEQ_OFF_EXPECT, INITSEQ_PE_EXPECT = 1813, 234218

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
def timing_census_of(blob):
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
        # ---- task1: img + PE + token/distinct drift ----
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
        print(f"PE-EXTRACT DisplayDxe guid={r['guid']} type={hex(r['type'])} FFS={r['size']} row_inner_off={r['off']} PElen={len(pe)} PEsha={sha(pe)} PEinneroff={pe_off} MATCH-lane26={match} drift=MATCH-no-drift")
        ck(match, f"DisplayDxe PE len=323584 sha={DD_PE_SHA} vs lane26 MATCH={match} (drift headline)")
        byname = {n: (s, e) for s, e, n in xml_runs_of(pe)}
        gap_aruns, _, _ = gap_runs_of(pe, byname["AMB667UM06"][1], byname["AMS667UK01"][0])
        truns = [(s, e, t) for s, e, t in gap_aruns if "DSITiming" in t]
        ts0, te0, ttxt = truns[0] if truns else (None, None, "")
        toks0 = TOKRE.findall(ttxt)
        distinct0 = sorted(set(TAGNAME_RE.findall(ttxt)))
        print(f"DRIFT DSITiming start={ts0} len={te0 - ts0 if ts0 is not None else None} token_total={len(toks0)} expect={TOKEN_TOTAL_EXPECT} ok={len(toks0) == TOKEN_TOTAL_EXPECT} distinct_opener={len(distinct0)} expect={DISTINCT_EXPECT} ok={len(distinct0) == DISTINCT_EXPECT}")
        ck(len(truns) == 1 and (ts0, te0) == (TIMING_START_EXPECT, TIMING_END_EXPECT)
           and len(toks0) == TOKEN_TOTAL_EXPECT and len(distinct0) == DISTINCT_EXPECT,
           f"token/distinct drift-check total={len(toks0)} distinct={len(distinct0)} expect={TOKEN_TOTAL_EXPECT}/{DISTINCT_EXPECT} (headline on mismatch)")
        # ---- task2: integer x13 ----
        prows = pwa_rows_of(ttxt)
        int_rows = [(tg, v) for tg, u, v in prows if u == "integer"]
        for tg, v in int_rows:
            print(f"INTROW tag={tg} value={v!r}")
        int_distinct = sorted(set(v for _, v in int_rows))
        int_numeric = sum(1 for _, v in int_rows if NUMRE.fullmatch(v))
        print(f"INT-DISTINCT count={len(int_distinct)} values={int_distinct} numeric_rows={int_numeric} numeric_regex=^-?[0-9]+$")
        ck(int_rows == INT_ROWS_EXPECT and len(int_rows) == 13 and int_distinct == INT_DISTINCT_EXPECT and int_numeric == 0,
           f"integer13 verbatim rows={int_rows[:3]}... distinct={int_distinct} numeric={int_numeric} (all 0x-hex, none ^-?[0-9]+$)")
        # ---- task3: Bool x13 ----
        bool_rows = [(tg, v) for tg, u, v in prows if u == "Bool"]
        for tg, v in bool_rows:
            print(f"BOOLROW tag={tg} value={v!r}")
        bool_distinct = sorted(set(v for _, v in bool_rows))
        override_names = [tg for tg, _ in bool_rows if "Override" in tg]
        print(f"BOOL-DISTINCT values={bool_distinct} counts={dict(Counter(v for _, v in bool_rows))} Override_count={len(override_names)} Override_names={override_names}")
        ck(bool_rows == BOOL_ROWS_EXPECT and len(bool_rows) == 13 and bool_distinct == ["True"]
           and Counter(v for _, v in bool_rows) == {"True": 13} and len(override_names) == 13,
           f"bool13 verbatim distinct={bool_distinct} Override={len(override_names)}/13")
        # ---- task4: DSIInitSequence context ----
        idxs = [m.start() for m in re.finditer(re.escape(INITSEQ_NEEDLE), ttxt)]
        close_n = ttxt.count("</DSIInitSequence>")
        if idxs:
            i0 = idxs[0]
            ctx = ttxt[max(0, i0 - 60): i0 + len(INITSEQ_NEEDLE) + 60]
            nxt = None
            for j, tok in enumerate(toks0):
                if tok == INITSEQ_NEEDLE:
                    nxt = toks0[j + 1] if j + 1 < len(toks0) else None
                    break
            print(f"INITSEQ-CONTEXT runidx={i0} PEoff={ts0 + i0} ctx60={ctx!r} next_token={nxt!r}")
            print(f"INITSEQ-TOTAL count={len(idxs)} close_count={close_n} close_exists={close_n > 0} runlen={len(ttxt)} runend_distance={len(ttxt) - i0} arithmetic {len(ttxt)}-{i0}={len(ttxt) - i0} after_needle={ttxt[i0 + len(INITSEQ_NEEDLE):]!r}")
        else:
            i0, nxt = None, None
            print(f"INITSEQ-CONTEXT none count=0 close_count={close_n}")
        ck(len(idxs) == 1 and i0 == INITSEQ_OFF_EXPECT and ts0 + i0 == INITSEQ_PE_EXPECT and close_n == 0 and nxt is None,
           f"DSIInitSequence verbatim count={len(idxs)} expect1 (drift headline) off={i0} close={close_n} next={nxt!r}")
        # ---- task5 baseline: distinct-opener-tags ----
        base = timing_census_of(pe)
        b_distinct = len(base[0][4]) if len(base) == 1 else None
        print(f"FUZZ-BASELINE DSITiming distinct-opener-tags={b_distinct} expect={DISTINCT_EXPECT} runs={len(base)} span={base[0][:3] if base else None}")
        ck(b_distinct == DISTINCT_EXPECT and len(base) == 1 and base[0][0] == TIMING_START_EXPECT,
           "fuzz baseline reproduces distinct-opener-tags(27) verbatim")
        # ---- task5: fuzz Random(0xD27) region 232000-235500 ----
        SCRATCH.mkdir(parents=True, exist_ok=True)
        master = random.Random(0xD27)
        print(f"FUZZ-START Random(0xD27)=Random({0xD27}) cases=12 (cap12) per-case-timeout=2s wall<=45s region=232000-235500 scratch={SCRATCH}")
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
                    "distinct_le_runlen_half": all(len(d) * 2 <= e - s for s, e, _, _, d, _ in f1),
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
        print(f"FUZZ-SUMMARY cases=12 ok={ok_cases} violations={len(violations)} records={violations} elapsed={elapsed:.3f}s budget<=45s master=Random(0xD27)")
        ck(elapsed <= 45.0, f"fuzz wall elapsed={elapsed:.3f}s <=45s")
        ck(violations == [], f"fuzz token/paired-extractor invariants no-crash/no-hang/bounded violations={violations}")
        ck(ok_cases == 12, f"fuzz ok cases={ok_cases}/12")
        ck(sha(IMG.read_bytes()) == IMG_SHA, "production FD17 img untouched by fuzz")
        # ---- seed ----
        if args.seed:
            soff = INITSEQ_PE_EXPECT
            orig = bytes(pe[soff:soff + 1])
            seeded = bytearray(pe); seeded[soff:soff + 1] = b"x"
            sp = SCRATCH / "seed-DisplayDxePE.bin"; sp.write_bytes(bytes(seeded))
            sbase = timing_census_of(sp.read_bytes())
            sdistinct = len(sbase[0][4]) if len(sbase) == 1 else None
            print(f"SEED expectation-flip patched '<DSIInitSequence>' '<' @{soff} orig={orig!r}->b'x' in {sp}; seeded distinct-opener={sdistinct} baseline={DISTINCT_EXPECT} seeded_runs={len(sbase)} seeded_tokens={sbase[0][2] if sbase else None}")
            ck(orig == b"<" and sdistinct == DISTINCT_EXPECT, "seeded distinct-opener-tags==baseline(27) expectation-flip (must FAIL; orig-anchor also asserted)")
            ck(sha(IMG.read_bytes()) == IMG_SHA, "production FD17 img untouched by seed")
        print(f"VERDICT={VERDICT}")
        print(f"IMG_SHA={IMG_SHA} DD_PE={DD_PE_SHA} DD_PE_LEN={len(pe)} INT={len(int_rows)}/distinct{len(int_distinct)}/numeric{int_numeric} BOOL={len(bool_rows)} INITSEQ_OFF={i0} FUZZMASTER=Random(0xD27)")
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
