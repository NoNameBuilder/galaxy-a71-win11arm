#!/usr/bin/env python3
"""ASSETS71 snapshot tokens: df deltas/gate vs ASSETS70, img census
15 stat 1564672, feeds 2+symlink, mu du unchanged, reclaim dirs present
(depth1 listdir+stat only), HEAD 9c16c74 parent 5efe6ea (PUSH155 may land).
Stdlib only. No hashing, no walks/du; out/ listdir+stat only.
--seed: flip df token in tmp audit copy under tmp/phase-assets71/ -> FAIL rc1.
"""
import argparse, os, stat as statmod, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "ASSETS71-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-assets71"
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
DF_TOKEN = "DF_FREE 8443219968"
DF_FLIPPED = "DF_FREE 8443219969"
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
        ("9c16c7472f13bdea40eab67cb9bec95db2085b72", "9c16c74 full HEAD token"), ("9c16c74", "9c16c74 token"),
        ("5efe6ea39e8687e0f57edc74187e46877770c1e6", "5efe6ea full token"), ("5efe6ea", "5efe6ea token"),
        ("c0e2c639188cbcc371b5e4228f37469c50739356", "c0e2c63 full token"), ("c0e2c63", "c0e2c63 token"),
        ("PUSH155 may land", "PUSH155 may land note"), ("PUSH154 may land", "PUSH154 may land note"), ("PUSH153 may land", "PUSH153 may land note"),
        ("8448790528", "ASSETS70 start token"), ("8443219968-8448790528=-5570560", "arithmetic ASSETS70 start"), ("-5570560", "delta ASSETS70 start"), ("1006870528", "ASSETS70 start margin"),
        ("8450273280", "ASSETS70 end token"), ("8443219968-8450273280=-7053312", "arithmetic ASSETS70 end"), ("-7053312", "delta ASSETS70 end"), ("1008353280", "ASSETS70 end margin"),
        ("8446853120", "TMPIMAGE63 probe token"), ("8443219968-8446853120=-3633152", "arithmetic TMPIMAGE63 probe"), ("-3633152", "TMPIMAGE63 delta"), ("1004933120", "TMPIMAGE63 margin"),
        ("8456630272", "TMPIMAGE62 probe token"), ("8443219968-8456630272=-13410304", "arithmetic TMPIMAGE62 probe"), ("-13410304", "TMPIMAGE62 delta"), ("1014710272", "TMPIMAGE62 margin"),
        ("8449015808", "STATUS64 live token"), ("8443219968-8449015808=-5795840", "arithmetic STATUS64 live"), ("-5795840", "STATUS64 delta"), ("1007095808", "STATUS64 margin"),
        ("8449011712", "STATUS64 end token"), ("8443219968-8449011712=-5791744", "arithmetic STATUS64 end"), ("-5791744", "STATUS64 end delta"), ("1007091712", "STATUS64 end margin"),
        ("8462823424", "STATUS63 live token"), ("8443219968-8462823424=-19603456", "arithmetic STATUS63 live"), ("-19603456", "STATUS63 delta"), ("1020903424", "STATUS63 margin"),
        ("8457486336", "ASSETS69 start token"), ("8443219968-8457486336=-14266368", "arithmetic ASSETS69 start"), ("1015566336", "ASSETS69 start margin"),
        ("8465096704", "ASSETS68 start token"), ("8443219968-8465096704=-21876736", "arithmetic ASSETS68 start"), ("1023176704", "ASSETS68 start margin"),
        ("7441920000", "gate token"), ("1001299968", "gate margin token"), ("8443219968-7441920000=1001299968", "arithmetic gate"), ("PASS", "gate PASS"),
        ("8441384960", "end DF token"), ("-1835008", "end delta token"), ("8441384960-8443219968=-1835008", "end arithmetic"),
        ("999464960", "end gate margin token"), ("8441384960-7441920000=999464960", "end arithmetic gate"),
        ("8441384960-8448790528=-7405568", "end vs ASSETS70 start arithmetic"),
        ("8441384960-8450273280=-8888320", "end vs ASSETS70 end arithmetic"),
        ("8441384960-8446853120=-5468160", "end vs TMPIMAGE63 arithmetic"),
        ("8441384960-8449015808=-7630848", "end vs STATUS64 arithmetic"),
        ("single snapshots not growth evidence", "volatility token"),
        ("356787644", "mu du token"), ("356787644-356787644=0", "mu du arithmetic"),
        ("1564672", "size 1564672 token"), ("5b82dc20", "boot12-fd12 sha token"),
        ("5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15", "boot12-fd12 sha full"),
        ("10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d", "r09rev sha full"),
        ("IMG_COUNT 15", "IMG_COUNT 15"), ("FEEDS_COUNT 2", "FEEDS_COUNT 2"),
        ("mu_basecore-8f10084c -> mu_basecore-89034cbb", "symlink readlink token"),
        ("Mu-a71-boot-r09rev.img` PRESENT", "r09rev PRESENT"), ("Mu-a71-boot12.img` PRESENT", "boot12 PRESENT"),
        ("Mu-a71-boot12-fd12.img` PRESENT", "boot12-fd12 PRESENT"),
        ("TMPIMAGE63-AUDIT.md` PRESENT", "TMPIMAGE63 PRESENT"),
        ("STATUS64-AUDIT.md` PRESENT", "STATUS64 PRESENT"),
        ("STATUS63-AUDIT.md` PRESENT", "STATUS63 PRESENT"),
        ("TMPIMAGE62-AUDIT.md` PRESENT", "TMPIMAGE62 PRESENT"),
        ("ASSETS70-AUDIT.md` PRESENT", "ASSETS70 PRESENT"),
        ("PUSH155-AUDIT.md` PRESENT", "PUSH155 PRESENT"),
        ("PUSH154-AUDIT.md` PRESENT", "PUSH154 PRESENT"),
        ("PUSH153-AUDIT.md` PRESENT", "PUSH153 PRESENT"),
        ("PUSH152-AUDIT.md` PRESENT", "PUSH152 PRESENT"),
        ("PUSH151-AUDIT.md` PRESENT", "PUSH151 PRESENT"),
        ("1366644356", "HOLD reclaim token"),
        ("2026-12-12T20:26:37+02:00", "fd10 crossing"), ("2026-12-12T21:56:52+02:00", "drivers2 crossing"), ("2026-12-12T20:26:51+02:00", "pack10 crossing"),
        ("16.180", "hours tmpimage62 fd10"), ("17.684", "hours tmpimage62 drivers2"), ("16.184", "hours tmpimage62 pack10"),
        ("16.159", "hours assets70 fd10"), ("17.663", "hours assets70 drivers2"), ("16.162", "hours assets70 pack10"),
        ("16.148", "hours tmpimage63 fd10"), ("17.652", "hours tmpimage63 drivers2"), ("16.151", "hours tmpimage63 pack10"),
        ("16.122", "hours now fd10"), ("17.626", "hours now drivers2"), ("16.126", "hours now pack10"),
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
    print(f"HEAD_SHORT_LIVE {h} (volatile, printed not asserted; PUSH155 may land)")
    print(f"TMPIMAGE63_LIVE present={os.path.lexists(ROOT / 'TMPIMAGE63-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"STATUS64_LIVE present={os.path.lexists(ROOT / 'STATUS64-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"STATUS63_LIVE present={os.path.lexists(ROOT / 'STATUS63-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"PUSH155_LIVE present={os.path.lexists(ROOT / 'PUSH155-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"PUSH154_LIVE present={os.path.lexists(ROOT / 'PUSH154-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"PUSH153_LIVE present={os.path.lexists(ROOT / 'PUSH153-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"PUSH152_LIVE present={os.path.lexists(ROOT / 'PUSH152-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"PUSH151_LIVE present={os.path.lexists(ROOT / 'PUSH151-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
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
    check("ASSETS71-AUDIT.md present", AUDIT.is_file())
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
