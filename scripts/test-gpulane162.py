#!/usr/bin/env python3
"""GPULANE162 harness (permanent GPU lane): AP firmware streaming inventory +
GPU-path hunt (READ-ONLY, extract nothing to disk): outer zip member list;
inner tar inventory (names+sizes per *.lz4) collected in the single
streaming pass; per-partition streaming scan (unzip -p -> tarfile r| ->
member bytes -> 'lz4 -dc' subprocess -> keyword printable-string scan in
memory, equivalent filename listing for raw Android images where tar -t is
inapplicable; 120s/partition deadline -> TIMEOUT-SKIP = unknown, not absent;
matches logged verbatim bounded 60/partition; 7150/a610/a640/adreno6 named
subset tracked over the full scan); DXKM frontier walk from @0x136468;
DXKM fuzz Random(0x6162), baseline sha+census verbatim.
Scan keywords (case-insens): adreno|kgsl|gpu|a6xx|a610|a640|qcvss|
qcdxkmsuc|.mbn|7150. Expanded printable string around each keyword hit is
the logged 'path'. Nothing from the firmware is written anywhere; scratch
only holds DXKM fuzz copies and is self-cleaned in finally.
Stdlib only (+ system unzip/tar/lz4 binaries used as streaming filters).
Seed: --seed flips sha prefix in tmp copy -> FAIL rc1 (expected, no scan).
NO audit doc. No device/flash/network/QEMU/git."""
import hashlib, os, pathlib, random, re, select, shutil, subprocess, sys, tarfile, threading, time, zipfile
ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-gpulane162"
SYS = ROOT / "vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys"
AP = pathlib.Path("/home/signalss/Downloads/AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip")
SYS_SHA = "02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c"
FUZZ_SEED = 0x6162
PER_PARTITION_TIMEOUT = 120.0
KW_RE = re.compile(rb"adreno|kgsl|gpu|a6xx|a610|a640|qcvss|qcdxkmsuc|\.mbn|7150", re.I)
# boundary-aware named tokens: excludes '2097150' (digit before) and hex-hash
# substrings like '...a6400b...' (alnum after); allows 'a610_'/'7150.mbn' paths
NAMED_RE = re.compile(rb"(?<![A-Za-z0-9])(?:7150(?![0-9])|a610(?![0-9A-Za-z])|a640(?![0-9A-Za-z])|adreno6[0-9][0-9])", re.I)
STR_RE = re.compile(rb"[\x20-\x7e]{4,}")
TAR_NAME = "AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5"
EXP_OUTER = [(TAR_NAME, 7367731322, 5853720324),
 ("_FirmwareInfo_Samfw.com.txt", 719, 276)]
EXP_INVENTORY = [("boot.img.lz4",17972985),("recovery.img.lz4",31707720),("dtbo.img.lz4",870998),
 ("userdata.img.lz4",1568179110),("persist.img.lz4",1651),("misc.bin.lz4",2530),
 ("vbmeta.img.lz4",3339),("vbmeta_samsung.img.lz4",2588),("metadata.img.lz4",1287),
 ("super.img.lz4",4963065115),("meta-data",0),("meta-data/fota.zip",785908564)]
EXP_NEXT = [
 (0x1364a0,60,"FATAL:VedSetEncoderInitResources failed in VedHfiSessionInit"),
 (0x1364e0,75,"FATAL:VedSetEncoderInitResources failed in VedHfiSessionInit 0x%.8x 0x%.8x "),
 (0x136530,23,"FATAL:Unexpected domain"),
 (0x136548,38,"FATAL:Unexpected domain 0x%.8x 0x%.8x "),
 (0x136570,49,"FATAL:Invalid pEngine in VedCmdStopSessionPending"),
 (0x1365a8,64,"FATAL:Invalid pEngine in VedCmdStopSessionPending 0x%.8x 0x%.8x ")]
EXP_NEXT_GAPS = [5,4,5,1,2,7]
FUZZ_TOKENS = ["SMMU","smmu","SMMUCount","InitSMMU","SMMUID","SHAREDSMMU","VedInitSMMUInterface",
 "HFI_CMD_SESSIOn_SET_BUFFERS","VertexFetch","GMU","Gmu","GPU","7150","Adreno",".mbn","PIL","SCM"]
EXP_DXKM_CENSUS = {"SMMU":(58,0),"smmu":(0,0),"SMMUCount":(1,0),"InitSMMU":(35,0),
 "SMMUID":(1,0),"SHAREDSMMU":(1,0),"VedInitSMMUInterface":(28,0),
 "HFI_CMD_SESSIOn_SET_BUFFERS":(2,0),"VertexFetch":(1,0),
 "GMU":(0,0),"Gmu":(20,0),"GPU":(11,2),"7150":(0,0),"Adreno":(1,1),".mbn":(1,18),
 "PIL":(9,0),"SCM":(52,0)}
FAILURES = []
def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond: FAILURES.append(label)
    return cond
def scan_a(data, minlen=8):
    return [(m.start(), m.end()-m.start(), m.group().decode("latin1"))
            for m in re.finditer(rb"[\x20-\x7e]{%d,}" % minlen, data)]
def dxkm_census(data):
    return {t: (data.count(t.encode()), data.count(t.encode("utf-16le"))) for t in FUZZ_TOKENS}
def scan_member(src, deadline_s=PER_PARTITION_TIMEOUT):
    """Stream one lz4 member (src=fileobj) through 'lz4 -dc', keyword-scan
    decompressed bytes. Returns dict; status SCAN-COMPLETE | TIMEOUT-SKIP |
    ERROR-SKIP (latter two = unknown, not absent)."""
    t0 = time.monotonic(); deadline = t0 + deadline_s
    proc = subprocess.Popen(["lz4", "-dc"], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                            stderr=subprocess.DEVNULL, bufsize=0)
    def feed():
        try:
            while True:
                chunk = src.read(1 << 20)
                if not chunk: break
                proc.stdin.write(chunk)
        except (BrokenPipeError, ValueError, OSError):
            pass
        try: proc.stdin.close()
        except Exception: pass
    th = threading.Thread(target=feed, daemon=True); th.start()
    fd = proc.stdout.fileno()
    pending = bytearray(); pending_abs = 0; decomp = 0
    emitted = set(); matches = []; total_matches = 0; named_total = 0; named_first = None
    named_paths = []; named_path_total = 0
    status = "SCAN-COMPLETE"
    def process(final):
        nonlocal total_matches, named_total, named_first, named_path_total
        for m in STR_RE.finditer(bytes(pending)):
            if not final and m.end() == len(pending): continue
            abs_start = pending_abs + m.start()
            if abs_start in emitted: continue
            emitted.add(abs_start)
            raw = m.group()
            if not KW_RE.search(raw): continue
            text = raw.decode("latin1")
            total_matches += 1
            if NAMED_RE.search(raw):
                named_total += 1
                if named_first is None: named_first = text[:300]
                low = text.lower()
                if "/" in text or "\\" in text or ".mbn" in low or "firmware" in low:
                    named_path_total += 1
                    if len(named_paths) < 10: named_paths.append(text[:300])
            if len(matches) < 60: matches.append(text[:300])
    eof = False
    while not eof:
        now = time.monotonic()
        if now >= deadline:
            status = "TIMEOUT-SKIP"; proc.kill(); break
        r, _, _ = select.select([fd], [], [], min(2.0, deadline - now))
        if not r: continue
        try: chunk = os.read(fd, 1 << 20)
        except OSError: chunk = b""
        if not chunk:
            eof = True; break
        decomp += len(chunk); pending += chunk
        process(False)
        if len(pending) > 65536:
            del pending[:-65536]; pending_abs = decomp - len(pending)
    if status == "SCAN-COMPLETE":
        process(True)
    th.join(timeout=15)
    try: rc = proc.wait(timeout=30)
    except subprocess.TimeoutExpired:
        proc.kill(); rc = proc.wait(timeout=30)
    elapsed = time.monotonic() - t0
    if status == "SCAN-COMPLETE" and rc != 0:
        status = "ERROR-SKIP"; matches = []; named_total = 0; named_first = None; total_matches = 0
        named_paths = []; named_path_total = 0
    return {"status": status, "decomp": decomp, "matches": matches, "total_matches": total_matches,
            "named_total": named_total, "named_first": named_first, "named_paths": named_paths,
            "named_path_total": named_path_total, "rc": rc, "elapsed": elapsed}
def run_case(idx, kind, detail, buf):
    t0 = time.monotonic(); viol = []
    try:
        runs = scan_a(buf); cen = dxkm_census(buf)
    except Exception as e:
        dt = time.monotonic() - t0
        print(f"FUZZCASE {idx:02d} {kind} {detail} EXCEPTION {type(e).__name__}: {e} dt={dt:.3f}s VIOLATION")
        return {"kind": kind, "viol": 1, "exc": 1, "dt": dt, "runs": -1}
    dt = time.monotonic() - t0
    if dt > 2.0: viol.append(f"dt{dt:.3f}>2s")
    if not all(runs[i][0] < runs[i+1][0] for i in range(len(runs)-1)): viol.append("run-starts-not-strictly-monotonic")
    if len(buf) != 2875504: viol.append(f"len{len(buf)}!=2875504")
    print(f"FUZZCASE {idx:02d} {kind} {detail} runs={len(runs)} SMMUBytes={cen['SMMU'][0]} dt={dt:.3f}s {'OK' if not viol else 'VIOLATION '+';'.join(viol)}")
    return {"kind": kind, "viol": 1 if viol else 0, "exc": 0, "dt": dt, "runs": len(runs)}
def main():
    seed = "--seed" in sys.argv
    SCRATCH.mkdir(parents=True, exist_ok=True)
    try:
        if seed:
            flipped = SCRATCH / "test-gpulane162-seedbad.py"
            flipped.write_text(pathlib.Path(__file__).read_text(errors="ignore").replace(SYS_SHA[:8], "00000000"))
            miss = [t for t in (SYS_SHA, "EXP_INVENTORY", "EXP_NEXT") if t not in flipped.read_text(errors="ignore")]
            print(f"SEED FLIP {SYS_SHA[:8]}->00000000 in tmp copy of harness: missing={miss}")
            print("SEED-ONLY RESULT: " + ("FAIL (expected, flip detected)" if SYS_SHA in miss else "PASS (UNEXPECTED, flip missed)"))
            return 1 if SYS_SHA in miss else 0
        data = SYS.read_bytes() if SYS.is_file() else b""
        sha = hashlib.sha256(data).hexdigest() if data else ""
        check(len(data) == 2875504 and sha == SYS_SHA, f"DXKM 2875504 sha={sha} MATCH {'YES' if sha==SYS_SHA else 'NO'}")
        # Task1a: AP outer zip inventory (central directory, no extraction)
        ap_size = AP.stat().st_size if AP.is_file() else -1
        zf = zipfile.ZipFile(AP) if AP.is_file() else None
        outer = [(i.filename, i.file_size, i.compress_size) for i in zf.infolist()] if zf else []
        print(f"AP size={ap_size} outer={outer}")
        check(ap_size == 5853721210 and outer == EXP_OUTER, "AP outer zip exact (tar.md5 member + FirmwareInfo txt)")
        # Task1b: inner tar inventory collected in the same single streaming
        # pass as the scan (unzip -p -> tarfile r| member names+sizes, no
        # second 7.4GB deflate pass). tarfile strips trailing '/' on dirs.
        # Task2/3: single-pass streaming scan per *.lz4 partition
        results = {}
        if zf:
            wall0 = time.monotonic()
            up = subprocess.Popen(["unzip", "-p", str(AP), TAR_NAME], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
            tf = tarfile.open(fileobj=up.stdout, mode="r|", bufsize=1 << 20)
            seen = []
            for m in tf:
                seen.append((m.name, m.size))
                if not m.name.endswith(".lz4"):
                    print(f"SKIP-NONLZ4 {m.name} size={m.size} (unknown, not scanned)")
                    continue
                src = tf.extractfile(m)
                res = scan_member(src) if src is not None else {"status":"ERROR-SKIP","decomp":0,"matches":[],"total_matches":0,"named_total":0,"named_first":None,"named_paths":[],"named_path_total":0,"rc":-1,"elapsed":0.0}
                results[m.name] = res
                print(f"PARTITION {m.name} size={m.size} status={res['status']} decomp={res['decomp']} elapsed={res['elapsed']:.1f}s rc={res['rc']} totalMatches={res['total_matches']} shown={len(res['matches'])} named7150Total={res['named_total'] if res['status']=='SCAN-COMPLETE' else 'UNKNOWN'}")
                for i, t in enumerate(res["matches"]):
                    print(f"  PATH[{i}] {m.name} named={bool(NAMED_RE.search(t.encode('latin1')))} {t!r}")
                if res["status"] == "TIMEOUT-SKIP":
                    print(f"  TIMEOUT-SKIP {m.name}: 120s/partition deadline hit — coverage UNKNOWN for this partition (not absent)")
                if res["status"] == "ERROR-SKIP":
                    print(f"  ERROR-SKIP {m.name}: lz4 rc={res['rc']} — coverage UNKNOWN for this partition (not absent)")
                if res["status"] == "SCAN-COMPLETE" and res.get("named_path_total", 0) == 0:
                    print(f"  NAMEDPATH NONE {m.name} (full scan complete, no 7150/a610/a640/adreno6xx path-like strings; named-token total={res['named_total']})")
                if res["status"] == "SCAN-COMPLETE" and res.get("named_path_total", 0) > 0:
                    print(f"  NAMEDPATH {m.name} total={res['named_path_total']} first={res.get('named_paths', [])!r}")
                if res["status"] != "SCAN-COMPLETE":
                    print(f"  NAMEDPATH UNKNOWN {m.name} (scan incomplete; named tokens seen so far={res['named_total']}, named-paths seen={res.get('named_paths', [])!r})")
            try: tf.close()
            except Exception: pass
            try: up.wait(timeout=60)
            except subprocess.TimeoutExpired: up.kill()
            print(f"SCANPASS seen={seen} wall={time.monotonic()-wall0:.1f}s")
            print(f"INVENTORY total={len(seen)} lz4={sum(1 for n, _ in seen if n.endswith('.lz4'))} members={seen}")
            check(seen == EXP_INVENTORY, "Inner tar inventory exact (10 *.lz4 + meta-data + fota.zip, single streaming pass)")
        exp_lz4 = [n for (n, _) in EXP_INVENTORY if n.endswith(".lz4")]
        complete = [n for n in exp_lz4 if results.get(n, {}).get("status") == "SCAN-COMPLETE"]
        skipped = [(n, results[n]["status"]) for n in exp_lz4 if results.get(n, {}).get("status") != "SCAN-COMPLETE"]
        print(f"COVERAGE complete={len(complete)}/{len(exp_lz4)} {complete} skipped={skipped}")
        print("COVERAGE VERDICT plainly: skipped partitions are UNKNOWN (timeout/error/not scanned), never counted as absent. "
              "NAMED7150 NONE is claimed only for SCAN-COMPLETE partitions.")
        check(len(results) == len(exp_lz4) and all(len(r["matches"]) <= 60 for r in results.values())
              and all(r["decomp"] > 0 for r in results.values() if r["status"] == "SCAN-COMPLETE")
              and results.get("dtbo.img.lz4", {}).get("status") == "SCAN-COMPLETE",
              "SCAN structural: all 10 lz4 visited, matches<=60 logged, complete partitions decompressed>0, dtbo complete")
        check(all(r["status"] in ("SCAN-COMPLETE", "TIMEOUT-SKIP", "ERROR-SKIP") for r in results.values()),
              "SCAN statuses explicit per partition")
        # Task4: frontier from @0x136468
        aruns = scan_a(data)
        idx = [i for i, (o, _, _) in enumerate(aruns) if o == 0x136468]
        anchor = aruns[idx[0]] if idx else None
        nxt = aruns[idx[0]+1:idx[0]+7] if idx else []
        gaps = []; prev_end = anchor[0]+anchor[1] if anchor else 0
        for (o, L, s) in nxt:
            gaps.append(o-prev_end); prev_end = o+L
            print(f"WALK @{o:#x} len={L} gapPrev={gaps[-1]} text={s!r}")
        print(f"WALK anchor @0x136468 len={anchor[1] if anchor else -1} next-gaps={gaps} (VedSetEncoderInitResources bare/pct, Unexpected domain bare/pct, Invalid pEngine bare/pct)")
        check(anchor is not None and anchor[1] == 51 and nxt == EXP_NEXT and gaps == EXP_NEXT_GAPS,
              "WALK from @136468 next6 exact gaps 5,4,5,1,2,7")
        # Task5: fuzz Random(0x6162)
        src_cen = dxkm_census(data)
        check(src_cen == EXP_DXKM_CENSUS, "BASELINE source census exact pre-fuzz")
        fwall0 = time.monotonic()
        base_path = SCRATCH / "fz-baseline.bin"; base_path.write_bytes(data)
        bdata = base_path.read_bytes()
        bsha = hashlib.sha256(bdata).hexdigest(); bcen = dxkm_census(bdata)
        print(f"FUZZ-BASELINE sha={bsha} census-verbatim={bcen == src_cen}")
        check(bsha == SYS_SHA and bcen == src_cen == EXP_DXKM_CENSUS, "FUZZ-BASELINE sha+counts verbatim")
        bres = run_case(0, "baseline", "unmutated-wholefile", bdata)
        check(bres["viol"] == 0 and bres["dt"] <= 2.0, f"FUZZ-BASELINE viol0 <=2s (got {bres})")
        rng = random.Random(FUZZ_SEED); results_f = [bres]
        for i in range(1, 13):
            buf = bytearray(data); pos = rng.randrange(len(data)); old = buf[pos]; new = rng.randrange(256)
            while new == old: new = rng.randrange(256)
            buf[pos] = new
            p = SCRATCH / f"fz{i:02d}-flip.bin"; p.write_bytes(bytes(buf))
            results_f.append(run_case(i, "flip", f"@{pos:#x} {old:#04x}->{new:#04x}", p.read_bytes()))
        mut = results_f[1:]; tot_viol = sum(r["viol"] for r in results_f); tot_exc = sum(r["exc"] for r in results_f)
        maxdt = max(r["dt"] for r in results_f); fwall = time.monotonic() - fwall0
        print(f"FUZZ-BREAKDOWN seed=0x6162({FUZZ_SEED}) mutated={len(mut)} total={len(results_f)} violations={tot_viol} exceptions={tot_exc} hangs=0 max-case-dt={maxdt:.3f}s fuzz-wall={fwall:.3f}s")
        check(len(mut) == 12 and tot_viol == 0 and tot_exc == 0, "FUZZ mutated12 violations0 exceptions0")
        check(maxdt <= 2.0 and fwall <= 45.0, f"FUZZ per-case<=2s wall<=45s (got maxdt={maxdt:.3f} wall={fwall:.3f})")
        if FAILURES:
            print(f"HARNESS_FAIL ({len(FAILURES)} failures)"); return 1
        print("HARNESS_PASS"); return 0
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
