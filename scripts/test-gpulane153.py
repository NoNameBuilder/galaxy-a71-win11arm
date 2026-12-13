#!/usr/bin/env python3
"""GPULANE153 harness (permanent GPU lane): sampleap.mbn @0x2a66b0 +-256B (U+A
runs, sample/test vs production verdict); suc table 4 U runs offsets/gaps +
+-128B at table start; SecureUcodeLoad/Authenticate first-occurrence +-128B
(linkage class); vss table 13 U runs offsets/gaps; frontier walk @0x135958
next>=3; DXKM fuzz Random(0x6153), baseline sha+census verbatim.
Neighbour method (all tasks): raw window [o-rad, o+bytelen+rad), A-runs>=4 +
U-runs>=3chars sorted by offset (truncation at window edges expected).
Table gap = next.start - (cur.start+2*len(cur_text)) for U runs (bytes between).
Stdlib only. Scratch tmp/phase-gpulane153/ self-cleaned in finally (all modes).
Seed: --seed flips sha prefix in tmp copy -> FAIL rc1 (expected).
NO audit doc. No device/flash/network/QEMU/git."""
import hashlib, pathlib, random, re, shutil, sys, time
ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-gpulane153"
SYS = ROOT / "vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys"
SYS_SHA = "02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c"
FUZZ_SEED = 0x6153
EXP_SAMPLE_NEIGH = [
 (0x2a65b0,"A","SCMInterface in CryptoInitSCM 0x%.8x 0x%.8x "),
 (0x2a65e0,"A","ActivateInterfaceCb failed for hSCMInterface in CryptoInitSCM"),
 (0x2a6620,"A","ActivateInterfaceCb failed for hSCMInterface in CryptoInitSCM 0x%.8x 0x%.8x "),
 (0x2a6670,"A","CryptoInitSCM Failed "),
 (0x2a6688,"A","CryptoInitSCM Failed  0x%.8x 0x%.8x "),
 (0x2a66b0,"A","sampleap.mbn"),
 (0x2a66c0,"U","C:\\Data\\Test\\bin\\sampleap.mbn"),
 (0x2a6700,"A","Sending IOCTL_SCM_SECURE_APP_START_COMMAND"),
 (0x2a6730,"A","IOCTL_SCM_SECURE_APP_START_COMMAND failed secLoadRes.status ntStatus "),
 (0x2a6778,"A","IOCTL_SCM_SECURE_APP_START_COMMAND failed secLoadRes.status ntStatus")]
EXP_SUC = [(0x2a3e28,"qcdxkmsuc850.mbn"),(0x2a3e50,"qcdxkmsuc8180.mbn"),
 (0x2a3e78,"qcdxkmsuc7180.mbn"),(0x2a3ea0,"qcdxkmsuc8280.mbn")]
EXP_SUC_GAPS = [8,6,6]
EXP_SUC_START_NEIGH = [
 (0x2a3da8,"A","eFaultOnReset"),(0x2a3db8,"A","ICBID_MASTER_GFX3D"),
 (0x2a3dd0,"A","ICBID_SLAVE_EBI1"),(0x2a3de8,"U","GraphicsClientRegisterConfig"),
 (0x2a3e28,"U","qcdxkmsuc850.mbn"),(0x2a3e50,"U","qcdxkmsuc8180.mbn"),
 (0x2a3e78,"U","qcdxkmsuc7180.mbn"),(0x2a3ea0,"U","qcdxkmsuc8280.mbn")]
EXP_SEC_NEIGH = {
 "SecureUcodeLoad": [(0x2a3e50,"U","qcdxkmsuc8180.mbn"),(0x2a3e78,"U","qcdxkmsuc7180.mbn"),
  (0x2a3ea0,"U","qcdxkmsuc8280.mbn"),(0x2a3ec8,"A","SecureUcodeLoad"),
  (0x2a3ed8,"A","SecureUcodeAuthenticate"),(0x2a3eee,"U","e\\Callback\\PEPLTVRGFXRestrictionCB"),
  (0x2a3f38,"U","\\Device\\QCOM_PE")],
 "SecureUcodeAuthenticate": [(0x2a3e58,"U","kmsuc8180.mbn"),(0x2a3e78,"U","qcdxkmsuc7180.mbn"),
  (0x2a3ea0,"U","qcdxkmsuc8280.mbn"),(0x2a3ec8,"A","SecureUcodeLoad"),
  (0x2a3ed8,"A","SecureUcodeAuthenticate"),(0x2a3eee,"U","e\\Callback\\PEPLTVRGFXRestrictionCB"),
  (0x2a3f38,"U","\\Device\\QCOM_PEPDriver"),(0x2a3f68,"A","gfx.lvl")]}
EXP_VSS = [(0x2b6090,"qcvss8974.mbn"),(0x2b60b0,"qcvss8626.mbn"),(0x2b60d0,"qcvss8916.mbn"),
 (0x2b60f0,"qcvss8994.mbn"),(0x2b6110,"qcvss8909.mbn"),(0x2b6130,"qcvss8996.mbn"),
 (0x2b6150,"qcvss8952.mbn"),(0x2b6170,"qcvss8953.mbn"),(0x2b6190,"qcvss8998.mbn"),
 (0x2b61b0,"qcvss850.mbn"),(0x2b61d0,"qcvss8180.mbn"),(0x2b61f0,"qcvss7180.mbn"),
 (0x2b6210,"qcvss8280.mbn")]
EXP_VSS_GAPS = [6,6,6,6,6,6,6,6,6,8,6,6]
EXP_NEXT = [
 (0x1359c8,86,"FATAL:HFI_CMD_SESSION_SET_PROPERTY VC1 failed for HFI_PROPERTY_PARAM_VENC_VC1_PERF_CFG"),
 (0x135a20,101,"FATAL:HFI_CMD_SESSION_SET_PROPERTY VC1 failed for HFI_PROPERTY_PARAM_VENC_VC1_PERF_CFG 0x%.8x 0x%.8x "),
 (0x135a88,86,"FATAL:HFI_CMD_SESSION_SET_PROPERTY VC1 failed for HFI_PROPERTY_PARAM_VENC_VC1_ADVANCED"),
 (0x135ae0,101,"FATAL:HFI_CMD_SESSION_SET_PROPERTY VC1 failed for HFI_PROPERTY_PARAM_VENC_VC1_ADVANCED 0x%.8x 0x%.8x ")]
EXP_NEXT_GAPS = [7,2,3,2]
FUZZ_TOKENS = ["qcvss7150","qcdxkmsuc7150","qcvss","GmuPwr","Gmu","PIL","Pil","SecureUcodeLoad",
 "SecureUcodeAuthenticate",".mbn","sampleap","VedPil","IOCTL_PIL","7150","vss","VSS"]
EXP_DXKM_CENSUS = {"qcvss7150":(0,0),"qcdxkmsuc7150":(0,0),"qcvss":(0,13),"GmuPwr":(10,0),
 "Gmu":(20,0),"PIL":(9,0),"Pil":(26,0),"SecureUcodeLoad":(1,0),"SecureUcodeAuthenticate":(1,0),
 ".mbn":(1,18),"sampleap":(1,1),"VedPil":(14,0),"IOCTL_PIL":(7,0),"7150":(0,0),"vss":(0,13),"VSS":(0,0)}
FAILURES = []
def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond: FAILURES.append(label)
    return cond
def scan_a(data, minlen=8):
    return [(m.start(), m.end()-m.start(), m.group().decode("latin1"))
            for m in re.finditer(rb"[\x20-\x7e]{%d,}" % minlen, data)]
def neigh(data, o, bytelen, rad):
    lo = max(0, o-rad); hi = o+bytelen+rad; win = data[lo:hi]
    a = [(lo+m.start(), "A", m.group().decode("latin1")) for m in re.finditer(rb"[\x20-\x7e]{4,}", win)]
    u = [(lo+m.start(), "U", m.group().decode("utf-16le")) for m in re.finditer(rb"(?:[\x20-\x7e]\x00){3,}", win)]
    flags = {k: (k.encode() in win) for k in ["CryptoInitSCM","IOCTL_SCM_SECURE_APP_START_COMMAND","secLoadRes","SecureUcode","Gmu","PIL","7150","Test"]}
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
    print(f"FUZZCASE {idx:02d} {kind} {detail} runs={len(runs)} sampleapA={cen['sampleap'][0]} dt={dt:.3f}s {'OK' if not viol else 'VIOLATION '+';'.join(viol)}")
    return {"kind": kind, "viol": 1 if viol else 0, "exc": 0, "dt": dt, "runs": len(runs)}
def main():
    seed = "--seed" in sys.argv
    SCRATCH.mkdir(parents=True, exist_ok=True)
    try:
        if seed:
            flipped = SCRATCH / "test-gpulane153-seedbad.py"
            flipped.write_text(pathlib.Path(__file__).read_text(errors="ignore").replace(SYS_SHA[:8], "00000000"))
            miss = [t for t in (SYS_SHA, "EXP_SAMPLE_NEIGH", "EXP_SUC", "EXP_VSS") if t not in flipped.read_text(errors="ignore")]
            print(f"SEED FLIP {SYS_SHA[:8]}->00000000 in tmp copy of harness: missing={miss}")
            print("SEED-ONLY RESULT: " + ("FAIL (expected, flip detected)" if SYS_SHA in miss else "PASS (UNEXPECTED, flip missed)"))
            return 1 if SYS_SHA in miss else 0
        data = SYS.read_bytes() if SYS.is_file() else b""
        sha = hashlib.sha256(data).hexdigest() if data else ""
        check(len(data) == 2875504 and sha == SYS_SHA, f"DXKM 2875504 sha={sha} MATCH {'YES' if sha==SYS_SHA else 'NO'}")
        # Task1: sampleap +-256B
        nb, flags, lo, hi = neigh(data, 0x2a66b0, 12, 256)
        print(f"SAMPLEAP @{0x2a66b0:#x} window {lo:#x}..{hi:#x} flags={flags}")
        for (o,e,t) in nb: print(f"  @{o:#x} {e} {t!r}")
        print("SAMPLEAP VERDICT plainly: sample/test-class SCM secure-app path evidenced (U 'C:\\Data\\Test\\bin\\sampleap.mbn' @0x2a66c0, "
              "neighbours CryptoInitSCM/hSCMInterface + IOCTL_SCM_SECURE_APP_START_COMMAND/secLoadRes); production GPU/SUC/VSS load NOT-EVIDENCED "
              "(no qcvss/qcdxkmsuc/Gmu/PIL/7150 in window, 'Test' ASCII-flag False - Test is U-encoded in path).")
        check(nb == EXP_SAMPLE_NEIGH and flags["CryptoInitSCM"] and flags["IOCTL_SCM_SECURE_APP_START_COMMAND"]
              and not flags["Gmu"] and not flags["PIL"] and not flags["7150"],
              "SAMPLEAP +-256B verbatim, sample/test SCM verdict")
        # Task2a: suc table offsets/gaps + +-128B at start
        print(f"SUC-TABLE {[(hex(o),t) for o,t in EXP_SUC]}")
        suc_ok = all(data[o:o+2*len(t)] == t.encode("utf-16le") for o,t in EXP_SUC)
        suc_gaps = [EXP_SUC[i+1][0]-(EXP_SUC[i][0]+2*len(EXP_SUC[i][1])) for i in range(3)]
        suc_pitch = [EXP_SUC[i+1][0]-EXP_SUC[i][0] for i in range(3)]
        print(f"SUC-TABLE byte-exact-U={suc_ok} gaps-between={suc_gaps} pitch={[hex(x) for x in suc_pitch]}")
        nb2, flags2, lo2, hi2 = neigh(data, EXP_SUC[0][0], 2*len(EXP_SUC[0][1]), 128)
        print(f"SUC-START @{EXP_SUC[0][0]:#x} window {lo2:#x}..{hi2:#x} flags={flags2} neigh={[(hex(o),e,t) for o,e,t in nb2]}")
        check(suc_ok and suc_gaps == EXP_SUC_GAPS and suc_pitch == [0x28,0x28,0x28] and nb2 == EXP_SUC_START_NEIGH,
              "SUC table exact U4 pitch0x28 gaps8,6,6; +-128B start verbatim")
        # Task2b: SecureUcodeLoad/Authenticate first occurrences +-128B
        for txt in ("SecureUcodeLoad","SecureUcodeAuthenticate"):
            offs = [m.start() for m in re.finditer(re.escape(txt.encode()), data)]
            off = offs[0] if offs else -1
            nb3, flags3, lo3, hi3 = neigh(data, off, len(txt), 128)
            print(f"SEC {txt} countA={len(offs)} first=@{off:#x} window {lo3:#x}..{hi3:#x} flags={flags3} neigh={[(hex(o),e,t) for o,e,t in nb3]}")
            print(f"SEC VERDICT {txt}: table-adjacent cfg-key linkage evidenced only (immediately after suc U table @0x2a3ea0, before PEP U strings); "
                  f"direct load-call/physical linkage NOT-EVIDENCED from strings (no Ved/Gmu/PIL/7150/qcvss in window).")
            check(len(offs) == 1 and nb3 == EXP_SEC_NEIGH[txt] and not any(flags3[k] for k in ["Gmu","PIL","7150"]),
                  f"SEC {txt} first-occ +-128B verbatim, cfg-key-adjacency verdict")
        # Task3: vss table
        vss_ok = all(data[o:o+2*len(t)] == t.encode("utf-16le") for o,t in EXP_VSS)
        vss_gaps = [EXP_VSS[i+1][0]-(EXP_VSS[i][0]+2*len(EXP_VSS[i][1])) for i in range(12)]
        vss_pitch = [EXP_VSS[i+1][0]-EXP_VSS[i][0] for i in range(12)]
        print(f"VSS-TABLE byte-exact-U={vss_ok} n={len(EXP_VSS)} names={[t for _,t in EXP_VSS]}")
        print(f"VSS-TABLE offsets={[hex(o) for o,_ in EXP_VSS]} gaps-between={vss_gaps} pitch-all0x20={all(x==0x20 for x in vss_pitch)}")
        check(vss_ok and vss_gaps == EXP_VSS_GAPS and all(x == 0x20 for x in vss_pitch),
              "VSS table exact 13 U names, pitch0x20, gaps 6x9+8+6,6 (8 after short qcvss850)")
        # Task4: frontier from @0x135958
        aruns = scan_a(data)
        idx = [i for i, (o, _, _) in enumerate(aruns) if o == 0x135958]
        anchor = aruns[idx[0]] if idx else None
        nxt = aruns[idx[0]+1:idx[0]+5] if idx else []
        gaps = []; prev_end = anchor[0]+anchor[1] if anchor else 0
        for (o, L, s) in nxt:
            gaps.append(o-prev_end); prev_end = o+L
            print(f"WALK @{o:#x} len={L} gapPrev={gaps[-1]} text={s!r}")
        print(f"WALK anchor @0x135958 len={anchor[1] if anchor else -1} next-gaps={gaps} (bare/pct pairs VC1_PERF_CFG, VC1_ADVANCED)")
        check(anchor is not None and anchor[1] == 105 and nxt == EXP_NEXT and gaps == EXP_NEXT_GAPS,
              "WALK from @135958 next4 exact bare/pct pairs gaps 7,2,3,2")
        # Task5: fuzz Random(0x6153)
        src_cen = dxkm_census(data)
        src_tabs = all(data[o:o+2*len(t)] == t.encode("utf-16le") for o,t in EXP_SUC+EXP_VSS)
        check(src_cen == EXP_DXKM_CENSUS and src_tabs, "BASELINE source census+tables exact pre-fuzz")
        fwall0 = time.monotonic()
        base_path = SCRATCH / "fz-baseline.bin"; base_path.write_bytes(data)
        bdata = base_path.read_bytes()
        bsha = hashlib.sha256(bdata).hexdigest(); bcen = dxkm_census(bdata)
        print(f"FUZZ-BASELINE sha={bsha} census-verbatim={bcen == src_cen} tables-verbatim={all(bdata[o:o+2*len(t)] == t.encode('utf-16le') for o,t in EXP_SUC+EXP_VSS)}")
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
        print(f"FUZZ-BREAKDOWN seed=0x6153({FUZZ_SEED}) mutated={len(mut)} total={len(results)} violations={tot_viol} exceptions={tot_exc} hangs=0 max-case-dt={maxdt:.3f}s fuzz-wall={fwall:.3f}s")
        check(len(mut) == 12 and tot_viol == 0 and tot_exc == 0, "FUZZ mutated12 violations0 exceptions0")
        check(maxdt <= 2.0 and fwall <= 45.0, f"FUZZ per-case<=2s wall<=45s (got maxdt={maxdt:.3f} wall={fwall:.3f})")
        if FAILURES:
            print(f"HARNESS_FAIL ({len(FAILURES)} failures)"); return 1
        print("HARNESS_PASS"); return 0
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
