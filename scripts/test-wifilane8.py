#!/usr/bin/env python3
"""WIFILANE8 harness: qcwlan other194 classify + demanded census (stdlib only).

Basis (WIFILANE7): runs = UTF16LE (?:[\\x20-\\x7e]\\x00){4,} / ASCII [\\x20-\\x7e]{4,}, start-in window.
Region = [0x1de858, 0x1e0858). Region-7 classify precedence: value-name (NAMES9 substr)
> path ('\\') > format-or-log ('%') > other. other194 re-classified first-match in listed order:
ext ('.bin'|'.dat'|'.mbn' substr, case-insens) > path-sep ('/'|'\\') > pure-identifier (no space)
> multi-word (has space) > other-unmatched.
Census: exact byte substrings (ASCII bytes / UTF16LE bytes), overlapping find (step 1),
hit counted by start offset in region vs whole file.
Region .bin runs: UTF16>=4 + ASCII>=6, start-in region, '.bin' in lower(text).
Neighbourhood: ASCII>=6 + UTF16>=4, start in [centre-256, centre+256]; classify value-name
(NAMES9 substr) > format ('%') > other.
Seed: --seed writes mutated copy in tmp/phase-wifilane8/, live compare must FAIL rc1.
Scratch removed on exit all modes; normal mode asserts scratch absent. No audit doc.
"""
import hashlib, pathlib, re, shutil, sys
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane8"
VERDICT = "WIFILANE8-OTHER194-PURE194-EXT0-PATH0-MULTI0-DEMANDED13-BINREGION1-NEIGH15"
QCWLAN = ("vendor/drivers/Drivers/WLAN/qcwlan7150.sys", 2604808,
          "d0633f09a647274126d325a5b3d71d1ec248baa9f20fcf23c78f248a43cc3c16")
NAMES9 = ["Parameters","BoardDataFileName","BoardDataCtlFileName","DBFileName",
          "FWFileName","MacLocation","LoadDppBDF","NaNMaxReqs","BoardDataFilePath"]
REGION_LO, REGION_HI = 0x1de858, 0x1e0858
REGION_N, REGION_FIRST, REGION_LAST = 202, (0x1dea60,0x1dea84,"MPGlobalDebugLevel"), (0x1e0840,0x1e086c,"scoringHtCapsWeightage")
REGION_CLASSES7 = {"value-name":8, "path":0, "format-or-log":0, "other":194}
OTHER_CLASSES = {"ext":0, "path-sep":0, "pure-identifier":194, "multi-word":0, "other-unmatched":0}
OTHER_FIRST3 = [(0x1dea60,0x1dea84,"MPGlobalDebugLevel"), (0x1dea88,0x1deab6,"MPGlobalDebugComponents"),
                (0x1deab8,0x1dead6,"monitorDataTime")]
# name -> (region_A, region_U, file_A, file_U); hits dict below is file-wide offsets
DEMANDED = ["bdwlctl.bin","codeswap.bin","otp.bin","otp_AR9888v1.bin","otp_AR9888v2.bin",
            "otp_AR6320.bin","utf_4100016c.bin","utf.bin","qca61x4.bin",
            "fakeBoardData_AR6320.bin","qwlan30.bin","bdwlan30.bin","wlfw_cal"]
DEMANDED_CENSUS = {
 "bdwlctl.bin":(1,0,1,0), "codeswap.bin":(0,0,1,0), "otp.bin":(0,0,1,0),
 "otp_AR9888v1.bin":(0,0,1,0), "otp_AR9888v2.bin":(0,0,1,0), "otp_AR6320.bin":(0,0,1,0),
 "utf_4100016c.bin":(0,0,1,0), "utf.bin":(0,0,1,0), "qca61x4.bin":(0,0,1,0),
 "fakeBoardData_AR6320.bin":(0,0,1,0), "qwlan30.bin":(0,0,1,0), "bdwlan30.bin":(0,0,1,0),
 "wlfw_cal":(0,0,0,1)}
DEMANDED_HITS = {
 "bdwlctl.bin":{"A":[0x1df8b8],"U":[]}, "codeswap.bin":{"A":[0x1f74d0],"U":[]},
 "otp.bin":{"A":[0x1f7630],"U":[]}, "otp_AR9888v1.bin":{"A":[0x1f7638],"U":[]},
 "otp_AR9888v2.bin":{"A":[0x1f7650],"U":[]}, "otp_AR6320.bin":{"A":[0x1f7668],"U":[]},
 "utf_4100016c.bin":{"A":[0x1f7710],"U":[]}, "utf.bin":{"A":[0x1f7728],"U":[]},
 "qca61x4.bin":{"A":[0x1f788d],"U":[]}, "fakeBoardData_AR6320.bin":{"A":[0x1f78bd],"U":[]},
 "qwlan30.bin":{"A":[0x1f78f5],"U":[]}, "bdwlan30.bin":{"A":[0x1f7925],"U":[]},
 "wlfw_cal":{"A":[],"U":[0x1cdc84]}}
BDWLCTL_OFF = 0x1df8b8
BDWLCTL_SURROUND = ("aCtlFileName".encode("utf-16le") + b"\x00\x00" + b"\x00"*6
                    + b"bdwlctl.bin" + b"\x00" + b"\x00"*4 + "BoardDat".encode("utf-16le"))
BIN_RUNS_REGION = [(0x1df8b8,0x1df8c3,"A","bdwlctl.bin")]
NEIGH_CENTRE = 0x1df8b8
NEIGH_QUOTED = [
 (0x1df7c0,0x1df7f2,"U","txThrottlingWindowsLevel3"),
 (0x1df7f8,0x1df82a,"U","txThrottlingWindowsLevel4"),
 (0x1df830,0x1df852,"U","bugcheckInMemLeak"),
 (0x1df858,0x1df86c,"U","NaNMaxReqs"),
 (0x1df870,0x1df884,"U","FWFileName"),
 (0x1df888,0x1df8b0,"U","BoardDataCtlFileName"),
 (0x1df8b8,0x1df8c3,"A","bdwlctl.bin"),
 (0x1df8c8,0x1df8ea,"U","BoardDataFileName"),
 (0x1df8f0,0x1df912,"U","BoardDataFilePath"),
 (0x1df918,0x1df92c,"U","LoadDppBDF"),
 (0x1df930,0x1df946,"U","MacLocation"),
 (0x1df948,0x1df95c,"U","DBFileName"),
 (0x1df960,0x1df968,"A","data.msc"),
 (0x1df970,0x1df990,"U","D3TimingOpEnable"),
 (0x1df998,0x1df9be,"U","RxFullOffloadEnable")]
NEIGH_CLASSES = {"value-name":8, "format":0, "other":7}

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
def classify_neigh(t):
    if any(n in t for n in NAMES9): return "value-name"
    if "%" in t: return "format"
    return "other"
def byte_hits(data, name, enc):
    pat, out, i = (name.encode() if enc == "A" else name.encode("utf-16le")), [], 0
    while True:
        j = data.find(pat, i)
        if j < 0: return out
        out.append(j); i = j + 1

def check_live(expect_region_n=REGION_N):
    rel, size, want = QCWLAN
    p = ROOT / rel
    assert p.exists() and p.stat().st_size == size and sha(p) == want, "qcwlan7150.sys size/sha MATCH"
    print(f"SHA qcwlan7150.sys size={size} sha256={want} MATCH")
    d = p.read_bytes()
    A, A6, U = aruns(d), aruns(d, 6), uruns(d)
    # Task 1: region walk + other194 classify (first-match: ext>path-sep>pure>multi>other)
    region = [(s,e,t) for s,e,enc,t in U if REGION_LO <= s < REGION_HI]
    assert len(region) == expect_region_n, f"region UTF16 runs x{expect_region_n} (seed mutates this)"
    assert len(region) == REGION_N and region[0] == REGION_FIRST and region[-1] == REGION_LAST, "region first/last exact"
    c7 = Counter(classify_region7(t) for _,_,t in region)
    assert {k:c7.get(k,0) for k in REGION_CLASSES7} == REGION_CLASSES7, "region7 class counts exact"
    other = [(s,e,t) for s,e,t in region if classify_region7(t) == "other"]
    assert len(other) == 194, "other194 exact"
    c8 = Counter(classify_other8(t) for _,_,t in other)
    assert {k:c8.get(k,0) for k in OTHER_CLASSES} == OTHER_CLASSES, "other8 class counts exact"
    assert sum(c8.values()) == 194, "other8 counts sum 194"
    print(f"REGION method=UTF16LE>=4 start-in [{hex(REGION_LO)},{hex(REGION_HI)}) n={len(region)} "
          f"first={hex(region[0][0])}..{hex(region[0][1])} {region[0][2]!r} last={hex(region[-1][0])}..{hex(region[-1][1])} {region[-1][2]!r}")
    print(f"REGION7 value-name={c7.get('value-name',0)} path={c7.get('path',0)} format-or-log={c7.get('format-or-log',0)} other={len(other)}")
    print("OTHER8 first-match order ext('.bin|'.dat'|'.mbn' CI substr)>path-sep('/'|'\\')>pure-identifier(no space)>multi-word(space)>other-unmatched")
    for k in OTHER_CLASSES:
        lst = [(s,e,t) for s,e,t in other if classify_other8(t) == k]
        print(f"  OTHER8-CLASS {k} x{len(lst)}")
        for s,e,t in lst[:3]: print(f"    OTHER8-EX {hex(s)}..{hex(e)} {t!r}")
    assert [(s,e,t) for s,e,t in other if classify_other8(t) == "pure-identifier"][:3] == OTHER_FIRST3, "pure-id first3 examples exact"
    print("  OTHER8-EX note: ext/path-sep/multi-word/other-unmatched x0 -> no examples to quote")
    # Task 2: demanded census region vs file (start-in region)
    hits = {n: {"A": byte_hits(d, n, "A"), "U": byte_hits(d, n, "U")} for n in DEMANDED}
    assert hits == DEMANDED_HITS, "demanded whole-file hit offsets exact (13 names)"
    census = {}
    for n in DEMANDED:
        census[n] = (sum(1 for x in hits[n]["A"] if REGION_LO <= x < REGION_HI),
                     sum(1 for x in hits[n]["U"] if REGION_LO <= x < REGION_HI),
                     len(hits[n]["A"]), len(hits[n]["U"]))
    assert census == DEMANDED_CENSUS, "demanded census (regionA,regionU,fileA,fileU) exact"
    print("DEMANDED census exact-bytes overlapping-find step1: name regionA regionU fileA fileU fileA-offsets fileU-offsets")
    for n in DEMANDED:
        ra, ru, fa, fu = census[n]
        print(f"  CENSUS {n} regionA={ra} regionU={ru} fileA={fa} fileU={fu} "
              f"A={[hex(x) for x in hits[n]['A']]} U={[hex(x) for x in hits[n]['U']]}")
    assert (BDWLCTL_OFF,0x1df8c3,"A","bdwlctl.bin") in A and (BDWLCTL_OFF,0x1df8c3,"A","bdwlctl.bin") in A6, "bdwlctl ASCII run exact"
    surround = d[BDWLCTL_OFF-32:BDWLCTL_OFF+32]
    assert len(surround) == 64 and surround == BDWLCTL_SURROUND, "bdwlctl +-32B surround exact"
    print(f"BDWLCTL re-verify ASCII run {hex(BDWLCTL_OFF)}..{hex(0x1df8c3)} 'bdwlctl.bin' (UTF16 hits x0); "
          f"surround[{hex(BDWLCTL_OFF-32)}..{hex(BDWLCTL_OFF+32)}) idx32={surround[32:43]!r} repr={surround!r}")
    # Task 3: region .bin runs (UTF16>=4 + ASCII>=6, start-in region, '.bin' CI substr)
    mix = sorted([r for r in A6 if REGION_LO <= r[0] < REGION_HI] + [r for r in U if REGION_LO <= r[0] < REGION_HI])
    binruns = [r for r in mix if ".bin" in r[3].lower()]
    assert binruns == BIN_RUNS_REGION and len(binruns) <= 25, "region .bin runs x1 exact <=25"
    print(f"REGION-BIN runs(UTF16>=4|ASCII>=6 start-in region, '.bin' CI) x{len(binruns)}:")
    for s,e,enc,t in binruns: print(f"  REGION-BIN {hex(s)}..{hex(e)} {enc} {t!r}")
    # Task 4: seq neighbourhood +-256 around bdwlctl (ASCII>=6 + UTF16>=4)
    neigh = sorted([r for r in A6 if NEIGH_CENTRE-256 <= r[0] <= NEIGH_CENTRE+256]
                   + [r for r in U if NEIGH_CENTRE-256 <= r[0] <= NEIGH_CENTRE+256])
    assert neigh == NEIGH_QUOTED and len(neigh) <= 20, "neighbourhood +-256 runs x15 exact <=20"
    nclass = Counter(classify_neigh(t) for _,_,_,t in neigh)
    assert {k:nclass.get(k,0) for k in NEIGH_CLASSES} == NEIGH_CLASSES, "neighbour classes exact value8/format0/other7"
    print(f"NEIGH centre={hex(NEIGH_CENTRE)} +-256 start-in mixed(ASCII>=6,UTF16>=4) n={len(neigh)} "
          f"value-name={nclass.get('value-name',0)} format={nclass.get('format',0)} other={nclass.get('other',0)}:")
    for s,e,enc,t in neigh: print(f"  NEIGH {hex(s)}..{hex(e)} {enc} {classify_neigh(t)} {t!r}")
    print(f"live OK: {VERDICT}; sha MATCH d0633f09 2604808B; region n=202 other194 "
          f"ext{c8.get('ext',0)}/path-sep{c8.get('path-sep',0)}/pure{c8.get('pure-identifier',0)}/multi{c8.get('multi-word',0)}/other{c8.get('other-unmatched',0)}; "
          f"demanded bdwlctl.bin regionA/U=1/0 fileA/U=1/0 @0x1df8b8, other11 fileA1/U0 region0, wlfw_cal fileU1; "
          f"region .bin runs x1 (bdwlctl.bin ASCII); neigh x15 value8/format0/other7")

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
