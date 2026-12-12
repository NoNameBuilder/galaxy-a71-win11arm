#!/usr/bin/env python3
"""DISPLAYLANE13 harness (stdlib only, read-only, nice -n 10, fuzz <=45s).

DisplayDxe binary u32-pair scan + SimpleFbDxe source pair/PCD quotes + fuzz.
Parser reuse basis (quoted): sha/ck/a8/find_all/embedded/fv_start/walk/
inner_of/pe_of verbatim-pattern from scripts/test-displaylane12.py:114-165
(itself based on scripts/test-displaylane11.py:63-114 <- lane10:111-162 <-
lane9:63-114 <- lane8:65-110 <- lane7:64-103 / lane6:58-97 /
test-fd2bin1.py:81-131: Android boot header v1 kernel@gzip2048, BootShim
464B + FD, LZMA FORMAT_ALONE FV_IMAGE 9E21FD93-... decompress, FFS walk
base 8, UI name section 0x15, PE32 section 0x10). Fuzz reuse basis
(quoted): CaseTimeout + signal.setitimer per-case <=2s pattern from
scripts/test-displaylane12.py:109-112,274-325 (Random(0xD12) in lane12;
here Random(0xD13)).
Task2 aligned method: u32LE windows stride4 from PE start (offsets
0,4,8,...); consecutive ordered pair = (win[i], win[i+1]) with both values
in {4096,1080,800,600,1920,2400,640,480,1024,768}; offsets logged are
window-start bytes (i*4). Top-pairs sort key = (-count, a, b).
Task2 unaligned contrast: for each top aligned pair (a,b) only, count byte
offsets o (step1) with u16LE(o)==a and u16LE(o+2)==b (non-overlapping u16
elements at unaligned start). Counts only, no datum claim either scan.
Task4 context method: per token first occurrence idx i in line2,
ctx = line[max(0,i-40) : i+len(token)+40] (+-40 chars around token).
--seed expectation-flip: inject baseline-top pair at first aligned scratch
offset >=4096 whose own/neighbour pairs are not the top pair, assert seeded
top count==baseline -> must FAIL rc1.
Scratch tmp/phase-displaylane13/ self-cleaned + verified absent every run.
"""
import argparse, hashlib, lzma, random, re, shutil, signal, struct, sys, time, uuid, zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-displaylane13"
IMG = ROOT / "out/Mu-hakios-fd17.img"
UEFI = Path("/home/signalss/a71/uefi")
SIMPLEFB_C = UEFI / "Silicon/Silicium/SiliciumPkg/Drivers/SimpleFbDxe/SimpleFb.c"
PANEL_XML = UEFI / "Platforms/Samsung/a71Pkg/RawFiles/Panel_ss_a71_S6E3FA9_fhd_cmd.xml"

IMG_SHA = "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56"
FD_SHA = "1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c"
INNER_SHA = "060d51b06c20b12bed205ba3976d169ab075401fdbfc6031da4d8016b21bcfbc"
DD_GUID, DD_FFS, DD_PE_LEN = "4138022F-06C7-4F79-9C94-7E33B511A4E7", 323770, 323584
DD_PE_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
VERDICT = "DISPLAYLANE13-DD323584B-D4C6D9B0-PAIR4096x4096TOP2-UNALG0-SIMPLEFB3PCDGET32"
FV_GUID = uuid.UUID("9E21FD93-9C72-4C15-8C4B-E77F1DB2D792")
fails = []

PAIR_VALUES = [4096, 1080, 800, 600, 1920, 2400, 640, 480, 1024, 768]
PAIR_SET = set(PAIR_VALUES)
# pair -> (count, first3 window-start offsets); only nonzero pairs exist =2
ALIGNED_EXPECT = {
    (4096, 4096): (2, [3712, 3728]),
    (1920, 1080): (1, [173792]),
}
TOP_EXPECT = [((4096, 4096), 2), ((1920, 1080), 1)]  # sort (-count,a,b); nonzero<3
UNALIGNED_EXPECT = {(4096, 4096): (0, []), (1920, 1080): (0, [])}
SIMPLEFB_KEY = {
    107: "*Width      = FixedPcdGet32 (PcdFrameBufferWidth);",
    108: "*Height     = FixedPcdGet32 (PcdFrameBufferHeight);",
    109: "*ColorDepth = FixedPcdGet32 (PcdFrameBufferColorDepth);",
    175: "mFrameBuffer.Mode->Info->HorizontalResolution = Width;",
    176: "mFrameBuffer.Mode->Info->VerticalResolution   = Height;",
}
PCDGET_RE = re.compile(r"PcdGet\d+\w*\s*\(")
PANEL_L2 = "<PanelDescription>ss a71 S6E3FA9 AMB667UM06 Command Mode Panel (1080x2400 24bpp)</PanelDescription>"
PANEL_CTX_EXPECT = {
    "1080": " S6E3FA9 AMB667UM06 Command Mode Panel (1080x2400 24bpp)</PanelDescription>",
    "2400": "FA9 AMB667UM06 Command Mode Panel (1080x2400 24bpp)</PanelDescription>",
}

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
def pair_scan(blob):
    """Aligned u32 stride4 consecutive pairs, both in PAIR_SET.
    Returns {pair: (count, first3 window-start offsets)} nonzero only."""
    vals = [struct.unpack_from("<I", blob, o)[0] for o in range(0, len(blob) - 3, 4)]
    cnt, first = {}, {}
    for i in range(len(vals) - 1):
        a, b = vals[i], vals[i + 1]
        if a in PAIR_SET and b in PAIR_SET:
            cnt[(a, b)] = cnt.get((a, b), 0) + 1
            lst = first.setdefault((a, b), [])
            if len(lst) < 3: lst.append(i * 4)
    return {p: (cnt[p], first[p]) for p in cnt}
def top_pairs(scan, n=3):
    return sorted(scan.items(), key=lambda kv: (-kv[1][0], kv[0][0], kv[0][1]))[:n]
def pair_unaligned(blob, a, b):
    n, first = 0, []
    for o in range(0, len(blob) - 3):
        if struct.unpack_from("<H", blob, o)[0] == a and struct.unpack_from("<H", blob, o + 2)[0] == b:
            n += 1
            if len(first) < 3: first.append(o)
    return n, first
def line(path, n): return path.read_text(errors="replace").splitlines()[n - 1]

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true"); args = ap.parse_args()
    try:
        for p in (IMG, SIMPLEFB_C, PANEL_XML):
            ck(p.exists(), f"exists {p}")
        if fails: raise SystemExit(2)
        signal.signal(signal.SIGALRM, _alarm)
        # ---- task1: img + DisplayDxe PE extract (vs lane12 tokens) ----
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
        match = (r["guid"] == DD_GUID and r["size"] == DD_FFS and len(pe) == DD_PE_LEN and sha(pe) == DD_PE_SHA)
        print(f"PE-EXTRACT DisplayDxe guid={r['guid']} type={hex(r['type'])} FFS={r['size']} row_inner_off={r['off']} PElen={len(pe)} PEsha={sha(pe)} PEinneroff={pe_off} MATCH-lane12={match}")
        ck(match, f"DisplayDxe PE len=323584 sha={DD_PE_SHA} vs lane12 tokens MATCH={match} (drift: len/sha above)")
        # ---- task2: aligned pair scan + unaligned contrast ----
        windows = len(range(0, len(pe) - 3, 4))
        scan = pair_scan(pe)
        print(f"PAIRSHIFT-ALIGNED method=u32stride4-from-PEstart windows={windows} pair-windows={windows - 1} values={PAIR_VALUES}")
        for p in sorted(scan, key=lambda p: (-scan[p][0], p[0], p[1])):
            print(f"PAIR-ALIGNED pair={p} count={scan[p][0]} first3offsets={scan[p][1]}")
        print(f"PAIR-ALIGNED-TOTAL nonzero_rows={len(scan)} (log cap20) incidences={sum(c for c, _ in scan.values())}")
        ck(scan == ALIGNED_EXPECT and len(scan) <= 20, f"aligned pair scan verbatim expect={ALIGNED_EXPECT} actual={scan}")
        tops = top_pairs(scan, 3)
        print(f"PAIR-TOP3 nonzero-pairs={len(scan)} (<3 requested) top={[(p, c) for p, (c, _) in tops]} sortkey=(-count,a,b)")
        for p, (c, offs) in tops:
            print(f"PAIR-TOP pair={p} count={c} first3offsets={offs}")
        ck([(p, c) for p, (c, _) in tops] == TOP_EXPECT, f"top pairs verbatim expect={TOP_EXPECT}")
        ures = {}
        for p, (c, _) in tops:
            ures[p] = pair_unaligned(pe, p[0], p[1])
            print(f"PAIR-UNALIGNED pair={p} aligned_count={c} u16step1_count={ures[p][0]} first3offsets={ures[p][1]} method=u16LE(o)==a,u16LE(o+2)==b step1 counts-only")
        ck(ures == UNALIGNED_EXPECT, f"unaligned top-pair counts verbatim expect={UNALIGNED_EXPECT} actual={ures} (contrast only, no datum claim)")
        # ---- task3: SimpleFb source windows + PCD symbols/count ----
        sf = SIMPLEFB_C.read_text(errors="replace").splitlines()
        for n in list(range(100, 116)) + list(range(170, 181)):
            print(f"SIMPLEFB-SRC {SIMPLEFB_C}:{n}: {sf[n - 1]}")
        for n, exp in SIMPLEFB_KEY.items():
            got = sf[n - 1].strip()
            print(f"SIMPLEFB-KEY {SIMPLEFB_C}:{n}: {got}")
            ck(got == exp, f"SimpleFb {SIMPLEFB_C}:{n} verbatim == {exp!r}")
        sft = SIMPLEFB_C.read_text(errors="replace")
        occ = len(PCDGET_RE.findall(sft))
        lns = [i for i, l in enumerate(sf, 1) if PCDGET_RE.search(l)]
        print(f"SIMPLEFB-PCDGET regex={PCDGET_RE.pattern} occurrences={occ} lines={lns} symbols=PcdFrameBufferWidth/PcdFrameBufferHeight/PcdFrameBufferColorDepth")
        ck(occ == 3 and lns == [107, 108, 109], f"SimpleFb PcdGet regex actual occ={occ} lines={lns} expect 3@[107,108,109]")
        # ---- task4: panel XML line2 + +-40 contexts ----
        plines = PANEL_XML.read_text(errors="replace").splitlines()
        l2 = plines[1]
        print(f"PANEL-L2 {PANEL_XML}:2 len={len(l2)} (<=200c): {l2[:200]}")
        ck(l2 == PANEL_L2 and len(l2) <= 200, f"panel line2 verbatim len={len(l2)}")
        print("PANEL-CTX-METHOD ctx=line[max(0,i-40):i+len(tok)+40] first-occurrence per token 1080/2400")
        for tok, exp in PANEL_CTX_EXPECT.items():
            i = l2.find(tok)
            ctx = l2[max(0, i - 40): i + len(tok) + 40]
            print(f"PANEL-CTX token={tok} idx={i} ctx={ctx!r}")
            ck(ctx == exp, f"panel ctx tok={tok} idx={i} verbatim == {exp!r}")
        # ---- task5 baseline: reproduce task2 top-pair verbatim ----
        base_scan = pair_scan(pe)
        base_top = top_pairs(base_scan, 3)
        print(f"FUZZ-BASELINE pairscan==task2:{base_scan == scan} top={[(p, c) for p, (c, _) in base_top]} expect_task2top={TOP_EXPECT}")
        ck(base_scan == ALIGNED_EXPECT and [(p, c) for p, (c, _) in base_top] == TOP_EXPECT, "fuzz baseline reproduces task2 pair scan + top-pair count verbatim")
        # ---- task5: fuzz Random(0xD13) PE flips/trunc -> pair-scan ----
        SCRATCH.mkdir(parents=True, exist_ok=True)
        master = random.Random(0xD13)
        print(f"FUZZ-START Random(0xD13)=Random({0xD13}) cases=12 (cap15) per-case-timeout=2s wall<=45s trunc>=4096 bound=perpair<=len//8 scratch={SCRATCH}")
        violations, ok_cases, t0 = [], 0, time.monotonic()
        for idx in range(12):
            case_seed = master.getrandbits(32); crng = random.Random(case_seed)
            kind = ["flip1", "flipN", "trunc", "flip1"][idx % 4]
            mut = bytearray(pe); offsets, trunc_to = [], None
            if kind == "trunc":
                trunc_to = crng.randrange(4096, len(pe)); mut = mut[:trunc_to]; offsets = [trunc_to]
            else:
                nflip = 1 if kind == "flip1" else crng.randrange(2, 9)
                offsets = sorted(crng.sample(range(len(pe)), nflip))
                for o in offsets: mut[o] = (mut[o] + crng.randrange(1, 256)) & 0xFF
            mut = bytes(mut)
            sp = SCRATCH / f"fuzz-{idx:02d}-DisplayDxePE.bin"; sp.write_bytes(mut)
            signal.setitimer(signal.ITIMER_REAL, 2.0)
            try:
                back = sp.read_bytes()
                sc1 = pair_scan(back); sc2 = pair_scan(back)
                w = len(range(0, len(back) - 3, 4))
                perpair_bound = len(back) // 8
                bounded = all(c <= perpair_bound for c, _ in sc1.values())
                total_ok = sum(c for c, _ in sc1.values()) <= max(w - 1, 0)
                checks = {
                    "scratch_sha_stable": back == mut and sha(back) == sha(mut),
                    "rescan_stable": sc1 == sc2,
                    "perpair_le_len8": bounded,
                    "total_le_windows": total_ok,
                }
                bad = [k for k, v in checks.items() if not v]
                mtop = [(p, c) for p, (c, _) in top_pairs(sc1, 1)]
                if bad: violations.append(dict(case=idx, kind=kind, seed=case_seed, offsets=offsets, trunc_to=trunc_to, error=f"invariant:{bad}"))
                else: ok_cases += 1
                print(f"FUZZ-CASE idx={idx} kind={kind} seed={case_seed} offsets={offsets} trunc_to={trunc_to} mut_len={len(mut)} sha={sha(mut)} checks={checks} top_mut={mtop} status={'VIOLATION:' + str(bad) if bad else 'ok'}")
            except CaseTimeout:
                violations.append(dict(case=idx, kind=kind, seed=case_seed, offsets=offsets, trunc_to=trunc_to, error="HANG>2s FINDING"))
                print(f"FUZZ-CASE idx={idx} kind={kind} seed={case_seed} offsets={offsets} trunc_to={trunc_to} status=HANG-FINDING")
            except Exception as e:
                violations.append(dict(case=idx, kind=kind, seed=case_seed, offsets=offsets, trunc_to=trunc_to, error=f"EXCEPTION {type(e).__name__}: {e}"))
                print(f"FUZZ-CASE idx={idx} kind={kind} seed={case_seed} offsets={offsets} trunc_to={trunc_to} status=EXCEPTION-FINDING {type(e).__name__}: {e}")
            finally:
                signal.setitimer(signal.ITIMER_REAL, 0)
        elapsed = time.monotonic() - t0
        print(f"FUZZ-SUMMARY cases=12 ok={ok_cases} violations={len(violations)} records={violations} elapsed={elapsed:.3f}s budget<=45s master=Random(0xD13)")
        ck(elapsed <= 45.0, f"fuzz wall elapsed={elapsed:.3f}s <=45s")
        ck(violations == [], f"fuzz pair-scan invariants no-crash/no-hang/bounded violations={violations}")
        ck(ok_cases == 12, f"fuzz ok cases={ok_cases}/12")
        ck(sha(IMG.read_bytes()) == IMG_SHA, "production FD17 img untouched by fuzz")
        # ---- seed ----
        if args.seed:
            (ta, tb), tcount = TOP_EXPECT[0][0], TOP_EXPECT[0][1]
            vals = [struct.unpack_from("<I", pe, o)[0] for o in range(0, len(pe) - 3, 4)]
            def pair_at(o):
                i = o // 4
                return (vals[i], vals[i + 1]) if 0 <= i < len(vals) - 1 else None
            inj_off = None
            for o in range(4096, len(pe) - 7, 4):
                if pair_at(o) != (ta, tb) and pair_at(o - 4) != (ta, tb) and pair_at(o + 4) != (ta, tb):
                    inj_off = o; break
            seeded = bytearray(pe)
            seeded[inj_off:inj_off + 4] = struct.pack("<I", ta)
            seeded[inj_off + 4:inj_off + 8] = struct.pack("<I", tb)
            sp = SCRATCH / "seed-DisplayDxePE.bin"; sp.write_bytes(bytes(seeded))
            sscan = pair_scan(sp.read_bytes()); scount = sscan.get((ta, tb), (0, []))[0]
            print(f"SEED expectation-flip injected top-pair {(ta, tb)} at aligned PE offset {inj_off} in {sp}; seeded top count={scount} baseline={tcount} seeded_scan={sscan}")
            ck(inj_off is not None and scount == tcount, "seeded top-pair count==baseline expectation-flip (must FAIL)")
            ck(sha(IMG.read_bytes()) == IMG_SHA, "production FD17 img untouched by seed")
        print(f"VERDICT={VERDICT}")
        print(f"IMG_SHA={IMG_SHA} DD_PE={DD_PE_SHA} DD_PE_LEN={len(pe)} TOP={TOP_EXPECT} FUZZMASTER=Random(0xD13)")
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
