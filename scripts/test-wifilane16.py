#!/usr/bin/env python3
"""WIFILANE16 harness: A/U whole-file census x17 identifiers (stdlib only).

Basis quoted: scripts/test-wifilane15.py imported (lane15) for pct_runs_of (ASCII>=8 %-runs),
uruns/classify_region7 (lane8/9 other194 basis), occ_positions, IDENT_ROWS (19 rows -> distinct
17 in first-occurrence order), maximal_ascii_run, mut_region (fuzz9 kinds), classifier_sanity.
Whole-file byte counts: overlapping step-1 find of name.encode() (A) / name.encode('utf-16le') (U)
over whole file (lane10 byte_hits method). Region [0x1de858,0x1e0858). No audit doc.

Task2 rows asserted: (name,A,U,firstA,firstU,regA,regU,class,first_outside(form),ctx_class,win).
Class (evidence only): outside hits = offsets outside region; both-forms-outside if Aout&Uout,
A-only-outside / U-only-outside if exactly one form outside, else region-only-multiple.
Task4 contexts: first outside hit = min offset (form tie-break A<U, impossible same-offset);
neighbors = mixed ASCII>=6 + UTF16>=4 runs with START in [hit-32,hit+32] (assert <=4 logged);
per-identifier class only: 'pct' if any neighbor text contains '%', elif 'bs' if any contains BS,
else 'none'.
Task5 fuzz: Random(0x16), 12 cases cycling the 17 identifiers' region-run byte slices (flips in
identifier bytes by construction), mut_region kinds i%7, scratch tmp/phase-wifilane16/. Checks:
readback, classifier sanity, census counts >=0 and <=len(data), elapsed<=2s, wall<=45s. Baseline
sumA=23 asserted (seed flips 23->24 FAIL rc1). Scratch removed all modes; normal asserts absent.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane16"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane15 = _load("test_wifilane15", "test-wifilane15.py")
lane14, lane10 = lane15.lane14, lane15.lane10
pct_runs_of, uruns, classify_region7 = lane15.pct_runs_of, lane15.uruns, lane15.classify_region7
occ_positions, maximal_ascii_run, mut_region = lane15.occ_positions, lane15.maximal_ascii_run, lane15.mut_region
classifier_sanity = lane15.classifier_sanity
aruns6 = lane14.aruns6
REGION_LO, REGION_HI, BS = lane15.REGION_LO, lane15.REGION_HI, lane14.BS
VERDICT = "WIFILANE16-AUCENSUS17-SUMA23-FUZZ12-0VIOL"
QCWLAN = ("vendor/drivers/Drivers/WLAN/qcwlan7150.sys", 2604808,
          "d0633f09a647274126d325a5b3d71d1ec248baa9f20fcf23c78f248a43cc3c16")
IDS17 = ["maxBssListIdicateSize","roamChannelListType","BIPEnable","DFSEnhancement","TxBatchSize",
 "fwVersion","KeepAlivePatternNum","RejuvenateMask","enableRandomizeScanChannelList","IdlePowerSave",
 "ProtocolPowerSave","extapEnable","P2pWFDPerf","enableRscOffload","WlanLocationClient","MaxTxPower",
 "ApplyFWConfigWithClientNum"]
# name -> (A,U,firstA,firstU,regA,regU,class,first_out(off,form),ctx_class,win[(s,e,enc,text)])
CENSUS17 = {
 "maxBssListIdicateSize":(1,1,0x18b60d,0x1e0620,0,1,"A-only-outside",(0x18b60d,"A"),"none",[]),
 "roamChannelListType":(1,1,0x18d79c,0x1e04c8,0,1,"A-only-outside",(0x18d79c,"A"),"pct",
   [(0x18d798,0x18d7c0,"A","%s: roamChannelListType = %d, do nothing")]),
 "BIPEnable":(1,1,0x18e9cc,0x1dfc08,0,1,"A-only-outside",(0x18e9cc,"A"),"pct",
   [(0x18e9c8,0x18e9e1,"A","%s: BIPEnable value is %d"),(0x18e9e8,0x18ea06,"A","%s: DFSEnhancement value is %d")]),
 "DFSEnhancement":(2,1,0x18e9ec,0x1dfc20,0,1,"A-only-outside",(0x18e9ec,"A"),"pct",
   [(0x18e9e8,0x18ea06,"A","%s: DFSEnhancement value is %d"),
    (0x18ea08,0x18ea4f,"A","%s: iv_rssi_cat_gap:%d iv_roam_prefer_5ghz:%d iv_connect_rssi_thresh:%d")]),
 "TxBatchSize":(2,1,0x1930d8,0x1dfa18,0,1,"A-only-outside",(0x1930d8,"A"),"pct",
   [(0x1930c0,0x1930d2,"A","MpTerminateAdapter"),(0x1930d8,0x1930ef,"A","TxBatchSize value is %d"),
    (0x1930f8,0x193113,"A","MPWdiCompleteHangingCommand")]),
 "fwVersion":(1,1,0x1947e6,0x1dff90,0,1,"A-only-outside",(0x1947e6,"A"),"pct",
   [(0x1947d8,0x1947f7,"A","pMpConfParam->fwVersion = %d.%d"),(0x194800,0x194824,"A","Failed to initialize qmi frame work.")]),
 "KeepAlivePatternNum":(1,1,0x19edba,0x1dfc80,0,1,"A-only-outside",(0x19edba,"A"),"pct",
   [(0x19eda8,0x19ede3,"A","%s: PortType: %d, KeepAlivePatternNum : %d, pattern_id: %d.")]),
 "RejuvenateMask":(3,1,0x19eebc,0x1dfd60,0,1,"A-only-outside",(0x19eebc,"A"),"pct",
   [(0x19eeb0,0x19eeec,"A","%s: wCurrentRejuvenateMask 0x%lx, wNextRejuvenateMask 0x%lx ")]),
 "enableRandomizeScanChannelList":(1,1,0x19fe46,0x1dfde0,0,1,"A-only-outside",(0x19fe46,"A"),"none",[]),
 "IdlePowerSave":(2,1,0x1c6c8f,0x1def38,0,1,"A-only-outside",(0x1c6c8f,"A"),"none",[]),
 "ProtocolPowerSave":(2,1,0x1c6ca1,0x1def58,0,1,"A-only-outside",(0x1c6ca1,"A"),"pct",
   [(0x1c6cb8,0x1c6cd9,"A","Write PCI CFG address 0x%x = 0x%x")]),
 "extapEnable":(1,1,0x1c8c74,0x1ded70,0,1,"A-only-outside",(0x1c8c74,"A"),"pct",
   [(0x1c8c88,0x1c8cb5,"A","OID_DOT11_DELETE_MAC param->uOpmodeMask= 0x%x")]),
 "P2pWFDPerf":(1,1,0x1ca991,0x1ded88,0,1,"A-only-outside",(0x1ca991,"A"),"pct",
   [(0x1ca9a8,0x1ca9d7,"A","Task_scan can't started on Port %d, status 0X%x")]),
 "enableRscOffload":(1,1,0x1d842a,0x1df0c8,0,1,"A-only-outside",(0x1d842a,"A"),"pct",
   [(0x1d8448,0x1d845d,"A","%s rsc is not enabled")]),
 "WlanLocationClient":(1,1,0x1f1318,0x1dfaf0,0,1,"A-only-outside",(0x1f1318,"A"),"pct",
   [(0x1f1318,0x1f1339,"A","WlanLocationClient Registry is %d")]),
 "MaxTxPower":(1,2,0x1f29f8,0x1dfc40,0,1,"both-forms-outside",(0x1e31c6,"U"),"none",
   [(0x1e31c0,0x1e31e6,"U","SetMaxTxPowerForBTC")]),
 "ApplyFWConfigWithClientNum":(1,1,0x1f5fab,0x1def00,0,1,"A-only-outside",(0x1f5fab,"A"),"pct",
   [(0x1f5fa8,0x1f5fe1,"A","%s ApplyFWConfigWithClientNum = %d, supportClientNum = %d")])}
SUM_A, SUM_U = 23, 18
CLASS_COUNTS = {"A-only-outside":16,"both-forms-outside":1,"U-only-outside":0,"region-only-multiple":0}
CTX_COUNTS = {"pct":13,"bs":0,"none":4}
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x16, 12, 2.0, 45.0

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def byte_hits(data, name, enc):
    pat = name.encode() if enc == "A" else name.encode("utf-16le")
    out, i = [], 0
    while True:
        j = data.find(pat, i)
        if j < 0: return out
        out.append(j); i = j + 1

def check_census(expect_sum_a=SUM_A):
    rel, size, want = QCWLAN
    p = ROOT / rel
    assert p.exists() and p.stat().st_size == size and sha(p) == want, "qcwlan7150.sys size/sha MATCH"
    print(f"SHA qcwlan7150.sys size={size} sha256={want} MATCH")
    d = p.read_bytes()
    # Task1 17-set re-derived (lane15 basis)
    region = [(s,e,t) for s,e,enc,t in uruns(d) if REGION_LO <= s < REGION_HI]
    assert len(region) == 202, "region runs x202 exact"
    other = [(s,e,t) for s,e,t in region if classify_region7(t) == "other"]
    assert len(other) == 194, "other194 exact"
    other_texts = [t for _,_,t in other]
    pct = pct_runs_of(d)
    assert len(pct) == 5643, "%-runs>=8 x5643 exact (drift headline if !=)"
    ids = []
    for _off, hits in lane15.IDENT_ROWS:
        for ident,_pos in hits:
            if ident not in ids: ids.append(ident)
    assert ids == IDS17 and len(ids) == 17, "17-set (first-occurrence order) exact (drift headline if !=17)"
    # verify membership by construction: each ident substring (CS) in some %-run
    inrun = {name: any(name in t for _,_,t in pct) for name in ids}
    assert all(inrun.values()) and sum(inrun.values()) == 17, "%-run membership 17/17 verified"
    print(f"TASK1 17-set x{len(ids)} in %-runs>=8 (CS substring): {ids}")
    print(f"  %-run membership verify {sum(inrun.values())}/17 (drift-list if !=: {[n for n,v in inrun.items() if not v]})")
    # Task2-4 census rows + contexts
    mix = sorted(aruns6(d) + uruns(d))
    rows = {}; cls_c, ctx_c = Counter(), Counter(); sum_a = sum_u = 0
    print("TASK2 census rows (name A U firstA firstU regA regU class first_outside ctx win):")
    for name in ids:
        A = byte_hits(d, name, "A"); Uh = byte_hits(d, name, "U")
        sum_a += len(A); sum_u += len(Uh)
        Ain = [x for x in A if REGION_LO <= x < REGION_HI]; Uin = [x for x in Uh if REGION_LO <= x < REGION_HI]
        Aout = [x for x in A if not (REGION_LO <= x < REGION_HI)]; Uout = [x for x in Uh if not (REGION_LO <= x < REGION_HI)]
        if Aout and Uout: cls = "both-forms-outside"
        elif Aout: cls = "A-only-outside"
        elif Uout: cls = "U-only-outside"
        else: cls = "region-only-multiple"
        fo = sorted([(x,"A") for x in Aout] + [(x,"U") for x in Uout])[0] if (Aout or Uout) else None
        win = [r for r in mix if fo[0]-32 <= r[0] <= fo[0]+32] if fo else []
        assert len(win) <= 4, f"{name} +-32 window <={4} runs"
        ctx = "pct" if any("%" in t for *_,t in win) else ("bs" if any(BS in t for *_,t in win) else "none")
        got = (len(A), len(Uh), A[0] if A else None, Uh[0] if Uh else None,
               len(Ain), len(Uin), cls, fo, ctx, win)
        assert got == CENSUS17[name], f"{name} census row exact"
        rows[name] = got; cls_c[cls] += 1; ctx_c[ctx] += 1
        print(f"  CENSUS {name!r} A={len(A)} U={len(Uh)} firstA={hex(A[0]) if A else None} firstU={hex(Uh[0]) if Uh else None} "
              f"regA={len(Ain)} regU={len(Uin)} class={cls} first_out={fo} ctx={ctx} win_x{len(win)}:")
        for ws,we,wenc,wt in win: print(f"    WIN {hex(ws)}..{hex(we)} {wenc} {wt!r}")
    assert sum_a == expect_sum_a, f"sum A-counts x{expect_sum_a} (seed mutates this)"
    assert sum_a == SUM_A and sum_u == SUM_U, "sum A/U totals 23/18 exact"
    assert {k: cls_c.get(k,0) for k in CLASS_COUNTS} == CLASS_COUNTS, "class counts exact"
    assert {k: ctx_c.get(k,0) for k in CTX_COUNTS} == CTX_COUNTS, "context class counts exact"
    print(f"  SUMS A={sum_a} U={sum_u}; CLASSES {CLASS_COUNTS}; CTX pct={ctx_c.get('pct',0)} bs={ctx_c.get('bs',0)} none={ctx_c.get('none',0)} (per-ident first-hit class only)")
    return d, other

def run_fuzz(d, other):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    other_by_name = {t:(s,e) for s,e,t in other}
    slices = [(name, d[other_by_name[name][0]:other_by_name[name][1]]) for name in IDS17]
    for i in range(N_FUZZ):
        name, orig = slices[i % len(slices)]; kind = i % 7; t0 = time.monotonic()
        try:
            mutated = mut_region(orig, rng, kind)
            path = TMP / f"fuzz-case-{i:02d}.bin"; path.write_bytes(mutated)
            data = path.read_bytes()
            assert data == mutated, "scratch readback == mutated copy"
            classifier_sanity(data)
            tot = 0
            for enc in ("A","U"):
                hh = byte_hits(data, name, enc)
                assert 0 <= len(hh) <= len(data), "census count bounded >=0 and <=len"
                tot += len(hh)
                for x in hh: assert 0 <= x < max(len(data),1), "hit offset in-buffer"
            runs = pct_runs_of(data)
            occ = sum(len(occ_positions(t, name)) for _,_,t in runs)
            assert 0 <= occ <= sum(len(t) for _,_,t in runs), "substring occ bounded by pct-run bytes"
            el = time.monotonic() - t0; maxt = max(maxt, el)
            assert el <= CASE_MAX_S, f"elapsed {el:.3f}s <=2s"
            print(f"FUZZ case={i:02d} ident={name} kind={lane10.fuzz9.REGION_KINDS[kind]} len={len(data)} "
                  f"census_hits={tot} pct_runs={len(runs)} substr_occ={occ} elapsed={el:.3f}s OK")
        except AssertionError as ex:
            violations.append(f"case-{i:02d}({name}): AssertionError: {ex}")
            print(f"FUZZ case={i:02d} ident={name} VIOLATION {ex}")
        except Exception as ex:
            violations.append(f"case-{i:02d}({name}): {type(ex).__name__}: {ex}")
            print(f"FUZZ case={i:02d} ident={name} VIOLATION {type(ex).__name__}: {ex}")
    wall = time.monotonic() - t_start
    print(f"FUZZ-DONE seed=0x16 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
    for v in violations: print(f"  VIOLATION {v}")
    assert wall <= WALL_MAX_S, f"wall {wall:.3f}s <=45s"
    assert violations == [], f"fuzz violations x{len(violations)} must be 0"
    return wall, maxt

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed-expectation.txt").write_text(f"{VERDICT}\nmutated sum-A {SUM_A}->{SUM_A+1}\n")
            check_census(expect_sum_a=SUM_A+1)  # must FAIL
            print("FAIL unexpected: seed passed"); return 1
        d, other = check_census()
        wall, maxt = run_fuzz(d, other)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane16)"
        assert sha(ROOT / QCWLAN[0]) == QCWLAN[2], "qcwlan read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; 17-set exact membership17/17; sumA23 sumU18; classes Aonly16/both1; "
              f"ctx pct13/bs0/none4; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
