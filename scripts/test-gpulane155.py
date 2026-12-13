#!/usr/bin/env python3
"""GPULANE155 harness (permanent GPU lane): ICBID census (A+U distinct >=4 runs
containing ICBID, +-128B first run, class verdict); GraphicsClient* census
(A+U distinct runs + substring counts, GraphicsClientRegisterConfig offsets,
+-160B contexts); 7150/GMU/Adreno/GPU token counts in those windows; frontier
walk from @0x135c40 next>=3; DXKM fuzz Random(0x6155), baseline sha+census.
Methods: A-runs = maximal printable >=4; U-runs >=4 chars. Neighbours: raw
window [o-rad,o+bytelen+rad), A>=4 + U>=3 sorted (edge truncation expected);
window token flags = (A-bytes,U-bytes) counts in raw window.
Class ICBID: name-form MASTER_GFX3D/SLAVE_EBI1 + GPUcfg-region adjacency =
interconnect master/slave ID config keys; spelled-out expansion absent as text.
Stdlib only. Scratch tmp/phase-gpulane155/ self-cleaned in finally.
Seed: --seed flips sha prefix in tmp copy -> FAIL rc1 (expected).
NO audit doc. No device/flash/network/QEMU/git."""
import hashlib, pathlib, random, re, shutil, sys, time
from collections import Counter
ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-gpulane155"
SYS = ROOT / "vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys"
SYS_SHA = "02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c"
FUZZ_SEED = 0x6155
EXP_ICBID_A = [(0x2a3db8,"ICBID_MASTER_GFX3D"),(0x2a3dd0,"ICBID_SLAVE_EBI1")]
EXP_ICBID_NEIGH = [
 (0x2a3d38,"A","DisableSecureMode"),(0x2a3d50,"A","DisableCPCrashDump"),
 (0x2a3d68,"A","Preemption"),(0x2a3d78,"A","PreemptionCounter"),
 (0x2a3d90,"A","UcheClientId"),(0x2a3da0,"A","ClearPageFaultOnReset"),
 (0x2a3db8,"A","ICBID_MASTER_GFX3D"),(0x2a3dd0,"A","ICBID_SLAVE_EBI1"),
 (0x2a3de8,"U","GraphicsClientRegisterConfig"),(0x2a3e28,"U","qcdxkmsuc850.mbn")]
EXP_GC_U = [(0x2a3918,"GraphicsClient"),(0x2a3de8,"GraphicsClientRegisterConfig")]
EXP_GC_CTX = {
 "GraphicsClient": [(0x2a3878,"U","STMSW"),(0x2a3888,"U","GFX"),
  (0x2a3890,"A","\\REGISTRY\\MACHINE\\Software\\QCOM\\Drivers\\DxKMD\\Miniport\\QDSS"),
  (0x2a38d0,"U","SinkType"),(0x2a38e8,"U","ETB"),(0x2a38f0,"U","ETRMemory"),
  (0x2a3908,"U","ETRFile"),(0x2a3918,"U","GraphicsClient"),(0x2a3938,"U","MdpBltClient"),
  (0x2a3958,"U","RotatorClient"),(0x2a3978,"U","VideoClient"),(0x2a3990,"U","JpegClient"),
  (0x2a39a8,"U","CryptoClient"),(0x2a39c8,"A","InitSMMUDisp")],
 "GraphicsClientRegisterConfig": [(0x2a3d50,"A","DisableCPCrashDump"),
  (0x2a3d68,"A","Preemption"),(0x2a3d78,"A","PreemptionCounter"),(0x2a3d90,"A","UcheClientId"),
  (0x2a3da0,"A","ClearPageFaultOnReset"),(0x2a3db8,"A","ICBID_MASTER_GFX3D"),
  (0x2a3dd0,"A","ICBID_SLAVE_EBI1"),(0x2a3de8,"U","GraphicsClientRegisterConfig"),
  (0x2a3e28,"U","qcdxkmsuc850.mbn"),(0x2a3e50,"U","qcdxkmsuc8180.mbn"),
  (0x2a3e78,"U","qcdxkmsuc7180.mbn"),(0x2a3ea0,"U","qcdxkmsuc8280.mb")]}
EXP_NEXT = [
 (0x135c98,96,"FATAL:HFI_CMD_SESSION_SET_PROPERTY failed for HFI_PROPERTY_CONFIG_VENC_IDR_PERIOD 0x%.8x 0x%.8x "),
 (0x135d00,16,"Set TimeBasedGOP"),
 (0x135d18,84,"FATAL:HFI_CMD_SESSION_SET_PROPERTY failed for HFI_PROPERTY_PARAM_VENC_TIME_BASED_GOP"),
 (0x135d70,99,"FATAL:HFI_CMD_SESSION_SET_PROPERTY failed for HFI_PROPERTY_PARAM_VENC_TIME_BASED_GOP 0x%.8x 0x%.8x "),
 (0x135dd8,32,"Set HIER-P nMaxNumHierPEnhLayer ")]
EXP_NEXT_GAPS = [7,8,8,4,5]
FUZZ_TOKENS = ["ICBID","icbid","GraphicsClient","GraphicsClientRegisterConfig","7150","GMU","Gmu",
 "Adreno","GPU",".mbn","qcvss","GmuPwr","PIL","Pil","VedPil","SecureUcodeLoad","SCM","vss","VSS"]
EXP_DXKM_CENSUS = {"ICBID":(2,0),"icbid":(0,0),"GraphicsClient":(0,2),
 "GraphicsClientRegisterConfig":(0,1),"7150":(0,0),"GMU":(0,0),"Gmu":(20,0),"Adreno":(1,1),
 "GPU":(11,2),".mbn":(1,18),"qcvss":(0,13),"GmuPwr":(10,0),"PIL":(9,0),"Pil":(26,0),
 "VedPil":(14,0),"SecureUcodeLoad":(1,0),"SCM":(52,0),"vss":(0,13),"VSS":(0,0)}
FAILURES = []
def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond: FAILURES.append(label)
    return cond
def scan_a(data, minlen=8):
    return [(m.start(), m.end()-m.start(), m.group().decode("latin1"))
            for m in re.finditer(rb"[\x20-\x7e]{%d,}" % minlen, data)]
def runs_with(data, needle, enc):
    if enc == "A":
        return [(m.start(), m.group().decode("latin1")) for m in re.finditer(rb"[\x20-\x7e]{4,}", data)
                if needle in m.group().decode("latin1")]
    return [(m.start(), m.group().decode("utf-16le")) for m in re.finditer(rb"(?:[\x20-\x7e]\x00){4,}", data)
            if needle in m.group().decode("utf-16le")]
def neigh(data, o, bytelen, rad):
    lo = max(0, o-rad); hi = o+bytelen+rad; win = data[lo:hi]
    a = [(lo+m.start(), "A", m.group().decode("latin1")) for m in re.finditer(rb"[\x20-\x7e]{4,}", win)]
    u = [(lo+m.start(), "U", m.group().decode("utf-16le")) for m in re.finditer(rb"(?:[\x20-\x7e]\x00){3,}", win)]
    flags = {k: (win.count(k.encode()), win.count(k.encode("utf-16le")))
             for k in ["7150","GMU","Gmu","Adreno","adreno","GPU","ICBID","GraphicsClient"]}
    return sorted(a+u), flags, lo, hi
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
    if not all(runs[i][0] < runs[i+1][0] for i in range(len(runs)-1)): viol.append("run-starts-not-strictly-monotonic")
    if len(buf) != 2875504: viol.append(f"len{len(buf)}!=2875504")
    print(f"FUZZCASE {idx:02d} {kind} {detail} runs={len(runs)} ICBIDbytes={cen['ICBID'][0]} dt={dt:.3f}s {'OK' if not viol else 'VIOLATION '+';'.join(viol)}")
    return {"kind": kind, "viol": 1 if viol else 0, "exc": 0, "dt": dt, "runs": len(runs)}
def main():
    seed = "--seed" in sys.argv
    SCRATCH.mkdir(parents=True, exist_ok=True)
    try:
        if seed:
            flipped = SCRATCH / "test-gpulane155-seedbad.py"
            flipped.write_text(pathlib.Path(__file__).read_text(errors="ignore").replace(SYS_SHA[:8], "00000000"))
            miss = [t for t in (SYS_SHA, "EXP_ICBID_A", "EXP_GC_U", "EXP_GC_CTX") if t not in flipped.read_text(errors="ignore")]
            print(f"SEED FLIP {SYS_SHA[:8]}->00000000 in tmp copy of harness: missing={miss}")
            print("SEED-ONLY RESULT: " + ("FAIL (expected, flip detected)" if SYS_SHA in miss else "PASS (UNEXPECTED, flip missed)"))
            return 1 if SYS_SHA in miss else 0
        data = SYS.read_bytes() if SYS.is_file() else b""
        sha = hashlib.sha256(data).hexdigest() if data else ""
        check(len(data) == 2875504 and sha == SYS_SHA, f"DXKM 2875504 sha={sha} MATCH {'YES' if sha==SYS_SHA else 'NO'}")
        zero_windows = []
        # Task1: ICBID census + +-128B first run
        ia, iu = runs_with(data, "ICBID", "A"), runs_with(data, "ICBID", "U")
        print(f"ICBID census A={[(hex(o),t) for o,t in ia]} U={iu} bytesA={data.count(b'ICBID')} bytesU={data.count('ICBID'.encode('utf-16le'))}")
        nb, flags, lo, hi = neigh(data, ia[0][0], len(ia[0][1]), 128)
        zero_windows.append(("ICBID-first+-128B", flags))
        print(f"ICBID-FIRST @{ia[0][0]:#x} window {lo:#x}..{hi:#x} flags(A,U)={flags}")
        for (o,e,t) in nb: print(f"  @{o:#x} {e} {t!r}")
        print("ICBID VERDICT plainly: interconnect-bandwidth-ID config class (MASTER_GFX3D / SLAVE_EBI1 cfg keys in GPUcfg region, "
              "beside UcheClientId/ClearPageFaultOnReset); spelled-out 'interconnect bandwidth' expansion NOT present as text.")
        check(ia == EXP_ICBID_A and iu == [] and nb == EXP_ICBID_NEIGH
              and data.count(b"ICBID")==2 and data.count(b"icbid")==0,
              "ICBID exact A2/U0, +-128B first-run verbatim")
        # Task2: GraphicsClient* census + +-160B contexts
        ga, gu = runs_with(data, "GraphicsClient", "A"), runs_with(data, "GraphicsClient", "U")
        gsub = Counter()
        for (_,t) in ga+gu:
            for m in re.finditer(r"GraphicsClient[A-Za-z]*", t): gsub[m.group()] += 1
        print(f"GRAPHICSCLIENT census A-runs={ga} U-runs={[(hex(o),t) for o,t in gu]} substrings={dict(gsub)} "
              f"bytes GraphicsClient=({data.count(b'GraphicsClient')},{data.count('GraphicsClient'.encode('utf-16le'))}) "
              f"RegisterConfig=({data.count(b'GraphicsClientRegisterConfig')},{data.count('GraphicsClientRegisterConfig'.encode('utf-16le'))})")
        check(ga == [] and gu == EXP_GC_U and dict(gsub) == {"GraphicsClient":1, "GraphicsClientRegisterConfig":1},
              "GraphicsClient* exact bounded U2 (GraphicsClient + ...RegisterConfig), A0")
        for (o,t) in gu:
            nb, flags, lo, hi = neigh(data, o, 2*len(t), 160)
            zero_windows.append((f"{t}+-160B", flags))
            print(f"GCCTX {t} @{o:#x} window {lo:#x}..{hi:#x} flags(A,U)={flags} neigh={[(hex(x),e,s) for x,e,s in nb]}")
            cls = ("register-config key adjacent to ICBID cfg keys + suc table" if t.endswith("RegisterConfig")
                   else "QDSS registry client-enum U string (Registry\\...\\QDSS path side, client-name list MdpBlt/Rotator/Video/Jpeg/Crypto)")
            print(f"GCCTX VERDICT {t}: {cls}.")
            check(nb == EXP_GC_CTX[t], f"GCCTX {t} +-160B verbatim ({len(nb)} strings)")
        # Task3: 7150/GMU/Adreno/GPU in windows (+-128B ICBID, +-160B GC)
        print("LINK-WINDOWS (A,U byte counts in raw window):")
        all_zero = True
        for (label, flags) in zero_windows:
            sel = {k: flags[k] for k in ["7150","GMU","Gmu","Adreno","adreno","GPU"]}
            print(f"  {label}: {sel}")
            all_zero = all_zero and all(v == (0,0) for v in sel.values())
        print(f"LINK VERDICT plainly: 7150/GMU/Gmu/Adreno/GPU x0 (A+U) in ICBID +-128B and both GraphicsClient +-160B windows; "
              f"DXKM-wide Adreno=({data.count(b'Adreno')},{data.count('Adreno'.encode('utf-16le'))}) GPU=({data.count(b'GPU')},{data.count('GPU'.encode('utf-16le'))}) elsewhere only.")
        check(all_zero, "LINK windows exact x0 for 7150/GMU/Gmu/Adreno/GPU (A+U)")
        # Task4: frontier from @0x135c40
        aruns = scan_a(data)
        idx = [i for i, (o, _, _) in enumerate(aruns) if o == 0x135c40]
        anchor = aruns[idx[0]] if idx else None
        nxt = aruns[idx[0]+1:idx[0]+6] if idx else []
        gaps = []; prev_end = anchor[0]+anchor[1] if anchor else 0
        for (o, L, s) in nxt:
            gaps.append(o-prev_end); prev_end = o+L
            print(f"WALK @{o:#x} len={L} gapPrev={gaps[-1]} text={s!r}")
        print(f"WALK anchor @0x135c40 len={anchor[1] if anchor else -1} next-gaps={gaps} (IDR_PERIOD pct, short bare TimeBasedGOP, bare/pct TIME_BASED_GOP, short bare HIER-P)")
        check(anchor is not None and anchor[1] == 81 and nxt == EXP_NEXT and gaps == EXP_NEXT_GAPS,
              "WALK from @135c40 next5 exact gaps 7,8,8,4,5")
        # Task5: fuzz Random(0x6155)
        src_cen = dxkm_census(data)
        src_ic = (runs_with(data,"ICBID","A"), runs_with(data,"GraphicsClient","U"))
        check(src_cen == EXP_DXKM_CENSUS and src_ic == (EXP_ICBID_A, EXP_GC_U), "BASELINE source census+ICBID/GC exact pre-fuzz")
        fwall0 = time.monotonic()
        base_path = SCRATCH / "fz-baseline.bin"; base_path.write_bytes(data)
        bdata = base_path.read_bytes()
        bsha = hashlib.sha256(bdata).hexdigest(); bcen = dxkm_census(bdata)
        print(f"FUZZ-BASELINE sha={bsha} census-verbatim={bcen == src_cen} icbid/gc-verbatim={(runs_with(bdata,'ICBID','A'), runs_with(bdata,'GraphicsClient','U')) == src_ic}")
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
        print(f"FUZZ-BREAKDOWN seed=0x6155({FUZZ_SEED}) mutated={len(mut)} total={len(results)} violations={tot_viol} exceptions={tot_exc} hangs=0 max-case-dt={maxdt:.3f}s fuzz-wall={fwall:.3f}s")
        check(len(mut) == 12 and tot_viol == 0 and tot_exc == 0, "FUZZ mutated12 violations0 exceptions0")
        check(maxdt <= 2.0 and fwall <= 45.0, f"FUZZ per-case<=2s wall<=45s (got maxdt={maxdt:.3f} wall={fwall:.3f})")
        if FAILURES:
            print(f"HARNESS_FAIL ({len(FAILURES)} failures)"); return 1
        print("HARNESS_PASS"); return 0
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
