#!/usr/bin/env python3
"""DRIVERS9 harness (permanent drivers lane): versioned-mbn header/magic census + missing-MBN windows + fuzz.
Stdlib only, vendor read-only. Fuzz reuses test-drivers8.py basis (quoted: Random seed, SCRATCH copies,
<=2s/case, baseline-verbatim asserts, --seed FAIL rc1, scratch self-cleaned+verified absent).
Scratch ONLY tmp/phase-drivers9/. No audit doc; logs/phase-drivers9-*.log (gitignored)."""
import random, re, shutil, sys, time
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-drivers9"
VDRV = ROOT / "vendor/drivers"
VERDICT = "DRIVERS9-VER231-ELF231-GAPS2-FUZZ15"
FUZZ_SEED = 0xD99
EXP_TOTAL, EXP_INF = 770, 110
EXP_VER = 231
EXP_SIZE_MIN, EXP_SIZE_MAX, EXP_SIZE_SUM = 13536, 88920, 11161492
EXP_SIZE_MEAN2 = "48318.15"  # sum/count formatted .2f
EXP_DUP_GROUPS, EXP_DUP_LARGEST, EXP_DISTINCT_SIZES = 12, 3, 218
EXP_HEADER = '7f454c46010101000000000000000000'  # first 16 bytes hex: 7fELF 01 01 01 00...
EXP_HEADER_TOP8 = [(EXP_HEADER, 231)]
EXP_HW_SW_OVERLAP = 1
EXP_MBN11 = 11
EXP_SHARED8_FILES, EXP_SHARED8_DISTINCT = 10, 1
EXP_RTIc = 'rtic.mbn'
EXP_RTIC_HEADER = '7f454c46020101000000000000000000'  # ELF class 02 vs 01
EXP_WINDOWS = {  # name -> (INF relpath, center line, section line, section text)
 'dxhdcp2.mbn': ('vendor/drivers/Drivers/SOC/TrEE/QcTrEE7150.inf',221,86,'[QcTrEE_SecureServiceReg_common]'),
 'pr_3_wp.mbn': ('vendor/drivers/Drivers/SOC/TrEE/QcTrEE7150.inf',136,86,'[QcTrEE_SecureServiceReg_common]'),
 'apttestapp.mbn': ('vendor/drivers/Drivers/SOC/TrEE/QcTrEE7150.inf',113,86,'[QcTrEE_SecureServiceReg_common]'),
}
EXP_SW_MIN, EXP_SW_MAX, EXP_SW_DISTINCT, EXP_SW_GAPS = 10, 239, 228, 2
EXP_SW_MISSING = [89,90]
EXP_HW_SUFFIXES = [89,90,240]
EXP_FUZZ_CASES = 15

failures = []
def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg, flush=True)
    if not cond: failures.append(msg)
def clip(s): return s[:200] if len(s) > 200 else s
def relp(p): return p.relative_to(ROOT).as_posix()
def decode_inf(data): return data.decode("utf-16", errors="replace") if data[:2] == b"\xff\xfe" else data.decode("latin1")
def header_hex(data, n=16): return data[:n].hex()
def header_census(items):
    """items: iterable of bytes -> Counter of first-16B hex (shorter data yields shorter hex)."""
    return Counter(header_hex(d) for d in items)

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

        print("DRIVERS9 ROOT vendor/drivers (read-only)")
        print("HEADER_METHOD first 16 bytes of file, .hex() (32 hex chars); shorter files would yield shorter hex")
        print("SHARED8_METHOD .mbn file shares >=8B prefix iff its first-8B hex in versioned-set first-8B hex set; distinct-shared = intersection size")
        print(f"FUZZ reuse test-drivers8.py basis: Random(0xD99)={FUZZ_SEED}, SCRATCH copies, <=2s/case, baseline verbatim, --seed FAIL")

        files = sorted((p for p in VDRV.rglob("*") if p.is_file()), key=lambda p: p.relative_to(ROOT).as_posix())
        infs = [p for p in files if p.suffix.lower() == ".inf"]
        print(f"TOTAL_FILES={len(files)} INF={len(infs)} DRIFT_TOTAL={len(files)-EXP_TOTAL} DRIFT_INF={len(infs)-EXP_INF}")
        check(len(files) == EXP_TOTAL and len(infs) == EXP_INF, f"inventory total/inf {len(files)}/{len(infs)} == {EXP_TOTAL}/{EXP_INF}")

        # 1. versioned set: sizes, duplicate groups, header census, hw/sw overlap
        ver = [p for p in files if re.match(r"mcfg_(hw|sw)\.mbn\.\d+$", p.name, re.I)]
        sizes = [p.stat().st_size for p in ver]
        size_counts = Counter(sizes)
        dup = {k: v for k, v in size_counts.items() if v > 1}
        hc = header_census(p.read_bytes()[:16] for p in ver)
        top8 = sorted(hc.items(), key=lambda kv: (-kv[1], kv[0]))[:8]
        hw = [p for p in ver if p.name.lower().startswith("mcfg_hw")]
        sw = [p for p in ver if p.name.lower().startswith("mcfg_sw")]
        hh = {header_hex(p.read_bytes()[:16]) for p in hw}; hs = {header_hex(p.read_bytes()[:16]) for p in sw}
        mean2 = f"{sum(sizes)/len(sizes):.2f}" if sizes else "0.00"
        print(f"VERSIONED count={len(ver)} expected=231 drift={len(ver)-EXP_VER} hw={len(hw)} sw={len(sw)}")
        print(f"VERSIONED_SIZES min={min(sizes)} max={max(sizes)} sum={sum(sizes)} mean={mean2} (sum/count)")
        print(f"VERSIONED_SIZE_GROUPS distinct_sizes={len(size_counts)} dup_groups_gt1={len(dup)} largest_dup_group={max(dup.values()) if dup else 0} dup_examples={sorted(dup.items(), key=lambda kv:(-kv[1],kv[0]))[:8]}")
        print(f"VERSIONED_HEADERS distinct={len(hc)} top8={top8}")
        print(f"HEADER_OVERLAP hw_distinct={len(hh)} sw_distinct={len(hs)} shared_distinct={len(hh&hs)} {sorted(hh&hs)}")
        check(len(ver) == EXP_VER, f"versioned count {len(ver)} == {EXP_VER} (drift {len(ver)-EXP_VER})")
        check((min(sizes), max(sizes), sum(sizes), mean2) == (EXP_SIZE_MIN, EXP_SIZE_MAX, EXP_SIZE_SUM, EXP_SIZE_MEAN2),
              f"versioned sizes min/max/sum/mean {(min(sizes),max(sizes),sum(sizes),mean2)} == {(EXP_SIZE_MIN,EXP_SIZE_MAX,EXP_SIZE_SUM,EXP_SIZE_MEAN2)}")
        check((len(dup), max(dup.values()) if dup else 0, len(size_counts)) == (EXP_DUP_GROUPS, EXP_DUP_LARGEST, EXP_DISTINCT_SIZES),
              f"size dup groups/largest/distinct {(len(dup), max(dup.values()) if dup else 0, len(size_counts))} == {(EXP_DUP_GROUPS,EXP_DUP_LARGEST,EXP_DISTINCT_SIZES)}")
        check(top8 == EXP_HEADER_TOP8, f"header top8 {top8} == {EXP_HEADER_TOP8}")
        check(len(hh & hs) == EXP_HW_SW_OVERLAP, f"hw-sw header overlap {len(hh&hs)} == {EXP_HW_SW_OVERLAP}")

        # 4 (done early, cheap): suffix-number census
        hw_suffixes = sorted(int(p.name.rsplit(".",1)[1]) for p in hw)
        sw_nums = sorted(int(p.name.rsplit(".",1)[1]) for p in sw)
        sw_set = set(sw_nums); sw_missing = [n for n in range(min(sw_nums), max(sw_nums)+1) if n not in sw_set]
        gaps = (max(sw_nums)-min(sw_nums)+1) - len(sw_set)
        print(f"SUFFIX_HW verbatim_sorted={hw_suffixes}")
        print(f"SUFFIX_SW min={min(sw_nums)} max={max(sw_nums)} distinct={len(sw_set)} range_slots={max(sw_nums)-min(sw_nums)+1} gaps={gaps} missing_in_range={sw_missing}")
        check(hw_suffixes == EXP_HW_SUFFIXES, f"hw suffixes {hw_suffixes} == {EXP_HW_SUFFIXES}")
        check((min(sw_nums), max(sw_nums), len(sw_set), gaps, sw_missing) == (EXP_SW_MIN, EXP_SW_MAX, EXP_SW_DISTINCT, EXP_SW_GAPS, EXP_SW_MISSING),
              f"sw suffix census {(min(sw_nums),max(sw_nums),len(sw_set),gaps,sw_missing)} == {(EXP_SW_MIN,EXP_SW_MAX,EXP_SW_DISTINCT,EXP_SW_GAPS,EXP_SW_MISSING)}")

        # 2. all-.mbn census + shared-prefix grouping vs versioned
        mbns = [p for p in files if p.suffix.lower() == ".mbn"]
        print(f"MBN_TOTAL={len(mbns)} expected=11 drift={len(mbns)-EXP_MBN11}")
        check(len(mbns) == EXP_MBN11, f"all-.mbn {len(mbns)} == {EXP_MBN11} (drift {len(mbns)-EXP_MBN11})")
        ver8 = {p.read_bytes()[:8].hex() for p in ver}
        ver4 = {p.read_bytes()[:4].hex() for p in ver}
        shared8_files = []
        for p in mbns:
            d = p.read_bytes(); h = header_hex(d)
            sh8 = d[:8].hex() in ver8; shared8_files.append(sh8)
            print(f"MBN {p.name} size={len(d)} header16={h} path={relp(p)} share8_with_versioned={sh8}")
            if p.name == EXP_RTIc:
                check(h == EXP_RTIC_HEADER, f"rtic header {h} == {EXP_RTIC_HEADER} (ELF class 02 outlier)")
        shared8 = [p.name for p, s in zip(mbns, shared8_files) if s]
        shared4_n = sum(1 for p in mbns if p.read_bytes()[:4].hex() in ver4)
        shared8_distinct = len({p.read_bytes()[:8].hex() for p in mbns} & ver8)
        print(f"MBN_SHARED8 files_sharing={len(shared8)} {shared8} distinct_shared_prefix8={shared8_distinct} files_sharing_first4B={shared4_n}")
        check((len(shared8), shared8_distinct) == (EXP_SHARED8_FILES, EXP_SHARED8_DISTINCT),
              f"shared8 files/distinct {(len(shared8),shared8_distinct)} == {(EXP_SHARED8_FILES,EXP_SHARED8_DISTINCT)}")

        # 3. missing-MBN ref windows +-5 (dxhdcp2, pr_3_wp; apttestapp cross-check)
        texts = {p: decode_inf(p.read_bytes()) for p in infs}
        for name, (rp, center, sec_line, sec_text) in EXP_WINDOWS.items():
            p = ROOT / rp; lines = texts.get(p, "").splitlines()
            apt_infs = [relp(q) for q in infs if "apttestapp" in texts[q].lower()] if name == "apttestapp.mbn" else None
            sec = None
            for idx in range(center, 0, -1):
                if idx <= len(lines) and lines[idx-1].strip().startswith("["): sec = idx; break
            print(f"WINDOW {name} {rp} center={center} section={sec}:{lines[sec-1] if sec else 'NONE'}")
            for ln in range(center-5, center+6):
                if 1 <= ln <= len(lines): print(f"  WINDOW_LINE {rp}:{ln}: {clip(lines[ln-1])}")
            got_sec = lines[sec-1] if sec and sec <= len(lines) else None
            check(sec == sec_line and got_sec == sec_text and name in (lines[center-1].lower() if center <= len(lines) else ""),
                  f"window {name} section/center {(sec,got_sec,center)} == {(sec_line,sec_text,center)}")
            if apt_infs is not None:
                print(f"APTTESTAPP_XCHECK lane8_INF_count=1 actual_INFs={apt_infs}")
                check(apt_infs == [rp], f"apttestapp INF count/set {apt_infs} == [{rp}] (lane8 cross-check)")

        # 5. FUZZ (drivers8 basis): Random(0xD99) seeded sample <=15 versioned files, header-slice mutations
        rng = random.Random(FUZZ_SEED)
        sample = rng.sample(ver, EXP_FUZZ_CASES)
        print(f"FUZZ_SAMPLE seeded_sample={[p.name for p in sample]}")
        kinds = ["flips", "truncation"]; stats = {k: Counter() for k in kinds}; violations = []
        for ci, src in enumerate(sample):
            kind = kinds[ci % len(kinds)]
            sl = bytearray(src.read_bytes()[:4096])
            if kind == "truncation": sl = sl[:max(1, int(len(sl) * rng.uniform(0.25, 0.75)))]
            else:
                for _ in range(rng.randint(1, 16)):
                    if sl: sl[rng.randrange(len(sl))] ^= rng.randint(1, 255)
            case_dir = SCRATCH / f"case{ci:02d}_{kind}"; case_dir.mkdir(parents=True, exist_ok=True)
            copy_path = case_dir / src.name; copy_path.write_bytes(bytes(sl))
            st = stats[kind]; st["cases"] += 1
            t1 = time.monotonic()
            try:
                data = copy_path.read_bytes()
                h = header_hex(data); hc1 = header_census([data])
                bad = []
                if not isinstance(len(data), int) or not (0 <= len(data) <= 4096): bad.append("size-bound")
                if len(h) > 32 or any(ch not in "0123456789abcdef" for ch in h): bad.append("header-hex")
                if sum(hc1.values()) != 1: bad.append("header-count")
                dt = time.monotonic() - t1
                if dt > 2.0: bad.append(f"slow {dt:.3f}s>2s")
                print(f"FUZZ case={ci} kind={kind} src={src.name} size={len(data)} header16={h} dt={dt:.4f}s")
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
        print(f"FUZZ_TOTAL cases={tot} violations={tviol} examples={violations} wall={time.monotonic()-t0:.2f}s baseline=header-top8 asserts above")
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
