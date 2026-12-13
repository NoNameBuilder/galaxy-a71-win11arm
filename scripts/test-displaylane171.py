#!/usr/bin/env python3
"""DISPLAYLANE171 harness (stdlib only, read-only, nice -n 10, fuzz <=45s).

68 distinct 'panel' tokens classified, power_up/down-null runs,
DSIDriver_MinimalInit fail context.
Parser reuse basis (quoted): sha/ck/a8/find_all/embedded/fv_start/walk/
inner_of/pe_of/a_runs/xml_runs_of/are2_runs/u32/aligned_pairs/bodies_of/
run_at/low_offs/win_runs/sp_tokens/panel_tokens verbatim-pattern from
scripts/test-displaylane170.py (gzip2048 kernel, BootShim 464B+FD, LZMA
FORMAT_ALONE FV_IMAGE 9E21FD93-... decompress, FFS walk base 8, UI name
0x15, PE32 section 0x10). Census regenerated in scratch PE copy.
Task1 classification (deterministic lexical rules, priority order):
 XML-field: token in {PanelName,PanelDescription} (element names in the
  6 XML bodies, x12 each = open+close per body).
 format-string: token in {Panel,panel} standalone word tokens (message/
  printf occurrences; Panel 12/17 occ in %-runs, panel 7/14).
 driver-module: token startswith Panel_boe_/Panel_sharp_/
  Panel_secondary_/ss_dsi_panel_, or in {sim_cmd_panel,sim_dual_cmd_panel,
  sim_dual_vid_panel,sim_vid_panel}, or == MDP_Panel_BacklightType
  (panel HW model/driver config names + driver enum type).
 function-name: token startswith check_support_panel_/
  display_panel_power_/MDPPLATFORM_CONFIG_, or in explicit set
  {samsung_check_support_panel,samsung_panel_power_up,samsung_panel_reset,
  samsung_panel_select_xml_data,MDPDetectPanel,MDPPanelDeInit,MDPPanelInit,
  MDPPanelSendCommandSequence,FindPanelIndex,GetPanelXmlConfig,
  GETPANELXMLINFO,I2CPanelSendCommandSequence,SendPanelXMLSequence}.
 other: remainder (variables/fields/subsystem/symbol names; expected
  {DisplayPanelPowerControl,PanelId,PanelOrientation,num_panel,
  pPanelConfig,panel_color,panel_list_max,panel_type}).
Top5 by occurrences (tie alphabetical).
Task2 method: null runs @196112/@196143 exact ARE4 tuples; windows
+-160 centred on run starts; 'function is null' find_all. Verdict
EVIDENCED plainly if both run texts literally contain that wording.
Task3 method: MinimalInit run @196232 +-256=[195976,196488); ALL
overlapping ARE4 runs logged; neighbour class by run text:
'%'->format else name/plain. Counts asserted.
Task4 fuzz: Random(0xD171) master, 12 cases flip1/flipN/trunc on
mutated scratch copies, per-case signal.setitimer 2s, invariants on
are2 runs/bodies_of/sp_tokens/panel_tokens/aligned pairs; unmutated
scratch baseline reproduces PE sha + 68-token census verbatim first.
--seed expectation-flip: patch scratch 'n' @196137 ('null' in
power_up-null run) -> 'x', assert seeded b"function is null"
count==2 (baseline) -> FAIL rc1 (actual 1).
Scratch tmp/phase-displaylane171/ self-cleaned + verified absent.
"""
import argparse, hashlib, lzma, random, re, shutil, signal, struct, sys, time, uuid, zlib
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-displaylane171"
IMG = ROOT / "out/Mu-hakios-fd17.img"
EXT_EFI = Path("/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi")

IMG_SHA = "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56"
FD_SHA = "1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c"
INNER_SHA = "060d51b06c20b12bed205ba3976d169ab075401fdbfc6031da4d8016b21bcfbc"
DD_GUID, DD_TYPE, DD_FFS, DD_PE_LEN = "4138022F-06C7-4F79-9C94-7E33B511A4E7", 0x07, 323770, 323584
DD_PE_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
VERDICT = "DISPLAYLANE171-PANEL68-CLS-F30D26X2F2O8-TOP5-NULL-EV-MININIT18"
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
PANEL_TOKENS_EXPECT = {
    "check_support_panel_ANA6705_AMS667UK01": (1, 239919), "check_support_panel_ANA6705_AMS670TD01": (1, 244815),
    "check_support_panel_S6E3FA9_AMB667UM06": (1, 229679), "check_support_panel_S6E3FA9_AMS667UK01": (1, 234995),
    "display_panel_power_down_ANA6705_AMS667UK01": (1, 239875), "display_panel_power_down_ANA6705_AMS670TD01": (1, 244771),
    "display_panel_power_down_S6E3FA9_AMB667UM06": (1, 229485), "display_panel_power_down_S6E3FA9_AMS667UK01": (1, 234951),
    "display_panel_power_up_ANA6705_AMS667UK01": (1, 239833), "display_panel_power_up_ANA6705_AMS670TD01": (1, 244729),
    "display_panel_power_up_PBA_BOOTING": (2, 229096), "display_panel_power_up_S6E3FA9_AMB667UM06": (1, 229303),
    "display_panel_power_up_S6E3FA9_AMS667UK01": (1, 234897), "DisplayPanelPowerControl": (1, 175063),
    "FindPanelIndex": (2, 204181), "GetPanelXmlConfig": (1, 205200), "GETPANELXMLINFO": (1, 204748),
    "I2CPanelSendCommandSequence": (1, 249751), "MDP_Panel_BacklightType": (5, 228923),
    "MDPDetectPanel": (1, 183205), "MDPPanelDeInit": (1, 181861), "MDPPanelInit": (1, 181456),
    "MDPPanelSendCommandSequence": (2, 181560), "MDPPLATFORM_CONFIG_GETPANELCONFIG": (1, 183113),
    "MDPPLATFORM_CONFIG_GETPANELDTINFO": (1, 190746), "MDPPLATFORM_CONFIG_GETPANELSUPPORTFLAGS": (2, 189103),
    "MDPPLATFORM_CONFIG_RESETPANEL": (1, 215794), "num_panel": (2, 197672), "Panel": (17, 189356),
    "panel": (14, 174213), "Panel_boe_amoled_fhd_plus_dsc_cmd": (1, 203772),
    "Panel_boe_amoled_wqhd_dsc_cmd": (1, 203704), "Panel_boe_amoled_wqhd_dsc_vid": (1, 203738),
    "panel_color": (1, 229875), "panel_list_max": (1, 196179), "Panel_secondary_truly_1080p_cmd": (1, 203876),
    "Panel_secondary_truly_1080p_vid": (1, 203912), "Panel_sharp_wqhd_dualdsi_cmd": (1, 203810),
    "Panel_sharp_wqhd_dualdsi_vid": (1, 203843), "panel_type": (1, 229861), "PanelDescription": (12, 211971),
    "PanelId": (1, 255742), "PanelName": (12, 211935), "PanelOrientation": (1, 254822),
    "pPanelConfig": (1, 215009), "samsung_check_support_panel": (1, 196204), "samsung_panel_power_up": (1, 196089),
    "samsung_panel_reset": (1, 195554), "samsung_panel_select_xml_data": (1, 196532),
    "SendPanelXMLSequence": (1, 216173), "sim_cmd_panel": (1, 207872), "sim_dual_cmd_panel": (1, 208096),
    "sim_dual_vid_panel": (1, 207648), "sim_vid_panel": (1, 207424),
    "ss_dsi_panel_ANA6705_AMS646UJ01_FHD": (1, 209732), "ss_dsi_panel_ANA6705_AMS667UK01_FHD": (1, 209956),
    "ss_dsi_panel_ANA6705_AMS670TD01_FHD": (1, 209508), "ss_dsi_panel_NT36672A_B6P064YQ5LP_FHD": (1, 208836),
    "ss_dsi_panel_NT36672A_B6TMA60_FHD": (1, 209060), "ss_dsi_panel_NT36672A_PM6300JB1_FHD": (1, 209284),
    "ss_dsi_panel_PBA_BOOTING_FHD": (1, 211300), "ss_dsi_panel_S6E3FA7_AMS604NL07_FHD": (1, 208612),
    "ss_dsi_panel_S6E3FA9_AMB667UM06_FHD": (1, 210404), "ss_dsi_panel_S6E3FA9_AMB667UM07_FHD": (1, 210628),
    "ss_dsi_panel_S6E3FA9_AMS667UK01_FHD": (1, 210180), "ss_dsi_panel_S6E3FC2_AMS670TA01_FHD": (1, 208388),
    "ss_dsi_panel_SW83106_FHD": (1, 210852), "ss_dsi_panel_SW83106_WM6676Z21_FHD": (1, 211076),
}
CLASS_COUNTS_EXPECT = {"function-name": 30, "driver-module": 26, "other": 8, "XML-field": 2, "format-string": 2}
OTHER_EXPECT = {"DisplayPanelPowerControl", "PanelId", "PanelOrientation", "num_panel", "pPanelConfig",
                "panel_color", "panel_list_max", "panel_type"}
TOP5_EXPECT = [("Panel", 17), ("panel", 14), ("PanelDescription", 12), ("PanelName", 12),
               ("MDP_Panel_BacklightType", 5)]
NULL_RUNS_EXPECT = [(196112, 196141, "%a: power_up function is null"),
                    (196143, 196174, "%a: power_down function is null")]
NULL_NEIGH160_EXPECT = {196112: (12, [195947, 195989, 196020, 196061, 196079, 196089, 196112, 196143,
                                     196176, 196204, 196232, 196263]),
    196143: (13, [195947, 195989, 196020, 196061, 196079, 196089, 196112, 196143, 196176, 196204,
                  196232, 196263, 196302])}
MININIT_RUN = (196232, 196261, "%a DSIDriver_MinimalInit fail")
MININIT_WIN256_STARTS_EXPECT = [195947, 195989, 196020, 196061, 196079, 196089, 196112, 196143, 196176,
    196204, 196232, 196263, 196302, 196316, 196361, 196393, 196414, 196445]
SEED_OFF = 196137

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
FUNC_SET = {"samsung_check_support_panel", "samsung_panel_power_up", "samsung_panel_reset",
    "samsung_panel_select_xml_data", "MDPDetectPanel", "MDPPanelDeInit", "MDPPanelInit",
    "MDPPanelSendCommandSequence", "FindPanelIndex", "GetPanelXmlConfig", "GETPANELXMLINFO",
    "I2CPanelSendCommandSequence", "SendPanelXMLSequence"}
SIM_SET = {"sim_cmd_panel", "sim_dual_cmd_panel", "sim_dual_vid_panel", "sim_vid_panel"}
def classify(tok):
    if tok in ("PanelName", "PanelDescription"): return "XML-field"
    if tok in ("Panel", "panel"): return "format-string"
    if tok.startswith(("Panel_boe_", "Panel_sharp_", "Panel_secondary_", "ss_dsi_panel_")) \
       or tok in SIM_SET or tok == "MDP_Panel_BacklightType": return "driver-module"
    if tok.startswith(("check_support_panel_", "display_panel_power_", "MDPPLATFORM_CONFIG_")) \
       or tok in FUNC_SET: return "function-name"
    return "other"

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
        # ---- task1: classify 68 panel tokens ----
        pt = panel_tokens(pe)
        print(f"PANEL68-REGEN distinct_n={len(pt)} total_occ={sum(v[0] for v in pt.values())}")
        classes = {}
        for tok in pt:
            classes.setdefault(classify(tok), []).append(tok)
        for clsname in ("function-name", "driver-module", "other", "XML-field", "format-string"):
            members = sorted(classes.get(clsname, []))
            print(f"CLASS {clsname} count={len(members)} members={members}")
        class_counts = {k: len(v) for k, v in classes.items()}
        print(f"CLASS-COUNTS {class_counts} sum={sum(class_counts.values())}")
        top5 = sorted(pt.items(), key=lambda kv: (-kv[1][0], kv[0]))[:5]
        top5_pairs = [(w, c) for w, (c, f) in top5]
        print(f"TOP5-BY-OCC {top5_pairs} detail={top5}")
        ck(pt == PANEL_TOKENS_EXPECT and len(pt) == 68 and sum(v[0] for v in pt.values()) == 128,
           "68-token census regenerated verbatim (lane170 data)")
        ck(class_counts == CLASS_COUNTS_EXPECT and sum(class_counts.values()) == 68
           and set(classes["other"]) == OTHER_EXPECT and set(classes["XML-field"]) == {"PanelName", "PanelDescription"}
           and set(classes["format-string"]) == {"Panel", "panel"},
           f"class counts+members verbatim {class_counts} (rules in docstring)")
        ck(top5_pairs == TOP5_EXPECT, f"top5 by occurrences verbatim {top5_pairs}")
        # ---- task2: null runs ----
        null_offs = find_all(pe, b"function is null")
        print(f"NULLWORD function-is-null offs={null_offs} count={pe.count(b'function is null')}")
        for s0, e0, t0 in NULL_RUNS_EXPECT:
            rr = run_at(runs4, s0)
            print(f"NULL-RUN exact={rr} expect=({s0}, {e0}, {t0!r}) match={rr == (s0, e0, t0)}")
        for centre in (196112, 196143):
            lo, hi, wr = win_runs(runs4, centre, 160)
            n_exp, starts_exp = NULL_NEIGH160_EXPECT[centre]
            print(f"NULLNEIGH160 centre={centre} window=[{lo},{hi}) runs_n={len(wr)} starts={[s for s,e,t in wr]}")
            for s, e, t in wr:
                print(f"NULLNEIGH160-RUN centre={centre} {s} {e} {t!r}")
            ck(len(wr) == n_exp and [s for s, e, t in wr] == starts_exp,
               f"null-run @{centre} +-160 neighbours verbatim n={len(wr)}")
        print("NULL-VERDICT EVIDENCED plainly: both runs literally read 'power_up function is null' / "
              "'power_down function is null' (string wording evidenced; no execution/stub-frame claim)")
        ck([run_at(runs4, s) for s, e, t in NULL_RUNS_EXPECT] == NULL_RUNS_EXPECT
           and null_offs == [196125, 196158] and pe.count(b"function is null") == 2
           and all("function is null" in t for s, e, t in NULL_RUNS_EXPECT),
           "null runs verbatim + wording EVIDENCED basis")
        # ---- task3: MinimalInit fail context ----
        mrun = run_at(runs4, MININIT_RUN[0])
        print(f"MININIT-RUN run={mrun} substring_off={pe.find(b'DSIDriver_MinimalInit')} exact_count={pe.count(b'DSIDriver_MinimalInit fail')}")
        lo, hi, wr = win_runs(runs4, MININIT_RUN[0], 256)
        nclass = Counter()
        print(f"MININIT-WIN256 centre={MININIT_RUN[0]} window=[{lo},{hi}) runs_n={len(wr)}")
        for s, e, t in wr:
            cl = "format" if "%" in t else "name/plain"
            nclass[cl] += 1
            print(f"MININIT256-RUN {s} {e} class={cl} {t!r}")
        print(f"MININIT-VERDICT verbatim '%a DSIDriver_MinimalInit fail' @196232; neighbours class format={nclass['format']} name/plain={nclass['name/plain']} (name runs: samsung_panel_power_up @196089, samsung_check_support_panel @196204)")
        ck(mrun == MININIT_RUN and pe.count(b"DSIDriver_MinimalInit fail") == 1
           and pe.find(b"DSIDriver_MinimalInit") == 196235,
           f"MinimalInit run verbatim {mrun}")
        ck([s for s, e, t in wr] == MININIT_WIN256_STARTS_EXPECT and len(wr) == 18
           and dict(nclass) == {"format": 16, "name/plain": 2},
           f"MinimalInit +-256 neighbours verbatim n={len(wr)} classes={dict(nclass)}")
        # ---- task4: baseline + fuzz ----
        spt = sp_tokens(pe)
        print(f"BASELINE sha={sha(pe)} bodies_n={len(bodies)} panel_distinct={len(pt)} classes={class_counts} top5={top5_pairs}")
        ck(sha(pe) == DD_PE_SHA and bodies == BODIES_EXPECT and pt == PANEL_TOKENS_EXPECT
           and class_counts == CLASS_COUNTS_EXPECT and spt == SP_TOKENS_EXPECT,
           "unmutated baseline (scratch copy) reproduces PE sha+68-token census verbatim")
        master = random.Random(0xD171)
        print(f"FUZZ-START Random(0xD171)=Random({0xD171}) cases=12 per-case-timeout=2s wall<=45s region=173700-250000 scratch={SCRATCH}")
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
        print(f"FUZZ-SUMMARY cases=12 ok={ok_cases} violations={len(violations)} records={violations} elapsed={elapsed:.3f}s budget<=45s master=Random(0xD171)")
        ck(elapsed <= 45.0, f"fuzz wall elapsed={elapsed:.3f}s <=45s")
        ck(violations == [], f"fuzz extractor invariants no-crash/no-hang/bounded violations={violations}")
        ck(ok_cases == 12, f"fuzz ok cases={ok_cases}/12")
        ck(sha(IMG.read_bytes()) == IMG_SHA, "production FD17 img untouched by fuzz")
        # ---- seed ----
        if args.seed:
            orig = bytes(pe[SEED_OFF:SEED_OFF + 1])
            seeded = bytearray(pe); seeded[SEED_OFF:SEED_OFF + 1] = b"x"
            sp = SCRATCH / "seed-DisplayDxePE.bin"; sp.write_bytes(bytes(seeded))
            scount = sp.read_bytes().count(b"function is null")
            print(f"SEED expectation-flip patched 'n' @{SEED_OFF} orig={orig!r}->b'x' in {sp}; seeded b'function is null' count={scount} baseline=2")
            ck(orig == b"n" and scount == 2, "seeded function-is-null count==baseline(2) expectation-flip (must FAIL; orig-anchor also asserted)")
            ck(sha(IMG.read_bytes()) == IMG_SHA, "production FD17 img untouched by seed")
        print(f"VERDICT={VERDICT}")
        print(f"IMG_SHA={IMG_SHA} DD_PE={DD_PE_SHA} DD_PE_LEN={len(pe)} BODIES_N={len(bodies)} PANEL_DISTINCT={len(pt)} FUZZMASTER=Random(0xD171)")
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
