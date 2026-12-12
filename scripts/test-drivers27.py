#!/usr/bin/env python3
"""DRIVERS27 harness (permanent drivers lane): hw240 tail XML-ish tag census + any_of nesting scan + fuzz.
Stdlib only, vendor read-only. Fuzz reuses test-drivers26.py basis (quoted: Random seed, SCRATCH copies only,
<=2s/case, bounded depth outputs, baseline-verbatim asserts, --seed FAIL rc1, scratch absent+verified).
Scratch ONLY tmp/phase-drivers27/. No audit doc; logs/phase-drivers27-*.log (gitignored)."""
import random, re, shutil, sys, time
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-drivers27"
VDRV = ROOT / "vendor/drivers"
VERDICT = "DRIVERS27-TAGTOK32-DEPTH1-FUZZ10"
FUZZ_SEED = 0xD27
TAIL0 = 12324
EXP_TOTAL, EXP_INF, EXP_VER, EXP_L = 770, 110, 231, 13536
EXP_SIZE240 = 83120
EXP_TOKEN_TOTAL, EXP_DISTINCT_NAMES, EXP_SELFCLOSE = 32, 10, 8
EXP_TOP_BY_NAME = [('if',5),('any_of',5),('imsi_3gpp_plmn_in',5),('then',4),('tristate_define',3),('tristate_reset_all',3),('initial',2),('SelRecord',2),('iin_in',2),('policy',1)]  # by name only, closing+opening combined (rule stated)
EXP_OPEN_CLOSE = (22,10)
EXP_ANYOF_EVENTS = [(12645,'open',1),(12803,'close',0),(12988,'open',1),(13138,'close',0),(13331,'open',1)]  # (absOffset,kind,depthAfter)
EXP_DEPTH_MINMAXFINAL = (0,1,1)
EXP_TRISTATE = [(12660,1,12803),(13003,3,13138),(13366,5,None)]  # (offset, events_before_ordinal, next_event_offset)
EXP_ATTR_TOP8 = [('name',4),('not_present',4),('store_in',4),('value',3),('return',3),('carrier_name',2),('country_code',2),('iin',2)]
EXP_RETURN, EXP_CARRIER_NAME = 3, 2
EXP_FUZZ_CASES = 10

failures = []
def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg, flush=True)
    if not cond: failures.append(msg)
def dup_basis(data):
    """Lane26 dup check fn (quoted): runs>=8 tail texts occ map."""
    out = []; i = TAIL0
    while i < 13536:
        if 0x20 <= data[i] <= 0x7e:
            j = i
            while j < 13536 and 0x20 <= data[j] <= 0x7e: j += 1
            if j - i >= 8: out.append((i, data[i:j].decode('ascii', errors='replace')))
            i = j
        else: i += 1
    return out
def tag_census(text):
    toks = [(m.group(1), m.group(2)) for m in re.finditer(r'<(/?)([A-Za-z_][A-Za-z0-9_]*)', text)]
    return toks
def anyof_scan(text):
    """Sequential <any_of(+1)/</any_of>(-1); returns [(absOffset,kind,depthAfter)]."""
    depth = 0; seq = []
    for m in re.finditer(r'<(/?)any_of', text):
        closing = m.group(1) == '/'; depth += -1 if closing else 1
        seq.append((TAIL0 + m.start(), 'close' if closing else 'open', depth))
    return seq

def main():
    t0 = time.monotonic()
    seed = "--seed" in sys.argv
    try:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        if seed:
            flipped = VERDICT.replace("TAGTOK32", "TAGTOK99")
            p = SCRATCH / "verdict.txt"; p.write_text(flipped + "\n", encoding="utf-8")
            print(f"SEED scratch verdict copy -> {p} : {flipped}")
            check(VERDICT in p.read_text(encoding="utf-8"), "seed verdict present (must FAIL)")

        print("DRIVERS27 ROOT vendor/drivers (read-only)")
        print("TAG_METHOD tail text latin-1 truncated L; tokens regex <(/?)([A-Za-z_][A-Za-z0-9_]*); COUNT_RULE by name only closing+opening combined; any_of scan <any_of +1 </any_of> -1")
        print(f"FUZZ reuse test-drivers26.py basis: Random(0xD27)={FUZZ_SEED}, SCRATCH copies only, <=2s/case, baseline verbatim, --seed FAIL")

        files = sorted((p for p in VDRV.rglob("*") if p.is_file()), key=lambda p: p.relative_to(ROOT).as_posix())
        infs = [p for p in files if p.suffix.lower() == ".inf"]
        print(f"TOTAL_FILES={len(files)} INF={len(infs)} DRIFT_TOTAL={len(files)-EXP_TOTAL} DRIFT_INF={len(infs)-EXP_INF}")
        check(len(files) == EXP_TOTAL and len(infs) == EXP_INF, f"inventory total/inf {len(files)}/{len(infs)} == {EXP_TOTAL}/{EXP_INF}")

        # 1+2+3+4. hw240 census
        ver = [p for p in files if re.match(r"mcfg_(hw|sw)\.mbn\.\d+$", p.name, re.I)]
        L = min(p.stat().st_size for p in ver)
        print(f"VERSIONED total={len(ver)} L={L}")
        check(len(ver) == EXP_VER and L == EXP_L, f"versioned/L {(len(ver),L)} == {(EXP_VER,EXP_L)}")
        by_name = {p.name: p for p in ver}
        p240 = by_name['mcfg_hw.mbn.240']; d240 = p240.read_bytes()[:L]; txt = d240[TAIL0:L].decode('latin-1')
        runs240 = dup_basis(d240)
        from collections import Counter as C2
        occ = C2(t for _, t in runs240)
        dups = [(t, c) for t, c in occ.items() if c >= 2]
        print(f"HW240 size={p240.stat().st_size} runs={len(runs240)} distinct={len(occ)} dups={sorted(dups)}")
        check(p240.stat().st_size == EXP_SIZE240 and len(runs240) == 22 and len(occ) == 19
              and ('      <tristate_reset_all return="false" />',3) in dups and ('    </any_of>',2) in dups,
              f"hw240 verify {(p240.stat().st_size,len(runs240),len(occ),dups)} drift headline dup texts")

        toks = tag_census(txt); by_name_c = Counter(n for _, n in toks)
        top10 = by_name_c.most_common(10)
        opens = sum(1 for c_, _ in toks if c_ == ''); closes = sum(1 for c_, _ in toks if c_ == '/')
        selfclose = txt.count('/>')
        print(f"TAG_CENSUS tokens={len(toks)} distinct_names={len(by_name_c)} opening={opens} closing={closes} selfclose_slash_gt={selfclose}")
        print(f"TAG_TOP10_by_name_only={top10}")
        check(len(toks) == EXP_TOKEN_TOTAL and len(by_name_c) == EXP_DISTINCT_NAMES and (opens, closes) == EXP_OPEN_CLOSE and selfclose == EXP_SELFCLOSE,
              f"tag census {(len(toks),len(by_name_c),opens,closes,selfclose)} == {(EXP_TOKEN_TOTAL,EXP_DISTINCT_NAMES,EXP_OPEN_CLOSE,EXP_SELFCLOSE)}")
        check(top10 == EXP_TOP_BY_NAME, f"tag top10 {(top10)} == {EXP_TOP_BY_NAME}")

        seq = anyof_scan(txt)
        depths = [d for _, _, d in seq]
        print(f"ANYOF_EVENTS count={len(seq)} events_le10={seq} minDepth={min(depths) if depths else 0} maxDepth={max(depths) if depths else 0} finalDepth={depths[-1] if depths else 0} unclosed={depths[-1] if depths else 0}")
        tri_offs = [TAIL0 + m.start() for m in re.finditer(r'<tristate_reset_all', txt)]
        tri_rows = []
        for t in tri_offs:
            before = [e for e in seq if e[0] < t]; nxt = seq[len(before)][0] if len(before) < len(seq) else None
            tri_rows.append((t, len(before), nxt))
            print(f"TRISTATE_POS offset={t} after_event_ordinal={len(before)} last_event={before[-1] if before else None} next_event_offset={nxt}")
        check(seq == EXP_ANYOF_EVENTS and (min(depths), max(depths), depths[-1]) == EXP_DEPTH_MINMAXFINAL,
              f"any_of {(seq,(min(depths),max(depths),depths[-1]))} == {(EXP_ANYOF_EVENTS,EXP_DEPTH_MINMAXFINAL)}")
        check(tri_rows == EXP_TRISTATE, f"tristate positions {tri_rows} == {EXP_TRISTATE}")

        attrs = re.findall(r'([A-Za-z_]+)=', txt); attr_top8 = Counter(attrs).most_common(8)
        print(f"ATTR_CENSUS total={len(attrs)} top8={attr_top8} return={attrs.count('return')} carrier_name={attrs.count('carrier_name')}")
        check(attr_top8 == EXP_ATTR_TOP8 and attrs.count('return') == EXP_RETURN and attrs.count('carrier_name') == EXP_CARRIER_NAME,
              f"attrs {(attr_top8,attrs.count('return'),attrs.count('carrier_name'))} == {(EXP_ATTR_TOP8,EXP_RETURN,EXP_CARRIER_NAME)} drift headline carrier_name2")

        # 5. FUZZ (lane26 basis): Random(0xD27) flips hw240 tail slice scratch copies
        rng = random.Random(FUZZ_SEED)
        violations = []; cases = 0
        for ci in range(EXP_FUZZ_CASES):
            cases += 1
            case_dir = SCRATCH / f"case{ci:02d}"; case_dir.mkdir(parents=True, exist_ok=True)
            cp_path = case_dir / 'mcfg_hw.mbn.240'
            buf = bytearray(d240[TAIL0:L]); offs = []
            for _ in range(rng.randint(1,2)):
                o = rng.randrange(0, L - TAIL0); offs.append(TAIL0 + o); buf[o] ^= rng.randint(1,255)
            cp_path.write_bytes(bytes(buf))
            t1 = time.monotonic()
            try:
                mtxt = cp_path.read_bytes().decode('latin-1')
                mtoks = tag_census(mtxt); mseq = anyof_scan(mtxt)
                mdepths = [d for _, _, d in mseq]
                sane = all(-5 <= d <= 10 for d in mdepths)
                bad = []
                if not sane: bad.append("depth-insane")
                if len(mtoks) > 1000: bad.append("tokens-bound")
                dt = time.monotonic() - t1
                if dt > 2.0: bad.append(f"slow {dt:.3f}s>2s")
                print(f"FUZZ case={ci} flips={len(offs)} tokens={len(mtoks)} anyof_events={len(mseq)} depth_range={(min(mdepths),max(mdepths)) if mdepths else None} sane={sane} dt={dt:.4f}s")
                if bad: violations.append(f"case{ci} {bad}")
            except Exception as e:
                violations.append(f"case{ci} EXC {type(e).__name__}: {e}")
        print(f"FUZZ_TOTAL cases={cases} violations={len(violations)} examples={violations[:5]} wall={time.monotonic()-t0:.2f}s baseline=token-total asserts above")
        check(cases == EXP_FUZZ_CASES and cases <= 10, f"fuzz cases {cases} == {EXP_FUZZ_CASES} (<=10)")
        check(not violations, f"fuzz violations {violations} == []")
        check(time.monotonic() - t0 <= 45, f"fuzz wall {time.monotonic()-t0:.2f}s <= 45s")

        print(f"VERDICT {VERDICT}")
    finally:
        if SCRATCH.exists(): shutil.rmtree(SCRATCH)
        absent = not SCRATCH.exists()
        print(f"SCRATCH {'ABSENT' if absent else 'PRESENT'} {SCRATCH}")
        if not absent: failures.append("scratch not absent")
    if failures:
        print(f"RESULT FAIL ({len(failures)} failures)"); return 1
    print("RESULT PASS"); return 0

if __name__ == "__main__":
    sys.exit(main())
