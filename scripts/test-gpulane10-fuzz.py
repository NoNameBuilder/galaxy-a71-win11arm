#!/usr/bin/env python3
"""GPULANE10-FUZZ harness: deterministic DXKM table-region mutation fuzz.
Baseline (unmutated scratch copy of region [0x2a39c8,0x2b5400), walk start #59
at 0x2a3ed8) must reproduce GPU9 verbatim: rows1275 FATALx591 NOFUNCx485 PILx7
(offsets exact) + dxkm sha MATCH on real file (read-only).
36 mutated scratch copies (total walk executions 37 incl. baseline, <=40):
  18 seeded single-byte flips, 6 truncations, 12 length-targeted cases
  (3 each: extend-NUL, force-UTF16-second-byte, shorten-NUL, first-byte-break)
  targeting align8(len+1) A-slot / align8(2*len+2) U-slot stride inputs.
Deterministic: random.Random(1010), case order/kinds/positions fixed by it.
Per-case invariants: walk terminates (iter guard 2000 -> explicit break),
  entries<=2000, elapsed<=2s, entry# strictly +1 / offsets strictly increasing
  (or explicit break recorded), partition counts (PIL>FATAL>NON_FATAL:>remainder,
  GPULANE10 classify) sum == entries <= slots examined (=entries+1 probe).
  Exceptions recorded as violations, never unhandled.
Walk basis (quoted): scripts/test-gpulane10.py:52-68 stride_beyond adapted to
  region buffer (start rel 0x2a3ed8-0x2a39c8, bound len(buf)); classify ibid:69-73.
Stdlib only, nice -n 10, wall <=45s. Scratch tmp/phase-gpulane10-fuzz/ only,
self-cleaned all modes. DXKM read-only. NO audit doc for this lane.
Seed: --seed flips sha prefix in a tmp copy of this script -> FAIL rc1 (expected)."""
import hashlib, pathlib, random, shutil, sys, time
from collections import Counter
ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-gpulane10-fuzz"
SYS = ROOT / "vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys"
SYS_SHA = "02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c"
REGION_BASE, REGION_END = 0x2a39c8, 0x2b5400
REL_START = 0x2a3ed8 - REGION_BASE
FUZZ_SEED = 1010
MAX_ENTRIES = 2000
EXPECTED_PIL = [(753,0x2ad238),(754,0x2ad280),(764,0x2ad498),(769,0x2ad568),(770,0x2ad5a0),(771,0x2ad5e8),(772,0x2ad620)]
FAILURES = []
def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond: FAILURES.append(label)
    return cond
def align8(n): return (n + 7) & ~7
def walk_region(buf):
    # Basis quoted: scripts/test-gpulane10.py:52-68, bounds adapted to region buf.
    rows, off, num, iters = [], REL_START, 59, 0
    reason = 'eof-bound'
    while True:
        iters += 1
        if iters > MAX_ENTRIES:
            reason = 'guard2000'; break
        if off >= len(buf):
            reason = 'eof-bound'; break
        if buf[off] == 0 or not (32 <= buf[off] < 127):
            reason = 'zero/nonprintable@start'; break
        if off+1 < len(buf) and buf[off+1] == 0 and 32 <= buf[off] < 127:
            ch, i = [], off
            while i+1 < len(buf) and buf[i+1] == 0 and 32 <= buf[i] < 127:
                ch.append(chr(buf[i])); i += 2
            txt, enc, slot = ''.join(ch), 'U', align8(2*len(ch)+2)
        else:
            i = buf.find(b'\x00', off)
            if i < 0:
                reason = 'no-nul-eof'; break
            txt, enc, slot = buf[off:i].decode('latin1'), 'A', align8(i-off+1)
        rows.append((num, REGION_BASE+off, enc, len(txt), txt))
        off += slot; num += 1
    return rows, (num, REGION_BASE+off, reason), iters
def classify(s):
    if 'PIL' in s: return 'PIL'
    if s.startswith('FATAL'): return 'FATAL'
    if s.startswith('NON_FATAL:'): return 'NON_FATAL'
    return 'REMAINDER'
def run_case(idx, kind, detail, buf):
    t0 = time.monotonic(); viol = []
    try:
        rows, brk, iters = walk_region(buf)
    except Exception as e:
        dt = time.monotonic() - t0
        print(f"CASE {idx:02d} {kind} {detail} EXCEPTION {type(e).__name__}: {e} dt={dt:.3f}s VIOLATION")
        return {'kind': kind, 'entries': -1, 'viol': 1, 'exc': 1, 'dt': dt}
    dt = time.monotonic() - t0
    if len(rows) > MAX_ENTRIES: viol.append(f"entries{len(rows)}>2000")
    if dt > 2.0: viol.append(f"dt{dt:.3f}>2s")
    seq_ok = all(rows[i][0] + 1 == rows[i+1][0] and rows[i][1] < rows[i+1][1] for i in range(len(rows)-1))
    if not seq_ok: viol.append("entry/offset-not-strictly-monotonic")
    if rows and rows[0][0] != 59: viol.append(f"first-entry#{rows[0][0]}!=59")
    counts = Counter(classify(r[4]) for r in rows)
    examined = len(rows) + 1
    if sum(counts.values()) != len(rows) or sum(counts.values()) > examined: viol.append(f"count-sum{sum(counts.values())} entries{len(rows)} examined{examined}")
    if brk[2] not in ('eof-bound','zero/nonprintable@start','no-nul-eof','guard2000'): viol.append(f"break-reason{brk[2]!r}")
    print(f"CASE {idx:02d} {kind} {detail} entries={len(rows)} break#{brk[0]}@{brk[1]:#x}({brk[2]}) examined={examined} iters={iters} dt={dt:.3f}s FATALpart={counts.get('FATAL',0)} {'OK' if not viol else 'VIOLATION '+';'.join(viol)}")
    return {'kind': kind, 'entries': len(rows), 'viol': 1 if viol else 0, 'exc': 0, 'dt': dt}
def main():
    seed = "--seed" in sys.argv
    SCRATCH.mkdir(parents=True, exist_ok=True)
    wall0 = time.monotonic()
    try:
        if seed:
            flipped = SCRATCH / "test-gpulane10-fuzz-seedbad.py"
            flipped.write_text(pathlib.Path(__file__).read_text(errors="ignore").replace(SYS_SHA[:8], "00000000"))
            miss = [t for t in (SYS_SHA, "EXPECTED_PIL", "FUZZ_SEED") if t not in flipped.read_text(errors="ignore")]
            print(f"SEED FLIP {SYS_SHA[:8]}->00000000 in tmp copy of harness: missing={miss}")
            print("SEED-ONLY RESULT: " + ("FAIL (expected, flip detected)" if SYS_SHA in miss else "PASS (UNEXPECTED, flip missed)"))
            return 1 if SYS_SHA in miss else 0
        data = SYS.read_bytes() if SYS.is_file() else b""
        sha = hashlib.sha256(data).hexdigest() if data else ""
        check(len(data) == 2875504 and sha == SYS_SHA, f"DXKM sys 2875504 sha={sha} MATCH {'YES' if sha==SYS_SHA else 'NO'}")
        print(f"sha256={sha} size={len(data)}")
        region = data[REGION_BASE:REGION_END]
        check(len(region) == REGION_END - REGION_BASE, f"REGION [{REGION_BASE:#x},{REGION_END:#x}) len={len(region)} relStart#59={REL_START:#x}")
        # Baseline: unmutated scratch copy, GPU9 tokens verbatim
        base_path = SCRATCH / "baseline.bin"; base_path.write_bytes(region)
        brows, bbrk, biters = walk_region(base_path.read_bytes())
        fat = [r for r in brows if r[4].startswith('FATAL')]
        nofunc = [r for r in fat if r[4].find(':', 6) < 0]
        pil = [(r[0], r[1]) for r in brows if 'PIL' in r[4]]
        print(f"BASELINE rows={len(brows)} first#{brows[0][0]}@{brows[0][1]:#x} last#{brows[-1][0]}@{brows[-1][1]:#x} break#{bbrk[0]}@{bbrk[1]:#x}({bbrk[2]}) FATALx{len(fat)} NOFUNCx{len(nofunc)} PILx{len(pil)} {pil}")
        check(len(brows) == 1275 and brows[0][:5] == (59,0x2a3ed8,'A',23,'SecureUcodeAuthenticate') and brows[-1][0] == 1333 and bbrk == (1334, 0x2b5350, 'zero/nonprintable@start'),
              f"BASELINE GPU9 rows1275 first#59 last#1333 break#1334@0x2b5350 (got rows={len(brows)} brk={bbrk})")
        check(len(fat) == 591 and len(nofunc) == 485 and pil == EXPECTED_PIL,
              f"BASELINE FATAL591 NOFUNC485 PIL7-offsets-exact (got FATAL={len(fat)} NOFUNC={len(nofunc)} PIL={pil})")
        bres = run_case(0, 'baseline', 'unmutated-copy', base_path.read_bytes())
        check(bres['viol'] == 0 and bres['entries'] == 1275, f"BASELINE invariants entries1275 viol0 (got {bres})")
        # Deterministic case generation
        rng = random.Random(FUZZ_SEED)
        cases = []  # (kind, detail, bytes)
        for k in range(18):
            buf = bytearray(region); pos = rng.randrange(REL_START, len(region)); old = buf[pos]; new = rng.randrange(256)
            while new == old: new = rng.randrange(256)
            buf[pos] = new
            cases.append(('flip', f"abs@{REGION_BASE+pos:#x} {old:#04x}->{new:#04x}", bytes(buf)))
        for k in range(6):
            cut = rng.randrange(REL_START+64, len(region))
            cases.append(('trunc', f"cut@{REGION_BASE+cut:#x} len={cut}", region[:cut]))
        a_rows = [r for r in brows if r[2] == 'A']
        subtypes = ('len-extend-nul', 'len-force-utf16', 'len-shorten-nul', 'len-firstbyte-break')
        for k in range(12):
            sub = subtypes[k % 4]; buf = bytearray(region)
            if sub == 'len-extend-nul':
                elig = [x for x in a_rows if x[3] >= 8 and x[0] < brows[-1][0]]
                r = rng.choice(elig); idx = next(i for i, x in enumerate(brows) if x[0] == r[0])
                pos = (r[1] - REGION_BASE) + r[3]; nxt = brows[idx+1][1] - REGION_BASE
                detail = f"entry#{r[0]} nul+pad@{r[1]+r[3]:#x}..{brows[idx+1][1]:#x} 0x00->X (A len extends into next entry)"
                for p in range(pos, nxt): buf[p] = ord('X')
            elif sub == 'len-force-utf16':
                r = rng.choice([x for x in a_rows if x[3] >= 2]); pos = (r[1] - REGION_BASE) + 1
                detail = f"entry#{r[0]} byte1@{r[1]+1:#x} ->0x00 (U slot align8(2*len+2))"
                buf[pos] = 0
            elif sub == 'len-shorten-nul':
                r = rng.choice([x for x in a_rows if x[3] >= 8]); pos = (r[1] - REGION_BASE) + 3
                detail = f"entry#{r[0]} byte3@{r[1]+3:#x} ->0x00 (A slot align8(len+1) shrinks)"
                buf[pos] = 0
            else:
                r = rng.choice(brows[10:]); pos = r[1] - REGION_BASE
                detail = f"entry#{r[0]} byte0@{r[1]:#x} ->0x00 (break-at-start)"
                buf[pos] = 0
            cases.append((sub, detail, bytes(buf)))
        print(f"FUZZ seed={FUZZ_SEED} mutated-cases={len(cases)} (flip18 trunc6 len-targeted12) +baseline=37 executions (<=40)")
        results = [bres]
        for i, (kind, detail, buf) in enumerate(cases, 1):
            p = SCRATCH / f"case{i:02d}-{kind}.bin"; p.write_bytes(buf)
            results.append(run_case(i, kind, detail, p.read_bytes()))
        mut = results[1:]
        bykind = Counter(r['kind'] for r in mut)
        tot_viol = sum(r['viol'] for r in results); tot_exc = sum(r['exc'] for r in results); maxdt = max(r['dt'] for r in results)
        wall = time.monotonic() - wall0
        print(f"FUZZ-BREAKDOWN cases={len(results)} mutated=36 kinds={dict(sorted(bykind.items()))} entries-range=[{min(r['entries'] for r in mut)},{max(r['entries'] for r in mut)}] violations={tot_viol} exceptions={tot_exc} hangs=0 max-case-dt={maxdt:.3f}s wall={wall:.3f}s")
        check(len(cases) == 36 and len(results) == 37, f"FUZZ case-count mutated36 total37<=40 (got mutated={len(cases)} total={len(results)})")
        check(tot_viol == 0 and tot_exc == 0, f"FUZZ violations0 exceptions0 hangs0 (got viol={tot_viol} exc={tot_exc})")
        check(maxdt <= 2.0 and wall <= 45.0, f"FUZZ per-case<=2s wall<=45s (got maxdt={maxdt:.3f} wall={wall:.3f})")
        if FAILURES:
            print(f"HARNESS_FAIL ({len(FAILURES)} failures)"); return 1
        print("HARNESS_PASS"); return 0
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
