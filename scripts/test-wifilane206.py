#!/usr/bin/env python3
"""WIFILANE206 harness: NON-HLOS segment-name table full parse (lane205 follow-up).\n\nBasis: scripts/test-wifilane205.py imported (lane205) for BL constants, SUFFIXES, DEM189 chain.\nMethod: BL streaming to NON-HLOS.bin.lz4, first 256KiB in memory; parse 32B entries from\n0xb000 (name12 + 20B rest) until all-zero name. Measured: x384 named entries 0xb000..0xe000,\nlast REGDB BIN @0xdfe0, MDT-suffixed x37, wifi rows: DATA MSC @0xdb60, WLANMDSPMBN @0xdb80,\nMODEMUW JSN @0xdba0, BDWLAN x33 @0xdbc0.., REGDB BIN @0xdfe0. Rest-field semantics stated\nunknown (bytes not interpreted). Scratch ONLY tmp/phase-wifilane206/. Fuzz Random(0xC206).\n"""
import hashlib, importlib.util, pathlib, random, shutil, sys, tarfile, time, zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane206"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane205 = _load("test_wifilane205", "test-wifilane205.py")
lane10 = lane205.lane10
uruns, mut_region, classifier_sanity, aruns = lane205.uruns, lane205.mut_region, lane205.classifier_sanity, lane205.aruns
DEM189, DEM_OFF = lane205.DEM189, lane205.DEM_OFF
VERDICT = "WIFILANE206-SEGTBL206-DEM12-FUZZ12-0VIOL"
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xC206, 12, 2.0, 45.0
import lz4.frame
TABLE_BASE, TABLE_END, N_ENTRIES, N_MDT = 0xb000, 0xe000, 384, 37
WIFI_ROWS = [(0xdb60, "DATA    MSC "), (0xdb80, "WLANMDSPMBN "), (0xdba0, "MODEMUW JSN "), (0xdfe0, "REGDB   BIN ")]

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def baseline_cheap(expect_count):
    qw = ROOT / lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_REL
    assert qw.exists() and qw.stat().st_size == lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SIZE and sha(qw) == lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SHA, "qcwlan.sys sha MATCH"
    d = qw.read_bytes(); dem, offs = [], {}
    for s, e, t in aruns(d):
        if ".bin" in t.lower():
            base = t.replace("\\", "/").rsplit("/", 1)[-1]; dem.append(base)
            if base not in offs: offs[base] = (s, d.lower().find(base.lower().encode()))
    assert dem == DEM189 and len(dem) == expect_count, f"demanded x{expect_count} (seed 12->11)"
    for n in DEM189: assert offs[n] == DEM_OFF[n], f"{n} offsets exact"
    log205 = (ROOT / "logs/phase-wifilane205-normal.log").read_text()
    assert "BDWLAN table x33" in log205, "lane205 BDWLAN x33 chained"
    print("BASELINE demanded12 MATCH; LANE205-CHAIN BDWLAN x33 suffixes")
    return dem

def table_pass():
    assert lane205.lane204.BL_ZIP.exists() and lane205.lane204.BL_ZIP.stat().st_size == lane205.lane204.BL_SIZE, "BL zip size MATCH"
    head = bytearray(); ts = time.monotonic()
    with zipfile.ZipFile(lane205.lane204.BL_ZIP) as z:
        assert [(i.filename, i.file_size) for i in z.infolist()] == lane205.lane204.OUTER_EXPECT, "BL outer exact"
        with z.open(z.infolist()[0], "r") as fh:
            with tarfile.open(fileobj=fh, mode="r|") as tf:
                for m in tf:
                    if m.name != "NON-HLOS.bin.lz4": continue
                    with lz4.frame.LZ4FrameFile(tf.extractfile(m), "rb") as lf:
                        head += lf.read(262144)
    names = []; off = TABLE_BASE
    while off+12 <= len(head):
        nm = bytes(head)[off:off+12]
        if nm == b"\x00"*12: break
        names.append((off, nm.decode("ascii", "replace"))); off += 32
    assert len(names) == N_ENTRIES and off == TABLE_END, f"named entries x{N_ENTRIES} {hex(TABLE_BASE)}..{hex(TABLE_END)} exact (got x{len(names)} end {hex(off)})"
    assert names[0][1].startswith(".") and names[1][1].startswith(".."), "first entries '.'/'..' exact"
    n_mdt = sum(1 for _, s in names if s.rstrip().endswith("MDT"))
    assert n_mdt == N_MDT, f"MDT-suffixed x{N_MDT} exact (got x{n_mdt})"
    by_off = dict(names)
    for o, want in WIFI_ROWS:
        assert by_off[o] == want, f"entry @{hex(o)} {want!r} exact (got {by_off.get(o)!r})"
    bdw = [(o, s) for o, s in names if s.startswith("BDWLAN")]
    assert len(bdw) == 33 and bdw[0][0] == 0xdbc0 and bdw[-1] == (0xdfc0, "BDWLAN  BIN "), "BDWLAN rows x33 first/last exact (lane205)"
    assert names[-1] == (0xdfe0, "REGDB   BIN "), "last entry REGDB BIN @0xdfe0 exact"
    print(f"SEGTBL206 entries x{N_ENTRIES} {hex(TABLE_BASE)}..{hex(TABLE_END)} MDT x{N_MDT} wifi-rows DATA-MSC/WLANMDSPMBN/MODEMUW/BDWLANx33/REGDB MATCH elapsed={time.monotonic()-ts:.1f}s")
    print("VERDICT plainly: 20B rest-fields not interpreted (semantics unknown); table = modem segment directory by name only")
    return names

def run_fuzz(dem):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; ts = time.monotonic()
    orig0 = ("\n".join([f"BDWLAN  {s} " for s in lane205.SUFFIXES] + ["REGDB   BIN ", "WLANMDSPMBN "] + dem) + "\n").encode()
    assert orig0.lower().count(b"bdwlan") == 34, "fixture baseline BDWLAN x34 incl demanded30"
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
    print(f"FUZZ-DONE seed=0xC206 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        names = table_pass()
        wall, maxt = run_fuzz(dem)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane206)"
        print(f"live OK: {VERDICT}; NON-HLOS segtable x384 MDT x37 wifi-rows exact last=REGDB; "
              f"fuzz12 seed0xC206 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
