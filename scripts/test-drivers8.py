#!/usr/bin/env python3
"""DRIVERS8 harness (permanent drivers lane): mcfg stem-family census + TrEE/GNSS ref windows + fuzz.
Stdlib only, vendor read-only. Fuzz reuses test-drivers7.py basis (quoted: Random seed, SCRATCH copies,
<=2s/case, decode/extractor invariants, baseline-verbatim, --seed FAIL rc1, scratch absent+verified).
Scratch ONLY tmp/phase-drivers8/. No audit doc; logs/phase-drivers8-*.log (gitignored)."""
import random, re, shutil, sys, time
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-drivers8"
VDRV = ROOT / "vendor/drivers"
VERDICT = "DRIVERS8-MCFG233-HW3SW228-FUZZ15"
FUZZ_SEED = 0xD88
EXP_TOTAL, EXP_INF = 770, 110
EXP_MCFG, EXP_HW, EXP_SW, EXP_OTHER = 233, 3, 228, 2
EXP_MCFG_OTHER = ['mcfg_subsys_ext7150.cat','mcfg_subsys_ext7150.inf']
EXP_EXT_TOP8 = [('.10',1),('.100',1),('.101',1),('.102',1),('.103',1),('.104',1),('.105',1),('.106',1)]  # literal suffix rank: count desc, ext asc (all counts=1)
EXP_MBN_SUFFIX_IN_FAM, EXP_MBN_CONTAINS = 0, 231
EXP_MBN_CONTAINS_FIRST10 = ['mcfg_hw.mbn.240','mcfg_hw.mbn.89','mcfg_hw.mbn.90','mcfg_sw.mbn.10','mcfg_sw.mbn.100','mcfg_sw.mbn.101','mcfg_sw.mbn.102','mcfg_sw.mbn.103','mcfg_sw.mbn.104','mcfg_sw.mbn.105']
EXP_VERSIONED, EXP_VER_HW, EXP_VER_SW = 231, 3, 228
EXP_VER_FIRST5 = ['mcfg_hw.mbn.240','mcfg_hw.mbn.89','mcfg_hw.mbn.90','mcfg_sw.mbn.10','mcfg_sw.mbn.100']
EXP_NEAREST_HW = [(11,'mcfg_hw.mbn.240','vendor/drivers/Extensions/Subsystems/ModemConfig/MCFG/mcfg_hw.mbn.240'),(11,'mcfg_hw.mbn.89','vendor/drivers/Extensions/Subsystems/ModemConfig/MCFG/mcfg_hw.mbn.89'),(11,'mcfg_hw.mbn.90','vendor/drivers/Extensions/Subsystems/ModemConfig/MCFG/mcfg_hw.mbn.90')]
EXP_NEAREST_SW6 = [(11,'mcfg_sw.mbn.10','vendor/drivers/Extensions/Subsystems/ModemConfig/MCFG/mcfg_sw.mbn.10'),(11,'mcfg_sw.mbn.100','vendor/drivers/Extensions/Subsystems/ModemConfig/MCFG/mcfg_sw.mbn.100'),(11,'mcfg_sw.mbn.101','vendor/drivers/Extensions/Subsystems/ModemConfig/MCFG/mcfg_sw.mbn.101'),(11,'mcfg_sw.mbn.102','vendor/drivers/Extensions/Subsystems/ModemConfig/MCFG/mcfg_sw.mbn.102'),(11,'mcfg_sw.mbn.103','vendor/drivers/Extensions/Subsystems/ModemConfig/MCFG/mcfg_sw.mbn.103'),(11,'mcfg_sw.mbn.104','vendor/drivers/Extensions/Subsystems/ModemConfig/MCFG/mcfg_sw.mbn.104')]
EXP_WINDOWS = {  # inf relpath -> (center line, preceding section header line-no, section text)
 'vendor/drivers/Drivers/SOC/TrEE/QcTrEE7150.inf': (113,86,'[QcTrEE_SecureServiceReg_common]'),
 'vendor/drivers/Extensions/Subsystems/ModemConfig/mcfg_subsys_ext7150.inf': (32,31,'[SourceDisksFiles]'),
 'vendor/drivers/Drivers/GPS/qcgnss7150.inf': (88,83,'[WUDFRD_ServiceInstall]'),
}
EXP_TREE = [('vendor/drivers/Drivers/SOC/TrEE/QcTrEE7150.cat','QcTrEE7150.cat',11036),('vendor/drivers/Drivers/SOC/TrEE/QcTrEE7150.inf','QcTrEE7150.inf',28308),('vendor/drivers/Drivers/SOC/TrEE/QcTrEE7150.sys','QcTrEE7150.sys',194336)]
EXP_APT_INFS = ['vendor/drivers/Drivers/SOC/TrEE/QcTrEE7150.inf']
EXP_FUZZ_CASES = 15

failures = []
def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg, flush=True)
    if not cond: failures.append(msg)
def clip(s): return s[:200] if len(s) > 200 else s
def relp(p): return p.relative_to(ROOT).as_posix()
def decode_inf(data): return data.decode("utf-16", errors="replace") if data[:2] == b"\xff\xfe" else data.decode("latin1")
def prefix_len(a, b):
    i = 0
    while i < min(len(a), len(b)) and a[i].lower() == b[i].lower(): i += 1
    return i
def find_window(lines, needle):
    """Ref-window fn (also fuzzed): first CI line-no containing needle, else -1; window = +-5 lines."""
    ndl = needle.lower()
    for i, l in enumerate(lines, 1):
        if ndl in l.lower(): return i
    return -1
def window_count(lines, center):
    if center < 0: return 0
    return max(0, min(len(lines), center+5) - max(1, center-5) + 1)

def main():
    t0 = time.monotonic()
    seed = "--seed" in sys.argv
    try:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        if seed:
            flipped = VERDICT.replace("MCFG233", "MCFG999")
            p = SCRATCH / "verdict.txt"; p.write_text(flipped + "\n", encoding="utf-8")
            print(f"SEED scratch verdict copy -> {p} : {flipped}")
            check(VERDICT in p.read_text(encoding="utf-8"), "seed verdict present (must FAIL)")

        print("DRIVERS8 ROOT vendor/drivers (read-only)")
        print("MCFG_METHOD basename contains 'mcfg' CI (lane7 stem[:12] for mcfg_sw gave 228; this CI-substring census restated, drift headline vs 228/231/233 split below)")
        print("NEAREST_METHOD shared-prefix length CI between demanded basename and candidate basename; keep >=8; rank prefix-len desc, basename asc, path asc")
        print("WINDOW_METHOD decoded INF lines, center +-5 verbatim clipped200; section=nearest preceding line starting '['")
        print(f"FUZZ reuse test-drivers7.py basis: Random(0xD88)={FUZZ_SEED}, SCRATCH copies, <=2s/case, baseline verbatim, --seed FAIL")

        files = sorted((p for p in VDRV.rglob("*") if p.is_file()), key=lambda p: p.relative_to(ROOT).as_posix())
        infs = [p for p in files if p.suffix.lower() == ".inf"]
        print(f"TOTAL_FILES={len(files)} INF={len(infs)} DRIFT_TOTAL={len(files)-EXP_TOTAL} DRIFT_INF={len(infs)-EXP_INF}")
        check(len(files) == EXP_TOTAL and len(infs) == EXP_INF, f"inventory total/inf {len(files)}/{len(infs)} == {EXP_TOTAL}/{EXP_INF}")

        # 1. mcfg family census
        fam = [p for p in files if "mcfg" in p.name.lower()]
        hw = [p for p in fam if p.name.lower().startswith("mcfg_hw")]
        sw = [p for p in fam if p.name.lower().startswith("mcfg_sw")]
        other = [p for p in fam if not (p.name.lower().startswith("mcfg_hw") or p.name.lower().startswith("mcfg_sw"))]
        print(f"MCFG_FAMILY total={len(fam)} hw={len(hw)} sw={len(sw)} other={len(other)} other_names={[p.name for p in other]}")
        print(f"MCFG_DRIFT vs lane7-stem228: total233-hw3-other2=228sw matches lane7 mcfg_sw fam228; CI-family total={len(fam)}")
        check((len(fam), len(hw), len(sw), len(other)) == (EXP_MCFG, EXP_HW, EXP_SW, EXP_OTHER),
              f"mcfg family total/hw/sw/other {(len(fam),len(hw),len(sw),len(other))} == {(EXP_MCFG,EXP_HW,EXP_SW,EXP_OTHER)}")
        check([p.name for p in other] == EXP_MCFG_OTHER, f"mcfg other names {[p.name for p in other]} == {EXP_MCFG_OTHER}")
        extc = Counter((p.suffix.lower() or "(noext)") for p in fam)
        ext_top8 = sorted(extc.items(), key=lambda kv: (-kv[1], kv[0]))[:8]
        print(f"MCFG_EXT distinct_suffixes={len(extc)} all_counts_1={all(v==1 for v in extc.values())} cat={extc.get('.cat',0)} inf={extc.get('.inf',0)} top8_literal={ext_top8}")
        check(ext_top8 == EXP_EXT_TOP8 and len(extc) == 233, f"mcfg ext top8 {ext_top8} == {EXP_EXT_TOP8} distinct=233")
        mbn_suffix = [p for p in fam if p.suffix.lower() == ".mbn"]
        mbn_contains = [p for p in fam if ".mbn" in p.name.lower()]
        print(f"MCFG_MBN suffix_.mbn_count={len(mbn_suffix)} names={ [p.name for p in mbn_suffix]}")
        print(f"MCFG_MBN_CONTAINS name_contains_.mbn_count={len(mbn_contains)} first10={[p.name for p in mbn_contains[:10]]}")
        check(len(mbn_suffix) == EXP_MBN_SUFFIX_IN_FAM, f"mcfg suffix .mbn count {len(mbn_suffix)} == {EXP_MBN_SUFFIX_IN_FAM} (all present versions are .mbn.<n>)")
        check(len(mbn_contains) == EXP_MBN_CONTAINS and [p.name for p in mbn_contains[:10]] == EXP_MBN_CONTAINS_FIRST10,
              f"mcfg contains-.mbn {len(mbn_contains)} first10 == EXP_MBN_CONTAINS_FIRST10")
        ver = [p for p in fam if re.match(r"mcfg_(hw|sw)\.mbn\.\d+$", p.name, re.I)]
        verh = sum(1 for p in ver if p.name.lower().startswith("mcfg_hw")); vers = sum(1 for p in ver if p.name.lower().startswith("mcfg_sw"))
        print(f"MCFG_VERSIONED pattern=mcfg_(hw|sw).mbn.<digits> count={len(ver)} hw={verh} sw={vers} first5={[p.name for p in ver[:5]]}")
        check((len(ver), verh, vers) == (EXP_VERSIONED, EXP_VER_HW, EXP_VER_SW) and [p.name for p in ver[:5]] == EXP_VER_FIRST5,
              f"versioned {(len(ver),verh,vers)} first5 == {(EXP_VERSIONED,EXP_VER_HW,EXP_VER_SW,EXP_VER_FIRST5)}")

        # 2. demanded-vs-present nearest names
        for demanded, exp_near in (("mcfg_hw.mbn", EXP_NEAREST_HW), ("mcfg_sw.mbn", EXP_NEAREST_SW6)):
            exact = [relp(p) for p in files if p.name.lower() == demanded]
            cand = sorted({(prefix_len(demanded, p.name), p.name, relp(p)) for p in files if prefix_len(demanded, p.name) >= 8},
                          key=lambda x: (-x[0], x[1], x[2]))
            near = cand[:6]
            print(f"NEAREST demanded={demanded} exactCI_hits={exact} candidates_ge8={len(cand)} nearest={near}")
            check(exact == [], f"demanded {demanded} exact CI hits {exact} == [] x0 confirm")
            if demanded == "mcfg_hw.mbn":
                check(near == exp_near, f"nearest hw {near} == EXP_NEAREST_HW")
            else:
                check(near == exp_near, f"nearest sw first6 {near} == EXP_NEAREST_SW6")

        # 3. ref windows +-5 (log full, brief heads)
        texts = {p: decode_inf(p.read_bytes()) for p in infs}
        for rp, (center, sec_line, sec_text) in EXP_WINDOWS.items():
            p = ROOT / rp; lines = texts.get(p, "").splitlines()
            sec = None
            for idx in range(center, 0, -1):
                if idx <= len(lines) and lines[idx-1].strip().startswith("["): sec = idx; break
            print(f"WINDOW {rp} center={center} section={sec}:{lines[sec-1] if sec else 'NONE'}")
            for ln in range(center-5, center+6):
                if 1 <= ln <= len(lines): print(f"  WINDOW_LINE {rp}:{ln}: {clip(lines[ln-1])}")
            got_sec_text = lines[sec-1] if sec and sec <= len(lines) else None
            check(sec == sec_line and got_sec_text == sec_text and center <= len(lines),
                  f"window {rp} section {(sec,got_sec_text)} == {(sec_line,sec_text)} center={center}")

        # 4. TrEE family + apttestapp INF refs
        tree_hits = [(relp(p), p.name, p.stat().st_size) for p in files if re.search(r"tree|apt", p.name, re.I)]
        print(f"TREE_APT regex=re.search(r'tree|apt', basename, re.I) count={len(tree_hits)} {tree_hits[:10]}")
        check(tree_hits == EXP_TREE, f"tree|apt basenames {tree_hits} == EXP_TREE")
        apt_infs = [relp(p) for p in infs if "apttestapp" in texts[p].lower()]
        print(f"APTTESTAPP_INF_COUNT={len(apt_infs)} {apt_infs}")
        check(apt_infs == EXP_APT_INFS, f"apttestapp INF refs {apt_infs} == EXP_APT_INFS")

        # 5. FUZZ (drivers7 basis): Random(0xD88) mutated slices of TrEE/mcfg/gnss INFs
        needles = {'QcTrEE7150.inf':'apttestapp.mbn','mcfg_subsys_ext7150.inf':'mcfg_hw.mbn','qcgnss7150.inf':'wudfrd.sys'}
        pool = [ROOT / rp for rp in EXP_WINDOWS]
        rng = random.Random(FUZZ_SEED)
        kinds = ["flips", "truncation"]; stats = {k: Counter() for k in kinds}; violations = []
        for ci in range(EXP_FUZZ_CASES):
            kind = kinds[ci % len(kinds)]; src = pool[ci % len(pool)]
            data = src.read_bytes()
            start = 0 if ci % 3 == 0 else (rng.randrange(len(data)) if len(data) > 1 else 0)
            sl = bytearray(data[start:start+65536])
            if kind == "truncation": sl = sl[:max(1, int(len(sl) * rng.uniform(0.25, 0.75)))]
            else:
                for _ in range(rng.randint(1, 16)):
                    if sl: sl[rng.randrange(len(sl))] ^= rng.randint(1, 255)
            case_dir = SCRATCH / f"case{ci:02d}_{kind}"; case_dir.mkdir(parents=True, exist_ok=True)
            copy_path = case_dir / src.name; copy_path.write_bytes(bytes(sl))
            st = stats[kind]; st["cases"] += 1
            t1 = time.monotonic()
            try:
                lines = decode_inf(copy_path.read_bytes()).splitlines()
                center = find_window(lines, needles[src.name]); wc = window_count(lines, center)
                bad = []
                if not isinstance(wc, int) or wc < 0: bad.append("window-count")
                if not isinstance(center, int) or center < -1: bad.append("center")
                dt = time.monotonic() - t1
                if dt > 2.0: bad.append(f"slow {dt:.3f}s>2s")
                print(f"FUZZ case={ci} kind={kind} src={src.name} center={center} window={wc} dt={dt:.4f}s")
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
        print(f"FUZZ_TOTAL cases={tot} violations={tviol} examples={violations} wall={time.monotonic()-t0:.2f}s baseline=mcfg family counts asserts above")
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
