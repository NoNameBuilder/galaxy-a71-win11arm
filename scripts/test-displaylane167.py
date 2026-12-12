#!/usr/bin/env python3
"""DISPLAYLANE167 harness (stdlib only, read-only, nice -n 10, fuzz <=45s).

Per-body XML fields, 'Panel ID : %d' +-512B context, gpio/hw_rev/board
token censuses, A71/qcom identifier census.
Parser reuse basis (quoted): sha/ck/a8/find_all/embedded/fv_start/walk/
inner_of/pe_of/a_runs/xml_runs_of/are2_runs/u32/aligned_pairs/bodies_of
verbatim-pattern from scripts/test-displaylane166.py:88-196 (gzip2048
kernel, BootShim 464B+FD, LZMA FORMAT_ALONE FV_IMAGE 9E21FD93-...
decompress, FFS walk base 8, UI name 0x15, PE32 section 0x10).
Task1 method (per body seg=[xml_start,close_end) decoded ascii):
value(tag)=first regex <tag[^>]*>([^<]*)</tag> else "ABSENT" for
Horizontal/VerticalActive+FrontPorch/BackPorch/SyncPulse, DSIRefreshRate,
DSIBitClockFrequency, DSITEvSyncStartPos/InitVal, DSILanes,
DSIChannelId, DSIVirtualId. Panel-ID field census: tag names lower==
'panelid' (x0 expected), Panel* tag-name set, tag names ENDING in 'Id'
(suffix method; substring-'id' would false-hit *Override), Group id=
attribute values. No PanelId field expected in any body.
Task2 method: run '%a: Selected - Panel ID : %d ' @196562 (substring
'Panel ID' @196577, exact b"Panel ID" x1 whole-PE lane166). Window
[196562-512,196562+512)=[196050,197074): ALL ARE4 (>=4 printable) runs
overlapping window, offsets+text. Numeric/switch census on those run
texts: switch|case|default (insens) runs, standalone \\b\\d+\\b tokens,
hex constants 0[xX][0-9a-fA-F]+. Verdict NOT-EVIDENCED if all three x0.
Task3 method: case-insensitive (lowercased bytes) substring offsets for
gpio/hw_rev/board (+ qcom variants). Containing run = ARE4 run with
s<=off<e. GPIO class by containing-run text, priority: '%'->format,
elif 'init' in lower->init-string, else code-adjacent/name.
hw_rev/board context: window [off-96,off+96) overlapping ARE4 runs + raw.
A71 census: exact bytes b"A71"/b"a71"/b"SM-A715"/lower sm-a715/qcom
effects (lower qcom, exact Qcom/QCOM/qcom) + runs containing them.
Task4 fuzz: Random(0xD167) master, 12 cases flip1/flipN/trunc on mutated
scratch copies, per-case signal.setitimer 2s, invariants on are2 runs/
bodies_of/fields_of/aligned pairs; unmutated scratch baseline reproduces
PE sha + 6 bodies + Panel ID run + gpio offsets verbatim before fuzz.
--seed expectation-flip: patch scratch 'P' @196577 -> 'x', assert seeded
b"Panel ID" count==1 (baseline) -> FAIL rc1 (actual 0).
Scratch tmp/phase-displaylane167/ self-cleaned + verified absent every run.
"""
import argparse, hashlib, lzma, random, re, shutil, signal, struct, sys, time, uuid, zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-displaylane167"
IMG = ROOT / "out/Mu-hakios-fd17.img"
EXT_EFI = Path("/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi")

IMG_SHA = "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56"
FD_SHA = "1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c"
INNER_SHA = "060d51b06c20b12bed205ba3976d169ab075401fdbfc6031da4d8016b21bcfbc"
DD_GUID, DD_TYPE, DD_FFS, DD_PE_LEN = "4138022F-06C7-4F79-9C94-7E33B511A4E7", 0x07, 323770, 323584
DD_PE_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
VERDICT = "DISPLAYLANE167-XML6-NOPANELIDFLD-PANELIDCTX-NOTEV-GPIO40OCC37RUN-A71X0"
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
# (name,H,V,HFP,HBP,HSP,VFP,VBP,VSP,Refresh,BitClock,TevStart,TevInit,Lanes,ChannelId,VirtualId)
FIELDS_EXPECT = [
    ("VirtioDSI", "640", "480", "13", "14", "15", "11", "12", "13", "0x3c0000", "ABSENT", "ABSENT", "ABSENT", "3", "1", "0"),
    ("AMS622MR01", "1080", "1920", "92", "36", "12", "7", "7", "2", "0x3C0000", "ABSENT", "1920", "ABSENT", "4", "2", "0"),
    ("AMB667UM06", "1080", "2400", "120", "122", "121", "248", "16", "2", "0x3C0000", "1176500000", "2400", "2400", "4", "2", "0"),
    ("AMS667UK01", "1080", "2400", "120", "122", "121", "248", "16", "2", "0x3C0000", "1200000000", "2400", "2400", "4", "2", "0"),
    ("AMS646UJ01", "1080", "2400", "120", "122", "121", "248", "16", "2", "0x3C0000", "1200000000", "2400", "2400", "4", "2", "0"),
    ("AMS670TA01", "1080", "2400", "120", "122", "121", "16", "2", "2", "0x3C0000", "1200000000", "2400", "2400", "4", "2", "0"),
]
GROUP_ID_EXPECT = ["Active Timing", "Display Interface", "DSI Interface"]
PANELID_RUN = (196562, 196591, "%a: Selected - Panel ID : %d ")
PANELID_SUB = 196577
WIN512_RUNS_EXPECT = [
    (196020, 196059), (196061, 196077), (196079, 196087), (196089, 196111), (196112, 196141),
    (196143, 196174), (196176, 196202), (196204, 196231), (196232, 196261), (196263, 196300),
    (196302, 196314), (196316, 196359), (196361, 196391), (196393, 196412), (196414, 196443),
    (196445, 196489), (196491, 196515), (196517, 196523), (196525, 196530), (196532, 196561),
    (196562, 196591), (196593, 196598), (196606, 196627), (196628, 196671), (196672, 196684),
    (196685, 196694), (196695, 196707), (196708, 196713), (196716, 196725), (196726, 196739),
    (196741, 196763), (196765, 196787), (196789, 196816), (196818, 196845), (196847, 196870),
    (196872, 196895), (196897, 196910), (196912, 196933), (196934, 196956), (196958, 196982),
    (196984, 196997), (196999, 197044), (197046, 197068), (197069, 197110)]
GPIO_OFFS_EXPECT = [181391, 182756, 182814, 195589, 195663, 195711, 195746, 195834, 195868, 195932,
                    195961, 196030, 204653, 204716, 205145, 205177, 214017, 214044, 214081, 214108,
                    214673, 214722, 214769, 214822, 228807, 228848, 229359, 229394, 229429, 229467,
                    229543, 229579, 229615, 229654, 234945, 257042, 260576, 260622, 260668, 260714]
GPIO_CLASS_EXPECT = ["code-adjacent/name", "format", "format", "format", "code-adjacent/name",
    "format", "format", "format", "format", "format", "format", "format", "format", "format",
    "format", "code-adjacent/name", "format", "format", "format", "format",
    "code-adjacent/name", "code-adjacent/name", "code-adjacent/name", "code-adjacent/name",
    "init-string", "init-string", "format", "format", "format", "format",
    "format", "format", "format", "format", "format", "code-adjacent/name",
    "code-adjacent/name", "code-adjacent/name", "code-adjacent/name", "code-adjacent/name"]
HWREV_OFFS_EXPECT = [196943, 196961, 197058, 229235]
BOARD_OFFS_EXPECT = [201221]
QCOM_RUNS_EXPECT = [(201366, "QcomLib.c"),
    (249605, "DisplayDxe: I2CDriver_Init() failed to locate gQcomI2CProtocolGuid"),
    (316484, None)]  # last text checked by prefix/len in-line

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
def val_of(seg, tag):
    mm = re.search(rf"<{tag}[^>]*>([^<]*)</{tag}>", seg)
    return mm.group(1) if mm else "ABSENT"
def fields_of(blob):
    out = []
    for name, s, e, _H, _V, _d, _op, ce in bodies_of(blob):
        seg = blob[s:ce].decode("ascii", "replace") if ce else ""
        out.append((name,
            val_of(seg, "HorizontalActive"), val_of(seg, "VerticalActive"),
            val_of(seg, "HorizontalFrontPorch"), val_of(seg, "HorizontalBackPorch"), val_of(seg, "HorizontalSyncPulse"),
            val_of(seg, "VerticalFrontPorch"), val_of(seg, "VerticalBackPorch"), val_of(seg, "VerticalSyncPulse"),
            val_of(seg, "DSIRefreshRate"), val_of(seg, "DSIBitClockFrequency"),
            val_of(seg, "DSITEvSyncStartPos"), val_of(seg, "DSITEvSyncInitVal"),
            val_of(seg, "DSILanes"), val_of(seg, "DSIChannelId"), val_of(seg, "DSIVirtualId")))
    return out
def run_at(runs, o):
    for s, e, t in runs:
        if s <= o < e: return (s, e, t)
    return None
def low_offs(blob, tok_lower):
    low = blob.lower()
    return [mm.start() for mm in re.finditer(re.escape(tok_lower), low)]
def gpio_class(run_text):
    if "%" in run_text: return "format"
    if "init" in run_text.lower(): return "init-string"
    return "code-adjacent/name"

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
        # ---- task1: per-body fields ----
        bodies = bodies_of(pe)
        ck(bodies == BODIES_EXPECT, f"6 bodies re-verified n={len(bodies)}")
        fields = fields_of(pe)
        print("FIELDS header: name H V HFP HBP HSP VFP VBP VSP Refresh BitClock TevStart TevInit Lanes ChannelId VirtualId")
        for f in fields:
            print(f"FIELD {f}")
        ck(fields == FIELDS_EXPECT, f"per-body H/V/timings/clock/lanes verbatim {fields}")
        id_ok = True
        for (name, s, e, _H, _V, _d, _op, ce) in bodies:
            seg = pe[s:ce].decode("ascii", "replace")
            panel_tags = sorted(set(re.findall(r"<(Panel[A-Za-z]+)", seg)))
            suffix_ids = re.findall(r"<([A-Za-z]+Id)(?:\s[^>]*)?>([^<]*)</", seg)
            group_ids = re.findall(r'<Group[^>]*\bid="([^"]*)"', seg)
            panelid_like = [tg for tg in re.findall(r"<([A-Za-z]+)[\s>]", seg) if tg.lower() == "panelid"]
            print(f"BODYID {name} PanelTags={panel_tags} IdSuffixTags={suffix_ids} GroupIdAttrs={group_ids} PanelIdTagCount={len(panelid_like)} litPanelIdCount={seg.count('PanelId')}")
            id_ok = id_ok and panel_tags == ["PanelDescription", "PanelName"] \
                and suffix_ids == [("DSIChannelId", "1" if name == "VirtioDSI" else "2"), ("DSIVirtualId", "0")] \
                and group_ids == GROUP_ID_EXPECT and len(panelid_like) == 0 and seg.count("PanelId") == 0
        ck(id_ok, "per-body ID fields: NO PanelId/PanelID field any body; only DSIChannelId/DSIVirtualId values + 3 Group id= labels (same all bodies)")
        # ---- task2: Panel ID run +-512 ----
        sub = find_all(pe, b"Panel ID")
        run_pid = run_at(runs4, PANELID_SUB)
        print(f"PANELID-RUN substring_offs={sub} exact_count={pe.count(b'Panel ID')} run={run_pid}")
        ck(sub == [PANELID_SUB] and run_pid == PANELID_RUN, f"'Panel ID : %d' run verbatim {run_pid} substring@{PANELID_SUB}")
        lo, hi = PANELID_RUN[0] - 512, PANELID_RUN[0] + 512
        wruns = [(s, e, t) for s, e, t in runs4 if e > lo and s < hi]
        print(f"PANELID-WIN512 [{lo},{hi}) overlapping_ARE4_runs={len(wruns)}")
        for s, e, t in wruns:
            print(f"WIN512-RUN {s} {e} {t!r}")
        sw = [(s, t) for s, e, t in wruns if any(k in t.lower() for k in ("switch", "case", "default"))]
        standalone = [(s, re.findall(r"\b\d+\b", t)) for s, e, t in wruns if re.search(r"\b\d+\b", t)]
        hexconst = [(s, re.findall(r"0[xX][0-9a-fA-F]+", t)) for s, e, t in wruns if re.search(r"0[xX][0-9a-fA-F]+", t)]
        digittok = sorted({tok for s, e, t in wruns for tok in re.findall(r"[A-Za-z0-9_]*\d[A-Za-z0-9_]*", t)})
        print(f"PANELID-NUMERIC switch/case/default_runs={sw} standalone_digit_tokens={standalone} hex_constants={hexconst}")
        print(f"PANELID-DIGITISH tokens_in_window_runs={digittok}")
        print("PANELID-VERDICT NOT-EVIDENCED: nearby digit-ish tokens are printf formats (%d/%06x/%02x), register names 0A/E3, SMEM_ID_VENDOR0; "
              "switch/case/default x0, standalone numeric constants x0, hex constants x0 in +-512 runs; no numeric ID->panel map evidenced")
        ck([(s, e) for s, e, t in wruns] == WIN512_RUNS_EXPECT and len(wruns) == 44,
           f"PanelID +-512 all-ARE4-runs verbatim n={len(wruns)}")
        ck(sw == [] and standalone == [] and hexconst == [],
           "PanelID numeric/switch census x0/x0/x0 (NOT-EVIDENCED basis)")
        # ---- task3: gpio / hw_rev / board / A71-qcom ----
        goffs = low_offs(pe, b"gpio")
        ginfo = []
        for o in goffs:
            rr = run_at(runs4, o)
            cls = gpio_class(rr[2]) if rr else "NO-RUN"
            ginfo.append((o, cls, rr))
            print(f"GPIO-OCC off={o} class={cls} run={rr}")
        from collections import Counter
        gcounts = Counter(c for _, c, _ in ginfo)
        gruns = sorted({rr[0] for _, _, rr in ginfo if rr})
        print(f"GPIO-SUMMARY occ_n={len(goffs)} distinct_runs={len(gruns)} run_starts={gruns} class_counts={dict(gcounts)}")
        ck(goffs == GPIO_OFFS_EXPECT and [c for _, c, _ in ginfo] == GPIO_CLASS_EXPECT
           and len(gruns) == 37 and dict(gcounts) == {"format": 26, "init-string": 2, "code-adjacent/name": 12},
           f"gpio 40 occurrences / 37 runs verbatim classes={dict(gcounts)} (init-string x2 = TLMMGPIO in DSIInitSequence XML run @228784)")
        for label, tok, offs_exp in [("hw_rev", b"hw_rev", HWREV_OFFS_EXPECT), ("board", b"board", BOARD_OFFS_EXPECT)]:
            offs = low_offs(pe, tok)
            print(f"{label.upper()}-OFFS {offs}")
            ck(offs == offs_exp, f"{label} offsets verbatim {offs}")
            for o in offs:
                wlo, whi = o - 96, o + 96
                wr = [(s, e, t) for s, e, t in runs4 if e > wlo and s < whi]
                print(f"{label.upper()}-CTX @{o} window=[{wlo},{whi}) containing_run={run_at(runs4, o)} overlapping_runs={len(wr)} raw={pe[wlo:whi]!r}")
                for s, e, t in wr:
                    print(f"{label.upper()}-CTX-RUN {s} {e} {t!r}")
        a71 = {"A71": find_all(pe, b"A71"), "a71": find_all(pe, b"a71"),
               "SM-A715": find_all(pe, b"SM-A715"), "sm-a715(lowered)": low_offs(pe, b"sm-a715"),
               "qcom(lowered)": low_offs(pe, b"qcom"), "Qcom(exact)": find_all(pe, b"Qcom"),
               "QCOM(exact)": find_all(pe, b"QCOM"), "qcom(exact)": find_all(pe, b"qcom"),
               "Qualcomm(exact)": find_all(pe, b"Qualcomm")}
        print(f"A71-QCOM-CENSUS {a71}")
        qruns = [(s, t) for s, e, t in runs4 if ("a71" in t.lower() or "sm-a715" in t.lower() or "qcom" in t.lower())]
        for s, t in qruns:
            print(f"A71-QCOM-RUN {s} len={len(t)} text={t[:120]!r}")
        print("A71-VERDICT: A71/a71/SM-A715 x0 whole-PE; qcom(lowered) x3 only as QcomLib.c/gQcomI2CProtocolGuid/QcomPkg build path (no panel identifier); Qualcomm x2 Snapdragon strings")
        ck(a71["A71"] == [] and a71["a71"] == [] and a71["SM-A715"] == [] and a71["sm-a715(lowered)"] == []
           and a71["qcom(lowered)"] == [201366, 249652, 316589] and a71["Qcom(exact)"] == [201366, 249652, 316589]
           and a71["QCOM(exact)"] == [] and a71["Qualcomm(exact)"] == [201426, 201447]
           and [s for s, t in qruns] == [201366, 249605, 316484],
           "A71-token census verbatim (no A71/SM-A715 panel identifier in PE)")
        # ---- task4: baseline + fuzz ----
        print(f"BASELINE sha={sha(pe)} bodies_n={len(bodies)} fields_n={len(fields)} panelid_run={run_pid} gpio_n={len(goffs)}")
        ck(sha(pe) == DD_PE_SHA and bodies == BODIES_EXPECT and fields == FIELDS_EXPECT and run_pid == PANELID_RUN and goffs == GPIO_OFFS_EXPECT,
           "unmutated baseline (scratch copy) reproduces PE sha+6-body tokens verbatim")
        master = random.Random(0xD167)
        print(f"FUZZ-START Random(0xD167)=Random({0xD167}) cases=12 per-case-timeout=2s wall<=45s region=173700-250000 scratch={SCRATCH}")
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
                f1, f2 = fields_of(back), fields_of(back)
                a1 = aligned_pairs(back)
                nonov = all(r1[i][1] <= r1[i + 1][0] for i in range(len(r1) - 1))
                checks = {
                    "scratch_sha_stable": back == mut and sha(back) == sha(mut),
                    "rescan_stable": r1 == r2 and b1 == b2 and f1 == f2,
                    "runs_nonoverlap_sorted": nonov and all(r1[i][0] < r1[i + 1][0] for i in range(len(r1) - 1)),
                    "runs_within_len_ge2": all(0 <= s < e <= len(back) and e - s >= 2 for s, e, t in r1),
                    "bodies_within_len": all(0 <= b[1] < b[2] <= len(back) for b in b1),
                    "aligned_bounded": len(a1) <= max(1, len(back) // 8) and all(o % 4 == 0 and o + 8 <= len(back) for o, x, y in a1),
                }
                bad = [k for k, v in checks.items() if not v]
                if bad: violations.append(dict(case=idxc, kind=kind, seed=case_seed, offsets=offsets, trunc_to=trunc_to, error=f"invariant:{bad}"))
                else: ok_cases += 1
                print(f"FUZZ-CASE idx={idxc} kind={kind} seed={case_seed} offsets={offsets} trunc_to={trunc_to} mut_len={len(mut)} sha={sha(mut)} checks={checks} runs={len(r1)} bodies={len(b1)} aligned={len(a1)} status={'VIOLATION:' + str(bad) if bad else 'ok'}")
            except CaseTimeout:
                violations.append(dict(case=idxc, kind=kind, seed=case_seed, offsets=offsets, trunc_to=trunc_to, error="HANG>2s FINDING"))
                print(f"FUZZ-CASE idx={idxc} kind={kind} seed={case_seed} offsets={offsets} trunc_to={trunc_to} status=HANG-FINDING")
            except Exception as e:
                violations.append(dict(case=idxc, kind=kind, seed=case_seed, offsets=offsets, trunc_to=trunc_to, error=f"EXCEPTION {type(e).__name__}: {e}"))
                print(f"FUZZ-CASE idx={idxc} kind={kind} seed={case_seed} offsets={offsets} trunc_to={trunc_to} status=EXCEPTION-FINDING {type(e).__name__}: {e}")
            finally:
                signal.setitimer(signal.ITIMER_REAL, 0)
        elapsed = time.monotonic() - t0
        print(f"FUZZ-SUMMARY cases=12 ok={ok_cases} violations={len(violations)} records={violations} elapsed={elapsed:.3f}s budget<=45s master=Random(0xD167)")
        ck(elapsed <= 45.0, f"fuzz wall elapsed={elapsed:.3f}s <=45s")
        ck(violations == [], f"fuzz extractor invariants no-crash/no-hang/bounded violations={violations}")
        ck(ok_cases == 12, f"fuzz ok cases={ok_cases}/12")
        ck(sha(IMG.read_bytes()) == IMG_SHA, "production FD17 img untouched by fuzz")
        # ---- seed ----
        if args.seed:
            orig = bytes(pe[PANELID_SUB:PANELID_SUB + 1])
            seeded = bytearray(pe); seeded[PANELID_SUB:PANELID_SUB + 1] = b"x"
            sp = SCRATCH / "seed-DisplayDxePE.bin"; sp.write_bytes(bytes(seeded))
            scount = sp.read_bytes().count(b"Panel ID")
            print(f"SEED expectation-flip patched 'P' @{PANELID_SUB} orig={orig!r}->b'x' in {sp}; seeded b'Panel ID' count={scount} baseline=1")
            ck(orig == b"P" and scount == 1, "seeded Panel ID count==baseline(1) expectation-flip (must FAIL; orig-anchor also asserted)")
            ck(sha(IMG.read_bytes()) == IMG_SHA, "production FD17 img untouched by seed")
        print(f"VERDICT={VERDICT}")
        print(f"IMG_SHA={IMG_SHA} DD_PE={DD_PE_SHA} DD_PE_LEN={len(pe)} BODIES_N={len(bodies)} FUZZMASTER=Random(0xD167)")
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
