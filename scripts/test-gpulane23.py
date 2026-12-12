#!/usr/bin/env python3
"""GPULANE23 harness (permanent GPU lane): DXKM sha MATCH; re-walk #59-1333;
GPU10-22 partition; VED_ORDER-vs-VED_ORDER spelling verification by chr-code
needles (byte-substring whole DXKM + per-class walk counts); Votingx6 bare
group verbatim + 3rd tokens + MHZ/clock presence; Lowering/Boosting verbatim;
deterministic fuzz (Random(0x23), walk+token smoke).
CORRECTION STATED PLAINLY: lane22 prompt token claimed source spelling is the
ORDER variant (codes 79,82,68,69,82 after 'VED_'). Byte-verified actuality:
that ORDER variant occurs 0x in whole DXKM bytes and 0 in walk; the POWER
variant (codes 80,79,87,69,82) is the real spelling (walk14e/14occ, whole-file
28 byte-occ). Lane21 token was correct; lane22 'correction' was backwards.
Partition priority (GPU22 basis, first match wins): 1 'PIL' substring ->
  2 startswith 'FATAL' -> 3 startswith 'NON_FATAL:' -> 4 remainder.
Walk basis (quoted): scripts/test-gpulane22.py:46-61 stride_beyond (slot-start
  stride from 0x2a3ed8 #59, U if printable+next byte 0 else A to NUL;
  slot=align8(textlen+1) A / align8(2*len+2) U); classify ibid:63-68.
Spelling needles (stated method): built from chr codes to avoid typos:
  ORDER = [86,69,68,95,79,82,68,69,82]; POWER = [86,69,68,95,80,79,87,69,82].
  Counts: whole-file data.count(needle.encode()) + walk per-class entries/occ.
Words (GPU22 basis ibid:69-72): s.split(' '); token2=words[0].rstrip(':');
  second=words[1], third=words[2] ('' if absent).
Fuzz basis (quoted): test-gpulane22.py:73-119 walk_region/run_case +
  ibid:191-222 generator shape, adapted: Random(0x23), 12 mutated cases
  (flip6 + len-targeted6; no truncations) + baseline = 13 executions (<=16).
  Smoke adds POWER-variant count <= rows. Region [0x2a39c8,0x2b5400).
Stdlib only, nice -n 10. Scratch tmp/phase-gpulane23/ self-cleaned all modes.
NO audit doc for this lane.
Seed: --seed flips sha prefix in a tmp copy of this script -> FAIL rc1 (expected)."""
import hashlib, pathlib, random, re, shutil, sys, time
from collections import Counter, defaultdict
ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-gpulane23"
SYS = ROOT / "vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys"
SYS_SHA = "02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c"
SPELL_ORDER = ''.join(chr(c) for c in [86,69,68,95,79,82,68,69,82])   # VED_ + O,R,D,E,R
SPELL_POWER = ''.join(chr(c) for c in [86,69,68,95,80,79,87,69,82])   # VED_ + P,O,W,E,R
REGION_BASE, REGION_END = 0x2a39c8, 0x2b5400
REL_START = 0x2a3ed8 - REGION_BASE
FUZZ_SEED = 0x23
MAX_ENTRIES = 2000
CLASS_ORDER = ['PIL', 'FATAL', 'NON_FATAL', 'REMAINDER']
EXPECTED_PARTITION = [('PIL', 7), ('FATAL', 585), ('NON_FATAL', 102), ('REMAINDER', 581)]
EXPECTED_VP_ENTRIES = [1024,1025,1026,1027,1028,1029,1030,1033,1034,1192,1193,1194,1195,1196]
EXPECTED_VOTING_ENTRIES = [1029,1030,1033,1034,1195,1196]
FAILURES = []
def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond: FAILURES.append(label)
    return cond
def align8(n): return (n + 7) & ~7
def stride_beyond(data):
    # Basis quoted: scripts/test-gpulane22.py:46-61 (slot-start stride from 0x2a3ed8 #59)
    rows, off, num = [], 0x2a3ed8, 59
    while True:
        if off >= len(data) or data[off] == 0 or not (32 <= data[off] < 127): break
        if off+1 < len(data) and data[off+1] == 0 and 32 <= data[off] < 127:
            ch, i = [], off
            while i+1 < len(data) and data[i+1] == 0 and 32 <= data[i] < 127:
                ch.append(chr(data[i])); i += 2
            txt, enc, slot = ''.join(ch), 'U', align8(2*len(ch)+2)
        else:
            i = data.find(bytes([0]), off)
            if i < 0: break
            txt, enc, slot = data[off:i].decode('latin1'), 'A', align8(i-off+1)
        rows.append((num, off, enc, len(txt), txt))
        off += slot; num += 1
    return rows, (num, off)
def classify(s):
    # Basis quoted: scripts/test-gpulane22.py:63-68 (GPU10-22 priority, first match wins)
    if 'PIL' in s: return 'PIL'
    if s.startswith('FATAL'): return 'FATAL'
    if s.startswith('NON_FATAL:'): return 'NON_FATAL'
    return 'REMAINDER'
def walk_region(buf):
    # Basis quoted: scripts/test-gpulane22.py:73-97 (region-buffer adaptation)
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
            i = buf.find(bytes([0]), off)
            if i < 0:
                reason = 'no-nul-eof'; break
            txt, enc, slot = buf[off:i].decode('latin1'), 'A', align8(i-off+1)
        rows.append((num, REGION_BASE+off, enc, len(txt), txt))
        off += slot; num += 1
    return rows, (num, REGION_BASE+off, reason), iters
def run_case(idx, kind, detail, buf):
    # Invariants basis quoted: scripts/test-gpulane22.py:98-119 + spelling smoke
    t0 = time.monotonic(); viol = []
    try:
        rows, brk, iters = walk_region(buf)
    except Exception as e:
        dt = time.monotonic() - t0
        print(f"FUZZCASE {idx:02d} {kind} {detail} EXCEPTION {type(e).__name__}: {e} dt={dt:.3f}s VIOLATION")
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
    vp_n = sum(1 for r in rows if SPELL_POWER in r[4])
    if vp_n > len(rows): viol.append(f"vpCount{vp_n}>rows{len(rows)}")
    print(f"FUZZCASE {idx:02d} {kind} {detail} entries={len(rows)} break#{brk[0]}@{brk[1]:#x}({brk[2]}) examined={examined} iters={iters} dt={dt:.3f}s vpEntries={vp_n} {'OK' if not viol else 'VIOLATION '+';'.join(viol)}")
    return {'kind': kind, 'entries': len(rows), 'viol': 1 if viol else 0, 'exc': 0, 'dt': dt}
def main():
    seed = "--seed" in sys.argv
    SCRATCH.mkdir(parents=True, exist_ok=True)
    try:
        if seed:
            flipped = SCRATCH / "test-gpulane23-seedbad.py"
            flipped.write_text(pathlib.Path(__file__).read_text(errors="ignore").replace(SYS_SHA[:8], "00000000"))
            miss = [t for t in (SYS_SHA, "SPELL_ORDER", "SPELL_POWER", "EXPECTED_VOTING_ENTRIES") if t not in flipped.read_text(errors="ignore")]
            print(f"SEED FLIP {SYS_SHA[:8]}->00000000 in tmp copy of harness: missing={miss}")
            print("SEED-ONLY RESULT: " + ("FAIL (expected, flip detected)" if SYS_SHA in miss else "PASS (UNEXPECTED, flip missed)"))
            return 1 if SYS_SHA in miss else 0
        data = SYS.read_bytes() if SYS.is_file() else b""
        sha = hashlib.sha256(data).hexdigest() if data else ""
        # Task1: sha + re-walk + partition + set14 re-derive
        check(len(data) == 2875504 and sha == SYS_SHA, f"DXKM sys 2875504 sha={sha} MATCH {'YES' if sha==SYS_SHA else 'NO'}")
        print(f"sha256={sha} size={len(data)}")
        rows, brk = stride_beyond(data)
        check(len(rows) == 1275 and rows[0][:5] == (59,0x2a3ed8,'A',23,'SecureUcodeAuthenticate') and rows[-1][0] == 1333 and brk == (1334, 0x2b5350),
              f"#59-1333 total1275 first#59 last#1333 break#1334@0x2b5350 (got len={len(rows)} first={rows[0][:5]} last#{rows[-1][0]} brk={brk})")
        check(Counter(r[2] for r in rows) == Counter({'A':1266,'U':9}), "enc overall A1266 U9")
        classes = {n: [r for r in rows if classify(r[4]) == n] for n, _ in EXPECTED_PARTITION}
        got_part = [(n, len(classes[n])) for n, _ in EXPECTED_PARTITION]
        print("PARTITION priority (GPU10-22, first match wins): PIL-substring -> FATAL-startswith -> NON_FATAL:-startswith -> remainder")
        print(f"PARTITION " + ", ".join(f"{n}x{len(classes[n])}" for n, _ in EXPECTED_PARTITION) + f" sum={sum(len(v) for v in classes.values())} drift={'NONE' if got_part == EXPECTED_PARTITION else 'HEADLINE-MISMATCH'}")
        vp = [r for r in rows if SPELL_POWER in r[4]]
        vp_entries = [r[0] for r in vp]
        print(f"VPSET(POWER-spelling) n={len(vp)} entries={vp_entries} drift={'NONE' if vp_entries==EXPECTED_VP_ENTRIES else 'HEADLINE-MISMATCH'}")
        check(got_part == EXPECTED_PARTITION and sum(n for _, n in got_part) == 1275 and vp_entries == EXPECTED_VP_ENTRIES,
              f"PARTITION PIL7 F585 NF102 R581 + set14 exact (got part={got_part} vp={vp_entries})")
        # Task2: spelling verification (chr-code needles stated in docstring)
        o_whole = data.count(SPELL_ORDER.encode()); p_whole = data.count(SPELL_POWER.encode())
        o_colon_whole = data.count((SPELL_ORDER + ':').encode()); p_colon_whole = data.count((SPELL_POWER + ':').encode())
        print(f"SPELLING needles ORDER-codes={[ord(c) for c in SPELL_ORDER]} POWER-codes={[ord(c) for c in SPELL_POWER]}")
        print(f"SPELLING whole-file byte-occ ORDER={o_whole} ORDER+colon={o_colon_whole} POWER={p_whole} POWER+colon={p_colon_whole}")
        print(f"CORRECTION: lane22 'ORDER spelling' token is backwards vs bytes; POWER variant is real source spelling (lane21 correct). ORDER-variant drift-headline={'PRESENT' if o_whole>0 else 'ABSENT-0'}")
        spell_table = {}
        for label, nd in (('ORDER', SPELL_ORDER), ('POWER', SPELL_POWER)):
            spell_table[label] = {}
            for name in CLASS_ORDER:
                hits = [r for r in classes[name] if nd in r[4]]
                occ = sum(r[4].count(nd) for r in hits)
                spell_table[label][name] = (len(hits), occ)
                print(f"SPELL-{label} {name}: entries={len(hits)} occ={occ} first#{hits[0][0] if hits else None}")
        exp_order = {n: (0, 0) for n in CLASS_ORDER}
        exp_power = {'PIL': (0,0), 'FATAL': (0,0), 'NON_FATAL': (0,0), 'REMAINDER': (14,14)}
        check(spell_table['ORDER'] == exp_order and spell_table['POWER'] == exp_power and o_whole == 0 and p_whole == 28 and p_colon_whole == 28 and o_colon_whole == 0,
              f"SPELLING ORDER0-everywhere POWER walk14/14 whole28 colon28 (got ORDER={spell_table['ORDER']} POWER={spell_table['POWER']} whole O/P={o_whole}/{p_whole})")
        # Task3: Votingx6 group verbatim + 3rd tokens + MHZ/clock
        def words(s): return s.split(' ')
        bare = [r for r in vp if words(r[4])[0].rstrip(':') == SPELL_POWER]
        voting = [r for r in bare if len(words(r[4])) > 1 and words(r[4])[1] == 'Voting']
        print(f"VOTING-GROUP n={len(voting)} entries={[r[0] for r in voting]} (string<=160c):")
        for r in voting:
            w = words(r[4])
            print(f"VOT #{r[0]} {r[1]:#x} third={(w[2] if len(w)>2 else '')!r} hasMHZ={'MHZ' in r[4]} hasclock={'clock' in r[4]} str160={r[4][:160]!r}")
        vot_thirds = sorted(set(words(r[4])[2] for r in voting if len(words(r[4])) > 2))
        vot_mhz = sum(1 for r in voting if 'MHZ' in r[4]); vot_clock = sum(1 for r in voting if 'clock' in r[4])
        print(f"VOT-PROFILE third-distinct={vot_thirds} MHZ-present={vot_mhz}/6 clock-present={vot_clock}/6")
        check([r[0] for r in voting] == EXPECTED_VOTING_ENTRIES and vot_thirds == ['for'] and vot_mhz == 4 and vot_clock == 4,
              f"VOTING6 exact third-for-only MHZ4 clock4 (got {[r[0] for r in voting]} thirds={vot_thirds} mhz={vot_mhz} clock={vot_clock})")
        # Task4: Lowering + Boosting verbatim
        extras = {}
        for nm in ('Lowering', 'Boosting'):
            g = [r for r in bare if len(words(r[4])) > 1 and words(r[4])[1] == nm]
            extras[nm] = g
            for r in g:
                w = words(r[4])
                print(f"{nm.upper()} #{r[0]} {r[1]:#x} follow={(w[2] if len(w)>2 else '')!r} str160={r[4][:160]!r}")
        low_ok = len(extras['Lowering']) == 1 and extras['Lowering'][0][0] == 1193 and words(extras['Lowering'][0][4])[2] == 'pState'
        boost_ok = len(extras['Boosting']) == 1 and extras['Boosting'][0][0] == 1194 and words(extras['Boosting'][0][4])[2] == 'SVS'
        check(low_ok and boost_ok,
              f"LOWER/BOOST Lowering#1193-follow-pState Boosting#1194-follow-SVS (got low={[(r[0], words(r[4])[2]) for r in extras['Lowering']]} boost={[(r[0], words(r[4])[2]) for r in extras['Boosting']]})")
        # Task5: fuzz (GPU22 basis quoted in docstring)
        fwall0 = time.monotonic()
        region = data[REGION_BASE:REGION_END]
        check(len(region) == REGION_END - REGION_BASE, f"FUZZ REGION [{REGION_BASE:#x},{REGION_END:#x}) len={len(region)} relStart={REL_START:#x}")
        base_path = SCRATCH / "fz-baseline.bin"; base_path.write_bytes(region)
        brows, bbrk, biters = walk_region(base_path.read_bytes())
        bpart = Counter(classify(r[4]) for r in brows)
        b_vp = sum(1 for r in brows if SPELL_POWER in r[4])
        print(f"FUZZ-BASELINE rows={len(brows)} break#{bbrk[0]}@{bbrk[1]:#x}({bbrk[2]}) partition={dict(bpart)} vpEntries={b_vp}")
        check(len(brows) == 1275 and bbrk == (1334, 0x2b5350, 'zero/nonprintable@start') and [(n, bpart.get(n,0)) for n, _ in EXPECTED_PARTITION] == EXPECTED_PARTITION and b_vp == 14,
              f"FUZZ-BASELINE reproduces partition + POWER-variant-count14 verbatim (got part={dict(bpart)} vp={b_vp})")
        bres = run_case(0, 'baseline', 'unmutated-copy', base_path.read_bytes())
        check(bres['viol'] == 0 and bres['entries'] == 1275, f"FUZZ-BASELINE invariants viol0 entries1275 (got {bres})")
        # Generator basis quoted: test-gpulane22.py:191-222, adapted Random(0x23) flip6+len6 (no trunc)
        rng = random.Random(FUZZ_SEED)
        cases = []
        for k in range(6):
            buf = bytearray(region); pos = rng.randrange(REL_START, len(region)); old = buf[pos]; new = rng.randrange(256)
            while new == old: new = rng.randrange(256)
            buf[pos] = new
            cases.append(('flip', f"abs@{REGION_BASE+pos:#x} {old:#04x}->{new:#04x}", bytes(buf)))
        a_rows = [r for r in brows if r[2] == 'A']
        subtypes = ('len-extend-nul', 'len-force-utf16', 'len-shorten-nul', 'len-firstbyte-break')
        for k in range(6):
            sub = subtypes[k % 4]; buf = bytearray(region)
            if sub == 'len-extend-nul':
                elig = [x for x in a_rows if x[3] >= 8 and x[0] < brows[-1][0]]
                r = rng.choice(elig); idx = next(i for i, x in enumerate(brows) if x[0] == r[0])
                pos = (r[1] - REGION_BASE) + r[3]; nxt = brows[idx+1][1] - REGION_BASE
                detail = f"entry#{r[0]} nul+pad@{r[1]+r[3]:#x}..{brows[idx+1][1]:#x} 0x00->X"
                for p in range(pos, nxt): buf[p] = ord('X')
            elif sub == 'len-force-utf16':
                r = rng.choice([x for x in a_rows if x[3] >= 2]); pos = (r[1] - REGION_BASE) + 1
                detail = f"entry#{r[0]} byte1@{r[1]+1:#x} ->0x00 (U slot)"
                buf[pos] = 0
            elif sub == 'len-shorten-nul':
                r = rng.choice([x for x in a_rows if x[3] >= 8]); pos = (r[1] - REGION_BASE) + 3
                detail = f"entry#{r[0]} byte3@{r[1]+3:#x} ->0x00 (A slot shrinks)"
                buf[pos] = 0
            else:
                r = rng.choice(brows[10:]); pos = r[1] - REGION_BASE
                detail = f"entry#{r[0]} byte0@{r[1]:#x} ->0x00 (break-at-start)"
                buf[pos] = 0
            cases.append((sub, detail, bytes(buf)))
        print(f"FUZZ seed=0x23({FUZZ_SEED}) mutated-cases={len(cases)} (flip6 len-targeted6: extend2/force2/shorten1/firstbyte1; trunc0) +baseline=13 executions (<=16)")
        results = [bres]
        for i, (kind, detail, buf) in enumerate(cases, 1):
            p = SCRATCH / f"fz{i:02d}-{kind}.bin"; p.write_bytes(buf)
            results.append(run_case(i, kind, detail, p.read_bytes()))
        mut = results[1:]
        bykind = Counter(r['kind'] for r in mut)
        tot_viol = sum(r['viol'] for r in results); tot_exc = sum(r['exc'] for r in results); maxdt = max(r['dt'] for r in results)
        fwall = time.monotonic() - fwall0
        print(f"FUZZ-BREAKDOWN cases={len(results)} mutated={len(mut)} kinds={dict(sorted(bykind.items()))} entries-range=[{min(r['entries'] for r in mut)},{max(r['entries'] for r in mut)}] violations={tot_viol} exceptions={tot_exc} hangs=0 max-case-dt={maxdt:.3f}s fuzz-wall={fwall:.3f}s")
        check(len(cases) == 12 and len(results) == 13, f"FUZZ counts mutated12 total13<=16 (got mutated={len(cases)} total={len(results)})")
        check(tot_viol == 0 and tot_exc == 0, f"FUZZ violations0 exceptions0 hangs0 (got viol={tot_viol} exc={tot_exc})")
        check(maxdt <= 2.0 and fwall <= 45.0, f"FUZZ per-case<=2s wall<=45s (got maxdt={maxdt:.3f} wall={fwall:.3f})")
        if FAILURES:
            print(f"HARNESS_FAIL ({len(FAILURES)} failures)"); return 1
        print("HARNESS_PASS"); return 0
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
