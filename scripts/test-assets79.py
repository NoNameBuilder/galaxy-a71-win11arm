#!/usr/bin/env python3
"""ASSETS79 snapshot tokens: df deltas/gate vs ASSETS77, img census
15 stat 1564672, feeds 2+symlink, mu du unchanged, reclaim dirs present
(depth1 listdir+stat only), HEAD 9c3d5ff parent cc38b5bb (PUSH164 may land).
Stdlib only. No hashing, no walks/du; out/ listdir+stat only.
--seed: flip df token in tmp audit copy under tmp/phase-assets79/ -> FAIL rc1.
"""
import argparse, os, stat as statmod, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "ASSETS79-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-assets79"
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
DF_TOKEN = "DF_FREE 8383721472"
DF_FLIPPED = "DF_FREE 8383721473"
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
        ("9c3d5ffa410b84f2a90885fe2502bff4c666758b", "9c3d5ff full HEAD token"), ("9c3d5ffa", "9c3d5ffa token"), ("9c3d5ff", "9c3d5ff token"),
        ("cc38b5bb577b829aeac3ee33512d49beff0aa393", "cc38b5b full parent token"), ("cc38b5bb", "cc38b5bb token"), ("cc38b5b", "cc38b5b token"),
        ("d8f87e528cec20dd158bd5cbac672e2c0bd57567", "d8f87e5 full parent token"), ("d8f87e52", "d8f87e52 token"), ("d8f87e5", "d8f87e5 token"),
        ("cfdbd53255a7923924e467483b7e52ccb9d1950f", "cfdbd532 full grandparent token"), ("cfdbd532", "cfdbd532 token"), ("cfdbd53", "cfdbd53 token"),
        ("88539c51d96bc075d0d8d3593b4fab2a32d5b63c", "88539c51 full token"), ("88539c51", "88539c51 token"), ("88539c5", "88539c5 token"),
        ("8c766bfb89689084da9d1e55b34c3a530088ac76", "8c766bf full token"), ("8c766bfb", "8c766bfb token"), ("8c766bf", "8c766bf token"),
        ("ac4bf5bff93ac13dc7669b9856747d065c78863f", "ac4bf5b full token"), ("ac4bf5bf", "ac4bf5bf token"), ("ac4bf5b", "ac4bf5b token"),
        ("45e85b69841dcbdc028d101bf7cfe6bd4cc573d9", "45e85b6 full token"), ("45e85b69", "45e85b69 token"), ("45e85b6", "45e85b6 token"),
        ("9c16c7472f13bdea40eab67cb9bec95db2085b72", "9c16c74 full token"), ("9c16c74", "9c16c74 token"),
        ("5efe6ea39e8687e0f57edc74187e46877770c1e6", "5efe6ea full token"), ("5efe6ea", "5efe6ea token"),
        ("c0e2c639188cbcc371b5e4228f37469c50739356", "c0e2c63 full token"), ("c0e2c63", "c0e2c63 token"),
        ("PUSH164 may land", "PUSH164 may land note"), ("PUSH163 may land", "PUSH163 may land note"), ("PUSH162 may land", "PUSH162 may land note"), ("PUSH161 may land", "PUSH161 may land note"), ("PUSH160 may land", "PUSH160 may land note"), ("PUSH159 may land", "PUSH159 may land note"),
        ("8385081344", "ASSETS78 start token"), ("8383721472-8385081344=-1359872", "arithmetic ASSETS78 start"), ("-1359872", "delta ASSETS78 start"), ("943161344", "ASSETS78 start margin"),
        ("8383643648", "ASSETS78 end token"), ("8383721472-8383643648=77824", "arithmetic ASSETS78 end"), ("77824", "delta ASSETS78 end"), ("941723648", "ASSETS78 end margin"),
        ("8396820480", "ASSETS77 start token"), ("8383721472-8396820480=-13099008", "arithmetic ASSETS77 start"), ("-13099008", "delta ASSETS77 start"), ("954900480", "ASSETS77 start margin"),
        ("8398221312", "ASSETS77 end token"), ("8383721472-8398221312=-14499840", "arithmetic ASSETS77 end"), ("-14499840", "delta ASSETS77 end"), ("956301312", "ASSETS77 end margin"),
        ("8405172224", "ASSETS76 start token"), ("8383721472-8405172224=-21450752", "arithmetic ASSETS76 start"),
        ("8404602880", "ASSETS76 end token"), ("8383721472-8404602880=-20881408", "arithmetic ASSETS76 end"),
        ("8409247744", "ASSETS75 start token"), ("8383721472-8409247744=-25526272", "arithmetic ASSETS75 start"),
        ("8408662016", "ASSETS75 end token"), ("8383721472-8408662016=-24940544", "arithmetic ASSETS75 end"),
        ("8417214464", "ASSETS74 start token"), ("8383721472-8417214464=-33492992", "arithmetic ASSETS74 start"), ("975294464", "ASSETS74 start margin"),
        ("8388829184", "TMPIMAGE73 probe token"), ("8383721472-8388829184=-5107712", "arithmetic TMPIMAGE73 probe"), ("-5107712", "TMPIMAGE73 delta"), ("946909184", "TMPIMAGE73 margin"),
        ("8394588160", "TMPIMAGE72 probe token"), ("8383721472-8394588160=-10866688", "arithmetic TMPIMAGE72 probe"), ("-10866688", "TMPIMAGE72 delta"), ("952668160", "TMPIMAGE72 margin"),
        ("8397242368", "TMPIMAGE71 probe token"), ("8383721472-8397242368=-13520896", "arithmetic TMPIMAGE71 probe"), ("955322368", "TMPIMAGE71 margin"),
        ("8404451328", "TMPIMAGE70 probe token"), ("8383721472-8404451328=-20729856", "arithmetic TMPIMAGE70 probe"), ("962531328", "TMPIMAGE70 margin"),
        ("8403927040", "TMPIMAGE69 probe token"), ("8383721472-8403927040=-20205568", "arithmetic TMPIMAGE69 probe"), ("962007040", "TMPIMAGE69 margin"),
        ("8388202496", "STATUS71 live token"), ("8383721472-8388202496=-4481024", "arithmetic STATUS71 live"), ("-4481024", "STATUS71 delta"), ("946282496", "STATUS71 margin"),
        ("8396296192", "STATUS70 live token"), ("8383721472-8396296192=-12574720", "arithmetic STATUS70 live"), ("954376192", "STATUS70 margin"),
        ("8396357632", "STATUS70 end token"), ("954437632", "STATUS70 end margin"),
        ("8403820544", "STATUS69 live token"), ("8383721472-8403820544=-20099072", "arithmetic STATUS69 live"), ("961900544", "STATUS69 margin"),
        ("8416694272", "STATUS67 live token"), ("8383721472-8416694272=-32972800", "arithmetic STATUS67 live"), ("974774272", "STATUS67 margin"),
        ("7441920000", "gate token"), ("941801472", "gate margin token"), ("8383721472-7441920000=941801472", "arithmetic gate"), ("PASS", "gate PASS"),
        ("8383574016", "end DF token"), ("-147456", "end delta token"), ("8383574016-8383721472=-147456", "end arithmetic"),
        ("941654016", "end gate margin token"), ("8383574016-7441920000=941654016", "end arithmetic gate"),
        ("8383574016-8385081344=-1507328", "end vs ASSETS78 start arithmetic"),
        ("8383574016-8383643648=-69632", "end vs ASSETS78 end arithmetic"),
        ("8383574016-8388829184=-5255168", "end vs TMPIMAGE73 arithmetic"),
        ("8383574016-8396820480=-13246464", "end vs ASSETS77 start arithmetic"),
        ("single snapshots not growth evidence", "volatility token"),
        ("356787644", "mu du token"), ("356787644-356787644=0", "mu du arithmetic"),
        ("1564672", "size 1564672 token"), ("5b82dc20", "boot12-fd12 sha token"),
        ("5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15", "boot12-fd12 sha full"),
        ("10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d", "r09rev sha full"),
        ("IMG_COUNT 15", "IMG_COUNT 15"), ("FEEDS_COUNT 2", "FEEDS_COUNT 2"),
        ("mu_basecore-8f10084c -> mu_basecore-89034cbb", "symlink readlink token"),
        ("Mu-a71-boot-r09rev.img` PRESENT", "r09rev PRESENT"), ("Mu-a71-boot12.img` PRESENT", "boot12 PRESENT"),
        ("Mu-a71-boot12-fd12.img` PRESENT", "boot12-fd12 PRESENT"),
        ("TMPIMAGE73-AUDIT.md` PRESENT", "TMPIMAGE73 PRESENT"),
        ("TMPIMAGE72-AUDIT.md` PRESENT", "TMPIMAGE72 PRESENT"),
        ("STATUS71-AUDIT.md` PRESENT", "STATUS71 PRESENT"),
        ("STATUS70-AUDIT.md` PRESENT", "STATUS70 PRESENT"),
        ("STATUS69-AUDIT.md` PRESENT", "STATUS69 PRESENT"),
        ("STATUS68-AUDIT.md` PRESENT", "STATUS68 PRESENT"),
        ("STATUS67-AUDIT.md` PRESENT", "STATUS67 PRESENT"),
        ("TMPIMAGE71-AUDIT.md` PRESENT", "TMPIMAGE71 PRESENT"),
        ("TMPIMAGE70-AUDIT.md` PRESENT", "TMPIMAGE70 PRESENT"),
        ("TMPIMAGE69-AUDIT.md` PRESENT", "TMPIMAGE69 PRESENT"),
        ("TMPIMAGE68-AUDIT.md` PRESENT", "TMPIMAGE68 PRESENT"),
        ("STATUS66-AUDIT.md` PRESENT", "STATUS66 PRESENT"),
        ("ASSETS78-AUDIT.md` PRESENT", "ASSETS78 PRESENT"),
        ("ASSETS77-AUDIT.md` PRESENT", "ASSETS77 PRESENT"),
        ("ASSETS76-AUDIT.md` PRESENT", "ASSETS76 PRESENT"),
        ("ASSETS75-AUDIT.md` PRESENT", "ASSETS75 PRESENT"),
        ("PUSH164-AUDIT.md` ABSENT", "PUSH164 ABSENT"),
        ("PUSH163-AUDIT.md` PRESENT", "PUSH163 PRESENT"),
        ("PUSH162-AUDIT.md` PRESENT", "PUSH162 PRESENT"),
        ("PUSH161-AUDIT.md` PRESENT", "PUSH161 PRESENT"),
        ("PUSH160-AUDIT.md` PRESENT", "PUSH160 PRESENT"),
        ("PUSH159-AUDIT.md` PRESENT", "PUSH159 PRESENT"),
        ("1366644356", "HOLD reclaim token"),
        ("2026-12-12T20:26:37+02:00", "fd10 crossing"), ("2026-12-12T21:56:52+02:00", "drivers2 crossing"), ("2026-12-12T20:26:51+02:00", "pack10 crossing"),
        ("15.875", "hours assets77 fd10"), ("17.379", "hours assets77 drivers2"), ("15.879", "hours assets77 pack10"),
        ("15.867", "hours tmpimage72 fd10"), ("17.371", "hours tmpimage72 drivers2"), ("15.871", "hours tmpimage72 pack10"),
        ("15.841", "hours tmpimage73 fd10"), ("17.345", "hours tmpimage73 drivers2"), ("15.845", "hours tmpimage73 pack10"),
        ("15.799", "hours now fd10"), ("17.303", "hours now drivers2"), ("15.803", "hours now pack10"),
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
    print(f"HEAD_SHORT_LIVE {h} (volatile, printed not asserted; PUSH164 may land)")
    for sib in ["TMPIMAGE73-AUDIT.md","TMPIMAGE72-AUDIT.md","TMPIMAGE71-AUDIT.md","STATUS71-AUDIT.md","STATUS70-AUDIT.md","STATUS69-AUDIT.md","STATUS68-AUDIT.md","STATUS67-AUDIT.md","TMPIMAGE70-AUDIT.md","ASSETS78-AUDIT.md","ASSETS77-AUDIT.md","ASSETS76-AUDIT.md","PUSH164-AUDIT.md","PUSH163-AUDIT.md","PUSH162-AUDIT.md","PUSH161-AUDIT.md","PUSH160-AUDIT.md","PUSH159-AUDIT.md"]:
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
    check("ASSETS79-AUDIT.md present", AUDIT.is_file())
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
