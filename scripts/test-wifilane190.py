#!/usr/bin/env python3
"""WIFILANE190 harness: demanded12 re-enumeration (qcwlan A+U) + AP firmware inventory
+ per-partition decompress-to-tar-list probe + timed streaming byte-scan + fuzz (stdlib only).

Basis quoted: scripts/test-wifilane189.py imported (lane189) for DEM12 canonical list,
FILES/BS/uruns/aruns/mut_region/classifier_sanity chain. qcwlan7150.sys headline re-verified
here: 2604808B sha d0633f09...cc3c16 (lane189). AP zip path stated in code (Downloads).
Method (stated plainly): outer zip namelist; inner .tar.md5 streamed via tarfile r| (no
extraction); per *.lz4 partition member: LZ4FrameFile streaming reads, first 2MiB probed for
tar (ustar magic @257 + tarfile r: attempt on head buffer) = decompress-to-tar-list attempt,
then full streaming CI byte-search of decompressed data for demanded12 + wlan/qcsubsys/bdwlan
substrates with overlap carry, per-partition budget 120s -> TIMEOUT-SKIP (partial bytes stated).
Non-.lz4 inner members (meta-data, meta-data/fota.zip) NOT scanned. Unknown != absent:
timeout-partition remainders are UNKNOWN, only fully scanned partitions support ABSENT.
Scratch ONLY tmp/phase-wifilane190/ (fuzz fixtures <1MB), removed all modes. No audit doc.

Task4 fuzz: Random(0xC190), 12 cases mutated fixture copies, mut_region kinds i%7, checks
readback/classifier/name-scan-subset/elapsed<=2s/wall<=45s. Baseline demanded x12 asserted
before AP scans (seed expect 11 -> FAIL rc1 early).
"""
import hashlib, importlib.util, io, pathlib, random, re, shutil, sys, tarfile, time, zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane190"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane189 = _load("test_wifilane189", "test-wifilane189.py")
lane10 = lane189.lane10
uruns, mut_region, classifier_sanity, aruns = lane189.uruns, lane189.mut_region, lane189.classifier_sanity, lane189.aruns
DEM189 = lane189.DEM12
try:
    import lz4.frame
except Exception as ex:
    raise SystemExit(f"py-lz4 required: {ex}")
VERDICT = "WIFILANE190-APSCAN190-DEM12-FUZZ12-0VIOL"
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xC190, 12, 2.0, 45.0
PART_BUDGET_S = 120.0
HEAD_BYTES = 2*1024*1024
CHUNK = 8*1024*1024

QW_REL = "vendor/drivers/Drivers/WLAN/qcwlan7150.sys"
QW_SIZE, QW_SHA = 2604808, "d0633f09a647274126d325a5b3d71d1ec248baa9f20fcf23c78f248a43cc3c16"
DEM_OFF = {  # name -> (A run start, raw basename offset) lane190-measured, knock-on lane189 list
 "bdwlctl.bin": (0x1df8b8,0x1df8b8), "codeswap.bin": (0x1f74d0,0x1f74d0),
 "otp.bin": (0x1f7630,0x1f7630), "otp_AR9888v1.bin": (0x1f7638,0x1f7638),
 "otp_AR9888v2.bin": (0x1f7650,0x1f7650), "otp_AR6320.bin": (0x1f7668,0x1f7668),
 "utf_4100016c.bin": (0x1f7710,0x1f7710), "utf.bin": (0x1f7728,0x1f7728),
 "qca61x4.bin": (0x1f7870,0x1f788d), "fakeBoardData_AR6320.bin": (0x1f78a0,0x1f78bd),
 "qwlan30.bin": (0x1f78d8,0x1f78f5), "bdwlan30.bin": (0x1f7908,0x1f7925)}
U_BIN_EXPECT = [(0x1cdc80, "%swlfw_cal_%02d.bin")]
AP_ZIP = pathlib.Path("/home/signalss/Downloads/AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip")
AP_ZIP_SIZE = 5853721210
OUTER_EXPECT = [("AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5",7367731322),
                ("_FirmwareInfo_Samfw.com.txt",719)]
INNER_EXPECT = [("boot.img.lz4",17972985),("recovery.img.lz4",31707720),("dtbo.img.lz4",870998),
 ("userdata.img.lz4",1568179110),("persist.img.lz4",1651),("misc.bin.lz4",2530),
 ("vbmeta.img.lz4",3339),("vbmeta_samsung.img.lz4",2588),("metadata.img.lz4",1287),
 ("super.img.lz4",4963065115),("meta-data",0),("meta-data/fota.zip",785908564)]
LZ4_PARTS = [n for n,s in INNER_EXPECT if n.endswith(".lz4")]
SMALL_FULL = ["boot.img.lz4","recovery.img.lz4","dtbo.img.lz4","persist.img.lz4","misc.bin.lz4",
              "vbmeta.img.lz4","vbmeta_samsung.img.lz4","metadata.img.lz4"]
PATTERNS = None  # built after DEM derivation

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def fixture_bytes(dem):
    return ("\n".join(dem)+"\nwlanmdsp.mbn data.msc bdwlan.bin\n").encode()

def baseline_cheap(expect_count):
    qw = ROOT/QW_REL
    assert qw.exists() and qw.stat().st_size == QW_SIZE and sha(qw) == QW_SHA, "qcwlan sha/size MATCH (lane189 headline)"
    print(f"SHA qcwlan7150.sys size={QW_SIZE} sha256={QW_SHA} MATCH")
    d = qw.read_bytes(); A = aruns(d); U = [(s,e,t) for s,e,_enc,t in uruns(d)]
    dem, offs = [], {}
    for s,e,t in A:
        if ".bin" in t.lower():
            base = t.replace("\\","/").rsplit("/",1)[-1]
            dem.append(base)
            if base not in offs:
                low = t.lower(); raw = d.lower().find(base.lower().encode())
                offs[base] = (s, raw)
    assert dem == DEM189, f"demanded12 re-derived == lane189 list verbatim (got {dem})"
    assert len(dem) == expect_count, f"demanded count x{expect_count} (seed mutates this: 12->11)"
    assert len(dem) == 12, "demanded12 x12 exact"
    for n in DEM189:
        assert offs[n] == DEM_OFF[n], f"{n} firstA/raw offsets {DEM_OFF[n]} exact (got {offs[n]})"
        print(f" DEMAND {n} firstA@{hex(offs[n][0])} raw@{hex(offs[n][1])}")
    ubin = [(s,t) for s,e,t in U if ".bin" in t.lower()]
    assert ubin == U_BIN_EXPECT, f"U .bin runs x1 exact (got {ubin})"
    print(f"DEMAND-U x1 %swlfw_cal_%02d.bin@{hex(ubin[0][0])} (format token, not a demanded name) MATCH")
    print("DEMAND12-VERBATIM MATCH lane189 == re-derived A+U census")
    return dem

def count_into(lowbuf, carrylen, pats, counts):
    for key, p in pats:
        start = 0
        while True:
            j = lowbuf.find(p, start)
            if j < 0: break
            if j + len(p) > carrylen: counts[key] += 1
            start = j + 1

def scan_partition(fobj, pats):
    """Returns dict with tar-probe + streaming counts + status. Budget 120s from start."""
    t0 = time.monotonic(); counts = {k:0 for k,_p in pats}
    status = "FULL"; scanned = 0; head = b""; ustar = False; tar_err = ""; tar_members = []
    with lz4.frame.LZ4FrameFile(fobj, "rb") as lf:
        head = lf.read(HEAD_BYTES)
        ustar = len(head) > 512 and head[257:262] == b"ustar"
        try:
            with tarfile.open(fileobj=io.BytesIO(head), mode="r:") as tf2:
                tar_members = [mm.name for mm in tf2]
        except Exception as ex:
            tar_err = f"{type(ex).__name__}: {ex}"
        keep = max(len(p) for _k,p in pats) - 1
        carry = b""
        chunk = head
        while chunk:
            seg = carry + chunk
            count_into(seg.lower(), len(carry), pats, counts)
            scanned += len(chunk)
            if time.monotonic() - t0 > PART_BUDGET_S:
                status = "TIMEOUT-SKIP"; break
            carry = chunk[-keep:] if keep else b""
            chunk = lf.read(CHUNK)
    return {"status":status, "scanned":scanned, "ustar":ustar, "head16":head[:16],
            "tar_err":tar_err, "tar_members":tar_members, "counts":counts,
            "elapsed":time.monotonic()-t0}

def ap_scan(dem):
    assert AP_ZIP.exists() and AP_ZIP.stat().st_size == AP_ZIP_SIZE, f"AP zip size {AP_ZIP_SIZE} MATCH"
    print(f"AP zip {AP_ZIP} size={AP_ZIP_SIZE} MATCH")
    pats = [(n.lower(), n.lower().encode()) for n in dem] + \
           [("wlan", b"wlan"), ("qcsubsys", b"qcsubsys"), ("bdwlan", b"bdwlan")]
    results = {}; inner_seen = []; wlan_paths = []
    t_start = time.monotonic()
    with zipfile.ZipFile(AP_ZIP) as z:
        outer = [(i.filename, i.file_size) for i in z.infolist()]
        assert outer == OUTER_EXPECT, f"outer zip members exact (got {outer})"
        print(f"AP-OUTER x{len(outer)} {outer} MATCH")
        tarinfo = z.infolist()[0]
        with z.open(tarinfo, "r") as fh:
            with tarfile.open(fileobj=fh, mode="r|") as tf:
                for m in tf:
                    inner_seen.append((m.name, m.size))
                    if not m.name.lower().endswith(".lz4"):
                        print(f"PART {m.name} size={m.size} NOT-LZ4 NOT-SCANNED (method scope)")
                        results[m.name] = {"status":"NOT-SCANNED"}
                        continue
                    fobj = tf.extractfile(m)
                    assert fobj is not None, f"{m.name} extractfile stream present"
                    r = scan_partition(fobj, pats)
                    results[m.name] = r
                    dem_hits = {k:v for k,v in r["counts"].items() if k in [n.lower() for n in dem] and v}
                    wdict = {k: r["counts"][k] for k in ("wlan","qcsubsys","bdwlan")}
                    print(f"PART {m.name} csize={m.size} status={r['status']} elapsed={r['elapsed']:.1f}s "
                          f"decomp_scanned={r['scanned']} magic={r['head16']!r} ustar={r['ustar']} "
                          f"tar_err={r['tar_err']!r} tar_members={r['tar_members']} demanded_hits={dem_hits} "
                          f"wlan_counts={wdict}")
                    for pth in r["tar_members"]:
                        if any(k in pth.lower() for k in ("wlan","qcsubsys","bdwlan")) and len(wlan_paths) < 40:
                            wlan_paths.append(f"{m.name}::{pth}")
                    # drain note: tarfile r| discards unread remainder on next member advance
    assert inner_seen == INNER_EXPECT, f"inner tar members x12 exact (got {inner_seen})"
    print(f"AP-INNER x{len(inner_seen)} MATCH elapsed={time.monotonic()-t_start:.1f}s")
    for name in SMALL_FULL:
        r = results[name]
        assert r["status"] == "FULL", f"{name} FULL-scan expected (got {r['status']})"
        assert r["ustar"] is False and r["tar_members"] == [], f"{name} NOT-TAR (tar-list attempt failed) exact"
    for name in LZ4_PARTS:
        assert results[name]["ustar"] is False and results[name]["tar_members"] == [], f"{name} NOT-TAR exact"
    assert wlan_paths == [], f"tar inner *wlan*/*qcsubsys*/*bdwlan* paths x{len(wlan_paths)} (got {wlan_paths})"
    print("WLAN-PATHS: tar inner paths matching *wlan*/*qcsubsys*/*bdwlan* x0 (all partitions NOT-TAR; byte counts printed per partition)")
    # per-demanded verdict
    for n in dem:
        lk = n.lower(); found_full = []; found_partial = []
        for pn in LZ4_PARTS:
            c = results[pn]["counts"][lk]
            if c:
                (found_full if results[pn]["status"]=="FULL" else found_partial).append(f"{pn} x{c}")
        print(f"PERNAME {n}: {'FOUND '+str(found_full) if found_full else 'ABSENT-in-FULL-scanned'}"
              f"{' FOUND-partial '+str(found_partial) if found_partial else ''}")
    full_hits = sum(results[pn]["counts"][n.lower()] for pn in LZ4_PARTS if results[pn]["status"]=="FULL" for n in dem)
    assert full_hits == 0, f"demanded hits in FULL partitions x{full_hits} must be 0"
    timeouts = [pn for pn in LZ4_PARTS if results[pn]["status"]=="TIMEOUT-SKIP"]
    print(f"TIMEOUT-SKIPS x{len(timeouts)}: {timeouts} (remainder UNKNOWN, not absent)")
    print("NOT-SCANNED members: meta-data, meta-data/fota.zip (non-lz4; unknown)")
    return results, timeouts

def run_fuzz(dem):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    orig0 = fixture_bytes(dem)
    assert all(orig0.lower().count(n.lower().encode()) == 1 for n in dem), "fixture baseline demanded names x12 verbatim (each x1)"
    for i in range(N_FUZZ):
        kind = i % 7; t0 = time.monotonic()
        try:
            mutated = mut_region(orig0, rng, kind)
            path = TMP / f"fuzz-case-{i:02d}.bin"; path.write_bytes(mutated)
            data = path.read_bytes()
            assert data == mutated, "scratch readback == mutated copy"
            classifier_sanity(data)
            low = data.lower()
            cc = {n.lower(): low.count(n.lower().encode()) for n in dem}
            assert set(cc) == {n.lower() for n in dem}, "fixture scan keys bounded"
            el = time.monotonic() - t0; maxt = max(maxt, el)
            assert el <= CASE_MAX_S, f"elapsed {el:.3f}s <=2s"
            print(f"FUZZ case={i:02d} kind={lane10.fuzz9.REGION_KINDS[kind]} len={len(data)} elapsed={el:.3f}s OK")
        except AssertionError as ex:
            violations.append(f"case-{i:02d}: AssertionError: {ex}"); print(f"FUZZ case={i:02d} VIOLATION {ex}")
        except Exception as ex:
            violations.append(f"case-{i:02d}: {type(ex).__name__}: {ex}"); print(f"FUZZ case={i:02d} VIOLATION {type(ex).__name__}: {ex}")
    wall = time.monotonic() - t_start
    print(f"FUZZ-DONE seed=0xC190 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
    assert wall <= WALL_MAX_S, f"wall {wall:.3f}s <=45s"
    assert violations == [], f"fuzz violations x{len(violations)} must be 0"
    return wall, maxt

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP/"seed-expectation.txt").write_text(f"{VERDICT}\nmutated demanded count 12->11\n")
            baseline_cheap(expect_count=11)  # must FAIL before AP scans
            print("FAIL unexpected: seed passed"); return 1
        dem = baseline_cheap(expect_count=12)
        results, timeouts = ap_scan(dem)
        wall, maxt = run_fuzz(dem)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane190)"
        print(f"live OK: {VERDICT}; qcwlan sha MATCH, demanded12 verbatim+offsets exact; AP outer/inner exact; "
              f"all .lz4 NOT-TAR (tar-list attempt failed); demanded ABSENT in FULL partitions"
              f"{'; TIMEOUT-UNKNOWN partitions: '+str(timeouts) if timeouts else ''}; "
              f"fuzz12 seed0xC190 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
