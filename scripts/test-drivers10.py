#!/usr/bin/env python3
"""DRIVERS10 harness (permanent drivers lane): ELF field-offset census 231 versioned-mcfg + 11 exact-.mbn + fuzz.
Stdlib only, vendor read-only. Fuzz reuses test-drivers9.py basis (quoted: Random seed, SCRATCH copies,
<=2s/case, baseline-verbatim asserts, --seed FAIL rc1, scratch self-cleaned+verified absent).
Scratch ONLY tmp/phase-drivers10/. No audit doc; logs/phase-drivers10-*.log (gitignored)."""
import random, re, shutil, struct, sys, time
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-drivers10"
VDRV = ROOT / "vendor/drivers"
VERDICT = "DRIVERS10-VER231-FIELDS1X231-FUZZ15"
FUZZ_SEED = 0xD10
EXP_TOTAL, EXP_INF, EXP_VER = 770, 110, 231
EXP_SIZE_MIN, EXP_SIZE_MAX, EXP_SIZE_SUM = 13536, 88920, 11161492
EXP_SIZE_Q, EXP_SIZE_R = 48318, 34  # sum//231, remainder (sum = 48318*231+34)
# ELF32-width raw reads at offsets: (offset, label, width) -- standard ELF32 field widths, offsets only, no semantics beyond names
FIELDS = [(16,"ET",2),(18,"Machine",2),(20,"Version",4),(24,"Entry",4),(28,"PhOff",4),(32,"ShOff",4),(36,"Flags",4),(40,"EhSize",2),(42,"PhEntSize",2),(44,"PhNum",2),(46,"ShEntSize",2),(48,"ShNum",2),(50,"ShStrNdx",2)]
EXP_FIELDS231 = {16:(2,231),18:(0,231),20:(1,231),24:(0,231),28:(52,231),32:(0,231),36:(5,231),40:(52,231),42:(32,231),44:(3,231),46:(40,231),48:(0,231),50:(0,231)}
EXP_MBN11_ROWS = [  # (name, ident_class_byte4, off16, off18_Machine, off20, off44_PhNum)
 ('qcdxkmsuc7150.mbn',1,2,164,1,3), ('qcvss7150.mbn',1,2,40,1,5),
 ('fingerpr.mbn',1,3,40,1,8), ('hdcp1.mbn',1,3,40,1,8), ('hdcp2p2.mbn',1,3,40,1,8), ('hdcpsrm.mbn',1,3,40,1,8),
 ('rtic.mbn',2,3,183,1,0), ('WLANMDSP.MBN',1,2,164,1,7), ('qcadsp7150.mbn',1,2,164,1,28),
 ('qccdsp7150.mbn',1,2,164,1,13), ('qcmpss7150.mbn',1,2,164,1,31),
]
EXP_MBN11_DISTINCT_16_40 = {16:2,18:3,20:1,24:7,28:2,32:2,36:4,40:2}  # uniform ELF32-width raw reads, incl ELF64 rtic (not parsed ELF64)
EXP_MBN11_PHNUM44_DISTINCT, EXP_MBN11_PHNUM44_TOP = 8, (8,4)
EXP_SW_SIZES = {10:('mcfg_sw.mbn.10',48340),100:('mcfg_sw.mbn.100',50080),239:('mcfg_sw.mbn.239',47852)}
EXP_ADJ_PAIRS, EXP_DECREASES, EXP_INCREASES, EXP_EQUAL = 227, 108, 118, 1
EXP_HW3 = [('mcfg_hw.mbn.240',83120),('mcfg_hw.mbn.89',88920),('mcfg_hw.mbn.90',81588)]  # quoted order suffix 240/89/90
EXP_FUZZ_CASES = 15

failures = []
def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg, flush=True)
    if not cond: failures.append(msg)
def relp(p): return p.relative_to(ROOT).as_posix()
def read_field(data, off, width):
    if len(data) < off + width: return None
    return int.from_bytes(data[off:off+width], "little")
def field_census(datas):
    """Short guard: len<54B -> classified short, excluded from field counters. Returns (counters, short_n)."""
    counters = {off: Counter() for off, _, _ in FIELDS}; short = 0
    for d in datas:
        if len(d) < 54: short += 1; continue
        for off, _, w in FIELDS: counters[off][read_field(d, off, w)] += 1
    return counters, short

def main():
    t0 = time.monotonic()
    seed = "--seed" in sys.argv
    try:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        if seed:
            flipped = VERDICT.replace("VER231", "VER999")
            p = SCRATCH / "verdict.txt"; p.write_text(flipped + "\n", encoding="utf-8")
            print(f"SEED scratch verdict copy -> {p} : {flipped}")
            check(VERDICT in p.read_text(encoding="utf-8"), "seed verdict present (must FAIL)")

        print("DRIVERS10 ROOT vendor/drivers (read-only)")
        print("FIELD_METHOD raw LE u16/u32 at ELF32 offsets {16,18,20,24,28,32,36,40,42,44,46,48,50} widths {2,2,4,4,4,4,4,2,2,2,2,2,2}; struct '<H'/'<I' equivalents; names are offset labels only")
        print("MBN11_METHOD same ELF32-width raw reads applied uniformly to all 11 (incl ELF64-class rtic: raw reads, not parsed ELF64 fields)")
        print(f"FUZZ reuse test-drivers9.py basis: Random(0xD10)={FUZZ_SEED}, SCRATCH copies, <=2s/case, baseline verbatim, --seed FAIL")

        files = sorted((p for p in VDRV.rglob("*") if p.is_file()), key=lambda p: p.relative_to(ROOT).as_posix())
        infs = [p for p in files if p.suffix.lower() == ".inf"]
        print(f"TOTAL_FILES={len(files)} INF={len(infs)} DRIFT_TOTAL={len(files)-EXP_TOTAL} DRIFT_INF={len(infs)-EXP_INF}")
        check(len(files) == EXP_TOTAL and len(infs) == EXP_INF, f"inventory total/inf {len(files)}/{len(infs)} == {EXP_TOTAL}/{EXP_INF}")

        # 1+2. versioned231 set, sizes, ELF32 field census
        ver = [p for p in files if re.match(r"mcfg_(hw|sw)\.mbn\.\d+$", p.name, re.I)]
        sizes = [p.stat().st_size for p in ver]; ssum = sum(sizes); n = len(sizes)
        q, r = divmod(ssum, n) if n else (0, 0)
        print(f"VERSIONED count={n} expected=231 drift={n-EXP_VER}")
        print(f"VERSIONED_SIZES min={min(sizes)} max={max(sizes)} sum={ssum} sum//n={q} remainder={r} (sum=q*n+r)")
        check(n == EXP_VER, f"versioned count {n} == {EXP_VER} (drift {n-EXP_VER})")
        check((min(sizes), max(sizes), ssum, q, r) == (EXP_SIZE_MIN, EXP_SIZE_MAX, EXP_SIZE_SUM, EXP_SIZE_Q, EXP_SIZE_R),
              f"versioned sizes {(min(sizes),max(sizes),ssum,q,r)} == {(EXP_SIZE_MIN,EXP_SIZE_MAX,EXP_SIZE_SUM,EXP_SIZE_Q,EXP_SIZE_R)}")
        counters, short231 = field_census(p.read_bytes() for p in ver)
        print(f"FIELD_CENSUS_231 short_lt54={short231} offset_label_width_distinct_top3")
        for off, label, w in FIELDS:
            c = counters[off]; top = sorted(c.items(), key=lambda kv: (-kv[1], kv[0]))[:3]
            print(f"  FIELD off={off} {label} w={w} distinct={len(c)} top={top}")
        for off in (18, 20, 44, 48):
            label = next(l for o, l, _ in FIELDS if o == off)
            top = sorted(counters[off].items(), key=lambda kv: (-kv[1], kv[0]))[:3]
            exp_top = [(EXP_FIELDS231[off][0], EXP_FIELDS231[off][1])]
            check(top == exp_top, f"field top {label} off{off} {top} == {exp_top}")
        all1 = all(len(counters[off]) == 1 and counters[off][EXP_FIELDS231[off][0]] == 231 for off, _, _ in FIELDS)
        check(all1 and short231 == 0, f"all13 fields distinct1 x231={all1} short231={short231} (Flags off36 distinct check via full table)")

        # 3. exact-.mbn11 uniform raw-read census
        mbns = [p for p in files if p.suffix.lower() == ".mbn"]
        print(f"MBN11 count={len(mbns)} expected=11 drift={len(mbns)-11}")
        check(len(mbns) == 11, f"exact-.mbn count {len(mbns)} == 11")
        rows = []
        for p in mbns:
            d = p.read_bytes()
            row = (p.name, d[4] if len(d) > 4 else None, read_field(d,16,2), read_field(d,18,2), read_field(d,20,4), read_field(d,44,2))
            rows.append(row)
            print(f"  MBN_ROW name={row[0]} ident_byte4={row[1]} off16={row[2]} off18_Machine={row[3]} off20={row[4]} off44_PhNum={row[5]} size={len(d)} path={relp(p)}")
        check(rows == EXP_MBN11_ROWS, f"mbn11 rows {rows} == EXP_MBN11_ROWS")
        mcounters, mshort = field_census(p.read_bytes() for p in mbns)
        distinct_16_40 = {off: len(mcounters[off]) for off, _, _ in FIELDS if 16 <= off <= 40}
        ph44 = mcounters[44]; ph44_top = sorted(ph44.items(), key=lambda kv: (-kv[1], kv[0]))[:3]
        print(f"MBN11_DISTINCT_16_40={distinct_16_40} off44_PhNum_distinct={len(ph44)} top3={ph44_top} short={mshort}")
        check(distinct_16_40 == EXP_MBN11_DISTINCT_16_40, f"mbn11 distinct16-40 {distinct_16_40} == {EXP_MBN11_DISTINCT_16_40}")
        check(len(ph44) == EXP_MBN11_PHNUM44_DISTINCT and ph44_top[0] == EXP_MBN11_PHNUM44_TOP,
              f"mbn11 PhNum44 distinct/top {(len(ph44),ph44_top)} == {(EXP_MBN11_PHNUM44_DISTINCT,EXP_MBN11_PHNUM44_TOP)}")

        # 4. suffix-size relation (sw sorted by suffix int; adjacent pairs in that order)
        def suf(p): return int(p.name.rsplit(".",1)[1])
        sw = sorted((p for p in ver if p.name.lower().startswith("mcfg_sw")), key=suf)
        sw_by = {suf(p): p for p in sw}
        got_sw = {k: (sw_by[k].name, sw_by[k].stat().st_size) if k in sw_by else None for k in (10,100,239)}
        print(f"SW_SUFFIX_SIZES {got_sw}")
        check(got_sw == EXP_SW_SIZES, f"sw suffix sizes {got_sw} == {EXP_SW_SIZES}")
        pairs = list(zip(sw, sw[1:]))
        dec = sum(1 for a,b in pairs if b.stat().st_size < a.stat().st_size)
        inc = sum(1 for a,b in pairs if b.stat().st_size > a.stat().st_size)
        eql = sum(1 for a,b in pairs if b.stat().st_size == a.stat().st_size)
        print(f"SW_MONOTONIC adjacent_pairs={len(pairs)} decreases={dec} increases={inc} equal={eql} monotonic_nondec={dec==0}")
        check((len(pairs), dec, inc, eql) == (EXP_ADJ_PAIRS, EXP_DECREASES, EXP_INCREASES, EXP_EQUAL),
              f"sw adjacent {(len(pairs),dec,inc,eql)} == {(EXP_ADJ_PAIRS,EXP_DECREASES,EXP_INCREASES,EXP_EQUAL)}")
        hwq = {p.name: p.stat().st_size for p in ver if p.name.lower().startswith("mcfg_hw")}
        hw_list = [(nm, hwq.get(nm)) for nm, _ in EXP_HW3]
        print(f"HW3_SIZES_240_89_90={hw_list}")
        check(hw_list == EXP_HW3, f"hw3 sizes {hw_list} == {EXP_HW3}")

        # 5. FUZZ (drivers9 basis): Random(0xD10) seeded sample, flips bytes16-52 / truncations, short guard <54B
        rng = random.Random(FUZZ_SEED)
        sample = rng.sample(ver, EXP_FUZZ_CASES)
        print(f"FUZZ_SAMPLE seeded_sample={[p.name for p in sample]}")
        kinds = ["flips", "truncation"]; stats = {k: Counter() for k in kinds}; violations = []
        fuzz_shorts = 0; fuzz_checked = 0
        for ci, src in enumerate(sample):
            kind = kinds[ci % len(kinds)]
            sl = bytearray(src.read_bytes()[:256])
            if kind == "truncation":
                sl = sl[:rng.randint(0,120)]
            else:
                for _ in range(rng.randint(1,16)):
                    if len(sl) > 16: sl[rng.randrange(16, min(53, len(sl)))] ^= rng.randint(1,255)
            case_dir = SCRATCH / f"case{ci:02d}_{kind}"; case_dir.mkdir(parents=True, exist_ok=True)
            copy_path = case_dir / src.name; copy_path.write_bytes(bytes(sl))
            st = stats[kind]; st["cases"] += 1
            t1 = time.monotonic()
            try:
                data = copy_path.read_bytes()
                c1, sh1 = field_census([data])
                is_short = len(data) < 54
                fuzz_shorts += 1 if is_short else 0; fuzz_checked += 1
                distinct_total = sum(len(c) for c in c1.values())
                bad = []
                if sh1 != (1 if is_short else 0): bad.append("short-guard")
                if distinct_total > len(FIELDS): bad.append("distinct-bound")
                if not is_short and sum(c1[18].values()) != 1: bad.append("machine-count")
                dt = time.monotonic() - t1
                if dt > 2.0: bad.append(f"slow {dt:.3f}s>2s")
                print(f"FUZZ case={ci} kind={kind} src={src.name} size={len(data)} short={is_short} off18={c1[18] if not is_short else 'SHORT'} distinct_total={distinct_total} dt={dt:.4f}s")
                if bad:
                    st["violations"] += 1
                    if len(violations) < 5: violations.append(f"{kind} {src.name} {bad}")
            except Exception as e:
                st["exceptions"] += 1; st["violations"] += 1
                if len(violations) < 5: violations.append(f"{kind} {src.name} EXC {type(e).__name__}: {e}")
        for k in kinds:
            st = stats[k]
            print(f"FUZZ {k} cases={st['cases']} exceptions={st['exceptions']} violations={st['violations']}")
        tot = sum(stats[k]["cases"] for k in kinds); tviol = sum(stats[k]["violations"] for k in kinds)
        print(f"FUZZ_TOTAL cases={tot} violations={tviol} examples={violations} shorts_lt54={fuzz_shorts}/{fuzz_checked} wall={time.monotonic()-t0:.2f}s baseline=Machine-distinct1 asserts above")
        check(tot == EXP_FUZZ_CASES and tot <= 15, f"fuzz cases {tot} == {EXP_FUZZ_CASES} (<=15)")
        check(tviol == 0, f"fuzz violations {tviol} == 0 examples={violations}")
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
