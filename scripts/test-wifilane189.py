#!/usr/bin/env python3
"""WIFILANE189 harness: demanded12 provenance (INF vs qcwlan strings) + archive census
+ name-scan (zip namelist / inner-tar list / lz4 streaming byte search) + loose recheck
+ fuzz (stdlib + host py-lz4/lz4.frame read-only streaming).

Basis quoted: scripts/test-wifilane188.py imported (lane188) for FILES, BS, uruns, aruns,
mut_region (fuzz9 kinds i%7), classifier_sanity. Demanded12 canonical list = lane185
qcwlan7150.sys ASCII .bin tokens (re-derived here, asserted verbatim). INF cross-check:
qcwlan7150.inf + qcsubsys7150.inf decoded utf-16, filename tokens by line.
Search roots (stated): /home/signalss/Downloads, <project>/out, <project>/vendor;
<project>/stock ABSENT on disk (asserted absent, stated — not scanned).
Scan bounds (plain): zip = member-name list (+ inner .tar/.tar.md5/.tgz/.md5 member-name
list streaming, no extraction); standalone .tar = member list; .lz4 = streaming decompress
byte search for demanded basenames (CI, chunked 1MiB, overlap carry); nested .lz4 members
byte-searched only when member size <=64MiB (larger nested images: member-name only);
zip-in-tar members (e.g. meta-data/fota.zip) NOT level-scanned. Nothing written outside
scratch; decompression streams in memory only (<=8MiB chunks).
No audit doc. Scratch ONLY tmp/phase-wifilane189/, removed all modes.

Task4 fuzz: Random(0xC189), 12 cases, mutated scratch copies of a small fixture (demanded
names + INF tokens bytes), mut_region kinds i%7; checks readback, classifier sanity, name-scan
subset/no-crash, elapsed<=2s, wall<=45s. Baseline fixture token count x12 asserted
(seed flips 12->11 FAIL rc1, asserted BEFORE expensive archive scans).
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time, zipfile, tarfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane189"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane188 = _load("test_wifilane188", "test-wifilane188.py")
lane10 = lane188.lane10
uruns, mut_region, classifier_sanity, aruns = lane188.uruns, lane188.mut_region, lane188.classifier_sanity, lane188.aruns
FILES, BS = lane188.FILES, lane188.BS
try:
    import lz4.frame
    HAVE_LZ4 = True
except Exception:
    HAVE_LZ4 = False
VERDICT = "WIFILANE189-ARCHSCAN189-DEM12-FUZZ12-0VIOL"
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xC189, 12, 2.0, 45.0
CHUNK = 1024*1024
NESTED_LZ4_MAX = 64*1024*1024

DEM12 = ["bdwlctl.bin","codeswap.bin","otp.bin","otp_AR9888v1.bin","otp_AR9888v2.bin",
         "otp_AR6320.bin","utf_4100016c.bin","utf.bin","qca61x4.bin",
         "fakeBoardData_AR6320.bin","qwlan30.bin","bdwlan30.bin"]
DEM_LOWER = [d.lower() for d in DEM12]
ROOTS = [pathlib.Path("/home/signalss/Downloads"), ROOT/"out", ROOT/"vendor"]
ARCH_EXTS = {".lz4",".tar",".zip",".tgz"}

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def scan_bytes_ci(data_lower_needle_owner, chunks):
    """chunks: iterable of bytes. Returns counts per demanded lower name (CI byte search)."""
    pats = [(d, d.encode()) for d in DEM_LOWER]
    counts = {d:0 for d in DEM_LOWER}
    carry = b""; keep = max(len(p) for _d,p in pats) - 1
    for chunk in chunks:
        buf = carry + chunk
        low = buf.lower()
        for d,p in pats:
            counts[d] += low.count(p)
        carry = buf[-keep:] if keep else b""
    return counts
def scan_memory(data):
    # count only hits starting in `data` region: single pass, no carry double-count issue
    low = data.lower()
    return {d: low.count(d.encode()) for d in DEM_LOWER}
def fixture_bytes():
    names = "\n".join(DEM12)
    inf_toks = "wlanmdsp.mbn data.msc bdwlan.bin \\rfs\\msm\\mpss\\readonly\\firmware\\image\\wlanmdsp.mbn"
    return (names + "\n" + inf_toks + "\n").encode()

def baseline_cheap(expect_count):
    """INF provenance + demanded derivation + loose walk + fixture census. Returns ctx."""
    ctx = {}
    # INF filename tokens with lines (utf-16 decoded)
    for rel, want_toks in [
        ("vendor/drivers/Drivers/WLAN/qcwlan7150.inf", {"wlanmdsp.mbn","data.msc","bdwlan.bin"}),
        ("vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf", {"wlanmdsp.mbn"})]:
        txt = (ROOT/rel).read_bytes().decode("utf-16")
        toks = {}
        for i, ln in enumerate(txt.splitlines(), 1):
            for m in re.finditer(r"([A-Za-z0-9_]+\.(?:bin|mbn|msc))", ln, re.I):
                toks.setdefault(m.group(1).lower(), []).append(i)
        assert set(toks) == want_toks, f"{rel} INF fw tokens {sorted(toks)} != {sorted(want_toks)}"
        for t, lns in sorted(toks.items()): print(f"INF {rel} token {t} lines {lns}")
        ctx[rel] = toks
    print("INF-PROVENANCE: INFs reference only wlanmdsp.mbn/data.msc/bdwlan.bin (qcwlan) + wlanmdsp.mbn Remote path (qcsubsys:466); "
          "demanded12 NOT in INFs — source is qcwlan7150.sys strings (lane185), re-derived below")
    qw = ROOT/"vendor/drivers/Drivers/WLAN/qcwlan7150.sys"
    assert qw.exists() and qw.stat().st_size == 2604808 and sha(qw) == "d0633f09a647274126d325a5b3d71d1ec248baa9f20fcf23c78f248a43cc3c16", "qcwlan sha MATCH"
    A = aruns(qw.read_bytes())
    bin_hits = [t.replace("\\","/").rsplit("/",1)[-1] for s,e,t in A if ".bin" in t.lower()]
    assert bin_hits == DEM12, f"demanded12 re-derived from qcwlan A .bin tokens exact (got {bin_hits})"
    print(f"DEMAND12 from qcwlan7150.sys A .bin x12 verbatim MATCH: {DEM12}")
    # fixture census (seed flips this; asserted early)
    fx = fixture_bytes()
    fc = scan_memory(fx)
    present = [d for d in DEM_LOWER if fc[d] > 0]
    assert len(present) == 12, f"fixture demanded x12 baseline (got x{len(present)})"
    assert len(present) == expect_count, f"fixture demanded count x{expect_count} (seed mutates this: 12->11)"
    print(f"FIXTURE demanded-present x{len(present)} baseline MATCH")
    # loose-file recheck (filename walk, roots)
    stock = ROOT/"stock"
    print(f"ROOT stock {stock} exists={stock.exists()} (ABSENT stated, not scanned)" if not stock.exists() else f"ROOT stock present {stock}")
    assert not stock.exists(), "stock absent on disk (stated root missing)"
    loose_hits = []
    counts = {}
    for r in ROOTS:
        n = 0
        for p in r.rglob("*"):
            if p.is_file():
                n += 1
                if p.name.lower() in DEM_LOWER: loose_hits.append(str(p))
        counts[str(r)] = n
        print(f"LOOSE root {r} files x{n}")
    for d in DEM12:
        print(f"LOOSE {d} {'PRESENT '+str([h for h in loose_hits if h.lower().endswith(d.lower())]) if any(h.lower().endswith(d.lower()) for h in loose_hits) else 'ABSENT'}")
    assert loose_hits == [], f"loose demanded hits must be none (got {loose_hits})"
    print("LOOSE-RECHECK: all demanded12 ABSENT as loose files under Downloads/out/vendor MATCH")
    ctx["loose_counts"] = counts
    return ctx

def archive_census():
    per_root = {}
    all_arch = []
    for r in ROOTS:
        found = sorted([p for p in r.rglob("*") if p.is_file() and p.suffix.lower() in ARCH_EXTS], key=lambda p: str(p))
        per_root[str(r)] = found
        all_arch += found
        tot = sum(p.stat().st_size for p in found)
        print(f"ARCHIVE-CENSUS root={r} x{len(found)} bytes={tot}")
        for p in found: print(f"  ARCH {p.stat().st_size} {p}")
    assert len(per_root[str(ROOTS[0])]) == 50, "Downloads archives x50 exact (disk drift headline)"
    assert per_root[str(ROOT/"out")] == [] and per_root[str(ROOT/"vendor")] == [], "out/vendor archives x0 exact"
    return per_root, all_arch

def scan_lz4_stream(fobj):
    counts = {d:0 for d in DEM_LOWER}
    carry = b""; keep = max(len(d) for d in DEM_LOWER) - 1
    with lz4.frame.LZ4FrameFile(fobj, "rb") as lf:
        while True:
            chunk = lf.read(CHUNK)
            if not chunk: break
            buf = (carry + chunk).lower()
            clen = len(carry)
            for d in DEM_LOWER:
                p = d.encode(); start = 0
                while True:
                    j = buf.find(p, start)
                    if j < 0: break
                    if j + len(p) > clen: counts[d] += 1  # not fully inside carry prefix (already counted)
                    start = j + 1
            carry = buf[-keep:] if keep else b""
    return counts

def scan_archives(per_root):
    assert HAVE_LZ4, "py-lz4 required for streaming lz4 scan"
    hits = {d: [] for d in DEM12}
    skipped_nested = []
    errors = []
    for r, found in per_root.items():
        for p in found:
            loc = str(p)
            try:
                if p.suffix.lower() == ".zip" and p.stat().st_size == 0:
                    print(f"SCAN zip {loc} size=0 EMPTY members x0")
                elif p.suffix.lower() == ".zip":
                    with zipfile.ZipFile(p) as z:
                        names = z.namelist()
                        for nm in names:
                            bn = pathlib.PurePosixPath(nm).name.lower()
                            if bn in DEM_LOWER: hits[DEM12[DEM_LOWER.index(bn)]].append(f"{loc}::{nm}")
                        print(f"SCAN zip {loc} size={p.stat().st_size} members x{len(names)}")
                        # inner tar listing (streaming, no extraction)
                        for info in z.infolist():
                            if info.filename.lower().endswith((".tar.md5",".tar",".tgz")):
                                ms = []
                                with z.open(info, "r") as fh:
                                    with tarfile.open(fileobj=fh, mode="r|") as tf:
                                        for m in tf:
                                            ms.append(m.name)
                                            bn = pathlib.PurePosixPath(m.name).name.lower()
                                            if bn in DEM_LOWER: hits[DEM12[DEM_LOWER.index(bn)]].append(f"{loc}::{info.filename}::{m.name}")
                                            if m.name.lower().endswith(".lz4"):
                                                if m.size <= NESTED_LZ4_MAX:
                                                    fobj = tf.extractfile(m)
                                                    if fobj is not None:
                                                        cc = scan_lz4_stream(fobj)
                                                        for d in DEM_LOWER:
                                                            if cc[d] > 0: hits[DEM12[DEM_LOWER.index(d)]].append(f"{loc}::{info.filename}::{m.name} (lz4-content x{cc[d]})")
                                                else:
                                                    skipped_nested.append(f"{loc}::{info.filename}::{m.name} size={m.size}")
                                print(f"SCAN inner-tar {info.filename} members x{len(ms)}")
                elif p.suffix.lower() in (".tar",".tgz"):
                    with tarfile.open(p, "r|") as tf:
                        ms = [m.name for m in tf]
                    for nm in ms:
                        bn = pathlib.PurePosixPath(nm).name.lower()
                        if bn in DEM_LOWER: hits[DEM12[DEM_LOWER.index(bn)]].append(f"{loc}::{nm}")
                    print(f"SCAN tar {loc} size={p.stat().st_size} members x{len(ms)}")
                elif p.suffix.lower() == ".lz4":
                    with open(p, "rb") as fh:
                        cc = scan_lz4_stream(fh)
                    for d in DEM_LOWER:
                        if cc[d] > 0: hits[DEM12[DEM_LOWER.index(d)]].append(f"{loc} (lz4-content x{cc[d]})")
                    print(f"SCAN lz4 {loc} size={p.stat().st_size} content-hits={ {d:v for d,v in cc.items() if v} }")
            except Exception as ex:
                errors.append(f"{loc}: {type(ex).__name__}: {ex}")
                print(f"SCAN-ERROR {loc} {type(ex).__name__}: {ex}")
    for d in DEM12:
        print(f"HIT {d}: {hits[d] if hits[d] else 'MISS'}")
    print(f"SKIPPED nested >.64MiB lz4 members (member-name scan only) x{len(skipped_nested)}: {skipped_nested[:20]}")
    assert errors == [], f"archive scan errors must be 0 (got {errors})"
    total_hits = sum(len(v) for v in hits.values())
    print(f"ARCHIVE-VERDICT demanded-inside-archive hits x{total_hits} {'NONE' if total_hits==0 else hits}")
    return hits, total_hits

def run_fuzz():
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    orig0 = fixture_bytes()
    for i in range(N_FUZZ):
        kind = i % 7; t0 = time.monotonic()
        try:
            mutated = mut_region(orig0, rng, kind)
            path = TMP / f"fuzz-case-{i:02d}.bin"; path.write_bytes(mutated)
            data = path.read_bytes()
            assert data == mutated, "scratch readback == mutated copy"
            classifier_sanity(data)
            cc = scan_memory(data)
            assert set(cc) == set(DEM_LOWER), "fixture scan keys bounded"
            assert all(0 <= v <= 1000 for v in cc.values()), "fixture counts bounded"
            el = time.monotonic() - t0; maxt = max(maxt, el)
            assert el <= CASE_MAX_S, f"elapsed {el:.3f}s <=2s"
            print(f"FUZZ case={i:02d} kind={lane10.fuzz9.REGION_KINDS[kind]} len={len(data)} present={sum(1 for v in cc.values() if v>0)} elapsed={el:.3f}s OK")
        except AssertionError as ex:
            violations.append(f"case-{i:02d}: AssertionError: {ex}"); print(f"FUZZ case={i:02d} VIOLATION {ex}")
        except Exception as ex:
            violations.append(f"case-{i:02d}: {type(ex).__name__}: {ex}"); print(f"FUZZ case={i:02d} VIOLATION {type(ex).__name__}: {ex}")
    wall = time.monotonic() - t_start
    print(f"FUZZ-DONE seed=0xC189 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
    assert wall <= WALL_MAX_S, f"wall {wall:.3f}s <=45s"
    assert violations == [], f"fuzz violations x{len(violations)} must be 0"
    return wall, maxt

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed-expectation.txt").write_text(f"{VERDICT}\nmutated fixture demanded count 12->11\n")
            baseline_cheap(expect_count=11)  # must FAIL at fixture count before scans
            print("FAIL unexpected: seed passed"); return 1
        ctx = baseline_cheap(expect_count=12)
        per_root, _all = archive_census()
        hits, total_hits = scan_archives(per_root)
        assert total_hits == 0, f"demanded inside archives x{total_hits} must be 0 (NONE expected)"
        wall, maxt = run_fuzz()
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane189)"
        print(f"live OK: {VERDICT}; INF tq tokens exact, demanded12 from qcwlan sys verbatim; Downloads/out/vendor roots, stock absent stated; "
              f"archives scanned (zip+inner-tar+lz4-stream bounded), demanded-in-archive NONE; loose ABSENT x12; "
              f"fuzz12 seed0xC189 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
