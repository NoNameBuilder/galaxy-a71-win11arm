#!/usr/bin/env python3
"""DISPLAYLANE165 harness (stdlib only, read-only, nice -n 10, fuzz <=45s).

Continues tail>=2 walk from @223352 (next >=5 pivots), GOP dword-pair census
for 1080x2400, AMB panel XML binding, FD17 PE re-verify from scratch copy.
Parser reuse basis (quoted): sha/ck/a8/find_all/embedded/fv_start/walk/
inner_of/pe_of/a_runs/xml_runs_of verbatim-pattern from
scripts/test-displaylane164.py:145-215 (embedded gzip2048 kernel, BootShim
464B+FD, LZMA FORMAT_ALONE FV_IMAGE 9E21FD93-... decompress, FFS walk base 8,
UI name section 0x15, PE32 section 0x10).
Task1 method: whole-PE maximal ASCII runs >=2 (regex [\\x20-\\x7e]{2,});
smallest-offset walk = immediate successor in that sorted list; gap =
next_start-(prev_start+prev_len). Gap0 slice basis lane164: gap0 =
[xmlrun0_end=213851, xmlrun1_start=224460). Starting pivot re-verified:
@223352 len2 ',A', prev @221616 len2 'x"', gap 1734.
Task2 method: (a) GOP-shape table @0x2a6c0=173760, 6 aligned dword pairs;
(b) wide struct @0x36c20=224288, 21 aligned pairs + leftover;
(c) file-wide any-offset exact pack("<II",1080,2400)/(2400,1080)/(4096,1080)
byte-pattern counts + single-dword counts for 1080/2400;
(d) supplementary 4-aligned scan, both dwords in [240,8192] (plausible dims).
Text "1080x2400" in XML descriptions is counted separately (not a dword pair).
Panel method: xml_runs_of (ARE4 runs >=500 containing <?xml, <PanelName>);
HorizontalActive/VerticalActive regex <Tag[^>]*>([^<]*) in each run text;
PE string tokens AMB667UM06/samsung_panel_select_xml_data/
SendPanelXMLSequence/check_support_panel_S6E3FA9_AMB667UM06 (find_all/runs).
External XML read-only spot-check (no edit): RawFiles/Panel_ss_a71_*.xml
desc/H/V lines + Include/RAW.inc Panel count.
Task3 method: PE extracted in-memory from FD17 img, written to scratch copy
tmp/phase-displaylane165/DisplayDxePE-baseline.bin, re-read + sha verified
(+ byte-compare vs tree DisplayDxe.efi read-only if present).
Task4 fuzz: Random(0xD165) (master), 12 cases flip1/flipN/trunc over mutated
scratch copies, per-case signal.setitimer 2s bound, invariants on are2 runs/
xml runs/aligned pairs; unmutated baseline (scratch copy) must reproduce
PE sha + pivot/next5/GOP/panel tokens verbatim before fuzz.
--seed expectation-flip: patch scratch ',' @223352 -> 'x', assert seeded
run@223352 == ',A' (baseline) -> FAIL rc1 (actual 'xA').
Scratch tmp/phase-displaylane165/ self-cleaned + verified absent every run.
"""
import argparse, hashlib, lzma, random, re, shutil, signal, struct, sys, time, uuid, zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-displaylane165"
IMG = ROOT / "out/Mu-hakios-fd17.img"
EXT_EFI = Path("/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi")
EXT_XML = Path("/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/RawFiles/Panel_ss_a71_S6E3FA9_fhd_cmd.xml")
EXT_RAWINC = Path("/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/Include/RAW.inc")

IMG_SHA = "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56"
FD_SHA = "1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c"
INNER_SHA = "060d51b06c20b12bed205ba3976d169ab075401fdbfc6031da4d8016b21bcfbc"
DD_GUID, DD_TYPE, DD_FFS, DD_PE_LEN = "4138022F-06C7-4F79-9C94-7E33B511A4E7", 0x07, 323770, 323584
DD_PE_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
VERDICT = "DISPLAYLANE165-DD323584B-D4C6D9B0-TAIL223352-NEXT5-GOPNO1080X2400-PANELAMB667UM06BODY3"
FV_GUID = uuid.UUID("9E21FD93-9C72-4C15-8C4B-E77F1DB2D792")
fails = []

ARE4 = re.compile(rb"[\x20-\x7e]{4,}")
ARE2 = re.compile(rb"[\x20-\x7e]{2,}")
PANELRE = re.compile(r"<PanelName>([^<]*)</PanelName>")
XML_RUNS_EXPECT = [(211892, 213851, "VirtioDSI"), (224460, 226558, "AMS622MR01"),
    (230033, 232374, "AMB667UM06"), (235034, 237375, "AMS667UK01"),
    (239958, 242299, "AMS646UJ01"), (244854, 247193, "AMS670TA01")]
PIVOT, PIVOT_LEN, PIVOT_TEXT, PREV_OFF, PREV_LEN, PREV_TEXT = 223352, 2, ",A", 221616, 2, 'x"'
NEXT5_EXPECT = [(223376, 2, "$A", 22), (223384, 2, "4A", 6), (223392, 2, "<A", 6),
                (223608, 2, "TX", 214), (223616, 2, "`X", 6)]
GAP0_REST_EXPECT = [(223376, 2, "$A", 22), (223384, 2, "4A", 6), (223392, 2, "<A", 6),
                    (223608, 2, "TX", 214), (223616, 2, "`X", 6), (223624, 2, "lX", 6),
                    (223632, 2, "4Z", 6), (223640, 2, "HZ", 6), (223648, 2, "`Z", 6)]
GOP_OFF, GOP6_EXPECT = 173760, [(4096, 2160), (3840, 2160), (2560, 1440), (1920, 1280), (1920, 1080), (1280, 720)]
STRUCT_OFF = 224288
STRUCT21_EXPECT = [(800, 6), (896, 6), (1280, 6), (1376, 12), (288, 3), (992, 3), (1040, 3),
                   (1472, 3), (1520, 12), (480, 3), (1088, 3), (1136, 3), (1568, 3), (1616, 8),
                   (672, 3), (1184, 3), (1232, 3), (1664, 3), (1712, 1), (10, 0), (10, 1)]
LAST_RUN_EXPECT = (316484, 316647,
    "/home/dpi/qb5_8814/workspace/P4_1716/nhlos/boot_images/Build/SDM7150LA_Core/"
    "RELEASE_CLANG40LINUX/AARCH64/QcomPkg/Drivers/DisplayDxe/DisplayDxe/DEBUG/DisplayDxe.dll")
BODYHV_EXPECT = [("VirtioDSI", "640", "480"), ("AMS622MR01", "1080", "1920"),
                 ("AMB667UM06", "1080", "2400"), ("AMS667UK01", "1080", "2400"),
                 ("AMS646UJ01", "1080", "2400"), ("AMS670TA01", "1080", "2400")]
AMB_OFFS_EXPECT = [210344, 210425, 229256, 229334, 229518, 229707, 230082]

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

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true"); args = ap.parse_args()
    try:
        ck(IMG.exists(), f"exists {IMG}")
        if fails: raise SystemExit(2)
        signal.signal(signal.SIGALRM, _alarm)
        # ---- task3: img + PE extract to scratch copy ----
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
        print(f"PE-EXTRACT DisplayDxe guid={r['guid']} type={hex(r['type'])} FFS={r['size']} row_inner_off={r['off']} PElen={len(pe)} PEsha={sha(pe)} PEinneroff={pe_off} scratch={base_path} scratch_reread_eq={pe==pe0} MATCH={match}")
        ck(match, f"DisplayDxe PE(from scratch copy) len=323584 sha={DD_PE_SHA} MATCH={match}")
        if EXT_EFI.exists():
            efi = EXT_EFI.read_bytes()
            print(f"PE-TREE-EFI len={len(efi)} sha={sha(efi)} eq_FD17PE={efi==pe}")
            ck(efi == pe, "tree DisplayDxe.efi byte-identical to FD17 PE")
        else:
            print(f"PE-TREE-EFI absent {EXT_EFI} (FD17 scratch-copy check stands alone)")
        xr = xml_runs_of(pe)
        ck(xr == XML_RUNS_EXPECT, f"xmlruns={xr}")
        # ---- task1: tail>=2 walk from @223352 (whole-PE + gap0 slice) ----
        runs = are2_runs(pe)
        starts = [s for s, e, t in runs]
        by_start = {s: (e, t) for s, e, t in runs}
        idx = starts.index(PIVOT) if PIVOT in starts else None
        e_piv, t_piv = by_start.get(PIVOT, (None, None))
        prev = runs[idx - 1] if idx else None
        gap_piv = PIVOT - (prev[0] + (prev[1] - prev[0])) if prev else None
        print(f"PIVOT-REVERIFY idx={idx} total_are2_runs={len(runs)} off={PIVOT} len={e_piv-PIVOT if e_piv else None} text={t_piv!r} prev={prev} gap={gap_piv}")
        ck(idx == 9529 and e_piv - PIVOT == PIVOT_LEN and t_piv == PIVOT_TEXT
           and prev == (PREV_OFF, PREV_OFF + PREV_LEN, PREV_TEXT) and gap_piv == 1734,
           f"starting pivot re-verify off={PIVOT} len={PIVOT_LEN} text={PIVOT_TEXT!r} prev={PREV_OFF}{PREV_TEXT!r} gap={gap_piv}")
        def step(k):
            s, e, t = runs[k]
            ps, pe_, pt = runs[k - 1]
            return (s, e - s, t, s - pe_)
        next5 = [step(idx + i) for i in range(1, 6)]
        for s, ln, t, g in next5:
            print(f"WALK-NEXT off={s} len={ln} gap={g} text={t!r}")
        ck(next5 == NEXT5_EXPECT, f"next5 pivots verbatim {next5}")
        g0a, g0b = xr[0][1], xr[1][0]
        gap0_rest = [step(starts.index(s)) for s, e, t in runs if g0a <= s < g0b and s > PIVOT]
        print(f"WALK-GAP0 slice=[{g0a},{g0b}) remaining_after_pivot={len(gap0_rest)} list={gap0_rest}")
        ck(gap0_rest == GAP0_REST_EXPECT and g0a == 213851 and g0b == 224460,
           f"gap0 tail rest verbatim n={len(gap0_rest)} last={gap0_rest[-1] if gap0_rest else None}")
        last_g0 = gap0_rest[-1]; after_g0 = runs[starts.index(last_g0[0]) + 1]
        print(f"WALK-AFTER-GAP0 last_gap0={last_g0} gap0_end={g0b} dist_to_gap0_end={g0b-(last_g0[0]+last_g0[1])} wholePE_next={after_g0[0]} len={after_g0[1]-after_g0[0]} text_prefix={after_g0[2][:40]!r}")
        ck(after_g0[0] == 224460 and after_g0[1] - after_g0[0] == 2098 and after_g0[1] == xr[1][1],
           f"wholePE next after gap0 tail = body2 XML run @224460 len2098 (not NONE)")
        last = runs[-1]
        print(f"WALK-END total={len(runs)} pivot_idx={idx} incl_pivot_remaining={len(runs)-idx} last_off={last[0]} last_end={last[1]} last_len={last[1]-last[0]} bytes_last_end_to_323584={len(pe)-last[1]} text_prefix={last[2][:60]!r}")
        ck(last == LAST_RUN_EXPECT and len(pe) - last[1] == 6937 and len(runs) - idx == 1759,
           f"walk-to-end last={last[0]}..{last[1]} len163 NONE-after-last (6937B to 323584, no are2 run)")
        # ---- task2: GOP dword-pair census ----
        gop6 = [(u32(pe, GOP_OFF + 8 * i), u32(pe, GOP_OFF + 8 * i + 4)) for i in range(6)]
        struct21 = [(u32(pe, STRUCT_OFF + 8 * i), u32(pe, STRUCT_OFF + 8 * i + 4)) for i in range(21)]
        leftover = (STRUCT_OFF + 168, u32(pe, STRUCT_OFF + 168))
        print(f"GOP-TABLE @{GOP_OFF}(0x{GOP_OFF:x}) pairs={gop6}")
        print(f"STRUCT-TABLE @{STRUCT_OFF}(0x{STRUCT_OFF:x}) pairs={struct21} leftover={leftover}")
        ck(gop6 == GOP6_EXPECT and struct21 == STRUCT21_EXPECT and leftover == (224456, 10),
           f"GOP6+STRUCT21 tables verbatim gop={gop6}")
        c1080 = find_all(pe, struct.pack("<I", 1080)); c2400 = find_all(pe, struct.pack("<I", 2400))
        p_pair = find_all(pe, struct.pack("<II", 1080, 2400)); p_rev = find_all(pe, struct.pack("<II", 2400, 1080))
        p_4096 = find_all(pe, struct.pack("<II", 4096, 1080))
        print(f"GOP-SEARCH any-offset dword1080={c1080} dword2400={c2400} pair1080x2400={p_pair} pair2400x1080={p_rev} pair4096x1080={p_4096} text1080x2400_count={pe.count(b'1080x2400')}")
        ck(c1080 == [173796] and c2400 == [] and p_pair == [] and p_rev == [] and p_4096 == [],
           "1080x2400 dword-pair ABSENT any-offset (dword2400 x0 file-wide; sole dword1080 @173796 = V of 1920x1080)")
        apairs = aligned_pairs(pe)
        avals = [(a, b) for _, a, b in apairs]
        print(f"GOP-ALIGNED-SCAN method=4-aligned offsets both dwords in[240,8192] count={len(apairs)} has_1080x2400={(1080,2400) in avals} pairs={apairs}")
        ck(len(apairs) == 96 and (1080, 2400) not in avals and (4096, 2160) in avals and (1920, 1080) in avals,
           f"aligned plausible-pair census n={len(apairs)} 1080x2400 absent")
        # ---- task2: panel XML binding ----
        hv = []
        for s, e, name in xr:
            txt = pe[s:e].decode("ascii", "replace")
            hm = re.search(r"<HorizontalActive[^>]*>([^<]*)", txt); vm = re.search(r"<VerticalActive[^>]*>([^<]*)", txt)
            hv.append((name, hm.group(1) if hm else None, vm.group(1) if vm else None))
        print(f"PANEL-BODIES H/V={hv}")
        ck(hv == BODYHV_EXPECT, f"all-6 body H/V verbatim {hv}")
        b3s, b3e = xr[2][0], xr[2][1]
        txt3 = pe[b3s:250000].decode("ascii", "replace")
        dm = re.search(r"<PanelDescription>([^<]*)", txt3)
        open3 = pe.find(b"<DSIInitSequence>", b3s); close3 = pe.find(b"</DSIInitSequence>", b3s)
        print(f"PANEL-BODY3 xmlrun=[{b3s},{b3e}) panelname_off={pe.find(b'<PanelName>AMB667UM06')} desc={dm.group(1) if dm else None!r} open={open3} close={close3}")
        ck(b3s == 230033 and dm and dm.group(1) == "LSI Single DSI Command Mode Panel (1080x2400 24bpp)" and open3 == 234218 and close3 == 234517,
           "body3 AMB667UM06 1080x2400 desc/open/close verbatim")
        amb = find_all(pe, b"AMB667UM06")
        print(f"PANEL-TOKENS AMB667UM06={amb} count={len(amb)} PanelNameAMB_count={pe.count(b'<PanelName>AMB667UM06')}")
        ck(amb == AMB_OFFS_EXPECT and pe.count(b"<PanelName>AMB667UM06") == 1,
           f"AMB667UM06 token offsets verbatim (PanelName unique to body3)")
        runs4 = {s: t for s, e, t in a_runs(pe)}
        # selector/send/check runs by substring search over ARE4 runs
        def run_containing(needle):
            return [(s, t) for s, e, t in a_runs(pe) if needle in t]
        sel = run_containing("samsung_panel_select_xml_data"); snd = run_containing("SendPanelXMLSequence")
        chk = run_containing("check_support_panel_S6E3FA9_AMB667UM06")
        print(f"PANEL-SELECTOR select_xml={sel} sendxml={snd} check_support_AMB={chk}")
        ck(sel == [(196532, "samsung_panel_select_xml_data")]
           and snd == [(216161, "DixplayDxe: SendPanelXMLSequence() failed on device%d")]
           and chk == [(229679, "check_support_panel_S6E3FA9_AMB667UM06")],
           "selector tokens verbatim (DixplayDxe sic)")
        ext_ok = EXT_XML.exists() and EXT_RAWINC.exists()
        if ext_ok:
            xt = EXT_XML.read_text(errors="replace"); raw = EXT_RAWINC.read_bytes()
            print(f"PANEL-EXTERNAL xml_exists={EXT_XML.exists()} xml_bytes={EXT_XML.stat().st_size} has_S6E_AMB_desc={'ss a71 S6E3FA9 AMB667UM06 Command Mode Panel (1080x2400 24bpp)' in xt} H1080={'<HorizontalActive>1080</HorizontalActive>' in xt} V2400={'<VerticalActive>2400</VerticalActive>' in xt} RAWinc_Panel_count={raw.count(b'Panel')}")
            ck("ss a71 S6E3FA9 AMB667UM06 Command Mode Panel (1080x2400 24bpp)" in xt
               and "<HorizontalActive>1080</HorizontalActive>" in xt and "<VerticalActive>2400</VerticalActive>" in xt
               and raw.count(b"Panel") == 0,
               "external Panel_ss_a71 XML names same AMB panel but RAW.inc Panel x0 (not packaged as RAW)")
        else:
            ck(False, f"external panel XML/RAW.inc missing ext_xml={EXT_XML.exists()} rawinc={EXT_RAWINC.exists()}")
        print("PANEL-BIND embedded body3 (230033) in DisplayDxe/DixplayDxe PE, selector samsung_panel_select_xml_data@196532 + SendPanelXMLSequence@216161; runtime read_ddi_id numeric triple->body3 map NOT in strings (string-pool order only)")
        # ---- task4: baseline verbatim (scratch reread) + fuzz ----
        print(f"BASELINE token-verbatim sha={sha(pe)} pivot={PIVOT}{t_piv!r} next5={next5} gop6={gop6} body3={hv[2]} amb_n={len(amb)}")
        ck(sha(pe) == DD_PE_SHA and next5 == NEXT5_EXPECT and gop6 == GOP6_EXPECT and hv[2] == ("AMB667UM06", "1080", "2400"),
           "unmutated baseline (scratch copy) reproduces PE sha+tokens verbatim")
        master = random.Random(0xD165)
        print(f"FUZZ-START Random(0xD165)=Random({0xD165}) cases=12 per-case-timeout=2s wall<=45s region=173700-235000 scratch={SCRATCH}")
        violations, ok_cases, t0 = [], 0, time.monotonic()
        for idxc in range(12):
            case_seed = master.getrandbits(32); crng = random.Random(case_seed)
            kind = ["flip1", "flipN", "trunc", "flip1"][idxc % 4]
            mut = bytearray(pe); offsets, trunc_to = [], None
            if kind == "trunc":
                trunc_to = crng.randrange(173701, 220601); mut = mut[:trunc_to]; offsets = [trunc_to]
            else:
                nflip = 1 if kind == "flip1" else crng.randrange(2, 9)
                offsets = sorted(crng.sample(range(173700, 235000), nflip))
                for o in offsets: mut[o] = (mut[o] + crng.randrange(1, 256)) & 0xFF
            mut = bytes(mut)
            sp = SCRATCH / f"fuzz-{idxc:02d}-DisplayDxePE.bin"; sp.write_bytes(mut)
            signal.setitimer(signal.ITIMER_REAL, 2.0)
            try:
                back = sp.read_bytes()
                r1, r2 = are2_runs(back), are2_runs(back)
                x1, x2 = xml_runs_of(back), xml_runs_of(back)
                a1 = aligned_pairs(back)
                nonov = all(r1[i][1] <= r1[i + 1][0] for i in range(len(r1) - 1))
                checks = {
                    "scratch_sha_stable": back == mut and sha(back) == sha(mut),
                    "rescan_stable": r1 == r2 and x1 == x2,
                    "runs_nonoverlap_sorted": nonov and all(r1[i][0] < r1[i + 1][0] for i in range(len(r1) - 1)),
                    "runs_within_len_ge2": all(0 <= s < e <= len(back) and e - s >= 2 for s, e, t in r1),
                    "xml_nonoverlap_within": all(0 <= s < e <= len(back) for s, e, n in x1) and all(x1[i][1] <= x1[i + 1][0] for i in range(len(x1) - 1)),
                    "aligned_bounded": len(a1) <= max(1, len(back) // 8) and all(o % 4 == 0 and o + 8 <= len(back) for o, a, b in a1),
                }
                bad = [k for k, v in checks.items() if not v]
                if bad: violations.append(dict(case=idxc, kind=kind, seed=case_seed, offsets=offsets, trunc_to=trunc_to, error=f"invariant:{bad}"))
                else: ok_cases += 1
                print(f"FUZZ-CASE idx={idxc} kind={kind} seed={case_seed} offsets={offsets} trunc_to={trunc_to} mut_len={len(mut)} sha={sha(mut)} checks={checks} runs={len(r1)} xml={len(x1)} aligned={len(a1)} status={'VIOLATION:' + str(bad) if bad else 'ok'}")
            except CaseTimeout:
                violations.append(dict(case=idxc, kind=kind, seed=case_seed, offsets=offsets, trunc_to=trunc_to, error="HANG>2s FINDING"))
                print(f"FUZZ-CASE idx={idxc} kind={kind} seed={case_seed} offsets={offsets} trunc_to={trunc_to} status=HANG-FINDING")
            except Exception as e:
                violations.append(dict(case=idxc, kind=kind, seed=case_seed, offsets=offsets, trunc_to=trunc_to, error=f"EXCEPTION {type(e).__name__}: {e}"))
                print(f"FUZZ-CASE idx={idxc} kind={kind} seed={case_seed} offsets={offsets} trunc_to={trunc_to} status=EXCEPTION-FINDING {type(e).__name__}: {e}")
            finally:
                signal.setitimer(signal.ITIMER_REAL, 0)
        elapsed = time.monotonic() - t0
        print(f"FUZZ-SUMMARY cases=12 ok={ok_cases} violations={len(violations)} records={violations} elapsed={elapsed:.3f}s budget<=45s master=Random(0xD165)")
        ck(elapsed <= 45.0, f"fuzz wall elapsed={elapsed:.3f}s <=45s")
        ck(violations == [], f"fuzz extractor invariants no-crash/no-hang/bounded violations={violations}")
        ck(ok_cases == 12, f"fuzz ok cases={ok_cases}/12")
        ck(sha(IMG.read_bytes()) == IMG_SHA, "production FD17 img untouched by fuzz")
        # ---- seed ----
        if args.seed:
            orig = bytes(pe[PIVOT:PIVOT + 1])
            seeded = bytearray(pe); seeded[PIVOT:PIVOT + 1] = b"x"
            sp = SCRATCH / "seed-DisplayDxePE.bin"; sp.write_bytes(bytes(seeded))
            srun = {s: t for s, e, t in are2_runs(sp.read_bytes())}.get(PIVOT)
            print(f"SEED expectation-flip patched pivot ',' @{PIVOT} orig={orig!r}->b'x' in {sp}; seeded run@{PIVOT}={srun!r} baseline={PIVOT_TEXT!r}")
            ck(orig == b"," and srun == PIVOT_TEXT, "seeded run@223352==baseline ',A' expectation-flip (must FAIL; orig-anchor also asserted)")
            ck(sha(IMG.read_bytes()) == IMG_SHA, "production FD17 img untouched by seed")
        print(f"VERDICT={VERDICT}")
        print(f"IMG_SHA={IMG_SHA} DD_PE={DD_PE_SHA} DD_PE_LEN={len(pe)} PIVOT={PIVOT}{PIVOT_TEXT!r} NEXT5={next5} FUZZMASTER=Random(0xD165)")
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
