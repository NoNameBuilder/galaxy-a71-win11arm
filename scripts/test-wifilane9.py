#!/usr/bin/env python3
"""WIFILANE9 harness: other194 morphology/reuse + demanded-11 contexts (stdlib only).

Basis (WIFILANE8, scripts/test-wifilane8.py): runs = UTF16LE (?:[\\x20-\\x7e]\\x00){4,} /
ASCII [\\x20-\\x7e]{4,}, start-in window. Region = [0x1de858, 0x1e0858). Region-7 classify
precedence: value-name (NAMES9 substr) > path ('\\') > format-or-log ('%') > other. other194
re-classified first-match: ext ('.bin'|'.dat'|'.mbn' substr, case-insens) > path-sep
('/'|'\\') > pure-identifier (no space) > multi-word (has space) > other-unmatched.

Morphology (Task 1): split_camel splits BEFORE an uppercase char at i>0 iff prev char is
lowercase/digit, or prev is uppercase and next is lowercase (acronym->word, e.g. MP|Global,
TXRX|Dbg). Digits/other chars never start a component (attach to current, e.g. Mask2|G).
Hump count = number of components. Prefix = first component, suffix = last component.
Top10 sort key = (-count, first-occurrence index among other194 in region order).
Near-match: other.lower() substring of NAMES9.lower() or vice-versa, any of NAMES9.

Reuse (Task 2): overlapping byte find step 1, whole file, ASCII bytes + UTF16LE bytes.
region-unique iff fileA==0 and fileU==1 (sole UTF16 hit is the region run itself).
reused-elsewhere otherwise. Examples = first 10 reused strings (region order) having a hit
starting outside region; first-outside offset = min A/U hit start outside [REGION_LO,REGION_HI).

Demanded-11 contexts (Task 3): ASCII hit per DEMANDED_HITS. Window runs = mixed
ASCII>=6 + UTF16>=4 with START in [hit-64, hit+64] inclusive (lane8 start-in convention),
offset-sorted. Primary class over ALL window runs incl. hit run, first-match:
path-present ('/' or '\\' in any run) > format-present ('%' in any run) > identifier-only.
Window has_path/has_pct flags are also logged/asserted (bdwlan30 has both).
wlfw_cal: window = start in [0x1cdc84-128, 0x1cdc84+128]; containing run = run with s<=hit<e.

Boundary (Task 4): gap between consecutive other194 runs = next.start - prev.end.
Seed: --seed writes mutated copy in tmp/phase-wifilane9/, live compare must FAIL rc1.
Scratch removed on exit all modes; normal mode asserts scratch absent. No audit doc.
"""
import hashlib, pathlib, re, shutil, sys
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane9"
VERDICT = "WIFILANE9-OTHER194-HUMP1TO7-SUFFIX-ENABLE14-REUSE165U29R-NEAR0-DEMAND11-FMT7PATH4-WLFWVERIFIED"
QCWLAN = ("vendor/drivers/Drivers/WLAN/qcwlan7150.sys", 2604808,
          "d0633f09a647274126d325a5b3d71d1ec248baa9f20fcf23c78f248a43cc3c16")
NAMES9 = ["Parameters","BoardDataFileName","BoardDataCtlFileName","DBFileName",
          "FWFileName","MacLocation","LoadDppBDF","NaNMaxReqs","BoardDataFilePath"]
REGION_LO, REGION_HI = 0x1de858, 0x1e0858
REGION_N, REGION_FIRST, REGION_LAST = 202, (0x1dea60,0x1dea84,"MPGlobalDebugLevel"), (0x1e0840,0x1e086c,"scoringHtCapsWeightage")
REGION_CLASSES7 = {"value-name":8, "path":0, "format-or-log":0, "other":194}
OTHER_CLASSES = {"ext":0, "path-sep":0, "pure-identifier":194, "multi-word":0, "other-unmatched":0}
# Task 1 morphology (upper-transition split above; ties by first occurrence)
HUMP_DIST = {1:7, 2:27, 3:75, 4:64, 5:14, 6:6, 7:1}
SUFFIX_TOP10 = [("Enable",14),("Thresh",5),("Time",4),("G",4),("Delay",4),
                ("Level",3),("Mode",3),("Offload",3),("Wfd",3),("Print",2)]
PREFIX_TOP10 = [("enable",23),("tx",20),("Enable",8),("roam",8),("rssi",6),
                ("WLM",5),("hi",4),("Rx",3),("link",3),("Tx",3)]
SPLIT_EXAMPLES = {
 "MPGlobalDebugLevel":["MP","Global","Debug","Level"],
 "monitorDataTime":["monitor","Data","Time"],
 "EnablePLR":["Enable","PLR"],
 "TXRXDbgInfoEnable":["TXRX","Dbg","Info","Enable"],
 "chainMask2G":["chain","Mask2","G"],
 "D3TimingOpEnable":["D3","Timing","Op","Enable"],
 "*ReceiveBuffers":["*Receive","Buffers"]}
NEAR_MATCHES = []  # (other_offset, other_text, NAMES9) case-insens substring either direction; x0
# Task 2 reuse over other194 (overlapping byte find, whole file)
REUSE_CLASSES = {"region-unique":165, "reused-elsewhere":29}
REUSE_PATTERNS = {(0,1):165, (0,2):9, (1,1):13, (1,2):1, (2,1):4, (2,2):1, (3,1):1}  # (fileA,fileU)
REUSE_EXAMPLES = [  # first 10 reused-with-outside-hit, region order: (region_off,text,fileA,fileU,first_outside)
 (0x1dea60,"MPGlobalDebugLevel",0,2,0x1922a0),
 (0x1dea88,"MPGlobalDebugComponents",0,2,0x1922c8),
 (0x1deb50,"CoexConfig",2,2,0x1c5c14),
 (0x1ded70,"extapEnable",1,1,0x1c8c74),
 (0x1ded88,"P2pWFDPerf",1,1,0x1ca991),
 (0x1def00,"ApplyFWConfigWithClientNum",1,1,0x1f5fab),
 (0x1def38,"IdlePowerSave",2,1,0x1c6c8f),
 (0x1def58,"ProtocolPowerSave",2,1,0x1c6ca1),
 (0x1df0c8,"enableRscOffload",1,1,0x1d842a),
 (0x1dfa18,"TxBatchSize",2,1,0x1930d8)]
REUSE_NO_OUTSIDE = [(0x1df328,"testMediaStreamEnable",0,2), (0x1e01f0,"rssiThreshDiff",0,2),
                    (0x1e0680,"txRateChangeThresh",0,2), (0x1e06a8,"linkMonitorFreq",0,2)]
# Task 3 demanded-11 (bdwlctl.bin excluded: it is region; these are outside-region names)
DEMAND11 = ["codeswap.bin","otp.bin","otp_AR9888v1.bin","otp_AR9888v2.bin","otp_AR6320.bin",
            "utf_4100016c.bin","utf.bin","qca61x4.bin","fakeBoardData_AR6320.bin",
            "qwlan30.bin","bdwlan30.bin"]
DEMAND11_HITS = {"codeswap.bin":0x1f74d0, "otp.bin":0x1f7630, "otp_AR9888v1.bin":0x1f7638,
 "otp_AR9888v2.bin":0x1f7650, "otp_AR6320.bin":0x1f7668, "utf_4100016c.bin":0x1f7710,
 "utf.bin":0x1f7728, "qca61x4.bin":0x1f788d, "fakeBoardData_AR6320.bin":0x1f78bd,
 "qwlan30.bin":0x1f78f5, "bdwlan30.bin":0x1f7925}
DEMAND11_WINDOWS = {
 "codeswap.bin":[(0x1f74d0,0x1f74dc,"A","codeswap.bin"),(0x1f74e0,0x1f74fb,"A","ol_setup_firmware_code_swap"),(0x1f7500,0x1f752a,"A","%s: failed to  get firmware code swap file")],
 "otp.bin":[(0x1f7600,0x1f7614,"A","ol_transfer_bin_file"),(0x1f7618,0x1f762d,"A","%s: Unknown file type"),(0x1f7630,0x1f7637,"A","otp.bin"),(0x1f7638,0x1f7648,"A","otp_AR9888v1.bin"),(0x1f7650,0x1f7660,"A","otp_AR9888v2.bin"),(0x1f7668,0x1f7676,"A","otp_AR6320.bin")],
 "otp_AR9888v1.bin":[(0x1f7600,0x1f7614,"A","ol_transfer_bin_file"),(0x1f7618,0x1f762d,"A","%s: Unknown file type"),(0x1f7630,0x1f7637,"A","otp.bin"),(0x1f7638,0x1f7648,"A","otp_AR9888v1.bin"),(0x1f7650,0x1f7660,"A","otp_AR9888v2.bin"),(0x1f7668,0x1f7676,"A","otp_AR6320.bin"),(0x1f7678,0x1f768f,"A","%s: no otp file defined")],
 "otp_AR9888v2.bin":[(0x1f7618,0x1f762d,"A","%s: Unknown file type"),(0x1f7630,0x1f7637,"A","otp.bin"),(0x1f7638,0x1f7648,"A","otp_AR9888v1.bin"),(0x1f7650,0x1f7660,"A","otp_AR9888v2.bin"),(0x1f7668,0x1f7676,"A","otp_AR6320.bin"),(0x1f7678,0x1f768f,"A","%s: no otp file defined")],
 "otp_AR6320.bin":[(0x1f7630,0x1f7637,"A","otp.bin"),(0x1f7638,0x1f7648,"A","otp_AR9888v1.bin"),(0x1f7650,0x1f7660,"A","otp_AR9888v2.bin"),(0x1f7668,0x1f7676,"A","otp_AR6320.bin"),(0x1f7678,0x1f768f,"A","%s: no otp file defined"),(0x1f7698,0x1f76a8,"A","%s: otp file %wZ")],
 "utf_4100016c.bin":[(0x1f76d8,0x1f770d,"A","%s: Cached firmware file found! Buffer = %p, Len = %d"),(0x1f7710,0x1f7720,"A","utf_4100016c.bin"),(0x1f7728,0x1f772f,"A","utf.bin"),(0x1f7730,0x1f7750,"A","%s: no UTF firmware file defined")],
 "utf.bin":[(0x1f7710,0x1f7720,"A","utf_4100016c.bin"),(0x1f7728,0x1f772f,"A","utf.bin"),(0x1f7730,0x1f7750,"A","%s: no UTF firmware file defined"),(0x1f7758,0x1f7774,"A","%s: no firmware file defined")],
 "qca61x4.bin":[(0x1f7870,0x1f7898,"A","\\SystemRoot\\System32\\drivers\\qca61x4.bin"),(0x1f78a0,0x1f78d5,"A","\\SystemRoot\\System32\\drivers\\fakeBoardData_AR6320.bin")],
 "fakeBoardData_AR6320.bin":[(0x1f78a0,0x1f78d5,"A","\\SystemRoot\\System32\\drivers\\fakeBoardData_AR6320.bin"),(0x1f78d8,0x1f7900,"A","\\SystemRoot\\System32\\DRIVERS\\qwlan30.bin")],
 "qwlan30.bin":[(0x1f78d8,0x1f7900,"A","\\SystemRoot\\System32\\DRIVERS\\qwlan30.bin"),(0x1f7908,0x1f7931,"A","\\SystemRoot\\System32\\DRIVERS\\bdwlan30.bin")],
 "bdwlan30.bin":[(0x1f7908,0x1f7931,"A","\\SystemRoot\\System32\\DRIVERS\\bdwlan30.bin"),(0x1f7938,0x1f795b,"A","%s: Eeprom memory allocation failed"),(0x1f7960,0x1f797c,"A","%s: BMI operation failed: %d")]}
DEMAND11_FLAGS = {"codeswap.bin":(False,True), "otp.bin":(False,True), "otp_AR9888v1.bin":(False,True),
 "otp_AR9888v2.bin":(False,True), "otp_AR6320.bin":(False,True), "utf_4100016c.bin":(False,True),
 "utf.bin":(False,True), "qca61x4.bin":(True,False), "fakeBoardData_AR6320.bin":(True,False),
 "qwlan30.bin":(True,False), "bdwlan30.bin":(True,True)}  # (has_path_sep, has_pct) over all window runs
DEMAND11_CLASS = {n:("path-present" if DEMAND11_FLAGS[n][0] else "format-present") for n in DEMAND11}
WLFW_HIT = 0x1cdc84
WLFW_RUN = (0x1cdc80,0x1cdca6,"U","%swlfw_cal_%02d.bin")
WLFW_WINDOW128 = [
 (0x1cdc10,0x1cdc42,"A","%s: msg_id 0x%x, PMIC XO calibration store message"),
 (0x1cdc48,0x1cdc59,"A","%s: value 0x%2.2x"),
 (0x1cdc60,0x1cdc77,"A","%s: Invalid msg_id 0x%x"),
 (0x1cdc80,0x1cdca6,"U","%swlfw_cal_%02d.bin"),
 (0x1cdca8,0x1cdcbc,"A","wlfw_build_cal_table"),
 (0x1cdcc0,0x1cdcd0,"A","%s: not read %ls"),
 (0x1cdcd8,0x1cdceb,"A","%s:read %ls, len %d"),
 (0x1cdcf0,0x1cdd12,"A","wlfw_get_pmic_xo_cal_data_from_DPP")]
# Task 4 boundary
OTHER_FIRST, OTHER_LAST = (0x1dea60,0x1dea84,"MPGlobalDebugLevel"), (0x1e0840,0x1e086c,"scoringHtCapsWeightage")
SPAN_BYTES = 7692  # OTHER_LAST.end - OTHER_FIRST.start
MAX_GAP = (286, (0x1df830,0x1df852,"bugcheckInMemLeak"), (0x1df970,0x1df990,"D3TimingOpEnable"))

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def aruns(data, min_n=4):
    return [(m.start(),m.end(),"A",m.group().decode()) for m in re.finditer(rb"[\x20-\x7e]{%d,}" % min_n, data)]
def uruns(data):
    return [(m.start(),m.end(),"U",m.group().decode("utf-16le")) for m in re.finditer(rb"(?:[\x20-\x7e]\x00){4,}", data)]
def classify_region7(t):
    if any(n in t for n in NAMES9): return "value-name"
    if "\\" in t: return "path"
    if "%" in t: return "format-or-log"
    return "other"
def classify_other8(t):
    low = t.lower()
    if ".bin" in low or ".dat" in low or ".mbn" in low: return "ext"
    if "/" in t or "\\" in t: return "path-sep"
    if " " not in t: return "pure-identifier"
    if " " in t: return "multi-word"
    return "other-unmatched"
def split_camel(s):
    out, start = [], 0
    for i in range(1, len(s)):
        if s[i].isupper() and (s[i-1].islower() or s[i-1].isdigit()
                               or (s[i-1].isupper() and i+1 < len(s) and s[i+1].islower())):
            out.append(s[start:i]); start = i
    out.append(s[start:]); return out
def top10(comps, idx):
    cnt, first = Counter(), {}
    for oi, c in enumerate(comps):
        tok = c[idx]; cnt[tok] += 1; first.setdefault(tok, oi)
    return sorted(cnt.items(), key=lambda kv: (-kv[1], first[kv[0]]))[:10]
def byte_hits(data, name, enc):
    pat, out, i = (name.encode() if enc == "A" else name.encode("utf-16le")), [], 0
    while True:
        j = data.find(pat, i)
        if j < 0: return out
        out.append(j); i = j + 1
def context_class(runs):
    if any("/" in t or "\\" in t for *_, t in runs): return "path-present"
    if any("%" in t for *_, t in runs): return "format-present"
    return "identifier-only"

def check_live(expect_region_n=REGION_N):
    rel, size, want = QCWLAN
    p = ROOT / rel
    assert p.exists() and p.stat().st_size == size and sha(p) == want, "qcwlan7150.sys size/sha MATCH"
    print(f"SHA qcwlan7150.sys size={size} sha256={want} MATCH")
    d = p.read_bytes()
    A6, U = aruns(d, 6), uruns(d)
    # Basis re-walk (lane8): region + other194
    region = [(s,e,t) for s,e,enc,t in U if REGION_LO <= s < REGION_HI]
    assert len(region) == expect_region_n, f"region UTF16 runs x{expect_region_n} (seed mutates this)"
    assert len(region) == REGION_N and region[0] == REGION_FIRST and region[-1] == REGION_LAST, "region first/last exact"
    c7 = Counter(classify_region7(t) for _,_,t in region)
    assert {k:c7.get(k,0) for k in REGION_CLASSES7} == REGION_CLASSES7, "region7 class counts exact"
    other = [(s,e,t) for s,e,t in region if classify_region7(t) == "other"]
    assert len(other) == 194, "other194 exact"
    c8 = Counter(classify_other8(t) for _,_,t in other)
    assert {k:c8.get(k,0) for k in OTHER_CLASSES} == OTHER_CLASSES, "other8 pure-identifier194 exact"
    print(f"REGION n={len(region)} other194 pure-identifier={c8.get('pure-identifier',0)} (lane8 basis re-walk)")
    # Task 1: morphology
    comps = [split_camel(t) for _,_,t in other]
    for txt, want in SPLIT_EXAMPLES.items():
        assert split_camel(txt) == want, f"split_camel example {txt!r}"
    hump = {k:v for k,v in sorted(Counter(len(c) for c in comps).items())}
    assert hump == HUMP_DIST, "hump-count distribution exact"
    suf, pre = top10(comps, -1), top10(comps, 0)
    assert suf == SUFFIX_TOP10, "suffix top10 exact (ties by first occurrence)"
    assert pre == PREFIX_TOP10, "prefix top10 exact (ties by first occurrence)"
    print("MORPH method=split-before-uppercase(prev lower/digit, or prev-upper & next-lower acronym boundary); "
          "digits attach to current component; hump=#components; top10 sort=(-count, first-occurrence in region order)")
    print(f"  HUMP dist (humps:count) = {hump}")
    print(f"  SUFFIX top10 (last component) = {suf}")
    print(f"  PREFIX top10 (first component) = {pre}")
    print(f"  SPLIT-EX {SPLIT_EXAMPLES}")
    near = [(s,t,n) for s,e,t in other for n in NAMES9 if t.lower() in n.lower() or n.lower() in t.lower()]
    assert near == NEAR_MATCHES, "case-insensitive near-match vs NAMES9 x0 exact"
    print(f"  NEAR-MATCH vs NAMES9 (CI substring either direction, full strings) x{len(near)}: {near}")
    # Task 2: whole-file reuse
    info = []  # (region_off, text, A_count, U_count, first_outside|None)
    for s,e,t in other:
        ah, uh = byte_hits(d, t, "A"), byte_hits(d, t, "U")
        assert s in uh, "region UTF16 run present in whole-file byte hits"
        outside = sorted(x for x in ah+uh if not (REGION_LO <= x < REGION_HI))
        info.append((s, t, len(ah), len(uh), outside[0] if outside else None,
                     ah, uh))
    patterns = dict(Counter((a,u) for _,_,a,u,_,_,_ in info))
    classes = {"region-unique": sum(1 for _,_,a,u,_,_,_ in info if a == 0 and u == 1),
               "reused-elsewhere": sum(1 for _,_,a,u,_,_,_ in info if not (a == 0 and u == 1))}
    assert patterns == REUSE_PATTERNS, "reuse (fileA,fileU) pattern counts exact"
    assert classes == REUSE_CLASSES, "reuse class counts exact"
    assert all(uh == [s] for s,t,a,u,_,_,uh in info if a == 0 and u == 1), "region-unique sole UTF16 hit = region run"
    examples = [(s,t,a,u,o) for s,t,a,u,o,_,_ in info if o is not None
                and not (a == 0 and u == 1)][:10]
    assert examples == REUSE_EXAMPLES, "reused examples first10-with-outside exact"
    no_outside = [(s,t,a,u) for s,t,a,u,o,_,_ in info if o is None and not (a == 0 and u == 1)]
    assert no_outside == REUSE_NO_OUTSIDE, "reused-without-outside-hit x4 exact"
    print(f"REUSE overlapping byte-find whole file (A=ASCII,U=UTF16LE): classes={classes} patterns(A,U)={patterns}")
    print("  REUSE-EX first10 reused-with-outside-hit (region order): (region_off,text,fileA,fileU,first_outside_off)")
    for s,t,a,u,o in examples: print(f"    REUSE-EX {hex(s)} {t!r} A={a} U={u} first_outside={hex(o)}")
    print(f"  REUSE-NO-OUTSIDE x{len(no_outside)} (2nd UTF16 hit inside region): "
          f"{[(hex(s),t,a,u) for s,t,a,u in no_outside]}")
    # Task 3: demanded-11 contexts +-64 start-in window
    mix = sorted(A6 + U)
    for name in DEMAND11:
        ah = byte_hits(d, name, "A")
        assert ah == [DEMAND11_HITS[name]], f"{name} sole ASCII hit exact"
        assert byte_hits(d, name, "U") == [], f"{name} UTF16 hits x0 exact"
        h = ah[0]
        win = [r for r in mix if h-64 <= r[0] <= h+64]
        assert len(win) <= 8, f"{name} window +-64 runs x<=8"
        assert win == DEMAND11_WINDOWS[name], f"{name} window +-64 runs exact"
        flags = (any("/" in t or "\\" in t for *_,t in win), any("%" in t for *_,t in win))
        assert flags == DEMAND11_FLAGS[name], f"{name} window flags (has_path,has_pct) exact"
        cls = context_class(win)
        assert cls == DEMAND11_CLASS[name], f"{name} context class exact"
        print(f"DEMAND11 {name} @{hex(h)} class={cls} has_path={flags[0]} has_pct={flags[1]} "
              f"window_startin_pm64 x{len(win)}:")
        for s,e,enc,t in win: print(f"    WIN {hex(s)}..{hex(e)} {enc} {t!r}")
    # Task 3b: wlfw_cal re-verify +-128
    assert byte_hits(d, "wlfw_cal", "A") == [] and byte_hits(d, "wlfw_cal", "U") == [WLFW_HIT], "wlfw_cal file A0/U1 @0x1cdc84 exact"
    containing = [r for r in U if r[0] <= WLFW_HIT < r[1]]
    assert containing == [WLFW_RUN], "wlfw_cal containing UTF16 run exact"
    win128 = [r for r in mix if WLFW_HIT-128 <= r[0] <= WLFW_HIT+128]
    assert len(win128) <= 10 and win128 == WLFW_WINDOW128, "wlfw +-128 runs x8 exact <=10"
    print(f"WLFW re-verify hit U1 @{hex(WLFW_HIT)} containing-run={WLFW_RUN[3]!r} "
          f"(run {hex(WLFW_RUN[0])}..{hex(WLFW_RUN[1])} {WLFW_RUN[2]}); window +-128 start-in x{len(win128)}:")
    for s,e,enc,t in win128: print(f"    WLFW-WIN {hex(s)}..{hex(e)} {enc} {t!r}")
    # Task 4: boundary / contiguity
    assert other[0] == OTHER_FIRST and other[-1] == OTHER_LAST, "other194 first/last exact"
    gaps = [(other[i+1][0]-other[i][1], other[i], other[i+1]) for i in range(len(other)-1)]
    maxgap = max(gaps)
    assert maxgap == MAX_GAP, "other194 max gap (next.start-prev.end) exact"
    assert sum(1 for g,_,_ in gaps if g > 8) == 1, "other194 gaps >8B x1 (the max gap only)"
    span = OTHER_LAST[1] - OTHER_FIRST[0]
    assert span == SPAN_BYTES, "other194 span bytes exact"
    print(f"BOUNDARY other194 first={hex(OTHER_FIRST[0])}..{hex(OTHER_FIRST[1])} {OTHER_FIRST[2]!r} "
          f"last={hex(OTHER_LAST[0])}..{hex(OTHER_LAST[1])} {OTHER_LAST[2]!r} span={span}B "
          f"[{hex(OTHER_FIRST[0])},{hex(OTHER_LAST[1])}) contiguous-table except one gap:")
    print(f"  MAXGAP {maxgap[0]}B between {hex(maxgap[1][0])}..{hex(maxgap[1][1])} {maxgap[1][2]!r} "
          f"and {hex(maxgap[2][0])}..{hex(maxgap[2][1])} {maxgap[2][2]!r}; all other 192 gaps <=8B")
    print(f"live OK: {VERDICT}; sha MATCH d0633f09 2604808B; other194 hump dist {hump}; "
          f"suffix top3 {suf[:3]}; reuse unique165/reused29; near0; demand11 fmt7/path4; wlfw fmt verified")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed-table.txt").write_text(f"{VERDICT}\nmutated region_n {REGION_N}->{REGION_N+1}\n")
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
