#!/usr/bin/env python3
"""ASSETS74 snapshot tokens: df deltas/gate vs ASSETS73, img census
15 stat 1564672, feeds 2+symlink, mu du unchanged, reclaim dirs present
(depth1 listdir+stat only), HEAD 8c766bf parent ac4bf5b (PUSH159 may land).
Stdlib only. No hashing, no walks/du; out/ listdir+stat only.
--seed: flip df token in tmp audit copy under tmp/phase-assets74/ -> FAIL rc1.
"""
import argparse, os, stat as statmod, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "ASSETS74-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-assets74"
FEEDS = Path("/home/signalss/a71/UniXNU/out/feeds")
EXPECTED_IMGS = {
    "Mu-a71-boot-bisect.img", "Mu-a71-boot-memmaprev.img",
    "Mu-a71-boot-pristine.img", "Mu-a71-boot-r08rev.img",
    "Mu-a71-boot-r09rev.img", "Mu-a71-boot-r11rev.img",
    "Mu-a71-boot-seclog.img", "Mu-a71-boot.img", "Mu-a71-boot10.img",
    "Mu-a71-boot11.img", "Mu-a71-boot12-fd12.img", "Mu-a71-boot12.img",
    "Mu-a71-boot9.img", "a71-esp-rehearsal.img", "a71-winpe.img",
}
FEED_NAMES = ["mu_basecore-89034cbb", "mu_basecore-8f10084c"]
RECLAIM = ["phase-fd10", "phase-drivers2", "phase-pack10"]
GATE = 7441920000
DF_TOKEN = "DF_FREE 8417214464"
DF_FLIPPED = "DF_FREE 8417214465"
CHECKS = 0
FAILS = []
def check(name, ok, detail=""):
    global CHECKS
    CHECKS += 1
    print(f"{'PASS' if ok else 'FAIL'} {name}" + (f" :: {detail}" if detail and not ok else ""))
    if not ok: FAILS.append(name)
    return ok
def verify(t):
    pairs = [
        (DF_TOKEN, "df token as found"),
        ("8c766bfb89689084da9d1e55b34c3a530088ac76", "8c766bf full HEAD token"), ("8c766bfb", "8c766bfb token"), ("8c766bf", "8c766bf token"),
        ("ac4bf5bff93ac13dc7669b9856747d065c78863f", "ac4bf5b full token"), ("ac4bf5bf", "ac4bf5bf token"), ("ac4bf5b", "ac4bf5b token"),
        ("45e85b69841dcbdc028d101bf7cfe6bd4cc573d9", "45e85b6 full token"), ("45e85b69", "45e85b69 token"), ("45e85b6", "45e85b6 token"),
        ("9c16c7472f13bdea40eab67cb9bec95db2085b72", "9c16c74 full token"), ("9c16c74", "9c16c74 token"),
        ("5efe6ea39e8687e0f57edc74187e46877770c1e6", "5efe6ea full token"), ("5efe6ea", "5efe6ea token"),
        ("c0e2c639188cbcc371b5e4228f37469c50739356", "c0e2c63 full token"), ("c0e2c63", "c0e2c63 token"),
        ("PUSH159 may land", "PUSH159 may land note"), ("PUSH158 may land", "PUSH158 may land note"), ("PUSH157 may land", "PUSH157 may land note"),
        ("8423161856", "ASSETS73 start token"), ("8417214464-8423161856=-5947392", "arithmetic ASSETS73 start"), ("-5947392", "delta ASSETS73 start"), ("981241856", "ASSETS73 start margin"),
        ("8421191680", "ASSETS73 end token"), ("8417214464-8421191680=-3977216", "arithmetic ASSETS73 end"), ("-3977216", "delta ASSETS73 end"), ("979271680", "ASSETS73 end margin"),
        ("8426840064", "ASSETS72 start token"), ("8417214464-8426840064=-9625600", "arithmetic ASSETS72 start"), ("1001299968", "ASSETS71 start margin"),
        ("8433426432", "ASSETS72 end token"), ("8417214464-8433426432=-16211968", "arithmetic ASSETS72 end"), ("991506432", "ASSETS72 end margin"),
        ("8443219968", "ASSETS71 start token"), ("8417214464-8443219968=-26005504", "arithmetic ASSETS71 start"),
        ("8441384960", "ASSETS71 end token"), ("8417214464-8441384960=-24170496", "arithmetic ASSETS71 end"), ("999464960", "ASSETS71 end margin"),
        ("8448790528", "ASSETS70 start token"), ("8417214464-8448790528=-31576064", "arithmetic ASSETS70 start"), ("1006870528", "ASSETS70 start margin"),
        ("8450273280", "ASSETS70 end token"), ("8417214464-8450273280=-33058816", "arithmetic ASSETS70 end"), ("1008353280", "ASSETS70 end margin"),
        ("8421810176", "TMPIMAGE67 probe token"), ("8417214464-8421810176=-4595712", "arithmetic TMPIMAGE67 probe"), ("-4595712", "TMPIMAGE67 delta"), ("979890176", "TMPIMAGE67 margin"),
        ("8427536384", "TMPIMAGE66 probe token"), ("8417214464-8427536384=-10321920", "arithmetic TMPIMAGE66 probe"), ("-10321920", "TMPIMAGE66 delta"), ("985616384", "TMPIMAGE66 margin"),
        ("8427184128", "TMPIMAGE65 probe token"), ("8417214464-8427184128=-9969664", "arithmetic TMPIMAGE65 probe"), ("-9969664", "TMPIMAGE65 delta"), ("985264128", "TMPIMAGE65 margin"),
        ("8442720256", "TMPIMAGE64 probe token"), ("8417214464-8442720256=-25505792", "arithmetic TMPIMAGE64 probe"), ("1000800256", "TMPIMAGE64 margin"),
        ("8449015808", "STATUS64 live token"), ("8417214464-8449015808=-31801344", "arithmetic STATUS64 live"), ("1007095808", "STATUS64 margin"),
        ("8433233920", "STATUS65 live token"), ("991313920", "STATUS65 margin"),
        ("8425762816", "STATUS66 live token"), ("983842816", "STATUS66 margin"),
        ("7441920000", "gate token"), ("975294464", "gate margin token"), ("8417214464-7441920000=975294464", "arithmetic gate"), ("PASS", "gate PASS"),
        ("8416505856", "end DF token"), ("-708608", "end delta token"), ("8416505856-8417214464=-708608", "end arithmetic"),
        ("974585856", "end gate margin token"), ("8416505856-7441920000=974585856", "end arithmetic gate"),
        ("8416505856-8423161856=-6656000", "end vs ASSETS73 start arithmetic"),
        ("8416505856-8421191680=-4685824", "end vs ASSETS73 end arithmetic"),
        ("8416505856-8426840064=-10334208", "end vs ASSETS72 start arithmetic"),
        ("8416505856-8433426432=-16920576", "end vs ASSETS72 end arithmetic"),
        ("8416505856-8443219968=-26714112", "end vs ASSETS71 start arithmetic"),
        ("8416505856-8421810176=-5304320", "end vs TMPIMAGE67 arithmetic"),
        ("8416505856-8427536384=-11030528", "end vs TMPIMAGE66 arithmetic"),
        ("single snapshots not growth evidence", "volatility token"),
        ("356787644", "mu du token"), ("356787644-356787644=0", "mu du arithmetic"),
        ("1564672", "size 1564672 token"), ("5b82dc20", "boot12-fd12 sha token"),
        ("5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15", "boot12-fd12 sha full"),
        ("10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d", "r09rev sha full"),
        ("IMG_COUNT 15", "IMG_COUNT 15"), ("FEEDS_COUNT 2", "FEEDS_COUNT 2"),
        ("mu_basecore-8f10084c -> mu_basecore-89034cbb", "symlink readlink token"),
        ("Mu-a71-boot-r09rev.img` PRESENT", "r09rev PRESENT"), ("Mu-a71-boot12.img` PRESENT", "boot12 PRESENT"),
        ("Mu-a71-boot12-fd12.img` PRESENT", "boot12-fd12 PRESENT"),
        ("TMPIMAGE67-AUDIT.md` ABSENT at start", "TMPIMAGE67 ABSENT at start"),
        ("TMPIMAGE67-AUDIT.md` PRESENT at end", "TMPIMAGE67 PRESENT at end"),
        ("STATUS67-AUDIT.md` ABSENT", "STATUS67 ABSENT"),
        ("TMPIMAGE66-AUDIT.md` PRESENT", "TMPIMAGE66 PRESENT"),
        ("STATUS66-AUDIT.md` PRESENT", "STATUS66 PRESENT"),
        ("TMPIMAGE65-AUDIT.md` PRESENT", "TMPIMAGE65 PRESENT"),
        ("STATUS65-AUDIT.md` PRESENT", "STATUS65 PRESENT"),
        ("STATUS64-AUDIT.md` PRESENT", "STATUS64 PRESENT"),
        ("ASSETS73-AUDIT.md` PRESENT", "ASSETS73 PRESENT"),
        ("ASSETS72-AUDIT.md` PRESENT", "ASSETS72 PRESENT"),
        ("PUSH159-AUDIT.md` ABSENT", "PUSH159 ABSENT"),
        ("PUSH158-AUDIT.md` PRESENT", "PUSH158 PRESENT"),
        ("PUSH157-AUDIT.md` PRESENT", "PUSH157 PRESENT"),
        ("PUSH156-AUDIT.md` PRESENT", "PUSH156 PRESENT"),
        ("PUSH155-AUDIT.md` PRESENT", "PUSH155 PRESENT"),
        ("PUSH154-AUDIT.md` PRESENT", "PUSH154 PRESENT"),
        ("PUSH153-AUDIT.md` PRESENT", "PUSH153 PRESENT"),
        ("1366644356", "HOLD reclaim token"),
        ("2026-12-12T20:26:37+02:00", "fd10 crossing"), ("2026-12-12T21:56:52+02:00", "drivers2 crossing"), ("2026-12-12T20:26:51+02:00", "pack10 crossing"),
        ("16.115", "hours tmpimage64 fd10"), ("17.619", "hours tmpimage64 drivers2"), ("16.119", "hours tmpimage64 pack10"),
        ("16.076", "hours assets72 fd10"), ("17.580", "hours assets72 drivers2"), ("16.079", "hours assets72 pack10"),
        ("16.077", "hours tmpimage65 fd10"), ("17.581", "hours tmpimage65 drivers2"), ("16.081", "hours tmpimage65 pack10"),
        ("16.056", "hours tmpimage66 fd10"), ("17.560", "hours tmpimage66 drivers2"), ("16.060", "hours tmpimage66 pack10"),
        ("16.041", "hours assets73 fd10"), ("17.546", "hours assets73 drivers2"), ("16.045", "hours assets73 pack10"),
        ("16.024", "hours tmpimage67 fd10"), ("17.528", "hours tmpimage67 drivers2"), ("16.028", "hours tmpimage67 pack10"),
        ("16.011", "hours now fd10"), ("17.515", "hours now drivers2"), ("16.015", "hours now pack10"),
        ("STALE_CANDIDATE_COUNT 0", "stale-0 token"), ("stale-0", "stale-0 word"),
        ("depth1_file_sum=16173", "fd10 depth1 token"), ("depth1_file_sum=0", "depth1 zero token"),
    ]
    for tok, name in pairs:
        check(f"{name} in audit", tok in t, f"missing {tok!r}")
    for name in FEED_NAMES: check(f"feed {name} in audit", name in t)
    for name in EXPECTED_IMGS: check(f"{name} in audit", name in t)
    for d in RECLAIM: check(f"tmp/{d} PRESENT in audit", f"tmp/{d}` PRESENT" in t)
    live = {n for n in os.listdir(ROOT / "out") if n.endswith(".img")}
    print(f"CENSUS live_img_count={len(live)} live={sorted(live)}")
    check("live img names == snapshot15", live == EXPECTED_IMGS, f"live={sorted(live)}")
    for n in ("Mu-a71-boot-r09rev.img", "Mu-a71-boot12.img", "Mu-a71-boot12-fd12.img"):
        p = ROOT / "out" / n; sz = os.stat(p).st_size if os.path.lexists(p) else None
        print(f"IMG_STAT_LIVE {n} size={sz}"); check(f"{n} live stat 1564672", sz == 1564672, f"size={sz}")
    st = os.statvfs(ROOT); free = st.f_bavail * st.f_frsize
    print(f"DF_FREE_LIVE {free} gate={GATE} gate_live={'PASS' if free >= GATE else 'FAIL_BELOW_GATE'} (volatile, printed not asserted)")
    try: h = subprocess.check_output(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, text=True, timeout=10).strip()
    except Exception as e: h = f"ERR {e!r}"
    print(f"HEAD_SHORT_LIVE {h} (volatile, printed not asserted; PUSH159 may land)")
    for sib in ["TMPIMAGE67-AUDIT.md","STATUS67-AUDIT.md","TMPIMAGE66-AUDIT.md","STATUS66-AUDIT.md","TMPIMAGE65-AUDIT.md","STATUS65-AUDIT.md","STATUS64-AUDIT.md","ASSETS73-AUDIT.md","ASSETS72-AUDIT.md","PUSH159-AUDIT.md","PUSH158-AUDIT.md","PUSH157-AUDIT.md","PUSH156-AUDIT.md","PUSH155-AUDIT.md","PUSH154-AUDIT.md","PUSH153-AUDIT.md"]:
        print(f"{sib.replace('-AUDIT.md','').replace('.md','')}_LIVE present={os.path.lexists(ROOT / sib)} (snapshot-or-absent, printed not asserted)")
    feed_names = sorted(os.listdir(FEEDS)) if FEEDS.is_dir() else None
    link = FEEDS / "mu_basecore-8f10084c"; rl = os.readlink(link) if link.is_symlink() else None
    print(f"FEEDS_LIVE names={feed_names} readlink_8f={rl}")
    check("feeds count 2 live", feed_names is not None and len(feed_names) == 2, f"names={feed_names}")
    check("mu_basecore-89034cbb dir-not-link live", (FEEDS / "mu_basecore-89034cbb").is_dir() and not (FEEDS / "mu_basecore-89034cbb").is_symlink())
    check("8f10084c symlink readlink live", link.is_symlink() and rl == "mu_basecore-89034cbb", f"rl={rl}")
    for d in RECLAIM:
        p = ROOT / "tmp" / d; entries = sorted(os.listdir(p)) if p.is_dir() else []; depth1 = 0
        for e in entries:
            try: s = os.stat(p / e)
            except OSError: continue
            if statmod.S_ISREG(s.st_mode): depth1 += s.st_size
        print(f"RECLAIM_LIVE {d} present={os.path.lexists(p)} isdir={p.is_dir()} entries_depth1={len(entries)} depth1_file_sum={depth1}")
        check(f"tmp/{d} present isdir live", os.path.lexists(p) and p.is_dir())
def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true"); args = ap.parse_args()
    audit_text = AUDIT.read_text(errors="replace") if AUDIT.is_file() else ""
    check("ASSETS74-AUDIT.md present", AUDIT.is_file())
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True); seed_path = SCRATCH / "seed-audit.md"
        seed_path.write_text(audit_text.replace(DF_TOKEN, DF_FLIPPED))
        print(f"SEED audit copy={seed_path} flipped df token {DF_TOKEN}->{DF_FLIPPED} (all occurrences in copy)")
        try: verify(seed_path.read_text(errors="replace"))
        finally:
            seed_path.unlink(missing_ok=True)
            try: SCRATCH.rmdir()
            except OSError: pass
    else:
        verify(audit_text)
    print(f"RESULT {'PASS' if not FAILS else 'FAIL'} {CHECKS - len(FAILS)}/{CHECKS}" + (" seed rc1 expected=1" if args.seed else ""))
    return 1 if FAILS else 0
if __name__ == "__main__": sys.exit(main())
