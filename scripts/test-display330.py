#!/usr/bin/env python3
"""DISPLAY330 harness (stdlib only, read-only, nice -n 10, fuzz <=2s/case).

DSITrafficMode owner-decision pack: ss panel XML (=1) vs DisplayDxe PE
body3 AMB667UM06 (=2) vs upstream/live panel-type dsi_cmd_mode.
Parser reuse basis (quoted): sha/ck/a8/embedded/fv_start/walk/inner_of/
pe_of/a_runs/xml_runs_of/are2_runs/u32/aligned_pairs/bodies_of/
panel_tokens verbatim-pattern from scripts/test-displaylane329.py
(gzip2048 kernel, BootShim 464B+FD, LZMA FORMAT_ALONE FV_IMAGE
9E21FD93-... decompress, FFS walk base 8, UI name 0x15, PE32 0x10).
Sources read-only: FD17 img out/Mu-hakios-fd17.img, tree DisplayDxe.efi,
ss XML in uefi tree, live-panel.dts (upstream r04 tree absent on disk).
Task1 method: ss XML DSITrafficMode occurrence (byte offsets/context).
Task2 method: PE body3 DSITrafficMode occurrence + all-bodies census;
tree .efi byte-identical to FD17 PE.
Task3 method: live DTS AMB node qcom,mdss-dsi-panel-type line verbatim.
Task4 method: full field-by-field diff PE body3 vs ss XML (all scalar
/sequence fields, whitespace-normalized) + lane327 15-tag subset diff.
Task5 fuzz: Random(0xD330) master, 12 cases flip1/flipN/trunc on
mutated scratch copies, per-case signal.setitimer 2s, invariants on
are2 runs/bodies_of/panel_tokens/aligned pairs/fields_of; unmutated
scratch baseline reproduces PE sha + counts verbatim before fuzz.
--seed [N] expectation-flip: patch scratch PE TrafficMode value byte
@231683 '2'->'1' (the owner-proposed byte), assert seeded value=='2'
(baseline) -> FAIL rc1 (actual '1'); production PE untouched.
Scratch tmp/phase-display-330/ self-cleaned + verified absent.
No binary edits; owner pack in docs/audits/display/.
"""
import argparse, hashlib, lzma, random, re, shutil, signal, struct, sys, time, uuid, zlib
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-display-330"
IMG = ROOT / "out/Mu-hakios-fd17.img"
EXT_EFI = Path("/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi")
SS_XML = Path("/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/RawFiles/Panel_ss_a71_S6E3FA9_fhd_cmd.xml")
LIVE_DTS = Path("/home/signalss/a71/hakios-devices/a71/tmp/live-panel.dts")

IMG_SHA = "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56"
FD_SHA = "1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c"
INNER_SHA = "060d51b06c20b12bed205ba3976d169ab075401fdbfc6031da4d8016b21bcfbc"
DD_GUID, DD_TYPE, DD_FFS, DD_PE_LEN = "4138022F-06C7-4F79-9C94-7E33B511A4E7", 0x07, 323770, 323584
DD_PE_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
VERDICT = "DISPLAY330-DSITRAFFICMODE-OWNER-PACK"
FV_GUID = uuid.UUID("9E21FD93-9C72-4C15-8C4B-E77F1DB2D792")
fails = []

ARE4 = re.compile(rb"[\x20-\x7e]{4,}")
ARE2 = re.compile(rb"[\x20-\x7e]{2,}")
PANELRE = re.compile(r"<PanelName>([^<]*)</PanelName>")
FIELDRE = re.compile(r"<([A-Za-z0-9_]+)(?:\s[^>]*)?>([^<]*)</\1>")
BODIES_EXPECT = [
    ("VirtioDSI", 211892, 213851, "640", "480", "DSI Model (640x480 24bpp)", 213822, 213874),
    ("AMS622MR01", 224460, 226558, "1080", "1920", "LSI Single DSI Vidoe Mode Panel (1080x1920 24bpp)", 228737, 228802),
    ("AMB667UM06", 230033, 232374, "1080", "2400", "LSI Single DSI Command Mode Panel (1080x2400 24bpp)", 234218, 234535),
    ("AMS667UK01", 235034, 237375, "1080", "2400", "LSI Single DSI Command Mode Panel (1080x2400 24bpp)", 239219, 239479),
    ("AMS646UJ01", 239958, 242299, "1080", "2400", "LSI Single DSI Command Mode Panel (1080x2400 24bpp)", 244143, 244397),
    ("AMS670TA01", 244854, 247193, "1080", "2400", "LSI Single DSI Command Mode Panel (1080x2400 24bpp)", 249037, 249207),
]
# (body_idx, xml_start, tag_lt, value_off, value, close_name_off)
TRAFFIC_CENSUS_EXPECT = [
    (0, 211892, 213285, 213301, "0", 213304),
    (1, 224460, 226058, 226102, "1", 226105),
    (2, 230033, 231639, 231683, "2", 231686),
    (3, 235034, 236640, 236684, "2", 236687),
    (4, 239958, 241564, 241608, "2", 241611),
    (5, 244854, 246458, 246502, "2", 246505),
]
SS_XML_SHA, SS_XML_LEN = "6c1236a27de01d8d40788ffd3e2ee48a8226bf5901623a170803b66b42fcf011", 2999
SS_TRAF = (1800, 1801, 1815, 1816, "1", 1819, 39)  # lt,name,gt,value_off,value,close_name_off,line
SS_TRAF_FULL = "<DSITrafficMode>1</DSITrafficMode>"
PE_TRAF_FULL = '<DSITrafficMode units="DSI_TrafficModeType">2</DSITrafficMode>'
BODY3_START, BODY3_END = 230033, 234807  # [start, after last </Group>)
BODY3_SHA = "2dd16e5da2ee5b73cf1af1c8d1a18027de73e2339fd2371d1d4bd310a98f3daa"
PE_PATCHED_SHA = "b417212d732e685459e2544f532e5ffebc80e6f03174d9e30029e6b2806916a5"  # 2->1 @231683
SEED_OFF = 231683
LIVE_SHA = "bcff26eaa976a6510da457cc919b69f6a3d6e00f24eb95a2170b45b60718ef55"
LIVE_LEN, LIVE_LINES = 467006, 9020
UP_NODE_OFF, UP_NODE_LINE = 363894, 7216
UP_TYPE_LINE_OFF, UP_TYPE_LINE, UP_STR_OFF = 365110, 7242, 365142
UP_TYPE_LINE_TXT = 'qcom,mdss-dsi-panel-type = "dsi_cmd_mode";'
DIFF_COMMON_EXPECT = [
    ("BacklightPmicControlType", "0", "2"), ("BacklightType", "0", "3"),
    ("DSIAutoRefreshFrameNumDiv", "2", "1"), ("DSITrafficMode", "2", "1"),
    ("PanelDescription", "LSI Single DSI Command Mode Panel (1080x2400 24bpp)",
     "ss a71 S6E3FA9 AMB667UM06 Command Mode Panel (1080x2400 24bpp)"),
    ("DSITermSequence", "05 28 00 FF 14 05 10 00 FF 78", "05 28 FF 14 05 10 FF 78"),
]
# scalar common diffs above pinned verbatim; DSIInitSequence pinned by rows below
INIT_PE_ROWS = ('05 11 00', 'FF 0A', '29 F0 5A 5A', '29 35 00', '29 F0 A5 A5',
    '29 2A 00 00 04 37', '29 2B 00 00 09 5F', '29 F0 5A 5A', '29 FC 5A 5A',
    '29 E5 13', '29 ED 00 4C', '29 F0 A5 A5', '29 FC A5 A5', '29 F0 5A 5A',
    '29 53 20', '29 51 03 FF', '29 F0 A5 A5', '29 F0 5A 5A',
    '29 B9 00 80 E8 09 00 00 00 11 03', '29 F0 A5 A5', 'FF 6E', 'FE 00 00 00', '29 29 00')
INIT_SS_ROWS = ('05 11', 'FF 0A', '39 F0 5A 5A', '39 35 00', '39 F0 A5 A5',
    '39 2A 00 00 04 37', '39 2B 00 00 09 5F', '39 F0 5A 5A', '39 FC 5A 5A',
    '39 E5 13', '39 ED 00 4C', '39 F0 A5 A5', '39 FC A5 A5', '39 F0 5A 5A',
    '39 B9 00 80 E8 09 00 00 00 11 03', '39 F0 A5 A5', 'FF 78', '05 29')
TERM_PE_ROWS = ('05 28 00', 'FF 14', '05 10 00', 'FF 78')
TERM_SS_ROWS = ('05 28', 'FF 14', '05 10', 'FF 78')
ONLY_PE_EXPECT = ['DSILP11AtInit', 'DSITimingCLKPostOverride', 'DSITimingCLKPostValue',
    'DSITimingCLKPreOverride', 'DSITimingCLKPreValue', 'DSITimingCLKPrepareOverride',
    'DSITimingCLKPrepareValue', 'DSITimingCLKTrailOverride', 'DSITimingCLKTrailValue',
    'DSITimingCLKZeroOverride', 'DSITimingCLKZeroValue', 'DSITimingHSExitOverride',
    'DSITimingHSExitValue', 'DSITimingHSPrepareOverride', 'DSITimingHSPrepareValue',
    'DSITimingHSRequestOverride', 'DSITimingHSRequestValue', 'DSITimingHSTrailOverride',
    'DSITimingHSTrailValue', 'DSITimingHSZeroOverride', 'DSITimingHSZeroValue',
    'DSITimingTAGetOverride', 'DSITimingTAGetValue', 'DSITimingTAGoOverride',
    'DSITimingTAGoValue', 'DSITimingTASureOverride', 'DSITimingTASureValue', 'PanelName']
ONLY_SS_EXPECT = ['DSIClockHSForceRequest', 'DSIForceCmdInVideoHS', 'DisplayResetInfo']
TAGS15 = ("HorizontalActive", "HorizontalFrontPorch", "HorizontalBackPorch", "HorizontalSyncPulse",
    "VerticalActive", "VerticalFrontPorch", "VerticalBackPorch", "VerticalSyncPulse",
    "DSIBitClockFrequency", "DSIColorFormat", "DSITrafficMode", "DSILanes",
    "DSIRefreshRate", "InterfaceType", "InterfaceColorFormat")

class CaseTimeout(Exception):
    pass

def _alarm(signum, frame): raise CaseTimeout()

def sha(b): return hashlib.sha256(b).hexdigest()
def ck(cond, msg):
    print(("ok   " if cond else "FAIL ") + msg)
    if not cond: fails.append(msg)
    return cond
def a8(x): return (x + 7) & ~7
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
            ss_ = int.from_bytes(blob[q:q + 3], "little"); st = blob[q + 3]
            if ss_ < 4 or q + ss_ > p + size: break
            pl = blob[q + 4:q + ss_]; secs.append((st, q + 4, pl))
            if st == 0x15: name = pl.decode("utf-16-le", "replace").rstrip("\x00")
            q = (q + ss_ + 3) & ~3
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
def panel_tokens(blob):
    runs = a_runs(blob); cnt = Counter(); first = {}
    for s, e, t in runs:
        for mm in re.finditer(r"[A-Za-z0-9_]+", t):
            w = mm.group()
            if "panel" in w.lower():
                cnt[w] += 1; first.setdefault(w, s + mm.start())
    return {w: (cnt[w], first[w]) for w in cnt}
def fields_of(seg_bytes):
    t = seg_bytes.decode("ascii", "replace")
    return [(m.group(1), " ".join(m.group(2).split())) for m in FIELDRE.finditer(t)]
def traf_occ(blob, start):
    m = re.search(rb"<DSITrafficMode(?:\s[^>]*)?>([^<]*)</DSITrafficMode>", blob[start:])
    if not m: return None
    lt = start + m.start(); voff = start + m.start(1)
    close = blob.find(b"</DSITrafficMode>", voff)
    return (lt, lt + 1, blob.find(b">", lt), voff, m.group(1).decode("ascii"),
            close + 2, blob[lt:close + 17].decode("ascii"))
def rows_of(seg_bytes, tag):
    m = re.search(r"<" + tag + r"(?:\s[^>]*)?>([^<]*)</" + tag + r">", seg_bytes.decode("ascii", "replace"))
    return tuple(x.strip() for x in m.group(1).strip().splitlines() if x.strip()) if m else ()

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", nargs="?", const=1, default=None, type=int); args = ap.parse_args()
    try:
        ck(IMG.exists() and SS_XML.exists() and EXT_EFI.exists() and LIVE_DTS.exists(),
           f"exists img/ss/pe/live (img={IMG.exists()} ss={SS_XML.exists()} pe={EXT_EFI.exists()} live={LIVE_DTS.exists()})")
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
        ck(EXT_EFI.read_bytes() == pe, "tree DisplayDxe.efi byte-identical to FD17 PE")
        bodies = bodies_of(pe)
        ck(bodies == BODIES_EXPECT, f"6 bodies anchor n={len(bodies)}")
        # ---- task1: ss XML DSITrafficMode occurrence ----
        ss = SS_XML.read_bytes()
        occ = traf_occ(ss, 0)
        line_no = ss[:occ[3]].count(b"\n") + 1 if occ else None
        k330_1 = (len(ss), sha(ss), occ[:6] + (line_no,) if occ else None, occ[6] if occ else None)
        print(f"K330-1 ss len={len(ss)} sha={sha(ss)} traf(lt,name,gt,value_off,value,close_name,line)={k330_1[2]} full={occ[6] if occ else None!r}")
        print(f"K330-1 ctx value±32={ss[occ[3]-32:occ[3]+33]!r}" if occ else "K330-1 ctx NONE")
        ck(k330_1 == (SS_XML_LEN, SS_XML_SHA, (SS_TRAF[0], SS_TRAF[1], SS_TRAF[2], SS_TRAF[3], SS_TRAF[4], SS_TRAF[5], SS_TRAF[6]), SS_TRAF_FULL),
           "ss XML pin + DSITrafficMode occurrence @1800/1816 value=1 line39 verbatim")
        # ---- task2: PE body3 + census ----
        census = []
        for idx, (nm, s0, e0, *_rest) in enumerate(BODIES_EXPECT):
            o = traf_occ(pe, s0)
            census.append((idx, s0, o[0], o[3], o[4], o[5]) if o else (idx, s0, None, None, None, None))
        b3 = bodies[2]; seg3 = pe[b3[1]:BODY3_END]; o3 = traf_occ(pe, b3[1])
        k330_2 = (tuple(census), (b3[1], BODY3_END, len(seg3), sha(seg3)),
                  (o3[0], o3[1], o3[2], o3[3], o3[4], o3[5]), o3[6], pe[SEED_OFF:SEED_OFF + 1],
                  pe.count(b"DSITrafficMode"))
        print(f"K330-2 census(idx,xmlstart,tag_lt,value_off,value,close_name)={census}")
        print(f"K330-2 body3 start={b3[1]} end={BODY3_END} len={len(seg3)} sha={sha(seg3)} traf={k330_2[2]} full={o3[6]!r} byte@231683={pe[SEED_OFF:SEED_OFF+1]!r} DSITrafficMode_count={pe.count(b'DSITrafficMode')}")
        print(f"K330-2 ctx value±32={pe[o3[3]-32:o3[3]+33]!r}")
        exp_census = [(i, s0, lt, vo, v, cn) for (i, s0, lt, vo, v, cn) in TRAFFIC_CENSUS_EXPECT]
        ck(tuple(census) == tuple(exp_census) and k330_2[1] == (BODY3_START, BODY3_END, BODY3_END - BODY3_START, BODY3_SHA)
           and k330_2[2] == (231639, 231640, 231682, 231683, "2", 231686) and o3[6] == PE_TRAF_FULL
           and pe[SEED_OFF:SEED_OFF + 1] == b"2" and pe.count(b"DSITrafficMode") == 13,
           "PE body3 DSITrafficMode @231639 value_off=231683 value=2 + 6-body census verbatim")
        # ---- task3: upstream/live panel-type ----
        live = LIVE_DTS.read_bytes(); lstart = live.find(b"ss_dsi_panel_S6E3FA9_AMB667UM06_FHD: ss_dsi_panel_S6E3FA9_AMB667UM06_FHD {")
        q = live.find(b'"dsi_cmd_mode"', lstart); lline = live.rfind(b"\n", 0, q) + 1
        ltxt = live[lline:live.find(b"\n", q)].decode("ascii").strip()
        k330_3 = (len(live), sha(live), live.count(b"\n") + (0 if live.endswith(b"\n") else 1),
                  lstart, live[:lstart].count(b"\n") + 1, lline, live[:lline].count(b"\n") + 1, q + 1, ltxt)
        print(f"K330-3 live len={len(live)} sha={sha(live)} node_off={lstart} node_line={k330_3[4]} type_line_off={lline} type_line={k330_3[6]} str_off={q+1} txt={ltxt!r}")
        ck(k330_3 == (LIVE_LEN, LIVE_SHA, LIVE_LINES, UP_NODE_OFF, UP_NODE_LINE, UP_TYPE_LINE_OFF, UP_TYPE_LINE, UP_STR_OFF, UP_TYPE_LINE_TXT),
           "live DTS AMB node panel-type=dsi_cmd_mode @7242 byte365142 verbatim")
        # ---- task4: field-by-field diff ----
        pf, sf = fields_of(seg3), fields_of(ss)
        pd, sd = dict(pf), dict(sf)
        common = sorted(set(pd) & set(sd)); onlyp = sorted(set(pd) - set(sd)); onlys = sorted(set(sd) - set(pd))
        diffs = tuple((k, pd[k], sd[k]) for k in common if pd[k] != sd[k])  # (tag, PE, ss)
        diffs_scalar = tuple(d for d in diffs if d[0] != "DSIInitSequence")
        k330_4 = (len(pf), len(sf), len(common), len(diffs), len(common) - len(diffs), onlyp, onlys)
        print(f"K330-4 PEfields={len(pf)} SSfields={len(sf)} common={len(common)} common_diff={len(diffs)} common_identical={len(common)-len(diffs)} onlyPE={len(onlyp)} onlySS={len(onlys)} union={len(set(pd)|set(sd))}")
        for d in diffs: print(f"K330-4 DIFF {d[0]} PE={d[1][:100]!r} SS={d[2][:100]!r}")
        print(f"K330-4 onlyPE={onlyp}")
        print(f"K330-4 onlySS={onlys}")
        print("K330-4-VERDICT plainly: TrafficMode is the ONLY diff in the lane326/327 15-tag subset, NOT only diff full-field (7 common-field diffs incl init/term sequences+backlight+autorefresh+description, plus 28 PE-only + 3 ss-only fields plainly)")
        ck(k330_4 == (69, 44, 41, 7, 34, ONLY_PE_EXPECT, ONLY_SS_EXPECT), "full field counts PE69/SS44/common41/diff7/identical34/onlyPE28/onlySS3 verbatim")
        ck(diffs_scalar == tuple(sorted(DIFF_COMMON_EXPECT, key=lambda x: x[0])) or set(diffs_scalar) == set(DIFF_COMMON_EXPECT),
           f"scalar common diffs verbatim {diffs_scalar}")
        ck(rows_of(seg3, "DSIInitSequence") == INIT_PE_ROWS and rows_of(ss, "DSIInitSequence") == INIT_SS_ROWS
           and rows_of(seg3, "DSITermSequence") == TERM_PE_ROWS and rows_of(ss, "DSITermSequence") == TERM_SS_ROWS,
           f"init rows PE{len(INIT_PE_ROWS)}/SS{len(INIT_SS_ROWS)} term rows PE{len(TERM_PE_ROWS)}/SS{len(TERM_SS_ROWS)} verbatim")
        sub = tuple((t, sd.get(t), pd.get(t)) for t in TAGS15 if sd.get(t) != pd.get(t))
        print(f"K330-4 subset15 diffs(tag,ss,PE)={sub}")
        ck(sub == (("DSITrafficMode", "1", "2"),) and len(TAGS15) == 15, "15-tag subset: DSITrafficMode 1-vs-2 only verbatim")
        # ---- task5: baseline + fuzz ----
        pt = panel_tokens(pe)
        print(f"BASELINE sha={sha(pe)} bodies_n={len(bodies)} panel_distinct={len(pt)}")
        ck(sha(pe) == DD_PE_SHA and bodies == BODIES_EXPECT and len(pt) == 68
           and k330_4[3] == 7 and sub == (("DSITrafficMode", "1", "2"),),
           "unmutated baseline (scratch copy) reproduces PE sha+token counts verbatim")
        print(f"FUZZ-START Random(0xD330)=Random({0xD330}) cases=12 per-case-timeout=2s region=173700-250000 scratch={SCRATCH}")
        master = random.Random(0xD330)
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
                segm = back[BODY3_START:BODY3_END] if len(back) > BODY3_START else b""
                f1 = fields_of(segm)
                nonov = all(r1[i][1] <= r1[i + 1][0] for i in range(len(r1) - 1))
                checks = {
                    "scratch_sha_stable": back == mut and sha(back) == sha(mut),
                    "rescan_stable": r1 == r2 and b1 == b2 and p1 == p2,
                    "runs_nonoverlap_sorted": nonov and all(r1[i][0] < r1[i + 1][0] for i in range(len(r1) - 1)),
                    "runs_within_len_ge2": all(0 <= s < e <= len(back) and e - s >= 2 for s, e, t in r1),
                    "bodies_within_len": all(0 <= b[1] < b[2] <= len(back) for b in b1),
                    "panel_tokens_bounded": all(0 <= f < len(back) and 1 <= c for c, f in p1.values()),
                    "aligned_bounded": len(a1) <= max(1, len(back) // 8) and all(o % 4 == 0 and o + 8 <= len(back) for o, x, y in a1),
                    "fields_bounded": all(re.fullmatch(r"[A-Za-z0-9_]+", t) and isinstance(v, str) for t, v in f1),
                }
                bad = [k for k, v in checks.items() if not v]
                if bad: violations.append(dict(case=idxc, kind=kind, seed=case_seed, offsets=offsets, trunc_to=trunc_to, error=f"invariant:{bad}"))
                else: ok_cases += 1
                print(f"FUZZ-CASE idx={idxc} kind={kind} seed={case_seed} offsets={offsets} trunc_to={trunc_to} mut_len={len(mut)} sha={sha(mut)} checks={checks} runs={len(r1)} bodies={len(b1)} panel_toks={len(p1)} aligned={len(a1)} fields={len(f1)} status={'VIOLATION:' + str(bad) if bad else 'ok'}")
            except CaseTimeout:
                violations.append(dict(case=idxc, kind=kind, seed=case_seed, offsets=offsets, trunc_to=trunc_to, error="HANG>2s FINDING"))
                print(f"FUZZ-CASE idx={idxc} kind={kind} seed={case_seed} offsets={offsets} trunc_to={trunc_to} status=HANG-FINDING")
            except Exception as e:
                violations.append(dict(case=idxc, kind=kind, seed=case_seed, offsets=offsets, trunc_to=trunc_to, error=f"EXCEPTION {type(e).__name__}: {e}"))
                print(f"FUZZ-CASE idx={idxc} kind={kind} seed={case_seed} offsets={offsets} trunc_to={trunc_to} status=EXCEPTION-FINDING {type(e).__name__}: {e}")
            finally:
                signal.setitimer(signal.ITIMER_REAL, 0)
        elapsed = time.monotonic() - t0
        print(f"FUZZ-SUMMARY cases=12 ok={ok_cases} violations={len(violations)} records={violations} elapsed={elapsed:.3f}s master=Random(0xD330)")
        ck(elapsed <= 45.0, f"fuzz wall elapsed={elapsed:.3f}s <=45s")
        ck(violations == [], f"fuzz extractor invariants no-crash/no-hang/bounded violations={violations}")
        ck(ok_cases == 12, f"fuzz ok cases={ok_cases}/12")
        ck(sha(IMG.read_bytes()) == IMG_SHA and EXT_EFI.read_bytes() == pe, "production FD17 img + tree PE untouched by fuzz")
        # ---- seed ----
        if args.seed is not None:
            orig = bytes(pe[SEED_OFF:SEED_OFF + 1])
            seeded = bytearray(pe); seeded[SEED_OFF] = 0x31  # '2'->'1', the owner-proposed byte
            sp = SCRATCH / "seed-DisplayDxePE.bin"; sp.write_bytes(bytes(seeded))
            back = sp.read_bytes(); sval = back[SEED_OFF:SEED_OFF + 1]
            print(f"SEED expectation-flip patched TrafficMode value @{SEED_OFF} orig={orig!r}->b'1' in {sp}; seeded value={sval!r} baseline=b'2' seeded_sha={sha(back)} owner_sha={PE_PATCHED_SHA}")
            ck(sha(back) == PE_PATCHED_SHA, "seeded scratch sha == owner-proposed patched sha (info anchor)")
            ck(orig == b"2" and sval == b"2", "seeded TrafficMode value==baseline(b'2') expectation-flip (must FAIL; orig-anchor also asserted)")
            ck(sha(IMG.read_bytes()) == IMG_SHA and EXT_EFI.read_bytes() == pe, "production FD17 img + tree PE untouched by seed")
        print(f"VERDICT={VERDICT}")
        print(f"IMG_SHA={IMG_SHA} DD_PE={DD_PE_SHA} DD_PE_LEN={len(pe)} BODIES_N={len(bodies)} PANEL_DISTINCT={len(pt)} FUZZMASTER=Random(0xD330)")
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
