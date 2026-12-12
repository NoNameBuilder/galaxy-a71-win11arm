#!/usr/bin/env python3
"""DISPLAYLANE14 harness (stdlib only, read-only, nice -n 10, fuzz <=45s).

DisplayDxe PE resolution-run census + u32 context windows at pair offsets.
Parser reuse basis (quoted): sha/ck/a8/find_all/embedded/fv_start/walk/
inner_of/pe_of verbatim-pattern from scripts/test-displaylane13.py:76-127
(itself based on scripts/test-displaylane12.py:114-165 <- lane11:63-114 <-
lane10:111-162 <- lane9:63-114 <- lane8:65-110 <- lane7:64-103 /
lane6:58-97 / test-fd2bin1.py:81-131: Android boot header v1
kernel@gzip2048, BootShim 464B + FD, LZMA FORMAT_ALONE FV_IMAGE
9E21FD93-... decompress, FFS walk base 8, UI name section 0x15, PE32
section 0x10). Pair-scan reuse (quoted): pair_scan from
scripts/test-displaylane13.py:128-143 (aligned u32 stride4 consecutive
pairs, both in value set). Fuzz reuse basis (quoted): CaseTimeout +
signal.setitimer per-case <=2s pattern from scripts/test-displaylane13.py:
71-74,219-270 (Random(0xD13) in lane13; here Random(0xD14)).
Task2 windows: u32LE stride4 starting at window start; [3712-32,3712+64)
and [3728-32,3728+64) overlap -> merged pre-asserted; third window kept.
Inset set per task2 = {4096,1080,800,600,1920,2400,640,480}.
Task3 run method: A-runs = maximal printable-ASCII [0x20-0x7e] byte runs
>=4 chars (decode ascii); U-runs = maximal [0x20-0x7e] runs >=3 chars in
whole-blob utf-16-le decode (errors=ignore); regex [0-9]{3,4}[xX][0-9]
{3,4} finditer per run text, exact-case forms counted per scan.
Task4 coincidence baseline arithmetic only: aligned windows / 2^32.
--seed expectation-flip: patch scratch PE @4096 with \\x00\\x004096x1080
\\x00\\x00, assert seeded run-total==baseline(6) -> must FAIL rc1.
Scratch tmp/phase-displaylane14/ self-cleaned + verified absent every run.
"""
import argparse, hashlib, lzma, random, re, shutil, signal, struct, sys, time, uuid, zlib
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-displaylane14"
IMG = ROOT / "out/Mu-hakios-fd17.img"

IMG_SHA = "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56"
FD_SHA = "1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c"
INNER_SHA = "060d51b06c20b12bed205ba3976d169ab075401fdbfc6031da4d8016b21bcfbc"
DD_GUID, DD_FFS, DD_PE_LEN = "4138022F-06C7-4F79-9C94-7E33B511A4E7", 323770, 323584
DD_PE_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
VERDICT = "DISPLAYLANE14-DD323584B-D4C6D9B0-RUN6-1080X2400X4-4096ALIGN18"
FV_GUID = uuid.UUID("9E21FD93-9C72-4C15-8C4B-E77F1DB2D792")
fails = []

PAIR_VALUES = [4096, 1080, 800, 600, 1920, 2400, 640, 480, 1024, 768]
PAIR_SET = set(PAIR_VALUES)
INSET = {4096, 1080, 800, 600, 1920, 2400, 640, 480}
ORIG_WINDOWS = [(3712 - 32, 3712 + 64), (3728 - 32, 3728 + 64), (173792 - 32, 173792 + 64)]
MERGED_EXPECT = [(3680, 3792), (173760, 173856)]
MERGED_VALUES_EXPECT = [
    [0, 0, 0, 3014896, 523, 249856, 65536, 0, 4096, 4096, 0, 0, 4096, 4096, 0, 0, 0, 0, 323584, 4096, 0, 11, 0, 0, 0, 0, 0, 0],
    [4096, 2160, 3840, 2160, 2560, 1440, 1920, 1280, 1920, 1080, 1280, 720, 1886611780, 1148805484, 540697976, 1818845510, 1948279909, 1816338543, 543519599, 1852143205, 1230315636, 1952661855, 174421609, 1936278528],
]
ORIG_INSET_EXPECT = [5, 5, 4]
MERGED_INSET_EXPECT = [5, 4]
RUNRE = re.compile(r"[0-9]{3,4}[xX][0-9]{3,4}")
ARE = re.compile(rb"[\x20-\x7e]{4,}")
URE = re.compile(r"[\x20-\x7e]{3,}")
RUN_A_EXPECT = {"1080x2400": 4, "640x480": 1, "1080x1920": 1}
RUN_U_EXPECT = {}
RUN_FORMS_EXPECT = [("1080x2400", 4), ("1080x1920", 1), ("640x480", 1)]  # sort (-count,text)
CLASS_EXPECT = {"4096": (0, 0), "1080": (5, 2), "2400": (4, 1)}  # (match-level, distinct forms)
CLASS_ANY_EXPECT = (5, 2)
DATUM4096_COUNT = 18
DATUM4096_FIRST10 = [3712, 3716, 3728, 3732, 3756, 3852, 3948, 3956, 4024, 4032]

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
def pair_scan(blob):
    """Aligned u32 stride4 consecutive pairs, both in PAIR_SET (lane13 basis)."""
    vals = [struct.unpack_from("<I", blob, o)[0] for o in range(0, len(blob) - 3, 4)]
    cnt, first = {}, {}
    for i in range(len(vals) - 1):
        a, b = vals[i], vals[i + 1]
        if a in PAIR_SET and b in PAIR_SET:
            cnt[(a, b)] = cnt.get((a, b), 0) + 1
            lst = first.setdefault((a, b), [])
            if len(lst) < 3: lst.append(i * 4)
    return {p: (cnt[p], first[p]) for p in cnt}
def run_census(blob):
    """A-runs>=4 ascii-printable bytes; U-runs>=3 chars of utf16le(ignore) text.
    Returns (CounterA, CounterU, nAruns, nUruns) of RUNRE forms per scan."""
    aruns = ARE.findall(blob)
    uruns = URE.findall(blob.decode("utf-16-le", "ignore"))
    ca, cu = Counter(), Counter()
    for rb in aruns: ca.update(RUNRE.findall(rb.decode("ascii")))
    for t in uruns: cu.update(RUNRE.findall(t))
    return ca, cu, len(aruns), len(uruns)
def window_vals(blob, a, b):
    return [struct.unpack_from("<I", blob, o)[0] for o in range(a, b, 4)]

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
        match = (r["guid"] == DD_GUID and r["type"] == 0x07 and r["size"] == DD_FFS
                 and len(pe) == DD_PE_LEN and sha(pe) == DD_PE_SHA)
        print(f"PE-EXTRACT DisplayDxe guid={r['guid']} type={hex(r['type'])} FFS={r['size']} row_inner_off={r['off']} PElen={len(pe)} PEsha={sha(pe)} PEinneroff={pe_off} MATCH-lane13={match} drift=MATCH no-drift")
        ck(match, f"DisplayDxe PE len=323584 sha={DD_PE_SHA} vs lane13 MATCH={match}")
        # ---- task2: context windows (merged) ----
        merged = []
        for a, b in sorted(ORIG_WINDOWS):
            if merged and a < merged[-1][1]:
                merged[-1] = (merged[-1][0], max(merged[-1][1], b))
            else:
                merged.append((a, b))
        print(f"WINDOW-MERGE orig={ORIG_WINDOWS} merged={merged} (first-two-overlap-merged overlap=[3696,3776)) expect={MERGED_EXPECT}")
        ck(merged == MERGED_EXPECT, f"windows merged verbatim {merged}")
        for (a, b), exp in zip(ORIG_WINDOWS, ORIG_INSET_EXPECT):
            vals = window_vals(pe, a, b)
            n_in = sum(v in INSET for v in vals)
            print(f"WINDOW-ORIG [{a},{b}) n={len(vals)} inset_count={n_in} inset={sorted(INSET)} expect={exp}")
            ck(n_in == exp, f"origwindow [{a},{b}) inset={n_in} expect={exp}")
        for mi, ((a, b), expvals, expin) in enumerate(zip(merged, MERGED_VALUES_EXPECT, MERGED_INSET_EXPECT)):
            vals = window_vals(pe, a, b)
            n_in = sum(v in INSET for v in vals)
            fmt = [f"0x{v:08x}/{v}" for v in vals]
            print(f"WINDOW-VALUES merged#{mi} [{a},{b}) n={len(vals)} inset_count={n_in} values_hexdec={fmt}")
            ck(vals == expvals, f"mergedwindow#{mi} [{a},{b}) values verbatim dec={vals}")
            ck(n_in == expin, f"mergedwindow#{mi} [{a},{b}) inset={n_in} expect={expin}")
        # ---- task3: resolution-run census ----
        print(f"RUN-METHOD A=maximal-[0x20-0x7e]-byte-runs>=4chars U=maximal-[0x20-0x7e]-runs>=3chars-in-utf16le-ignore-decode regex={RUNRE.pattern} finditer-per-runtext exactcase-forms")
        ca, cu, nar, nur = run_census(pe)
        combined = ca + cu
        forms = sorted(combined.items(), key=lambda kv: (-kv[1], kv[0]))
        print(f"RUN-COUNTS A_runs={nar} U_runs={nur} A_total={sum(ca.values())} A_distinct={len(ca)} U_total={sum(cu.values())} U_distinct={len(cu)} TOTAL={sum(combined.values())}")
        ck(dict(ca) == RUN_A_EXPECT and dict(cu) == RUN_U_EXPECT, f"run counters verbatim A={dict(ca)} U={dict(cu)} expect A={RUN_A_EXPECT} U={RUN_U_EXPECT}")
        ck((nar, nur) == (1773, 12), f"run counts A_runs={nar} U_runs={nur} expect (1773,12)")
        for form, c in forms[:20]:
            print(f"RUN-FORM text={form!r} count={c} scan=A{ca.get(form, 0)}/U{cu.get(form, 0)}")
        print(f"RUN-FORMS-TOTAL distinct={len(forms)} (log cap20) forms_top20={forms[:20]}")
        ck(forms == RUN_FORMS_EXPECT and len(forms) <= 20, f"run distinct forms verbatim {forms} expect={RUN_FORMS_EXPECT}")
        for tok, exp in CLASS_EXPECT.items():
            ml = sum(c for t, c in combined.items() if tok in t)
            df = sum(1 for t in combined if tok in t)
            print(f"RUN-CLASS substring={tok} matchlevel={ml} distinctforms={df} expect={exp}")
            ck((ml, df) == exp, f"runclass {tok} (ml,df)=({ml},{df}) expect={exp}")
        ml_any = sum(c for t, c in combined.items() if any(tok in t for tok in ("4096", "1080", "2400")))
        df_any = sum(1 for t in combined if any(tok in t for tok in ("4096", "1080", "2400")))
        print(f"RUN-CLASS-ANY substrings=4096|1080|2400 matchlevel={ml_any} distinctforms={df_any} expect={CLASS_ANY_EXPECT}")
        ck((ml_any, df_any) == CLASS_ANY_EXPECT, f"runclass-any ({ml_any},{df_any}) expect={CLASS_ANY_EXPECT}")
        base_runtotal = sum(combined.values())
        # ---- task4: 4096 aligned datum whole-PE ----
        doffs = [o for o in range(0, len(pe) - 3, 4) if struct.unpack_from("<I", pe, o)[0] == 4096]
        wins32 = len(range(0, len(pe) - 3, 4))
        print(f"DATUM4096-ALIGNED windows={wins32} expected/value={wins32}/4294967296={wins32 / 2**32:.6g} arithmetic-only count={len(doffs)} first10={doffs[:10]}")
        ck(len(doffs) == DATUM4096_COUNT and doffs[:10] == DATUM4096_FIRST10,
           f"4096 aligned count={len(doffs)} first10={doffs[:10]} expect {DATUM4096_COUNT}/{DATUM4096_FIRST10}")
        # ---- task5 baseline: reproduce task3 run-count verbatim ----
        bca, bcu, _, _ = run_census(pe)
        print(f"FUZZ-BASELINE run-total A={sum(bca.values())} U={sum(bcu.values())} total={sum(bca.values()) + sum(bcu.values())} expect_task3 A={sum(ca.values())} U={sum(cu.values())} total={base_runtotal} counters_eq={dict(bca) == RUN_A_EXPECT and dict(bcu) == RUN_U_EXPECT}")
        ck(dict(bca) == RUN_A_EXPECT and dict(bcu) == RUN_U_EXPECT and sum(bca.values()) + sum(bcu.values()) == base_runtotal,
           "fuzz baseline reproduces task3 run-count verbatim")
        bscan = pair_scan(pe)
        print(f"FUZZ-BASELINE pairscan={bscan} expect_lane13top4096pair_count=2")
        ck(bscan.get((4096, 4096), (0, []))[0] == 2, "fuzz baseline pairscan lane13-token (4096,4096)x2")
        # ---- task5: fuzz Random(0xD14) -> pair/run scanners ----
        SCRATCH.mkdir(parents=True, exist_ok=True)
        master = random.Random(0xD14)
        print(f"FUZZ-START Random(0xD14)=Random({0xD14}) cases=12 (cap12) per-case-timeout=2s wall<=45s trunc>=4096 scratch={SCRATCH}")
        violations, ok_cases, t0 = [], 0, time.monotonic()
        for idx in range(12):
            case_seed = master.getrandbits(32); crng = random.Random(case_seed)
            kind = ["flip1", "flipN", "trunc", "flip1"][idx % 4]
            mut = bytearray(pe); offsets, trunc_to = [], None
            if kind == "trunc":
                trunc_to = crng.randrange(4096, len(pe)); mut = mut[:trunc_to]; offsets = [trunc_to]
            else:
                nflip = 1 if kind == "flip1" else crng.randrange(2, 9)
                offsets = sorted(crng.sample(range(len(pe)), nflip))
                for o in offsets: mut[o] = (mut[o] + crng.randrange(1, 256)) & 0xFF
            mut = bytes(mut)
            sp = SCRATCH / f"fuzz-{idx:02d}-DisplayDxePE.bin"; sp.write_bytes(mut)
            signal.setitimer(signal.ITIMER_REAL, 2.0)
            try:
                back = sp.read_bytes()
                sc1, sc2 = pair_scan(back), pair_scan(back)
                ra1 = run_census(back); ra2 = run_census(back)
                rtot = sum(ra1[0].values()) + sum(ra1[1].values())
                perpair_ok = all(c <= len(back) // 8 for c, _ in sc1.values())
                checks = {
                    "scratch_sha_stable": back == mut and sha(back) == sha(mut),
                    "pair_rescan_stable": sc1 == sc2,
                    "run_rescan_stable": ra1 == ra2,
                    "pair_perpair_le_len8": perpair_ok,
                    "run_total_le_len": rtot <= len(back),
                    "run_perform_le_total": all(c <= rtot for c in list(ra1[0].values()) + list(ra1[1].values())),
                }
                bad = [k for k, v in checks.items() if not v]
                if bad: violations.append(dict(case=idx, kind=kind, seed=case_seed, offsets=offsets, trunc_to=trunc_to, error=f"invariant:{bad}"))
                else: ok_cases += 1
                print(f"FUZZ-CASE idx={idx} kind={kind} seed={case_seed} offsets={offsets} trunc_to={trunc_to} mut_len={len(mut)} sha={sha(mut)} checks={checks} runtotal_AU=({sum(ra1[0].values())},{sum(ra1[1].values())}) pair4096x4096={sc1.get((4096, 4096), (0, []))[0]} status={'VIOLATION:' + str(bad) if bad else 'ok'}")
            except CaseTimeout:
                violations.append(dict(case=idx, kind=kind, seed=case_seed, offsets=offsets, trunc_to=trunc_to, error="HANG>2s FINDING"))
                print(f"FUZZ-CASE idx={idx} kind={kind} seed={case_seed} offsets={offsets} trunc_to={trunc_to} status=HANG-FINDING")
            except Exception as e:
                violations.append(dict(case=idx, kind=kind, seed=case_seed, offsets=offsets, trunc_to=trunc_to, error=f"EXCEPTION {type(e).__name__}: {e}"))
                print(f"FUZZ-CASE idx={idx} kind={kind} seed={case_seed} offsets={offsets} trunc_to={trunc_to} status=EXCEPTION-FINDING {type(e).__name__}: {e}")
            finally:
                signal.setitimer(signal.ITIMER_REAL, 0)
        elapsed = time.monotonic() - t0
        print(f"FUZZ-SUMMARY cases=12 ok={ok_cases} violations={len(violations)} records={violations} elapsed={elapsed:.3f}s budget<=45s master=Random(0xD14)")
        ck(elapsed <= 45.0, f"fuzz wall elapsed={elapsed:.3f}s <=45s")
        ck(violations == [], f"fuzz pair/run invariants no-crash/no-hang/bounded violations={violations}")
        ck(ok_cases == 12, f"fuzz ok cases={ok_cases}/12")
        ck(sha(IMG.read_bytes()) == IMG_SHA, "production FD17 img untouched by fuzz")
        # ---- seed ----
        if args.seed:
            seeded = bytearray(pe); seeded[4096:4109] = b"\x00\x004096x1080\x00\x00"
            sp = SCRATCH / "seed-DisplayDxePE.bin"; sp.write_bytes(bytes(seeded))
            sca, scu, _, _ = run_census(sp.read_bytes())
            stot = sum(sca.values()) + sum(scu.values())
            print(f"SEED expectation-flip patched scratch PE @4096 with 4096x1080-run in {sp}; seeded run-total A={sum(sca.values())} U={sum(scu.values())} total={stot} baseline={base_runtotal} seededA={dict(sca)}")
            ck(stot == base_runtotal, "seeded run-total==baseline expectation-flip (must FAIL)")
            ck(sha(IMG.read_bytes()) == IMG_SHA, "production FD17 img untouched by seed")
        print(f"VERDICT={VERDICT}")
        print(f"IMG_SHA={IMG_SHA} DD_PE={DD_PE_SHA} DD_PE_LEN={len(pe)} RUNTOTAL={base_runtotal} DATUM4096={len(doffs)} FUZZMASTER=Random(0xD14)")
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
