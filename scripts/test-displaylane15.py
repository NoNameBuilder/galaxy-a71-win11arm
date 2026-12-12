#!/usr/bin/env python3
"""DISPLAYLANE15 harness (stdlib only, read-only, nice -n 10, fuzz <=45s).

Six resolution-run table (offsets/forms/contexts) inside DisplayDxe PE.
Parser reuse basis (quoted): sha/ck/a8/find_all/embedded/fv_start/walk/
inner_of/pe_of verbatim-pattern from scripts/test-displaylane14.py:73-124
(itself based on scripts/test-displaylane13.py:76-127 <- lane12:114-165 <-
lane11:63-114 <- lane10:111-162 <- lane9:63-114 <- lane8:65-110 <-
lane7:64-103 / lane6:58-97 / test-fd2bin1.py:81-131: Android boot header
v1 kernel@gzip2048, BootShim 464B + FD, LZMA FORMAT_ALONE FV_IMAGE
9E21FD93-... decompress, FFS walk base 8, UI name section 0x15, PE32
section 0x10). Run-census reuse basis (quoted): run_census/ARE/URE/RUNRE
from scripts/test-displaylane14.py:136-145 (A-runs maximal printable
[0x20-0x7e] >=4 chars; U-runs maximal [0x20-0x7e] >=3 chars of whole-blob
utf-16-le(errors=ignore) decode; regex [0-9]{3,4}[xX][0-9]{3,4}
finditer per run text). Fuzz reuse basis (quoted): CaseTimeout +
signal.setitimer per-case <=2s pattern from scripts/test-displaylane14.py:
68-71,226-280 (Random(0xD14) in lane14; here Random(0xD15)).
Task2 hit PE-offset = match-start byte offset in PE (run-start also logged).
Task3 neighbor method: byte window [matchstart-64, matchend+64) clipped to
blob; runs extracted from that slice (A>=6 printable bytes, U>=4 chars of
slice utf-16-le decode), sorted by (interval-gap-to-match, start), top<=6;
token counts = summed CI substring occurrences over those top runs.
Task4 thirds: bucket = min(offset*3//323584, 2) == plain offset/323584
fraction thirds 0-1/3, 1/3-2/3, 2/3-1; PE-offset only, no section claim.
--seed expectation-flip: patch scratch PE first 1080x2400 hit bytes to
xxxxxxxxx, assert seeded hit-total==baseline(6) -> must FAIL rc1.
Scratch tmp/phase-displaylane15/ self-cleaned + verified absent every run.
"""
import argparse, hashlib, lzma, random, re, shutil, signal, struct, sys, time, uuid, zlib
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-displaylane15"
IMG = ROOT / "out/Mu-hakios-fd17.img"

IMG_SHA = "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56"
FD_SHA = "1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c"
INNER_SHA = "060d51b06c20b12bed205ba3976d169ab075401fdbfc6031da4d8016b21bcfbc"
DD_GUID, DD_TYPE, DD_FFS, DD_PE_LEN = "4138022F-06C7-4F79-9C94-7E33B511A4E7", 0x07, 323770, 323584
DD_PE_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
VERDICT = "DISPLAYLANE15-DD323584B-D4C6D9B0-SIXRUNS-ALLA-1080X2400X4-THIRDS015"
FV_GUID = uuid.UUID("9E21FD93-9C72-4C15-8C4B-E77F1DB2D792")
fails = []

RUNRE = re.compile(r"[0-9]{3,4}[xX][0-9]{3,4}")
ARE4 = re.compile(rb"[\x20-\x7e]{4,}")
URE3 = re.compile(r"[\x20-\x7e]{3,}")
ARE6 = re.compile(rb"[\x20-\x7e]{6,}")
URE4 = re.compile(r"[\x20-\x7e]{4,}")
# (scan, matchoff, runstart, form, runlen) sorted by matchoff
HITS_EXPECT = [
    ("A", 211999, 211892, "640x480", 1959),
    ("A", 224582, 224460, "1080x1920", 2098),
    ("A", 230157, 230033, "1080x2400", 2341),
    ("A", 235158, 235034, "1080x2400", 2341),
    ("A", 240082, 239958, "1080x2400", 2341),
    ("A", 244978, 244854, "1080x2400", 2339),
]
FORMS_EXPECT = {"1080x2400": 4, "1080x1920": 1, "640x480": 1}
GAPS_CONSEC_EXPECT = [5001, 4924, 4896]
GAPS_ALLPAIRS_EXPECT = [4896, 4924, 5001, 9820, 9925, 14821]
THIRDS_EXPECT = [0, 1, 5]
TOKENS = ["panel", "Display", "Mode", "1080", "2400", "4096"]
NEIGH_TOKENS_EXPECT = [
    {"panel": 4, "Display": 0, "Mode": 1, "1080": 0, "2400": 0, "4096": 0},
    {"panel": 4, "Display": 0, "Mode": 1, "1080": 1, "2400": 0, "4096": 0},
    {"panel": 4, "Display": 0, "Mode": 1, "1080": 1, "2400": 1, "4096": 0},
    {"panel": 4, "Display": 0, "Mode": 1, "1080": 1, "2400": 1, "4096": 0},
    {"panel": 4, "Display": 0, "Mode": 1, "1080": 1, "2400": 1, "4096": 0},
    {"panel": 4, "Display": 0, "Mode": 1, "1080": 1, "2400": 1, "4096": 0},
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
    """Hits: (scan, matchoff, runstart, form, runlen, runtext) sorted by matchoff.
    A-runs >=4 printable bytes; U-runs >=3 chars of utf16le(ignore) decode
    (U matchoff = decoded-char-index*2); RUNRE finditer per run text."""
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
def neighbors(blob, hoff, hend):
    """Slice-window [hoff-64,hend+64) runs A>=6/U>=4, gap-sorted, top<=6.
    Returns (top_list, window_a, window_b)."""
    a, b = max(0, hoff - 64), min(len(blob), hend + 64)
    win = blob[a:b]
    out = []
    for mm in ARE6.finditer(win):
        out.append(("A", a + mm.start(), a + mm.end(), mm.group().decode("ascii")))
    uw = win.decode("utf-16-le", "ignore")
    for mm in URE4.finditer(uw):
        out.append(("U", a + mm.start() * 2, a + mm.end() * 2, mm.group()))
    def gap(n):
        s, e = n[1], n[2]
        return 0 if (s < hend and hoff < e) else (hoff - e if e <= hoff else s - hend)
    out.sort(key=lambda n: (gap(n), n[1]))
    return out[:6], a, b

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true"); args = ap.parse_args()
    try:
        ck(IMG.exists(), f"exists {IMG}")
        if fails: raise SystemExit(2)
        signal.signal(signal.SIGALRM, _alarm)
        # ---- task1: img + DisplayDxe PE ----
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
        print(f"PE-EXTRACT DisplayDxe guid={r['guid']} type={hex(r['type'])} FFS={r['size']} row_inner_off={r['off']} PElen={len(pe)} PEsha={sha(pe)} PEinneroff={pe_off} MATCH-lane14={match} drift=MATCH-no-drift")
        ck(match, f"DisplayDxe PE len=323584 sha={DD_PE_SHA} vs lane14 MATCH={match}")
        # ---- task2: six-run table ----
        print(f"SIXRUN-METHOD A-runs>=4/U-runs>=3 (lane14 basis quoted docstring) regex={RUNRE.pattern} hitPE-offset=match-start runstart-also-logged full-runtext<=160c-logged")
        hits = extract_hits(pe)
        table = [(h[0], h[1], h[2], h[3], h[4]) for h in hits]
        forms = dict(Counter(h[3] for h in hits))
        for idx, h in enumerate(hits):
            frac = h[1] / len(pe); third = min(h[1] * 3 // len(pe), 2)
            print(f"SIXRUN idx={idx} scan={h[0]} matchoff={h[1]} runstart={h[2]} form={h[3]} runlen={h[4]} frac={frac:.6f} third={third} runtext160={h[5][:160]!r} truncated={len(h[5]) > 160}")
        drift = f"DRIFT hits={len(hits)} forms={forms} expect hits=6 forms={FORMS_EXPECT}"
        print(f"SIXRUN-TOTAL count={len(hits)} forms={forms} table={table}")
        ck(len(hits) == 6 and forms == FORMS_EXPECT and table == HITS_EXPECT,
           f"six-run table verbatim count=6 multiset={FORMS_EXPECT} ({drift})")
        for idx, h in enumerate(hits):
            anchored = h[5] == pe[h[2]:h[2] + h[4]].decode("ascii") if h[0] == "A" else h[5] == pe[h[2]:h[2] + h[4] * 2].decode("utf-16-le", "ignore")
            ck(anchored and pe[h[1]:h[1] + len(h[3])].decode("ascii") == h[3],
               f"SIXRUN idx={idx} runtext==PE-bytes-at-runstart/runlen and match-bytes==form")
        # ---- task3: neighbors + tokens + gaps ----
        print("NEIGH-METHOD window=[matchstart-64,matchend+64) slice-runs A>=6/U>=4 sort=(gap,start) top<=6 tokenCI-counts-over-top-runs")
        for idx, h in enumerate(hits):
            top, wa, wb = neighbors(pe, h[1], h[1] + len(h[3]))
            print(f"NEIGHBORS idx={idx} form={h[3]} matchoff={h[1]} window=[{wa},{wb}) n_top={len(top)}")
            for scan, s, e, txt in top:
                print(f"NEIGHBOR idx={idx} scan={scan} start={s} end={e} text={txt!r}")
            tcnt = {tok: sum(len(re.findall(tok, txt, re.I)) for _, _, _, txt in top) for tok in TOKENS}
            print(f"NEIGH-TOKENS idx={idx} form={h[3]} counts={tcnt} expect={NEIGH_TOKENS_EXPECT[idx]}")
            ck(tcnt == NEIGH_TOKENS_EXPECT[idx], f"neighbor tokens idx={idx} verbatim {tcnt}")
            ck(len(top) <= 6 and [(t[0], t[1]) for t in top] == [("A", h[1] - 64)],
               f"neighbor top idx={idx} =[(A,{h[1] - 64})] actual={[(t[0], t[1]) for t in top]}")
        offs2400 = [h[1] for h in hits if h[3] == "1080x2400"]
        consec = [b - a for a, b in zip(offs2400, offs2400[1:])]
        allpairs = sorted(b - a for i, a in enumerate(offs2400) for b in offs2400[i + 1:])
        print(f"GAPS-1080x2400 offs={offs2400} consecutive-diffs={consec} allpairs-sorted={allpairs}")
        ck(consec == GAPS_CONSEC_EXPECT and allpairs == GAPS_ALLPAIRS_EXPECT,
           f"gaps verbatim consec={consec} allpairs={allpairs}")
        # ---- task4: thirds (PE-offset only) ----
        thirds = [0, 0, 0]
        for h in hits: thirds[min(h[1] * 3 // len(pe), 2)] += 1
        print(f"THIRDS method=offset/323584-plain-division bucket=min(off*3//323584,2) counts[0-1/3,1/3-2/3,2/3-1]={thirds} per-hit-fracs={[round(h[1] / len(pe), 6) for h in hits]} PE-offset-only-no-section-claim")
        ck(thirds == THIRDS_EXPECT, f"thirds counts {thirds} expect={THIRDS_EXPECT}")
        # ---- task5 baseline ----
        bhits = extract_hits(pe)
        btable = [(h[0], h[1], h[2], h[3], h[4]) for h in bhits]
        print(f"FUZZ-BASELINE hits={len(bhits)} forms={dict(Counter(h[3] for h in bhits))} table_eq_task2={btable == HITS_EXPECT}")
        ck(len(bhits) == 6 and btable == HITS_EXPECT, "fuzz baseline reproduces six-run table (6) verbatim")
        # ---- task5: fuzz Random(0xD15) in hit neighborhoods ----
        SCRATCH.mkdir(parents=True, exist_ok=True)
        master = random.Random(0xD15)
        print(f"FUZZ-START Random(0xD15)=Random({0xD15}) cases=12 (cap12) per-case-timeout=2s wall<=45s mutations-in-hit+-64B-neighborhoods scratch={SCRATCH}")
        violations, ok_cases, t0 = [], 0, time.monotonic()
        for idx in range(12):
            case_seed = master.getrandbits(32); crng = random.Random(case_seed)
            kind = ["flip1", "flipN", "trunc", "flip1"][idx % 4]
            anchor = case_seed % 6
            _, hoff, _, hform, _ = HITS_EXPECT[anchor]
            na, nb = max(0, hoff - 64), min(len(pe), hoff + len(hform) + 64)
            mut = bytearray(pe); offsets, trunc_to = [], None
            if kind == "trunc":
                trunc_to = crng.randrange(hoff, min(len(pe), hoff + 128)); mut = mut[:trunc_to]; offsets = [trunc_to]
            else:
                nflip = 1 if kind == "flip1" else crng.randrange(2, 5)
                offsets = sorted(crng.sample(range(na, nb), nflip))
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
        print(f"FUZZ-SUMMARY cases=12 ok={ok_cases} violations={len(violations)} records={violations} elapsed={elapsed:.3f}s budget<=45s master=Random(0xD15)")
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
        print(f"IMG_SHA={IMG_SHA} DD_PE={DD_PE_SHA} DD_PE_LEN={len(pe)} HITS={len(hits)} THIRDS={thirds} FUZZMASTER=Random(0xD15)")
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
