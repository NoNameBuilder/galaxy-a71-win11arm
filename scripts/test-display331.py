#!/usr/bin/env python3
"""DISPLAY331 harness (stdlib only, read-only, nice -n 10, fuzz <=2s/case).

DSITrafficMode enum semantics: census every panel XML on disk
(uefi tree /home/signalss/a71/uefi + repo vendor/) vs panel type, plus
pinned sm7150-kernel @94f64a6c evidence record (per-file fetch done
in-lane: blob:none clone into scratch, ls-tree, git show/cat only
candidate files; clone deleted, quotes+shas pinned here).
Baseline PASS rc0. --seed N patches scratch ss XML TrafficMode byte
1->(2..8), asserts baseline '1' -> FAIL rc1. Production untouched.
Scratch tmp/phase-display-331/ self-cleaned + verified absent.
"""
import argparse, hashlib, random, re, shutil, signal, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-display-331"
UEFI = Path("/home/signalss/a71/uefi")
VENDOR = ROOT / "vendor"
VERDICT = "DISPLAY331-DSITRAFFICMODE-NOT-EVIDENCED"
fails = []

def sha(b): return hashlib.sha256(b).hexdigest()
def ck(cond, msg):
    print(("ok   " if cond else "FAIL ") + msg)
    if not cond: fails.append(msg)
    return cond

class CaseTimeout(Exception): pass
def _alarm(s, f): raise CaseTimeout()

TRAFF = re.compile(rb"<DSITrafficMode(?:\s[^>]*)?>([^<]*)</DSITrafficMode>")
FIELD = re.compile(r"<(PanelName|PanelDescription)(?:\s[^>]*)?>([^<]*)</\1>")
FIELDRE = re.compile(r"<([A-Za-z0-9_]+)(?:\s[^>]*)?>([^<]*)</\1>")

# (path, size, sha, PanelName|None, PanelDescription, traf_lt, traf_gt, traf_voff, value, close_name, line)
EXPECT = [
    ("/home/signalss/a71/uefi/Binaries/a71/QcomPkg/RawFiles/Panel_boe_amoled_fhd_plus_dsc_cmd.xml",
     3073, "0bab6ff60ad468b7e8414cd08261bb33adea22a47b7acfafdff8d77189ef4860",
     "BOE AMOLED", "BOE Single DSI FHD Plus Cmd Mode AMOLED Panel with DSC (1080X2160 24bpp)",
     1276, 1291, 1292, "1", 1295, 32),
    ("/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/RawFiles/Panel_ss_a71_S6E3FA9_fhd_cmd.xml",
     2999, "6c1236a27de01d8d40788ffd3e2ee48a8226bf5901623a170803b66b42fcf011",
     None, "ss a71 S6E3FA9 AMB667UM06 Command Mode Panel (1080x2400 24bpp)",
     1800, 1815, 1816, "1", 1819, 39),
]
UEFI_XML_N, VENDOR_XML_N = 16, 1
VENDOR_ONLY = ROOT / "vendor/drivers/Drivers/Audio/AudMiniport/AudioResourceConstraints_7150.xml"
VENDOR_ONLY_SHA = "272757f9bf9f6803274513c0da3cb5e789fe5d9dba58774a2f171e73ac541d93"

def classify(name, desc):
    n, d = name.lower(), (desc or "").lower()
    if "_cmd" in n or "cmd mode" in d or "command mode" in d: return "cmd"
    if "_video" in n or "video mode" in d or "vidoe mode" in d: return "video"
    return "unknown"

def census(root):
    return sorted(p for p in root.rglob("*.xml") if ".git" not in p.parts)

def row_of(p):
    b = p.read_bytes(); t = b.decode("utf-8", "replace")
    fm = dict(FIELD.findall(t))
    m = TRAFF.search(b)
    if not m: return None
    lt, voff = m.start(), m.start(1)
    close = b.find(b"</DSITrafficMode>", voff)
    return (str(p), len(b), sha(b), fm.get("PanelName"), fm.get("PanelDescription"),
            lt, b.find(b">", lt), voff, m.group(1).decode(), close + 2,
            b[:voff].count(b"\n") + 1)

# ---- pinned kernel evidence (sm7150 @94f64a6c, lane-fetched per-file) ----
PIN = "94f64a6ccc5c93030fe4977e74deb3618cde6506"
K_URL = "https://github.com/pascua28/android_kernel_samsung_sm7150.git"
K_LSTREE, K_CODE_CAND, K_DT_CAND = 75588, 780, 137
K_TOKENS_CODE = {"DSITrafficMode": 0, "DSI_TrafficMode": 0, "TrafficMode": 0, "traffic_mode": 24}
K_TOKENS_DT = {"DSITrafficMode": 0, "traffic-mode": 72, "dsi_cmd_mode": 54, "dsi_video_mode": 36}
# file: (sha256, {line_no: verbatim-stripped})
K_FILES = {
    "drivers/gpu/drm/msm/dsi-staging/dsi_defs.h": ("b482e021748de5c57fda98f8621dd5b40583627dbbb377f9ea33a7b23f698082", {
        85: "DSI_OP_VIDEO_MODE = 0,", 86: "DSI_OP_CMD_MODE,",
        657: "enum dsi_video_traffic_mode {", 658: "DSI_VIDEO_TRAFFIC_SYNC_PULSES = 0,",
        659: "DSI_VIDEO_TRAFFIC_SYNC_START_EVENTS,", 660: "DSI_VIDEO_TRAFFIC_BURST_MODE,"}),
    "drivers/gpu/drm/msm/dsi/dsi.xml.h": ("86e8a4041f8b046d42cc4be30a5d0bd7e1226bbcdfd455f057a76fee783a6f8a", {
        49: "enum dsi_traffic_mode {", 50: "NON_BURST_SYNCH_PULSE = 0,",
        51: "NON_BURST_SYNCH_EVENT = 1,", 52: "BURST_MODE = 2,"}),
    "drivers/video/fbdev/msm/mdss_dsi.h": ("8f9e75a82151fca4672a81232fc0dd468257166f079ab246c7585a1f8ad85165", {
        73: "DSI_VIDEO_MODE,", 74: "DSI_CMD_MODE,",
        174: "#define DSI_NON_BURST_SYNCH_PULSE\t0", 175: "#define DSI_NON_BURST_SYNCH_EVENT\t1",
        176: "#define DSI_BURST_MODE\t\t\t2"}),
    "drivers/gpu/drm/msm/msm_drv.h": ("0d398bbd659be5bcb567b90182f668cd4a05462425d8f35df3a68e2a2122e0c2", {
        263: "MSM_DISPLAY_VIDEO_MODE = 0,", 264: "MSM_DISPLAY_CMD_MODE,"}),
    "drivers/gpu/drm/msm/dsi-staging/dsi_panel.c": ("ea35aee371b4407dfe7fd9eba740d01e9c4a682fa0be0f5a5a45e1d353938541", {
        1984: '"qcom,mdss-dsi-traffic-mode",',
        1989: '} else if (!strcmp(traffic_mode, "non_burst_sync_pulse")) {',
        1991: '} else if (!strcmp(traffic_mode, "non_burst_sync_event")) {',
        1993: '} else if (!strcmp(traffic_mode, "burst_mode")) {',
        2088: '} else if (!strcmp(mode, "dsi_video_mode")) {',
        2090: '} else if (!strcmp(mode, "dsi_cmd_mode")) {'}),
}
K_OP_MODE = {"video": 0, "cmd": 1}                    # dsi_defs.h:85-86 (implicit +1), msm_drv.h:263-264, mdss_dsi.h:73-74
K_VIDEO_TRAFFIC = {"non_burst_sync_pulse": 0, "non_burst_sync_event": 1, "burst_mode": 2}  # dsi_defs.h:658-660 / dsi.xml.h:50-52

def fields_of(b):
    return [(m.group(1), " ".join(m.group(2).split()))
            for m in FIELDRE.finditer(b.decode("ascii", "replace"))]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", nargs="?", const=1, default=None, type=int)
    args = ap.parse_args()
    signal.signal(signal.SIGALRM, _alarm)
    try:
        ck(UEFI.is_dir() and VENDOR.is_dir(), f"roots exist uefi={UEFI.exists()} vendor={VENDOR.exists()}")
        ux, vx = census(UEFI), census(VENDOR)
        print(f"CENSUS uefi_xml={len(ux)} vendor_xml={len(vx)}")
        ck(len(ux) == UEFI_XML_N and len(vx) == VENDOR_XML_N,
           f"xml totals uefi={UEFI_XML_N} vendor={VENDOR_XML_N} (live {len(ux)}/{len(vx)})")
        ck([str(p) for p in vx] == [str(VENDOR_ONLY)] and sha(VENDOR_ONLY.read_bytes()) == VENDOR_ONLY_SHA
           and b"DSITrafficMode" not in VENDOR_ONLY.read_bytes(),
           "vendor sole XML = AudioResourceConstraints_7150.xml, no DSITrafficMode/PanelName")
        rows = [row_of(p) for p in ux if row_of(p)]
        print("PANEL-XML-TABLE (path|size|sha12|PanelName|type|traf|voff|line):")
        for r in rows:
            print(f" ROW {r[0]} size={r[1]} sha={r[2]} name={r[3]!r} desc={r[4]!r} "
                  f"type={classify(Path(r[0]).name, r[4])} traf={r[8]!r} lt={r[5]} gt={r[6]} voff={r[7]} close_name={r[9]} line={r[10]}")
        ck(rows == EXPECT, "panel XML census exact table (2 files, both cmd, both traf=1)")
        types = [classify(Path(r[0]).name, r[4]) for r in rows]
        ck(types == ["cmd", "cmd"] and rows[0][8] == rows[1][8] == "1",
           "file census correlation: cmd->1 x2, video files=0 (no video counter-example on disk)")
        # kernel pinned record: no DSI_TrafficModeType anywhere fetched; enums found are other fields
        print(f"KERNEL pin={PIN} url={K_URL} lstree={K_LSTREE} code_cand={K_CODE_CAND} dt_cand={K_DT_CAND}")
        print(f"KERNEL tokens_code={K_TOKENS_CODE} tokens_dt={K_TOKENS_DT}")
        for f, (s, lines) in K_FILES.items():
            print(f" KFILE {f} sha256={s} lines={lines}")
        no_traftype = K_TOKENS_CODE["DSITrafficMode"] == 0 and K_DT_CAND and K_TOKENS_DT["DSITrafficMode"] == 0
        op_not_12 = set(K_OP_MODE.values()) != {1, 2}
        vt_not_cmdvideo = set(K_VIDEO_TRAFFIC) != {"cmd", "video"}
        ck(no_traftype and op_not_12 and vt_not_cmdvideo and K_OP_MODE == {"video": 0, "cmd": 1}
           and K_VIDEO_TRAFFIC["burst_mode"] == 2,
           "kernel: DSITrafficMode/DSI_TrafficModeType=0 hits; op_mode={video:0,cmd:1}, "
           "video_traffic={sync_pulse:0,sync_event:1,burst:2} - neither is a 1/2 cmd/video TrafficModeType")
        print("VERDICT-DERIVE plainly: file census cmd=1 (n=2, no video file) + kernel op_mode cmd=1/video=0 "
              "+ kernel traffic_mode is video submode (burst=2, also on cmd DTs) => UEFI 1/2 mapping NOT-EVIDENCED")
        # baseline scratch copy
        SCRATCH.mkdir(parents=True, exist_ok=True)
        base = []
        for r in EXPECT:
            src = Path(r[0]); cp = SCRATCH / ("base-" + src.name); cp.write_bytes(src.read_bytes()); base.append(cp.read_bytes())
        ck(base == [Path(r[0]).read_bytes() for r in EXPECT] and [sha(b) for b in base] == [r[2] for r in EXPECT],
           "baseline scratch copies reproduce size/sha verbatim")
        # fuzz 12 cases on scratch copies, <=2s/case
        print("FUZZ-START Random(0xD331) cases=12 per-case-timeout=2s")
        master = random.Random(0xD331); violations = []; okc = 0; t0 = time.monotonic()
        srcs = [Path(r[0]).read_bytes() for r in EXPECT]
        for idxc in range(12):
            cs = master.getrandbits(32); crng = random.Random(cs)
            kind = ["flip1", "flipN", "trunc", "flip1"][idxc % 4]
            mut = bytearray(srcs[idxc % 2]); offs = []
            if kind == "trunc":
                to = crng.randrange(1, len(mut)); mut = mut[:to]; offs = [to]
            else:
                n = 1 if kind == "flip1" else crng.randrange(2, 9)
                offs = sorted(crng.sample(range(len(mut)), n))
                for o in offs: mut[o] = (mut[o] + crng.randrange(1, 256)) & 0xFF
            mut = bytes(mut); sp = SCRATCH / f"fuzz-{idxc:02d}.xml"; sp.write_bytes(mut)
            signal.setitimer(signal.ITIMER_REAL, 2.0)
            try:
                back = sp.read_bytes()
                f1, f2 = fields_of(back), fields_of(back)
                m1 = [(m.start(), m.group(1)) for m in TRAFF.finditer(back)]
                checks = {"sha_stable": back == mut and sha(back) == sha(mut),
                          "rescan_stable": f1 == f2,
                          "fields_bounded": all(re.fullmatch(r"[A-Za-z0-9_]+", t) for t, v in f1),
                          "traf_bounded": all(0 <= s < len(back) and len(v) <= 8 for s, v in m1)}
                bad = [k for k, v in checks.items() if not v]
                if bad: violations.append((idxc, kind, cs, offs, bad))
                else: okc += 1
                print(f"FUZZ idx={idxc} kind={kind} seed={cs} offs={offs} len={len(mut)} fields={len(f1)} traf={m1} status={'VIOLATION' if bad else 'ok'}")
            except CaseTimeout:
                violations.append((idxc, kind, cs, offs, "HANG>2s")); print(f"FUZZ idx={idxc} status=HANG")
            except Exception as e:
                violations.append((idxc, kind, cs, offs, f"{type(e).__name__}:{e}")); print(f"FUZZ idx={idxc} status=EXC {e}")
            finally:
                signal.setitimer(signal.ITIMER_REAL, 0)
        el = time.monotonic() - t0
        print(f"FUZZ-SUMMARY ok={okc}/12 violations={violations} elapsed={el:.3f}s")
        ck(violations == [] and okc == 12 and el <= 24.0, "fuzz invariants ok, each <=2s")
        ck([sha(Path(r[0]).read_bytes()) for r in EXPECT] == [r[2] for r in EXPECT],
           "production panel XMLs untouched by fuzz")
        if args.seed is not None:
            r = EXPECT[1]; orig = Path(r[0]).read_bytes(); voff = r[7]
            digit = str(2 + (abs(args.seed) % 7))  # 2..8, never baseline '1'
            seeded = bytearray(orig); seeded[voff] = ord(digit)
            sp = SCRATCH / "seed-ss.xml"; sp.write_bytes(bytes(seeded))
            back = sp.read_bytes(); sval =chr(back[voff])
            print(f"SEED N={args.seed} patched scratch ss traf @{voff} '1'->'{digit}' seeded={sval!r} seeded_sha={sha(back)} orig_sha={r[2]}")
            ck(sval == "1", "seeded TrafficMode == baseline '1' expectation-flip (must FAIL)")
            ck(sha(Path(r[0]).read_bytes()) == r[2], "production ss XML untouched by seed")
        print(f"VERDICT={VERDICT}")
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        shutil.rmtree(SCRATCH, ignore_errors=True)
        absent = not SCRATCH.exists()
        print(f"scratch {SCRATCH} absent={absent}")
        if not absent: fails.append("scratch not absent")
    if fails:
        print(f"RESULT FAIL ({len(fails)}): {fails}"); return 1
    print("RESULT PASS"); return 0

if __name__ == "__main__":
    sys.exit(main())
