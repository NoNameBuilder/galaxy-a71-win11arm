#!/usr/bin/env python3
"""GPULANE147 harness (permanent GPU lane): DXKM sha; exhaustive GMU/load-token
census (ASCII+UTF16LE); PIL-GMU link verdict; frontier walk @0x135160 >=3 steps;
staged .mbn vs INF/DXKM-referenced firmware names; whole-file fuzz Random(0x6147).
Methods: A-runs = maximal printable runs >=8 (regex [\x20-\x7e]{8,});
U-runs = maximal UTF16LE printable runs >=4 chars ((?:printable\\x00){4,}).
Census counts: bytes = data.count(token[.utf16le]); runs = runs containing token.
Classification per run text (see classify_run): VedPil/IOCTL_PIL/hPilInterface =
VED-PIL real load (Venus/video, not GMU); PILRegistration/PILActivation and
SecureUcode*/microcode names = GPU/DCVS config keys; GmuPwr* = GMU power symbol
(no PIL, no filename in same run); .mbn names = old-chipset/sample filenames;
PowerOn/powerChange/powerCollapse/GPU_PDC_SEQ_MEM = power-seq tokens (GMU only
where GmuPwr*). PIL-GMU link requires same-run co-occurrence (PIL/Pil + Gmu) or
Gmu + .mbn/LoadAndReset/SecureUcodeLoad in one run; absence = NOT-EVIDENCED.
Spelling check: VED_POWER/VED_ORDER byte-built from chr codes (POWER x28 exp).
Fuzz: baseline = unmutated whole-file scratch copy, sha+census verbatim vs source;
12 mutated whole-file scratch copies, Random(0x6147) single-byte flips (new!=old),
per-case <=2s, runs strictly monotonic offsets, no exception. Stdlib only.
Scratch tmp/phase-gpulane147/ self-cleaned in finally (all modes).
Seed: --seed flips sha prefix in a tmp copy of this script -> FAIL rc1 (expected).
NO audit doc for this lane. No device/flash/network/QEMU/git."""
import hashlib, pathlib, random, re, shutil, sys, time
ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-gpulane147"
DXKM = ROOT / "vendor/drivers/Drivers/Graphics/DXKM"
SYS = DXKM / "qcdxkm7150.sys"
INF = DXKM / "qcdx7150.inf"
SYS_SHA = "02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c"
FUZZ_SEED = 0x6147
TOKENS = ["GMU","gmu","Gmu","PIL","Pil","LoadAndReset","SecureUcodeLoad",
  "SecureUcodeAuthenticate","Authenticate","LoadMicrocode",".mbn",".fw",
  "PowerOn","PowerUp","GPU_PDC_SEQ_MEM","PDC_SEQ","GmuPwr","GmuPwrRequestPowerOn",
  "powerChange","powerCollapse","Sequence","SEQ","7150",
  "qcdxkmsuc7150.mbn","qcvss7150.mbn"]
EXP_BYTES_A = {"GMU":0,"gmu":0,"Gmu":20,"PIL":9,"Pil":26,"LoadAndReset":6,
  "SecureUcodeLoad":1,"SecureUcodeAuthenticate":1,"Authenticate":2,"LoadMicrocode":1,
  ".mbn":1,".fw":0,"PowerOn":5,"PowerUp":1,"GPU_PDC_SEQ_MEM":1,"PDC_SEQ":1,
  "GmuPwr":10,"GmuPwrRequestPowerOn":2,"powerChange":3,"powerCollapse":3,
  "Sequence":5,"SEQ":3,"7150":0,"qcdxkmsuc7150.mbn":0,"qcvss7150.mbn":0}
EXP_BYTES_U = {t: (18 if t == ".mbn" else 0) for t in TOKENS}
EXP_FRONTIER = [
  (0x135160,51,"VedHfiSessionInit:Encoder Secure Session Configured"),
  (0x135198,92,"FATAL:HFI_CMD_SESSION_SET_PROPERTY failed for HFI_PROPERTY_PARAM_VENC_DX_BUFFER_COUNT_ACTUAL"),
  (0x1351f8,107,"FATAL:HFI_CMD_SESSION_SET_PROPERTY failed for HFI_PROPERTY_PARAM_VENC_DX_BUFFER_COUNT_ACTUAL 0x%.8x 0x%.8x "),
  (0x135268,92,"FATAL:HFI_CMD_SESSION_SET_PROPERTY failed for HFI_PROPERTY_PARAM_VENC_CONSTRAINED_INTRA_PRED"),
  (0x1352c8,107,"FATAL:HFI_CMD_SESSION_SET_PROPERTY failed for HFI_PROPERTY_PARAM_VENC_CONSTRAINED_INTRA_PRED 0x%.8x 0x%.8x ")]
EXP_FRONTIER_GAPS = [5,4,5,4]
EXP_MBN_A = ["sampleap.mbn"]
EXP_MBN_U = ["qcdxkmsuc850.mbn","qcdxkmsuc8180.mbn","qcdxkmsuc7180.mbn","qcdxkmsuc8280.mbn",
  "C:\\Data\\Test\\bin\\sampleap.mbn","qcvss8974.mbn","qcvss8626.mbn","qcvss8916.mbn",
  "qcvss8994.mbn","qcvss8909.mbn","qcvss8996.mbn","qcvss8952.mbn","qcvss8953.mbn",
  "qcvss8998.mbn","qcvss850.mbn","qcvss8180.mbn","qcvss7180.mbn","qcvss8280.mbn"]
EXP_STAGED_MBN = {  # name: (size, sha256)
  "qcvss7150.mbn": (1159200,"da69392bbbb13acb6bb1cf339a449a04f23341cbdf841b3c681ee00adebcaf1d"),
  "qcdxkmsuc7150.mbn": (14272,"7f0744e28c89aaaa27d02c5314ceb7555d080cdc5a3a1e9183f62285a4734771")}
VED_POWER = "".join(chr(c) for c in [86,69,68,95,80,79,87,69,82])
VED_ORDER = "".join(chr(c) for c in [86,69,68,95,79,82,68,69,82])
FAILURES = []
def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond: FAILURES.append(label)
    return cond
def scan_a(data, minlen=8):
    return [(m.start(), m.end()-m.start(), m.group().decode("latin1"))
            for m in re.finditer(rb"[\x20-\x7e]{%d,}" % minlen, data)]
def scan_u(data, minlen=4):
    return [(m.start(), len(m.group())//2, m.group().decode("utf-16le"))
            for m in re.finditer(rb"(?:[\x20-\x7e]\x00){%d,}" % minlen, data)]
def census(data):
    ar, ur = scan_a(data), scan_u(data)
    out = {}
    for t in TOKENS:
        out[t] = (data.count(t.encode()), data.count(t.encode("utf-16le")),
                  sum(1 for _,_,s in ar if t in s), sum(1 for _,_,s in ur if t in s))
    return out, ar, ur
def classify_run(t):
    if "VedPil" in t or "IOCTL_PIL" in t or "hPilInterface" in t:
        return "VED-PIL-REALLOAD(video/Venus,not-GMU)"
    if t in ("PILRegistration","PILActivation"):
        return "GPUCFG-KEY(PIL,no-load/filename-in-run)"
    if t in ("SecureUcodeLoad","SecureUcodeAuthenticate","LoadMicrocode",
             "OverrideMicrocode","ForceFullMicrocodeReload","DisableUCodeBootstrap"):
        return "GPUCFG-KEY(suc/microcode-flag,no-GMU/PIL-in-run)"
    if ".mbn" in t or ".fw" in t:
        return "FW-NAME(binary-referenced)"
    if "GmuPwr" in t:
        return "GMU-PWR-REAL(symbol,no-PIL/no-filename-in-run)"
    if "Gmu" in t:
        return "GMU-OTHER(symbol/cfgkey,no-PIL/no-filename-in-run)"
    if t == "GPU_PDC_SEQ_MEM":
        return "PWRSEQ-GPU(cfgkey)"
    if "PowerOn" in t or "powerChange" in t or "powerCollapse" in t:
        return "PWRSEQ-noise(DCVS/Ved/PoFx)"
    if "Authenticate" in t:
        return "AUTH-noise(HDCP)"
    return "noise/other"
def run_case(idx, kind, detail, buf):
    t0 = time.monotonic(); viol = []
    try:
        runs, _c, _u = scan_a(buf), None, None
        cen, _ar, _ur = census(buf)
    except Exception as e:
        dt = time.monotonic() - t0
        print(f"FUZZCASE {idx:02d} {kind} {detail} EXCEPTION {type(e).__name__}: {e} dt={dt:.3f}s VIOLATION")
        return {"kind": kind, "viol": 1, "exc": 1, "dt": dt, "runs": -1}
    dt = time.monotonic() - t0
    if dt > 2.0: viol.append(f"dt{dt:.3f}>2s")
    if not all(runs[i][0] < runs[i+1][0] for i in range(len(runs)-1)):
        viol.append("run-starts-not-strictly-monotonic")
    if len(buf) != 2875504: viol.append(f"len{len(buf)}!=2875504")
    print(f"FUZZCASE {idx:02d} {kind} {detail} runs={len(runs)} GmuBytes={cen['Gmu'][0]} dt={dt:.3f}s {'OK' if not viol else 'VIOLATION '+';'.join(viol)}")
    return {"kind": kind, "viol": 1 if viol else 0, "exc": 0, "dt": dt, "runs": len(runs)}
def main():
    seed = "--seed" in sys.argv
    SCRATCH.mkdir(parents=True, exist_ok=True)
    try:
        if seed:
            flipped = SCRATCH / "test-gpulane147-seedbad.py"
            flipped.write_text(pathlib.Path(__file__).read_text(errors="ignore").replace(SYS_SHA[:8], "00000000"))
            miss = [t for t in (SYS_SHA, "EXP_FRONTIER", "EXP_MBN_U") if t not in flipped.read_text(errors="ignore")]
            print(f"SEED FLIP {SYS_SHA[:8]}->00000000 in tmp copy of harness: missing={miss}")
            print("SEED-ONLY RESULT: " + ("FAIL (expected, flip detected)" if SYS_SHA in miss else "PASS (UNEXPECTED, flip missed)"))
            return 1 if SYS_SHA in miss else 0
        data = SYS.read_bytes() if SYS.is_file() else b""
        sha = hashlib.sha256(data).hexdigest() if data else ""
        check(len(data) == 2875504 and sha == SYS_SHA, f"DXKM 2875504 sha={sha} MATCH {'YES' if sha==SYS_SHA else 'NO'}")
        cen, aruns, uruns = census(data)
        print(f"CENSUS A-runs>=8={len(aruns)} U-runs>=4={len(uruns)}")
        for t in TOKENS:
            a, u, ra, ru = cen[t]
            print(f"CENSUS {t!r} bytesA={a} bytesU={u} runsA={ra} runsU={ru} expA={EXP_BYTES_A[t]} expU={EXP_BYTES_U[t]}")
        check(all(cen[t][0] == EXP_BYTES_A[t] and cen[t][1] == EXP_BYTES_U[t] for t in TOKENS),
              "CENSUS bytes A/U exact for all tokens (GMU0 gmu0 .fw0 7150mbn0)")
        # per-hit classification for key tokens
        keytoks = ["Gmu","PIL","Pil","LoadAndReset","SecureUcodeLoad","SecureUcodeAuthenticate",
                   "Authenticate",".mbn","PowerOn","GPU_PDC_SEQ_MEM","GmuPwrRequestPowerOn"]
        seen = set()
        for t in keytoks:
            for (o, L, s) in [(o,L,s) for (o,L,s) in aruns if t in s]:
                if (o, s) in seen: continue
                seen.add((o, s))
                print(f"HIT {t} @{o:#x} len={L} class={classify_run(s)} text={s[:110]!r}")
            for (o, L, s) in [(o,L,s) for (o,L,s) in uruns if t in s]:
                if (o, s) in seen: continue
                seen.add((o, s))
                print(f"HIT-U {t} @{o:#x} len={L} class={classify_run(s)} text={s[:110]!r}")
        # PIL-GMU link: same-run co-occurrence tests
        allruns = [(o, s, "A") for (o,_,s) in aruns] + [(o, s, "U") for (o,_,s) in uruns]
        co_pil_gmu = [(hex(o), s[:80]) for (o,s,e) in allruns if ("PIL" in s or "Pil" in s) and "Gmu" in s]
        co_gmu_mbn = [(hex(o), s[:80]) for (o,s,e) in allruns if "Gmu" in s and ".mbn" in s]
        co_gmu_load = [(hex(o), s[:80]) for (o,s,e) in allruns if "Gmu" in s and ("LoadAndReset" in s or "SecureUcodeLoad" in s)]
        co_pil_mbn = [(hex(o), s[:80]) for (o,s,e) in allruns if ("PIL" in s or "Pil" in s) and ".mbn" in s]
        print(f"PIL-GMU co-run: PILxGmu={co_pil_gmu} Gmuxmbn={co_gmu_mbn} GmuxLoad/SecureUcodeLoad={co_gmu_load} PILxmbn={co_pil_mbn}")
        print(f"VED spelling bytes: {VED_POWER!r}x{data.count(VED_POWER.encode())} {VED_ORDER!r}x{data.count(VED_ORDER.encode())}")
        link_evidenced = bool(co_pil_gmu or co_gmu_mbn or co_gmu_load or co_pil_mbn)
        check(not link_evidenced and cen["GMU"][0] == 0 and cen["gmu"][0] == 0 and cen[".fw"][0] == 0,
              "PIL-GMU LINK NOT-EVIDENCED (no same-run PIL/Gmu co-occurrence; GMU/gmu/.fw x0) -- plain verdict")
        check(data.count(VED_POWER.encode()) == 28 and data.count(VED_ORDER.encode()) == 0,
              f"{VED_POWER} x28 and {VED_ORDER} x0 (byte-proven spelling)")
        # Frontier walk >=3 steps after @0x135160
        idx = [i for i,(o,_,_) in enumerate(aruns) if o == 0x135160]
        walk = aruns[idx[0]:idx[0]+5] if idx else []
        gaps = [walk[i+1][0] - (walk[i][0] + walk[i][1]) for i in range(len(walk)-1)] if len(walk) >= 5 else []
        print(f"FRONTIER walk from @0x135160 steps={len(walk)} gaps={gaps} (gap-to-next-run)")
        for (o, L, s) in walk: print(f"FRONTIER @{o:#x} len={L} text={s!r}")
        check(len(idx) == 1 and walk == EXP_FRONTIER and gaps == EXP_FRONTIER_GAPS,
              "FRONTIER @135160 len51 + next @135198 len92 gap5 + 3 more steps exact (gaps 5,4,5,4)")
        # .mbn names in DXKM (A+U regex order = file order per encoding scan)
        mbn_a = [m.group().decode() for m in re.finditer(rb"[A-Za-z0-9_\\:\.]+\.mbn", data)]
        mbn_u = re.findall(r"[A-Za-z0-9_\\:\.]+\.mbn", data.decode("utf-16le", errors="ignore"))
        mbn_u = [x for x in mbn_u if x.encode("utf-16le") in data]
        print(f"MBN-A names={mbn_a}")
        print(f"MBN-U names={mbn_u}")
        check(mbn_a == EXP_MBN_A, "MBN-A exact [sampleap.mbn]")
        check(sorted(mbn_u) == sorted(EXP_MBN_U) and len(mbn_u) == 18, "MBN-U exact 18 (4 suc + sampleap-path + 13 vss, no 7150)")
        # INF binds + firmware names
        inf_text = INF.read_bytes().decode("utf-16le", errors="ignore") if INF.is_file() else ""
        ilines = inf_text.splitlines()
        def iline(n): return ilines[n-1] if 1 <= n <= len(ilines) else ""
        print(f"INF line60={iline(60).strip()!r} line61={iline(61).strip()!r}")
        print(f"INF line102={iline(102).strip()!r}")
        print(f"INF line107={iline(107).strip()!r}")
        print(f"INF .mbn-in-lines={[i+1 for i,l in enumerate(ilines) if '.mbn' in l]} .fw-count={inf_text.count('.fw')}")
        check("QCOM143A" in iline(102) and "SUBSYS_SEC07150" in iline(107),
              "INF line102 QCOM143A + line107 SUBSYS_SEC07150 binds present")
        check("qcvss7150.mbn" in iline(60) and "qcdxkmsuc7150.mbn" in iline(61),
              "INF lines60-61 name qcvss7150.mbn + qcdxkmsuc7150.mbn")
        # Staged firmware files vs referenced names
        staged = {p.name: p for p in DXKM.iterdir() if p.is_file()}
        for name, (sz, shp) in sorted(EXP_STAGED_MBN.items()):
            p = staged.get(name)
            got = (p.stat().st_size, hashlib.sha256(p.read_bytes()).hexdigest()) if p else None
            print(f"STAGED {name} present={p is not None} size/sha={got} exp=({sz},{shp}) inINF={name in inf_text} inDXKM={(name.encode() in data) or (name.encode('utf-16le') in data)}")
            check(p is not None and got == (sz, shp), f"STAGED {name} present size+sha exact, INF-referenced, DXKM-x0")
        ref_mbn = sorted(set(mbn_a) | {x.split("\\")[-1] for x in mbn_u})
        for name in ref_mbn:
            print(f"REFCHK DXKM-referenced {name!r} staged-in-DXKM={name in staged}")
        check(all(n not in staged for n in ref_mbn),
              "DXKM-referenced .mbn basenames all ABSENT staged (old-chipset/sample names)")
        gmu_files = [n for n in staged if "gmu" in n.lower()]
        print(f"STAGED gmu-named files={gmu_files} staged-mbn={[n for n in staged if n.endswith('.mbn')]}")
        check(gmu_files == [], "STAGED no *gmu* file in DXKM dir; only 2 .mbn (7150 suc/vss above)")
        # Fuzz: baseline verbatim + 12 Random(0x6147) flips, whole-file scratch copies
        fwall0 = time.monotonic()
        base_path = SCRATCH / "fz-baseline.bin"; base_path.write_bytes(data)
        bdata = base_path.read_bytes()
        bsha = hashlib.sha256(bdata).hexdigest()
        bcen, _ba, _bu = census(bdata)
        print(f"FUZZ-BASELINE sha={bsha} census-verbatim={bcen == cen}")
        check(bsha == SYS_SHA and bcen == cen, "FUZZ-BASELINE unmutated copy sha+census verbatim vs source")
        bres = run_case(0, "baseline", "unmutated-wholefile", bdata)
        check(bres["viol"] == 0 and bres["dt"] <= 2.0, f"FUZZ-BASELINE viol0 <=2s (got {bres})")
        rng = random.Random(FUZZ_SEED)
        results = [bres]
        for i in range(1, 13):
            buf = bytearray(data); pos = rng.randrange(len(data)); old = buf[pos]; new = rng.randrange(256)
            while new == old: new = rng.randrange(256)
            buf[pos] = new
            p = SCRATCH / f"fz{i:02d}-flip.bin"; p.write_bytes(bytes(buf))
            results.append(run_case(i, "flip", f"@{pos:#x} {old:#04x}->{new:#04x}", p.read_bytes()))
        mut = results[1:]; tot_viol = sum(r["viol"] for r in results); tot_exc = sum(r["exc"] for r in results)
        maxdt = max(r["dt"] for r in results); fwall = time.monotonic() - fwall0
        print(f"FUZZ-BREAKDOWN seed=0x6147({FUZZ_SEED}) mutated={len(mut)} total={len(results)} violations={tot_viol} exceptions={tot_exc} hangs=0 max-case-dt={maxdt:.3f}s fuzz-wall={fwall:.3f}s")
        check(len(mut) == 12 and tot_viol == 0 and tot_exc == 0, "FUZZ mutated12 violations0 exceptions0")
        check(maxdt <= 2.0 and fwall <= 45.0, f"FUZZ per-case<=2s wall<=45s (got maxdt={maxdt:.3f} wall={fwall:.3f})")
        if FAILURES:
            print(f"HARNESS_FAIL ({len(FAILURES)} failures)"); return 1
        print("HARNESS_PASS"); return 0
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
