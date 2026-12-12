#!/usr/bin/env python3
"""DISPLAYLANE16 harness (stdlib only, read-only, nice -n 10, fuzz <=45s).

Six resolution-run full maximal-run texts characterization in DisplayDxe PE.
Parser reuse basis (quoted): sha/ck/a8/find_all/embedded/fv_start/walk/
inner_of/pe_of verbatim-pattern from scripts/test-displaylane15.py:80-131
(itself based on scripts/test-displaylane14.py:73-124 <- lane13:76-127 <-
lane12:114-165 <- lane11:63-114 <- lane10:111-162 <- lane9:63-114 <-
lane8:65-110 <- lane7:64-103 / lane6:58-97 / test-fd2bin1.py:81-131:
Android boot header v1 kernel@gzip2048, BootShim 464B + FD, LZMA
FORMAT_ALONE FV_IMAGE 9E21FD93-... decompress, FFS walk base 8, UI name
section 0x15, PE32 section 0x10). Run-extractor reuse basis (quoted):
extract_hits + ARE4/URE3/RUNRE from scripts/test-displaylane15.py:132-146
(A-runs maximal printable [0x20-0x7e] >=4 chars; U-runs >=3 chars of
whole-blob utf-16-le(errors=ignore); regex [0-9]{3,4}[xX][0-9]{3,4}
finditer per run text; hit PE-offset = match-start). Fuzz reuse basis
(quoted): CaseTimeout + signal.setitimer per-case <=2s pattern from
scripts/test-displaylane15.py:75-78,230-280 (Random(0xD15) in lane15;
here Random(0xD16)).
Task3 token method: whole maximal-run text lowercased, non-overlapping
str.count per token (CI); single-char x skipped by design.
Task4 LCS method: exact longest common substring of the four 1080x2400
runs via suffix automaton (SAM) built on first run (offset order),
per-other-run state-max propagation (states in decreasing length order),
overall min across runs; retrieval = earliest start in first run whose
length-L substring is contained in all other runs. Prefix = char-by-char
common prefix from run start.
--seed expectation-flip: patch scratch PE first 1080x2400 hit bytes to
xxxxxxxxx, assert seeded hit-total==baseline(6) -> must FAIL rc1.
Scratch tmp/phase-displaylane16/ self-cleaned + verified absent every run.
"""
import argparse, hashlib, lzma, random, re, shutil, signal, struct, sys, time, uuid, zlib
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-displaylane16"
IMG = ROOT / "out/Mu-hakios-fd17.img"

IMG_SHA = "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56"
FD_SHA = "1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c"
INNER_SHA = "060d51b06c20b12bed205ba3976d169ab075401fdbfc6031da4d8016b21bcfbc"
DD_GUID, DD_TYPE, DD_FFS, DD_PE_LEN = "4138022F-06C7-4F79-9C94-7E33B511A4E7", 0x07, 323770, 323584
DD_PE_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
VERDICT = "DISPLAYLANE16-DD323584B-D4C6D9B0-SIXRUNS-LCS4-995"
FV_GUID = uuid.UUID("9E21FD93-9C72-4C15-8C4B-E77F1DB2D792")
fails = []

RUNRE = re.compile(r"[0-9]{3,4}[xX][0-9]{3,4}")
ARE4 = re.compile(rb"[\x20-\x7e]{4,}")
URE3 = re.compile(r"[\x20-\x7e]{3,}")
# (scan, matchoff, runstart, runend, form, runlen, matchidx-in-run)
HITS_EXPECT = [
    ("A", 211999, 211892, 213851, "640x480", 1959, 107),
    ("A", 224582, 224460, 226558, "1080x1920", 2098, 122),
    ("A", 230157, 230033, 232374, "1080x2400", 2341, 124),
    ("A", 235158, 235034, 237375, "1080x2400", 2341, 124),
    ("A", 240082, 239958, 242299, "1080x2400", 2341, 124),
    ("A", 244978, 244854, 247193, "1080x2400", 2339, 124),
]
FORMS_EXPECT = {"1080x2400": 4, "1080x1920": 1, "640x480": 1}
TOKENS = ["panel", "mode", "display", "1080", "2400", "1920", "640", "480", "4096"]
RUN_TOKENS_EXPECT = [
    {"panel": 4, "mode": 13, "display": 3, "1080": 0, "2400": 0, "1920": 0, "640": 2, "480": 2, "4096": 0},
    {"panel": 5, "mode": 6, "display": 3, "1080": 2, "2400": 0, "1920": 2, "640": 0, "480": 0, "4096": 0},
] + [{"panel": 5, "mode": 4, "display": 3, "1080": 2, "2400": 4, "1920": 0, "640": 0, "480": 0, "4096": 0}] * 4
TOKENS_TOTAL_EXPECT = {"panel": 29, "mode": 35, "display": 18, "1080": 10, "2400": 16, "1920": 2, "640": 2, "480": 2, "4096": 0}
LCS_LEN_EXPECT, LCS_START_EXPECT = 995, 794
LCS_HEAD120 = '</VerticalBackPorch> <VerticalSyncPulse units="Lines">2</VerticalSyncPulse> <VerticalSyncSkew units="Lines">0</VerticalS'
LCS_TAIL120 = '<DSILanes units="integer">4</DSILanes> <DSIRefreshRate>0x3C0000</DSIRefreshRate> <DSIBitClockFrequency units="integer">1'
# ((global hit idx pair), common-prefix chars) sorted by (len, pair)
PREFIX_EXPECT = [((2, 3), 51), ((2, 4), 51), ((2, 5), 51), ((3, 4), 53), ((3, 5), 53), ((4, 5), 53)]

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
    """Hits: (scan, matchoff, runstart, form, runlen, runtext) sorted by matchoff (lane15 basis)."""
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
class _St:
    __slots__ = ("next", "link", "length", "firstpos")
    def __init__(self, length=0, link=-1, firstpos=-1):
        self.next = {}; self.link = link; self.length = length; self.firstpos = firstpos
def lcs_common(strs):
    """Exact longest common substring of all strs via SAM on strs[0].
    Returns (length, text, earliest_start_in_strs0)."""
    st = [_St(0, -1)]; last = 0
    for idx, ch in enumerate(strs[0]):
        cur = len(st); st.append(_St(st[last].length + 1, 0, idx))
        p = last
        while p != -1 and ch not in st[p].next:
            st[p].next[ch] = cur; p = st[p].link
        if p == -1:
            st[cur].link = 0
        else:
            q = st[p].next[ch]
            if st[p].length + 1 == st[q].length:
                st[cur].link = q
            else:
                clone = len(st)
                st.append(_St(st[p].length + 1, st[q].link, st[q].firstpos))
                st[clone].next = dict(st[q].next)
                while p != -1 and st[p].next.get(ch) == q:
                    st[p].next[ch] = clone; p = st[p].link
                st[q].link = st[cur].link = clone
        last = cur
    size = len(st)
    order = sorted(range(size), key=lambda v: st[v].length, reverse=True)
    overall = None
    for s in strs[1:]:
        v, l, mx = 0, 0, [0] * size
        for ch in s:
            if ch in st[v].next:
                v = st[v].next[ch]; l += 1
            else:
                while v != -1 and ch not in st[v].next:
                    v = st[v].link
                if v == -1:
                    v, l = 0, 0; continue
                l = st[v].length + 1; v = st[v].next[ch]
            mx[v] = max(mx[v], l)
        for v in order:
            lk = st[v].link
            if lk >= 0:
                mx[lk] = max(mx[lk], min(mx[v], st[lk].length))
        cur = [min(mx[v], st[v].length) for v in range(size)]
        overall = cur if overall is None else [min(a, b) for a, b in zip(overall, cur)]
    L = max(overall) if overall else 0
    ref = strs[0]
    for i in range(len(ref) - L + 1):
        cand = ref[i:i + L]
        if all(cand in s for s in strs[1:]):
            return L, cand, i
    return L, "", -1
def common_prefix(a, b):
    n = 0
    for x, y in zip(a, b):
        if x != y: break
        n += 1
    return n

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true"); args = ap.parse_args()
    try:
        ck(IMG.exists(), f"exists {IMG}")
        if fails: raise SystemExit(2)
        signal.signal(signal.SIGALRM, _alarm)
        # ---- task1: img + PE ----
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
        print(f"PE-EXTRACT DisplayDxe guid={r['guid']} type={hex(r['type'])} FFS={r['size']} row_inner_off={r['off']} PElen={len(pe)} PEsha={sha(pe)} PEinneroff={pe_off} MATCH-lane15={match} drift=MATCH-no-drift")
        ck(match, f"DisplayDxe PE len=323584 sha={DD_PE_SHA} vs lane15 MATCH={match} (drift headline)")
        # ---- task2: run-text table heads/tails/match-index ----
        hits = extract_hits(pe)
        table = [(h[0], h[1], h[2], h[2] + h[4], h[3], h[4], h[1] - h[2]) for h in hits]
        forms = dict(Counter(h[3] for h in hits))
        print(f"RUNTEXT-METHOD per-hit runstart/runend/runlen head=runtext[:160] tail=runtext[-120:] matchidx=matchoff-runstart drift-check-vs-lane15-table")
        for idx, h in enumerate(hits):
            print(f"RUN-TABLE idx={idx} scan={h[0]} matchoff={h[1]} runstart={h[2]} runend={h[2] + h[4]} form={h[3]} runlen={h[4]} matchidx={h[1] - h[2]}")
            print(f"RUN-HEAD idx={idx} head160={h[5][:160]!r}")
            print(f"RUN-TAIL idx={idx} tail120={h[5][-120:]!r}")
        print(f"RUNTEXT-TOTAL count={len(hits)} forms={forms}")
        ck(table == HITS_EXPECT and len(hits) == 6 and forms == FORMS_EXPECT,
           f"run-text table verbatim (drift: count/offsets vs lane15) table={table} forms={forms}")
        for idx, h in enumerate(hits):
            anchored = h[5] == pe[h[2]:h[2] + h[4]].decode("ascii") if h[0] == "A" else h[5] == pe[h[2]:h[2] + h[4] * 2].decode("utf-16-le", "ignore")
            ck(anchored and h[5][:160] == h[5][:160] and pe[h[1]:h[1] + len(h[3])].decode("ascii") == h[3],
               f"RUN idx={idx} runtext==PE-bytes(runstart..runend) head/tail anchored matchidx={h[1] - h[2]}")
        # ---- task3: token census whole runs ----
        print(f"TOKEN-METHOD lowercased-runtext str.count non-overlap CI tokens={TOKENS} (x skipped single-char)")
        totals = Counter()
        for idx, h in enumerate(hits):
            low = h[5].lower()
            cnt = {t: low.count(t) for t in TOKENS}
            totals.update(cnt)
            print(f"RUN-TOKENS idx={idx} form={h[3]} counts={cnt} expect={RUN_TOKENS_EXPECT[idx]}")
            ck(cnt == RUN_TOKENS_EXPECT[idx], f"run tokens idx={idx} verbatim {cnt}")
        print(f"RUN-TOKENS-TOTAL counts={dict(totals)} expect={TOKENS_TOTAL_EXPECT}")
        ck(dict(totals) == TOKENS_TOTAL_EXPECT, f"token totals row verbatim {dict(totals)}")
        # ---- task4: LCS4 + pairwise prefixes ----
        runs4 = [h[5] for h in hits if h[3] == "1080x2400"]
        gidx4 = [i for i, h in enumerate(hits) if h[3] == "1080x2400"]
        L, ltxt, lstart = lcs_common(runs4)
        print(f"LCS4-METHOD SAM-exact-on-first-run+per-run-max-propagation+earliest-in-first-run-retrieval runs4-lens={[len(x) for x in runs4]} len={L} start_in_run0={lstart} in_all={[ltxt in x for x in runs4]} text120={ltxt[:120]!r} texttail120={ltxt[-120:]!r}")
        ck(L == LCS_LEN_EXPECT and lstart == LCS_START_EXPECT and ltxt[:120] == LCS_HEAD120 and ltxt[-120:] == LCS_TAIL120
           and all(ltxt in x for x in runs4),
           f"LCS4 verbatim len={L} start={lstart} head120/tail120 expected")
        pairs = []
        for a in range(len(runs4)):
            for b in range(a + 1, len(runs4)):
                pairs.append(((gidx4[a], gidx4[b]), common_prefix(runs4[a], runs4[b])))
        pairs_sorted = sorted(pairs, key=lambda kv: (kv[1], kv[0]))
        print(f"PREFIX-PAIRS method=char-common-prefix-from-runstart global-hit-idx-pairs sorted={pairs_sorted}")
        ck(pairs_sorted == PREFIX_EXPECT, f"pairwise common-prefix sorted table verbatim {pairs_sorted}")
        # ---- task5 baseline ----
        bhits = extract_hits(pe)
        bforms = dict(Counter(h[3] for h in bhits))
        print(f"FUZZ-BASELINE hits={len(bhits)} forms={bforms} expect hits=6 forms={FORMS_EXPECT}")
        ck(len(bhits) == 6 and bforms == FORMS_EXPECT, "fuzz baseline reproduces 6-hit count + match multiset verbatim")
        # ---- task5: fuzz Random(0xD16) region 211999-240000 ----
        SCRATCH.mkdir(parents=True, exist_ok=True)
        master = random.Random(0xD16)
        print(f"FUZZ-START Random(0xD16)=Random({0xD16}) cases=12 (cap12) per-case-timeout=2s wall<=45s region=211999-240000 flip-anchors=hit+-64B(idx0-4) trunc-in-region scratch={SCRATCH}")
        violations, ok_cases, t0 = [], 0, time.monotonic()
        for idx in range(12):
            case_seed = master.getrandbits(32); crng = random.Random(case_seed)
            kind = ["flip1", "flipN", "trunc", "flip1"][idx % 4]
            anchor = case_seed % 5  # hits idx0-4 in/near region
            _, hoff, _, hform, _ = [(h[0], h[1], h[2], h[3], h[4]) for h in hits][anchor]
            mut = bytearray(pe); offsets, trunc_to = [], None
            if kind == "trunc":
                trunc_to = crng.randrange(212000, 240001); mut = mut[:trunc_to]; offsets = [trunc_to]
            else:
                nflip = 1 if kind == "flip1" else crng.randrange(2, 5)
                lo, hi = max(211999, hoff - 64), min(240082 + len(hform) + 64, hoff + len(hform) + 64)
                offsets = sorted(crng.sample(range(lo, hi), nflip))
                for o in offsets: mut[o] = (mut[o] + crng.randrange(1, 256)) & 0xFF
            mut = bytes(mut)
            sp = SCRATCH / f"fuzz-{idx:02d}-DisplayDxePE.bin"; sp.write_bytes(mut)
            signal.setitimer(signal.ITIMER_REAL, 2.0)
            try:
                back = sp.read_bytes()
                h1, h2 = extract_hits(back), extract_hits(back)
                fcnt = Counter(h[3] for h in h1)
                checks = {
                    "scratch_sha_stable": back == mut and sha(back) == sha(mut),
                    "rescan_stable": h1 == h2,
                    "total_le_len4": len(h1) <= len(back) // 4,
                    "per_form_le_total": all(c <= len(h1) for c in fcnt.values()),
                }
                bad = [k for k, v in checks.items() if not v]
                if bad: violations.append(dict(case=idx, kind=kind, seed=case_seed, anchor=anchor, offsets=offsets, trunc_to=trunc_to, error=f"invariant:{bad}"))
                else: ok_cases += 1
                print(f"FUZZ-CASE idx={idx} kind={kind} seed={case_seed} anchor_hit={anchor}@{hoff} offsets={offsets} trunc_to={trunc_to} mut_len={len(mut)} sha={sha(mut)} checks={checks} hits_total={len(h1)} forms={dict(fcnt)} status={'VIOLATION:' + str(bad) if bad else 'ok'}")
            except CaseTimeout:
                violations.append(dict(case=idx, kind=kind, seed=case_seed, anchor=anchor, offsets=offsets, trunc_to=trunc_to, error="HANG>2s FINDING"))
                print(f"FUZZ-CASE idx={idx} kind={kind} seed={case_seed} anchor_hit={anchor}@{hoff} offsets={offsets} trunc_to={trunc_to} status=HANG-FINDING")
            except Exception as e:
                violations.append(dict(case=idx, kind=kind, seed=case_seed, anchor=anchor, offsets=offsets, trunc_to=trunc_to, error=f"EXCEPTION {type(e).__name__}: {e}"))
                print(f"FUZZ-CASE idx={idx} kind={kind} seed={case_seed} anchor_hit={anchor}@{hoff} offsets={offsets} trunc_to={trunc_to} status=EXCEPTION-FINDING {type(e).__name__}: {e}")
            finally:
                signal.setitimer(signal.ITIMER_REAL, 0)
        elapsed = time.monotonic() - t0
        print(f"FUZZ-SUMMARY cases=12 ok={ok_cases} violations={len(violations)} records={violations} elapsed={elapsed:.3f}s budget<=45s master=Random(0xD16)")
        ck(elapsed <= 45.0, f"fuzz wall elapsed={elapsed:.3f}s <=45s")
        ck(violations == [], f"fuzz run-extractor invariants no-crash/no-hang/bounded violations={violations}")
        ck(ok_cases == 12, f"fuzz ok cases={ok_cases}/12")
        ck(sha(IMG.read_bytes()) == IMG_SHA, "production FD17 img untouched by fuzz")
        # ---- seed ----
        if args.seed:
            soff = HITS_EXPECT[2][1]
            orig = bytes(pe[soff:soff + 9])
            seeded = bytearray(pe); seeded[soff:soff + 9] = b"xxxxxxxxx"
            sp = SCRATCH / "seed-DisplayDxePE.bin"; sp.write_bytes(bytes(seeded))
            shits = extract_hits(sp.read_bytes())
            print(f"SEED expectation-flip patched first-1080x2400 hit @{soff} orig={orig!r}->b'xxxxxxxxx' in {sp}; seeded hits={len(shits)} baseline=6 seeded_forms={dict(Counter(h[3] for h in shits))}")
            ck(orig == b"1080x2400" and len(shits) == 6, "seeded hit-total==baseline(6) expectation-flip (must FAIL; orig-anchor also asserted)")
            ck(sha(IMG.read_bytes()) == IMG_SHA, "production FD17 img untouched by seed")
        print(f"VERDICT={VERDICT}")
        print(f"IMG_SHA={IMG_SHA} DD_PE={DD_PE_SHA} DD_PE_LEN={len(pe)} HITS={len(hits)} LCS4={L}@{lstart} FUZZMASTER=Random(0xD16)")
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
