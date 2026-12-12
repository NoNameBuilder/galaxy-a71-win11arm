#!/usr/bin/env python3
"""WIFILANE18 harness: +-256B U-contexts around rfs\\msm\\mpss hits, base-vs-ti (stdlib only).

Basis quoted: scripts/test-wifilane17.py imported (lane17) for uruns (UTF16>=4 maximal runs),
pat_hits (overlapping byte find; CI = lower() both sides, lane17 method), maximal_urun
(2-byte-unit expansion), mut_region (fuzz9 kinds), classifier_sanity, BS, file table tokens.
Window method stated: uruns runs whose [start,end) OVERLAPS [hit-256,hit+256] (byte offsets),
offset-sorted. Containing run = uruns run with start<=hit<end. Neighbors = uruns idx-1/+1
(file order), display text[:80]. No audit doc. Binaries read-only.

Task4 tokens CI byte-searches A-form and U-form separately in both .sys files.
Task5 fuzz: Random(0x18), 12 cases cycling [hit-256,hit+256] slices of both files, mut_region
kinds i%7, scratch tmp/phase-wifilane18/. Checks: readback, classifier sanity, uruns count bound
n*8<=len (each run >=4 chars = >=8B disjoint), containing-run extraction in-buffer when pattern
hit survives, elapsed<=2s, wall<=45s. Baseline containing-run texts asserted verbatim
(seed flips expected text -> FAIL rc1). Scratch removed all modes; normal asserts absent.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane18"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane17 = _load("test_wifilane17", "test-wifilane17.py")
lane10 = lane17.lane10
uruns, pat_hits, maximal_urun, mut_region, classifier_sanity = (
    lane17.uruns, lane17.pat_hits, lane17.maximal_urun, lane17.mut_region, lane17.classifier_sanity)
BS = lane17.BS
VERDICT = "WIFILANE18-RFSCTX5X2-TIEQ-FUZZ12-0VIOL"
BASE_REL = "vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.sys"
TI_REL = "vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsysti7150.sys"
FILES = [("base", BASE_REL, 784600, "ec282849a4fced122f8ec006db1871e88d2ce9b9ac763602a65be2efcd358ceb", 0x36e84),
         ("ti", TI_REL, 783752, "6ba87dd59ee8dc8738870b150633c9dbb41b8822c055d944a463a6d14d302047", 0x36d04)]
RFS_PAT = BS.join(["rfs","msm","mpss"])
CONTAINING = BS+"DriverData"+BS+"QUALCOMM"+BS+"TFTP"+BS+"rfs"+BS+"msm"+BS+"mpss"+BS+"ramdumps"+BS
WIN = {
 "base":[(0x36e18,0x36e4c,"pd_dump_wlan_process.*.elf"),
  (0x36e50,0x36eb0,CONTAINING),(0x36eb8,0x36eec,"pd_dump_wlan_process.count"),
  (0x36f00,0x36f24,"pd_dump*audio*.elf"),
  (0x36f28,0x36f88,BS+"DriverData"+BS+"QUALCOMM"+BS+"TFTP"+BS+"rfs"+BS+"msm"+BS+"adsp"+BS+"ramdumps"+BS)],
 "ti":[(0x36c98,0x36ccc,"pd_dump_wlan_process.*.elf"),
  (0x36cd0,0x36d30,CONTAINING),(0x36d38,0x36d6c,"pd_dump_wlan_process.count"),
  (0x36d80,0x36da4,"pd_dump*audio*.elf"),
  (0x36da8,0x36e08,BS+"DriverData"+BS+"QUALCOMM"+BS+"TFTP"+BS+"rfs"+BS+"msm"+BS+"adsp"+BS+"ramdumps"+BS)]}
CONTAINING_SPAN = {"base":(0x36e50,0x36eb0),"ti":(0x36cd0,0x36d30)}
NEIGHBORS = {"base":("pd_dump_wlan_process.*.elf","pd_dump_wlan_process.count"),
             "ti":("pd_dump_wlan_process.*.elf","pd_dump_wlan_process.count")}
TOKENS = [("WlanPathMapping",{"A":0,"U":1}),("Hashmapping",{"A":0,"U":0}),("Registry",{"A":3,"U":2})]
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x18, 12, 2.0, 45.0

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def find_all(data, pat):
    out, i = [], 0
    while True:
        j = data.find(pat, i)
        if j < 0: return out
        out.append(j); i = j + 1

def check_census(expect_containing=CONTAINING):
    print("TASK1 shas/hits:")
    datas = {}
    for label, rel, size, want, hit_want in FILES:
        p = ROOT / rel
        assert p.exists() and p.stat().st_size == size and sha(p) == want, f"{label} sha/size MATCH lane17 (drift headline)"
        print(f"  SHA {label} {rel} size={size} sha256={want} MATCH")
        d = p.read_bytes(); datas[label] = d
        hh = find_all(d, RFS_PAT.encode("utf-16le"))
        assert hh == [hit_want], f"{label} rfs U hits single @{hex(hit_want)} exact (drift headline)"
        print(f"  HIT {label} rfs-U x1 @{hex(hh[0])}")
    # Task2 contexts
    containing_texts, neighbor_sets = {}, {}
    for label, rel, size, want, hit_want in FILES:
        d = datas[label]; hit = hit_want
        U = [(s,e,t) for s,e,_enc,t in uruns(d)]
        win = [(s,e,t) for s,e,t in U if s < hit+256 and e > hit-256]
        assert win == WIN[label] and len(win) <= 12, f"{label} overlapping +-256 U-runs x5 exact <=12"
        idx = [i for i,(s,e,t) in enumerate(U) if s <= hit < e][0]
        cs, ce, ct = U[idx]
        assert (cs, ce) == CONTAINING_SPAN[label] and ct == expect_containing, f"{label} containing run span/text exact"
        assert len(ct) <= 200, f"{label} containing len<=200 (display trunc stated, none needed)"
        # maximal_urun cross-check from pattern start
        ms, me, mt = maximal_urun(d, hit)
        assert (ms, me, mt) == (cs, ce, ct), f"{label} maximal_urun(pattern-start) == containing run"
        prev_t, next_t = U[idx-1][2], U[idx+1][2]
        assert (prev_t, next_t) == NEIGHBORS[label], f"{label} neighbor -(prev)/+(next) texts exact"
        assert len(prev_t) <= 80 and len(next_t) <= 80, f"{label} neighbor texts <=80c"
        containing_texts[label] = ct; neighbor_sets[label] = {prev_t, next_t}
        print(f"TASK2 {label} window-overlap x{len(win)} (hit@{hex(hit)}):")
        for s,e,t in win: print(f"  URUN {label} {hex(s)}..{hex(e)} {t!r}")
        print(f"  CONTAINING {label} [{hex(cs)}..{hex(ce)}) len={len(ct)} text={ct!r}")
        print(f"  NEIGHBORS {label} prev@{hex(U[idx-1][0])} {prev_t[:80]!r} next@{hex(U[idx+1][0])} {next_t[:80]!r}")
    # Task3 comparison
    identical = containing_texts["base"] == containing_texts["ti"]
    assert identical, "containing-run texts base==ti identical x48c exact"
    shared_neigh = neighbor_sets["base"] & neighbor_sets["ti"]
    assert len(shared_neigh) == 2 and shared_neigh == {"pd_dump_wlan_process.*.elf","pd_dump_wlan_process.count"}, \
        "neighbor shared-set x2 exact"
    print(f"TASK3 containing identical={identical} (base==ti {CONTAINING!r}); neighbor shared-set x{len(shared_neigh)} {sorted(shared_neigh)}")
    # Task4 tokens
    print("TASK4 token CI counts (A/U forms):")
    for tok, want_counts in TOKENS:
        for label, rel, size, w, hw in FILES:
            got = {enc: len(pat_hits(datas[label], tok, True, enc)) for enc in ("A","U")}
            assert got == want_counts, f"{label} token {tok} CI counts exact"
            print(f"  TOK {label} {tok} A={got['A']} U={got['U']}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    pat = RFS_PAT.encode("utf-16le")
    for i in range(N_FUZZ):
        label = FILES[i % 2][0]; hit = FILES[i % 2][4]; kind = i % 7; t0 = time.monotonic()
        orig = datas[label][hit-256:hit+256]
        try:
            mutated = mut_region(orig, rng, kind)
            path = TMP / f"fuzz-case-{i:02d}.bin"; path.write_bytes(mutated)
            data = path.read_bytes()
            assert data == mutated, "scratch readback == mutated copy"
            classifier_sanity(data)
            U = uruns(data)
            assert len(U)*8 <= len(data), "uruns count bounded n*8<=len"
            sub = data.find(pat)
            if sub >= 0:
                s,e,t = maximal_urun(data, sub)
                assert 0 <= s <= sub < e <= len(data), "extracted containing run in-buffer"
            el = time.monotonic() - t0; maxt = max(maxt, el)
            assert el <= CASE_MAX_S, f"elapsed {el:.3f}s <=2s"
            print(f"FUZZ case={i:02d} file={label} kind={lane10.fuzz9.REGION_KINDS[kind]} len={len(data)} "
                  f"uruns={len(U)} rfs_sub={sub} elapsed={el:.3f}s OK")
        except AssertionError as ex:
            violations.append(f"case-{i:02d}({label}): AssertionError: {ex}")
            print(f"FUZZ case={i:02d} file={label} VIOLATION {ex}")
        except Exception as ex:
            violations.append(f"case-{i:02d}({label}): {type(ex).__name__}: {ex}")
            print(f"FUZZ case={i:02d} file={label} VIOLATION {type(ex).__name__}: {ex}")
    wall = time.monotonic() - t_start
    print(f"FUZZ-DONE seed=0x18 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
    for v in violations: print(f"  VIOLATION {v}")
    assert wall <= WALL_MAX_S, f"wall {wall:.3f}s <=45s"
    assert violations == [], f"fuzz violations x{len(violations)} must be 0"
    return wall, maxt

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed-expectation.txt").write_text(f"{VERDICT}\nmutated containing-run text\n")
            check_census(expect_containing="FLIPPED-TEXT")  # must FAIL
            print("FAIL unexpected: seed passed"); return 1
        datas = check_census()
        wall, maxt = run_fuzz(datas)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane18)"
        for rel,size,want in [(f[1],f[2],f[3]) for f in FILES]:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; hits base@0x36e84/ti@0x36d04; containing identical x48c; windows5/5; "
              f"neighbors shared2; TOK WlanPathMapping U1 Hashmapping0 Registry A3U2 both; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
