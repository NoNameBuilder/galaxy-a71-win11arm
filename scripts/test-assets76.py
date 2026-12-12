#!/usr/bin/env python3
"""ASSETS76 snapshot tokens: df deltas/gate vs ASSETS75, img census
15 stat 1564672, feeds 2+symlink, mu du unchanged, reclaim dirs present
(depth1 listdir+stat only), HEAD cfdbd53 parent 88539c51 (PUSH161 may land).
Stdlib only. No hashing, no walks/du; out/ listdir+stat only.
--seed: flip df token in tmp audit copy under tmp/phase-assets76/ -> FAIL rc1.
"""
import argparse, os, stat as statmod, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "ASSETS76-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-assets76"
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
DF_TOKEN = "DF_FREE 8405172224"
DF_FLIPPED = "DF_FREE 8405172225"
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
        ("cfdbd53255a7923924e467483b7e52ccb9d1950f", "cfdbd53 full HEAD token"), ("cfdbd532", "cfdbd532 token"), ("cfdbd53", "cfdbd53 token"),
        ("88539c51d96bc075d0d8d3593b4fab2a32d5b63c", "88539c51 full parent token"), ("88539c51", "88539c51 token"), ("88539c5", "88539c5 token"),
        ("8c766bfb89689084da9d1e55b34c3a530088ac76", "8c766bf full token"), ("8c766bfb", "8c766bfb token"), ("8c766bf", "8c766bf token"),
        ("ac4bf5bff93ac13dc7669b9856747d065c78863f", "ac4bf5b full token"), ("ac4bf5bf", "ac4bf5bf token"), ("ac4bf5b", "ac4bf5b token"),
        ("45e85b69841dcbdc028d101bf7cfe6bd4cc573d9", "45e85b6 full token"), ("45e85b69", "45e85b69 token"), ("45e85b6", "45e85b6 token"),
        ("9c16c7472f13bdea40eab67cb9bec95db2085b72", "9c16c74 full token"), ("9c16c74", "9c16c74 token"),
        ("5efe6ea39e8687e0f57edc74187e46877770c1e6", "5efe6ea full token"), ("5efe6ea", "5efe6ea token"),
        ("c0e2c639188cbcc371b5e4228f37469c50739356", "c0e2c63 full token"), ("c0e2c63", "c0e2c63 token"),
        ("PUSH161 may land", "PUSH161 may land note"), ("PUSH160 may land", "PUSH160 may land note"), ("PUSH159 may land", "PUSH159 may land note"),
        ("8409247744", "ASSETS75 start token"), ("8405172224-8409247744=-4075520", "arithmetic ASSETS75 start"), ("-4075520", "delta ASSETS75 start"), ("967327744", "ASSETS75 start margin"),
        ("8408662016", "ASSETS75 end token"), ("8405172224-8408662016=-3489792", "arithmetic ASSETS75 end"), ("-3489792", "delta ASSETS75 end"), ("966742016", "ASSETS75 end margin"),
        ("8417214464", "ASSETS74 start token"), ("8405172224-8417214464=-12042240", "arithmetic ASSETS74 start"), ("975294464", "ASSETS74 start margin"),
        ("8416505856", "ASSETS74 end token"), ("8405172224-8416505856=-11333632", "arithmetic ASSETS74 end"), ("974585856", "ASSETS74 end margin"),
        ("8423161856", "ASSETS73 start token"), ("8405172224-8423161856=-17989632", "arithmetic ASSETS73 start"), ("981241856", "ASSETS73 start margin"),
        ("8421191680", "ASSETS73 end token"), ("8405172224-8421191680=-16019456", "arithmetic ASSETS73 end"), ("979271680", "ASSETS73 end margin"),
        ("8426840064", "ASSETS72 start token"), ("8405172224-8426840064=-21667840", "arithmetic ASSETS72 start"),
        ("8433426432", "ASSETS72 end token"), ("8405172224-8433426432=-28254208", "arithmetic ASSETS72 end"), ("991506432", "ASSETS72 end margin"),
        ("8443219968", "ASSETS71 start token"), ("8405172224-8443219968=-38047744", "arithmetic ASSETS71 start"),
        ("8441384960", "ASSETS71 end token"), ("8405172224-8441384960=-36212736", "arithmetic ASSETS71 end"), ("999464960", "ASSETS71 end margin"),
        ("8448790528", "ASSETS70 start token"), ("8405172224-8448790528=-43618304", "arithmetic ASSETS70 start"), ("1006870528", "ASSETS70 start margin"),
        ("8450273280", "ASSETS70 end token"), ("8405172224-8450273280=-45101056", "arithmetic ASSETS70 end"), ("1008353280", "ASSETS70 end margin"),
        ("8404451328", "TMPIMAGE70 probe token"), ("8405172224-8404451328=720896", "arithmetic TMPIMAGE70 probe"), ("720896", "TMPIMAGE70 delta"), ("962531328", "TMPIMAGE70 margin"),
        ("8403927040", "TMPIMAGE69 probe token"), ("8405172224-8403927040=1245184", "arithmetic TMPIMAGE69 probe"), ("1245184", "TMPIMAGE69 delta"), ("962007040", "TMPIMAGE69 margin"),
        ("8412061696", "TMPIMAGE68 probe token"), ("8405172224-8412061696=-6889472", "arithmetic TMPIMAGE68 probe"), ("970141696", "TMPIMAGE68 margin"),
        ("8421810176", "TMPIMAGE67 probe token"), ("8405172224-8421810176=-16637952", "arithmetic TMPIMAGE67 probe"), ("979890176", "TMPIMAGE67 margin"),
        ("8427536384", "TMPIMAGE66 probe token"), ("8405172224-8427536384=-22364160", "arithmetic TMPIMAGE66 probe"), ("985616384", "TMPIMAGE66 margin"),
        ("8427184128", "TMPIMAGE65 probe token"), ("8405172224-8427184128=-22011904", "arithmetic TMPIMAGE65 probe"), ("985264128", "TMPIMAGE65 margin"),
        ("8442720256", "TMPIMAGE64 probe token"), ("8405172224-8442720256=-37548032", "arithmetic TMPIMAGE64 probe"), ("1000800256", "TMPIMAGE64 margin"),
        ("8416694272", "STATUS67 live token"), ("8405172224-8416694272=-11522048", "arithmetic STATUS67 live"), ("974774272", "STATUS67 margin"),
        ("8425762816", "STATUS66 live token"), ("8405172224-8425762816=-20590592", "arithmetic STATUS66 live"), ("983842816", "STATUS66 margin"),
        ("8449015808", "STATUS64 live token"), ("1007095808", "STATUS64 margin"),
        ("7441920000", "gate token"), ("963252224", "gate margin token"), ("8405172224-7441920000=963252224", "arithmetic gate"), ("PASS", "gate PASS"),
        ("8404602880", "end DF token"), ("-569344", "end delta token"), ("8404602880-8405172224=-569344", "end arithmetic"),
        ("962682880", "end gate margin token"), ("8404602880-7441920000=962682880", "end arithmetic gate"),
        ("8404602880-8409247744=-4644864", "end vs ASSETS75 start arithmetic"),
        ("8404602880-8408662016=-4059136", "end vs ASSETS75 end arithmetic"),
        ("8404602880-8417214464=-12611584", "end vs ASSETS74 start arithmetic"),
        ("8404602880-8416505856=-11902976", "end vs ASSETS74 end arithmetic"),
        ("8404602880-8423161856=-18558976", "end vs ASSETS73 start arithmetic"),
        ("8404602880-8421191680=-16588800", "end vs ASSETS73 end arithmetic"),
        ("8404602880-8404451328=151552", "end vs TMPIMAGE70 arithmetic"),
        ("8404602880-8403927040=675840", "end vs TMPIMAGE69 arithmetic"),
        ("8404602880-8412061696=-7458816", "end vs TMPIMAGE68 arithmetic"),
        ("8404602880-8421810176=-17207296", "end vs TMPIMAGE67 arithmetic"),
        ("8404602880-8427536384=-22933504", "end vs TMPIMAGE66 arithmetic"),
        ("single snapshots not growth evidence", "volatility token"),
        ("356787644", "mu du token"), ("356787644-356787644=0", "mu du arithmetic"),
        ("1564672", "size 1564672 token"), ("5b82dc20", "boot12-fd12 sha token"),
        ("5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15", "boot12-fd12 sha full"),
        ("10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d", "r09rev sha full"),
        ("IMG_COUNT 15", "IMG_COUNT 15"), ("FEEDS_COUNT 2", "FEEDS_COUNT 2"),
        ("mu_basecore-8f10084c -> mu_basecore-89034cbb", "symlink readlink token"),
        ("Mu-a71-boot-r09rev.img` PRESENT", "r09rev PRESENT"), ("Mu-a71-boot12.img` PRESENT", "boot12 PRESENT"),
        ("Mu-a71-boot12-fd12.img` PRESENT", "boot12-fd12 PRESENT"),
        ("TMPIMAGE70-AUDIT.md` PRESENT", "TMPIMAGE70 PRESENT"),
        ("STATUS69-AUDIT.md` ABSENT", "STATUS69 ABSENT"),
        ("STATUS68-AUDIT.md` PRESENT", "STATUS68 PRESENT"),
        ("STATUS67-AUDIT.md` PRESENT", "STATUS67 PRESENT"),
        ("TMPIMAGE69-AUDIT.md` PRESENT", "TMPIMAGE69 PRESENT"),
        ("TMPIMAGE68-AUDIT.md` PRESENT", "TMPIMAGE68 PRESENT"),
        ("STATUS66-AUDIT.md` PRESENT", "STATUS66 PRESENT"),
        ("ASSETS75-AUDIT.md` PRESENT", "ASSETS75 PRESENT"),
        ("ASSETS74-AUDIT.md` PRESENT", "ASSETS74 PRESENT"),
        ("PUSH161-AUDIT.md` ABSENT", "PUSH161 ABSENT"),
        ("PUSH160-AUDIT.md` PRESENT", "PUSH160 PRESENT"),
        ("PUSH159-AUDIT.md` PRESENT", "PUSH159 PRESENT"),
        ("PUSH158-AUDIT.md` PRESENT", "PUSH158 PRESENT"),
        ("1366644356", "HOLD reclaim token"),
        ("2026-12-12T20:26:37+02:00", "fd10 crossing"), ("2026-12-12T21:56:52+02:00", "drivers2 crossing"), ("2026-12-12T20:26:51+02:00", "pack10 crossing"),
        ("16.115", "hours tmpimage64 fd10"), ("17.619", "hours tmpimage64 drivers2"), ("16.119", "hours tmpimage64 pack10"),
        ("16.076", "hours assets72 fd10"), ("17.580", "hours assets72 drivers2"), ("16.079", "hours assets72 pack10"),
        ("16.077", "hours tmpimage65 fd10"), ("17.581", "hours tmpimage65 drivers2"), ("16.081", "hours tmpimage65 pack10"),
        ("16.056", "hours tmpimage66 fd10"), ("17.560", "hours tmpimage66 drivers2"), ("16.060", "hours tmpimage66 pack10"),
        ("16.041", "hours assets73 fd10"), ("17.546", "hours assets73 drivers2"), ("16.045", "hours assets73 pack10"),
        ("16.024", "hours tmpimage67 fd10"), ("17.528", "hours tmpimage67 drivers2"), ("16.028", "hours tmpimage67 pack10"),
        ("16.011", "hours assets74 fd10"), ("17.515", "hours assets74 drivers2"), ("16.015", "hours assets74 pack10"),
        ("15.990", "hours tmpimage68 fd10"), ("17.495", "hours tmpimage68 drivers2"), ("15.994", "hours tmpimage68 pack10"),
        ("15.963", "hours assets75 fd10"), ("17.467", "hours assets75 drivers2"), ("15.967", "hours assets75 pack10"),
        ("15.946", "hours tmpimage69 fd10"), ("17.450", "hours tmpimage69 drivers2"), ("15.950", "hours tmpimage69 pack10"),
        ("15.924", "hours tmpimage70 fd10"), ("17.428", "hours tmpimage70 drivers2"), ("15.928", "hours tmpimage70 pack10"),
        ("15.905", "hours now fd10"), ("17.409", "hours now drivers2"), ("15.909", "hours now pack10"),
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
    print(f"HEAD_SHORT_LIVE {h} (volatile, printed not asserted; PUSH161 may land)")
    for sib in ["TMPIMAGE70-AUDIT.md","STATUS69-AUDIT.md","STATUS68-AUDIT.md","STATUS67-AUDIT.md","TMPIMAGE69-AUDIT.md","TMPIMAGE68-AUDIT.md","STATUS66-AUDIT.md","ASSETS75-AUDIT.md","ASSETS74-AUDIT.md","PUSH161-AUDIT.md","PUSH160-AUDIT.md","PUSH159-AUDIT.md","PUSH158-AUDIT.md"]:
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
    check("ASSETS76-AUDIT.md present", AUDIT.is_file())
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
