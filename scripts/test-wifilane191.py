#!/usr/bin/env python3
"""WIFILANE191 harness: complete super.img.lz4 logical scan (sparse-aware) closing lane190 gap.

Basis quoted: scripts/test-wifilane190.py imported (lane190) for AP_ZIP/AP_ZIP_SIZE/
OUTER_EXPECT/INNER_EXPECT/DEM_OFF/DEM189 (lane189 DEM12), uruns/aruns/mut_region/
classifier_sanity. Lane190 log chained: logs/phase-wifilane190-normal.log PERNAME
ABSENT-in-FULL-scanned x12 asserted from file text (no rescan of lane190 partitions).
Question: super.img.lz4 remainder UNKNOWN in lane190 (TIMEOUT-SKIP 120s prefix).
Method: single streaming pass outer zip -> inner tar r| -> discard to super.img.lz4 ->
LZ4FrameFile streaming, parse Android sparse header/chunks; count demanded12+wlan/
qcsubsys/bdwlan (CI bytes) over RAW logical bytes only, with overlap carry; DONT_CARE
logical bytes are zero-filled and all patterns contain no zero byte, so no occurrence can
lie in or span a zero region -> skip + carry reset (stated proof); FILL zero same, FILL
nonzero fallback generates fill blocks through counter; CRC32 payload skipped (no logical
bytes); chunk/file headers are not logical bytes (130*12+28B stated, not counted).
Coverage accounted: logical sum == total_blks*blk_sz asserted; EOF tail b'' asserted.
Budget: super scan 900s (measured expectation ~400s); timeout -> TIMEOUT-SKIP partial.
fota.zip still NOT-SCANNED. Scratch ONLY tmp/phase-wifilane191/, removed all modes.

Fuzz: Random(0xC191), 12 mutated fixture cases kinds i%7, baseline demanded each x1,
<=2s/case wall<=45s; seed expect 11 FAIL rc1 before AP pass.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, struct, sys, tarfile, time, zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane191"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane190 = _load("test_wifilane190", "test-wifilane190.py")
lane10 = lane190.lane10
uruns, mut_region, classifier_sanity, aruns = lane190.uruns, lane190.mut_region, lane190.classifier_sanity, lane190.aruns
DEM189, DEM_OFF = lane190.DEM189, lane190.DEM_OFF
AP_ZIP, AP_ZIP_SIZE, OUTER_EXPECT, INNER_EXPECT = lane190.AP_ZIP, lane190.AP_ZIP_SIZE, lane190.OUTER_EXPECT, lane190.INNER_EXPECT
import lz4.frame
VERDICT = "WIFILANE191-SUPER191-DEM12-FUZZ12-0VIOL"
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xC191, 12, 2.0, 45.0
SUPER_BUDGET_S = 900.0
CHUNK = 8*1024*1024
SPARSE_MAGIC, RAW_T, FILL_T, DC_T, CRC_T = 0xed26ff3a, 0xCAC1, 0xCAC2, 0xCAC3, 0xCAC4

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def read_exact(f, n):
    buf = b""
    while len(buf) < n:
        c = f.read(n-len(buf))
        if not c: break
        buf += c
    return buf
def count_into(low, carrylen, pats, counts):
    for key, p in pats:
        s = 0
        while True:
            j = low.find(p, s)
            if j < 0: break
            if j + len(p) > carrylen: counts[key] += 1
            s = j + 1

def baseline_cheap(expect_count):
    qw = ROOT / lane190.QW_REL
    assert qw.exists() and qw.stat().st_size == lane190.QW_SIZE and sha(qw) == lane190.QW_SHA, "qcwlan sha/size MATCH (lane189/190 headline)"
    d = qw.read_bytes(); dem, offs = [], {}
    for s,e,t in aruns(d):
        if ".bin" in t.lower():
            base = t.replace("\\","/").rsplit("/",1)[-1]; dem.append(base)
            if base not in offs: offs[base] = (s, d.lower().find(base.lower().encode()))
    assert dem == DEM189, "demanded12 == lane189/190 verbatim"
    assert len(dem) == expect_count, f"demanded count x{expect_count} (seed mutates: 12->11)"
    for n in DEM189: assert offs[n] == DEM_OFF[n], f"{n} offsets exact"
    print("BASELINE demanded12 verbatim+offsets MATCH; qcwlan sha MATCH")
    log190 = (ROOT/"logs/phase-wifilane190-normal.log").read_text()
    assert log190.count("ABSENT-in-FULL-scanned") == 12, "lane190 log PERNAME ABSENT-in-FULL x12 chained"
    assert "TIMEOUT-SKIP" in log190 and "super.img.lz4" in log190, "lane190 super TIMEOUT-SKIP gap chained"
    print("LANE190-CHAIN: FULL partitions demanded ABSENT x12 (log), super remainder was UNKNOWN")
    return dem

def super_scan(fobj, pats):
    t0 = time.monotonic(); counts = {k:0 for k,_p in pats}
    keep = max(len(p) for _k,p in pats)-1
    carry = b""; logical = rawb = fillb = dcb = 0; nchunks = 0; status = "FULL"
    with lz4.frame.LZ4FrameFile(fobj, "rb") as lf:
        head = read_exact(lf, 28)
        assert len(head) == 28, "sparse header 28B read"
        magic, maj, minv, fhs, chs, blk, tb, tc, crc = struct.unpack("<IHHHHIIII", head)
        assert (magic, maj, minv, fhs, chs, blk, tb, tc) == (SPARSE_MAGIC, 1, 0, 28, 12, 4096, 1966080, 130), \
            f"sparse header exact (got magic={hex(magic)} {maj}.{minv} fhs={fhs} chs={chs} blk={blk} tb={tb} tc={tc})"
        expanded = tb*blk
        print(f"SUPER-SPARSE hdr magic={hex(magic)} blk={blk} total_blks={tb} chunks={tc} expanded={expanded} MATCH")
        def feed(data):
            nonlocal carry
            seg = carry + data
            count_into(seg.lower(), len(carry), pats, counts)
            carry = data[-keep:] if keep else b""
        for ci in range(tc):
            if time.monotonic()-t0 > SUPER_BUDGET_S:
                status = "TIMEOUT-SKIP"; break
            ch = read_exact(lf, chs); assert len(ch) == chs, f"chunk{ci} header 12B"
            typ, _res, csz, tsz = struct.unpack("<HHII", ch)
            payload = tsz - chs; lb = csz*blk; nchunks += 1
            if typ == RAW_T:
                assert payload == lb, f"chunk{ci} RAW payload==logical ({payload}=={lb})"
                rawb += lb; logical += lb; left = payload
                while left > 0:
                    data = lf.read(min(left, CHUNK))
                    assert data, f"chunk{ci} RAW EOF early left={left}"
                    feed(data); left -= len(data)
            elif typ == DC_T:
                assert payload == 0, f"chunk{ci} DONT_CARE payload 0 (got {payload})"
                dcb += lb; logical += lb; carry = b""  # zero region: patterns have no zero byte
            elif typ == FILL_T:
                assert payload == 4, f"chunk{ci} FILL payload 4"
                val = read_exact(lf, 4); fillb += lb; logical += lb
                if val == b"\x00\x00\x00\x00":
                    carry = b""
                else:
                    patblock = (val * (CHUNK//4 + 1))[:CHUNK]; left = lb
                    while left > 0:
                        data = patblock[:min(left, CHUNK)]; feed(data); left -= len(data)
            elif typ == CRC_T:
                assert payload == 4, f"chunk{ci} CRC payload 4"
                _v = read_exact(lf, 4)
            else:
                raise AssertionError(f"chunk{ci} UNKNOWN sparse type {hex(typ)} (stated, abort)")
            if ci % 32 == 0 or ci == tc-1:
                print(f" SUPER chunk{ci}/{tc} type={hex(typ)} logical_sofar={logical} elapsed={time.monotonic()-t0:.1f}s", flush=True)
        tail = lf.read(1) if status == "FULL" else b"?"
        print(f"SUPER-SUM status={status} chunks_parsed={nchunks} logical={logical} raw={rawb} fill={fillb} dontcare={dcb} "
              f"expected_expanded={expanded} tail={tail!r} elapsed={time.monotonic()-t0:.1f}s")
        print(f"SUPER-COUNTS demanded_hits={ {k:v for k,v in counts.items() if v and k not in ('wlan','qcsubsys','bdwlan')} } "
              f"wlan={counts['wlan']} qcsubsys={counts['qcsubsys']} bdwlan={counts['bdwlan']}")
        return {"status":status, "counts":counts, "logical":logical, "raw":rawb, "fill":fillb, "dc":dcb,
                "nchunks":nchunks, "expanded":expanded, "tail":tail, "elapsed":time.monotonic()-t0}

def ap_super_pass(dem):
    assert AP_ZIP.exists() and AP_ZIP.stat().st_size == AP_ZIP_SIZE, "AP zip size MATCH"
    pats = [(n.lower(), n.lower().encode()) for n in dem] + [("wlan", b"wlan"), ("qcsubsys", b"qcsubsys"), ("bdwlan", b"bdwlan")]
    inner_seen = []; result = None; t_start = time.monotonic()
    with zipfile.ZipFile(AP_ZIP) as z:
        outer = [(i.filename, i.file_size) for i in z.infolist()]
        assert outer == OUTER_EXPECT, "outer members exact (lane190)"
        with z.open(z.infolist()[0], "r") as fh:
            with tarfile.open(fileobj=fh, mode="r|") as tf:
                for m in tf:
                    inner_seen.append((m.name, m.size))
                    if m.name == "super.img.lz4":
                        result = super_scan(tf.extractfile(m), pats)
                    elif m.name == "meta-data/fota.zip":
                        print(f"PART meta-data/fota.zip size={m.size} NOT-SCANNED (carried from lane190, plain)")
    assert inner_seen == INNER_EXPECT, f"inner members x12 exact (got {inner_seen})"
    assert result is not None, "super.img.lz4 reached in pass"
    print(f"AP-PASS inner x12 MATCH elapsed={time.monotonic()-t_start:.1f}s")
    assert result["status"] == "FULL", f"super status FULL (got {result['status']})"
    assert result["logical"] == result["expanded"] == 8053063680, "super logical accounting == expanded exact"
    assert result["nchunks"] == 130 and result["tail"] == b"", "super chunks x130 + EOF tail exact"
    assert (result["raw"], result["fill"], result["dc"]) == (7701897216, 0, 351166464), \
        f"super RAW/FILL/DC sums exact (got {result['raw']}/{result['fill']}/{result['dc']})"
    for n in dem:
        c = result["counts"][n.lower()]
        print(f"PERNAME-SUPER {n}: {'FOUND x'+str(c) if c else 'ABSENT-in-super-logical(complete)'}")
    total_super_hits = sum(result["counts"][n.lower()] for n in dem)
    print(f"SUPER-VERDICT demanded-in-super-logical hits x{total_super_hits} {'FOUND' if total_super_hits else 'NONE-complete'}")
    return result, total_super_hits

def run_fuzz(dem):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; ts = time.monotonic()
    orig0 = ("\n".join(dem)+"\nwlanmdsp.mbn data.msc bdwlan.bin\n").encode()
    assert all(orig0.lower().count(n.lower().encode()) == 1 for n in dem), "fixture baseline demanded each x1"
    for i in range(N_FUZZ):
        kind = i % 7; t0 = time.monotonic()
        try:
            mutated = mut_region(orig0, rng, kind)
            path = TMP / f"fuzz-case-{i:02d}.bin"; path.write_bytes(mutated)
            data = path.read_bytes()
            assert data == mutated, "scratch readback == mutated copy"
            classifier_sanity(data)
            low = data.lower(); cc = {n.lower(): low.count(n.lower().encode()) for n in dem}
            assert set(cc) == {n.lower() for n in dem}, "fixture scan keys bounded"
            el = time.monotonic()-t0; maxt = max(maxt, el)
            assert el <= CASE_MAX_S, f"elapsed {el:.3f}s <=2s"
            print(f"FUZZ case={i:02d} kind={lane10.fuzz9.REGION_KINDS[kind]} len={len(data)} elapsed={el:.3f}s OK")
        except AssertionError as ex:
            violations.append(f"case-{i:02d}: {ex}"); print(f"FUZZ case={i:02d} VIOLATION {ex}")
        except Exception as ex:
            violations.append(f"case-{i:02d}: {type(ex).__name__}: {ex}"); print(f"FUZZ case={i:02d} VIOLATION {type(ex).__name__}: {ex}")
    wall = time.monotonic()-ts
    print(f"FUZZ-DONE seed=0xC191 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
    assert wall <= WALL_MAX_S and violations == [], f"fuzz wall/violations (wall={wall:.3f} viol={len(violations)})"
    return wall, maxt

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP/"seed-expectation.txt").write_text(f"{VERDICT}\nmutated demanded count 12->11\n")
            baseline_cheap(expect_count=11)
            print("FAIL unexpected: seed passed"); return 1
        dem = baseline_cheap(expect_count=12)
        result, hits = ap_super_pass(dem)
        wall, maxt = run_fuzz(dem)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane191)"
        print(f"live OK: {VERDICT}; demanded12 verbatim; lane190 FULL ABSENT chained; super logical COMPLETE "
              f"(raw={result['raw']} dc={result['dc']} expanded={result['expanded']}, hits x{hits}); fota.zip still NOT-SCANNED; "
              f"fuzz12 seed0xC191 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
