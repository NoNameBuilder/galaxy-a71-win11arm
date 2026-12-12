#!/usr/bin/env python3
"""DISPLAYLANE166 harness (stdlib only, read-only, nice -n 10, fuzz <=45s).

Embedded panel XML census, selector-input windows, GOP table re-verify.
Parser reuse basis (quoted): sha/ck/a8/find_all/embedded/fv_start/walk/
inner_of/pe_of/a_runs/xml_runs_of/are2_runs/u32/aligned_pairs verbatim-pattern
from scripts/test-displaylane165.py:88-154 (gzip2048 kernel, BootShim 464B+FD,
LZMA FORMAT_ALONE FV_IMAGE 9E21FD93-... decompress, FFS walk base 8, UI name
section 0x15, PE32 section 0x10).
Task1 method: ALL bodies by three converging counts on scratch PE copy:
(a) find_all b"<?xml" / b"<PanelName>" / b"</PanelName>" /
 b"<PanelDescription>" / b"<DSIInitSequence>" / b"</DSIInitSequence>" /
 b"<HorizontalActive" / b"<VerticalActive"; (b) xml_runs_of (ARE4 runs >=500
 containing <?xml, name from <PanelName> in run); (c) per-run regex
 PanelDescription/HorizontalActive/VerticalActive values + open/close
 find() from run start. Body run span = ARE4 header run [xml, run_end);
 full span end close_end = close_start+18 (</DSIInitSequence> len).
Task2 method: windows centred on token starts named in lane165 context:
W_sel=[196532-128,196532+128)=[196404,196660) for
samsung_panel_select_xml_data@196532, W_send=[216161-128,216161+128)=
[216033,216289) for SendPanelXMLSequence run@216161 (substring @216173).
Per window: ARE4 runs overlapping [lo,hi), raw slice repr, case-insensitive
(lowercased-bytes) substring census on exact slice for tokens
panel id/panelid/panel_id/lcd_id/panel/gpio/board/hw_rev/pnp/_hid/dsc/dsi
(+ amb667um06/s6e3fa9 extra); whole-PE same census for contrast.
Verdict NOT-EVIDENCED if amb/s6e and gpio/board/hw_rev/pnp/_hid/dsc are x0
in both slices and panel-id appears only inside %d printf-format runs.
Task3 method: raw 12 dwords @173760; GOP6 byte-seq (48B) find_all count;
canonical-dim maximal step-8 pair runs (canon={720,1080,1280,1440,1920,
2160,2560,3840,4096}, runs>=2 pairs); plausible step-8 pair runs
(both in[240,8192], runs>=4 pairs) for second-table honesty; any-offset
pack("<II",1080,2400)/(2400,1080) + single-dword 1080/2400 counts.
Task4 fuzz: Random(0xD166) master, 12 cases flip1/flipN/trunc over mutated
scratch copies, per-case signal.setitimer 2s bound, invariants on are2
runs/xml runs/bodies_of/aligned pairs; unmutated baseline (scratch copy)
reproduces PE sha + body/GOP/selector tokens verbatim before fuzz.
--seed expectation-flip: patch scratch 's' @196532 -> 'x', assert seeded
run@196532 == 'samsung_panel_select_xml_data' (baseline) -> FAIL rc1
(actual 'xamsung_panel_select_xml_data').
Scratch tmp/phase-displaylane166/ self-cleaned + verified absent every run.
"""
import argparse, hashlib, lzma, random, re, shutil, signal, struct, sys, time, uuid, zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-displaylane166"
IMG = ROOT / "out/Mu-hakios-fd17.img"
EXT_EFI = Path("/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi")

IMG_SHA = "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56"
FD_SHA = "1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c"
INNER_SHA = "060d51b06c20b12bed205ba3976d169ab075401fdbfc6031da4d8016b21bcfbc"
DD_GUID, DD_TYPE, DD_FFS, DD_PE_LEN = "4138022F-06C7-4F79-9C94-7E33B511A4E7", 0x07, 323770, 323584
DD_PE_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
VERDICT = "DISPLAYLANE166-XML6-AMB667UM06BODY3-SELECTOR-NOT-EVIDENCED-GOP6ONLY"
FV_GUID = uuid.UUID("9E21FD93-9C72-4C15-8C4B-E77F1DB2D792")
fails = []

ARE4 = re.compile(rb"[\x20-\x7e]{4,}")
ARE2 = re.compile(rb"[\x20-\x7e]{2,}")
PANELRE = re.compile(r"<PanelName>([^<]*)</PanelName>")
# (name, xml_start, ARE4_run_end, H, V, PanelDescription, open_off, close_end)
BODIES_EXPECT = [
    ("VirtioDSI", 211892, 213851, "640", "480", "DSI Model (640x480 24bpp)", 213822, 213874),
    ("AMS622MR01", 224460, 226558, "1080", "1920", "LSI Single DSI Vidoe Mode Panel (1080x1920 24bpp)", 228737, 228802),
    ("AMB667UM06", 230033, 232374, "1080", "2400", "LSI Single DSI Command Mode Panel (1080x2400 24bpp)", 234218, 234535),
    ("AMS667UK01", 235034, 237375, "1080", "2400", "LSI Single DSI Command Mode Panel (1080x2400 24bpp)", 239219, 239479),
    ("AMS646UJ01", 239958, 242299, "1080", "2400", "LSI Single DSI Command Mode Panel (1080x2400 24bpp)", 244143, 244397),
    ("AMS670TA01", 244854, 247193, "1080", "2400", "LSI Single DSI Command Mode Panel (1080x2400 24bpp)", 249037, 249207),
]
SEL_C, SEND_C = 196532, 216161
SEL_RUNS_EXPECT = [(196393, 196412, "%a: lcd_id : 0x%06x"), (196414, 196443, "%a: found supported panel: %d"),
    (196445, 196489, "%a: can not find supported panel, NEXT..: %d"), (196491, 196515, "%a: choose last panel %d"),
    (196517, 196523, "%a -- "), (196525, 196530, "%a ++"), (196532, 196561, "samsung_panel_select_xml_data"),
    (196562, 196591, "%a: Selected - Panel ID : %d "), (196593, 196598, "%a --"),
    (196606, 196627, "get_display_pmic_type"), (196628, 196671, "DisplayDriverLib: Type: 0x%02x, Mode : %d, ")]
SEND_RUNS_EXPECT = [(215996, 216034, "DixplayDxe: DSIDriver_SetMode() failed"),
    (216036, 216095, "DSI_Display_SetProperty(DSI_DISPLAY_PROPERTYID_LP11) Failed"),
    (216096, 216160, "DSI_Display_SetProperty(DSI_DISPLAY_PROPERTYID_RESETCORE) Failed"),
    (216161, 216214, "DixplayDxe: SendPanelXMLSequence() failed on device%d"),
    (216216, 216229, "Offset   Data"), (216231, 216299, "-------+------------------------------------------------------------")]
TOKENS = [b"panel id", b"panelid", b"panel_id", b"lcd_id", b"panel", b"gpio", b"board",
          b"hw_rev", b"pnp", b"_hid", b"dsc", b"dsi", b"amb667um06", b"s6e3fa9"]
SEL_CENSUS_EXPECT = {b"panel id": 1, b"panelid": 0, b"panel_id": 0, b"lcd_id": 0, b"panel": 5,
                     b"gpio": 0, b"board": 0, b"hw_rev": 0, b"pnp": 0, b"_hid": 0, b"dsc": 0, b"dsi": 0,
                     b"amb667um06": 0, b"s6e3fa9": 0}
SEND_CENSUS_EXPECT = {b"panel id": 0, b"panelid": 0, b"panel_id": 0, b"lcd_id": 0, b"panel": 1,
                      b"gpio": 0, b"board": 0, b"hw_rev": 0, b"pnp": 0, b"_hid": 0, b"dsc": 0, b"dsi": 4,
                      b"amb667um06": 0, b"s6e3fa9": 0}
WHOLE_CENSUS_EXPECT = {b"panel id": 4, b"panelid": 1, b"panel_id": 0, b"lcd_id": 4, b"panel": 128,
                       b"gpio": 40, b"board": 1, b"hw_rev": 4, b"pnp": 0, b"_hid": 0, b"dsc": 19,
                       b"dsi": 680, b"amb667um06": 7, b"s6e3fa9": 14}
GOP_OFF = 173760
GOP12_EXPECT = [4096, 2160, 3840, 2160, 2560, 1440, 1920, 1280, 1920, 1080, 1280, 720]
GOP6_EXPECT = [(4096, 2160), (3840, 2160), (2560, 1440), (1920, 1280), (1920, 1080), (1280, 720)]
CANON = {720, 1080, 1280, 1440, 1920, 2160, 2560, 3840, 4096}
PLAUS_RUNS4_EXPECT = [(173760, 6), (223288, 7), (268132, 8), (268320, 8)]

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
def window_runs(blob, centre):
    lo, hi = centre - 128, centre + 128
    return lo, hi, [(s, e, t) for s, e, t in a_runs(blob) if e > lo and s < hi]
def census(blob_slice):
    low = blob_slice.lower()
    return {t: low.count(t) for t in TOKENS}
def step8_runs(blob, ok):
    vals = [u32(blob, 4 * i) for i in range(len(blob) // 4)]
    out, i = [], 0
    while i + 1 < len(vals):
        if ok(vals[i]) and ok(vals[i + 1]):
            j, pairs = i, []
            while j + 1 < len(vals) and ok(vals[j]) and ok(vals[j + 1]):
                pairs.append((vals[j], vals[j + 1])); j += 2
            out.append((4 * i, len(pairs), pairs)); i = j
        else:
            i += 1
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
        print(f"PE-EXTRACT DisplayDxe guid={r['guid']} type={hex(r['type'])} FFS={r['size']} PElen={len(pe)} PEsha={sha(pe)} scratch={base_path} reread_eq={pe==pe0} MATCH={match}")
        ck(match, f"DisplayDxe PE(from scratch copy) len=323584 sha={DD_PE_SHA} MATCH={match}")
        if EXT_EFI.exists():
            efi = EXT_EFI.read_bytes()
            print(f"PE-TREE-EFI len={len(efi)} sha={sha(efi)} eq_FD17PE={efi==pe}")
            ck(efi == pe, "tree DisplayDxe.efi byte-identical to FD17 PE")
        # ---- task1: all XML bodies census ----
        marks = {tok.decode(): find_all(pe, tok) for tok in
                 [b"<?xml", b"<PanelName>", b"</PanelName>", b"<PanelDescription>",
                  b"<DSIInitSequence>", b"</DSIInitSequence>", b"<HorizontalActive", b"<VerticalActive"]}
        for k, v in marks.items():
            print(f"XMLMARK {k} count={len(v)} offsets={v}")
        bodies = bodies_of(pe)
        xr = xml_runs_of(pe)
        print(f"XMLBODIES count={len(bodies)} (xml_runs_of n={len(xr)})")
        for b in bodies:
            print(f"XMLBODY name={b[0]} xml={b[1]} run_end={b[2]} H={b[3]} V={b[4]} desc={b[5]!r} open={b[6]} close_end={b[7]}")
        others = [b[0] for b in bodies if b[0] != "AMB667UM06"]
        print(f"XML-OTHERS besides body3 AMB667UM06: {others}")
        ck(bodies == BODIES_EXPECT and len(bodies) == 6 and others == ["VirtioDSI", "AMS622MR01", "AMS667UK01", "AMS646UJ01", "AMS670TA01"],
           f"all-6 XML bodies verbatim names/offsets/H/V/desc/open/close; others={others}")
        ck(all(len(v) == 6 for v in marks.values()) and marks["<?xml"] == [b[1] for b in bodies],
           "mark counts all x6 and <?xml offsets == body starts (no extra XML body by any marker)")
        # ---- task2: selector windows +-128 + token census ----
        for label, centre, runs_exp, cens_exp in [("SEL", SEL_C, SEL_RUNS_EXPECT, SEL_CENSUS_EXPECT),
                                                  ("SEND", SEND_C, SEND_RUNS_EXPECT, SEND_CENSUS_EXPECT)]:
            lo, hi, wruns = window_runs(pe, centre)
            cens = census(pe[lo:hi])
            print(f"WIN-{label} centre={centre} window=[{lo},{hi}) overlapping_ARE4_runs={len(wruns)}")
            for s, e, t in wruns:
                print(f"WIN-{label}-RUN {s} {e} {t!r} overlap=[{max(s,lo)},{min(e,hi)})")
            print(f"WIN-{label}-RAW {pe[lo:hi]!r}")
            print(f"WIN-{label}-CENSUS-insens {cens}")
            ck(wruns == runs_exp and cens == cens_exp,
               f"{label} window runs+census verbatim runs_n={len(wruns)} census={cens}")
        whole = census(pe)
        print(f"WHOLEPE-CENSUS-insens {whole} exact_PanelID={pe.count(b'Panel ID')} exact_PnP={pe.count(b'PnP')} exact__HID={pe.count(b'_HID')}")
        ck(whole == WHOLE_CENSUS_EXPECT and pe.count(b"Panel ID") == 1 and pe.count(b"PnP") == 0 and pe.count(b"_HID") == 0,
           f"whole-PE token census verbatim {whole}")
        print("SELECTOR-VERDICT NOT-EVIDENCED: in both +-128 slices gpio/board/hw_rev/pnp/_hid/dsc/amb667um06/s6e3fa9 x0; "
              "sel slice has panel-id only as '%a: Selected - Panel ID : %d ' and lcd/panel logs are %d/%06x formats in overlapping runs; "
              "whole-PE gpio/hw_rev/board/dsc tokens exist elsewhere in string pool but no numeric/string map to AMB667UM06/body3 in windows; "
              "runtime selection of AMB667UM06 NOT-EVIDENCED by strings (pool-order only, no disassembly)")
        ck(SEL_CENSUS_EXPECT[b"gpio"] == SEND_CENSUS_EXPECT[b"gpio"] == 0
           and all(SEL_CENSUS_EXPECT[t] == 0 and SEND_CENSUS_EXPECT[t] == 0
                   for t in [b"gpio", b"board", b"hw_rev", b"pnp", b"_hid", b"dsc", b"amb667um06", b"s6e3fa9"]),
           "selector-input absence conditions hold both windows (NOT-EVIDENCED basis)")
        # ---- task3: GOP table re-verify + second-table check ----
        gop12 = [u32(pe, GOP_OFF + 4 * i) for i in range(12)]
        gop6 = [(gop12[2 * i], gop12[2 * i + 1]) for i in range(6)]
        print(f"GOP-RAW @{GOP_OFF}(0x{GOP_OFF:x}) dwords={gop12} offsets={[GOP_OFF+4*i for i in range(12)]}")
        print(f"GOP6 pairs={gop6}")
        ck(gop12 == GOP12_EXPECT and gop6 == GOP6_EXPECT, f"GOP table re-verify verbatim {gop12}")
        gseq = find_all(pe, pe[GOP_OFF:GOP_OFF + 48])
        canon_runs = [(o, n, p) for o, n, p in step8_runs(pe, lambda v: v in CANON) if n >= 2]
        plaus_runs4 = [(o, n) for o, n, p in step8_runs(pe, lambda v: 240 <= v <= 8192) if n >= 4]
        p_pair = find_all(pe, struct.pack("<II", 1080, 2400)); p_rev = find_all(pe, struct.pack("<II", 2400, 1080))
        c1080 = find_all(pe, struct.pack("<I", 1080)); c2400 = find_all(pe, struct.pack("<I", 2400))
        apairs = aligned_pairs(pe)
        print(f"GOP-SECOND canon_step8_runs_ge2={canon_runs} GOP48B_seq_offsets={gseq} plaus_step8_runs_ge4(off,n)={plaus_runs4}")
        print(f"GOP-SEARCH1080 pair1080x2400={p_pair} pair2400x1080={p_rev} dword1080={c1080} dword2400={c2400} aligned_plaus_n={len(apairs)}")
        ck(gseq == [GOP_OFF] and canon_runs == [(GOP_OFF, 6, GOP6_EXPECT)],
           "no second canonical GOP table (48B seq x1; canon step8 runs>=2 only @173760)")
        ck(plaus_runs4 == PLAUS_RUNS4_EXPECT and p_pair == [] and p_rev == [] and c2400 == [] and c1080 == [173796] and len(apairs) == 96,
           f"plausible clusters={plaus_runs4} (non-canon values) + 1080x2400 pack x0 re-verified")
        # ---- task4: baseline verbatim + fuzz ----
        print(f"BASELINE sha={sha(pe)} bodies_n={len(bodies)} body3={bodies[2]} gop6={gop6} sel_census={SEL_CENSUS_EXPECT} send_census={SEND_CENSUS_EXPECT}")
        ck(sha(pe) == DD_PE_SHA and bodies == BODIES_EXPECT and gop6 == GOP6_EXPECT,
           "unmutated baseline (scratch copy) reproduces PE sha+tokens verbatim")
        master = random.Random(0xD166)
        print(f"FUZZ-START Random(0xD166)=Random({0xD166}) cases=12 per-case-timeout=2s wall<=45s region=173700-250000 scratch={SCRATCH}")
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
                a1 = aligned_pairs(back)
                nonov = all(r1[i][1] <= r1[i + 1][0] for i in range(len(r1) - 1))
                checks = {
                    "scratch_sha_stable": back == mut and sha(back) == sha(mut),
                    "rescan_stable": r1 == r2 and b1 == b2,
                    "runs_nonoverlap_sorted": nonov and all(r1[i][0] < r1[i + 1][0] for i in range(len(r1) - 1)),
                    "runs_within_len_ge2": all(0 <= s < e <= len(back) and e - s >= 2 for s, e, t in r1),
                    "bodies_within_len": all(0 <= b[1] < b[2] <= len(back) for b in b1),
                    "aligned_bounded": len(a1) <= max(1, len(back) // 8) and all(o % 4 == 0 and o + 8 <= len(back) for o, a, bb in a1),
                    "census_bounded": all(0 <= v <= len(back) for v in census(back[:512]).values()),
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
        print(f"FUZZ-SUMMARY cases=12 ok={ok_cases} violations={len(violations)} records={violations} elapsed={elapsed:.3f}s budget<=45s master=Random(0xD166)")
        ck(elapsed <= 45.0, f"fuzz wall elapsed={elapsed:.3f}s <=45s")
        ck(violations == [], f"fuzz extractor invariants no-crash/no-hang/bounded violations={violations}")
        ck(ok_cases == 12, f"fuzz ok cases={ok_cases}/12")
        ck(sha(IMG.read_bytes()) == IMG_SHA, "production FD17 img untouched by fuzz")
        # ---- seed ----
        if args.seed:
            orig = bytes(pe[SEL_C:SEL_C + 1])
            seeded = bytearray(pe); seeded[SEL_C:SEL_C + 1] = b"x"
            sp = SCRATCH / "seed-DisplayDxePE.bin"; sp.write_bytes(bytes(seeded))
            srun = {s: t for s, e, t in a_runs(sp.read_bytes())}.get(SEL_C)
            print(f"SEED expectation-flip patched selector 's' @{SEL_C} orig={orig!r}->b'x' in {sp}; seeded run@{SEL_C}={srun!r} baseline='samsung_panel_select_xml_data'")
            ck(orig == b"s" and srun == "samsung_panel_select_xml_data", "seeded run@196532==baseline selector expectation-flip (must FAIL; orig-anchor also asserted)")
            ck(sha(IMG.read_bytes()) == IMG_SHA, "production FD17 img untouched by seed")
        print(f"VERDICT={VERDICT}")
        print(f"IMG_SHA={IMG_SHA} DD_PE={DD_PE_SHA} DD_PE_LEN={len(pe)} BODIES_N={len(bodies)} FUZZMASTER=Random(0xD166)")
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
