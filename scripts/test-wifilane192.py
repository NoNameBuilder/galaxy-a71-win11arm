#!/usr/bin/env python3
"""WIFILANE192 harness: localize lane191 FOUND bdwlctl.bin x2 (+bdwlan x5) in super logical.

Basis: scripts/test-wifilane191.py imported (lane191) for AP constants, DEM_OFF/DEM189,
uruns/aruns/mut_region/classifier_sanity, sparse method (RAW counting, DONT_CARE zero-skip
with carry reset, FILL fallback/none, CRC skip, logical accounting, EOF tail).
Question: lane191 SUPER-COUNTS demanded_hits={'bdwlctl.bin': 2} (byte strings in RAW logical
bytes). Localize: logical offset (start) of each bdwlctl.bin + bdwlan hit, sparse chunk idx,
+-128B context bytes (repr in log) + printable strings in context. Demanded12 recount asserted
(bdwlctl x2, other 11 x0) over complete logical coverage. Scratch ONLY tmp/phase-wifilane192/.
Fuzz Random(0xC192) fixture mutated <=2s/case; seed expect 11 FAIL rc1 before AP pass.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, struct, sys, tarfile, time, zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane192"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane191 = _load("test_wifilane191", "test-wifilane191.py")
lane10 = lane191.lane10
uruns, mut_region, classifier_sanity, aruns = lane191.uruns, lane191.mut_region, lane191.classifier_sanity, lane191.aruns
DEM189, DEM_OFF = lane191.DEM189, lane191.DEM_OFF
AP_ZIP, AP_ZIP_SIZE, OUTER_EXPECT, INNER_EXPECT = lane191.AP_ZIP, lane191.AP_ZIP_SIZE, lane191.OUTER_EXPECT, lane191.INNER_EXPECT
import lz4.frame
VERDICT = "WIFILANE192-SUPERCTX192-DEM12-FUZZ12-0VIOL"
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xC192, 12, 2.0, 45.0
SUPER_BUDGET_S = 900.0
CHUNK = 8*1024*1024
RAW_T, FILL_T, DC_T, CRC_T = 0xCAC1, 0xCAC2, 0xCAC3, 0xCAC4
CTX_PAT_KEYS = ("bdwlctl.bin", "bdwlan")

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def read_exact(f, n):
    buf = b""
    while len(buf) < n:
        c = f.read(n-len(buf))
        if not c: break
        buf += c
    return buf

def baseline_cheap(expect_count):
    qw = ROOT / lane191.lane190.QW_REL
    assert qw.exists() and qw.stat().st_size == lane191.lane190.QW_SIZE and sha(qw) == lane191.lane190.QW_SHA, "qcwlan sha/size MATCH"
    d = qw.read_bytes(); dem, offs = [], {}
    for s,e,t in aruns(d):
        if ".bin" in t.lower():
            base = t.replace("\\","/").rsplit("/",1)[-1]; dem.append(base)
            if base not in offs: offs[base] = (s, d.lower().find(base.lower().encode()))
    assert dem == DEM189 and len(dem) == expect_count, f"demanded x{expect_count} (seed 12->11)"
    for n in DEM189: assert offs[n] == DEM_OFF[n], f"{n} offsets exact"
    log191 = (ROOT/"logs/phase-wifilane191-normal.log").read_text()
    assert "SUPER-COUNTS demanded_hits={'bdwlctl.bin': 2}" in log191, "lane191 FOUND bdwlctl.bin x2 chained"
    assert "bdwlan=5" in log191, "lane191 bdwlan substrate x5 chained"
    print("BASELINE demanded12 verbatim MATCH; LANE191-CHAIN bdwlctl.bin x2 + bdwlan x5 in super")
    return dem

def super_localize(fobj, pats):
    t0 = time.monotonic(); counts = {k:0 for k,_p in pats}
    keep = max(len(p) for _k,p in pats)-1
    patmap = {k:p for k,p in pats}
    carry = b""; ctx_tail = b""; logical = rawb = fillb = dcb = 0; nchunks = 0
    cur_chunk = -1; chunk_logical_start = 0
    hits = []  # (pattern_key, logical_offset, chunk_idx, context_bytes)
    status = "FULL"
    with lz4.frame.LZ4FrameFile(fobj, "rb") as lf:
        head = read_exact(lf, 28)
        magic, maj, minv, fhs, chs, blk, tb, tc, crc = struct.unpack("<IHHHHIIII", head)
        assert (magic, fhs, chs, blk, tb, tc) == (0xed26ff3a, 28, 12, 4096, 1966080, 130), "sparse header exact (lane191)"
        expanded = tb*blk
        def feed(data, data_logical_start):
            nonlocal carry, ctx_tail
            seg = carry + data
            seg_start = data_logical_start - len(carry)
            low = seg.lower()
            for key, p in pats:
                s = 0
                while True:
                    j = low.find(p, s)
                    if j < 0: break
                    if j + len(p) > len(carry):
                        counts[key] += 1
                        if key in CTX_PAT_KEYS:
                            src = ctx_tail + data
                            src_pos = len(ctx_tail) + (j - len(carry))
                            lo = max(0, src_pos-128); hi = min(len(src), src_pos+len(p)+128)
                            hits.append((key, seg_start + j, cur_chunk, src[lo:hi], lo, src_pos-lo))
                    s = j + 1
            carry = data[-keep:] if keep else b""
            ctx_tail = (ctx_tail + data)[-256:]
        chunk_idx = -1
        for ci in range(tc):
            if time.monotonic()-t0 > SUPER_BUDGET_S:
                status = "TIMEOUT-SKIP"; break
            chunk_idx = ci; cur_chunk = ci
            ch = read_exact(lf, chs); assert len(ch) == chs
            typ, _r, csz, tsz = struct.unpack("<HHII", ch)
            payload = tsz - chs; lb = csz*blk; nchunks += 1
            chunk_logical_start = logical
            if typ == RAW_T:
                assert payload == lb
                rawb += lb; left = payload; data_start = logical; logical += lb
                while left > 0:
                    data = lf.read(min(left, CHUNK)); assert data
                    feed(data, data_start); data_start += len(data); left -= len(data)
            elif typ == DC_T:
                assert payload == 0; dcb += lb; logical += lb; carry = b""; ctx_tail = b""
                # zero region: ctx reset (no pattern byte is zero; contexts do not span zeros into hits)
            elif typ == FILL_T:
                assert payload == 4; val = read_exact(lf, 4); fillb += lb
                if val == b"\x00\x00\x00\x00":
                    logical += lb; carry = b""; ctx_tail = b""
                else:
                    patblock = (val*(CHUNK//4+1))[:CHUNK]; left = lb; data_start = logical; logical += lb
                    while left > 0:
                        data = patblock[:min(left, CHUNK)]; feed(data, data_start); data_start += len(data); left -= len(data)
            elif typ == CRC_T:
                assert payload == 4; _v = read_exact(lf, 4)
            else:
                raise AssertionError(f"chunk{ci} UNKNOWN sparse type {hex(typ)}")
        tail = lf.read(1) if status == "FULL" else b"?"
        print(f"SUPER192 status={status} chunks={nchunks} logical={logical} raw={rawb} fill={fillb} dc={dcb} expanded={expanded} tail={tail!r} elapsed={time.monotonic()-t0:.1f}s")
        print(f"SUPER192-COUNTS demanded={ {k:v for k,v in counts.items() if k not in ('wlan','qcsubsys','bdwlan')} } wlan={counts['wlan']} qcsubsys={counts['qcsubsys']} bdwlan={counts['bdwlan']}")
        return {"status":status, "counts":counts, "logical":logical, "raw":rawb, "fill":fillb, "dc":dcb,
                "expanded":expanded, "tail":tail, "hits":hits, "elapsed":time.monotonic()-t0}

def ap_pass(dem):
    assert AP_ZIP.exists() and AP_ZIP.stat().st_size == AP_ZIP_SIZE, "AP zip size MATCH"
    pats = [(n.lower(), n.lower().encode()) for n in dem] + [("wlan", b"wlan"), ("qcsubsys", b"qcsubsys"), ("bdwlan", b"bdwlan")]
    inner_seen = []; result = None; ts = time.monotonic()
    with zipfile.ZipFile(AP_ZIP) as z:
        assert [(i.filename, i.file_size) for i in z.infolist()] == OUTER_EXPECT, "outer exact"
        with z.open(z.infolist()[0], "r") as fh:
            with tarfile.open(fileobj=fh, mode="r|") as tf:
                for m in tf:
                    inner_seen.append((m.name, m.size))
                    if m.name == "super.img.lz4":
                        result = super_localize(tf.extractfile(m), pats)
    assert inner_seen == INNER_EXPECT, "inner x12 exact"
    assert result is not None and result["status"] == "FULL", "super FULL scan"
    assert result["logical"] == result["expanded"] == 8053063680 and result["tail"] == b"", "logical accounting exact + EOF"
    assert (result["raw"], result["fill"], result["dc"]) == (7701897216, 0, 351166464), "RAW/FILL/DC sums exact (lane191)"
    assert result["counts"]["bdwlctl.bin"] == 2, "bdwlctl.bin x2 recount exact (lane191)"
    assert all(result["counts"][n.lower()] == 0 for n in dem if n.lower() != "bdwlctl.bin"), "other demanded x0 recount in super"
    assert result["counts"]["bdwlan"] == 5, "bdwlan substrate x5 recount exact (lane191)"
    print(f"AP192-PASS elapsed={time.monotonic()-ts:.1f}s")
    bhits = [h for h in result["hits"] if h[0] == "bdwlctl.bin"]
    whits = [h for h in result["hits"] if h[0] == "bdwlan"]
    assert len(bhits) == 2 and len(whits) == 5, f"context hits captured bdwlctl x{len(bhits)} bdwlan x{len(whits)}"
    for key, off, ci, ctx, lo, relpos in bhits + whits:
        strs = [mm.group().decode() for mm in re.finditer(rb"[\x20-\x7e]{4,}", ctx)]
        print(f"HIT {key} logical@{hex(off)}({off}) sparse_chunk={ci} ctx_relpos={relpos} ctx={ctx!r}")
        print(f" HITSTR {key}@{hex(off)} strings={strs}")
    print("PERNAME192: bdwlctl.bin FOUND x2 in super logical (offsets above); other 11 demanded ABSENT in super logical complete")
    return result

def run_fuzz(dem):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; ts = time.monotonic()
    orig0 = ("\n".join(dem)+"\nwlanmdsp.mbn data.msc bdwlan.bin\n").encode()
    assert all(orig0.lower().count(n.lower().encode()) == 1 for n in dem), "fixture baseline each x1"
    for i in range(N_FUZZ):
        kind = i % 7; t0 = time.monotonic()
        try:
            mutated = mut_region(orig0, rng, kind)
            path = TMP / f"fuzz-case-{i:02d}.bin"; path.write_bytes(mutated)
            data = path.read_bytes(); assert data == mutated, "readback == mutated"
            classifier_sanity(data)
            low = data.lower(); cc = {n.lower(): low.count(n.lower().encode()) for n in dem}
            assert set(cc) == {n.lower() for n in dem}
            el = time.monotonic()-t0; maxt = max(maxt, el)
            assert el <= CASE_MAX_S, f"elapsed {el:.3f}s <=2s"
            print(f"FUZZ case={i:02d} kind={lane10.fuzz9.REGION_KINDS[kind]} len={len(data)} elapsed={el:.3f}s OK")
        except AssertionError as ex:
            violations.append(f"case-{i:02d}: {ex}"); print(f"FUZZ case={i:02d} VIOLATION {ex}")
        except Exception as ex:
            violations.append(f"case-{i:02d}: {type(ex).__name__}: {ex}"); print(f"FUZZ case={i:02d} VIOLATION {type(ex).__name__}: {ex}")
    wall = time.monotonic()-ts
    print(f"FUZZ-DONE seed=0xC192 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
    assert wall <= WALL_MAX_S and violations == []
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
        result = ap_pass(dem)
        wall, maxt = run_fuzz(dem)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane192)"
        print(f"live OK: {VERDICT}; bdwlctl.bin x2 localized in super logical + bdwlan x5 contexts in log; other11 ABSENT super complete; "
              f"fuzz12 seed0xC192 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
