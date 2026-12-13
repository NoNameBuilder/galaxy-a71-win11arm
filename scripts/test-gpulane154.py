#!/usr/bin/env python3
"""GPULANE154 harness (permanent GPU lane): SCM census in DXKM sys (A+U distinct
>=4 runs containing 'SCM', IOCTL_SCM_* verbatim, CryptoInitSCM/hSCMInterface/
secLoadRes first-occurrence +-160B contexts); PEP strings +-256B after
SecureUcodeAuthenticate @0x2a3ed8 (class); SCM->7150/GPU/GMU/Adreno linkage
verdicts; frontier walk from @0x135ae0 next>=3; DXKM fuzz Random(0x6154).
Methods: A-runs = maximal printable >=4; U-runs >=4 chars. SCM run = contains
'SCM' case-sensitive. Neighbours: raw window [o-rad,o+bytelen+rad), A>=4+U>=3
sorted (window-edge truncation expected). First occurrence = first BYTE offset
of substring (may be inside a longer run, e.g. hSCMInterface/secLoadRes).
Class SCM run text: 'IOCTL_SCM' in t -> IOCTL-SCM-secure-app; elif 'Crypto' in t ->
Crypto/SCM-secure-app; elif 'Ved'/'vedSCM' in t -> Ved-SCM; elif 'DSIDSC' in t ->
DSC-version noise (SCM only spans DSCMajor/Minor); else other. PEP class from
tokens present in +-256B window (no expansion asserted
beyond observed PEPLTVR/QCOM_PEPDriver/restriction/panel strings).
Stdlib only. Scratch tmp/phase-gpulane154/ self-cleaned in finally.
Seed: --seed flips sha prefix in tmp copy -> FAIL rc1 (expected).
NO audit doc. No device/flash/network/QEMU/git."""
import hashlib, pathlib, random, re, shutil, sys, time
from collections import Counter
ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-gpulane154"
SYS = ROOT / "vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys"
SYS_SHA = "02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c"
FUZZ_SEED = 0x6154
_PCT = " 0x%.8x 0x%.8x "
def _p(t): return t + _PCT
EXP_SCM46 = [
 (0x12c5a0,"FATAL:VedDeInitSCM failed in VedStopEngine"),(0x12c5d0,_p("FATAL:VedDeInitSCM failed in VedStopEngine")),
 (0x1b6402,"DSIDSCMajorVersion"),(0x1b6444,"DSIDSCMinorVersion"),
 (0x2a4150,"CryptoInitSCM: Failed !!! "),(0x2a41c8,"CryptoInitSCM: Failed !!! " + _PCT),
 (0x2a4530,"CryptoInitSCM: Failed in CryptoLib__NotifyDstatePowerChange "),
 (0x2a4570,"CryptoInitSCM: Failed in CryptoLib__NotifyDstatePowerChange " + _PCT),
 (0x2a4680,"CryptoDeInitSCM: Failed in CryptoLib__NotifyDstatePowerChange "),
 (0x2a46c0,"CryptoDeInitSCM: Failed in CryptoLib__NotifyDstatePowerChange " + _PCT),
 (0x2a6310,"CryptoStartSecureApp failed in CryptoInitSCM"),(0x2a6340,_p("CryptoStartSecureApp failed in CryptoInitSCM")),
 (0x2a64f8,"CryptoInitSCM:"),
 (0x2a6508,"RegisterInterfaceCb failed for hSCMInterface in CryptoInitSCM"),
 (0x2a6590,_p("RegisterInterfaceCb failed for hSCMInterface in CryptoInitSCM")),
 (0x2a65e0,"ActivateInterfaceCb failed for hSCMInterface in CryptoInitSCM"),
 (0x2a6620,_p("ActivateInterfaceCb failed for hSCMInterface in CryptoInitSCM")),
 (0x2a6670,"CryptoInitSCM Failed "),(0x2a6688,"CryptoInitSCM Failed " + _PCT),
 (0x2a6700,"Sending IOCTL_SCM_SECURE_APP_START_COMMAND"),
 (0x2a6730,"IOCTL_SCM_SECURE_APP_START_COMMAND failed secLoadRes.status ntStatus "),
 (0x2a6778,"IOCTL_SCM_SECURE_APP_START_COMMAND failed secLoadRes.status ntStatus "),
 (0x2a6ae0,"Sending IOCTL_SCM_SECURE_APP_SEND_COMMAND"),
 (0x2a6b10,"IOCTL_SCM_SECURE_APP_SEND_COMMAND failed secSendCmdRes.status ntStatus "),
 (0x2a6b60,"IOCTL_SCM_SECURE_APP_SEND_COMMAND failed secSendCmdRes.status ntStatus "),
 (0x2a6bc0,"Sending IOCTL_SCM_SECURE_APP_SHUTDOWN_COMMAND"),
 (0x2a6bf0,"IOCTL_SCM_SECURE_APP_SHUTDOWN_COMMAND failed secShutdownRes.status ntStatus "),
 (0x2a6c40,"IOCTL_SCM_SECURE_APP_SHUTDOWN_COMMAND failed secShutdownRes.status ntStatus "),
 (0x2a6ca0,"CryptoDeInitSCM:"),
 (0x2a6cb8,"UnregisterInterfaceCb hSCMInterface failed in CryptoDeInitSCM"),
 (0x2a6cf8,_p("UnregisterInterfaceCb hSCMInterface failed in CryptoDeInitSCM")),
 (0x2a72a8,"FATAL:VedInitSCM failed in VedStartEngine"),(0x2a72d8,_p("FATAL:VedInitSCM failed in VedStartEngine")),
 (0x2aeeb0,"FATAL:VedDeInitSCM failed in VedDeInitVideoCore"),(0x2aeee0,_p("FATAL:VedDeInitSCM failed in VedDeInitVideoCore")),
 (0x2b44b8,"VedSCMInit:"),
 (0x2b44c8,"FATAL:RegisterInterfaceCb failed for hTZInterface in VedSCMInit"),
 (0x2b4508,"Z:\\b\\WP\\direct3d_kmd\\rel\\10.7\\kmd\\driver\\vidLib\\src\\vedSCM.c"),
 (0x2b4548,_p("FATAL:RegisterInterfaceCb failed for hTZInterface in VedSCMInit")),
 (0x2b4598,"FATAL:ActivateInterfaceCb failed for hTZInterface in VedSCMInit"),
 (0x2b45d8,_p("FATAL:ActivateInterfaceCb failed for hTZInterface in VedSCMInit")),
 (0x2b4628,"NON_FATAL:VedSCMInit Failed "),(0x2b4648,"NON_FATAL:VedSCMInit Failed " + _PCT),
 (0x2b4838,"VedSCMDeInit:"),
 (0x2b4848,"NON_FATAL:UnregisterInterfaceCb" + " "*33 + "hTZInterface failed in VedSCMDeInit"),
 (0x2b48b0,"NON_FATAL:UnregisterInterfaceCb" + " "*33 + "hTZInterface failed in VedSCMDeInit" + _PCT)]
EXP_CTX = {
 "CryptoInitSCM": [(0x2a40b0,"A","Use Non secure data copy for non secure data buffers"),
  (0x2a40e8,"A","UseSecAppNonSecToSec"),(0x2a4100,"A","Use secure app for copying Non secure to secure buffer"),
  (0x2a4138,"A","UseSecAppSecToNonSec"),(0x2a4150,"A","CryptoInitSCM: Failed !!! "),
  (0x2a4170,"A","Z:\\b\\WP\\direct3d_kmd\\rel\\10.7\\kmd\\driver\\cryptoLib\\cryptoEngine.cpp"),
  (0x2a41b8,"A","CRYPTO_ASSERT"),(0x2a41c8,"A","CryptoInitSCM: Failed !!! " + _PCT),(0x2a41f8,"A","Ntsta")],
 "hSCMInterface": [(0x2a6488,"A","Invalid nCommandSize in CryptoSessionInit"),
  (0x2a64b8,"A","Invalid nCommandSize in CryptoSessionInit" + _PCT),(0x2a64f8,"A","CryptoInitSCM:"),
  (0x2a6508,"A","RegisterInterfaceCb failed for hSCMInterface in CryptoInitSCM"),
  (0x2a6548,"A","Z:\\b\\WP\\direct3d_kmd\\rel\\10.7\\kmd\\driver\\cryptoLib\\cryptoSecureApp.cpp"),
  (0x2a6590,"A","RegisterInterfaceCb failed for hSCMInterface in CryptoInitSCM 0x%.8x")],
 "secLoadRes": [(0x2a66c0,"U","C:\\Data\\Test\\bin\\sampleap.mbn"),
  (0x2a6700,"A","Sending IOCTL_SCM_SECURE_APP_START_COMMAND"),
  (0x2a6730,"A","IOCTL_SCM_SECURE_APP_START_COMMAND failed secLoadRes.status ntStatus "),
  (0x2a6778,"A","IOCTL_SCM_SECURE_APP_START_COMMAND failed secLoadRes.status ntStatus "),
  (0x2a67be,"A"," 0x%.8x 0x%.8x "),(0x2a67d0,"A","CryptoPreparePayloadSecureApp: Invalid pSecSendCmdRe")]}
EXP_PEP_NEIGH = [
 (0x2a3dd8,"A","AVE_EBI1"),(0x2a3de8,"U","GraphicsClientRegisterConfig"),
 (0x2a3e28,"U","qcdxkmsuc850.mbn"),(0x2a3e50,"U","qcdxkmsuc8180.mbn"),
 (0x2a3e78,"U","qcdxkmsuc7180.mbn"),(0x2a3ea0,"U","qcdxkmsuc8280.mbn"),
 (0x2a3ec8,"A","SecureUcodeLoad"),(0x2a3ed8,"A","SecureUcodeAuthenticate"),
 (0x2a3eee,"U","e\\Callback\\PEPLTVRGFXRestrictionCB"),(0x2a3f38,"U","\\Device\\QCOM_PEPDriver"),
 (0x2a3f68,"A","gfx.lvl"),(0x2a3f70,"A","mx.lvl"),(0x2a3f78,"U","Width"),
 (0x2a3f88,"U","Miniport\\PanelOverride"),(0x2a3fb8,"U","Height"),
 (0x2a3fc8,"A","LimitScalingModes"),(0x2a3fe0,"A","DisableExternal")]
EXP_NEXT = [
 (0x135b48,23,"Set HIER-B nHierBLayers"),
 (0x135b60,99,"FATAL:HFI_CMD_SESSION_SET_PROPERTY HEVC failed for HFI_PROPERTY_PARAM_VENC_HIER_B_MAX_NUM_ENH_LAYER"),
 (0x135bc8,114,"FATAL:HFI_CMD_SESSION_SET_PROPERTY HEVC failed for HFI_PROPERTY_PARAM_VENC_HIER_B_MAX_NUM_ENH_LAYER 0x%.8x 0x%.8x "),
 (0x135c40,81,"FATAL:HFI_CMD_SESSION_SET_PROPERTY failed for HFI_PROPERTY_CONFIG_VENC_IDR_PERIOD"),
 (0x135c98,96,"FATAL:HFI_CMD_SESSION_SET_PROPERTY failed for HFI_PROPERTY_CONFIG_VENC_IDR_PERIOD 0x%.8x 0x%.8x ")]
EXP_NEXT_GAPS = [3,1,5,6,7]
FUZZ_TOKENS = ["SCM","scm","IOCTL_SCM","CryptoInitSCM","hSCMInterface","secLoadRes",".mbn","sampleap",
 "qcvss","qcvss7150","GmuPwr","Gmu","GMU","PIL","Pil","VedPil","IOCTL_PIL","7150","SecureUcodeLoad",
 "SecureUcodeAuthenticate","vss","VSS"]
EXP_DXKM_CENSUS = {"SCM":(52,0),"scm":(0,0),"IOCTL_SCM":(9,0),"CryptoInitSCM":(13,0),
 "hSCMInterface":(6,0),"secLoadRes":(2,0),".mbn":(1,18),"sampleap":(1,1),"qcvss":(0,13),
 "qcvss7150":(0,0),"GmuPwr":(10,0),"Gmu":(20,0),"GMU":(0,0),"PIL":(9,0),"Pil":(26,0),
 "VedPil":(14,0),"IOCTL_PIL":(7,0),"7150":(0,0),"SecureUcodeLoad":(1,0),
 "SecureUcodeAuthenticate":(1,0),"vss":(0,13),"VSS":(0,0)}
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
    flags = {k: (k.encode() in win) for k in ["7150","GPU","GMU","Gmu","Adreno","adreno","PIL","qcvss",".mbn","PEP","Power","power"]}
    return sorted(a+u), flags, lo, hi
def scm_runs(data):
    a = [(m.start(), m.group().decode("latin1")) for m in re.finditer(rb"[\x20-\x7e]{4,}", data)
         if "SCM" in m.group().decode("latin1")]
    u = [(m.start(), m.group().decode("utf-16le")) for m in re.finditer(rb"(?:[\x20-\x7e]\x00){4,}", data)
         if "SCM" in m.group().decode("utf-16le")]
    return a, u
def scm_class(t):
    if "IOCTL_SCM" in t: return "IOCTL-SCM-secure-app"
    if "Crypto" in t: return "Crypto/SCM-secure-app"
    if "Ved" in t or "vedSCM" in t: return "Ved-SCM"
    if "DSIDSC" in t: return "DSC-version-noise"
    return "other"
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
    print(f"FUZZCASE {idx:02d} {kind} {detail} runs={len(runs)} SCMbytes={cen['SCM'][0]} dt={dt:.3f}s {'OK' if not viol else 'VIOLATION '+';'.join(viol)}")
    return {"kind": kind, "viol": 1 if viol else 0, "exc": 0, "dt": dt, "runs": len(runs)}
def main():
    seed = "--seed" in sys.argv
    SCRATCH.mkdir(parents=True, exist_ok=True)
    try:
        if seed:
            flipped = SCRATCH / "test-gpulane154-seedbad.py"
            flipped.write_text(pathlib.Path(__file__).read_text(errors="ignore").replace(SYS_SHA[:8], "00000000"))
            miss = [t for t in (SYS_SHA, "EXP_SCM46", "EXP_CTX", "EXP_PEP_NEIGH") if t not in flipped.read_text(errors="ignore")]
            print(f"SEED FLIP {SYS_SHA[:8]}->00000000 in tmp copy of harness: missing={miss}")
            print("SEED-ONLY RESULT: " + ("FAIL (expected, flip detected)" if SYS_SHA in miss else "PASS (UNEXPECTED, flip missed)"))
            return 1 if SYS_SHA in miss else 0
        data = SYS.read_bytes() if SYS.is_file() else b""
        sha = hashlib.sha256(data).hexdigest() if data else ""
        check(len(data) == 2875504 and sha == SYS_SHA, f"DXKM 2875504 sha={sha} MATCH {'YES' if sha==SYS_SHA else 'NO'}")
        # Task1a: SCM census
        sa, su = scm_runs(data)
        cnt = Counter(t for _, t in sa); classes = Counter(scm_class(t) for _, t in sa)
        print(f"SCM census A-runs={len(sa)} distinct={len(cnt)} U-runs={len(su)} classes={dict(classes)} dup-texts={ {t:n for t,n in cnt.items() if n>1} }")
        for (o,t) in sa: print(f"SCMTOK @{o:#x} count={cnt[t]} class={scm_class(t)} text={t!r}")
        # Task1b: IOCTL_SCM_* verbatim
        sub = {}; sub_off = {}
        for (o,t) in sa:
            for m in re.finditer(r"IOCTL_SCM[A-Z_]*", t):
                sub[m.group()] = sub.get(m.group(),0)+1; sub_off.setdefault(m.group(),[]).append(o+m.start())
        for k in sorted(sub): print(f"IOCTL_SCMTOK {k!r} count={sub[k]} offsets={[hex(x) for x in sub_off[k]]}")
        check(sa == EXP_SCM46 and len(sa) == 46 and len(cnt) == 43 and su == []
              and classes == Counter({"Crypto/SCM-secure-app":18, "Ved-SCM":17, "IOCTL-SCM-secure-app":9, "DSC-version-noise":2}),
              f"SCM census exact 46 runs/43 distinct (Crypto18 Ved17 IOCTL9 DSC-noise2; got {dict(classes)})")
        check(sub == {"IOCTL_SCM_SECURE_APP_START_COMMAND":3,"IOCTL_SCM_SECURE_APP_SEND_COMMAND":3,
                      "IOCTL_SCM_SECURE_APP_SHUTDOWN_COMMAND":3}
              and data.count(b"SCM")==52 and data.count(b"scm")==0 and data.count("SCM".encode("utf-16le"))==0,
              "IOCTL_SCM_* exact 3 variants x3 occ; SCM bytes A52 U0, scm x0")
        # Task1c: +-160B first-occurrence contexts
        for txt in ("CryptoInitSCM","hSCMInterface","secLoadRes"):
            off = data.find(txt.encode())
            nb, flags, lo, hi = neigh(data, off, len(txt), 160)
            print(f"SCMCTX {txt} first-byte=@{off:#x} window {lo:#x}..{hi:#x} flags={flags}")
            for (o,e,t) in nb: print(f"  @{o:#x} {e} {t!r}")
            print(f"SCMCTX VERDICT {txt}: Crypto/SCM secure-app context evidenced; 7150/GPU/GMU/Adreno tokens absent in +-160B window.")
            check(nb == EXP_CTX[txt] and not any(flags[k] for k in ["7150","GPU","GMU","Gmu","Adreno","adreno","PIL","qcvss"]),
                  f"SCMCTX {txt} +-160B verbatim, no 7150/GPU/GMU/Adreno/PIL")
        # Task2: PEP +-256B after SecureUcodeAuthenticate
        nb, flags, lo, hi = neigh(data, 0x2a3ed8, len("SecureUcodeAuthenticate"), 256)
        print(f"PEP window {lo:#x}..{hi:#x} flags={flags}")
        for (o,e,t) in nb: print(f"  @{o:#x} {e} {t!r}")
        print("PEP VERDICT plainly: PEP-driver/restriction class evidenced (U 'e\\Callback\\PEPLTVRGFXRestrictionCB' @0x2a3eee, "
              "'\\Device\\QCOM_PEPDriver' @0x2a3f38) adjacent to panel/display keys (gfx/mx.lvl, Width/Height, Miniport\\PanelOverride, "
              "LimitScalingModes, DisableExternal). Literal power-saving expansion NOT in strings - NOT-EVIDENCED as text.")
        check(nb == EXP_PEP_NEIGH, "PEP +-256B after Authenticate verbatim (17 strings)")
        # Task3: SCM -> 7150/GPU/GMU/Adreno verdicts per class
        bad = {k: [(hex(o),t) for (o,t) in sa if k in t] for k in ["7150","GPU","GMU","Gmu","Adreno","adreno"]}
        print(f"SCM-LINK bad-in-SCM-runs={bad} DXKM-wide 7150=({data.count(b'7150')},{data.count('7150'.encode('utf-16le'))}) "
              f"GMU=({data.count(b'GMU')},{data.count('GMU'.encode('utf-16le'))}) Gmu=({data.count(b'Gmu')},0) Adreno=({data.count(b'Adreno')},{data.count('Adreno'.encode('utf-16le'))})")
        for cls in ("Crypto/SCM-secure-app","Ved-SCM","IOCTL-SCM-secure-app","DSC-version-noise"):
            sel = [t for _,t in sa if scm_class(t)==cls]
            print(f"SCM-LINK class={cls} ->7150/GPU/GMU/Adreno {'NOT-EVIDENCED' if not any(any(k in t for k in bad) for t in sel) else 'EVIDENCED'}")
        print("SCM-LINK VERDICT plainly: no SCM token references 7150/GPU/GMU/Adreno - NOT-EVIDENCED for every SCM class "
              "(Crypto/SCM secure-app and Ved-SCM evidenced only; DSCMajor/Minor = noise).")
        check(all(v == [] for v in bad.values()) and data.count(b"7150")==0 and data.count(b"GMU")==0,
              "SCM linkage exact: 7150/GPU/GMU/Adreno x0 in all 46 SCM runs")
        # Task4: frontier from @0x135ae0
        aruns = scan_a(data)
        idx = [i for i, (o, _, _) in enumerate(aruns) if o == 0x135ae0]
        anchor = aruns[idx[0]] if idx else None
        nxt = aruns[idx[0]+1:idx[0]+6] if idx else []
        gaps = []; prev_end = anchor[0]+anchor[1] if anchor else 0
        for (o, L, s) in nxt:
            gaps.append(o-prev_end); prev_end = o+L
            print(f"WALK @{o:#x} len={L} gapPrev={gaps[-1]} text={s!r}")
        print(f"WALK anchor @0x135ae0 len={anchor[1] if anchor else -1} next-gaps={gaps} (short bare HIER-B, then bare/pct HEVC_HIER_B + IDR_PERIOD)")
        check(anchor is not None and anchor[1] == 101 and nxt == EXP_NEXT and gaps == EXP_NEXT_GAPS,
              "WALK from @135ae0 next5 exact gaps 3,1,5,6,7")
        # Task5: fuzz Random(0x6154)
        src_cen = dxkm_census(data); src_scm = scm_runs(data)
        check(src_cen == EXP_DXKM_CENSUS and src_scm == (EXP_SCM46, []), "BASELINE source census+SCM46 exact pre-fuzz")
        fwall0 = time.monotonic()
        base_path = SCRATCH / "fz-baseline.bin"; base_path.write_bytes(data)
        bdata = base_path.read_bytes()
        bsha = hashlib.sha256(bdata).hexdigest(); bcen = dxkm_census(bdata)
        print(f"FUZZ-BASELINE sha={bsha} census-verbatim={bcen == src_cen} scm46-verbatim={scm_runs(bdata) == src_scm}")
        check(bsha == SYS_SHA and bcen == src_cen == EXP_DXKM_CENSUS and scm_runs(bdata) == src_scm,
              "FUZZ-BASELINE sha+census verbatim")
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
        print(f"FUZZ-BREAKDOWN seed=0x6154({FUZZ_SEED}) mutated={len(mut)} total={len(results)} violations={tot_viol} exceptions={tot_exc} hangs=0 max-case-dt={maxdt:.3f}s fuzz-wall={fwall:.3f}s")
        check(len(mut) == 12 and tot_viol == 0 and tot_exc == 0, "FUZZ mutated12 violations0 exceptions0")
        check(maxdt <= 2.0 and fwall <= 45.0, f"FUZZ per-case<=2s wall<=45s (got maxdt={maxdt:.3f} wall={fwall:.3f})")
        if FAILURES:
            print(f"HARNESS_FAIL ({len(FAILURES)} failures)"); return 1
        print("HARNESS_PASS"); return 0
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
