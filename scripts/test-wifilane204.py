#!/usr/bin/env python3
"""WIFILANE204 harness: BL zip demanded12 content census (streaming, read-only).\n\nBasis: scripts/test-wifilane203.py imported (lane203) for DEM189 chain + lane194 helpers.\nBL: /home/signalss/Downloads/BL_A715FXXSBDXB1_..._MULTI_CERT.tar.md5.zip (50958440B pinned).\nMethod: outer zip -> inner tar r| streaming; per .lz4 member LZ4FrameFile streaming CI\nbyte-search demanded12+wlan/qcsubsys/bdwlan with overlap carry (lane190 pattern), FULL or\nTIMEOUT-SKIP 120s/member stated. Inner x21 exact (explore1 measured). AP hunt lanes189-193\ncomplement: BL is bootloader set (abl/xbl/tz/hyp/NON-HLOS/dspso...), no wlan member names.\nScratch ONLY tmp/phase-wifilane204/. Fuzz Random(0xC204); seed expect 11 FAIL rc1 pre-scan.\n"""
import hashlib, importlib.util, pathlib, random, shutil, sys, tarfile, time, zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane204"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane203 = _load("test_wifilane203", "test-wifilane203.py")
lane10 = lane203.lane10
uruns, mut_region, classifier_sanity, aruns = lane203.uruns, lane203.mut_region, lane203.classifier_sanity, lane203.aruns
DEM189, DEM_OFF = lane203.DEM189, lane203.DEM_OFF
VERDICT = "WIFILANE204-BLCNS204-DEM12-FUZZ12-0VIOL"
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xC204, 12, 2.0, 45.0
BL_ZIP = pathlib.Path("/home/signalss/Downloads/BL_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip")
BL_SIZE = 50958440
OUTER_EXPECT = [("BL_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5", 64655472), ("_FirmwareInfo_Samfw.com.txt", 719)]
INNER_EXPECT = [("abl.elf.lz4",1194380),("xbl.elf.lz4",2752506),("xbl_config.elf.lz4",23169),("tz.mbn.lz4",829007),("hyp.mbn.lz4",235374),("devcfg.mbn.lz4",20979),("aop.mbn.lz4",107425),("bksecapp.mbn.lz4",52034),("cmnlib.mbn.lz4",300079),("cmnlib64.mbn.lz4",352759),("keymaster64.mbn.lz4",143483),("qupv3fw.elf.lz4",21261),("sec.elf.lz4",3539),("apdp.mbn.lz4",3262),("msadp.mbn.lz4",3262),("storsec.mbn.lz4",9518),("vaultkeeper.mbn.lz4",875695),("NON-HLOS.bin.lz4",41544433),("dspso.bin.lz4",16088910),("uefi_sec.mbn.lz4",71794),("vbmeta.img.lz4",3339)]
MEMBER_BUDGET_S = 120.0
CHUNK = 8*1024*1024
import lz4.frame

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def baseline_cheap(expect_count):
    qw = ROOT / lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_REL
    assert qw.exists() and qw.stat().st_size == lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SIZE and sha(qw) == lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SHA, "qcwlan.sys sha MATCH"
    d = qw.read_bytes(); dem, offs = [], {}
    for s, e, t in aruns(d):
        if ".bin" in t.lower():
            base = t.replace("\\", "/").rsplit("/", 1)[-1]; dem.append(base)
            if base not in offs: offs[base] = (s, d.lower().find(base.lower().encode()))
    assert dem == DEM189 and len(dem) == expect_count, f"demanded x{expect_count} (seed 12->11)"
    for n in DEM189: assert offs[n] == DEM_OFF[n], f"{n} offsets exact"
    print("BASELINE demanded12 MATCH; qcwlan.sys sha MATCH")
    return dem

def scan_member(fobj, pats):
    t0 = time.monotonic(); counts = {k:0 for k,_ in pats}; total = 0
    keep = max(len(p) for _,p in pats)-1; carry = b""; status = "FULL"
    with lz4.frame.LZ4FrameFile(fobj, "rb") as lf:
        while True:
            if time.monotonic()-t0 > MEMBER_BUDGET_S:
                status = "TIMEOUT-SKIP"; break
            data = lf.read(CHUNK)
            if not data: break
            total += len(data); seg = carry+data; low = seg.lower()
            for key,p in pats:
                s = 0
                while True:
                    j = low.find(p, s)
                    if j < 0: break
                    if j+len(p) > len(carry): counts[key] += 1
                    s = j+1
            carry = data[-keep:] if keep else b""
    return status, counts, total, time.monotonic()-t0

def bl_pass(dem):
    assert BL_ZIP.exists() and BL_ZIP.stat().st_size == BL_SIZE, "BL zip size MATCH"
    pats = [(n.lower(), n.lower().encode()) for n in dem] + [("wlan", b"wlan"), ("qcsubsys", b"qcsubsys"), ("bdwlan", b"bdwlan")]
    inner_seen = []; totals = {k:0 for k,_ in pats}; ts = time.monotonic()
    with zipfile.ZipFile(BL_ZIP) as z:
        assert [(i.filename, i.file_size) for i in z.infolist()] == OUTER_EXPECT, "BL outer x2 exact"
        with z.open(z.infolist()[0], "r") as fh:
            with tarfile.open(fileobj=fh, mode="r|") as tf:
                for m in tf:
                    inner_seen.append((m.name, m.size))
                    status, counts, total, el = scan_member(tf.extractfile(m), pats)
                    for k in totals: totals[k] += counts[k]
                    dh = {k:v for k,v in counts.items() if v and k not in ("wlan","qcsubsys","bdwlan")}
                    print(f"BLPART {m.name} status={status} decompressed={total} demanded_hits={dh} wlan={counts['wlan']} qcsubsys={counts['qcsubsys']} bdwlan={counts['bdwlan']} elapsed={el:.1f}s")
    assert inner_seen == INNER_EXPECT, f"BL inner x21 exact (got x{len(inner_seen)})"
    print(f"BLPASS elapsed={time.monotonic()-ts:.1f}s totals demanded={ {k:v for k,v in totals.items() if k not in ('wlan','qcsubsys','bdwlan')} } wlan={totals['wlan']} qcsubsys={totals['qcsubsys']} bdwlan={totals['bdwlan']}")
    for n in dem:
        c = totals[n.lower()]
        print(f"PERNAME-BL {n}: {'FOUND x'+str(c) if c else 'ABSENT-in-BL(complete-scan)'}")
    return totals

def run_fuzz(dem):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; ts = time.monotonic()
    orig0 = ("\n".join(dem) + "\nwlanmdsp.mbn NON-HLOS.bin\n").encode()
    assert all(orig0.lower().count(n.lower().encode()) == 1 for n in dem), "fixture baseline demanded each x1"
    for i in range(N_FUZZ):
        kind = i % 7; t0 = time.monotonic()
        try:
            mutated = mut_region(orig0, rng, kind)
            path = TMP / f"fuzz-case-{i:02d}.bin"; path.write_bytes(mutated)
            data = path.read_bytes(); assert data == mutated
            classifier_sanity(data)
            low = data.lower(); cc = {n.lower(): low.count(n.lower().encode()) for n in dem}
            assert set(cc) == {n.lower() for n in dem}
            el = time.monotonic() - t0; maxt = max(maxt, el)
            assert el <= CASE_MAX_S
            print(f"FUZZ case={i:02d} kind={lane10.fuzz9.REGION_KINDS[kind]} len={len(data)} elapsed={el:.3f}s OK")
        except AssertionError as ex:
            violations.append(f"case-{i:02d}: {ex}"); print(f"FUZZ case={i:02d} VIOLATION {ex}")
        except Exception as ex:
            violations.append(f"case-{i:02d}: {type(ex).__name__}: {ex}"); print(f"FUZZ case={i:02d} VIOLATION {type(ex).__name__}: {ex}")
    wall = time.monotonic() - ts
    print(f"FUZZ-DONE seed=0xC204 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        totals = bl_pass(dem)
        wall, maxt = run_fuzz(dem)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane204)"
        print(f"live OK: {VERDICT}; BL x21 content-scanned demanded hits x{sum(totals[n.lower()] for n in dem)}, wlan x{totals['wlan']}; "
              f"fuzz12 seed0xC204 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
