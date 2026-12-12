#!/usr/bin/env python3
"""DISPLAYLANE19 harness (stdlib only, read-only, nice -n 10, fuzz <=45s).

Full 6-panel field table (porches/clock/active) in DisplayDxe PE.
Parser reuse basis (quoted): sha/ck/a8/find_all/embedded/fv_start/walk/
inner_of/pe_of verbatim-pattern from scripts/test-displaylane18.py:99-150
(itself based on scripts/test-displaylane17.py:71-122 <- lane16:79-130 <-
lane15:80-131 <- lane14:73-124 <- lane13:76-127 <- lane12:114-165 <-
lane11:63-114 <- lane10:111-162 <- lane9:63-114 <- lane8:65-110 <-
lane7:64-103 / lane6:58-97 / test-fd2bin1.py:81-131: Android boot header
v1 kernel@gzip2048, BootShim 464B + FD, LZMA FORMAT_ALONE FV_IMAGE
9E21FD93-... decompress, FFS walk base 8, UI name section 0x15, PE32
section 0x10). Panel/field reuse basis (quoted): extract_hits/panels_of/
a_runs/fields_of + PAIRRE from scripts/test-displaylane18.py:51,151-181
(XML run = maximal A-run >=500 chars containing <?xml; pairs via
<(Tag)( attrs)?>(value)</Tag>). Fuzz reuse basis (quoted): CaseTimeout +
signal.setitimer per-case <=2s pattern from
scripts/test-displaylane18.py:94-97,269-313 (Random(0xD18) in lane18;
here Random(0xD19)).
Task2 tags (exact spellings): HorizontalActive, VerticalActive,
HorizontalBackPorch, HorizontalSyncPulse, VerticalBackPorch,
VerticalSyncPulse, DSIBitClockFrequency; value=stripped pair text or
ABSENT(None) if tag absent in run.
Task3 arithmetic (as tasked, front-porch/border excluded by definition):
HorizontalTotal=HorizontalActive+HorizontalBackPorch+HorizontalSyncPulse;
VerticalTotal=VerticalActive+VerticalBackPorch+VerticalSyncPulse;
computable iff all three present+int; else not-computable stated.
Task4: diffs vs AMB667UM06 over task2 tags present-in-both only;
closest=min diffcount, tie-break earliest run offset.
--seed expectation-flip: patch scratch AMB HorizontalActive value bytes
to x's, assert seeded AMB HorizontalActive==1080 -> must FAIL rc1.
Scratch tmp/phase-displaylane19/ self-cleaned + verified absent every run.
"""
import argparse, hashlib, lzma, random, re, shutil, signal, struct, sys, time, uuid, zlib
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-displaylane19"
IMG = ROOT / "out/Mu-hakios-fd17.img"

IMG_SHA = "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56"
FD_SHA = "1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c"
INNER_SHA = "060d51b06c20b12bed205ba3976d169ab075401fdbfc6031da4d8016b21bcfbc"
DD_GUID, DD_TYPE, DD_FFS, DD_PE_LEN = "4138022F-06C7-4F79-9C94-7E33B511A4E7", 0x07, 323770, 323584
DD_PE_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
VERDICT = "DISPLAYLANE19-DD323584B-D4C6D9B0-FULLTABLE6-TOTALS6-6-CLOSEST-AMS667UK01"
FV_GUID = uuid.UUID("9E21FD93-9C72-4C15-8C4B-E77F1DB2D792")
fails = []

RUNRE = re.compile(r"[0-9]{3,4}[xX][0-9]{3,4}")
ARE4 = re.compile(rb"[\x20-\x7e]{4,}")
URE3 = re.compile(r"[\x20-\x7e]{3,}")
PANELRE = re.compile(r"<PanelName>([^<]*)</PanelName>")
PAIRRE = re.compile(r"<([A-Za-z][A-Za-z0-9]*)(?:\s[^>]*)?>([^<]*)</\1>")
TAGS = ["HorizontalActive", "VerticalActive", "HorizontalBackPorch", "HorizontalSyncPulse",
        "VerticalBackPorch", "VerticalSyncPulse", "DSIBitClockFrequency"]
PANEL_EXPECT = [(211934, "VirtioDSI"), (224498, "AMS622MR01"), (230071, "AMB667UM06"),
                (235072, "AMS667UK01"), (239996, "AMS646UJ01"), (244892, "AMS670TA01")]
RUN_ORDER_EXPECT = ["VirtioDSI", "AMS622MR01", "AMB667UM06", "AMS667UK01", "AMS646UJ01", "AMS670TA01"]
# (panel, runstart, [values in TAGS order, None=ABSENT])
TABLE_EXPECT = [
    ("VirtioDSI", 211892, ["640", "480", "14", "15", "12", "13", None]),
    ("AMS622MR01", 224460, ["1080", "1920", "36", "12", "7", "2", None]),
    ("AMB667UM06", 230033, ["1080", "2400", "122", "121", "16", "2", "1176500000"]),
    ("AMS667UK01", 235034, ["1080", "2400", "122", "121", "16", "2", "1200000000"]),
    ("AMS646UJ01", 239958, ["1080", "2400", "122", "121", "16", "2", "1200000000"]),
    ("AMS670TA01", 244854, ["1080", "2400", "122", "121", "2", "2", "1200000000"]),
]
HACTIVE_COL_EXPECT = ["640", "1080", "1080", "1080", "1080", "1080"]
CLOCK_COL_EXPECT = [None, None, "1176500000", "1200000000", "1200000000", "1200000000"]
HTOTAL_EXPECT = [669, 1128, 1323, 1323, 1323, 1323]
VTOTAL_EXPECT = [505, 1929, 2418, 2418, 2418, 2404]
# (panel, present-in-both count, diffcount, differing tags in TAGS order)
VSAMB_EXPECT = [
    ("VirtioDSI", 6, 6, ["HorizontalActive", "VerticalActive", "HorizontalBackPorch",
                          "HorizontalSyncPulse", "VerticalBackPorch", "VerticalSyncPulse"]),
    ("AMS622MR01", 6, 4, ["VerticalActive", "HorizontalBackPorch", "HorizontalSyncPulse", "VerticalBackPorch"]),
    ("AMS667UK01", 7, 1, ["DSIBitClockFrequency"]),
    ("AMS646UJ01", 7, 1, ["DSIBitClockFrequency"]),
    ("AMS670TA01", 7, 2, ["VerticalBackPorch", "DSIBitClockFrequency"]),
]
CLOSEST_EXPECT = "AMS667UK01"
AMB_HACTIVE_BASELINE = "1080"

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
    """Hits: (scan, matchoff, runstart, form, runlen, runtext) sorted by matchoff (lane18 basis)."""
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
def table_of(blob):
    """Per XML run (>=500 containing <?xml): (runstart, panelname|None, {tag: value|None for TAGS})."""
    out = []
    for s, e, t in a_runs(blob):
        if e - s >= 500 and "<?xml" in t:
            pm = PANELRE.search(t)
            pairs = dict(PAIRRE.findall(t))
            row = {tg: (pairs[tg].strip() if tg in pairs else None) for tg in TAGS}
            out.append((s, pm.group(1) if pm else None, row))
    return out
def total_of(row, keys):
    vals = [row[k] for k in keys]
    if any(v is None for v in vals): return None
    try: return sum(int(v) for v in vals)
    except ValueError: return None

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true"); args = ap.parse_args()
    try:
        ck(IMG.exists(), f"exists {IMG}")
        if fails: raise SystemExit(2)
        signal.signal(signal.SIGALRM, _alarm)
        # ---- task1: img + PE + PanelName/run-order drift ----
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
        print(f"PE-EXTRACT DisplayDxe guid={r['guid']} type={hex(r['type'])} FFS={r['size']} row_inner_off={r['off']} PElen={len(pe)} PEsha={sha(pe)} PEinneroff={pe_off} MATCH-lane18={match} drift=MATCH-no-drift")
        ck(match, f"DisplayDxe PE len=323584 sha={DD_PE_SHA} vs lane18 MATCH={match} (drift headline)")
        offs0, vals0 = panels_of(pe)
        table = table_of(pe)
        run_order = [name for _, name, _ in table]
        print(f"DRIFT PanelName-set actual={vals0} lane17/18={PANEL_EXPECT} eq={vals0 == PANEL_EXPECT} XML-run-order-by-offset={run_order} eq_order={run_order == RUN_ORDER_EXPECT}")
        ck(vals0 == PANEL_EXPECT and run_order == RUN_ORDER_EXPECT,
           f"PanelName set/order vs lane17/18 drift-check values={vals0} run_order={run_order}")
        # ---- task2: full 6x7 table ----
        print(f"FIELDTABLE-METHOD tags={TAGS} value-or-ABSENT(None) per cell offset-order rows")
        for idx, (s, name, row) in enumerate(table):
            vals = [row[tg] for tg in TAGS]
            cells = " ".join(f"{tg}={row[tg] if row[tg] is not None else 'ABSENT'}" for tg in TAGS)
            print(f"FIELDTABLE row={idx} panel={name} runstart={s} {cells}")
            print(f"FIELDTABLE-VALUES row={idx} panel={name} values={TABLE_EXPECT[idx][2]}")
            ck((name, s, vals) == TABLE_EXPECT[idx], f"field table row idx={idx} panel={name} verbatim {vals}")
        hcol = [row["HorizontalActive"] for _, _, row in table]
        ccol = [row["DSIBitClockFrequency"] for _, _, row in table]
        print(f"FIELDTABLE-COLS HorizontalActive={hcol} DSIBitClockFrequency={ccol}")
        ck(hcol == HACTIVE_COL_EXPECT and ccol == CLOCK_COL_EXPECT,
           f"HorizontalActive column verbatim {hcol}; Clock column verbatim {ccol}")
        # ---- task3: derived totals ----
        print("TOTALS-METHOD H=HorizontalActive+HorizontalBackPorch+HorizontalSyncPulse V=VerticalActive+VerticalBackPorch+VerticalSyncPulse (tasked arithmetic; front-porch/border excluded)")
        htots, vtots, hnc, vnc = [], [], [], []
        for idx, (s, name, row) in enumerate(table):
            ht = total_of(row, ["HorizontalActive", "HorizontalBackPorch", "HorizontalSyncPulse"])
            vt = total_of(row, ["VerticalActive", "VerticalBackPorch", "VerticalSyncPulse"])
            htots.append(ht); vtots.append(vt)
            if ht is None: hnc.append(name)
            if vt is None: vnc.append(name)
            print(f"TOTALS row={idx} panel={name} HorizontalTotal={ht} VerticalTotal={vt} expect=({HTOTAL_EXPECT[idx]},{VTOTAL_EXPECT[idx]})")
        print(f"TOTALS-SUMMARY HorizontalTotal={htots} computable={sum(1 for x in htots if x is not None)}/6 not-computable={hnc} VerticalTotal={vtots} computable={sum(1 for x in vtots if x is not None)}/6 not-computable={vnc}")
        ck(htots == HTOTAL_EXPECT and vtots == VTOTAL_EXPECT and hnc == [] and vnc == [],
           f"derived totals verbatim H={htots} V={vtots} H-notcomputable={hnc} V-notcomputable={vnc}")
        # ---- task4: pairwise vs AMB ----
        amb = next(row for _, name, row in table if name == "AMB667UM06")
        amb_start = next(s for s, name, _ in table if name == "AMB667UM06")
        vs_rows = []
        for s, name, row in table:
            if name == "AMB667UM06": continue
            common = [tg for tg in TAGS if amb[tg] is not None and row[tg] is not None]
            diff = [tg for tg in common if amb[tg] != row[tg]]
            vs_rows.append((name, len(common), len(diff), diff, s))
            print(f"VSAMB panel={name} runstart={s} present_in_both={len(common)} diffcount={len(diff)} differing_tags={diff[:8]}")
        vs_expect = [(n, c, d, dt) for n, c, d, dt in VSAMB_EXPECT]
        vs_actual = [(n, c, d, dt) for n, c, d, dt, s in vs_rows]
        ck(vs_actual == vs_expect, f"pairwise-vs-AMB rows verbatim {vs_actual}")
        closest = min(vs_rows, key=lambda x: (x[2], x[4]))[0] if vs_rows else None
        mindiff = min(x[2] for x in vs_rows) if vs_rows else None
        tied = [n for n, c, d, dt, s in vs_rows if d == mindiff]
        print(f"VSAMB-CLOSEST closest={closest} mindiff={mindiff} tied={tied} tie-break=earliest-run-offset expect={CLOSEST_EXPECT}")
        ck(closest == CLOSEST_EXPECT and mindiff == 1 and tied == ["AMS667UK01", "AMS646UJ01"],
           f"closest-to-AMB verbatim closest={closest} tied={tied} expect={CLOSEST_EXPECT} (tie-break offset)")
        # ---- task5 baseline: AMB HorizontalActive ----
        base = table_of(pe)
        amb_base = next((row for _, name, row in base if name == "AMB667UM06"), None)
        amb_ha = amb_base["HorizontalActive"] if amb_base else None
        print(f"FUZZ-BASELINE AMB HorizontalActive={amb_ha!r} expect={AMB_HACTIVE_BASELINE!r} panels={len(base)}")
        ck(amb_ha == AMB_HACTIVE_BASELINE and len(base) == 6, "fuzz baseline reproduces task2 AMB HorizontalActive(1080) verbatim")
        # ---- task5: fuzz Random(0xD19) XML region ----
        SCRATCH.mkdir(parents=True, exist_ok=True)
        master = random.Random(0xD19)
        print(f"FUZZ-START Random(0xD19)=Random({0xD19}) cases=12 (cap12) per-case-timeout=2s wall<=45s region=200000-250000 scratch={SCRATCH}")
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
                f1, f2 = table_of(back), table_of(back)
                checks = {
                    "scratch_sha_stable": back == mut and sha(back) == sha(mut),
                    "rescan_stable": f1 == f2,
                    "panels_le_len100": len(f1) <= len(back) // 100,
                    "cells_per_panel_eq7": all(len(row) == 7 for _, _, row in f1),
                }
                bad = [k for k, v in checks.items() if not v]
                if bad: violations.append(dict(case=idx, kind=kind, seed=case_seed, offsets=offsets, trunc_to=trunc_to, error=f"invariant:{bad}"))
                else: ok_cases += 1
                print(f"FUZZ-CASE idx={idx} kind={kind} seed={case_seed} offsets={offsets} trunc_to={trunc_to} mut_len={len(mut)} sha={sha(mut)} checks={checks} panels={len(f1)} names={[n for _, n, _ in f1]} status={'VIOLATION:' + str(bad) if bad else 'ok'}")
            except CaseTimeout:
                violations.append(dict(case=idx, kind=kind, seed=case_seed, offsets=offsets, trunc_to=trunc_to, error="HANG>2s FINDING"))
                print(f"FUZZ-CASE idx={idx} kind={kind} seed={case_seed} offsets={offsets} trunc_to={trunc_to} status=HANG-FINDING")
            except Exception as e:
                violations.append(dict(case=idx, kind=kind, seed=case_seed, offsets=offsets, trunc_to=trunc_to, error=f"EXCEPTION {type(e).__name__}: {e}"))
                print(f"FUZZ-CASE idx={idx} kind={kind} seed={case_seed} offsets={offsets} trunc_to={trunc_to} status=EXCEPTION-FINDING {type(e).__name__}: {e}")
            finally:
                signal.setitimer(signal.ITIMER_REAL, 0)
        elapsed = time.monotonic() - t0
        print(f"FUZZ-SUMMARY cases=12 ok={ok_cases} violations={len(violations)} records={violations} elapsed={elapsed:.3f}s budget<=45s master=Random(0xD19)")
        ck(elapsed <= 45.0, f"fuzz wall elapsed={elapsed:.3f}s <=45s")
        ck(violations == [], f"fuzz field-extractor invariants no-crash/no-hang/bounded violations={violations}")
        ck(ok_cases == 12, f"fuzz ok cases={ok_cases}/12")
        ck(sha(IMG.read_bytes()) == IMG_SHA, "production FD17 img untouched by fuzz")
        # ---- seed ----
        if args.seed:
            amb_run = next((s, t) for s, e, t in a_runs(pe) if e - s >= 500 and "<?xml" in t and "<PanelName>AMB667UM06</PanelName>" in t)
            mm = next(m for m in PAIRRE.finditer(amb_run[1]) if m.group(1) == "HorizontalActive")
            vspan = (amb_run[0] + mm.start(2), amb_run[0] + mm.end(2))
            orig = bytes(pe[vspan[0]:vspan[1]])
            seeded = bytearray(pe); seeded[vspan[0]:vspan[1]] = b"x" * (vspan[1] - vspan[0])
            sp = SCRATCH / "seed-DisplayDxePE.bin"; sp.write_bytes(bytes(seeded))
            stab = table_of(sp.read_bytes())
            samb = next((row for _, name, row in stab if name == "AMB667UM06"), None)
            sha_ha = samb["HorizontalActive"] if samb else None
            print(f"SEED expectation-flip patched AMB HorizontalActive value-span {vspan} orig={orig!r}->x-equallen in {sp}; seeded AMB HorizontalActive={sha_ha!r} baseline={AMB_HACTIVE_BASELINE!r}")
            ck(orig.strip() == b"1080" and sha_ha == AMB_HACTIVE_BASELINE, "seeded AMB HorizontalActive==baseline(1080) expectation-flip (must FAIL; orig-anchor also asserted)")
            ck(sha(IMG.read_bytes()) == IMG_SHA, "production FD17 img untouched by seed")
        print(f"VERDICT={VERDICT}")
        print(f"IMG_SHA={IMG_SHA} DD_PE={DD_PE_SHA} DD_PE_LEN={len(pe)} PANELS={len(table)} CLOSEST={closest} FUZZMASTER=Random(0xD19)")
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
