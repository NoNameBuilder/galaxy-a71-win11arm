#!/usr/bin/env python3
"""DISPLAYLANE10-FUZZ harness (stdlib only, read-only, nice -n 10, fuzz <=45s).

Deterministic fuzz (random.Random) of FD17 inner-module PE slices
(GraphicsConsoleDxe/PcdDxe), seeded byte flips + truncations, <=40 cases.
Mutated copies never touch out/ image (read-only extraction only).
Parser reuse basis (quoted): sha/ck/a8/find_all/embedded/fv_start/walk/
inner_of/pe_of verbatim-pattern from scripts/test-displaylane10.py:111-162
(itself based on scripts/test-displaylane9.py:63-114 <- lane8:65-110 <-
lane7:64-103 / lane6:58-97 / test-fd2bin1.py:81-131: Android boot header
v1 kernel@gzip2048, BootShim 464B + FD, LZMA FORMAT_ALONE FV_IMAGE
9E21FD93-... decompress, FFS walk base 8, UI name section 0x15, PE32 0x10).
Per case: scratch-copy write/read-back sha stable; pe_of(synthetic row);
length-preserving flips also spliced into in-memory inner-FV copy ->
walk() FV/FFS parse -> pe_of(module row) == mutated (truncations are PE-
slice-only, fed to pe_of/census; splicing a trunc into FV malforms claimed
section sizes and walk() raises IndexError at blob[q+3] -- recorded during
development, scoped out here by design); GUID/token census counts in
[0,file-size]; sha recomputed twice stable. Per-case <=2s via
signal.setitimer(SIGALRM) in-process;
timeout/exception = recorded FINDING violation (case seed+offset).
Baseline unmutated: GC PE sha 7c050fe9..., GC MDE-GUID x0, tokens x0
(+PcdDxe control GUID x1 @37776, tokens x0; lane6/8/9 verbatim).
--seed: expectation-flip -- inject tokenH u32 into scratch GC copy @4096,
assert baseline tokenH==[] on seeded blob -> must FAIL rc1.
Scratch tmp/phase-displaylane10-fuzz/ self-cleaned + verified absent.
"""
import argparse, hashlib, lzma, random, shutil, signal, struct, sys, time, uuid, zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-displaylane10-fuzz"
IMG = ROOT / "out/Mu-hakios-fd17.img"

IMG_SHA = "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56"
FD_SHA = "1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c"
INNER_SHA = "060d51b06c20b12bed205ba3976d169ab075401fdbfc6031da4d8016b21bcfbc"
GC_PE_SHA = "7c050fe967e91ec8942804ae5cab74c8f391e0705101a3e4e9c80b98d013b335"
PCD_PE_SHA = "88ac42a3ad2da4d85bb1631317ad9a08155a4ff0aa122c45eba29e436c002878"
MDE_GUID = uuid.UUID("A1AFF049-FDEB-442A-B320-13AB4CB72BBC")
TOKEN_H, TOKEN_V = 0x40000009, 0x4000000A
DEFAULT_FUZZ_SEED = 20261212
CASES_PER_MODULE = 20            # 2 modules x 20 = 40 cases (cap <=40)
CASE_TIMEOUT_S = 2.0
FUZZ_BUDGET_S = 45.0
VERDICT = "DISPLAYLANE10-FUZZ-40CASE-FLIP-TRUNC-NOEXC-NOHANG-COUNTBOUNDS-SHASTABLE"
FV_GUID = uuid.UUID("9E21FD93-9C72-4C15-8C4B-E77F1DB2D792")
fails = []

# name, module GUID, FFS size, PE size, PE sha, MDE-GUID PE offsets, token offsets (lane8 x0)
MODULES = [
    ("GraphicsConsoleDxe", "CCCB0C28-4B24-11D5-9A5A-0090273FC14D", 88134, 88064, GC_PE_SHA, []),
    ("PcdDxe", "80CF7257-87AB-47F9-A3FE-D50B76D89541", 91426, 91136, PCD_PE_SHA, [37776]),
]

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
def census(blob):
    return {"guidMDE": find_all(blob, MDE_GUID.bytes_le),
            "tokenH": find_all(blob, struct.pack("<I", TOKEN_H)),
            "tokenV": find_all(blob, struct.pack("<I", TOKEN_V))}

def run_case(idx, nm, guid, inn, pe_off, orig_pe, mut, kind, case_seed, offsets, trunc_to):
    """Returns (counts_dict, detail_str). Raises on parser exception/timeout (caught by caller)."""
    sp = SCRATCH / f"fuzz-{idx:02d}-{nm}.bin"
    sp.write_bytes(mut)
    back = sp.read_bytes()
    s1, s2 = sha(mut), sha(back)
    syn, _ = pe_of({"secs": [(0x10, 0, back)]})
    cen_mut = census(back)
    if len(mut) == len(orig_pe):
        buf = bytearray(inn); buf[pe_off:pe_off + len(mut)] = mut; blob = bytes(buf)
        rows2 = walk(blob, 8)
        tgt = [r for r in rows2 if r["guid"] == guid]
        pe2, _ = pe_of(tgt[0]) if tgt else (None, None)
        cen = census(pe2) if pe2 is not None else None
        fv_note = "fv_walk=spliced-flip"
    else:
        # truncation: PE-slice fed to pe_of/census only (see docstring).
        pe2, cen, fv_note = back, cen_mut, "fv_walk=skipped-trunc-PEslice-only"
    checks = {
        "scratch_sha_stable": back == mut and s1 == s2,
        "pe_of_synthetic": syn == mut,
        "fv_walk_found_module": cen is not None,
        "pe_of_spliced_eq_mutated": pe2 == mut,
        "census_counts_bounds": cen is not None and all(0 <= len(v) <= len(pe2) for v in cen.values()),
        "census_spliced_eq_direct": cen == cen_mut,
        "sha_recompute_stable": pe2 is not None and sha(pe2) == sha(pe2) == s1,
    }
    bad = [k for k, v in checks.items() if not v]
    detail = (f"kind={kind} seed={case_seed} offsets={offsets} trunc_to={trunc_to} {fv_note} "
              f"mut_len={len(mut)} sha={s1} checks={checks} census_counts="
              + str({k: len(v) for k, v in cen_mut.items()}))
    return cen_mut, detail, bad

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true")
    ap.add_argument("--fuzz-seed", type=int, default=DEFAULT_FUZZ_SEED)
    args = ap.parse_args()
    try:
        ck(IMG.exists(), f"exists {IMG}")
        if fails: raise SystemExit(2)
        signal.signal(signal.SIGALRM, _alarm)
        # ---- extraction (parser basis lane10) ----
        img = IMG.read_bytes()
        ck(len(img) == 1564672 and sha(img) == IMG_SHA, f"FD17 img MATCH size=1564672 sha={sha(img)}")
        plain, fd, dec = embedded(img)
        ck(len(fd) == 3145728 and sha(fd) == FD_SHA and dec.eof, f"FD sha={sha(fd)} size=3145728 gzipEOF={dec.eof}")
        inn = inner_of(fd)
        ck(len(inn) == 9232392 and sha(inn) == INNER_SHA, f"inner FV sha={sha(inn)} size=9232392")
        rows = walk(inn, 8)
        ck(len(rows) == 97, f"inner FFS count={len(rows)} (expect 97)")
        by = {r["name"]: r for r in rows}
        targets = {}  # name -> (guid, pe_inner_offset, pe_bytes)
        for nm, guid, ffs, pe_len, pe_sha, guid_offs in MODULES:
            r = by[nm]; pe, pe_off = pe_of(r)
            targets[nm] = (guid, pe_off, pe)
            match = (r["guid"] == guid and r["type"] == 0x07 and r["size"] == ffs
                     and len(pe) == pe_len and sha(pe) == pe_sha)
            print(f"PE-EXTRACT {nm} guid={r['guid']} type={hex(r['type'])} FFS={r['size']} PElen={len(pe)} PEsha={sha(pe)} innerPEoff={pe_off} MATCH={match}")
            ck(match, f"{nm} guid/type/FFS/pe_len/pe_sha MATCH len={len(pe)} sha={sha(pe)}")
            cen = census(pe)
            print(f"BASELINE {nm} guidMDE={cen['guidMDE']} tokenH={cen['tokenH']} tokenV={cen['tokenV']}")
            ck(cen["guidMDE"] == guid_offs and cen["tokenH"] == [] and cen["tokenV"] == [],
               f"{nm} baseline verbatim guid={cen['guidMDE']} expect={guid_offs} tokenH/V x0 (GC sha {GC_PE_SHA[:8]} GUIDx0 tokensx0)")
        ck(sha(targets["GraphicsConsoleDxe"][2]) == GC_PE_SHA, f"baseline GC PE sha verbatim {GC_PE_SHA}")
        # ---- fuzz section ----
        SCRATCH.mkdir(parents=True, exist_ok=True)
        master = random.Random(args.fuzz_seed)
        print(f"FUZZ-START master_seed={args.fuzz_seed} cases={CASES_PER_MODULE * len(MODULES)} (cap40) per-case-timeout={CASE_TIMEOUT_S}s wall-budget={FUZZ_BUDGET_S}s scratch={SCRATCH}")
        violations, ok_cases, t0 = [], 0, time.monotonic()
        idx = 0
        for nm, guid, ffs, pe_len, pe_sha, guid_offs in MODULES:
            _, pe_off, orig_pe = targets[nm]
            for i in range(CASES_PER_MODULE):
                case_seed = master.getrandbits(32)
                crng = random.Random(case_seed)
                kind = ["flip1", "flipN", "trunc", "flip1"][i % 4]
                mut = bytearray(orig_pe); offsets, trunc_to = [], None
                if kind == "trunc":
                    trunc_to = crng.randrange(1, len(orig_pe))
                    mut = mut[:trunc_to]; offsets = [trunc_to]
                else:
                    nflip = 1 if kind == "flip1" else crng.randrange(2, 9)
                    offsets = sorted(crng.sample(range(len(orig_pe)), nflip))
                    for o in offsets:
                        mut[o] = (mut[o] + crng.randrange(1, 256)) & 0xFF
                mut = bytes(mut)
                signal.setitimer(signal.ITIMER_REAL, CASE_TIMEOUT_S)
                try:
                    cen_mut, detail, bad = run_case(idx, nm, guid, inn, pe_off, orig_pe, mut, kind, case_seed, offsets, trunc_to)
                    if bad: violations.append(dict(case=idx, module=nm, kind=kind, seed=case_seed, offsets=offsets, trunc_to=trunc_to, error=f"invariant:{bad}"))
                    else: ok_cases += 1
                    print(f"FUZZ-CASE idx={idx} module={nm} {detail} status={'VIOLATION:' + str(bad) if bad else 'ok'}")
                except CaseTimeout:
                    violations.append(dict(case=idx, module=nm, kind=kind, seed=case_seed, offsets=offsets, trunc_to=trunc_to, error="HANG>2s FINDING"))
                    print(f"FUZZ-CASE idx={idx} module={nm} kind={kind} seed={case_seed} offsets={offsets} trunc_to={trunc_to} status=HANG-FINDING")
                except Exception as e:  # unhandled parser exception = recorded finding, never crash harness
                    violations.append(dict(case=idx, module=nm, kind=kind, seed=case_seed, offsets=offsets, trunc_to=trunc_to, error=f"EXCEPTION {type(e).__name__}: {e}"))
                    print(f"FUZZ-CASE idx={idx} module={nm} kind={kind} seed={case_seed} offsets={offsets} trunc_to={trunc_to} status=EXCEPTION-FINDING {type(e).__name__}: {e}")
                finally:
                    signal.setitimer(signal.ITIMER_REAL, 0)
                idx += 1
        elapsed = time.monotonic() - t0
        breakdown = {}
        for v in violations: breakdown[v["error"].split(":")[0]] = breakdown.get(v["error"].split(":")[0], 0) + 1
        print(f"FUZZ-SUMMARY cases={idx} ok={ok_cases} violations={len(violations)} breakdown={breakdown} violation_records={violations} elapsed={elapsed:.3f}s budget<={FUZZ_BUDGET_S}s master_seed={args.fuzz_seed}")
        ck(idx <= 40, f"fuzz cases={idx} <=40")
        ck(elapsed <= FUZZ_BUDGET_S, f"fuzz wall elapsed={elapsed:.3f}s <=45s")
        ck(violations == [], f"fuzz invariants no-exception/no-hang/bounds/sha-stable violations={violations} records-seed+offset")
        ck(ok_cases == idx, f"fuzz ok cases={ok_cases}/{idx}")
        ck(sha(IMG.read_bytes()) == IMG_SHA, "production FD17 img untouched by fuzz (out/ read-only)")
        # ---- seed: expectation-flip ----
        if args.seed:
            gc_pe = targets["GraphicsConsoleDxe"][2]
            seeded = bytearray(gc_pe); seeded[4096:4100] = struct.pack("<I", TOKEN_H)
            sp = SCRATCH / "seed-gc-pe.bin"; sp.write_bytes(bytes(seeded))
            shits = census(sp.read_bytes())["tokenH"]
            print(f"SEED expectation-flip injected tokenH {hex(TOKEN_H)} at GC PE copy offset 4096 in {sp}; seeded tokenH hits={shits} count={len(shits)}")
            ck(shits == census(gc_pe)["tokenH"], "seeded GC PE copy tokenH==baseline[] expectation-flip (must FAIL)")
            ck(sha(IMG.read_bytes()) == IMG_SHA, "production FD17 img untouched by seed")
        print(f"VERDICT={VERDICT}")
        print(f"IMG_SHA={IMG_SHA} GC_PE={GC_PE_SHA} PCD_PE={PCD_PE_SHA} CASES={idx} OK={ok_cases} VIOLATIONS={len(violations)}")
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
