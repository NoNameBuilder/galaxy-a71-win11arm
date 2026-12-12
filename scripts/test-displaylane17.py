#!/usr/bin/env python3
"""DISPLAYLANE17 harness (stdlib only, read-only, nice -n 10, fuzz <=45s).

PanelName census inside DisplayDxe PE (all XML panel runs).
Parser reuse basis (quoted): sha/ck/a8/find_all/embedded/fv_start/walk/
inner_of/pe_of verbatim-pattern from scripts/test-displaylane16.py:79-130
(itself based on scripts/test-displaylane15.py:80-131 <- lane14:73-124 <-
lane13:76-127 <- lane12:114-165 <- lane11:63-114 <- lane10:111-162 <-
lane9:63-114 <- lane8:65-110 <- lane7:64-103 / lane6:58-97 /
test-fd2bin1.py:81-131: Android boot header v1 kernel@gzip2048, BootShim
464B + FD, LZMA FORMAT_ALONE FV_IMAGE 9E21FD93-... decompress, FFS walk
base 8, UI name section 0x15, PE32 section 0x10). Run-extractor reuse
basis (quoted): extract_hits + ARE4/URE3/RUNRE from
scripts/test-displaylane16.py:131-147 (A-runs maximal printable
[0x20-0x7e] >=4 chars; U-runs >=3 chars of whole-blob utf-16-le
(errors=ignore); regex [0-9]{3,4}[xX][0-9]{3,4} finditer per run text).
Fuzz reuse basis (quoted): CaseTimeout + signal.setitimer per-case <=2s
pattern from scripts/test-displaylane16.py:74-77,275-325 (Random(0xD16)
in lane16; here Random(0xD17)).
Task2 method: byte-substring <PanelName> count (A-form bytes) + value
regex <PanelName>([^<]*)</PanelName> on whole-PE latin-1 decode.
Task3 method: maximal A-run (>=4) containing each occurrence; resolution
values = RUNRE findall in that whole run text (no +-2500B window).
Task4 method: maximal A-runs with length>=500 chars whose text contains
<?xml anywhere (starting-with count also logged).
--seed expectation-flip: patch scratch PE first <PanelName> tag first
letter, assert seeded substring count==baseline -> must FAIL rc1.
Scratch tmp/phase-displaylane17/ self-cleaned + verified absent every run.
"""
import argparse, hashlib, lzma, random, re, shutil, signal, struct, sys, time, uuid, zlib
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-displaylane17"
IMG = ROOT / "out/Mu-hakios-fd17.img"

IMG_SHA = "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56"
FD_SHA = "1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c"
INNER_SHA = "060d51b06c20b12bed205ba3976d169ab075401fdbfc6031da4d8016b21bcfbc"
DD_GUID, DD_TYPE, DD_FFS, DD_PE_LEN = "4138022F-06C7-4F79-9C94-7E33B511A4E7", 0x07, 323770, 323584
DD_PE_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
VERDICT = "DISPLAYLANE17-DD323584B-D4C6D9B0-PANEL6-AMB1-XML6"
FV_GUID = uuid.UUID("9E21FD93-9C72-4C15-8C4B-E77F1DB2D792")
fails = []

RUNRE = re.compile(r"[0-9]{3,4}[xX][0-9]{3,4}")
ARE4 = re.compile(rb"[\x20-\x7e]{4,}")
URE3 = re.compile(r"[\x20-\x7e]{3,}")
PANELRE = re.compile(r"<PanelName>([^<]*)</PanelName>")
SIX_OFFSETS_LANE16 = [211999, 224582, 230157, 235158, 240082, 244978]
SIX_RUNSTARTS_LANE16 = [211892, 224460, 230033, 235034, 239958, 244854]
PANEL_EXPECT = [(211934, "VirtioDSI"), (224498, "AMS622MR01"), (230071, "AMB667UM06"),
                (235072, "AMS667UK01"), (239996, "AMS646UJ01"), (244892, "AMS670TA01")]
DISTINCT_EXPECT = ["AMB667UM06", "AMS622MR01", "AMS646UJ01", "AMS667UK01", "AMS670TA01", "VirtioDSI"]
# (paneloff, value, runstart, runend, [resolutions in run])
PERPANEL_EXPECT = [
    (211934, "VirtioDSI", 211892, 213851, ["640x480"]),
    (224498, "AMS622MR01", 224460, 226558, ["1080x1920"]),
    (230071, "AMB667UM06", 230033, 232374, ["1080x2400"]),
    (235072, "AMS667UK01", 235034, 237375, ["1080x2400"]),
    (239996, "AMS646UJ01", 239958, 242299, ["1080x2400"]),
    (244892, "AMS670TA01", 244854, 247193, ["1080x2400"]),
]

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
    """Hits: (scan, matchoff, runstart, form, runlen, runtext) sorted by matchoff (lane16 basis)."""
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

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true"); args = ap.parse_args()
    try:
        ck(IMG.exists(), f"exists {IMG}")
        if fails: raise SystemExit(2)
        signal.signal(signal.SIGALRM, _alarm)
        # ---- task1: img + PE + six-offset drift ----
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
        print(f"PE-EXTRACT DisplayDxe guid={r['guid']} type={hex(r['type'])} FFS={r['size']} row_inner_off={r['off']} PElen={len(pe)} PEsha={sha(pe)} PEinneroff={pe_off} MATCH-lane16={match} drift=MATCH-no-drift")
        ck(match, f"DisplayDxe PE len=323584 sha={DD_PE_SHA} vs lane16 MATCH={match} (drift headline)")
        hits = extract_hits(pe)
        hit_offs = [h[1] for h in hits]
        print(f"DRIFT six-offsets actual={hit_offs} lane16={SIX_OFFSETS_LANE16} eq={hit_offs == SIX_OFFSETS_LANE16}")
        ck(hit_offs == SIX_OFFSETS_LANE16, f"six resolution offsets vs lane16 drift-check {hit_offs}")
        # ---- task2: PanelName census whole-PE ----
        print("PANEL-METHOD substring=<PanelName>-bytes value-regex=<PanelName>([^<]*)</PanelName>-on-latin1-decode")
        offs, vals = panels_of(pe)
        for o, v in vals:
            print(f"PANELNAME offset={o} value={v}")
        distinct = sorted(set(v for _, v in vals))
        amb_n = sum(1 for _, v in vals if v.startswith("AMB"))
        ams_n = sum(1 for _, v in vals if v.startswith("AMS"))
        print(f"PANELNAME-TOTAL substring_count={len(offs)} regex_values={len(vals)} distinct_count={len(distinct)} distinct_sorted={distinct} AMB-prefix={amb_n} AMS-prefix={ams_n}")
        ck(offs == [o for o, _ in PANEL_EXPECT] and vals == PANEL_EXPECT,
           f"PanelName census verbatim substring={len(offs)} values={vals}")
        ck(distinct == DISTINCT_EXPECT and len(distinct) <= 15, f"distinct PanelName values verbatim {distinct} expect={DISTINCT_EXPECT}")
        # ---- task3: per-panel resolution via maximal run ----
        runs = a_runs(pe)
        perpanel, n2400 = [], 0
        for o, v in vals:
            cont = [(s, e, t) for s, e, t in runs if s <= o < e]
            if cont:
                s, e, t = cont[0]
                res = RUNRE.findall(t)
            else:
                s, e, res = None, None, []
            perpanel.append((o, v, s, e, res))
            if "1080x2400" in res: n2400 += 1
            print(f"PERPANEL offset={o} panel={v} run=[{s},{e}) resolutions={res}")
        print(f"PERPANEL-TOTAL panels={len(perpanel)} with-1080x2400={n2400} expect-table={PERPANEL_EXPECT}")
        ck(perpanel == PERPANEL_EXPECT and n2400 == 4,
           f"per-panel resolution table verbatim + 1080x2400 panels={n2400} expect=4")
        # ---- task4: XML-run census ----
        xmlruns = [(s, e, t) for s, e, t in runs if e - s >= 500 and "<?xml" in t]
        starts = sorted(s for s, _, _ in xmlruns)
        starting = sum(1 for _, _, t in xmlruns if t.startswith("<?xml"))
        notin = [s for s in starts if s not in SIX_RUNSTARTS_LANE16]
        print(f"XMLRUN-METHOD maximal-A-runs len>=500 containing-<?xml-anywhere starts={starts} lens={[e - s for s, e, _ in xmlruns]} starting-with-count={starting}")
        print(f"XMLRUN-TOTAL count={len(xmlruns)} notin-lane16-six count={len(notin)} starts-notin={notin[:10]} lane16-six={SIX_RUNSTARTS_LANE16}")
        ck(starts == SIX_RUNSTARTS_LANE16 and starting == 6 and notin == [],
           f"XML runs verbatim starts={starts} notin-six={notin} expect six-starts/starting6/notin0")
        # ---- task5 baseline ----
        boffs, bvals = panels_of(pe)
        print(f"FUZZ-BASELINE substring_count={len(boffs)} values={bvals} expect-baseline-substring=6 values-eq={bvals == PANEL_EXPECT}")
        ck(len(boffs) == 6 and bvals == PANEL_EXPECT, "fuzz baseline reproduces PanelName-count(6)+values verbatim")
        # ---- task5: fuzz Random(0xD17) XML region 200000-250000 ----
        SCRATCH.mkdir(parents=True, exist_ok=True)
        master = random.Random(0xD17)
        print(f"FUZZ-START Random(0xD17)=Random({0xD17}) cases=12 (cap12) per-case-timeout=2s wall<=45s region=200000-250000 scratch={SCRATCH}")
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
                p1o, p1v = panels_of(back); p2o, p2v = panels_of(back)
                checks = {
                    "scratch_sha_stable": back == mut and sha(back) == sha(mut),
                    "rescan_stable": (p1o, p1v) == (p2o, p2v),
                    "substring_le_len11": len(p1o) <= len(back) // 11,
                    "values_le_substring": len(p1v) <= len(p1o),
                }
                bad = [k for k, v in checks.items() if not v]
                if bad: violations.append(dict(case=idx, kind=kind, seed=case_seed, offsets=offsets, trunc_to=trunc_to, error=f"invariant:{bad}"))
                else: ok_cases += 1
                print(f"FUZZ-CASE idx={idx} kind={kind} seed={case_seed} offsets={offsets} trunc_to={trunc_to} mut_len={len(mut)} sha={sha(mut)} checks={checks} substring={len(p1o)} values={len(p1v)} status={'VIOLATION:' + str(bad) if bad else 'ok'}")
            except CaseTimeout:
                violations.append(dict(case=idx, kind=kind, seed=case_seed, offsets=offsets, trunc_to=trunc_to, error="HANG>2s FINDING"))
                print(f"FUZZ-CASE idx={idx} kind={kind} seed={case_seed} offsets={offsets} trunc_to={trunc_to} status=HANG-FINDING")
            except Exception as e:
                violations.append(dict(case=idx, kind=kind, seed=case_seed, offsets=offsets, trunc_to=trunc_to, error=f"EXCEPTION {type(e).__name__}: {e}"))
                print(f"FUZZ-CASE idx={idx} kind={kind} seed={case_seed} offsets={offsets} trunc_to={trunc_to} status=EXCEPTION-FINDING {type(e).__name__}: {e}")
            finally:
                signal.setitimer(signal.ITIMER_REAL, 0)
        elapsed = time.monotonic() - t0
        print(f"FUZZ-SUMMARY cases=12 ok={ok_cases} violations={len(violations)} records={violations} elapsed={elapsed:.3f}s budget<=45s master=Random(0xD17)")
        ck(elapsed <= 45.0, f"fuzz wall elapsed={elapsed:.3f}s <=45s")
        ck(violations == [], f"fuzz PanelName-extractor invariants no-crash/no-hang/bounded violations={violations}")
        ck(ok_cases == 12, f"fuzz ok cases={ok_cases}/12")
        ck(sha(IMG.read_bytes()) == IMG_SHA, "production FD17 img untouched by fuzz")
        # ---- seed ----
        if args.seed:
            soff = PANEL_EXPECT[0][0]
            orig = bytes(pe[soff:soff + 11])
            seeded = bytearray(pe); seeded[soff:soff + 11] = b"<XanelName>"
            sp = SCRATCH / "seed-DisplayDxePE.bin"; sp.write_bytes(bytes(seeded))
            soffs, svals = panels_of(sp.read_bytes())
            print(f"SEED expectation-flip patched first-<PanelName> tag @{soff} orig={orig!r}->b'<XanelName>' in {sp}; seeded substring={len(soffs)} values={len(svals)} baseline-substring=6 seeded_values={svals}")
            ck(orig == b"<PanelName>" and len(soffs) == 6, "seeded PanelName substring==baseline(6) expectation-flip (must FAIL; orig-anchor also asserted)")
            ck(sha(IMG.read_bytes()) == IMG_SHA, "production FD17 img untouched by seed")
        print(f"VERDICT={VERDICT}")
        print(f"IMG_SHA={IMG_SHA} DD_PE={DD_PE_SHA} DD_PE_LEN={len(pe)} PANELS={len(vals)} DISTINCT={len(distinct)} XMLRUNS={len(xmlruns)} FUZZMASTER=Random(0xD17)")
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
