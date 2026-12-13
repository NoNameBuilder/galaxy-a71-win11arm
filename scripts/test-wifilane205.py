#!/usr/bin/env python3
"""WIFILANE205 harness: NON-HLOS.bin.lz4 BDWLAN segment-name table (BL lane204 follow-up).\n\nBasis: scripts/test-wifilane204.py imported (lane204) for BL constants + DEM189 chain.\nMethod: streaming BL outer->inner tar, NON-HLOS.bin.lz4 LZ4FrameFile streaming; capture\nfirst 256KiB decompressed in memory only; CI regex BDWLAN entries in 12-char fields.\nMeasured (explore1): decompressed 66089472B; bdwlan substring hits x33 contiguous stride\n0x20 from 0xdbc0; suffixes list below + following BDWLAN BIN / REGDB BIN entries; preceding\nentries MDT/DATA MSC/WLANMDSP MBN/MODEMUW JSN in same table. Demanded30 name absent (lane204).\nScratch ONLY tmp/phase-wifilane205/. Fuzz Random(0xC205); seed expect 11 FAIL rc1 pre-scan.\n"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, tarfile, time, zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane205"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane204 = _load("test_wifilane204", "test-wifilane204.py")
lane10 = lane204.lane10
uruns, mut_region, classifier_sanity, aruns = lane204.uruns, lane204.mut_region, lane204.classifier_sanity, lane204.aruns
DEM189, DEM_OFF = lane204.DEM189, lane204.DEM_OFF
VERDICT = "WIFILANE205-NONHLOS205-DEM12-FUZZ12-0VIOL"
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xC205, 12, 2.0, 45.0
import lz4.frame
SUFFIXES = ["102","104","105","106","107","108","109","10E","10F","202","B04","B07","B09","B0A","B0B","B0D","B0E","B0F","B14","B15","B30","B31","B32","B33","B34","B35","B36","B37","B38","B4C","B4D","B53","BIN"]
NONHLOS_DECOMPRESSED = 66089472
FIRST_OFF = 0xdbc0

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def baseline_cheap(expect_count):
    qw = ROOT / lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_REL
    assert qw.exists() and qw.stat().st_size == lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SIZE and sha(qw) == lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SHA, "qcwlan.sys sha MATCH"
    d = qw.read_bytes(); dem, offs = [], {}
    for s, e, t in aruns(d):
        if ".bin" in t.lower():
            base = t.replace("\\", "/").rsplit("/", 1)[-1]; dem.append(base)
            if base not in offs: offs[base] = (s, d.lower().find(base.lower().encode()))
    assert dem == DEM189 and len(dem) == expect_count, f"demanded x{expect_count} (seed 12->11)"
    for n in DEM189: assert offs[n] == DEM_OFF[n], f"{n} offsets exact"
    log204 = (ROOT / "logs/phase-wifilane204-normal.log").read_text()
    assert "NON-HLOS.bin.lz4 status=FULL" in log204 and "bdwlan=33" in log204, "lane204 NON-HLOS bdwlan x33 chained"
    print("BASELINE demanded12 MATCH; LANE204-CHAIN NON-HLOS bdwlan x33")
    return dem

def nonhlos_pass():
    assert lane204.BL_ZIP.exists() and lane204.BL_ZIP.stat().st_size == lane204.BL_SIZE, "BL zip size MATCH"
    head = bytearray(); total = 0; ts = time.monotonic()
    with zipfile.ZipFile(lane204.BL_ZIP) as z:
        assert [(i.filename, i.file_size) for i in z.infolist()] == lane204.OUTER_EXPECT, "BL outer exact"
        with z.open(z.infolist()[0], "r") as fh:
            with tarfile.open(fileobj=fh, mode="r|") as tf:
                for m in tf:
                    if m.name != "NON-HLOS.bin.lz4": continue
                    with lz4.frame.LZ4FrameFile(tf.extractfile(m), "rb") as lf:
                        while True:
                            data = lf.read(8*1024*1024)
                            if not data: break
                            total += len(data)
                            if len(head) < 262144: head += data[:262144-len(head)]
    assert total == NONHLOS_DECOMPRESSED, f"NON-HLOS decompressed {NONHLOS_DECOMPRESSED} exact (got {total})"
    low = bytes(head).lower()
    offs = [m.start() for m in re.finditer(b"bdwlan", low)]
    assert len(offs) == 33, f"bdwlan hits in head x33 exact (got x{len(offs)})"
    assert offs[0] == FIRST_OFF, f"first BDWLAN entry @{hex(FIRST_OFF)} exact"
    assert all(offs[i+1]-offs[i] == 0x20 for i in range(len(offs)-1)), "BDWLAN entries stride 0x20 exact"
    got_suffixes = []
    for o in offs:
        field = bytes(head)[o:o+12].decode("ascii", "replace")
        got_suffixes.append(field.split()[-1] if len(field.split()) > 1 else "?")
    assert got_suffixes == SUFFIXES, f"BDWLAN suffixes x33 exact (got {got_suffixes})"
    tail = bytes(head)[offs[-1]+0x20:offs[-1]+0x40]
    assert b"REGDB" in tail, "REGDB BIN entry follows BDWLAN BIN (next table slot)"
    assert b"WLANMDSPMBN" in bytes(head) and b"DATA    MSC" in bytes(head), "preceding WLANMDSP/DATA-MSC entries present"
    print(f"NONHLOS-TABLE decompressed={total} bdwlan x33 first@{hex(offs[0])} last@{hex(offs[-1])} stride=0x20 suffixes={SUFFIXES} REGDB-next MATCH elapsed={time.monotonic()-ts:.1f}s")
    print("VERDICT plainly: modem segment names BDWLAN<cc> x32 + BDWLAN BIN x1 (country/region cal segments by name only); content semantics NOT-EVIDENCED")
    return offs

def run_fuzz(dem):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; ts = time.monotonic()
    spec_lines = "\n".join(f"BDWLAN  {s} " for s in SUFFIXES)
    assert spec_lines.lower().count("bdwlan") == 33, "fixture baseline BDWLAN x33 (spec lines only)"
    orig0 = (spec_lines + "\n" + "\n".join(dem) + "\n").encode()
    assert orig0.lower().count(b"bdwlan") == 34, "fixture baseline BDWLAN x34 incl demanded bdwlan30.bin"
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
    print(f"FUZZ-DONE seed=0xC205 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        offs = nonhlos_pass()
        wall, maxt = run_fuzz(dem)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane205)"
        print(f"live OK: {VERDICT}; NON-HLOS BDWLAN table x33 suffixes exact @{hex(offs[0])}..{hex(offs[-1])} + REGDB next; "
              f"fuzz12 seed0xC205 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
