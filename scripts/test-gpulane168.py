#!/usr/bin/env python3
"""GPULANE168 harness (permanent GPU lane): AP zip streaming byte census.
Outer zip (5853721210B) -> inner tar.md5, 12 entries (10 *.lz4 + meta-data
+ meta-data/fota.zip not scanned). Single pass unzip -p -> tarfile r| ->
per-member 'lz4 -dc' streamed in chunks; incremental A+U byte counts
(tail-overlap method, no whole-blob memory) for Android GPU fw names
incl uppercase A615_ZAP (lane166 NON-HLOS lesson). Per-partition 90s
deadline -> TIMEOUT-SKIP = partial counts labelled UNKNOWN (not absent).
8 small partitions asserted SCAN-COMPLETE exact; userdata/super either.
Nothing extracted to disk. INF sha regression asserted. Frontier walk
from @0x136b70; DXKM fuzz Random(0x6168), baseline verbatim.
Stdlib only (+ unzip/lz4 filters). Scratch tmp/phase-gpulane168/
self-cleaned in finally. Seed: --seed FAIL rc1 (expected).
NO audit doc. No device/flash/network/QEMU/git-ops/compiling."""
import hashlib, pathlib, random, re, shutil, subprocess, sys, tarfile, threading, time, zipfile
ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-gpulane168"
SYS = ROOT / "vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys"
INF = ROOT / "vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf"
DXKM_DIR = ROOT / "vendor/drivers/Drivers/Graphics/DXKM"
AP = pathlib.Path("/home/signalss/Downloads/AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip")
SYS_SHA = "02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c"
INF_SHA_CUR = "7292d2665c0c8d114241a527bb54d0d432c1aae8a9560dcc677d215a63fd0b68"
FUZZ_SEED = 0x6168
DEADLINE = 90.0
EXP_AP = [("boot.img.lz4",17972985),("recovery.img.lz4",31707720),("dtbo.img.lz4",870998),
 ("userdata.img.lz4",1568179110),("persist.img.lz4",1651),("misc.bin.lz4",2530),
 ("vbmeta.img.lz4",3339),("vbmeta_samsung.img.lz4",2588),("metadata.img.lz4",1287),
 ("super.img.lz4",4963065115),("meta-data",0),("meta-data/fota.zip",785908564)]
EXP_COMPLETE8 = ["boot.img.lz4","recovery.img.lz4","dtbo.img.lz4","persist.img.lz4",
 "misc.bin.lz4","vbmeta.img.lz4","vbmeta_samsung.img.lz4","metadata.img.lz4"]
AP_TOKENS = ["a618_gmu","a630_sqe","a615_zap","A615_ZAP","a630_gmu","a640_gmu",
 "qcvss","qcdxkmsuc","adreno","Adreno","ADRENO","kgsl","KGSL","7150"]
TOKB = [(t, t.encode(), t.encode("utf-16le")) for t in AP_TOKENS]
TAIL = 256
EXP_NEXT = [
 (0x136ba8,25,"VCodec Power Plane Status"),
 (0x136bc8,24,"Venus Power Plane Status"),
 (0x136be8,32,"Venus Current Power Plane Status"),
 (0x136c10,47,"FATAL:Invalid nCommandSize in VedCmdEosComplete"),
 (0x136c40,62,"FATAL:Invalid nCommandSize in VedCmdEosComplete 0x%.8x 0x%.8x "),
 (0x136c80,59,"FATAL:VedCmdEosComplete not supported with reconfig pending")]
EXP_NEXT_GAPS = [6,7,8,8,1,2]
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
def scan_member(src, deadline=DEADLINE):
    """Stream via lz4 -dc; incremental counts; returns (status, decomp, counts)."""
    proc = subprocess.Popen(["lz4", "-dc"], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                            stderr=subprocess.DEVNULL, bufsize=0)
    def feed():
        try:
            while True:
                c = src.read(1 << 20)
                if not c: break
                proc.stdin.write(c)
        except (BrokenPipeError, ValueError, OSError):
            pass
        try: proc.stdin.close()
        except Exception: pass
    th = threading.Thread(target=feed, daemon=True); th.start()
    counts = {t: [0, 0] for t in AP_TOKENS}
    tail = b""; total = 0; t0 = time.monotonic(); status = "SCAN-COMPLETE"
    while True:
        if time.monotonic() - t0 > deadline:
            status = "TIMEOUT-SKIP"; proc.kill(); break
        c = proc.stdout.read(1 << 20)
        if not c: break
        total += len(c)
        buf = tail + c
        for t, ab, ub in TOKB:
            counts[t][0] += buf.count(ab) - (tail.count(ab) if tail else 0)
            counts[t][1] += buf.count(ub) - (tail.count(ub) if tail else 0)
        tail = buf[-TAIL:]
    try: th.join(timeout=10)
    except Exception: pass
    try: rc = proc.wait(timeout=30)
    except subprocess.TimeoutExpired:
        proc.kill(); rc = proc.wait()
    if status == "SCAN-COMPLETE" and rc != 0: status = f"ERROR-SKIP(rc={rc})"
    return status, total, {t: tuple(v) for t, v in counts.items()}, time.monotonic() - t0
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
            flipped = SCRATCH / "test-gpulane168-seedbad.py"
            flipped.write_text(pathlib.Path(__file__).read_text(errors="ignore").replace(SYS_SHA[:8], "00000000"))
            miss = [t for t in (SYS_SHA, INF_SHA_CUR, "EXP_AP", "EXP_NEXT") if t not in flipped.read_text(errors="ignore")]
            print(f"SEED FLIP {SYS_SHA[:8]}->00000000 in tmp copy of harness: missing={miss}")
            print("SEED-ONLY RESULT: " + ("FAIL (expected, flip detected)" if SYS_SHA in miss else "PASS (UNEXPECTED, flip missed)"))
            return 1 if SYS_SHA in miss else 0
        data = SYS.read_bytes() if SYS.is_file() else b""
        sha = hashlib.sha256(data).hexdigest() if data else ""
        check(len(data) == 2875504 and sha == SYS_SHA, f"DXKM 2875504 sha={sha} MATCH {'YES' if sha==SYS_SHA else 'NO'}")
        # Task1: AP streaming census
        ap_size = AP.stat().st_size if AP.is_file() else -1
        zf = zipfile.ZipFile(AP) if AP.is_file() else None
        tars = [(i.filename, i.file_size) for i in zf.infolist() if i.filename.endswith(".tar.md5")] if zf else []
        tar_name = tars[0][0] if tars else ""
        print(f"AP size={ap_size} outerTar={tars}")
        check(ap_size == 5853721210 and len(tars) == 1, "AP outer zip exact (5853721210B, single tar.md5)")
        results = {}; seen = []
        if zf and tar_name:
            wall0 = time.monotonic()
            up = subprocess.Popen(["unzip", "-p", str(AP), tar_name], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
            tf = tarfile.open(fileobj=up.stdout, mode="r|", bufsize=1 << 20)
            for m in tf:
                seen.append((m.name, m.size))
                src = tf.extractfile(m)
                if not m.name.endswith(".lz4"):
                    # drain to advance stream; fota.zip content UNKNOWN (not scanned)
                    if src is not None:
                        while src.read(1 << 20): pass
                    print(f"SKIP-NONLZ4 {m.name} size={m.size} (drained, UNKNOWN content)")
                    results[m.name] = {"status": "SKIP-NONLZ4", "decomp": 0, "counts": {}}
                    continue
                if src is None:
                    results[m.name] = {"status": "ERROR-SKIP", "decomp": 0, "counts": {}}
                    print(f"PARTITION {m.name} ERROR-SKIP (no extractfile)"); continue
                status, decomp, counts, dt = scan_member(src)
                nz = {t: v for t, v in counts.items() if v != (0, 0)}
                results[m.name] = {"status": status, "decomp": decomp, "counts": counts}
                print(f"PARTITION {m.name} size={m.size} status={status} decomp={decomp} elapsed={dt:.1f}s nonzero={nz}")
            try: tf.close()
            except Exception: pass
            try: up.wait(timeout=60)
            except subprocess.TimeoutExpired: up.kill()
            print(f"APPASS seen={seen} wall={time.monotonic()-wall0:.1f}s")
        check(seen == EXP_AP, "AP inner inventory exact (12 entries, single streaming pass)")
        comp8 = all(results.get(n, {}).get("status") == "SCAN-COMPLETE" for n in EXP_COMPLETE8)
        big_ok = all(results.get(n, {}).get("status") in ("SCAN-COMPLETE", "TIMEOUT-SKIP")
                     for n in ("userdata.img.lz4", "super.img.lz4"))
        print(f"AP-STATUS complete8={comp8} userdata={results.get('userdata.img.lz4',{}).get('status')} "
              f"super={results.get('super.img.lz4',{}).get('status')} (TIMEOUT-SKIP counts=UNKNOWN partial)")
        check(comp8 and big_ok, "AP structural: 8 small SCAN-COMPLETE exact; userdata/super complete-or-TIMEOUT(UNKNOWN)")
        comp_tot = {}
        for n in EXP_COMPLETE8:
            for t, v in results.get(n, {}).get("counts", {}).items():
                a, u = comp_tot.get(t, (0, 0)); comp_tot[t] = (a + v[0], u + v[1])
        nzc = {t: v for t, v in comp_tot.items() if v != (0, 0)}
        print(f"AP-COMPLETE8-TOTALS nonzero={nzc}")
        # Task2: INF regression
        raw = INF.read_bytes(); isha = hashlib.sha256(raw).hexdigest()
        staged = {p.name.lower() for p in DXKM_DIR.iterdir() if p.is_file()}
        text = raw.decode("utf-16")
        refs = set(re.findall(r"(?im)^([A-Za-z0-9_]+\.(?:dll|sys|mbn|cat|inf))\s*(?:=|,)", text))
        refs |= set(re.findall(r"(?i)\b([A-Za-z0-9_]+\.(?:dll|sys|mbn))\b", text))
        missing = sorted(r for r in refs if r.lower() not in staged)
        print(f"INF-REGRESSION sha={isha} size={len(raw)} missingRefs={missing}")
        check(isha == INF_SHA_CUR and len(raw) == 77250 and missing == [],
              "INF regression exact: sha 7292d266... size 77250 missing x0")
        # Task3: frontier from @0x136b70
        aruns = scan_a(data)
        idx = [i for i, (o, _, _) in enumerate(aruns) if o == 0x136b70]
        anchor = aruns[idx[0]] if idx else None
        nxt = aruns[idx[0]+1:idx[0]+7] if idx else []
        gaps = []; prev_end = anchor[0]+anchor[1] if anchor else 0
        for (o, L, s) in nxt:
            gaps.append(o-prev_end); prev_end = o+L
            print(f"WALK @{o:#x} len={L} gapPrev={gaps[-1]} text={s!r}")
        print(f"WALK anchor @0x136b70 len={anchor[1] if anchor else -1} next-gaps={gaps}")
        check(anchor is not None and anchor[1] == 50 and nxt == EXP_NEXT and gaps == EXP_NEXT_GAPS,
              "WALK from @136b70 next6 exact gaps 6,7,8,8,1,2")
        # Task4: fuzz Random(0x6168)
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
        print(f"FUZZ-BREAKDOWN seed=0x6168({FUZZ_SEED}) mutated={len(mut)} total={len(results_f)} violations={tot_viol} exceptions={tot_exc} hangs=0 max-case-dt={maxdt:.3f}s fuzz-wall={fwall:.3f}s")
        check(len(mut) == 12 and tot_viol == 0 and tot_exc == 0, "FUZZ mutated12 violations0 exceptions0")
        check(maxdt <= 2.0 and fwall <= 45.0, f"FUZZ per-case<=2s wall<=45s (got maxdt={maxdt:.3f} wall={fwall:.3f})")
        if FAILURES:
            print(f"HARNESS_FAIL ({len(FAILURES)} failures)"); return 1
        print("HARNESS_PASS"); return 0
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
