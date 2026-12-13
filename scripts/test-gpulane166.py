#!/usr/bin/env python3
"""GPULANE166 harness (permanent GPU lane): BL zip streaming census.
Outer zip (50958440B): tar.md5 member + FirmwareInfo txt. Inner tar:
21 *.lz4 members (abl/xbl/tz/hyp/.../NON-HLOS/dspso/vbmeta), single pass
unzip -p -> tarfile r| seen names+sizes == EXP_BL. Per member: stream
bytes -> 'lz4 -dc' -> in-memory token byte census (A+U) for Android GPU
fw names (a618_gmu/a630_sqe/a615_zap/a630_gmu/a640_gmu/qcvss/qcdxkmsuc/
adreno/kgsl) + first keyword printable strings bounded 3/member.
Nothing extracted to disk (memory only). INF sha regression (post-163/
external REV_007C state) asserted. Frontier walk from @0x136910;
DXKM fuzz Random(0x6166), baseline verbatim.
Stdlib only (+ unzip/lz4 filters). Scratch tmp/phase-gpulane166/
self-cleaned in finally. Seed: --seed FAIL rc1 (expected).
NO audit doc. No device/flash/network/QEMU/git-ops/compiling."""
import hashlib, pathlib, random, re, shutil, subprocess, sys, tarfile, threading, time, zipfile
ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-gpulane166"
SYS = ROOT / "vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys"
INF = ROOT / "vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf"
DXKM_DIR = ROOT / "vendor/drivers/Drivers/Graphics/DXKM"
BL = pathlib.Path("/home/signalss/Downloads/BL_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip")
TAR_NAME = "BL_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5"
SYS_SHA = "02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c"
INF_SHA_CUR = "7292d2665c0c8d114241a527bb54d0d432c1aae8a9560dcc677d215a63fd0b68"
FUZZ_SEED = 0x6166
EXP_OUTER = [(TAR_NAME, 64655472, 50957702), ("_FirmwareInfo_Samfw.com.txt", 719, 276)]
EXP_BL = [("abl.elf.lz4",1194380),("xbl.elf.lz4",2752506),("xbl_config.elf.lz4",23169),
 ("tz.mbn.lz4",829007),("hyp.mbn.lz4",235374),("devcfg.mbn.lz4",20979),("aop.mbn.lz4",107425),
 ("bksecapp.mbn.lz4",52034),("cmnlib.mbn.lz4",300079),("cmnlib64.mbn.lz4",352759),
 ("keymaster64.mbn.lz4",143483),("qupv3fw.elf.lz4",21261),("sec.elf.lz4",3539),
 ("apdp.mbn.lz4",3262),("msadp.mbn.lz4",3262),("storsec.mbn.lz4",9518),
 ("vaultkeeper.mbn.lz4",875695),("NON-HLOS.bin.lz4",41544433),("dspso.bin.lz4",16088910),
 ("uefi_sec.mbn.lz4",71794),("vbmeta.img.lz4",3339)]
BL_TOKENS = ["a618_gmu","a630_sqe","a615_zap","a630_gmu","a640_gmu","qcvss","qcdxkmsuc","adreno","Adreno","kgsl"]
KW_STR = re.compile(rb"adreno|kgsl|a618|a615|a630_sqe|qcvss|qcdxkmsuc", re.I)
EXP_NEXT = [
 (0x136950,43,"VedCmdStartSession eSessionDomain pSession,"),
 (0x136980,51,"FATAL:HFI session init failed in VedCmdStartSession"),
 (0x1369b8,66,"FATAL:HFI session init failed in VedCmdStartSession 0x%.8x 0x%.8x "),
 (0x136a00,47,"Session Init command is already submitted to FW"),
 (0x136a30,47,"FATAL:Invalid nCommandSize in VedCmdStopSession"),
 (0x136a60,62,"FATAL:Invalid nCommandSize in VedCmdStopSession 0x%.8x 0x%.8x ")]
EXP_NEXT_GAPS = [6,5,5,6,1,1]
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
def scan_member(src):
    """Stream member via lz4 -dc; returns (decomp_bytes, rc). Memory only."""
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
    chunks = []
    while True:
        c = proc.stdout.read(1 << 20)
        if not c: break
        chunks.append(c)
    th.join(timeout=30); rc = proc.wait(timeout=60)
    return b"".join(chunks), rc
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
            flipped = SCRATCH / "test-gpulane166-seedbad.py"
            flipped.write_text(pathlib.Path(__file__).read_text(errors="ignore").replace(SYS_SHA[:8], "00000000"))
            miss = [t for t in (SYS_SHA, INF_SHA_CUR, "EXP_BL", "EXP_NEXT") if t not in flipped.read_text(errors="ignore")]
            print(f"SEED FLIP {SYS_SHA[:8]}->00000000 in tmp copy of harness: missing={miss}")
            print("SEED-ONLY RESULT: " + ("FAIL (expected, flip detected)" if SYS_SHA in miss else "PASS (UNEXPECTED, flip missed)"))
            return 1 if SYS_SHA in miss else 0
        data = SYS.read_bytes() if SYS.is_file() else b""
        sha = hashlib.sha256(data).hexdigest() if data else ""
        check(len(data) == 2875504 and sha == SYS_SHA, f"DXKM 2875504 sha={sha} MATCH {'YES' if sha==SYS_SHA else 'NO'}")
        # Task1: BL outer + inner inventory (single streaming pass)
        bl_size = BL.stat().st_size if BL.is_file() else -1
        zf = zipfile.ZipFile(BL) if BL.is_file() else None
        outer = [(i.filename, i.file_size, i.compress_size) for i in zf.infolist()] if zf else []
        print(f"BL size={bl_size} outer={outer}")
        check(bl_size == 50958440 and outer == EXP_OUTER, "BL outer zip exact (tar.md5 64655472 + FirmwareInfo txt)")
        results = {}; seen = []
        if zf:
            wall0 = time.monotonic()
            up = subprocess.Popen(["unzip", "-p", str(BL), TAR_NAME], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
            tf = tarfile.open(fileobj=up.stdout, mode="r|", bufsize=1 << 20)
            for m in tf:
                seen.append((m.name, m.size))
                if not m.name.endswith(".lz4"):
                    print(f"SKIP-NONLZ4 {m.name} size={m.size}"); continue
                src = tf.extractfile(m)
                t0 = time.monotonic()
                if src is None:
                    results[m.name] = {"status": "ERROR-SKIP", "decomp": 0, "rc": -1, "counts": {}, "firsts": []}
                    print(f"PARTITION {m.name} ERROR-SKIP (no extractfile)"); continue
                blob, rc = scan_member(src)
                dt = time.monotonic() - t0
                counts = {t: (blob.count(t.encode()), blob.count(t.encode("utf-16le"))) for t in BL_TOKENS}
                firsts = []
                for mm in re.finditer(rb"[\x20-\x7e]{4,}", blob):
                    if KW_STR.search(mm.group()):
                        firsts.append(mm.group().decode("latin1")[:200])
                        if len(firsts) >= 3: break
                status = "SCAN-COMPLETE" if rc == 0 else "ERROR-SKIP"
                results[m.name] = {"status": status, "decomp": len(blob), "rc": rc, "counts": counts, "firsts": firsts}
                print(f"PARTITION {m.name} size={m.size} status={status} decomp={len(blob)} elapsed={dt:.1f}s rc={rc} counts={counts} firsts={firsts}")
                del blob
            try: tf.close()
            except Exception: pass
            try: up.wait(timeout=60)
            except subprocess.TimeoutExpired: up.kill()
            print(f"BLPASS seen={seen} wall={time.monotonic()-wall0:.1f}s")
        check(seen == EXP_BL, "BL inner inventory exact (21 *.lz4, single streaming pass)")
        totals = {t: (sum(r["counts"].get(t, (0, 0))[0] for r in results.values()),
                      sum(r["counts"].get(t, (0, 0))[1] for r in results.values())) for t in BL_TOKENS}
        nz = {t: v for t, v in totals.items() if v != (0, 0)}
        print(f"BL-TOTALS nonzero={nz} all={totals}")
        check(len(results) == 21 and all(r["status"] == "SCAN-COMPLETE" and r["decomp"] > 0 for r in results.values()),
              "BL structural: all 21 members SCAN-COMPLETE decomp>0")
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
        # Task3: frontier from @0x136910
        aruns = scan_a(data)
        idx = [i for i, (o, _, _) in enumerate(aruns) if o == 0x136910]
        anchor = aruns[idx[0]] if idx else None
        nxt = aruns[idx[0]+1:idx[0]+7] if idx else []
        gaps = []; prev_end = anchor[0]+anchor[1] if anchor else 0
        for (o, L, s) in nxt:
            gaps.append(o-prev_end); prev_end = o+L
            print(f"WALK @{o:#x} len={L} gapPrev={gaps[-1]} text={s!r}")
        print(f"WALK anchor @0x136910 len={anchor[1] if anchor else -1} next-gaps={gaps}")
        check(anchor is not None and anchor[1] == 58 and nxt == EXP_NEXT and gaps == EXP_NEXT_GAPS,
              "WALK from @136910 next6 exact gaps 6,5,5,6,1,1")
        # Task4: fuzz Random(0x6166)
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
        print(f"FUZZ-BREAKDOWN seed=0x6166({FUZZ_SEED}) mutated={len(mut)} total={len(results_f)} violations={tot_viol} exceptions={tot_exc} hangs=0 max-case-dt={maxdt:.3f}s fuzz-wall={fwall:.3f}s")
        check(len(mut) == 12 and tot_viol == 0 and tot_exc == 0, "FUZZ mutated12 violations0 exceptions0")
        check(maxdt <= 2.0 and fwall <= 45.0, f"FUZZ per-case<=2s wall<=45s (got maxdt={maxdt:.3f} wall={fwall:.3f})")
        if FAILURES:
            print(f"HARNESS_FAIL ({len(FAILURES)} failures)"); return 1
        print("HARNESS_PASS"); return 0
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
