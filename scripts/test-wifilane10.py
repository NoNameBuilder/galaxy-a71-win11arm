#!/usr/bin/env python3
"""WIFILANE10 harness: demanded-11 full runs + reused29 contexts + families + fuzz (stdlib only).

Bases quoted: scripts/test-wifilane9.py imported for uruns/classify_region7/classify_other8/
split_camel/byte_hits/NAMES9/REGION_LO/REGION_HI (region [0x1de858,0x1e0858), other194,
reuse method: region-unique iff fileA==0 and fileU==1). scripts/test-wifilane9-fuzz.py imported
for mut_region generator (kinds 0..6: byte-flips, utf16-breaking-odd-bytes, zero-span,
random-span, truncation, utf16-token-overwrite, span-shuffle) + per-case violation collection.
Demanded hit offsets basis: WIFILANE8 DEMANDED_HITS.

Task1 extractor: maximal printable-ASCII run containing hit = expand both ways while
0x20<=byte<=0x7e. No minimum imposed by expansion (fuzz: hit byte non-printable/out-of-range
-> empty run, class 'none'); baseline asserts run len>=4 (actual min 7). Placeholders =
re.findall(r'%[-+0-9.*]*[A-Za-z%]', run). Path segments = non-empty re.split(r'[\\\\/]', run).
Run class first-match: format-present ('%' in run) > path-present ('\\\\' or '/' in run) >
plain-filename-only. bdwlctl.bin is control (region hit @0x1df8b8).

Task2 reused29: other194 entries not (A0,U1) by overlapping byte-find whole file (A=ASCII,
U=UTF16LE). First outside-region hit = min(start) outside region among A+U hits, form A/U at
that offset; 4 rows have none (2nd UTF16 hit inside region only). Table sorted by string
(Python codepoint order). Contexts: first10 by that sort, window = mixed ASCII>=6+UTF16>=4
runs with START in [first_outside-64, first_outside+64] inclusive (lane8/9 start-in convention),
assert <=6 runs. Context classes present (case-sensitive substrings, in this order):
'Parameters', 'Registry', '\\\\', '%'; log 'none' if empty tuple.

Task3 families over other194 (region order): tx-family re.match(r'(?i)tx', t),
enable-family re.match(r'(?i)enable', t) — i.e. lowercased startswith, any case mix.
Overlap = runs matching both. NOTE cap discrepancy: combined families x57 > task cap
'x40 quoted'; quoted subset = first 40 combined-family strings in region order, remaining
17 unquoted (stated in log). Tx token top5: lane9 split_camel, sort (-count, first occurrence
within tx-family region order), separately for prefix (first) and suffix (last) component;
all tx suffixes count x1 (asserted distinct count).

Task4 fuzz: Random(0x10)=16 single rng consumed region cases 0..9 then demanded-window cases
10..19 (20 total), mut_region kinds i%7 from fuzz9 basis, scratch copies only. Region cases:
ctx = region slice, identifier classifier on slice + extractor at bdwlctl rel offset.
Demanded cases: ctx = orig file[hit-256:hit+256] per demanded name in order, extractor at
rel 256 + identifier classifier sanity on buffer. Per case: readback==mutated, no unhandled
exception (violations collected), elapsed<=2s, n_runs<=len//8, class sums==totals, extractor
run within buffer, class in {format-present,path-present,plain-filename-only,none},
placeholders/segments bounded by run length. Baseline (unmutated) asserts Task1-3 headline
counts verbatim before fuzz. --seed: baseline region_n mutated -> FAIL rc1.
Scratch ONLY tmp/phase-wifilane10/, removed all modes; normal asserts absent. No audit doc.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane10"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane9 = _load("test_wifilane9", "test-wifilane9.py")
fuzz9 = _load("test_wifilane9_fuzz", "test-wifilane9-fuzz.py")
uruns, classify_region7, classify_other8, split_camel, byte_hits = (
    lane9.uruns, lane9.classify_region7, lane9.classify_other8, lane9.split_camel, lane9.byte_hits)
REGION_LO, REGION_HI = lane9.REGION_LO, lane9.REGION_HI
mut_region, REGION_KINDS = fuzz9.mut_region, fuzz9.REGION_KINDS
VERDICT = "WIFILANE10-DEMAND11-PLAIN7PATH4-NOPH-REUSED29-FAMTX24EN33-FUZZ20-0VIOL"
QCWLAN = ("vendor/drivers/Drivers/WLAN/qcwlan7150.sys", 2604808,
          "d0633f09a647274126d325a5b3d71d1ec248baa9f20fcf23c78f248a43cc3c16")
DEMAND11 = ["codeswap.bin","otp.bin","otp_AR9888v1.bin","otp_AR9888v2.bin","otp_AR6320.bin",
            "utf_4100016c.bin","utf.bin","qca61x4.bin","fakeBoardData_AR6320.bin",
            "qwlan30.bin","bdwlan30.bin"]
# name -> (hit_off, run_start, run_end, run_text, run_class, placeholders, segments)
DEMAND11_RUNS = {
 "codeswap.bin":(0x1f74d0,0x1f74d0,0x1f74dc,"codeswap.bin","plain-filename-only",(),("codeswap.bin",)),
 "otp.bin":(0x1f7630,0x1f7630,0x1f7637,"otp.bin","plain-filename-only",(),("otp.bin",)),
 "otp_AR9888v1.bin":(0x1f7638,0x1f7638,0x1f7648,"otp_AR9888v1.bin","plain-filename-only",(),("otp_AR9888v1.bin",)),
 "otp_AR9888v2.bin":(0x1f7650,0x1f7650,0x1f7660,"otp_AR9888v2.bin","plain-filename-only",(),("otp_AR9888v2.bin",)),
 "otp_AR6320.bin":(0x1f7668,0x1f7668,0x1f7676,"otp_AR6320.bin","plain-filename-only",(),("otp_AR6320.bin",)),
 "utf_4100016c.bin":(0x1f7710,0x1f7710,0x1f7720,"utf_4100016c.bin","plain-filename-only",(),("utf_4100016c.bin",)),
 "utf.bin":(0x1f7728,0x1f7728,0x1f772f,"utf.bin","plain-filename-only",(),("utf.bin",)),
 "qca61x4.bin":(0x1f788d,0x1f7870,0x1f7898,"\\SystemRoot\\System32\\drivers\\qca61x4.bin","path-present",(),("SystemRoot","System32","drivers","qca61x4.bin")),
 "fakeBoardData_AR6320.bin":(0x1f78bd,0x1f78a0,0x1f78d5,"\\SystemRoot\\System32\\drivers\\fakeBoardData_AR6320.bin","path-present",(),("SystemRoot","System32","drivers","fakeBoardData_AR6320.bin")),
 "qwlan30.bin":(0x1f78f5,0x1f78d8,0x1f7900,"\\SystemRoot\\System32\\DRIVERS\\qwlan30.bin","path-present",(),("SystemRoot","System32","DRIVERS","qwlan30.bin")),
 "bdwlan30.bin":(0x1f7925,0x1f7908,0x1f7931,"\\SystemRoot\\System32\\DRIVERS\\bdwlan30.bin","path-present",(),("SystemRoot","System32","DRIVERS","bdwlan30.bin"))}
DEMAND11_CLASS_COUNTS = {"plain-filename-only":7, "path-present":4, "format-present":0}
CONTROL_RUN = (0x1df8b8,0x1df8b8,0x1df8c3,"bdwlctl.bin","plain-filename-only",(),("bdwlctl.bin",))
# reused29 sorted by string (codepoint): (text, region_off, fileA, fileU, first_out_off|None, form|None, 2nd_region_U_off|None)
REUSED29 = [
 ("ApplyFWConfigWithClientNum",0x1def00,1,1,0x1f5fab,"A",None),("BIPEnable",0x1dfc08,1,1,0x18e9cc,"A",None),
 ("ClaimACForMSA0",0x1dfff0,0,2,0x1ce6f8,"U",None),("CoexConfig",0x1deb50,2,2,0x1c5c14,"A",None),
 ("DFSEnhancement",0x1dfc20,2,1,0x18e9ec,"A",None),("ForceDisableStaScan",0x1e0748,1,1,0x1ca863,"A",None),
 ("IdlePowerSave",0x1def38,2,1,0x1c6c8f,"A",None),("KeepAlivePatternNum",0x1dfc80,1,1,0x19edba,"A",None),
 ("MPGlobalDebugComponents",0x1dea88,0,2,0x1922c8,"U",None),("MPGlobalDebugLevel",0x1dea60,0,2,0x1922a0,"U",None),
 ("MSA0ReclaimDelay",0x1e0010,0,2,0x1ce718,"U",None),("MaxTxPower",0x1dfc40,1,2,0x1e31c6,"U",None),
 ("P2pWFDPerf",0x1ded88,1,1,0x1ca991,"A",None),("PmicXOValue",0x1dfe40,0,2,0x1cd9a0,"U",None),
 ("ProtocolPowerSave",0x1def58,2,1,0x1c6ca1,"A",None),("RejuvenateMask",0x1dfd60,3,1,0x19eebc,"A",None),
 ("SwRetry",0x1dff30,1,1,0x193462,"A",None),("TxBatchSize",0x1dfa18,2,1,0x1930d8,"A",None),
 ("WlanLocationClient",0x1dfaf0,1,1,0x1f1318,"A",None),("enableRandomizeScanChannelList",0x1dfde0,1,1,0x19fe46,"A",None),
 ("enableRscOffload",0x1df0c8,1,1,0x1d842a,"A",None),("extapEnable",0x1ded70,1,1,0x1c8c74,"A",None),
 ("fwVersion",0x1dff90,1,1,0x1947e6,"A",None),("linkMonitorFreq",0x1e06a8,0,2,None,None,0x1df2c8),
 ("maxBssListIdicateSize",0x1e0620,1,1,0x18b60d,"A",None),("roamChannelListType",0x1e04c8,1,1,0x18d79c,"A",None),
 ("rssiThreshDiff",0x1e01f0,0,2,None,None,0x1e07a0),("testMediaStreamEnable",0x1df328,0,2,None,None,0x1df2f0),
 ("txRateChangeThresh",0x1e0680,0,2,None,None,0x1df298)]
# first10 reused sorted-by-string contexts: text -> (classes_present, window runs)
REUSED_CTX = {
 "ApplyFWConfigWithClientNum":(("%",),[(0x1f5f70,0x1f5f7c,"A","pMpConfParam"),(0x1f5f80,0x1f5fa5,"A","%s FTM mode, support less client (%d)"),(0x1f5fa8,0x1f5fe1,"A","%s ApplyFWConfigWithClientNum = %d, supportClientNum = %d")]),
 "BIPEnable":(("%",),[(0x18e9c8,0x18e9e1,"A","%s: BIPEnable value is %d"),(0x18e9e8,0x18ea06,"A","%s: DFSEnhancement value is %d"),(0x18ea08,0x18ea4f,"A","%s: iv_rssi_cat_gap:%d iv_roam_prefer_5ghz:%d iv_connect_rssi_thresh:%d")]),
 "ClaimACForMSA0":(("%",),[(0x1ce6c0,0x1ce6d3,"A","%s: already claimed"),(0x1ce6d8,0x1ce6f6,"A","%s: v 0x%llx, p 0x%llx, len %d"),(0x1ce6f8,0x1ce714,"U","ClaimACForMSA0"),(0x1ce718,0x1ce738,"U","MSA0ReclaimDelay")]),
 "CoexConfig":(("%",),[(0x1c5bf0,0x1c5c09,"A","%s, Qmux:: CancelIrp %p. "),(0x1c5c10,0x1c5c2d,"A","QmuxCoexConfigWorkItemRoutine"),(0x1c5c30,0x1c5c4c,"A","Qmux:: %s: devhandle is NULL"),(0x1c5c50,0x1c5c74,"A","Qmux:: %s: wait coex mutex timeout! ")]),
 "DFSEnhancement":(("%",),[(0x18e9c8,0x18e9e1,"A","%s: BIPEnable value is %d"),(0x18e9e8,0x18ea06,"A","%s: DFSEnhancement value is %d"),(0x18ea08,0x18ea4f,"A","%s: iv_rssi_cat_gap:%d iv_roam_prefer_5ghz:%d iv_connect_rssi_thresh:%d")]),
 "ForceDisableStaScan":((),[(0x1ca848,0x1ca87c,"A","Task_scan not supported in ForceDisableStaScan mode."),(0x1ca880,0x1ca8d4,"A","Task_scan can't be made, p2p is in high available listen, should not be interrupted.")]),
 "IdlePowerSave":(("%",),[(0x1c6cb8,0x1c6cd9,"A","Write PCI CFG address 0x%x = 0x%x")]),
 "KeepAlivePatternNum":(("%",),[(0x19ed88,0x19eda6,"A","Port11GetNATkeepAlivePatternId"),(0x19eda8,0x19ede3,"A","%s: PortType: %d, KeepAlivePatternNum : %d, pattern_id: %d."),(0x19ede8,0x19ee04,"A","Port11UpdateGlobalConnStatus")]),
 "MPGlobalDebugComponents":((),[(0x1922a0,0x1922c4,"U","MPGlobalDebugLevel"),(0x1922c8,0x1922f6,"U","MPGlobalDebugComponents"),(0x1922f8,0x192320,"U","GlobalDebugLogOutput")]),
 "MPGlobalDebugLevel":(("%",),[(0x192260,0x19227e,"A","%s - U11_PROT_EVENT_IND_RX_FRM"),(0x192280,0x19229d,"A","%02x:%02x:%02x:%02x:%02x:%02x"),(0x1922a0,0x1922c4,"U","MPGlobalDebugLevel"),(0x1922c8,0x1922f6,"U","MPGlobalDebugComponents")])}
FAM_COUNTS = {"tx":24, "enable":33, "overlap":0, "combined":57}
FAM_QUOTED40 = ['EnablePLR', 'EnableRegisterAccessPrint', 'EnableBeLatency', 'EnableExtLdo', 'TXRXDbgInfoEnable', 'EnableUpdateRSSI', 'EnableSmartGO', 'EnableHardwareRFKill', 'enableRssiRoaming', 'enableTCPChkSumOffload', 'enableTsoOffload', 'enableRscOffload', 'enableTxMockScatterGather', 'enableActionFrame', 'enableSuspectNblCrash', 'enableHessidConnection', 'txRateChangeThreshWfd', 'enableTxThrottling', 'txThrottlingMapPerf0', 'txThrottlingMapPerf1to9', 'txThrottlingMapPerf10to19', 'txThrottlingMapPerf20to29', 'txThrottlingMapPerf30to39', 'txThrottlingMapPerf40to49', 'txThrottlingMapPerf50to59', 'txThrottlingMapPerf60to69', 'txThrottlingMapPerf70to79', 'txThrottlingMapPerf80to89', 'txThrottlingMapPerf90to99', 'txThrottlingWindowWidthMs', 'txThrottlingTotalWindows', 'txThrottlingWindowsLevel0', 'txThrottlingWindowsLevel1', 'txThrottlingWindowsLevel2', 'txThrottlingWindowsLevel3', 'txThrottlingWindowsLevel4', 'enableDMAv3', 'enableSMMU', 'TxBatchSize', 'enableMacRandom']
TX_PREFIX_TOP5 = [("tx",20),("Tx",3),("TXRX",1)]
TX_SUFFIX_TOP5 = [("Enable",1),("Wfd",1),("Perf0",1),("Perf1to9",1),("Perf10to19",1)]
FUZZ_SEED, N_FUZZ, CASE_MAX_S = 0x10, 20, 2.0

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def aruns6(data):
    return [(m.start(),m.end(),"A",m.group().decode()) for m in re.finditer(rb"[\x20-\x7e]{6,}", data)]
def maximal_ascii_run(data, off):
    if off < 0: return (0, 0, "")
    if off >= len(data): return (len(data), len(data), "")
    if not (0x20 <= data[off] <= 0x7e): return (off, off, "")
    s = off
    while s > 0 and 0x20 <= data[s-1] <= 0x7e: s -= 1
    e = off
    while e < len(data) and 0x20 <= data[e] <= 0x7e: e += 1
    return (s, e, data[s:e].decode())
def placeholders(t): return tuple(re.findall(r"%[-+0-9.*]*[A-Za-z%]", t))
def path_segments(t): return tuple(x for x in re.split(r"[\\/]", t) if x)
def run_class(t):
    if "%" in t: return "format-present"
    if "\\" in t or "/" in t: return "path-present"
    if t: return "plain-filename-only"
    return "none"
def context_classes(runs):
    out = []
    if any("Parameters" in t for *_, t in runs): out.append("Parameters")
    if any("Registry" in t for *_, t in runs): out.append("Registry")
    if any("\\" in t for *_, t in runs): out.append("\\")
    if any("%" in t for *_, t in runs): out.append("%")
    return tuple(out)
def classifier_sanity(data):
    runs = uruns(data); n = len(runs)
    assert n <= len(data)//8, "n_runs <= len//8 region-derived bound"
    assert all(runs[k][1] <= runs[k+1][0] for k in range(n-1)), "runs sorted/non-overlapping"
    c7 = Counter(classify_region7(t) for *_, t in runs)
    assert sum(c7.values()) == n, "region7 sums == total"
    others = [t for *_, t in runs if classify_region7(t) == "other"]
    c8 = Counter(classify_other8(t) for t in others)
    assert sum(c8.values()) == len(others), "other8 sums == other total"
    return n, len(others)
def extractor_sanity(data, off):
    s, e, t = maximal_ascii_run(data, off)
    assert 0 <= s <= e <= len(data), "extractor run in-buffer"
    if t: assert s <= off < e and all(0x20 <= b <= 0x7e for b in data[s:e]), "extractor run printable, contains hit"
    ph, seg, cls = placeholders(t), path_segments(t), run_class(t)
    assert cls in {"format-present","path-present","plain-filename-only","none"}, "extractor class sane"
    assert len(ph) <= len(t) and len(seg) <= len(t)+1, "placeholders/segments bounded"
    return (s, e, t), cls, ph, seg

def check_census(expect_region_n=202):
    rel, size, want = QCWLAN
    p = ROOT / rel
    assert p.exists() and p.stat().st_size == size and sha(p) == want, "qcwlan7150.sys size/sha MATCH"
    print(f"SHA qcwlan7150.sys size={size} sha256={want} MATCH")
    d = p.read_bytes()
    # Task1 demanded-11 full runs + control
    print("TASK1 maximal-ASCII-run (expand while 0x20-0x7e, no min imposed; baseline len>=4 asserted): "
          "class precedence format(% present)>path(sep)>plain; placeholders regex %[-+0-9.*]*[A-Za-z%]")
    rows = {}
    for name in DEMAND11:
        ah = byte_hits(d, name, "A")
        assert len(ah) == 1 and byte_hits(d, name, "U") == [], f"{name} sole ASCII hit exact"
        off = ah[0]; s, e, t = maximal_ascii_run(d, off)
        got = (off, s, e, t, run_class(t), placeholders(t), path_segments(t))
        assert got == DEMAND11_RUNS[name], f"{name} full-run tuple exact"
        assert len(t) >= 4, f"{name} run len>=4"
        rows[name] = got
        print(f"  DEMAND11 {name} hit@{hex(off)} run[{hex(s)}..{hex(e)})={t!r} class={got[4]} "
              f"placeholders={list(got[5])} path_segments={len(got[6])} {list(got[6]) if got[4]=='path-present' else ''}")
    cc = Counter(v[4] for v in rows.values())
    assert {k:cc.get(k,0) for k in DEMAND11_CLASS_COUNTS} == DEMAND11_CLASS_COUNTS, "demanded11 run-class counts plain7/path4/format0"
    assert all(v[5] == () for v in rows.values()), "demanded11 placeholders none in full runs"
    coh = byte_hits(d, "bdwlctl.bin", "A"); assert coh == [0x1df8b8], "control bdwlctl A x1 @0x1df8b8"
    cs, ce, ct = maximal_ascii_run(d, coh[0])
    cgot = (coh[0], cs, ce, ct, run_class(ct), placeholders(ct), path_segments(ct))
    assert cgot == CONTROL_RUN, "control bdwlctl full-run exact"
    print(f"  CONTROL bdwlctl.bin hit@{hex(coh[0])} run[{hex(cs)}..{hex(ce)})={ct!r} class={cgot[4]} placeholders=[]")
    print(f"  DEMAND11-CLASS-COUNTS {DEMAND11_CLASS_COUNTS}; placeholders-in-full-runs x0 all 11+control")
    # Basis region/other194 (lane9)
    region = [(s,e,t) for s,e,enc,t in uruns(d) if REGION_LO <= s < REGION_HI]
    assert len(region) == expect_region_n, f"region UTF16 runs x{expect_region_n} (seed mutates this)"
    assert len(region) == 202, "region runs x202 exact"
    other = [(s,e,t) for s,e,t in region if classify_region7(t) == "other"]
    assert len(other) == 194, "other194 exact"
    print(f"REGION n=202 other194 (lane9 basis)")
    # Task2 reused29 table sorted by string
    reused = []
    for s,e,t in other:
        ah, uh = byte_hits(d, t, "A"), byte_hits(d, t, "U")
        if ah == [] and len(uh) == 1: continue
        outside = sorted([(x,"A") for x in ah] + [(x,"U") for x in uh if not (REGION_LO <= x < REGION_HI)])
        inregion_u = [x for x in uh if REGION_LO <= x < REGION_HI]
        second = None
        if not outside:
            assert len(uh) == 2 and len(inregion_u) == 2, "region-only reused: U x2 both in region"
            second = inregion_u[0] if inregion_u[1] == s else inregion_u[1]
            assert s in inregion_u and second != s, "region-only 2nd U offset distinct"
        reused.append((t, s, len(ah), len(uh), outside[0][0] if outside else None,
                       outside[0][1] if outside else None, second))
    reused_sorted = sorted(reused)
    assert reused_sorted == REUSED29, "reused29 sorted table exact (text,region_off,A,U,first_out,form,2nd)"
    assert len(reused_sorted) == 29 and sum(1 for r in reused_sorted if r[4] is None) == 4, "reused29, region-only x4"
    print("REUSED29 sorted-by-string (codepoint) table: text region_off fileA fileU first_outside(form) | region-only-2nd")
    for t,s,a,u,o,form,second in reused_sorted:
        fo = f"{hex(o)}({form})" if o is not None else f"None=region-only-2nd-U@{hex(second)}"
        print(f"  REUSED {t!r} region@{hex(s)} A={a} U={u} first_outside={fo}")
    # Task2 contexts first10 sorted-by-string around first outside hit
    mix = sorted(aruns6(d) + uruns(d))
    first10 = reused_sorted[:10]
    assert [t for t,*_ in first10] == list(REUSED_CTX), "first10 reused sorted-by-string names exact"
    for t,s,a,u,o,form,second in first10:
        assert o is not None, "first10 all have outside hit"
        win = [r for r in mix if o-64 <= r[0] <= o+64]
        assert len(win) <= 6, f"{t} context window <=6 runs"
        want_cls, want_win = REUSED_CTX[t]
        assert win == want_win, f"{t} context +-64 runs exact"
        got_cls = context_classes(win)
        assert got_cls == want_cls, f"{t} context classes exact"
        print(f"  CTX {t!r} first_outside@{hex(o)}({form}) classes={list(got_cls) if got_cls else ['none']} window x{len(win)}:")
        for ws,we,wenc,wt in win: print(f"    WIN {hex(ws)}..{hex(we)} {wenc} {wt!r}")
    # Task3 families
    tx = [(s,t) for s,e,t in other if re.match(r"(?i)tx", t)]
    en = [(s,t) for s,e,t in other if re.match(r"(?i)enable", t)]
    overlap = [(s,t) for s,t in tx if re.match(r"(?i)enable", t)]
    assert (len(tx), len(en), len(overlap)) == (FAM_COUNTS["tx"], FAM_COUNTS["enable"], FAM_COUNTS["overlap"]), "family counts tx24/enable33/overlap0"
    combined = [t for s,e,t in other if re.match(r"(?i)tx", t) or re.match(r"(?i)enable", t)]
    assert len(combined) == FAM_COUNTS["combined"] == 57, "combined families x57"
    assert combined[:40] == FAM_QUOTED40, "quoted-first40 region-order exact"
    print("FAMILIES regexes: tx=re.match(r'(?i)tx') enable=re.match(r'(?i)enable') over other194 region order (CI startswith)")
    print(f"  FAM counts tx={len(tx)} enable={len(en)} overlap={len(overlap)} combined={len(combined)}")
    print(f"  FAM-QUOTE cap discrepancy: combined x57 > cap x40 quoted; quoting first40 combined in region order, {len(combined)-40} unquoted:")
    for i, t in enumerate(FAM_QUOTED40, 1): print(f"    FAM-QUOTE {i:02d} {t!r}")
    txcomps = [split_camel(t) for _,t in tx]
    def top5(comps, idx):
        cnt, first = Counter(), {}
        for oi, c in enumerate(comps):
            tok = c[idx]; cnt[tok] += 1; first.setdefault(tok, oi)
        return sorted(cnt.items(), key=lambda kv: (-kv[1], first[kv[0]]))[:5]
    assert top5(txcomps, 0) == TX_PREFIX_TOP5, "tx prefix top5 (3 distinct) exact"
    assert top5(txcomps, -1) == TX_SUFFIX_TOP5, "tx suffix top5 exact"
    assert len({c[-1] for c in txcomps}) == len(txcomps) == 24, "tx suffixes all distinct x1"
    print(f"  TX-TOKENS prefix_top5={top5(txcomps,0)} suffix_top5={top5(txcomps,-1)} (all 24 tx suffixes distinct count1; ties first-occurrence)")
    return d

def run_fuzz(d):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED)
    region_slice = d[REGION_LO:REGION_HI]; bd_rel = 0x1df8b8 - REGION_LO
    violations, maxt = [], 0.0; t_start = time.monotonic()
    demand_hits = [DEMAND11_RUNS[n][0] for n in DEMAND11]
    for i in range(N_FUZZ):
        kind = i % len(REGION_KINDS); t0 = time.monotonic()
        if i < 10:
            ctx_name, orig, off = f"region-slice", region_slice, bd_rel
        else:
            h = demand_hits[i-10]; ctx_name, orig, off = f"demand:{DEMAND11[i-10]}", d[h-256:h+256], 256
        try:
            mutated = mut_region(orig, rng, kind)
            path = TMP / f"fuzz-case-{i:02d}.bin"; path.write_bytes(mutated)
            data = path.read_bytes()
            assert data == mutated, "scratch readback == mutated copy"
            n, nother = classifier_sanity(data)
            (s, e, t), cls, ph, seg = extractor_sanity(data, off)
            el = time.monotonic() - t0; maxt = max(maxt, el)
            assert el <= CASE_MAX_S, f"elapsed {el:.3f}s <=2s"
            print(f"FUZZ case={i:02d} ctx={ctx_name} kind={REGION_KINDS[kind]} len={len(data)} runs={n} other={nother} "
                  f"extract_run[{s}..{e})={t[:40]!r} class={cls} ph={len(ph)} seg={len(seg)} elapsed={el:.3f}s OK")
        except AssertionError as ex:
            violations.append(f"case-{i:02d}({ctx_name}/{REGION_KINDS[kind]}): AssertionError: {ex}")
            print(f"FUZZ case={i:02d} ctx={ctx_name} kind={REGION_KINDS[kind]} VIOLATION {ex}")
        except Exception as ex:
            violations.append(f"case-{i:02d}({ctx_name}/{REGION_KINDS[kind]}): {type(ex).__name__}: {ex}")
            print(f"FUZZ case={i:02d} ctx={ctx_name} kind={REGION_KINDS[kind]} VIOLATION {type(ex).__name__}: {ex}")
    wall = time.monotonic() - t_start
    print(f"FUZZ-DONE seed=0x10 cases={N_FUZZ} (region10+demand11-window10) violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
    for v in violations: print(f"  VIOLATION {v}")
    assert violations == [], f"fuzz violations x{len(violations)} must be 0"
    return wall, maxt

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed-expectation.txt").write_text(f"{VERDICT}\nmutated baseline region_n 202->203\n")
            check_census(expect_region_n=203)  # must FAIL
            print("FAIL unexpected: seed passed"); return 1
        d = check_census()
        wall, maxt = run_fuzz(d)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane10)"
        assert sha(ROOT / QCWLAN[0]) == QCWLAN[2], "qcwlan read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; demand11 plain7/path4/format0 placeholders0; reused29 (4 region-only-2nd); "
              f"families tx24/enable33/overlap0 quoted40of57; fuzz20 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
