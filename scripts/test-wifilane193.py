#!/usr/bin/env python3
"""WIFILANE193 harness: meta-data/fota.zip name census (lane190/191/192 residual gap) streaming.

Basis: scripts/test-wifilane192.py imported (lane192) for AP constants, DEM189/DEM_OFF,
uruns/aruns/mut_region/classifier_sanity. Lane192 chained from log: bdwlctl.bin FOUND x2 in
super logical @0x150b69a4b / @0x150fd8161 (debug strings, not files).
Method (stated): single streaming pass outer zip -> inner tar r| -> discard to meta-data/
fota.zip (785908564B), then sequential ZIP local-header parse (no extraction, data skipped
streaming; flags bit3 must be 0 else abort-stated), then sequential central-directory parse
cross-check (CD names == LFH names in order, EOCD entries == LFH count), byte accounting ==
member size asserted. File CONTENTS not scanned (name census only, plain). Demanded12 =
basename CI match; *wlan*/*qcsubsys*/*bdwlan* path matches listed bounded 40 printed.
Scratch ONLY tmp/phase-wifilane193/. Fuzz Random(0xC193); seed expect 11 FAIL rc1 pre-pass.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, struct, sys, tarfile, time, zipfile
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane193"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane192 = _load("test_wifilane192", "test-wifilane192.py")
lane10 = lane192.lane10
uruns, mut_region, classifier_sanity, aruns = lane192.uruns, lane192.mut_region, lane192.classifier_sanity, lane192.aruns
DEM189, DEM_OFF = lane192.DEM189, lane192.DEM_OFF
AP_ZIP, AP_ZIP_SIZE, OUTER_EXPECT, INNER_EXPECT = lane192.AP_ZIP, lane192.AP_ZIP_SIZE, lane192.OUTER_EXPECT, lane192.INNER_EXPECT
VERDICT = "WIFILANE193-FOTA193-DEM12-FUZZ12-0VIOL"
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xC193, 12, 2.0, 45.0
FOTA_SIZE = 785908564
LFH_SIG, CD_SIG, EOCD_SIG = 0x04034b50, 0x02014b50, 0x06054b50

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def read_exact(f, n):
    buf = b""
    while len(buf) < n:
        c = f.read(n-len(buf))
        if not c: break
        buf += c
    return buf
def skip_exact(f, n):
    left = n
    while left > 0:
        c = f.read(min(left, 8*1024*1024))
        if not c: break
        left -= len(c)
    assert left == 0, f"skip_exact EOF early left={left}"

def baseline_cheap(expect_count):
    qw = ROOT / lane192.lane191.lane190.QW_REL
    assert qw.exists() and qw.stat().st_size == lane192.lane191.lane190.QW_SIZE and sha(qw) == lane192.lane191.lane190.QW_SHA, "qcwlan sha/size MATCH"
    d = qw.read_bytes(); dem, offs = [], {}
    for s,e,t in aruns(d):
        if ".bin" in t.lower():
            base = t.replace("\\","/").rsplit("/",1)[-1]; dem.append(base)
            if base not in offs: offs[base] = (s, d.lower().find(base.lower().encode()))
    assert dem == DEM189 and len(dem) == expect_count, f"demanded x{expect_count} (seed 12->11)"
    for n in DEM189: assert offs[n] == DEM_OFF[n], f"{n} offsets exact"
    log192 = (ROOT/"logs/phase-wifilane192-normal.log").read_text()
    assert "bdwlctl.bin logical@0x150b69a4b" in log192 and "bdwlctl.bin logical@0x150fd8161" in log192, "lane192 bdwlctl x2 offsets chained"
    assert "6973,,bdwlctl.bin is not available" in log192, "lane192 hit1 debug-string context chained"
    print("BASELINE demanded12 verbatim MATCH; LANE192-CHAIN bdwlctl.bin x2 debug strings (not files) in super")
    return dem

def fota_parse(f):
    consumed = 0; lfh_names = []; methods = Counter(); flags_seen = Counter()
    while True:
        peek = read_exact(f, 4); consumed += 4; assert len(peek) == 4
        (sig,) = struct.unpack("<I", peek)
        if sig == CD_SIG:
            rest = read_exact(f, 42); consumed += 42; assert len(rest) == 42
            _vm, _vn, _fl, _me, _t, _d, _crc, _csz, _usz, nlen, elen_cd, clen_cd = struct.unpack("<HHHHHHIIIHHH", rest[:30])
            name = read_exact(f, nlen); consumed += nlen
            _extra = read_exact(f, elen_cd); consumed += elen_cd
            _comment = read_exact(f, clen_cd); consumed += clen_cd
            cd_names = [name]
            break
        assert sig == LFH_SIG, f"LFH sig expected PK\\x03\\x04 or CD start (got {hex(sig)} at consumed={consumed-4})"
        rest26 = read_exact(f, 26); consumed += 26; assert len(rest26) == 26
        _ver, flags, method, _mt, _md, _crc, csz, usz, nlen, elen = struct.unpack("<HHHHHIIIHH", rest26)
        assert not (flags & 0x08), f"data-descriptor flag NOT supported by sequential parser (flags={hex(flags)} name_so_far={lfh_names[-1:]})"
        flags_seen[flags] += 1; methods[method] += 1
        name = read_exact(f, nlen); _extra = read_exact(f, elen)
        consumed += nlen + elen
        lfh_names.append(name)
        skip_exact(f, csz); consumed += csz
    # remaining CD records
    while True:
        peek = read_exact(f, 4); consumed += 4
        assert len(peek) == 4, "CD/EOCD sig 4B"
        (sig,) = struct.unpack("<I", peek)
        if sig == EOCD_SIG:
            rest = read_exact(f, 18); consumed += 18
            _disk, _cd_disk, _ent_disk, ent_total, _cd_size, _cd_off, comlen = struct.unpack("<HHHHIIH", rest)
            comment = read_exact(f, comlen); consumed += comlen
            print(f"FOTA-EOCD entries_total={ent_total} comment_len={comlen} comment={comment[:80]!r}")
            assert ent_total == len(lfh_names) == len(cd_names), f"EOCD entries == LFH == CD counts (got {ent_total}/{len(lfh_names)}/{len(cd_names)})"
            break
        assert sig == CD_SIG, f"CD sig expected (got {hex(sig)})"
        rest = read_exact(f, 42); consumed += 42; assert len(rest) == 42
        # rest covers bytes 4..45 of CD record
        _vm, _vn, _fl, _me, _t, _d, _crc, _csz, _usz, nlen, elen_cd, clen_cd = struct.unpack("<HHHHHHIIIHHH", rest[:30])
        name = read_exact(f, nlen); consumed += nlen
        _e = read_exact(f, elen_cd); consumed += elen_cd
        _c = read_exact(f, clen_cd); consumed += clen_cd
        cd_names.append(name)
    assert cd_names == lfh_names, "CD names == LFH names in order exact"
    assert consumed == FOTA_SIZE, f"fota byte accounting == member size (got {consumed} vs {FOTA_SIZE})"
    print(f"FOTA-PARSE LFH x{len(lfh_names)} CD x{len(cd_names)} methods={dict(methods)} flags={dict(flags_seen)} consumed={consumed} MATCH")
    return lfh_names

def ap_fota_pass(dem):
    assert AP_ZIP.exists() and AP_ZIP.stat().st_size == AP_ZIP_SIZE, "AP zip size MATCH"
    inner_seen = []; names = None; ts = time.monotonic()
    with zipfile.ZipFile(AP_ZIP) as z:
        assert [(i.filename, i.file_size) for i in z.infolist()] == OUTER_EXPECT, "outer exact"
        with z.open(z.infolist()[0], "r") as fh:
            with tarfile.open(fileobj=fh, mode="r|") as tf:
                for m in tf:
                    inner_seen.append((m.name, m.size))
                    if m.name == "meta-data/fota.zip":
                        assert m.size == FOTA_SIZE
                        names = fota_parse(tf.extractfile(m))
    assert inner_seen == INNER_EXPECT, "inner x12 exact"
    assert names is not None
    print(f"FOTA-LIST total entries x{len(names)} elapsed={time.monotonic()-ts:.1f}s (reach+parse streaming, contents NOT scanned)")
    dem_lower = [d.lower() for d in dem]
    found = {d: [] for d in dem}
    wlan_paths = []
    for nb in names:
        s = nb.decode("utf-8", "replace")
        base = s.replace("\\","/").rsplit("/",1)[-1].lower()
        if base in dem_lower: found[dem[dem_lower.index(base)]].append(s)
        if any(k in s.lower() for k in ("wlan","qcsubsys","bdwlan")): wlan_paths.append(s)
    for d in dem:
        print(f"PERNAME-FOTA {d}: {'FOUND '+str(found[d]) if found[d] else 'ABSENT-name-in-fota'}")
    print(f"WLAN-PATHS-FOTA matches x{len(wlan_paths)} (first 40): {wlan_paths[:40]}")
    total_found = sum(len(v) for v in found.values())
    print(f"FOTA-VERDICT demanded-name hits x{total_found} {'FOUND' if total_found else 'NONE-name-level'} (contents unscanned plainly)")
    return names, wlan_paths, total_found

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
            data = path.read_bytes(); assert data == mutated
            classifier_sanity(data)
            low = data.lower(); cc = {n.lower(): low.count(n.lower().encode()) for n in dem}
            assert set(cc) == {n.lower() for n in dem}
            el = time.monotonic()-t0; maxt = max(maxt, el)
            assert el <= CASE_MAX_S
            print(f"FUZZ case={i:02d} kind={lane10.fuzz9.REGION_KINDS[kind]} len={len(data)} elapsed={el:.3f}s OK")
        except AssertionError as ex:
            violations.append(f"case-{i:02d}: {ex}"); print(f"FUZZ case={i:02d} VIOLATION {ex}")
        except Exception as ex:
            violations.append(f"case-{i:02d}: {type(ex).__name__}: {ex}"); print(f"FUZZ case={i:02d} VIOLATION {type(ex).__name__}: {ex}")
    wall = time.monotonic()-ts
    print(f"FUZZ-DONE seed=0xC193 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        names, wlan_paths, total_found = ap_fota_pass(dem)
        wall, maxt = run_fuzz(dem)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane193)"
        print(f"live OK: {VERDICT}; fota LFH==CD==EOCD names x{len(names)} byte-accounted; demanded-name hits x{total_found} in fota listing; "
              f"wlan-path matches x{len(wlan_paths)} (bounded40 in log); contents NOT scanned; fuzz12 seed0xC193 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
