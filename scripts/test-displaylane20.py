#!/usr/bin/env python3
"""DISPLAYLANE20 harness (stdlib only, read-only, nice -n 10, fuzz <=45s).

AMB667UM06 vs AMS670TA01 field diffs (VerticalTotal source) + AMS646UJ01 confirm.
Parser reuse basis (quoted): sha/ck/a8/find_all/embedded/fv_start/walk/
inner_of/pe_of verbatim-pattern from scripts/test-displaylane19.py:91-142
(itself based on scripts/test-displaylane18.py:99-150 <- lane17:71-122 <-
lane16:79-130 <- lane15:80-131 <- lane14:73-124 <- lane13:76-127 <-
lane12:114-165 <- lane11:63-114 <- lane10:111-162 <- lane9:63-114 <-
lane8:65-110 <- lane7:64-103 / lane6:58-97 / test-fd2bin1.py:81-131:
Android boot header v1 kernel@gzip2048, BootShim 464B + FD, LZMA
FORMAT_ALONE FV_IMAGE 9E21FD93-... decompress, FFS walk base 8, UI name
section 0x15, PE32 section 0x10). Field-table reuse basis (quoted):
extract_hits/panels_of/a_runs/table_of/total_of + PAIRRE/TAGS from
scripts/test-displaylane19.py:55-57,143-178 (XML run = maximal A-run
>=500 chars containing <?xml; value=stripped pair text or ABSENT(None);
VerticalTotal=VerticalActive+VerticalBackPorch+VerticalSyncPulse).
Fuzz reuse basis (quoted): CaseTimeout + signal.setitimer per-case <=2s
pattern from scripts/test-displaylane19.py:86-89,257-301 (Random(0xD19)
in lane19; here Random(0xD20)).
Task2/4 method: lane19 7-tag values compared verbatim (string) AMB vs
target over all 7 tags; differing-tag list in TAGS order.
Task3 method: plain int arithmetic on extracted component strings only.
--seed expectation-flip: patch scratch AMS670TA01 VerticalBackPorch
value byte to x, assert seeded AMS670 VerticalBackPorch=="2" -> FAIL rc1.
Scratch tmp/phase-displaylane20/ self-cleaned + verified absent every run.
"""
import argparse, hashlib, lzma, random, re, shutil, signal, struct, sys, time, uuid, zlib
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-displaylane20"
IMG = ROOT / "out/Mu-hakios-fd17.img"

IMG_SHA = "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56"
FD_SHA = "1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c"
INNER_SHA = "060d51b06c20b12bed205ba3976d169ab075401fdbfc6031da4d8016b21bcfbc"
DD_GUID, DD_TYPE, DD_FFS, DD_PE_LEN = "4138022F-06C7-4F79-9C94-7E33B511A4E7", 0x07, 323770, 323584
DD_PE_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
VERDICT = "DISPLAYLANE20-DD323584B-D4C6D9B0-AMS670-VBP-DELTA14-AMS646-CLOCKONLY"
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
AMB_EXPECT = {"HorizontalActive": "1080", "VerticalActive": "2400", "HorizontalBackPorch": "122",
              "HorizontalSyncPulse": "121", "VerticalBackPorch": "16", "VerticalSyncPulse": "2",
              "DSIBitClockFrequency": "1176500000"}
AMS670_EXPECT = {"HorizontalActive": "1080", "VerticalActive": "2400", "HorizontalBackPorch": "122",
                 "HorizontalSyncPulse": "121", "VerticalBackPorch": "2", "VerticalSyncPulse": "2",
                 "DSIBitClockFrequency": "1200000000"}
AMS646_EXPECT = {"HorizontalActive": "1080", "VerticalActive": "2400", "HorizontalBackPorch": "122",
                 "HorizontalSyncPulse": "121", "VerticalBackPorch": "16", "VerticalSyncPulse": "2",
                 "DSIBitClockFrequency": "1200000000"}
DIFF670_EXPECT = [("VerticalBackPorch", "16", "2"), ("DSIBitClockFrequency", "1176500000", "1200000000")]
DIFF646_EXPECT = [("DSIBitClockFrequency", "1176500000", "1200000000")]
AMS670_VBP_BASELINE, AMS670_VSP_BASELINE = "2", "2"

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
    """Hits: (scan, matchoff, runstart, form, runlen, runtext) sorted by matchoff (lane19 basis)."""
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
def fmt(v): return v if v is not None else "ABSENT"

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true"); args = ap.parse_args()
    try:
        ck(IMG.exists(), f"exists {IMG}")
        if fails: raise SystemExit(2)
        signal.signal(signal.SIGALRM, _alarm)
        # ---- task1: img + PE + run-order drift ----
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
        print(f"PE-EXTRACT DisplayDxe guid={r['guid']} type={hex(r['type'])} FFS={r['size']} row_inner_off={r['off']} PElen={len(pe)} PEsha={sha(pe)} PEinneroff={pe_off} MATCH-lane19={match} drift=MATCH-no-drift")
        ck(match, f"DisplayDxe PE len=323584 sha={DD_PE_SHA} vs lane19 MATCH={match} (drift headline)")
        table = table_of(pe)
        byname = {name: (s, row) for s, name, row in table}
        run_order = [name for _, name, _ in table]
        offs0, vals0 = panels_of(pe)
        print(f"DRIFT PanelName-set eq={vals0 == PANEL_EXPECT} XML-run-order-by-offset={run_order} lane19-order={RUN_ORDER_EXPECT} eq_order={run_order == RUN_ORDER_EXPECT}")
        ck(vals0 == PANEL_EXPECT and run_order == RUN_ORDER_EXPECT,
           f"run-order/set drift-check values={vals0} order={run_order}")
        amb = byname["AMB667UM06"][1]; ams670 = byname["AMS670TA01"][1]; ams646 = byname["AMS646UJ01"][1]
        ck(amb == AMB_EXPECT and ams670 == AMS670_EXPECT and ams646 == AMS646_EXPECT,
           f"anchor rows verbatim AMB={amb} AMS670={ams670} AMS646={ams646}")
        # ---- task2: AMB vs AMS670 7 rows ----
        print("AMB670-METHOD lane19-7-tags verbatim-string compare AMB-vs-AMS670TA01 TAGS-order")
        diff670 = []
        for tg in TAGS:
            same = amb[tg] == ams670[tg]
            if not same: diff670.append((tg, amb[tg], ams670[tg]))
            print(f"AMB670 tag={tg} AMB={fmt(amb[tg])} AMS670TA01={fmt(ams670[tg])} {'SAME' if same else 'DIFF'}")
        print(f"AMB670-TOTAL differing_count={len(diff670)} differing={diff670} expect={DIFF670_EXPECT}")
        ck(diff670 == DIFF670_EXPECT and len(diff670) == 2,
           f"AMB-vs-AMS670 differing tags verbatim count={len(diff670)} {diff670}")
        # ---- task3: vertical arithmetic ----
        vkeys = ["VerticalActive", "VerticalBackPorch", "VerticalSyncPulse"]
        av = {k: int(amb[k]) for k in vkeys}; sv = {k: int(ams670[k]) for k in vkeys}
        avt = total_of(amb, vkeys); svt = total_of(ams670, vkeys)
        comp_delta = {k: av[k] - sv[k] for k in vkeys}
        vtot_delta = avt - svt
        print(f"VERTICAL-ARITH AMB VerticalActive={av['VerticalActive']}+VerticalBackPorch={av['VerticalBackPorch']}+VerticalSyncPulse={av['VerticalSyncPulse']}={avt} AMS670TA01 VerticalActive={sv['VerticalActive']}+VerticalBackPorch={sv['VerticalBackPorch']}+VerticalSyncPulse={sv['VerticalSyncPulse']}={svt} delta={vtot_delta} component-deltas(AMB-AMS670)={comp_delta}")
        ck(avt == 2418 and svt == 2404 and vtot_delta == 14
           and comp_delta == {"VerticalActive": 0, "VerticalBackPorch": 14, "VerticalSyncPulse": 0}
           and sum(comp_delta.values()) == vtot_delta,
           f"vertical arithmetic verbatim AMB={avt} AMS670={svt} delta={vtot_delta} comp={comp_delta} (VBP alone accounts for 14)")
        # ---- task4: AMS646 confirm ----
        print("AMS646-METHOD all7 values rows + verbatim diff vs AMB (expect Clock-only diff1)")
        for tg in TAGS:
            print(f"AMS646 tag={tg} AMS646UJ01={fmt(ams646[tg])} AMB={fmt(amb[tg])} {'SAME' if ams646[tg] == amb[tg] else 'DIFF'}")
        diff646 = [(tg, amb[tg], ams646[tg]) for tg in TAGS if ams646[tg] != amb[tg]]
        print(f"AMS646-TOTAL differing_count={len(diff646)} differing-vs-AMB={diff646} expect={DIFF646_EXPECT}")
        ck(diff646 == DIFF646_EXPECT and len(diff646) == 1,
           f"AMS646 confirm vs AMB verbatim drift-check diffs={diff646} expect clock-only diff1")
        # ---- task5 baseline: AMS670 VBP/VSP ----
        base = table_of(pe)
        b670 = next((row for _, name, row in base if name == "AMS670TA01"), None)
        bvbp = b670["VerticalBackPorch"] if b670 else None
        bvsp = b670["VerticalSyncPulse"] if b670 else None
        print(f"FUZZ-BASELINE AMS670TA01 VerticalBackPorch={bvbp!r} VerticalSyncPulse={bvsp!r} expect VBP={AMS670_VBP_BASELINE!r} VSP={AMS670_VSP_BASELINE!r} panels={len(base)}")
        ck(bvbp == AMS670_VBP_BASELINE and bvsp == AMS670_VSP_BASELINE and len(base) == 6,
           "fuzz baseline reproduces AMS670 VerticalBackPorch(2)/VerticalSyncPulse(2) verbatim")
        # ---- task5: fuzz Random(0xD20) XML region ----
        SCRATCH.mkdir(parents=True, exist_ok=True)
        master = random.Random(0xD20)
        print(f"FUZZ-START Random(0xD20)=Random({0xD20}) cases=12 (cap12) per-case-timeout=2s wall<=45s region=200000-250000 scratch={SCRATCH}")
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
        print(f"FUZZ-SUMMARY cases=12 ok={ok_cases} violations={len(violations)} records={violations} elapsed={elapsed:.3f}s budget<=45s master=Random(0xD20)")
        ck(elapsed <= 45.0, f"fuzz wall elapsed={elapsed:.3f}s <=45s")
        ck(violations == [], f"fuzz field-extractor invariants no-crash/no-hang/bounded violations={violations}")
        ck(ok_cases == 12, f"fuzz ok cases={ok_cases}/12")
        ck(sha(IMG.read_bytes()) == IMG_SHA, "production FD17 img untouched by fuzz")
        # ---- seed ----
        if args.seed:
            run670 = next((s, t) for s, e, t in a_runs(pe) if e - s >= 500 and "<?xml" in t and "<PanelName>AMS670TA01</PanelName>" in t)
            mm = next(m for m in PAIRRE.finditer(run670[1]) if m.group(1) == "VerticalBackPorch")
            vspan = (run670[0] + mm.start(2), run670[0] + mm.end(2))
            orig = bytes(pe[vspan[0]:vspan[1]])
            seeded = bytearray(pe); seeded[vspan[0]:vspan[1]] = b"x" * (vspan[1] - vspan[0])
            sp = SCRATCH / "seed-DisplayDxePE.bin"; sp.write_bytes(bytes(seeded))
            stab = table_of(sp.read_bytes())
            s670 = next((row for _, name, row in stab if name == "AMS670TA01"), None)
            svbp = s670["VerticalBackPorch"] if s670 else None
            print(f"SEED expectation-flip patched AMS670 VerticalBackPorch value-span {vspan} orig={orig!r}->x-equallen in {sp}; seeded AMS670 VerticalBackPorch={svbp!r} baseline={AMS670_VBP_BASELINE!r}")
            ck(orig.strip() == b"2" and svbp == AMS670_VBP_BASELINE, "seeded AMS670 VerticalBackPorch==baseline(2) expectation-flip (must FAIL; orig-anchor also asserted)")
            ck(sha(IMG.read_bytes()) == IMG_SHA, "production FD17 img untouched by seed")
        print(f"VERDICT={VERDICT}")
        print(f"IMG_SHA={IMG_SHA} DD_PE={DD_PE_SHA} DD_PE_LEN={len(pe)} PANELS={len(table)} AMS670_VBP={bvbp} AMS670_VSP={bvsp} FUZZMASTER=Random(0xD20)")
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
