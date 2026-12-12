#!/usr/bin/env python3
"""DISPLAYLANE18 harness (stdlib only, read-only, nice -n 10, fuzz <=45s).

Per-panel XML field extraction (6 panels) in DisplayDxe PE.
Parser reuse basis (quoted): sha/ck/a8/find_all/embedded/fv_start/walk/
inner_of/pe_of verbatim-pattern from scripts/test-displaylane17.py:71-122
(itself based on scripts/test-displaylane16.py:79-130 <- lane15:80-131 <-
lane14:73-124 <- lane13:76-127 <- lane12:114-165 <- lane11:63-114 <-
lane10:111-162 <- lane9:63-114 <- lane8:65-110 <- lane7:64-103 /
lane6:58-97 / test-fd2bin1.py:81-131: Android boot header v1
kernel@gzip2048, BootShim 464B + FD, LZMA FORMAT_ALONE FV_IMAGE
9E21FD93-... decompress, FFS walk base 8, UI name section 0x15, PE32
section 0x10). Panel/run reuse basis (quoted): panels_of/a_runs/
extract_hits from scripts/test-displaylane17.py:123-143. Fuzz reuse
basis (quoted): CaseTimeout + signal.setitimer per-case <=2s pattern
from scripts/test-displaylane17.py:66-69,210-255 (Random(0xD17) in
lane17; here Random(0xD18)).
Task2 method: tag names = regex <([A-Za-z][A-Za-z0-9]*) findall on run
text; distinct = sorted set; occurrence count = findall count.
Task3 method: pair extraction <(Tag)( attrs)?>(value)</Tag> on run text;
filtered iff tag.lower() contains any of width/height/backporch/
syncpulse/bpp/fps/clock; dict tag->stripped value (no dup tags baseline).
No tag in any run contains width/height/bpp/fps (asserted); Width-value
baseline for task5 := HorizontalActive value (AMB=1080), stated.
--seed expectation-flip: patch scratch AMB HorizontalActive value bytes
to x's, assert seeded AMB HorizontalActive==1080 -> must FAIL rc1.
Scratch tmp/phase-displaylane18/ self-cleaned + verified absent every run.
"""
import argparse, hashlib, lzma, random, re, shutil, signal, struct, sys, time, uuid, zlib
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-displaylane18"
IMG = ROOT / "out/Mu-hakios-fd17.img"

IMG_SHA = "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56"
FD_SHA = "1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c"
INNER_SHA = "060d51b06c20b12bed205ba3976d169ab075401fdbfc6031da4d8016b21bcfbc"
DD_GUID, DD_TYPE, DD_FFS, DD_PE_LEN = "4138022F-06C7-4F79-9C94-7E33B511A4E7", 0x07, 323770, 323584
DD_PE_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
VERDICT = "DISPLAYLANE18-DD323584B-D4C6D9B0-FIELDS6-CLOCKDIFF1"
FV_GUID = uuid.UUID("9E21FD93-9C72-4C15-8C4B-E77F1DB2D792")
fails = []

RUNRE = re.compile(r"[0-9]{3,4}[xX][0-9]{3,4}")
ARE4 = re.compile(rb"[\x20-\x7e]{4,}")
URE3 = re.compile(r"[\x20-\x7e]{3,}")
PANELRE = re.compile(r"<PanelName>([^<]*)</PanelName>")
TAGRE = re.compile(r"<([A-Za-z][A-Za-z0-9]*)")
PAIRRE = re.compile(r"<([A-Za-z][A-Za-z0-9]*)(?:\s[^>]*)?>([^<]*)</\1>")
FILTERS = ["width", "height", "backporch", "syncpulse", "bpp", "fps", "clock"]
PANEL_EXPECT = [(211934, "VirtioDSI"), (224498, "AMS622MR01"), (230071, "AMB667UM06"),
                (235072, "AMS667UK01"), (239996, "AMS646UJ01"), (244892, "AMS670TA01")]
AMB_TAGS_EXPECT = ["BorderColor", "DSIAutoRefreshFrameNumDiv", "DSIBitClockFrequency", "DSIChannelId",
    "DSICmdSwapInterface", "DSICmdUsingTrigger", "DSIColorFormat", "DSIControllerMapping",
    "DSIEnableAutoRefresh", "DSILP11AtInit", "DSILanes", "DSIRefreshRate", "DSITECheckEnable",
    "DSITEUsingDedicatedTEPin", "DSITEvSyncInitVal", "DSITEvSyncStartPos", "DSITrafficMode",
    "DSIVirtualId", "Group", "HorizontalActive", "HorizontalBackPorch", "HorizontalFrontPorch",
    "HorizontalLeftBorder", "HorizontalRightBorder", "HorizontalSyncPulse", "HorizontalSyncSkew",
    "InterfaceColorFormat", "InterfaceType", "InvertDataPolarity", "InvertHsyncPolarity",
    "InvertVsyncPolairty", "PanelDescription", "PanelName", "VerticalActive", "VerticalBackPorch",
    "VerticalBottomBorder", "VerticalFrontPorch", "VerticalSyncPulse", "VerticalSyncSkew", "VerticalTopBorder"]
VIRT_TAGS_EXPECT = ["BorderColor", "DSIChannelId", "DSIColorFormat", "DSIHsaHseAfterVsVe",
    "DSIInitSequence", "DSILanes", "DSILowPowerModeInBLLP", "DSILowPowerModeInBLLPEOF",
    "DSILowPowerModeInHBP", "DSILowPowerModeInHFP", "DSILowPowerModeInHSA", "DSIRefreshRate",
    "DSITrafficMode", "DSIVirtualId", "DisplayPrimaryFlags", "Group", "HorizontalActive",
    "HorizontalBackPorch", "HorizontalFrontPorch", "HorizontalLeftBorder", "HorizontalRightBorder",
    "HorizontalSyncPulse", "HorizontalSyncSkew", "InterfaceColorFormat", "InterfaceType",
    "InvertDataPolarity", "InvertHsyncPolarity", "InvertVsyncPolairty", "PanelDescription",
    "PanelName", "VerticalActive", "VerticalBackPorch", "VerticalBottomBorder",
    "VerticalFrontPorch", "VerticalSyncPulse", "VerticalSyncSkew", "VerticalTopBorder"]
SYMDIFF_EXPECT = ["DSIAutoRefreshFrameNumDiv", "DSIBitClockFrequency", "DSICmdSwapInterface",
    "DSICmdUsingTrigger", "DSIControllerMapping", "DSIEnableAutoRefresh", "DSIHsaHseAfterVsVe",
    "DSIInitSequence", "DSILP11AtInit", "DSILowPowerModeInBLLP", "DSILowPowerModeInBLLPEOF",
    "DSILowPowerModeInHBP", "DSILowPowerModeInHFP", "DSILowPowerModeInHSA", "DSITECheckEnable",
    "DSITEUsingDedicatedTEPin", "DSITEvSyncInitVal", "DSITEvSyncStartPos", "DisplayPrimaryFlags"]
# filtered fields per panel in offset order (Virtio, AMS622, AMB, AMS667, AMS646, AMS670)
FIELDS_EXPECT = [
    {"HorizontalBackPorch": "14", "HorizontalSyncPulse": "15", "VerticalBackPorch": "12", "VerticalSyncPulse": "13"},
    {"HorizontalBackPorch": "36", "HorizontalSyncPulse": "12", "VerticalBackPorch": "7", "VerticalSyncPulse": "2"},
    {"DSIBitClockFrequency": "1176500000", "HorizontalBackPorch": "122", "HorizontalSyncPulse": "121", "VerticalBackPorch": "16", "VerticalSyncPulse": "2"},
    {"DSIBitClockFrequency": "1200000000", "HorizontalBackPorch": "122", "HorizontalSyncPulse": "121", "VerticalBackPorch": "16", "VerticalSyncPulse": "2"},
    {"DSIBitClockFrequency": "1200000000", "HorizontalBackPorch": "122", "HorizontalSyncPulse": "121", "VerticalBackPorch": "16", "VerticalSyncPulse": "2"},
    {"DSIBitClockFrequency": "1200000000", "HorizontalBackPorch": "122", "HorizontalSyncPulse": "121", "VerticalBackPorch": "2", "VerticalSyncPulse": "2"},
]
HACTIVE_EXPECT = ["640", "1080", "1080", "1080", "1080", "1080"]
MISSING_EXPECT = {"DSIBitClockFrequency": 2, "HorizontalBackPorch": 0, "HorizontalSyncPulse": 0,
                  "VerticalBackPorch": 0, "VerticalSyncPulse": 0}
DIFF_EXPECT = [("DSIBitClockFrequency", "1176500000", "1200000000")]
IDENTICAL_COUNT_EXPECT = 4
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
    """Hits: (scan, matchoff, runstart, form, runlen, runtext) sorted by matchoff (lane17 basis)."""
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
def fields_of(blob):
    """Per XML run (>=500 containing <?xml): (runstart, panelname|None, filtered-dict, HorizontalActive|None)."""
    out = []
    for s, e, t in a_runs(blob):
        if e - s >= 500 and "<?xml" in t:
            pm = PANELRE.search(t)
            pairs = PAIRRE.findall(t)
            filt = {tg: v.strip() for tg, v in pairs if any(f in tg.lower() for f in FILTERS)}
            ha = next((v.strip() for tg, v in pairs if tg == "HorizontalActive"), None)
            out.append((s, pm.group(1) if pm else None, filt, ha))
    return out

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true"); args = ap.parse_args()
    try:
        ck(IMG.exists(), f"exists {IMG}")
        if fails: raise SystemExit(2)
        signal.signal(signal.SIGALRM, _alarm)
        # ---- task1: img + PE + PanelName drift ----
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
        print(f"PE-EXTRACT DisplayDxe guid={r['guid']} type={hex(r['type'])} FFS={r['size']} row_inner_off={r['off']} PElen={len(pe)} PEsha={sha(pe)} PEinneroff={pe_off} MATCH-lane17={match} drift=MATCH-no-drift")
        ck(match, f"DisplayDxe PE len=323584 sha={DD_PE_SHA} vs lane17 MATCH={match} (drift headline)")
        offs0, vals0 = panels_of(pe)
        print(f"DRIFT PanelName-set actual={vals0} lane17={PANEL_EXPECT} eq={vals0 == PANEL_EXPECT}")
        ck(vals0 == PANEL_EXPECT, f"PanelName set vs lane17 drift-check {vals0}")
        # ---- task2: tag census AMB + Virtio ----
        runs = a_runs(pe)
        xmlruns = [(s, e, t) for s, e, t in runs if e - s >= 500 and "<?xml" in t]
        byname = {}
        for s, e, t in xmlruns:
            pm = PANELRE.search(t)
            if pm: byname[pm.group(1)] = (s, e, t)
        tagsets = {}
        for name in ("AMB667UM06", "VirtioDSI"):
            s, e, t = byname[name]
            occ = TAGRE.findall(t)
            distinct = sorted(set(occ))
            tagsets[name] = set(distinct)
            print(f"TAGCENSUS panel={name} runstart={s} tag_occurrences={len(occ)} distinct_count={len(distinct)} distinct_sorted={distinct}")
        exp = {"AMB667UM06": (42, AMB_TAGS_EXPECT), "VirtioDSI": (39, VIRT_TAGS_EXPECT)}
        for name, (eocc, edist) in exp.items():
            s, e, t = byname[name]
            occ = TAGRE.findall(t)
            ck(len(occ) == eocc and sorted(set(occ)) == edist, f"tag census {name} occ={len(occ)} distinct={len(edist) if False else len(set(occ))} verbatim")
        symdiff = sorted(tagsets["AMB667UM06"] ^ tagsets["VirtioDSI"])
        seq = tagsets["AMB667UM06"] == tagsets["VirtioDSI"]
        print(f"TAGSET-EQUAL AMB-vs-Virtio equal={seq} symdiff_count={len(symdiff)} symdiff_first10={symdiff[:10]} symdiff_all={symdiff}")
        ck(not seq and symdiff == SYMDIFF_EXPECT, f"tag set-equal?={seq} (expect False) symdiff verbatim count={len(symdiff)}")
        # ---- task3: field table 6 rows ----
        print(f"FIELD-METHOD pair-regex+filterCI substrings={FILTERS} on run text; <=8 pairs/panel expected")
        panels = fields_of(pe)
        pnames = [p[1] for p in panels]
        for idx, (s, name, filt, ha) in enumerate(panels):
            pairs_sorted = sorted(filt.items())
            print(f"FIELD row={idx} panel={name} runstart={s} HorizontalActive={ha} pairs={pairs_sorted}")
            ck(filt == FIELDS_EXPECT[idx] and ha == HACTIVE_EXPECT[idx] and len(pairs_sorted) <= 8,
               f"field row idx={idx} panel={name} verbatim filt={filt} ha={ha}")
        ck(pnames == [v for _, v in PANEL_EXPECT], f"field panels order {pnames}")
        alltags = set()
        for s, e, t in xmlruns: alltags.update(x.lower() for x in TAGRE.findall(t))
        zero_tokens = [tok for tok in ("width", "height", "bpp", "fps") if not any(tok in x for x in alltags)]
        print(f"FIELD-ZEROTOKENS no-tag-contains any-of(width,height,bpp,fps) tokens={zero_tokens} (expect all 4)")
        ck(sorted(zero_tokens) == ["bpp", "fps", "height", "width"], f"zero-filter-token tags verbatim {zero_tokens} (Width/Height tags x0 all panels)")
        filt_universe = sorted(set().union(*[set(p[2]) for p in panels])) if panels else []
        missing = {tg: sum(1 for p in panels if tg not in p[2]) for tg in filt_universe}
        print(f"FIELD-MISSING per-filtered-tag missing-panel-counts={missing} universe={filt_universe}")
        ck(missing == MISSING_EXPECT, f"missing-tag panels count per filtered tag verbatim {missing}")
        # ---- task4: AMB vs AMS667UK01 ----
        amb_f = byname and next(p[2] for p in panels if p[1] == "AMB667UM06")
        ams_f = next(p[2] for p in panels if p[1] == "AMS667UK01")
        diffs, same = [], 0
        for tg in sorted(set(amb_f) | set(ams_f)):
            if amb_f.get(tg) != ams_f.get(tg):
                diffs.append((tg, amb_f.get(tg), ams_f.get(tg)))
            else:
                same += 1
        for tg, av, sv in diffs[:10]:
            print(f"AMB-vs-AMS667 DIFF tag={tg} AMB={av} AMS667UK01={sv}")
        print(f"AMB-vs-AMS667 diffs={diffs} identical-value-tags={same} expect-diffs={DIFF_EXPECT}")
        ck(diffs == DIFF_EXPECT and same == IDENTICAL_COUNT_EXPECT,
           f"AMB-vs-AMS667 filtered diffs verbatim {diffs} identical={same} expect={IDENTICAL_COUNT_EXPECT}")
        # ---- task5 baseline: AMB HorizontalActive (Width-value) ----
        base_panels = fields_of(pe)
        amb_base = next((p for p in base_panels if p[1] == "AMB667UM06"), None)
        amb_ha = amb_base[3] if amb_base else None
        print(f"FUZZ-BASELINE AMB HorizontalActive(Width-value,no-Width-tag)={amb_ha!r} expect={AMB_HACTIVE_BASELINE!r} panels={len(base_panels)}")
        ck(amb_ha == AMB_HACTIVE_BASELINE and len(base_panels) == 6, "fuzz baseline reproduces AMB Width-value(HorizontalActive=1080) verbatim")
        # ---- task5: fuzz Random(0xD18) XML region ----
        SCRATCH.mkdir(parents=True, exist_ok=True)
        master = random.Random(0xD18)
        print(f"FUZZ-START Random(0xD18)=Random({0xD18}) cases=12 (cap12) per-case-timeout=2s wall<=45s region=200000-250000 scratch={SCRATCH}")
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
                f1, f2 = fields_of(back), fields_of(back)
                checks = {
                    "scratch_sha_stable": back == mut and sha(back) == sha(mut),
                    "rescan_stable": f1 == f2,
                    "panels_le_len100": len(f1) <= len(back) // 100,
                    "filt_per_panel_le_run20": all(len(p[2]) <= max(1, len(pe) // 20) for p in f1),
                }
                bad = [k for k, v in checks.items() if not v]
                if bad: violations.append(dict(case=idx, kind=kind, seed=case_seed, offsets=offsets, trunc_to=trunc_to, error=f"invariant:{bad}"))
                else: ok_cases += 1
                print(f"FUZZ-CASE idx={idx} kind={kind} seed={case_seed} offsets={offsets} trunc_to={trunc_to} mut_len={len(mut)} sha={sha(mut)} checks={checks} panels={len(f1)} names={[p[1] for p in f1]} status={'VIOLATION:' + str(bad) if bad else 'ok'}")
            except CaseTimeout:
                violations.append(dict(case=idx, kind=kind, seed=case_seed, offsets=offsets, trunc_to=trunc_to, error="HANG>2s FINDING"))
                print(f"FUZZ-CASE idx={idx} kind={kind} seed={case_seed} offsets={offsets} trunc_to={trunc_to} status=HANG-FINDING")
            except Exception as e:
                violations.append(dict(case=idx, kind=kind, seed=case_seed, offsets=offsets, trunc_to=trunc_to, error=f"EXCEPTION {type(e).__name__}: {e}"))
                print(f"FUZZ-CASE idx={idx} kind={kind} seed={case_seed} offsets={offsets} trunc_to={trunc_to} status=EXCEPTION-FINDING {type(e).__name__}: {e}")
            finally:
                signal.setitimer(signal.ITIMER_REAL, 0)
        elapsed = time.monotonic() - t0
        print(f"FUZZ-SUMMARY cases=12 ok={ok_cases} violations={len(violations)} records={violations} elapsed={elapsed:.3f}s budget<=45s master=Random(0xD18)")
        ck(elapsed <= 45.0, f"fuzz wall elapsed={elapsed:.3f}s <=45s")
        ck(violations == [], f"fuzz field-extractor invariants no-crash/no-hang/bounded violations={violations}")
        ck(ok_cases == 12, f"fuzz ok cases={ok_cases}/12")
        ck(sha(IMG.read_bytes()) == IMG_SHA, "production FD17 img untouched by fuzz")
        # ---- seed ----
        if args.seed:
            amb_run = byname["AMB667UM06"]
            mm = next(m for m in PAIRRE.finditer(amb_run[2]) if m.group(1) == "HorizontalActive")
            vspan = (amb_run[0] + mm.start(2), amb_run[0] + mm.end(2))
            orig = bytes(pe[vspan[0]:vspan[1]])
            seeded = bytearray(pe); seeded[vspan[0]:vspan[1]] = b"x" * (vspan[1] - vspan[0])
            sp = SCRATCH / "seed-DisplayDxePE.bin"; sp.write_bytes(bytes(seeded))
            spans = fields_of(sp.read_bytes())
            samb = next((p for p in spans if p[1] == "AMB667UM06"), None)
            sha_ha = samb[3] if samb else None
            print(f"SEED expectation-flip patched AMB HorizontalActive value-span {vspan} orig={orig!r}->x-equallen in {sp}; seeded AMB HorizontalActive={sha_ha!r} baseline={AMB_HACTIVE_BASELINE!r}")
            ck(orig.strip() == b"1080" and sha_ha == AMB_HACTIVE_BASELINE, "seeded AMB Width-value==baseline(1080) expectation-flip (must FAIL; orig-anchor also asserted)")
            ck(sha(IMG.read_bytes()) == IMG_SHA, "production FD17 img untouched by seed")
        print(f"VERDICT={VERDICT}")
        print(f"IMG_SHA={IMG_SHA} DD_PE={DD_PE_SHA} DD_PE_LEN={len(pe)} PANELS={len(panels)} AMB_HACTIVE={amb_ha} FUZZMASTER=Random(0xD18)")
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
