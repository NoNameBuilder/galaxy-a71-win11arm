#!/usr/bin/env python3
"""DISPLAYLANE172 harness (stdlib only, read-only, nice -n 10, fuzz <=45s).

PanelId occurrences/class, num_panel/panel_list_max/panel_type/
pPanelConfig windows, PanelOrientation/panel_color contexts, XML-body
PanelId-field recheck.
Parser reuse basis (quoted): sha/ck/a8/find_all/embedded/fv_start/walk/
inner_of/pe_of/a_runs/xml_runs_of/are2_runs/u32/aligned_pairs/bodies_of/
run_at/win_runs/sp_tokens/panel_tokens verbatim-pattern from
scripts/test-displaylane171.py (gzip2048 kernel, BootShim 464B+FD, LZMA
FORMAT_ALONE FV_IMAGE 9E21FD93-... decompress, FFS walk base 8, UI name
0x15, PE32 section 0x10). Census regenerated in scratch PE copy.
Task1 method: exact-byte find_all for PanelId/PanelID/panelId/panelID
whole-PE + lowercase panelid. Per occurrence: containing ARE4 run,
+-192B window overlapping runs (logged). Class rule: containing run
text == token exactly and no '%' -> code-adjacent field-name string
(46B-stride name-table cluster: neighbours are standalone field names);
'%' in run -> format-string. Verdict plain from that rule.
Task2 method: exact-byte offsets per token (num_panel x2 incl. cont
run @197806; others x1); windows +-192 centred on FIRST offset, ALL
overlapping ARE4 runs logged. Linkage census per window: distinct
maximal tokens containing 'id' (insens) in window runs + runs with
hex constants 0[xX][0-9a-fA-F]+. Verdict NOT-EVIDENCED select-linkage
if id tokens are only generic read/print/XML-field names and no run
binds the variable to panel selection (print formats %d/%x noted).
Task3 method: PanelOrientation/panel_color first offsets, +-160B
windows centred on substring offsets, ALL overlapping runs logged.
Task4 method: per body span [xml_start,close_end) byte counts of
PanelId/PanelID/panelId + lowered panelid; headline x0 expected.
Task5 fuzz: Random(0xD172) master, 12 cases flip1/flipN/trunc on
mutated scratch copies, per-case signal.setitimer 2s, invariants on
are2 runs/bodies_of/panel_tokens/aligned pairs; unmutated scratch
baseline reproduces PE sha + token counts verbatim before fuzz.
--seed expectation-flip: patch scratch 'P' @255742 -> 'x', assert
seeded b"PanelId" count==1 (baseline) -> FAIL rc1 (actual 0).
Scratch tmp/phase-displaylane172/ self-cleaned + verified absent.
"""
import argparse, hashlib, lzma, random, re, shutil, signal, struct, sys, time, uuid, zlib
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-displaylane172"
IMG = ROOT / "out/Mu-hakios-fd17.img"
EXT_EFI = Path("/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi")

IMG_SHA = "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56"
FD_SHA = "1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c"
INNER_SHA = "060d51b06c20b12bed205ba3976d169ab075401fdbfc6031da4d8016b21bcfbc"
DD_GUID, DD_TYPE, DD_FFS, DD_PE_LEN = "4138022F-06C7-4F79-9C94-7E33B511A4E7", 0x07, 323770, 323584
DD_PE_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
VERDICT = "DISPLAYLANE172-PANELID1-FIELDNAME-NOTFMT-OTH4-LINKNOTEV-XML0FIELD"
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
SP_TOKENS_EXPECT = {"samsung_panel_power_up": [196089], "samsung_panel_reset": [195554],
                    "samsung_panel_select_xml_data": [196532]}
PANELID_OFF = 255742
PANELID_RUN = (255742, 255749, "PanelId")
PANELID_WIN192_STARTS = [255558, 255604, 255650, 255696, 255742, 255788, 255834, 255880, 255926]
# token -> (exact-byte offsets, centre(first), win_half, starts, containing_run, id_tokens, hex_runs_n)
OTH_TOKENS = {
    "num_panel": ([197672, 197806], 197672, 192,
        [197478, 197506, 197542, 197568, 197576, 197604, 197616, 197634, 197656, 197686, 197769, 197785, 197820],
        (197656, 197684, "read_ddi_id ++: num_panel=%d"),
        ["Invalid", "id1", "id2", "id3", "read_ddi_id", "read_ddi_id_cont"], 0),
    "panel_list_max": ([196179], 196179, 192,
        [195989, 196020, 196061, 196079, 196089, 196112, 196143, 196176, 196204, 196232, 196263, 196302, 196316, 196361],
        (196176, 196202, "%a panel_list_max : %d ++ "),
        ["DSIDriver_MinimalInit", "ddi_id", "valid_bit_mask"], 0),
    "panel_type": ([229861], 229861, 192,
        [229637, 229673, 229679, 229718, 229741, 229768, 229802, 229836, 229861, 229891, 229916, 229932, 229953, 229975, 230007, 230033],
        (229861, 229889, "panel_type=%x panel_color=%x"),
        ["DSIChannelId", "DSIVirtualId", "DSI_Channel_IDType", "data_idx", "id"], 1),
    "pPanelConfig": ([215009], 215009, 192,
        [214786, 214829, 214928, 214980, 215032, 215111, 215147, 215185],
        (214980, 215030, "DisplayDxe: DSIDriver_Write: pPanelConfig is NULL!"),
        ["DSIDriver_Init", "DSIDriver_Write", "ID", "Invalid"], 0),
}
ORIENT_OFF = 254822
ORIENT_RUN = (254822, 254838, "PanelOrientation")
ORIENT_WIN160_STARTS = [254776, 254822, 254868, 254914, 254960]
COLOR_OFF = 229875
COLOR_WIN160_STARTS = [229679, 229718, 229741, 229768, 229802, 229836, 229861, 229891, 229916, 229932,
                       229953, 229975, 230007, 230033]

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
def win_runs(runs, centre, half):
    lo, hi = centre - half, centre + half
    return lo, hi, [(s, e, t) for s, e, t in runs if e > lo and s < hi]
def sp_tokens(blob):
    runs = a_runs(blob); out = {}
    for s, e, t in runs:
        for mm in re.finditer(r"[A-Za-z0-9_]+", t):
            w = mm.group()
            if "samsung_panel" in w.lower():
                out.setdefault(w, []).append(s + mm.start())
    return {k: sorted(v) for k, v in sorted(out.items())}
def panel_tokens(blob):
    runs = a_runs(blob); cnt = Counter(); first = {}
    for s, e, t in runs:
        for mm in re.finditer(r"[A-Za-z0-9_]+", t):
            w = mm.group()
            if "panel" in w.lower():
                cnt[w] += 1; first.setdefault(w, s + mm.start())
    return {w: (cnt[w], first[w]) for w in cnt}
def id_tokens_of(wruns):
    return sorted({w for s, e, t in wruns for w in re.findall(r"[A-Za-z0-9_]+", t) if "id" in w.lower()})
def hex_runs_of(wruns):
    return [(s, re.findall(r"0[xX][0-9a-fA-F]+", t)) for s, e, t in wruns
            if re.search(r"0[xX][0-9a-fA-F]+", t)]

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
        ck(bodies == BODIES_EXPECT, f"6 bodies anchor n={len(bodies)}")
        # ---- task1: PanelId occurrences + class ----
        variants = {tok.decode(): find_all(pe, tok) for tok in [b"PanelId", b"PanelID", b"panelId", b"panelID"]}
        print(f"PANELID-VARIANTS {variants} lowered_panelid_n={pe.lower().count(b'panelid')}")
        pid_run = run_at(runs4, PANELID_OFF)
        print(f"PANELID-OCC off={PANELID_OFF} run={pid_run} class_basis run_eq_token={pid_run[2] == 'PanelId'} pct_in_run={'%' in pid_run[2]}")
        lo, hi, wr = win_runs(runs4, PANELID_OFF, 192)
        print(f"PANELID-WIN192 centre={PANELID_OFF} window=[{lo},{hi}) runs_n={len(wr)}")
        for s, e, t in wr:
            print(f"PANELID192-RUN {s} {e} {t!r}")
        strides = [wr[i + 1][0] - wr[i][0] for i in range(len(wr) - 1)]
        print(f"PANELID-VERDICT class=code-adjacent field-name string (standalone run == 'PanelId', no '%'; "
              f"46B-stride name-table neighbours UnderflowColor/Invert*Polarity/DSIRefreshRate/DSILanes); "
              f"NOT format-string; struct-field binding beyond field-name table NOT-EVIDENCED by strings")
        ck(variants == {"PanelId": [PANELID_OFF], "PanelID": [], "panelId": [], "panelID": []}
           and pe.lower().count(b"panelid") == 1 and pid_run == PANELID_RUN,
           "PanelId variants verbatim: PanelId x1 @255742, PanelID/panelId/panelID x0")
        ck([s for s, e, t in wr] == PANELID_WIN192_STARTS and len(wr) == 9 and strides == [46] * 8
           and all("%" not in t for s, e, t in wr),
           f"PanelId +-192 runs verbatim n=9 stride46 x8, no-% runs (field-name table, not format)")
        # ---- task2: other4 tokens +-192 + linkage census ----
        for tok, (offs_exp, centre, half, starts_exp, run_exp, id_exp, hexn_exp) in OTH_TOKENS.items():
            offs = find_all(pe, tok.encode())
            rr = run_at(runs4, centre)
            wlo, whi, wwr = win_runs(runs4, centre, half)
            idt = id_tokens_of(wwr); hexr = hex_runs_of(wwr)
            print(f"OTH {tok!r} byte_offs={offs} centre(first)={centre} containing_run={rr}")
            print(f"OTH-WIN192 {tok} window=[{wlo},{whi}) runs_n={len(wwr)} starts={[s for s,e,t in wwr]}")
            for s, e, t in wwr:
                print(f"OTH192-RUN tok={tok} {s} {e} {t!r}")
            print(f"OTH-LINK {tok} id_tokens={idt} hex_runs_n={len(hexr)} hex={hexr[:4]}")
            print(f"OTH-VERDICT {tok} NOT-EVIDENCED select-linkage: window id tokens generic "
                  f"(read/print/XML-field names above), hex-run count {len(hexr)}; no run binds this "
                  f"variable to panel selection (value-print formats in containing/neighbour runs only)")
            ck(offs == offs_exp and rr == run_exp and [s for s, e, t in wwr] == starts_exp
               and idt == id_exp and len(hexr) == hexn_exp,
               f"{tok} offsets+window+containing+id-linkage census verbatim")
        # ---- task3: PanelOrientation + panel_color +-160 ----
        for lab, off_exp, run_exp, starts_exp in [
                ("ORIENT", ORIENT_OFF, ORIENT_RUN, ORIENT_WIN160_STARTS),
                ("COLOR", COLOR_OFF, OTH_TOKENS["panel_type"][4], COLOR_WIN160_STARTS)]:
            tokb = b"PanelOrientation" if lab == "ORIENT" else b"panel_color"
            offs = find_all(pe, tokb); rr = run_at(runs4, off_exp)
            wlo, whi, wwr = win_runs(runs4, off_exp, 160)
            print(f"{lab} tok={tokb.decode()!r} offs={offs} containing_run={rr}")
            print(f"{lab}WIN160 centre={off_exp} window=[{wlo},{whi}) runs_n={len(wwr)} id_tokens={id_tokens_of(wwr)}")
            for s, e, t in wwr:
                print(f"{lab}160-RUN {s} {e} {t!r}")
            ck(offs == [off_exp] and rr == run_exp and [s for s, e, t in wwr] == starts_exp,
               f"{lab} first-occurrence +-160 verbatim n={len(wwr)}")
        print("ORIENT/ COLOR-VERDICT: PanelOrientation standalone field-name run in same 46B name-table "
              "(neighbours InterfaceType/InterfaceColorFormat/H*FrontPorch); panel_color in print run "
              "'panel_type=%x panel_color=%x' — value-print only, select-linkage NOT-EVIDENCED")
        # ---- task4: XML body spans PanelId-field recheck ----
        span_counts = []
        for name, s, e, _H, _V, _d, _op, ce in bodies:
            seg = pe[s:ce]
            c = (seg.count(b"PanelId"), seg.count(b"PanelID"), seg.count(b"panelId"), seg.lower().count(b"panelid"))
            span_counts.append(c)
            print(f"XMLSPAN {name} span=[{s},{ce}) PanelId={c[0]} PanelID={c[1]} panelId={c[2]} lowered={c[3]}")
        print("XMLFIELD-VERDICT re-verified: PanelId bytes inside all 6 body spans x0 (no PanelId FIELD in any body, lane167)")
        ck(span_counts == [(0, 0, 0, 0)] * 6 and len(bodies) == 6,
           "XML body spans PanelId-variant bytes x0 all 6 bodies")
        # ---- task5: baseline + fuzz ----
        pt = panel_tokens(pe); spt = sp_tokens(pe)
        var_counts = {k: len(v) for k, v in variants.items()}
        oth_counts = {tok: len(find_all(pe, tok.encode())) for tok in OTH_TOKENS}
        print(f"BASELINE sha={sha(pe)} bodies_n={len(bodies)} panel_distinct={len(pt)} variants={var_counts} oth={oth_counts}")
        ck(sha(pe) == DD_PE_SHA and bodies == BODIES_EXPECT and len(pt) == 68
           and var_counts == {"PanelId": 1, "PanelID": 0, "panelId": 0, "panelID": 0}
           and oth_counts == {"num_panel": 2, "panel_list_max": 1, "panel_type": 1, "pPanelConfig": 1}
           and spt == SP_TOKENS_EXPECT,
           "unmutated baseline (scratch copy) reproduces PE sha+token counts verbatim")
        master = random.Random(0xD172)
        print(f"FUZZ-START Random(0xD172)=Random({0xD172}) cases=12 per-case-timeout=2s wall<=45s region=173700-250000 scratch={SCRATCH}")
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
                p1, p2 = panel_tokens(back), panel_tokens(back)
                a1 = aligned_pairs(back)
                nonov = all(r1[i][1] <= r1[i + 1][0] for i in range(len(r1) - 1))
                checks = {
                    "scratch_sha_stable": back == mut and sha(back) == sha(mut),
                    "rescan_stable": r1 == r2 and b1 == b2 and p1 == p2,
                    "runs_nonoverlap_sorted": nonov and all(r1[i][0] < r1[i + 1][0] for i in range(len(r1) - 1)),
                    "runs_within_len_ge2": all(0 <= s < e <= len(back) and e - s >= 2 for s, e, t in r1),
                    "bodies_within_len": all(0 <= b[1] < b[2] <= len(back) for b in b1),
                    "panel_tokens_bounded": all(0 <= f < len(back) and 1 <= c for c, f in p1.values()),
                    "aligned_bounded": len(a1) <= max(1, len(back) // 8) and all(o % 4 == 0 and o + 8 <= len(back) for o, x, y in a1),
                }
                bad = [k for k, v in checks.items() if not v]
                if bad: violations.append(dict(case=idxc, kind=kind, seed=case_seed, offsets=offsets, trunc_to=trunc_to, error=f"invariant:{bad}"))
                else: ok_cases += 1
                print(f"FUZZ-CASE idx={idxc} kind={kind} seed={case_seed} offsets={offsets} trunc_to={trunc_to} mut_len={len(mut)} sha={sha(mut)} checks={checks} runs={len(r1)} bodies={len(b1)} panel_toks={len(p1)} aligned={len(a1)} status={'VIOLATION:' + str(bad) if bad else 'ok'}")
            except CaseTimeout:
                violations.append(dict(case=idxc, kind=kind, seed=case_seed, offsets=offsets, trunc_to=trunc_to, error="HANG>2s FINDING"))
                print(f"FUZZ-CASE idx={idxc} kind={kind} seed={case_seed} offsets={offsets} trunc_to={trunc_to} status=HANG-FINDING")
            except Exception as e:
                violations.append(dict(case=idxc, kind=kind, seed=case_seed, offsets=offsets, trunc_to=trunc_to, error=f"EXCEPTION {type(e).__name__}: {e}"))
                print(f"FUZZ-CASE idx={idxc} kind={kind} seed={case_seed} offsets={offsets} trunc_to={trunc_to} status=EXCEPTION-FINDING {type(e).__name__}: {e}")
            finally:
                signal.setitimer(signal.ITIMER_REAL, 0)
        elapsed = time.monotonic() - t0
        print(f"FUZZ-SUMMARY cases=12 ok={ok_cases} violations={len(violations)} records={violations} elapsed={elapsed:.3f}s budget<=45s master=Random(0xD172)")
        ck(elapsed <= 45.0, f"fuzz wall elapsed={elapsed:.3f}s <=45s")
        ck(violations == [], f"fuzz extractor invariants no-crash/no-hang/bounded violations={violations}")
        ck(ok_cases == 12, f"fuzz ok cases={ok_cases}/12")
        ck(sha(IMG.read_bytes()) == IMG_SHA, "production FD17 img untouched by fuzz")
        # ---- seed ----
        if args.seed:
            orig = bytes(pe[PANELID_OFF:PANELID_OFF + 1])
            seeded = bytearray(pe); seeded[PANELID_OFF:PANELID_OFF + 1] = b"x"
            sp = SCRATCH / "seed-DisplayDxePE.bin"; sp.write_bytes(bytes(seeded))
            scount = sp.read_bytes().count(b"PanelId")
            print(f"SEED expectation-flip patched 'P' @{PANELID_OFF} orig={orig!r}->b'x' in {sp}; seeded b'PanelId' count={scount} baseline=1")
            ck(orig == b"P" and scount == 1, "seeded PanelId count==baseline(1) expectation-flip (must FAIL; orig-anchor also asserted)")
            ck(sha(IMG.read_bytes()) == IMG_SHA, "production FD17 img untouched by seed")
        print(f"VERDICT={VERDICT}")
        print(f"IMG_SHA={IMG_SHA} DD_PE={DD_PE_SHA} DD_PE_LEN={len(pe)} BODIES_N={len(bodies)} PANEL_DISTINCT={len(pt)} FUZZMASTER=Random(0xD172)")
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
