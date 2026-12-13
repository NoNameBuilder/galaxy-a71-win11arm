#!/usr/bin/env python3
"""DISPLAYLANE169 harness (stdlib only, read-only, nice -n 10, fuzz <=45s).

samsung_panel_* census, Dispaly_Get_Hw_Revsion / QUEST HW_REV contexts,
samsung_panel_reset +-512B window, 6 XML bodies headline re-verify.
Parser reuse basis (quoted): sha/ck/a8/find_all/embedded/fv_start/walk/
inner_of/pe_of/a_runs/xml_runs_of/are2_runs/u32/aligned_pairs/bodies_of/
run_at/low_offs/win_runs verbatim-pattern from
scripts/test-displaylane168.py (gzip2048 kernel, BootShim 464B+FD, LZMA
FORMAT_ALONE FV_IMAGE 9E21FD93-... decompress, FFS walk base 8, UI name
0x15, PE32 section 0x10).
Task1 method: distinct tokens = maximal [A-Za-z0-9_]+ tokens inside ARE4
runs, containing 'samsung_panel' (case-insens). Per distinct token:
exact-token count in runs, whole-PE byte offsets (find_all), containing
run, +-160B window [off-160,off+160) overlapping ARE4 runs (logged).
Variant census: exact bytes SamsungPanel/sPanel/samsungpanel/
SAMSUNG_PANEL + token-start SamsungPanel/sPanel whole-PE.
Task2 method: Dispaly_Get_Hw_Revsion run @197046 (substring @197058),
window +-512 = [196534,197558); QUEST HW_REV format run @196934
(substring HW_REV @196943), window +-256 = [196678,197190). ALL
overlapping ARE4 runs logged. Linkage census on window-run texts:
runs containing return/ret/val/id (case-insens substrings), distinct
maximal tokens containing return|ret|val|id. Verdict NOT-EVIDENCED
return/select linkage if return/ret/val runs x0 in both windows and
id tokens are only generic SMEM_ID_VENDOR0/gEfiSMEMProtocolGuid
(+Panel ID format token in wider Dispaly window).
Task3 method: reset token @195554, window +-512 = [195042,196066),
ALL overlapping ARE4 runs logged. Keyword classes case-insens in
window-run texts + byte-slice occurrence counts: gpio/dsi/sleep/delay/
reset. Class position check: dsi runs all <195554, gpio runs all
>=195574 (preceding dump cluster vs following Reset_N GPIO cluster).
Task4 method: bodies_of (lane168 BODIES_EXPECT) headline names +
xml offsets + H/V re-verify unchanged vs lane165-168.
Task5 fuzz: Random(0xD169) master, 12 cases flip1/flipN/trunc on
mutated scratch copies, per-case signal.setitimer 2s, invariants on
are2 runs/bodies_of/sp_tokens/aligned pairs; unmutated scratch
baseline reproduces PE sha + tokens verbatim before fuzz.
--seed expectation-flip: patch scratch 's' @195554 -> 'x', assert
seeded b"samsung_panel_reset" count==1 (baseline) -> FAIL rc1 (0).
Scratch tmp/phase-displaylane169/ self-cleaned + verified absent.
"""
import argparse, hashlib, lzma, random, re, shutil, signal, struct, sys, time, uuid, zlib
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-displaylane169"
IMG = ROOT / "out/Mu-hakios-fd17.img"
EXT_EFI = Path("/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi")

IMG_SHA = "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56"
FD_SHA = "1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c"
INNER_SHA = "060d51b06c20b12bed205ba3976d169ab075401fdbfc6031da4d8016b21bcfbc"
DD_GUID, DD_TYPE, DD_FFS, DD_PE_LEN = "4138022F-06C7-4F79-9C94-7E33B511A4E7", 0x07, 323770, 323584
DD_PE_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
VERDICT = "DISPLAYLANE169-SP3TOKENS-DISPALY-LINK-NOTEV-RESET-GPIO9DSI3SLEEP0-XML6"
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
SP_NEIGH160_EXPECT = {195554: (11, [195373, 195421, 195451, 195498, 195527, 195536, 195554, 195574, 195597, 195639, 195686]),
    196089: (12, [195902, 195947, 195989, 196020, 196061, 196079, 196089, 196112, 196143, 196176, 196204, 196232]),
    196532: (14, [196361, 196393, 196414, 196445, 196491, 196517, 196525, 196532, 196562, 196593, 196606, 196628, 196672, 196685])}
DISPALY_RUN = (197046, 197068, "Dispaly_Get_Hw_Revsion")
DISPALY_SUB_OFF = 197058
QUEST_RUN = (196934, 196956, "%a QUEST HW_REV : 0x%x")
QUEST_SUB_OFF = 196943
DISPALY_WIN512_STARTS_EXPECT = [196532, 196562, 196593, 196606, 196628, 196672, 196685, 196695, 196708,
    196716, 196726, 196741, 196765, 196789, 196818, 196847, 196872, 196897, 196912, 196934, 196958,
    196984, 196999, 197046, 197069, 197112, 197159, 197193, 197220, 197248, 197273, 197314, 197334,
    197342, 197359, 197404, 197427, 197470, 197478, 197506, 197542]
QUEST_WIN256_STARTS_EXPECT = [196672, 196685, 196695, 196708, 196716, 196726, 196741, 196765, 196789,
    196818, 196847, 196872, 196897, 196912, 196934, 196958, 196984, 196999, 197046, 197069, 197112, 197159]
DISPALY_LINKTOK_EXPECT = {"ID": 1, "SMEM_ID_VENDOR0": 1, "gEfiSMEMProtocolGuid": 1}
QUEST_LINKTOK_EXPECT = {"SMEM_ID_VENDOR0": 1, "gEfiSMEMProtocolGuid": 1}
RESET_OFF = 195554
RESET_WIN512_STARTS_EXPECT = [195036, 195068, 195108, 195143, 195182, 195195, 195203, 195253, 195292,
    195332, 195373, 195421, 195451, 195498, 195527, 195536, 195554, 195574, 195597, 195639, 195686,
    195732, 195780, 195809, 195849, 195902, 195947, 195989, 196020, 196061]
RESET_KW_EXPECT = {"gpio": (9, 9), "dsi": (3, 3), "sleep": (0, 0), "delay": (0, 0), "reset": (10, 10)}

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
    """distinct samsung_panel* tokens (maximal word tokens in ARE4 runs) -> byte offsets."""
    runs = a_runs(blob); out = {}
    for s, e, t in runs:
        for mm in re.finditer(r"[A-Za-z0-9_]+", t):
            w = mm.group()
            if "samsung_panel" in w.lower():
                out.setdefault(w, []).append(s + mm.start())
    return {k: sorted(v) for k, v in sorted(out.items())}
def link_tokens(wruns):
    out = Counter()
    for s, e, t in wruns:
        for w in re.findall(r"[A-Za-z0-9_]+", t):
            if any(k in w.lower() for k in ("return", "ret", "val", "id")):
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
        # ---- task4 first (headline re-verify, cheap anchor) ----
        bodies = bodies_of(pe)
        for b in bodies:
            print(f"XMLHEAD name={b[0]} xml={b[1]} run_end={b[2]} H={b[3]} V={b[4]}")
        ck(bodies == BODIES_EXPECT, f"6 XML bodies headline unchanged n={len(bodies)} (names+offsets+H/V)")
        # ---- task1: samsung_panel_* census ----
        spt = sp_tokens(pe)
        print(f"SP-CENSUS distinct={len(spt)} tokens={spt}")
        for w, offs in sorted(spt.items()):
            for o in offs:
                rr = run_at(runs4, o)
                wlo, whi = o - 160, o + 160
                wr = [(s, e, t) for s, e, t in runs4 if e > wlo and s < whi]
                print(f"SP-TOK {w!r} off={o} count={len(offs)} run={rr} neigh160=[{wlo},{whi}) runs_n={len(wr)} starts={[s for s,e,t in wr]}")
                for s, e, t in wr:
                    print(f"SP-NEIGH160 tok={w!r} off={o} run={s} {e} {t!r}")
        variants = {tok.decode(): pe.count(tok) for tok in [b"samsung_panel", b"SamsungPanel", b"sPanel", b"samsungpanel", b"SAMSUNG_PANEL"]}
        var_tokstarts = Counter()
        for s, e, t in runs4:
            for mm in re.finditer(r"[A-Za-z0-9_]+", t):
                w = mm.group()
                if w.startswith("SamsungPanel") or w.startswith("sPanel") or "samsungpanel" in w.lower():
                    var_tokstarts[w] += 1
        print(f"SP-VARIANTS exact_bytes={variants} token_start_variants={dict(var_tokstarts)}")
        neigh_ok = all(
            (lambda wr: len(wr) == n and [s for s, e, t in wr] == starts)(
                win_runs(runs4, off, 160)[2])
            for tok, offs in spt.items() for off in offs
            for (n, starts) in [SP_NEIGH160_EXPECT[off]])
        ck(spt == SP_TOKENS_EXPECT and variants == {"samsung_panel": 3, "SamsungPanel": 0, "sPanel": 0,
           "samsungpanel": 0, "SAMSUNG_PANEL": 0} and dict(var_tokstarts) == {},
           f"samsung_panel_* distinct tokens verbatim {spt}; SamsungPanel/sPanel variants x0")
        ck(neigh_ok, "samsung_panel token +-160 neighbour run counts/starts verbatim (11/12/14)")
        # ---- task2: Dispaly + QUEST contexts, linkage verdict ----
        drun = run_at(runs4, DISPALY_SUB_OFF)
        qrun = run_at(runs4, QUEST_SUB_OFF)
        print(f"DISPALY-RUN run={drun} substring_off={DISPALY_SUB_OFF} exact_count={pe.count(b'Dispaly_Get_Hw_Revsion')}")
        print(f"QUEST-RUN run={qrun} substring_off={QUEST_SUB_OFF} exact_count={pe.count(b'QUEST HW_REV')}")
        ck(drun == DISPALY_RUN and qrun == QUEST_RUN and pe.count(b"Dispaly_Get_Hw_Revsion") == 1
           and pe.count(b"QUEST HW_REV") == 1,
           f"Dispaly/QUEST runs verbatim dispaly={drun} quest={qrun}")
        ctx = {}
        for label, centre, half, exp_starts, lab in [
                ("DISPALY", DISPALY_RUN[0], 512, DISPALY_WIN512_STARTS_EXPECT, "Dispaly512"),
                ("QUEST", QUEST_RUN[0], 256, QUEST_WIN256_STARTS_EXPECT, "Quest256")]:
            lo, hi, wr = win_runs(runs4, centre, half)
            lt = link_tokens(wr)
            kw_runs = {k: [(s, t) for s, e, t in wr if k in t.lower()] for k in ("return", "ret", "val", "id")}
            ctx[label] = (wr, lt, kw_runs)
            print(f"{lab}-WIN centre={centre} window=[{lo},{hi}) runs_n={len(wr)}")
            for s, e, t in wr:
                print(f"{lab}-RUN {s} {e} {t!r}")
            kwn = {k: len(v) for k, v in kw_runs.items()}
            print(f"{lab}-LINKTOK distinct={len(lt)} {dict(sorted(lt.items()))} kw_runs_n={kwn}")
            for k in ("return", "ret", "val", "id"):
                print(f"{lab}-KW {k} runs_n={len(kw_runs[k])} {kw_runs[k]}")
            print(f"{lab}-RETURNBYTES window_return_insens={pe[lo:hi].lower().count(b'return')}")
        d_lt, q_lt = ctx["DISPALY"][1], ctx["QUEST"][1]
        d_kw, q_kw = ctx["DISPALY"][2], ctx["QUEST"][2]
        print("LINKAGE-VERDICT NOT-EVIDENCED: return/ret/val runs x0 in BOTH windows; id-substring tokens only "
              "generic SMEM_ID_VENDOR0 + gEfiSMEMProtocolGuid (+ standalone 'ID' from pre-existing Panel ID format "
              "in wider Dispaly window); no return-value/select linkage token connects HW_REV read to panel select "
              "(read/value-print context itself evidenced lane168, linkage not)")
        ck([s for s, e, t in ctx["DISPALY"][0]] == DISPALY_WIN512_STARTS_EXPECT and len(ctx["DISPALY"][0]) == 41
           and [s for s, e, t in ctx["QUEST"][0]] == QUEST_WIN256_STARTS_EXPECT and len(ctx["QUEST"][0]) == 22,
           "Dispaly +-512 (41 runs) + QUEST +-256 (22 runs) verbatim starts")
        ck(dict(d_lt) == DISPALY_LINKTOK_EXPECT and dict(q_lt) == QUEST_LINKTOK_EXPECT
           and all(len(ctx[lab][2][k]) == 0 for lab in ("DISPALY", "QUEST") for k in ("return", "ret", "val")),
           "linkage census verbatim: return/ret/val x0 both windows; id tokens generic only (NOT-EVIDENCED basis)")
        # ---- task3: samsung_panel_reset +-512 ----
        lo, hi, wr = win_runs(runs4, RESET_OFF, 512)
        kw = {}
        for k in ("gpio", "dsi", "sleep", "delay", "reset"):
            kruns = [(s, t) for s, e, t in wr if k in t.lower()]
            kw[k] = (len(kruns), pe[lo:hi].lower().count(k.encode()), kruns)
            print(f"RESET512-KW {k} runs_n={len(kruns)} occ_slice={kw[k][1]} {kruns}")
        print(f"RESET512-WIN centre={RESET_OFF} window=[{lo},{hi}) runs_n={len(wr)}")
        for s, e, t in wr:
            print(f"RESET512-RUN {s} {e} {t!r}")
        dsi_starts = [s for s, t in kw["dsi"][2]]; gpio_starts = [s for s, t in kw["gpio"][2]]
        print("RESET512-VERDICT classes: GPIO-class x9 runs after reset token (Reset_N/TE + TLMM/PMIC_GPIO configure/state/low, contiguous @195574+); "
              "DSI-class x3 runs before reset token (DSI Reg DUMP banners + dump_dsi @195527); sleep/delay-class x0; reset-class x10 runs (token + Reset_N lines)")
        ck([s for s, e, t in wr] == RESET_WIN512_STARTS_EXPECT and len(wr) == 30,
           f"samsung_panel_reset +-512 runs verbatim n={len(wr)}")
        ck(all((kw[k][0], kw[k][1]) == RESET_KW_EXPECT[k] for k in RESET_KW_EXPECT)
           and dsi_starts == [195373, 195451, 195527] and all(s < RESET_OFF for s in dsi_starts)
           and gpio_starts == [195574, 195639, 195686, 195732, 195809, 195849, 195902, 195947, 196020]
           and all(s > RESET_OFF for s in gpio_starts),
           "reset keyword classes verbatim gpio9/dsi3/sleep0/delay0/reset10 + DSI-before/GPIO-after positions")
        # ---- task5: baseline + fuzz ----
        print(f"BASELINE sha={sha(pe)} bodies_n={len(bodies)} sp={spt} dispaly={drun} quest={qrun}")
        ck(sha(pe) == DD_PE_SHA and bodies == BODIES_EXPECT and spt == SP_TOKENS_EXPECT
           and drun == DISPALY_RUN and qrun == QUEST_RUN,
           "unmutated baseline (scratch copy) reproduces PE sha+tokens verbatim")
        master = random.Random(0xD169)
        print(f"FUZZ-START Random(0xD169)=Random({0xD169}) cases=12 per-case-timeout=2s wall<=45s region=173700-250000 scratch={SCRATCH}")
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
        print(f"FUZZ-SUMMARY cases=12 ok={ok_cases} violations={len(violations)} records={violations} elapsed={elapsed:.3f}s budget<=45s master=Random(0xD169)")
        ck(elapsed <= 45.0, f"fuzz wall elapsed={elapsed:.3f}s <=45s")
        ck(violations == [], f"fuzz extractor invariants no-crash/no-hang/bounded violations={violations}")
        ck(ok_cases == 12, f"fuzz ok cases={ok_cases}/12")
        ck(sha(IMG.read_bytes()) == IMG_SHA, "production FD17 img untouched by fuzz")
        # ---- seed ----
        if args.seed:
            orig = bytes(pe[RESET_OFF:RESET_OFF + 1])
            seeded = bytearray(pe); seeded[RESET_OFF:RESET_OFF + 1] = b"x"
            sp = SCRATCH / "seed-DisplayDxePE.bin"; sp.write_bytes(bytes(seeded))
            scount = sp.read_bytes().count(b"samsung_panel_reset")
            print(f"SEED expectation-flip patched 's' @{RESET_OFF} orig={orig!r}->b'x' in {sp}; seeded b'samsung_panel_reset' count={scount} baseline=1")
            ck(orig == b"s" and scount == 1, "seeded samsung_panel_reset count==baseline(1) expectation-flip (must FAIL; orig-anchor also asserted)")
            ck(sha(IMG.read_bytes()) == IMG_SHA, "production FD17 img untouched by seed")
        print(f"VERDICT={VERDICT}")
        print(f"IMG_SHA={IMG_SHA} DD_PE={DD_PE_SHA} DD_PE_LEN={len(pe)} BODIES_N={len(bodies)} FUZZMASTER=Random(0xD169)")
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
