#!/usr/bin/env python3
"""WIFILANE207 harness: NON-HLOS wifi-row rest-fields pinned verbatim (no semantics claimed).\n\nBasis: scripts/test-wifilane206.py imported (lane206) for table parse + BL constants.\nMethod: same streaming capture; for the x6 wifi rows assert name12 + rest20 hex EXACT\n(measured explore). Rest-field semantics NOT-EVIDENCED (no interpretation asserted);\npattern note only: rest[0:2]==1800 for all x6. BDWLAN-102 vs BDWLAN-BIN rest diff pinned.\nScratch ONLY tmp/phase-wifilane207/. Fuzz Random(0xC207); seed expect 11 FAIL rc1.\n"""
import hashlib, importlib.util, pathlib, random, shutil, sys, time, zipfile, tarfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane207"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane206 = _load("test_wifilane206", "test-wifilane206.py")
lane10 = lane206.lane10
uruns, mut_region, classifier_sanity, aruns = lane206.uruns, lane206.mut_region, lane206.classifier_sanity, lane206.aruns
DEM189, DEM_OFF = lane206.DEM189, lane206.DEM_OFF
VERDICT = "WIFILANE207-REST207-DEM12-FUZZ12-0VIOL"
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xC207, 12, 2.0, 45.0
import lz4.frame
ROWS = {  # off -> (name12, rest20_hex)
 0xdb60: ("DATA    MSC ", "18008c745d585d580000236d5d586c0e881f0900"),
 0xdb80: ("WLANMDSPMBN ", "1800a7765d585d580000a7765d58910e00303a00"),
 0xdba0: ("MODEMUW JSN ", "18008c745d585d580000236d5d587a0fc9020000"),
 0xdbc0: ("BDWLAN  102 ", "18008c745d585d580000236d5d587b0fd8660000"),
 0xdfc0: ("BDWLAN  BIN ", "18008c745d585d580000236d5d58bb0fd8660000"),
 0xdfe0: ("REGDB   BIN ", "18008c745d585d580000236d5d58bd0f944b0000"),
}

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def baseline_cheap(expect_count):
    qw = ROOT / lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_REL
    assert qw.exists() and qw.stat().st_size == lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SIZE and sha(qw) == lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SHA, "qcwlan.sys sha MATCH"
    d = qw.read_bytes(); dem, offs = [], {}
    for s, e, t in aruns(d):
        if ".bin" in t.lower():
            base = t.replace("\\", "/").rsplit("/", 1)[-1]; dem.append(base)
            if base not in offs: offs[base] = (s, d.lower().find(base.lower().encode()))
    assert dem == DEM189 and len(dem) == expect_count, f"demanded x{expect_count} (seed 12->11)"
    for n in DEM189: assert offs[n] == DEM_OFF[n], f"{n} offsets exact"
    log206 = (ROOT / "logs/phase-wifilane206-normal.log").read_text()
    assert "SEGTBL206 entries x384" in log206, "lane206 segtable chained"
    print("BASELINE demanded12 MATCH; LANE206-CHAIN segtable x384")
    return dem

def rows_pass():
    assert lane206.lane205.lane204.BL_ZIP.exists() and lane206.lane205.lane204.BL_ZIP.stat().st_size == lane206.lane205.lane204.BL_SIZE, "BL zip size MATCH"
    head = bytearray()
    with zipfile.ZipFile(lane206.lane205.lane204.BL_ZIP) as z:
        assert [(i.filename, i.file_size) for i in z.infolist()] == lane206.lane205.lane204.OUTER_EXPECT, "BL outer exact"
        with z.open(z.infolist()[0], "r") as fh:
            with tarfile.open(fileobj=fh, mode="r|") as tf:
                for m in tf:
                    if m.name != "NON-HLOS.bin.lz4": continue
                    with lz4.frame.LZ4FrameFile(tf.extractfile(m), "rb") as lf:
                        head += lf.read(262144)
    for off, (name, resthex) in ROWS.items():
        got_name = bytes(head)[off:off+12].decode()
        got_rest = bytes(head)[off+12:off+32].hex()
        assert got_name == name, f"@{hex(off)} name {name!r} exact"
        assert got_rest == resthex, f"@{hex(off)} rest20 exact (got {got_rest})"
        assert got_rest[:4] == "1800", f"@{hex(off)} rest-prefix 1800 (pattern only)"
        print(f"REST207 @{hex(off)} {name!r} rest20={resthex} MATCH")
    a = bytes.fromhex(ROWS[0xdbc0][1]); b = bytes.fromhex(ROWS[0xdfc0][1])
    diffpos = [i for i in range(20) if a[i] != b[i]]
    assert diffpos == [14], f"BDWLAN102-vs-BIN rest diff only byte14 (got {diffpos})"
    print("REST207-VERDICT: x6 wifi-row rest20 pinned verbatim; semantics NOT-EVIDENCED (no interpretation); 102/BIN diff byte14 only")
    return diffpos

def run_fuzz(dem):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; ts = time.monotonic()
    orig0 = ("\n".join([f"{n}|{r}" for n, r in ROWS.values()] + dem) + "\n").encode()
    assert orig0.lower().count(b"bdwlan") == 3, "fixture baseline BDWLAN x3 (102/BIN/demanded30)"
    for i in range(N_FUZZ):
        kind = i % 7; t0 = time.monotonic()
        try:
            mutated = mut_region(orig0, rng, kind)
            path = TMP / f"fuzz-case-{i:02d}.bin"; path.write_bytes(mutated)
            data = path.read_bytes(); assert data == mutated
            classifier_sanity(data)
            el = time.monotonic() - t0; maxt = max(maxt, el)
            assert el <= CASE_MAX_S
            print(f"FUZZ case={i:02d} kind={lane10.fuzz9.REGION_KINDS[kind]} len={len(data)} elapsed={el:.3f}s OK")
        except AssertionError as ex:
            violations.append(f"case-{i:02d}: {ex}"); print(f"FUZZ case={i:02d} VIOLATION {ex}")
        except Exception as ex:
            violations.append(f"case-{i:02d}: {type(ex).__name__}: {ex}"); print(f"FUZZ case={i:02d} VIOLATION {type(ex).__name__}: {ex}")
    wall = time.monotonic() - ts
    print(f"FUZZ-DONE seed=0xC207 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
    assert wall <= WALL_MAX_S and violations == []
    return wall, maxt

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed-expectation.txt").write_text(f"{VERDICT}\nmutated demanded count 12->11\n")
            baseline_cheap(expect_count=11)
            print("FAIL unexpected: seed passed"); return 1
        dem = baseline_cheap(expect_count=12)
        rows_pass()
        wall, maxt = run_fuzz(dem)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane207)"
        print(f"live OK: {VERDICT}; x6 wifi rest20 pinned verbatim (semantics unknown, 102/BIN diff byte14); "
              f"fuzz12 seed0xC207 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
