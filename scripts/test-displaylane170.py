#!/usr/bin/env python3
"""DISPLAYLANE170 harness (stdlib only, read-only, nice -n 10, fuzz <=45s).

samsung_panel_power_up +-512 classes, gEfiSMEMProtocolGuid /
SMEM_ID_VENDOR0 +-256 contexts, whole-PE 'panel' distinct-token census,
TinyDixplay/DixplayDxe headline, three-function gaps.
Parser reuse basis (quoted): sha/ck/a8/find_all/embedded/fv_start/walk/
inner_of/pe_of/a_runs/xml_runs_of/are2_runs/u32/aligned_pairs/bodies_of/
run_at/low_offs/win_runs/sp_tokens verbatim-pattern from
scripts/test-displaylane169.py (gzip2048 kernel, BootShim 464B+FD, LZMA
FORMAT_ALONE FV_IMAGE 9E21FD93-... decompress, FFS walk base 8, UI name
0x15, PE32 section 0x10).
Task1 method: token @196089 (samsung_panel_power_up, lane169 census),
window +-512=[195577,196601), ALL overlapping ARE4 runs logged. Class
counts per keyword (case-insens substring in window-run texts + byte-
slice occurrences): gpio/power/regulator/dsi/sleep. Verdict plain
present/absent per class (string adjacency only, no execution claim).
Task2 method: gEfiSMEMProtocolGuid exact substring @197015 in run
@196999; window centred on RUN START 196999 +-256=[196743,197255).
SMEM_ID_VENDOR0 substring @197085 (run @197069, x1 whole-PE lane168);
window centred on SUBSTRING 197085 +-256=[196829,197341). ALL
overlapping ARE4 runs logged both. Single-run re-verify: exact count
x1 + containing run span.
Task3 method: distinct tokens = maximal [A-Za-z0-9_]+ tokens in ARE4
runs containing 'panel' (case-insens; covers Panel/panel/PANEL +
embedded). Per distinct token: count + first offset (logged ALL;
68 distinct > 30 bound -> brief reports count, log carries full list).
Exact byte counts Panel/panel/PANEL separately. Dixplay headline:
exact bytes TinyDixplay/DixplayDxe (+TinyDisplay contrast) find_all.
Task4 method: gaps computed in-harness from measured samsung_panel_*
token offsets (reset@195554, power_up@196089, select@196532 lanes
165-169): power_up-reset, select-power_up, select-reset.
Task5 fuzz: Random(0xD170) master, 12 cases flip1/flipN/trunc on
mutated scratch copies, per-case signal.setitimer 2s, invariants on
are2 runs/bodies_of/sp_tokens/aligned pairs; unmutated scratch
baseline reproduces PE sha + tokens verbatim before fuzz.
--seed expectation-flip: patch scratch 's' @196089 -> 'x', assert
seeded b"samsung_panel_power_up" count==1 (baseline) -> FAIL rc1 (0).
Scratch tmp/phase-displaylane170/ self-cleaned + verified absent.
"""
import argparse, hashlib, lzma, random, re, shutil, signal, struct, sys, time, uuid, zlib
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-displaylane170"
IMG = ROOT / "out/Mu-hakios-fd17.img"
EXT_EFI = Path("/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi")

IMG_SHA = "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56"
FD_SHA = "1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c"
INNER_SHA = "060d51b06c20b12bed205ba3976d169ab075401fdbfc6031da4d8016b21bcfbc"
DD_GUID, DD_TYPE, DD_FFS, DD_PE_LEN = "4138022F-06C7-4F79-9C94-7E33B511A4E7", 0x07, 323770, 323584
DD_PE_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
VERDICT = "DISPLAYLANE170-POWERUP-GPIO9PWR3DSI1-REGSLP0-SMEMGUID1-PANEL68TOK-DIX13"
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
POWERUP_OFF = 196089
POWERUP_WIN512_STARTS_EXPECT = [195574, 195597, 195639, 195686, 195732, 195780, 195809, 195849, 195902,
    195947, 195989, 196020, 196061, 196079, 196089, 196112, 196143, 196176, 196204, 196232, 196263,
    196302, 196316, 196361, 196393, 196414, 196445, 196491, 196517, 196525, 196532, 196562, 196593]
POWERUP_KW_EXPECT = {"gpio": (9, 9), "power": (3, 3), "regulator": (0, 0), "dsi": (1, 1), "sleep": (0, 0)}
GEFI_RUN = (196999, 197044, "%a : failed get gEfiSMEMProtocolGuid Protocol")
GEFI_SUB_OFF = 197015
SMEMID_RUN = (197069, 197110, "%a : failed get SMEM_ID_VENDOR0 from smem")
SMEMID_OFF = 197085
GEFI_WIN256_STARTS_EXPECT = [196741, 196765, 196789, 196818, 196847, 196872, 196897, 196912, 196934,
    196958, 196984, 196999, 197046, 197069, 197112, 197159, 197193, 197220, 197248]
SMEMID_WIN256_STARTS_EXPECT = [196818, 196847, 196872, 196897, 196912, 196934, 196958, 196984, 196999,
    197046, 197069, 197112, 197159, 197193, 197220, 197248, 197273, 197314, 197334]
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
DIX_OFFS_EXPECT = [215111, 215147, 215185, 215241, 215290, 215342, 215399, 215450, 215716, 215761,
                   215959, 215996, 216161]
GAPS_EXPECT = (535, 443, 978)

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
    """distinct maximal tokens containing 'panel' (insens) -> (count, first_offset)."""
    runs = a_runs(blob); cnt = Counter(); first = {}
    for s, e, t in runs:
        for mm in re.finditer(r"[A-Za-z0-9_]+", t):
            w = mm.group()
            if "panel" in w.lower():
                cnt[w] += 1; first.setdefault(w, s + mm.start())
    return {w: (cnt[w], first[w]) for w in cnt}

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
        # ---- task1: power_up +-512 + classes ----
        prun = run_at(runs4, POWERUP_OFF)
        lo, hi, wr = win_runs(runs4, POWERUP_OFF, 512)
        print(f"POWERUP-RUN token@samsung_panel_power_up off={POWERUP_OFF} run={prun} count={pe.count(b'samsung_panel_power_up')}")
        print(f"POWERUP-WIN512 centre={POWERUP_OFF} window=[{lo},{hi}) runs_n={len(wr)}")
        for s, e, t in wr:
            print(f"POWERUP512-RUN {s} {e} {t!r}")
        kw = {}
        for k in ("gpio", "power", "regulator", "dsi", "sleep"):
            kruns = [(s, t) for s, e, t in wr if k in t.lower()]
            kw[k] = (len(kruns), pe[lo:hi].lower().count(k.encode()), kruns)
            print(f"POWERUP512-KW {k} runs_n={len(kruns)} occ_slice={kw[k][1]} {kruns}")
        print("POWERUP-VERDICT sequence classes present: GPIO x9 (all before token, reset cluster @195574-196020), "
              "power x3 (token + power_up/down-null runs @196112/@196143 just after), DSI x1 (@196232 "
              "'%a DSIDriver_MinimalInit fail'); absent plainly: regulator x0, sleep x0 in +-512 window")
        ck(prun == (196089, 196111, "samsung_panel_power_up") and pe.count(b"samsung_panel_power_up") == 1
           and [s for s, e, t in wr] == POWERUP_WIN512_STARTS_EXPECT and len(wr) == 33,
           f"power_up +-512 runs verbatim n={len(wr)}")
        ck(all(kw[k][:2] == POWERUP_KW_EXPECT[k] for k in POWERUP_KW_EXPECT),
           "power_up class counts verbatim gpio(9,9) power(3,3) regulator(0,0) dsi(1,1) sleep(0,0)")
        # ---- task2: gEfiSMEMProtocolGuid + SMEM_ID_VENDOR0 ----
        grun = run_at(runs4, GEFI_SUB_OFF); srun = run_at(runs4, SMEMID_OFF)
        goffs = find_all(pe, b"gEfiSMEMProtocolGuid"); soffs_id = find_all(pe, b"SMEM_ID_VENDOR0")
        print(f"GEFI run={grun} substring_offs={goffs} exact_count={pe.count(b'gEfiSMEMProtocolGuid')}")
        print(f"SMEMID run={srun} substring_offs={soffs_id} exact_count={pe.count(b'SMEM_ID_VENDOR0')}")
        for lab, centre, exp_starts in [("GEFI256", GEFI_RUN[0], GEFI_WIN256_STARTS_EXPECT),
                                        ("SMEMID256", SMEMID_OFF, SMEMID_WIN256_STARTS_EXPECT)]:
            wlo, whi, wwr = win_runs(runs4, centre, 256)
            print(f"{lab}-WIN centre={centre} window=[{wlo},{whi}) runs_n={len(wwr)}")
            for s, e, t in wwr:
                print(f"{lab}-RUN {s} {e} {t!r}")
            ck([s for s, e, t in wwr] == exp_starts and len(wwr) == 19,
               f"{lab} +-256 runs verbatim n={len(wwr)} centre={centre}")
        print("SMEM-CTX-VERDICT: gEfiSMEMProtocolGuid x1 run @196999; SMEM_ID_VENDOR0 x1 single run @197069 "
              "(re-verified); both fail-get formats adjacent Dispaly_Get_Hw_Revsion @197046 in same cluster")
        ck(grun == GEFI_RUN and goffs == [GEFI_SUB_OFF] and srun == SMEMID_RUN and soffs_id == [SMEMID_OFF],
           "gEfi/SMEM_ID runs+single occurrences verbatim")
        # ---- task3: panel distinct census + Dixplay headline ----
        pt = panel_tokens(pe)
        print(f"PANEL-CENSUS distinct_n={len(pt)} total_token_occ={sum(v[0] for v in pt.values())} "
              f"bytes Panel={pe.count(b'Panel')} panel={pe.count(b'panel')} PANEL={pe.count(b'PANEL')}")
        for w in sorted(pt, key=lambda x: (x.lower(), x)):
            print(f"PANEL-TOK {w!r} count={pt[w][0]} first={pt[w][1]}")
        print(f"PANEL-CENSUS-NOTE distinct=68 >30 bound -> brief reports count only; full list in log (this section)")
        dix = find_all(pe, b"DixplayDxe"); tiny = find_all(pe, b"TinyDixplay"); tinyd = find_all(pe, b"TinyDisplay")
        for o in dix:
            print(f"DIXPLAYDxe-OFF {o} run={run_at(runs4, o)}")
        print(f"DIXPLAY-HEADLINE TinyDixplay_n={len(tiny)} DixplayDxe_n={len(dix)} TinyDisplay_n={len(tinyd)} (sic DixplayDxe cluster @215111-216161)")
        ck(pt == PANEL_TOKENS_EXPECT and len(pt) == 68 and sum(v[0] for v in pt.values()) == 128
           and pe.count(b"Panel") == 67 and pe.count(b"panel") == 55 and pe.count(b"PANEL") == 6,
           f"panel distinct census verbatim distinct=68 total=128 (full expectation in harness)")
        ck(tiny == [] and tinyd == [] and dix == DIX_OFFS_EXPECT and len(dix) == 13,
           f"TinyDixplay/DixplayDxe headline verbatim TinyDixplay x0, DixplayDxe x13 {dix}")
        # ---- task4: three-func gaps computed from measured offsets ----
        spt = sp_tokens(pe)
        off_reset = spt["samsung_panel_reset"][0]; off_power = spt["samsung_panel_power_up"][0]
        off_select = spt["samsung_panel_select_xml_data"][0]
        gaps = (off_power - off_reset, off_select - off_power, off_select - off_reset)
        print(f"FUNCGAPS order reset@{off_reset} -> power_up@{off_power} (gap {gaps[0]}) -> select_xml_data@{off_select} (gap {gaps[1]}); total reset->select gap {gaps[2]}")
        ck(spt == SP_TOKENS_EXPECT and gaps == GAPS_EXPECT and off_reset < off_power < off_select,
           f"three-func offset order+gaps computed verbatim {gaps} (expect (535,443,978))")
        # ---- task5: baseline + fuzz ----
        print(f"BASELINE sha={sha(pe)} bodies_n={len(bodies)} sp={spt} panel_distinct={len(pt)} dix_n={len(dix)}")
        ck(sha(pe) == DD_PE_SHA and bodies == BODIES_EXPECT and spt == SP_TOKENS_EXPECT
           and pt == PANEL_TOKENS_EXPECT and dix == DIX_OFFS_EXPECT,
           "unmutated baseline (scratch copy) reproduces PE sha+tokens verbatim")
        master = random.Random(0xD170)
        print(f"FUZZ-START Random(0xD170)=Random({0xD170}) cases=12 per-case-timeout=2s wall<=45s region=173700-250000 scratch={SCRATCH}")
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
                s1, s2 = sp_tokens(back), sp_tokens(back)
                a1 = aligned_pairs(back)
                nonov = all(r1[i][1] <= r1[i + 1][0] for i in range(len(r1) - 1))
                checks = {
                    "scratch_sha_stable": back == mut and sha(back) == sha(mut),
                    "rescan_stable": r1 == r2 and b1 == b2 and s1 == s2,
                    "runs_nonoverlap_sorted": nonov and all(r1[i][0] < r1[i + 1][0] for i in range(len(r1) - 1)),
                    "runs_within_len_ge2": all(0 <= s < e <= len(back) and e - s >= 2 for s, e, t in r1),
                    "bodies_within_len": all(0 <= b[1] < b[2] <= len(back) for b in b1),
                    "sp_tokens_bounded": all(0 <= o < len(back) for v in s1.values() for o in v),
                    "aligned_bounded": len(a1) <= max(1, len(back) // 8) and all(o % 4 == 0 and o + 8 <= len(back) for o, x, y in a1),
                }
                bad = [k for k, v in checks.items() if not v]
                if bad: violations.append(dict(case=idxc, kind=kind, seed=case_seed, offsets=offsets, trunc_to=trunc_to, error=f"invariant:{bad}"))
                else: ok_cases += 1
                print(f"FUZZ-CASE idx={idxc} kind={kind} seed={case_seed} offsets={offsets} trunc_to={trunc_to} mut_len={len(mut)} sha={sha(mut)} checks={checks} runs={len(r1)} bodies={len(b1)} sp_toks={len(s1)} aligned={len(a1)} status={'VIOLATION:' + str(bad) if bad else 'ok'}")
            except CaseTimeout:
                violations.append(dict(case=idxc, kind=kind, seed=case_seed, offsets=offsets, trunc_to=trunc_to, error="HANG>2s FINDING"))
                print(f"FUZZ-CASE idx={idxc} kind={kind} seed={case_seed} offsets={offsets} trunc_to={trunc_to} status=HANG-FINDING")
            except Exception as e:
                violations.append(dict(case=idxc, kind=kind, seed=case_seed, offsets=offsets, trunc_to=trunc_to, error=f"EXCEPTION {type(e).__name__}: {e}"))
                print(f"FUZZ-CASE idx={idxc} kind={kind} seed={case_seed} offsets={offsets} trunc_to={trunc_to} status=EXCEPTION-FINDING {type(e).__name__}: {e}")
            finally:
                signal.setitimer(signal.ITIMER_REAL, 0)
        elapsed = time.monotonic() - t0
        print(f"FUZZ-SUMMARY cases=12 ok={ok_cases} violations={len(violations)} records={violations} elapsed={elapsed:.3f}s budget<=45s master=Random(0xD170)")
        ck(elapsed <= 45.0, f"fuzz wall elapsed={elapsed:.3f}s <=45s")
        ck(violations == [], f"fuzz extractor invariants no-crash/no-hang/bounded violations={violations}")
        ck(ok_cases == 12, f"fuzz ok cases={ok_cases}/12")
        ck(sha(IMG.read_bytes()) == IMG_SHA, "production FD17 img untouched by fuzz")
        # ---- seed ----
        if args.seed:
            orig = bytes(pe[POWERUP_OFF:POWERUP_OFF + 1])
            seeded = bytearray(pe); seeded[POWERUP_OFF:POWERUP_OFF + 1] = b"x"
            sp = SCRATCH / "seed-DisplayDxePE.bin"; sp.write_bytes(bytes(seeded))
            scount = sp.read_bytes().count(b"samsung_panel_power_up")
            print(f"SEED expectation-flip patched 's' @{POWERUP_OFF} orig={orig!r}->b'x' in {sp}; seeded b'samsung_panel_power_up' count={scount} baseline=1")
            ck(orig == b"s" and scount == 1, "seeded samsung_panel_power_up count==baseline(1) expectation-flip (must FAIL; orig-anchor also asserted)")
            ck(sha(IMG.read_bytes()) == IMG_SHA, "production FD17 img untouched by seed")
        print(f"VERDICT={VERDICT}")
        print(f"IMG_SHA={IMG_SHA} DD_PE={DD_PE_SHA} DD_PE_LEN={len(pe)} BODIES_N={len(bodies)} PANEL_DISTINCT={len(pt)} FUZZMASTER=Random(0xD170)")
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
