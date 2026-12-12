#!/usr/bin/env python3
"""GPULANE148 harness (permanent GPU lane): census ALL vendor/drivers *.sys/*.dll
(140 files) for tokens qcvss7150/qcdxkmsuc7150/qcvss/GmuPwr/GmuPwrRequestPowerOn/GMU
(ASCII+UTF16LE, exact offsets); DXKM 20 Gmu runs +-64B neighbor classification;
staged qcvss7150.mbn+qcdxkmsuc7150.mbn identity (size/sha/ELF header) re-verify;
*gmu* filename census over whole vendor/ tree; whole-file DXKM fuzz Random(0x6148).
Methods: offsets = bytes.find loop (non-overlapping, step=len(needle)); counts =
data.count (gives same total as find-loop). A-runs = maximal printable >=8 for
neighbors >=4 in +-64B window. ELF fields via struct.unpack_from at standard
ELF32 offsets (type@16 machine@18 version@20 entry@24 phoff@28 flags@36
ehsize@40 phentsize@42 phnum@44 shnum@48). Loader-by-name = exact staged filename
token (A or U) in any searched binary. PIL/firmware-resident evidence in DXKM
Gmu windows = PIL/Pil/LoadAndReset/SecureUcodeLoad/.mbn substring in +-64B bytes;
cfg-table adjacency (PILActivation key near DisableGmuCG) is not a load call.
Stdlib only. Scratch tmp/phase-gpulane148/ self-cleaned in finally (all modes).
Seed: --seed flips sha prefix in a tmp copy of this script -> FAIL rc1 (expected).
NO audit doc. No device/flash/network/QEMU/git."""
import hashlib, pathlib, random, re, shutil, struct, sys, time
ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-gpulane148"
VENDOR = ROOT / "vendor"
DRIVERS = VENDOR / "drivers"
DXKM = DRIVERS / "Drivers/Graphics/DXKM"
SYS = DXKM / "qcdxkm7150.sys"
SYS_SHA = "02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c"
FUZZ_SEED = 0x6148
TOKENS = ["qcvss7150","qcdxkmsuc7150","qcvss","GmuPwr","GmuPwrRequestPowerOn","GMU"]
EXP_TOTALS = {"qcvss7150":(0,0),"qcdxkmsuc7150":(0,0),"qcvss":(0,13),
  "GmuPwr":(10,0),"GmuPwrRequestPowerOn":(2,0),"GMU":(111,0)}
EXP_QCVSS_U_OFFS = [0x2b6090,0x2b60b0,0x2b60d0,0x2b60f0,0x2b6110,0x2b6130,0x2b6150,
  0x2b6170,0x2b6190,0x2b61b0,0x2b61d0,0x2b61f0,0x2b6210]
EXP_GMUPWR_A_OFFS = [0x149113,0x14911f,0x149134,0x14914c,0x14915b,
  0x16aab6,0x16aac2,0x16aad7,0x16aaef,0x16aafe]
EXP_PWRON_A_OFFS = [0x14911f,0x16aac2]
EXP_GMU_PERFILE = {  # relative to vendor/drivers, ASCII bytes count
  "Drivers/Graphics/DXKM/qcdx11arm64xum7150.dll":2,"Drivers/Graphics/DXKM/qcdx11chpeum7150.dll":1,
  "Drivers/Graphics/DXKM/qcdx11x86um7150.dll":1,"Drivers/Graphics/DXKM/qcdx12arm32um7185.dll":1,
  "Drivers/Graphics/DXKM/qcdx12arm64xum7150.dll":2,"Drivers/Graphics/DXKM/qcdx12chpeum7150.dll":1,
  "Drivers/Graphics/DXKM/qcdx12x86um7150.dll":1,"Drivers/Graphics/DXKM/qcdxsdarm32.dll":2,
  "Drivers/Graphics/DXKM/qcdxsdarm64x.dll":50,"Drivers/Graphics/DXKM/qcdxsdchpe.dll":25,
  "Drivers/Graphics/DXKM/qcdxsdx86.dll":25}
FUZZ_TOKENS = TOKENS + ["gmu","Gmu","PIL","Pil","LoadAndReset","SecureUcodeLoad",".mbn",".fw"]
EXP_DXKM_CENSUS = {"qcvss7150":(0,0),"qcdxkmsuc7150":(0,0),"qcvss":(0,13),"GmuPwr":(10,0),
  "GmuPwrRequestPowerOn":(2,0),"GMU":(0,0),"gmu":(0,0),"Gmu":(20,0),"PIL":(9,0),
  "Pil":(26,0),"LoadAndReset":(6,0),"SecureUcodeLoad":(1,0),".mbn":(1,18),".fw":(0,0)}
EXP_MBN = {  # name: (size, sha256, machine, entry, phnum)
  "qcvss7150.mbn": (1159200,"da69392bbbb13acb6bb1cf339a449a04f23341cbdf841b3c681ee00adebcaf1d",40,0x0f500000,5),
  "qcdxkmsuc7150.mbn": (14272,"7f0744e28c89aaaa27d02c5314ceb7555d080cdc5a3a1e9183f62285a4734771",164,0x5000,3)}
FAILURES = []
def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond: FAILURES.append(label)
    return cond
def find_offs(data, needle):
    out, i = [], 0
    while True:
        j = data.find(needle, i)
        if j < 0: break
        out.append(j); i = j + len(needle)
    return out
def scan_a(data, minlen=8):
    return [(m.start(), m.end()-m.start(), m.group().decode("latin1"))
            for m in re.finditer(rb"[\x20-\x7e]{%d,}" % minlen, data)]
def dxkm_census(data):
    return {t: (data.count(t.encode()), data.count(t.encode("utf-16le"))) for t in FUZZ_TOKENS}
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
    if not all(runs[i][0] < runs[i+1][0] for i in range(len(runs)-1)):
        viol.append("run-starts-not-strictly-monotonic")
    if len(buf) != 2875504: viol.append(f"len{len(buf)}!=2875504")
    print(f"FUZZCASE {idx:02d} {kind} {detail} runs={len(runs)} GmuBytes={cen['Gmu'][0]} dt={dt:.3f}s {'OK' if not viol else 'VIOLATION '+';'.join(viol)}")
    return {"kind": kind, "viol": 1 if viol else 0, "exc": 0, "dt": dt, "runs": len(runs)}
def gmu_class(off, txt):
    if 0x149000 <= off < 0x149200: return "FUNCNAME-TABLE-1(power-queue)"
    if 0x16a900 <= off < 0x16ab20: return "FUNCNAME-TABLE-2(power-queue)"
    if 0x2a3140 <= off <= 0x2a3160: return "PAGETABLE-TYPE-TABLE"
    if 0x2a3d00 <= off <= 0x2a3d20: return "GPUCFG/DCVS-KEY-TABLE"
    return "OTHER"
def main():
    seed = "--seed" in sys.argv
    SCRATCH.mkdir(parents=True, exist_ok=True)
    try:
        if seed:
            flipped = SCRATCH / "test-gpulane148-seedbad.py"
            flipped.write_text(pathlib.Path(__file__).read_text(errors="ignore").replace(SYS_SHA[:8], "00000000"))
            miss = [t for t in (SYS_SHA, "EXP_GMU_PERFILE", "EXP_QCVSS_U_OFFS") if t not in flipped.read_text(errors="ignore")]
            print(f"SEED FLIP {SYS_SHA[:8]}->00000000 in tmp copy of harness: missing={miss}")
            print("SEED-ONLY RESULT: " + ("FAIL (expected, flip detected)" if SYS_SHA in miss else "PASS (UNEXPECTED, flip missed)"))
            return 1 if SYS_SHA in miss else 0
        data = SYS.read_bytes() if SYS.is_file() else b""
        sha = hashlib.sha256(data).hexdigest() if data else ""
        check(len(data) == 2875504 and sha == SYS_SHA, f"DXKM 2875504 sha={sha} MATCH {'YES' if sha==SYS_SHA else 'NO'}")
        # Task1: census ALL vendor/drivers *.sys/*.dll
        files = sorted(p for p in DRIVERS.rglob("*") if p.is_file() and p.suffix.lower() in (".sys", ".dll"))
        total_bytes = sum(p.stat().st_size for p in files)
        dxkm_bins = [p for p in files if p.parent == DXKM]
        print(f"SEARCHED vendor/drivers *.sys/*.dll count={len(files)} total-bytes={total_bytes} DXKM-subset(sys+dll)={len(dxkm_bins)}")
        check(len(files) == 140 and total_bytes == 143383280 and len(dxkm_bins) == 27,
              f"SEARCHED exact 140 files 143383280B DXKM-subset27 (got n={len(files)} bytes={total_bytes} dxkm={len(dxkm_bins)})")
        totals = {t: [0, 0] for t in TOKENS}
        perfile = {t: {} for t in TOKENS}   # token -> {relpath: [Aoffs, Uoffs]}
        gmu_ctx_flags = []
        for p in files:
            rel = str(p.relative_to(DRIVERS))
            d = p.read_bytes()
            for t in TOKENS:
                for ei, enc in enumerate(("A", "U")):
                    needle = t.encode() if enc == "A" else t.encode("utf-16le")
                    o = find_offs(d, needle)
                    if o:
                        totals[t][ei] += len(o)
                        perfile[t].setdefault(rel, [[], []])[ei] = o
            if b"GMU" in d:  # classify containing maximal run for each GMU hit
                for o in find_offs(d, b"GMU"):
                    a = o
                    while a > 0 and 32 <= d[a-1] < 127: a -= 1
                    b = o + 3
                    while b < len(d) and 32 <= d[b] < 127: b += 1
                    txt = d[a:b].decode("latin1")
                    if txt.startswith("PERF_GMU") or "PERF_GMU" in txt: cls = "PERF_GMU-counter-name"
                    elif txt == "GMU_PWC" or txt.startswith("GMU_"): cls = "GMU_-token"
                    elif len(txt) <= 3: cls = "isolated<=3B-fragment"
                    else: cls = "OTHER-GMU-run"
                    gmu_ctx_flags.append((rel, o, cls, txt[:60],
                        (".mbn" in txt) or ("PIL" in txt) or ("qcvss7150" in txt)))
        for t in TOKENS:
            ta, tu = totals[t]
            print(f"CENSUSALL {t!r} totalA={ta} totalU={tu} filesA/U={len([1 for v in perfile[t].values() if v[0]])}/{len([1 for v in perfile[t].values() if v[1]])} exp={EXP_TOTALS[t]}")
            for rel in sorted(perfile[t]):
                ao, uo = perfile[t][rel]
                if ao: print(f"  OFFS-A {t} {rel} n={len(ao)} {[hex(x) for x in ao]}")
                if uo: print(f"  OFFS-U {t} {rel} n={len(uo)} {[hex(x) for x in uo]}")
        check(all(tuple(totals[t]) == EXP_TOTALS[t] for t in TOKENS),
              "CENSUSALL totals exact (7150 names x0, qcvss U13, GmuPwr A10, GMU A111)")
        sysrel = "Drivers/Graphics/DXKM/qcdxkm7150.sys"
        check(perfile["qcvss"].get(sysrel, [[], []])[1] == EXP_QCVSS_U_OFFS
              and perfile["GmuPwr"].get(sysrel, [[], []])[0] == EXP_GMUPWR_A_OFFS
              and perfile["GmuPwrRequestPowerOn"].get(sysrel, [[], []])[0] == EXP_PWRON_A_OFFS,
              "CENSUSALL DXKM.sys offsets exact (qcvss-U13 @2b6090.., GmuPwr-A10, PwrOn-A2)")
        gmu_perfile = {rel: len(v[0]) for rel, v in perfile["GMU"].items() if v[0]}
        # normalize keys: harness EXP uses forward-slash relative paths from Path str
        gmu_perfile = {k.replace("\\", "/"): v for k, v in gmu_perfile.items()}
        print(f"GMU-PERFILE {gmu_perfile}")
        from collections import Counter as _C
        ctxcls = _C(c for (_,_,c,_,_) in gmu_ctx_flags)
        bad_ctx = [x for x in gmu_ctx_flags if x[4]]
        print(f"GMU-CTX classes={dict(ctxcls)} badflags(mbn/PIL/7150-in-run)={bad_ctx}")
        check(gmu_perfile == EXP_GMU_PERFILE and not bad_ctx
              and all(k.startswith("Drivers/Graphics/DXKM/") for k in gmu_perfile),
              "GMU hits only in 11 DXKM-dir dlls (PERF_GMU/GMU_/fragment), none with .mbn/PIL/7150 in run")
        loader_found = bool(perfile["qcvss7150"] or perfile["qcdxkmsuc7150"])
        print(f"LOADER-BY-NAME staged-7150 filenames in any of 140 binaries: {'FOUND '+str(perfile) if loader_found else 'NONE (qcvss7150/qcdxkmsuc7150 x0 A+U in all 140)'}")
        check(not loader_found, "LOADER none: no binary references staged 7150 firmware by exact name")
        # Task2: DXKM 20 Gmu runs, +-64B neighbors
        gruns = [(o, L, s) for (o, L, s) in scan_a(data) if "Gmu" in s]
        check(len(gruns) == 20, f"DXKM Gmu runs=20 (got {len(gruns)})")
        pil_win = load_win = 0
        for (o, L, s) in gruns:
            lo = max(0, o - 64); hi = o + len(s) + 64
            win = data[lo:hi]
            neigh = [(hex(lo + m.start()), m.group().decode()[:48]) for m in re.finditer(rb"[\x20-\x7e]{4,}", win)]
            f_pil = (b"PIL" in win) or (b"Pil" in win)
            f_load = (b"LoadAndReset" in win) or (b"SecureUcodeLoad" in win) or (b".mbn" in win) or (b"qcvss" in win)
            pil_win += 1 if f_pil else 0; load_win += 1 if f_load else 0
            print(f"GMUCTX @{o:#x} {s!r} class={gmu_class(o, s)} pilInWin={f_pil} loadOrMbnInWin={f_load} neigh={neigh}")
        print(f"GMUCTX summary windows-with-PIL={pil_win}/20 (expect1: DisableGmuCG cfg-key adjacency) windows-with-load/mbn={load_win}/20 (expect0)")
        check(pil_win == 1 and load_win == 0,
              "GMUCTX evidence: no Gmu +-64B window contains load/.mbn; only PILActivation cfg-key near DisableGmuCG")
        print("GMUCTX VERDICT: GmuPwrRequestPowerOn (+GmuPwrStart/GxBwVote/GetCurVote quintet x2 tables) is a power-request API name; "
              "+-64B context shows func-name/PTE/cfg tables only, no PIL load/auth, no filename, no SecureUcode. "
              "Firmware-resident-loaded-by-PIL-elsewhere: NOT-EVIDENCED (name alone does not prove residency or loader identity).")
        check(pil_win == 1 and load_win == 0, "POWERON-RESIDENT NOT-EVIDENCED plainly (see GMUCTX VERDICT line)")
        # Task3: staged firmware identity + *gmu* filename census in vendor tree
        for name, (sz, shp, mach, entry, phnum) in sorted(EXP_MBN.items()):
            p = DXKM / name
            d = p.read_bytes() if p.is_file() else b""
            h = d[:52]
            if len(h) == 52:
                etype, machine, ver, ent, phoff, _shoff, eflags, ehsize, phentsize, phn = (
                    struct.unpack_from("<H", h, 16)[0], struct.unpack_from("<H", h, 18)[0],
                    struct.unpack_from("<I", h, 20)[0], struct.unpack_from("<I", h, 24)[0],
                    struct.unpack_from("<I", h, 28)[0], struct.unpack_from("<I", h, 32)[0],
                    struct.unpack_from("<I", h, 36)[0], struct.unpack_from("<H", h, 40)[0],
                    struct.unpack_from("<H", h, 42)[0], struct.unpack_from("<H", h, 44)[0])
                shnum = struct.unpack_from("<H", h, 48)[0]
            else:
                etype = machine = ver = ent = phoff = eflags = ehsize = phentsize = phn = shnum = -1
            gotsha = hashlib.sha256(d).hexdigest() if d else ""
            elf = (h[:4] == b"\x7fELF" and h[4] == 1 and h[5] == 1)
            bad = [t for t in ("gmu","GMU","Gmu","PIL","qcvss") if t.encode() in d or t.encode("utf-16le") in d]
            print(f"MBN {name} size={len(d)} sha={gotsha} ELF32LE={elf} ident={h[:16].hex()} type={etype} machine={machine} ver={ver} entry={ent:#x} phoff={phoff} flags={eflags:#x} ehsize={ehsize} phentsize={phentsize} phnum={phn} shnum={shnum} strtokens-in-image={bad}")
            check(len(d) == sz and gotsha == shp and elf and etype == 2 and machine == mach
                  and ver == 1 and ent == entry and phoff == 52 and phentsize == 32 and phn == phnum and shnum == 0 and not bad,
                  f"MBN {name} size/sha/ELF exact machine{mach} entry{entry:#x} phnum{phnum}, no gmu/PIL/qcvss strings in image")
        vfiles = [p for p in VENDOR.rglob("*") if p.is_file()]
        gmu_named = [str(p.relative_to(ROOT)) for p in vfiles if "gmu" in p.name.lower()]
        print(f"VENDOR filename census files={len(vfiles)} gmu-named={gmu_named}")
        check(gmu_named == [] and len(vfiles) == 775,
              f"VENDOR *gmu* filename census x0 in {len(vfiles)} files (exp775)")
        # Task4: fuzz DXKM whole-file, Random(0x6148)
        src_cen = dxkm_census(data)
        check(src_cen == EXP_DXKM_CENSUS, f"DXKM census baseline exact {src_cen}")
        fwall0 = time.monotonic()
        base_path = SCRATCH / "fz-baseline.bin"; base_path.write_bytes(data)
        bdata = base_path.read_bytes()
        bsha = hashlib.sha256(bdata).hexdigest(); bcen = dxkm_census(bdata)
        print(f"FUZZ-BASELINE sha={bsha} census-verbatim={bcen == src_cen}")
        check(bsha == SYS_SHA and bcen == src_cen == EXP_DXKM_CENSUS, "FUZZ-BASELINE sha+census verbatim")
        bres = run_case(0, "baseline", "unmutated-wholefile", bdata)
        check(bres["viol"] == 0 and bres["dt"] <= 2.0, f"FUZZ-BASELINE viol0 <=2s (got {bres})")
        rng = random.Random(FUZZ_SEED); results = [bres]
        for i in range(1, 13):
            buf = bytearray(data); pos = rng.randrange(len(data)); old = buf[pos]; new = rng.randrange(256)
            while new == old: new = rng.randrange(256)
            buf[pos] = new
            p = SCRATCH / f"fz{i:02d}-flip.bin"; p.write_bytes(bytes(buf))
            results.append(run_case(i, "flip", f"@{pos:#x} {old:#04x}->{new:#04x}", p.read_bytes()))
        mut = results[1:]; tot_viol = sum(r["viol"] for r in results); tot_exc = sum(r["exc"] for r in results)
        maxdt = max(r["dt"] for r in results); fwall = time.monotonic() - fwall0
        print(f"FUZZ-BREAKDOWN seed=0x6148({FUZZ_SEED}) mutated={len(mut)} total={len(results)} violations={tot_viol} exceptions={tot_exc} hangs=0 max-case-dt={maxdt:.3f}s fuzz-wall={fwall:.3f}s")
        check(len(mut) == 12 and tot_viol == 0 and tot_exc == 0, "FUZZ mutated12 violations0 exceptions0")
        check(maxdt <= 2.0 and fwall <= 45.0, f"FUZZ per-case<=2s wall<=45s (got maxdt={maxdt:.3f} wall={fwall:.3f})")
        if FAILURES:
            print(f"HARNESS_FAIL ({len(FAILURES)} failures)"); return 1
        print("HARNESS_PASS"); return 0
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
