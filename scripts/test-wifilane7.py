#!/usr/bin/env python3
"""WIFILANE7 harness: qcwlan UTF16 region @0x1df858 + ASCII log windows (stdlib only).

Method (stated): runs = UTF-16LE (?:[\\x20-\\x7e]\\x00){4,} / ASCII [\\x20-\\x7e]{4,},
run start-in window. Region = [0x1df858-0x1000, 0x1df858+0x1000).
Region classify precedence: value-name (contains any NAMES9 exact substring)
> path (contains '\\') > format-or-log (contains '%') > other.
ASCII-window classify: log-line iff contains '%' else other.
Seed: --seed writes mutated copy in tmp/phase-wifilane7/, live compare must FAIL rc1.
Scratch removed on exit all modes; normal mode asserts scratch absent. No audit doc.
"""
import hashlib, pathlib, re, shutil, sys
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane7"
VERDICT = "WIFILANE7-REGION202-SEQ8-ALIGN8PACKED-REG0-PARAM0-LOGWIN28-MPREAD26-NODRIFT"
SYS = {
 "qcwlan7150.sys": ("vendor/drivers/Drivers/WLAN/qcwlan7150.sys", 2604808,
        "d0633f09a647274126d325a5b3d71d1ec248baa9f20fcf23c78f248a43cc3c16"),
 "qcsubsys7150.sys": ("vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.sys", 784600,
        "ec282849a4fced122f8ec006db1871e88d2ce9b9ac763602a65be2efcd358ceb"),
}
NAMES9 = ["Parameters","BoardDataFileName","BoardDataCtlFileName","DBFileName",
          "FWFileName","MacLocation","LoadDppBDF","NaNMaxReqs","BoardDataFilePath"]
REGION_LO, REGION_HI = 0x1df858 - 0x1000, 0x1df858 + 0x1000
REGION_N, REGION_FIRST, REGION_LAST = 202, (0x1dea60,0x1dea84,"MPGlobalDebugLevel"), (0x1e0840,0x1e086c,"scoringHtCapsWeightage")
REGION_CLASSES = {"value-name":8, "path":0, "format-or-log":0, "other":194}
VALUE_QUOTED = [  # all value-name-containing UTF16 runs in region (region_n=202>60: quote these only)
 (0x1df858,0x1df86c,"NaNMaxReqs"), (0x1df870,0x1df884,"FWFileName"),
 (0x1df888,0x1df8b0,"BoardDataCtlFileName"), (0x1df8c8,0x1df8ea,"BoardDataFileName"),
 (0x1df8f0,0x1df912,"BoardDataFilePath"), (0x1df918,0x1df92c,"LoadDppBDF"),
 (0x1df930,0x1df946,"MacLocation"), (0x1df948,0x1df95c,"DBFileName")]
SEQ_STRIDES = [24,24,64,40,40,24,24]   # next_start - prev_start, 7 pairs
SEQ_GAPS = [4,4,24,6,6,4,2]            # next_start - prev_end (incl. NUL + pad + interleaved ASCII)
REG_CENTRE = 0x1f7838
REG_QUOTED15 = [  # ASCII +/-512 window runs[9:24]: 7 before centre, centre, 7 after
 (0x1f7730,0x1f7750,"%s: no UTF firmware file defined"),
 (0x1f7758,0x1f7774,"%s: no firmware file defined"),
 (0x1f7778,0x1f778d,"%s: Firmware file %wZ"),
 (0x1f7790,0x1f77a9,"%s: no Patch file defined"),
 (0x1f77b0,0x1f77d1,"%s: Configured board data file %s"),
 (0x1f77d8,0x1f780f,"%s: Cached board data file found! Buffer = %p, Len = %d"),
 (0x1f7818,0x1f7836,"%s: no Board data file defined"),
 (0x1f7838,0x1f786e,"BoarddataFileName registry exist failed,  get from DPP"),
 (0x1f7870,0x1f7898,r"\SystemRoot\System32\drivers\qca61x4.bin"),
 (0x1f78a0,0x1f78d5,r"\SystemRoot\System32\drivers\fakeBoardData_AR6320.bin"),
 (0x1f78d8,0x1f7900,r"\SystemRoot\System32\DRIVERS\qwlan30.bin"),
 (0x1f7908,0x1f7931,r"\SystemRoot\System32\DRIVERS\bdwlan30.bin"),
 (0x1f7938,0x1f795b,"%s: Eeprom memory allocation failed"),
 (0x1f7960,0x1f797c,"%s: BMI operation failed: %d"),
 (0x1f7980,0x1f79aa,"Board extended Data download address: 0x%x")]
REG_NEIGHBOURS = [  # CI substrings 'board' or 'registry' among ASCII +/-512 runs
 (0x1f77b0,0x1f77d1,"%s: Configured board data file %s"),
 (0x1f77d8,0x1f780f,"%s: Cached board data file found! Buffer = %p, Len = %d"),
 (0x1f7818,0x1f7836,"%s: no Board data file defined"),
 (0x1f7838,0x1f786e,"BoarddataFileName registry exist failed,  get from DPP"),
 (0x1f78a0,0x1f78d5,r"\SystemRoot\System32\drivers\fakeBoardData_AR6320.bin"),
 (0x1f7980,0x1f79aa,"Board extended Data download address: 0x%x")]
MP_CENTRE = 0x198bb0
MP_QUOTED10 = [  # WIFILANE6 PARAM_QUOTED[:10] re-quote (all starts within +/-512 of MpRead centre)
 (0x198a08,0x198a44,"A","Mp11AllocatStaticConfiguration: Failed to allocate %d bytes."),
 (0x198a48,0x198a7a,"A","Registry: Read %.*S. Use configuration value: %ld."),
 (0x198bb0,0x198bcb,"A","MpReadRegistryConfiguration"),
 (0x198bd0,0x198bff,"A","%s, Open registry failed, used default configs."),
 (0x198c08,0x198c1c,"U","Parameters"),
 (0x198c20,0x198c38,"U","AsfPrintCtrl"),
 (0x198c40,0x198c54,"U","categories"),
 (0x198c58,0x198c6a,"U","verbosity"),
 (0x198cc0,0x198cdd,"A","Unable to Open Configuration."),
 (0x198ce0,0x198d02,"A","Unable to read subkey parameters. ")]
U_HITS = {"Parameters":[0x198c08], "BoardDataFileName":[0x1df8c8],
 "BoardDataCtlFileName":[0x1df888], "DBFileName":[0x1df948], "FWFileName":[0x1df870],
 "MacLocation":[0x1df930], "LoadDppBDF":[0x1df918], "NaNMaxReqs":[0x1df858],
 "BoardDataFilePath":[0x1df8f0]}

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def aruns(data):
    return [(m.start(),m.end(),"A",m.group().decode()) for m in re.finditer(rb"[\x20-\x7e]{4,}",data)]
def uruns(data):
    return [(m.start(),m.end(),"U",m.group().decode("utf-16le")) for m in re.finditer(rb"(?:[\x20-\x7e]\x00){4,}",data)]
def inwin(runs, centre, half=512):
    return [r for r in runs if centre-half <= r[0] <= centre+half]
def classify_region(t):
    if any(n in t for n in NAMES9): return "value-name"
    if "\\" in t: return "path"
    if "%" in t: return "format-or-log"
    return "other"
def classify_ascii(t): return "log-line" if "%" in t else "other"
def byte_hits_u(data, name):
    pat, out, i = name.encode("utf-16le"), [], 0
    while True:
        j = data.find(pat, i)
        if j < 0: return out
        out.append(j); i = j+1

def check_live(expect_region_n=REGION_N):
    datas = {}
    for name,(rel,size,want) in SYS.items():
        p = ROOT/rel
        assert p.exists() and p.stat().st_size==size and sha(p)==want, f"{name} size/sha MATCH"
        datas[name]=p.read_bytes()
        print(f"SHA {name} size={size} sha256={want} MATCH")
    d = datas["qcwlan7150.sys"]
    A, U = aruns(d), uruns(d)
    allruns = sorted(A+U)
    # Task 1: region table (start-in [LO,HI))
    region = [(s,e,t) for s,e,enc,t in U if REGION_LO <= s < REGION_HI]
    assert len(region)==expect_region_n, f"region UTF16 runs x{expect_region_n} (seed mutates this)"
    assert len(region)==REGION_N and region[0]==REGION_FIRST and region[-1]==REGION_LAST, "region first/last exact"
    classes = Counter(classify_region(t) for _,_,t in region)
    assert {k:classes.get(k,0) for k in REGION_CLASSES}==REGION_CLASSES, "region class counts exact"
    quoted = [(s,e,t) for s,e,t in region if classify_region(t)=="value-name"]
    assert quoted==VALUE_QUOTED, "region value-name-containing quoted x8 exact"
    rest = {"path":classes.get("path",0),"format-or-log":classes.get("format-or-log",0),"other":classes.get("other",0)}
    print(f"REGION method=UTF16LE>=4 start-in [{hex(REGION_LO)},{hex(REGION_HI)}) n={len(region)}>60 quote=value-name-only x{len(quoted)}")
    print(f"REGION boundaries first={hex(region[0][0])}..{hex(region[0][1])} {region[0][2]!r} last={hex(region[-1][0])}..{hex(region[-1][1])} {region[-1][2]!r}")
    print("REGION classify precedence value-name(NAMES9 substr)>path('\\\\')>format-or-log('%')>other")
    for s,e,t in quoted: print(f"  REGION-QUOTED {hex(s)}..{hex(e)} value-name {t!r}")
    print(f"REGION rest-by-class path={rest['path']} format-or-log={rest['format-or-log']} other={rest['other']} total={len(region)}")
    # Task 2: seq structure + Registry/Parameters in region/seq
    seq = [(s,e,t) for s,e,t in region if 0x1df858 <= s <= 0x1df960]
    assert seq==VALUE_QUOTED, "seq runs x8 exact @0x1df858..0x1df95c"
    strides=[seq[i][0]-seq[i-1][0] for i in range(1,len(seq))]
    gaps=[seq[i][0]-seq[i-1][1] for i in range(1,len(seq))]
    assert strides==SEQ_STRIDES and gaps==SEQ_GAPS, "seq strides/gaps exact"
    print("SEQ offset,lenchars,stride_from_prev,gap_end_to_next,align8(2*len+2):")
    for i,(s,e,t) in enumerate(seq):
        st = "-" if i==0 else strides[i-1]; gp = "-" if i==0 else gaps[i-1]
        print(f"  SEQ {hex(s)}..{hex(e)} {t!r} len={len(t)} stride={st} gap={gp} align8={((2*len(t)+2+7)//8)*8}")
    print("SEQ verdict: NOT fixed-stride (strides 24,24,64,40,40,24,24) NOT bare-packed (gaps 4,4,24,6,6,4,2); "
          "align8-packed NUL-terminated UTF16LE: stride=align8(2*len+2) every pair except BoardDataCtlFileName->BoardDataFileName "
          "(48 predicted, 64 actual: ASCII 'bdwlctl.bin' @0x1df8b8 fills aligned slot); DBFileName predicted next slot 0x1df960 = ASCII 'data.msc'")
    assert (0x1df8b8,0x1df8c3,"A","bdwlctl.bin") in A and (0x1df960,0x1df968,"A","data.msc") in A, "seq interleaved ASCII slots exact"
    for label,scope in (("region",region),("seq",seq)):
        rc=sum(1 for _,_,t in scope if "\\registry" in t.lower())
        pc=sum(1 for _,_,t in scope if "parameters" in t.lower())
        assert rc==0 and pc==0, f"{label} Registry/Parameters substr CI x0/x0"
        print(f"REGISTRY/PARAMETERS in {label}: \\\\Registry CI x{rc}, Parameters CI substr x{pc} (re-verifies W6 claim, {label} scope)")
    # Task 3a: ASCII +/-512 around 'registry exist failed'
    awin = inwin(A, REG_CENTRE)
    assert awin[16][:1]==(REG_CENTRE,) and awin[16][3].startswith("BoarddataFileName registry"), "centre run is quoted[16]"
    assert [(s,e,t) for s,e,enc,t in awin][9:24]==REG_QUOTED15, "quoted15 = runs[9:24] exact"
    assert len(REG_QUOTED15)==15 and len(REG_QUOTED15)<=15, "quoted x15 <=15"
    aclass = Counter(classify_ascii(r[3]) for r in awin)
    qclass = Counter(classify_ascii(t) for _,_,t in REG_QUOTED15)
    assert len(awin)==28 and aclass=={"log-line":18,"other":10}, "ascii window x28 log18/other10"
    assert qclass=={"log-line":10,"other":5}, "quoted15 log10/other5"
    neigh = [(s,e,t) for s,e,enc,t in awin if "board" in t.lower() or "registry" in t.lower()]
    assert neigh==REG_NEIGHBOURS, "neighbour board/registry tokens x6 exact"
    print(f"ASCIIWIN centre={hex(REG_CENTRE)} +-512 start-in n={len(awin)} log-line(%)x{aclass['log-line']} otherx{aclass['other']}; quoted=runs[9:24] x15 logx{qclass['log-line']} otherx{qclass['other']}")
    for s,e,t in REG_QUOTED15: print(f"  ASCIIWIN-QUOTED {hex(s)}..{hex(e)} {classify_ascii(t)} {t!r}")
    print("ASCIIWIN neighbours (CI 'board'|'registry') x6:")
    for s,e,t in neigh: print(f"  NEIGHBOUR {hex(s)}..{hex(e)} {classify_ascii(t)} {t!r}")
    # Task 3b: MpRead +/-512 re-quote (W6 head)
    mwin = inwin(allruns, MP_CENTRE)
    assert len(mwin)==26, "MpRead combined +-512 runs x26"
    assert mwin[0]==(0x1989c8,0x1989e6,"A","Unable to write configuration."), "MpRead full-window first run exact"
    assert mwin[-1]==(0x198d98,0x198dcd,"A","module = %s, Unable to read subkey categories value. "), "MpRead full-window last run exact"
    assert len(inwin(A,MP_CENTRE))==22, "MpRead ASCII-only +-512 x22"
    assert len(MP_QUOTED10)==10 and len(MP_QUOTED10)<=10, "MpRead quoted x10 <=10"
    assert all(q in mwin for q in MP_QUOTED10), "MpRead quoted W6-first10 subset of +-512 exact"
    assert MP_QUOTED10[0][0]==0x198a08, "MpRead quoted head @0x198a08 == W6 PARAM_QUOTED head"
    print(f"MPREADWIN centre={hex(MP_CENTRE)} +-512 combined n={len(mwin)} ascii-only x22 first={hex(mwin[0][0])} {mwin[0][3]!r}")
    print("MPREAD HEADLINE: NO DRIFT quoted head @0x198a08 matches W6; full-window first run @0x1989c8 differs only by centre shift 0x198c08->0x198bb0")
    for s,e,enc,t in MP_QUOTED10: print(f"  MPREAD-QUOTED {hex(s)}..{hex(e)} {enc} {t!r}")
    # Task 4: whole-file UTF16 value-name alignment
    hits = {n: byte_hits_u(d,n) for n in NAMES9}
    assert hits==U_HITS, "whole-file UTF16 hits x9 names exact"
    ordered = sorted((v[0],n) for n,v in hits.items())
    assert [s for s,_ in ordered]==sorted(v[0] for v in hits.values()), "U hits sorted"
    clustered=[(s,n) for s,n in ordered if REGION_LO <= s < REGION_HI]
    scattered=[(s,n) for s,n in ordered if not (REGION_LO <= s < REGION_HI)]
    assert len(clustered)==8 and scattered==[(0x198c08,"Parameters")], "clustered x8 scattered x1 exact"
    assert all(0x1df858 <= s <= 0x1df960 for s,_ in clustered), "clustered x8 all in seq span too"
    print("UTF16-HITS whole-file sorted (exact-spelling):")
    for s,n in ordered: print(f"  U-HIT {hex(s)} {n} {'in-region[+/-0x1000+seq]' if (s,n) in clustered else 'SCATTERED'}")
    print(f"ALIGNMENT clustered-in-region x{len(clustered)} (seq span too) vs scattered x{len(scattered)}: {scattered}")
    print(f"live OK: {VERDICT}; shas MATCH (qcwlan d0633f09 2604808B, qcsubsys ec282849 784600B); "
          f"region n=202 first@0x1dea60 last@0x1e0840 classes value8/path0/format0/other194; seq strides{SEQ_STRIDES} gaps{SEQ_GAPS} align8-packed; "
          f"Registry/Parameters region x0/x0 seq x0/x0; asciiwin x28 log18/other10 quoted15 log10/other5 neighboursx6; "
          f"MpRead combined x26 quoted10 head@0x198a08 NO-DRIFT; UTF16 hits x9 clustered8 scattered1(Parameters@0x198c08)")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP/"seed-table.txt").write_text(f"{VERDICT}\nmutated region_n {REGION_N}->{REGION_N+1}\n")
            check_live(expect_region_n=REGION_N+1)  # must FAIL
            print("FAIL unexpected: seed passed"); return 1
        check_live()
        assert not TMP.exists(), "scratch absent pre-PASS"
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
