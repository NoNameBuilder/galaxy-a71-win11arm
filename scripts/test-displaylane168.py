#!/usr/bin/env python3
"""DISPLAYLANE168 harness (stdlib only, read-only, nice -n 10, fuzz <=45s).

SMEM whole-PE census, hw_rev +-512 widening, Panel ID +-1024 widening,
Board/rev token census.
Parser reuse basis (quoted): sha/ck/a8/find_all/embedded/fv_start/walk/
inner_of/pe_of/a_runs/xml_runs_of/are2_runs/u32/aligned_pairs/bodies_of/
run_at/low_offs verbatim-pattern from scripts/test-displaylane167.py
(gzip2048 kernel, BootShim 464B+FD, LZMA FORMAT_ALONE FV_IMAGE
9E21FD93-... decompress, FFS walk base 8, UI name 0x15, PE32 sec 0x10).
Task1 method: case-insens 'smem' substring offsets on whole scratch PE
(lowercased bytes). Distinct containing ARE4 runs (>=4 printable).
Class by containing-run text: '%'->format; elif no space->identifier
(single token/filename); else code-adjacent. Per occurrence: containing
run + class + +-160B window overlapping ARE4 runs (logged). SMEM_ID_*
tokens by regex SMEM_ID_[A-Za-z0-9_]* exact + lowered counter.
Task2 method: windows [off-512,off+512) for hw_rev offs
[196943,196961,197058,229235] (lane167); ALL overlapping ARE4 runs
logged per window. Containing-run value-print formats = % specifiers
found in containing run text. Compare census = runs in any window
containing '=='/'!='/>='/'<=' substrings.
Verdict split (plain): EVIDENCED value-print if >=1 containing run has
%x/%d-style formats (read+print); NOT-EVIDENCED compare/select if zero
compare-operator runs (string evidence only, no disassembly).
Task3 method: windows centred @196562 run start: W512=[196050,197074),
W1024=[195538,197586). New runs = W1024 overlapping-run tuples not in
W512 set. Key tokens = maximal [A-Za-z0-9_]+ tokens in window-run texts
containing panel|dsi|init|return (case-insens); new key tokens =
W1024-only token set/counter. New tokens only reported.
Task4 method: runs containing any of Board/board/rev/Rev/REV
(case-sens exact substrings). Distinct tokens = maximal
[A-Za-z0-9_]+ tokens in those runs containing >=1 listed substring;
Counter over all such tokens whole-PE. Bounded list if <=40 distinct.
Task5 fuzz: Random(0xD168) master, 12 cases flip1/flipN/trunc on
mutated scratch copies, per-case signal.setitimer 2s, invariants on
are2 runs/bodies_of/smem_offs/aligned pairs; unmutated scratch baseline
reproduces PE sha + SMEM/hw_rev/Panel1024/board tokens verbatim first.
--seed expectation-flip: patch scratch 'S' @197085 (SMEM_ID_VENDOR0
start) -> 'x', assert seeded b"SMEM_ID_VENDOR0" count==1 (baseline)
-> FAIL rc1 (actual 0).
Scratch tmp/phase-displaylane168/ self-cleaned + verified absent.
"""
import argparse, hashlib, lzma, random, re, shutil, signal, struct, sys, time, uuid, zlib
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-displaylane168"
IMG = ROOT / "out/Mu-hakios-fd17.img"
EXT_EFI = Path("/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi")

IMG_SHA = "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56"
FD_SHA = "1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c"
INNER_SHA = "060d51b06c20b12bed205ba3976d169ab075401fdbfc6031da4d8016b21bcfbc"
DD_GUID, DD_TYPE, DD_FFS, DD_PE_LEN = "4138022F-06C7-4F79-9C94-7E33B511A4E7", 0x07, 323770, 323584
DD_PE_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
VERDICT = "DISPLAYLANE168-SMEM87OCC48RUN-VENDOR0ONLY-HWREVPRINT-EVIDENCED-PANEL1024NEWTOK1"
FV_GUID = uuid.UUID("9E21FD93-9C72-4C15-8C4B-E77F1DB2D792")
fails = []

ARE4 = re.compile(rb"[\x20-\x7e]{4,}")
ARE2 = re.compile(rb"[\x20-\x7e]{2,}")
PANELRE = re.compile(r"<PanelName>([^<]*)</PanelName>")
BODIES_EXPECT = [
    ("VirtioDSI", 211892, 213851, "640", "480", "DSI Model (640x480 24bpp)", 213822, 213874),
    ("AMS622MR01", 224460, 226558, "1080", "1920", "LSI Single DSI Vidoe Mode Panel (1080x1920 24bpp)", 228737, 228802),
    ("AMB667UM06", 230033, 232374, "1080", "2400", "LSI Single DSI Command Mode Panel (1080x2400 24bpp)", 234218, 234535),
    ("AMS667UK01", 235034, 237375, "1080", "2400", "LSI Single DSI Command Mode Panel (1080x2400 24bpp)", 239219, 239479),
    ("AMS646UJ01", 239958, 242299, "1080", "2400", "LSI Single DSI Command Mode Panel (1080x2400 24bpp)", 244143, 244397),
    ("AMS670TA01", 244854, 247193, "1080", "2400", "LSI Single DSI Command Mode Panel (1080x2400 24bpp)", 249037, 249207),
]
SMEM_OFFS_EXPECT = [197019, 197085, 197106, 203531, 249981, 249993, 250027, 250054, 250085, 250123,
    250135, 250159, 250185, 250197, 250222, 250269, 250284, 250318, 250332, 250366, 250404, 250419,
    250441, 250454, 250469, 250492, 250539, 250581, 250596, 250630, 250655, 250689, 250727, 250742,
    250765, 250833, 250848, 250868, 250936, 250951, 250985, 251033, 251078, 251096, 251130, 251155,
    251192, 251230, 251248, 251274, 251342, 251360, 251380, 251448, 251509, 251516, 251570, 251603,
    251784, 251817, 251839, 251859, 251872, 251955, 251972, 252010, 252096, 252190, 252213, 252223,
    252257, 252284, 252294, 252323, 252381, 252444, 252543, 252555, 252657, 252712, 252754, 252791,
    252817, 252906, 252964, 252978, 253030]
SMEM_RUNSPANS_EXPECT = [(196999, 197044), (197069, 197110), (203479, 203535), (249981, 250053),
    (250054, 250122), (250123, 250184), (250185, 250268), (250269, 250331), (250332, 250403),
    (250404, 250453), (250454, 250538), (250539, 250580), (250581, 250654), (250655, 250726),
    (250727, 250832), (250833, 250935), (250936, 251032), (251033, 251077), (251078, 251154),
    (251155, 251229), (251230, 251341), (251342, 251447), (251448, 251508), (251509, 251515),
    (251516, 251569), (251570, 251602), (251603, 251658), (251776, 251816), (251817, 251830),
    (251831, 251851), (251852, 251917), (251945, 252029), (252088, 252144), (252145, 252202),
    (252203, 252256), (252257, 252273), (252274, 252349), (252350, 252414), (252415, 252475),
    (252514, 252575), (252657, 252703), (252704, 252745), (252746, 252808), (252809, 252862),
    (252863, 252923), (252964, 252977), (252978, 253029), (253030, 253062)]
HWREV_OFFS_EXPECT = [196943, 196961, 197058, 229235]
HWREV_WIN512_COUNTS_EXPECT = [42, 42, 42, 27]
HWREV_CONTAINING_EXPECT = [(196934, "%a QUEST HW_REV : 0x%x"), (196958, "%a HW_REV : 0x%x, ndx=%d"),
    (197046, "Dispaly_Get_Hw_Revsion"), (229232, "%a HW_REV = %d")]
PANELID_RUN_START = 196562
PANELID_NEWKEYTOK_EXPECT = {"samsung_panel_reset": 1}
PANELID_NEW_RUN_STARTS_EXPECT = [195536, 195554, 195574, 195597, 195639, 195686, 195732, 195780,
    195809, 195849, 195902, 195947, 195989, 197112, 197159, 197193, 197220, 197248, 197273, 197314,
    197334, 197342, 197359, 197404, 197427, 197470, 197478, 197506, 197542, 197568, 197576]
BOARD_SUBS = ["Board", "board", "rev", "Rev", "REV"]
BOARD_PECOUNTS_EXPECT = {"Board": 1, "board": 0, "rev": 0, "Rev": 1, "REV": 3}
BOARD_RUN_STARTS_EXPECT = [196934, 196958, 197046, 201215, 229232]
BOARD_TOKENS_EXPECT = {"HW_REV": 3, "Dispaly_Get_Hw_Revsion": 1, "DragonBoard": 1}
SMEM_ID_OFF = 197085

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
def are2_runs(blob):
    return [(mm.start(), mm.end(), mm.group().decode("ascii", "replace")) for mm in ARE2.finditer(blob)]
def u32(blob, o): return struct.unpack_from("<I", blob, o)[0]
def aligned_pairs(blob, lo=240, hi=8192):
    return [(o, u32(blob, o), u32(blob, o + 4)) for o in range(0, len(blob) - 7, 4)
            if lo <= u32(blob, o) <= hi and lo <= u32(blob, o + 4) <= hi]
def bodies_of(blob):
    out = []
    for s, e, name in xml_runs_of(blob):
        txt = blob.find(b"</DSIInitSequence>", s)
        seg = blob[s:(txt + 18) if txt >= 0 else e].decode("ascii", "replace")
        dm = re.search(r"<PanelDescription>([^<]*)", seg)
        hm = re.search(r"<HorizontalActive[^>]*>([^<]*)", seg)
        vm = re.search(r"<VerticalActive[^>]*>([^<]*)", seg)
        op = blob.find(b"<DSIInitSequence>", s)
        out.append((name, s, e, hm.group(1) if hm else None, vm.group(1) if vm else None,
                    dm.group(1) if dm else None, op, (txt + 18) if txt >= 0 else None))
    return out
def run_at(runs, o):
    for s, e, t in runs:
        if s <= o < e: return (s, e, t)
    return None
def low_offs(blob, tok_lower):
    low = blob.lower()
    return [mm.start() for mm in re.finditer(re.escape(tok_lower), low)]
def smem_offs(blob):
    return low_offs(blob, b"smem")
def smem_class(run_text):
    if "%" in run_text: return "format"
    if " " not in run_text: return "identifier"
    return "code-adjacent"
def win_runs(runs, centre, half):
    lo, hi = centre - half, centre + half
    return lo, hi, [(s, e, t) for s, e, t in runs if e > lo and s < hi]
def keytokens(wruns):
    out = Counter()
    for s, e, t in wruns:
        for w in re.findall(r"[A-Za-z0-9_]+", t):
            if any(k in w.lower() for k in ("panel", "dsi", "init", "return")):
                out[w] += 1
    return out

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true"); args = ap.parse_args()
    try:
        ck(IMG.exists(), f"exists {IMG}")
        if fails: raise SystemExit(2)
        signal.signal(signal.SIGALRM, _alarm)
        img = IMG.read_bytes()
        ck(len(img) == 1564672 and sha(img) == IMG_SHA, f"FD17 img MATCH size=1564672 sha={sha(img)}")
        plain, fd, dec = embedded(img)
        ck(len(fd) == 3145728 and sha(fd) == FD_SHA and dec.eof, f"FD sha={sha(fd)} size=3145728 gzipEOF={dec.eof}")
        inn = inner_of(fd)
        ck(len(inn) == 9232392 and sha(inn) == INNER_SHA, f"inner FV sha={sha(inn)} size=9232392")
        rows = walk(inn, 8)
        ck(len(rows) == 97, f"inner FFS count={len(rows)} (expect 97)")
        r = next(x for x in rows if x["name"] == "DisplayDxe")
        pe0, pe_off = pe_of(r)
        SCRATCH.mkdir(parents=True, exist_ok=True)
        base_path = SCRATCH / "DisplayDxePE-baseline.bin"; base_path.write_bytes(pe0)
        pe = base_path.read_bytes()
        match = (r["guid"] == DD_GUID and r["type"] == DD_TYPE and r["size"] == DD_FFS
                 and pe == pe0 and len(pe) == DD_PE_LEN and sha(pe) == DD_PE_SHA)
        print(f"PE-EXTRACT DisplayDxe guid={r['guid']} type={hex(r['type'])} FFS={r['size']} PElen={len(pe)} PEsha={sha(pe)} scratch={base_path} MATCH={match}")
        ck(match, f"DisplayDxe PE(from scratch copy) len=323584 sha={DD_PE_SHA} MATCH={match}")
        if EXT_EFI.exists():
            ck(EXT_EFI.read_bytes() == pe, "tree DisplayDxe.efi byte-identical to FD17 PE")
        runs4 = a_runs(pe)
        bodies = bodies_of(pe)
        ck(bodies == BODIES_EXPECT, f"6 bodies re-verified n={len(bodies)}")
        # ---- task1: SMEM census whole-PE ----
        soffs = smem_offs(pe)
        sruns = sorted({run_at(runs4, o) for o in soffs if run_at(runs4, o)})
        print(f"SMEM-CENSUS occ_n={len(soffs)} distinct_runs={len(sruns)} exact_SMEM_n={pe.count(b'SMEM')}")
        for s, e, t in sruns:
            occ_in = pe.lower()[s:e].count(b"smem")
            print(f"SMEM-RUN {s} {e} len={e-s} occ_in_run={occ_in} class={smem_class(t)} text={t!r}")
        occ_classes = []
        neigh_counts = []
        for o in soffs:
            rr = run_at(runs4, o)
            cls = smem_class(rr[2]) if rr else "NO-RUN"
            occ_classes.append(cls)
            wlo, whi = o - 160, o + 160
            wr = [(s, e, t) for s, e, t in runs4 if e > wlo and s < whi]
            neigh_counts.append(len(wr))
            print(f"SMEM-OCC off={o} class={cls} run={rr} neigh160=[{wlo},{whi}) runs_n={len(wr)}")
            for s, e, t in wr:
                print(f"SMEM-NEIGH160 off={o} run={s} {e} {t!r}")
        occ_cnt = Counter(occ_classes); run_cnt = Counter(smem_class(t) for s, e, t in sruns)
        print(f"SMEM-SUMMARY occ={dict(occ_cnt)} runs={dict(run_cnt)} neigh160_counts min={min(neigh_counts)} max={max(neigh_counts)} sum={sum(neigh_counts)}")
        id_exact = Counter(re.findall(rb"SMEM_ID_[A-Za-z0-9_]*", pe))
        id_low = Counter(re.findall(rb"smem_id_[a-z0-9_]*", pe.lower()))
        print(f"SMEM_ID-CENSUS exact={dict(id_exact)} lowered={dict(id_low)}")
        print("SMEM-VERDICT: SMEM_ID_VENDOR0 x1 only (@197085 in run @197069); no SMEM_ID_* beyond VENDOR0 whole-PE")
        ck(soffs == SMEM_OFFS_EXPECT and len(soffs) == 87,
           f"SMEM occurrences verbatim n={len(soffs)}")
        ck([(s, e) for s, e, t in sruns] == SMEM_RUNSPANS_EXPECT and len(sruns) == 48
           and dict(occ_cnt) == {"format": 63, "identifier": 4, "code-adjacent": 20}
           and dict(run_cnt) == {"format": 31, "identifier": 4, "code-adjacent": 13}
           and min(neigh_counts) == 4 and max(neigh_counts) == 12 and sum(neigh_counts) == 539,
           f"SMEM 48 distinct runs spans+classes verbatim occ={dict(occ_cnt)} runs={dict(run_cnt)} neigh={min(neigh_counts)}/{max(neigh_counts)}/{sum(neigh_counts)}")
        ck(dict(id_exact) == {b"SMEM_ID_VENDOR0": 1} and dict(id_low) == {b"smem_id_vendor0": 1}
           and pe.count(b"SMEM_ID_VENDOR0") == 1 and SMEM_OFFS_EXPECT.count(SMEM_ID_OFF) == 1,
           "SMEM_ID_* beyond VENDOR0: none (VENDOR0 x1 only)")
        # ---- task2: hw_rev widened +-512 ----
        hoffs = low_offs(pe, b"hw_rev")
        ck(hoffs == HWREV_OFFS_EXPECT, f"hw_rev offsets verbatim {hoffs}")
        containing = []
        compare_runs = []
        win_counts = []
        for o in hoffs:
            lo, hi, wr = win_runs(runs4, o, 512)
            win_counts.append(len(wr))
            rr = run_at(runs4, o)
            containing.append((rr[0], rr[2]))
            fmts = re.findall(r"%[-+ #0]*[0-9]*[diouxX%]|%a", rr[2]) if rr else []
            print(f"HWREV512 @{o} window=[{lo},{hi}) runs_n={len(wr)} containing_run={rr} containing_formats={fmts}")
            for s, e, t in wr:
                mk = "*" if rr and s == rr[0] else " "
                print(f"HWREV512-RUN @{o}{mk} {s} {e} {t!r}")
                if any(op in t for op in ("==", "!=", ">=", "<=")):
                    compare_runs.append((o, s, t))
        print(f"HWREV-WIDE containing={containing} win_counts={win_counts} compare_op_runs={compare_runs}")
        print("HWREV-VERDICT EVIDENCED value-print/read-format: 3/4 containing runs print values "
              "('%a QUEST HW_REV : 0x%x', '%a HW_REV : 0x%x, ndx=%d', '%a HW_REV = %d'); 4th is "
              "'Dispaly_Get_Hw_Revsion' getter name. NOT-EVIDENCED compare/select: zero ==/!=/>/<= "
              "runs in +-512 windows; '=' at @229232 is print-format, AMB667UM06 init adjacency is string-only")
        ck(win_counts == HWREV_WIN512_COUNTS_EXPECT and containing == HWREV_CONTAINING_EXPECT,
           f"hw_rev +-512 windows counts={win_counts} containing runs verbatim")
        ck(compare_runs == [] and sum(1 for s, t in containing if "%x" in t or "%d" in t) == 3,
           "hw_rev verdict basis: value-print formats x3 containing runs; compare-operator runs x0")
        # ---- task3: Panel ID widen +-1024 ----
        lo5, hi5, wr5 = win_runs(runs4, PANELID_RUN_START, 512)
        lo10, hi10, wr10 = win_runs(runs4, PANELID_RUN_START, 1024)
        newruns = [x for x in wr10 if x not in wr5]
        k5 = keytokens(wr5); k10 = keytokens(wr10)
        only10 = {k: v for k, v in sorted(k10.items()) if k not in k5}
        print(f"PANELID-WIDE512 [{lo5},{hi5}) runs_n={len(wr5)} keytokens={dict(sorted(k5.items()))}")
        print(f"PANELID-WIDE1024 [{lo10},{hi10}) runs_n={len(wr10)} new_runs_n={len(newruns)}")
        for s, e, t in newruns:
            print(f"PANELID-NEWRUN1024 {s} {e} {t!r}")
        print(f"PANELID-NEWKEYTOK1024-ONLY {only10} (key=token containing panel|dsi|init|return insens; no 'return' tokens in either window)")
        print("PANELID1024-VERDICT: new key tokens only ['samsung_panel_reset' x1 @run195554]; "
              "no new DSI/init/return key tokens beyond +-512 set")
        ck(len(wr5) == 44 and len(wr10) == 75 and len(newruns) == 31
           and [s for s, e, t in newruns] == PANELID_NEW_RUN_STARTS_EXPECT
           and only10 == PANELID_NEWKEYTOK_EXPECT and k10.get("samsung_panel_reset") == 1,
           f"PanelID +-1024 runs_n=75 new_runs=31 new-key-tokens={only10}")
        # ---- task4: Board/rev tokens census ----
        pecounts = {x: pe.count(x.encode()) for x in BOARD_SUBS}
        bruns = [(s, e, t) for s, e, t in runs4 if any(x in t for x in BOARD_SUBS)]
        tokcnt = Counter()
        for s, e, t in bruns:
            for w in re.findall(r"[A-Za-z0-9_]+", t):
                if any(x in w for x in BOARD_SUBS):
                    tokcnt[w] += 1
        print(f"BOARDREV-COUNTS pe_exact={pecounts} runs_n={len(bruns)} distinct_tokens={len(tokcnt)}")
        for s, e, t in bruns:
            print(f"BOARDREV-RUN {s} {e} {t!r}")
        for w, c in sorted(tokcnt.items(), key=lambda kv: (-kv[1], kv[0])):
            print(f"BOARDREV-TOK {w!r} x{c}")
        print(f"BOARDREV-SUMMARY distinct={dict(sorted(tokcnt.items()))} (<=40 distinct bounded list complete)")
        ck(pecounts == BOARD_PECOUNTS_EXPECT and [s for s, e, t in bruns] == BOARD_RUN_STARTS_EXPECT
           and len(bruns) == 5 and dict(tokcnt) == BOARD_TOKENS_EXPECT and len(tokcnt) == 3,
           f"Board/board/rev/Rev/REV census verbatim runs={BOARD_RUN_STARTS_EXPECT} tokens={dict(tokcnt)}")
        # ---- task5: baseline + fuzz ----
        print(f"BASELINE sha={sha(pe)} bodies_n={len(bodies)} smem_n={len(soffs)} smem_runs={len(sruns)} hwrev={hoffs} panel1024_newkey={only10} boardtok={dict(tokcnt)}")
        ck(sha(pe) == DD_PE_SHA and bodies == BODIES_EXPECT and soffs == SMEM_OFFS_EXPECT
           and hoffs == HWREV_OFFS_EXPECT and only10 == PANELID_NEWKEYTOK_EXPECT and dict(tokcnt) == BOARD_TOKENS_EXPECT,
           "unmutated baseline (scratch copy) reproduces PE sha+tokens verbatim")
        master = random.Random(0xD168)
        print(f"FUZZ-START Random(0xD168)=Random({0xD168}) cases=12 per-case-timeout=2s wall<=45s region=173700-250000 scratch={SCRATCH}")
        violations, ok_cases, t0 = [], 0, time.monotonic()
        for idxc in range(12):
            case_seed = master.getrandbits(32); crng = random.Random(case_seed)
            kind = ["flip1", "flipN", "trunc", "flip1"][idxc % 4]
            mut = bytearray(pe); offsets, trunc_to = [], None
            if kind == "trunc":
                trunc_to = crng.randrange(173701, 220601); mut = mut[:trunc_to]; offsets = [trunc_to]
            else:
                nflip = 1 if kind == "flip1" else crng.randrange(2, 9)
                offsets = sorted(crng.sample(range(173700, 250000), nflip))
                for o in offsets: mut[o] = (mut[o] + crng.randrange(1, 256)) & 0xFF
            mut = bytes(mut)
            sp = SCRATCH / f"fuzz-{idxc:02d}-DisplayDxePE.bin"; sp.write_bytes(mut)
            signal.setitimer(signal.ITIMER_REAL, 2.0)
            try:
                back = sp.read_bytes()
                r1, r2 = are2_runs(back), are2_runs(back)
                b1, b2 = bodies_of(back), bodies_of(back)
                s1, s2 = smem_offs(back), smem_offs(back)
                a1 = aligned_pairs(back)
                nonov = all(r1[i][1] <= r1[i + 1][0] for i in range(len(r1) - 1))
                checks = {
                    "scratch_sha_stable": back == mut and sha(back) == sha(mut),
                    "rescan_stable": r1 == r2 and b1 == b2 and s1 == s2,
                    "runs_nonoverlap_sorted": nonov and all(r1[i][0] < r1[i + 1][0] for i in range(len(r1) - 1)),
                    "runs_within_len_ge2": all(0 <= s < e <= len(back) and e - s >= 2 for s, e, t in r1),
                    "bodies_within_len": all(0 <= b[1] < b[2] <= len(back) for b in b1),
                    "smem_bounded": all(0 <= o < len(back) for o in s1) and len(s1) <= len(back),
                    "aligned_bounded": len(a1) <= max(1, len(back) // 8) and all(o % 4 == 0 and o + 8 <= len(back) for o, x, y in a1),
                }
                bad = [k for k, v in checks.items() if not v]
                if bad: violations.append(dict(case=idxc, kind=kind, seed=case_seed, offsets=offsets, trunc_to=trunc_to, error=f"invariant:{bad}"))
                else: ok_cases += 1
                print(f"FUZZ-CASE idx={idxc} kind={kind} seed={case_seed} offsets={offsets} trunc_to={trunc_to} mut_len={len(mut)} sha={sha(mut)} checks={checks} runs={len(r1)} bodies={len(b1)} smem={len(s1)} aligned={len(a1)} status={'VIOLATION:' + str(bad) if bad else 'ok'}")
            except CaseTimeout:
                violations.append(dict(case=idxc, kind=kind, seed=case_seed, offsets=offsets, trunc_to=trunc_to, error="HANG>2s FINDING"))
                print(f"FUZZ-CASE idx={idxc} kind={kind} seed={case_seed} offsets={offsets} trunc_to={trunc_to} status=HANG-FINDING")
            except Exception as e:
                violations.append(dict(case=idxc, kind=kind, seed=case_seed, offsets=offsets, trunc_to=trunc_to, error=f"EXCEPTION {type(e).__name__}: {e}"))
                print(f"FUZZ-CASE idx={idxc} kind={kind} seed={case_seed} offsets={offsets} trunc_to={trunc_to} status=EXCEPTION-FINDING {type(e).__name__}: {e}")
            finally:
                signal.setitimer(signal.ITIMER_REAL, 0)
        elapsed = time.monotonic() - t0
        print(f"FUZZ-SUMMARY cases=12 ok={ok_cases} violations={len(violations)} records={violations} elapsed={elapsed:.3f}s budget<=45s master=Random(0xD168)")
        ck(elapsed <= 45.0, f"fuzz wall elapsed={elapsed:.3f}s <=45s")
        ck(violations == [], f"fuzz extractor invariants no-crash/no-hang/bounded violations={violations}")
        ck(ok_cases == 12, f"fuzz ok cases={ok_cases}/12")
        ck(sha(IMG.read_bytes()) == IMG_SHA, "production FD17 img untouched by fuzz")
        # ---- seed ----
        if args.seed:
            orig = bytes(pe[SMEM_ID_OFF:SMEM_ID_OFF + 1])
            seeded = bytearray(pe); seeded[SMEM_ID_OFF:SMEM_ID_OFF + 1] = b"x"
            sp = SCRATCH / "seed-DisplayDxePE.bin"; sp.write_bytes(bytes(seeded))
            scount = sp.read_bytes().count(b"SMEM_ID_VENDOR0")
            print(f"SEED expectation-flip patched 'S' @{SMEM_ID_OFF} orig={orig!r}->b'x' in {sp}; seeded b'SMEM_ID_VENDOR0' count={scount} baseline=1")
            ck(orig == b"S" and scount == 1, "seeded SMEM_ID_VENDOR0 count==baseline(1) expectation-flip (must FAIL; orig-anchor also asserted)")
            ck(sha(IMG.read_bytes()) == IMG_SHA, "production FD17 img untouched by seed")
        print(f"VERDICT={VERDICT}")
        print(f"IMG_SHA={IMG_SHA} DD_PE={DD_PE_SHA} DD_PE_LEN={len(pe)} BODIES_N={len(bodies)} SMEM_N={len(soffs)} FUZZMASTER=Random(0xD168)")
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
