#!/usr/bin/env python3
"""ASSETS63 snapshot tokens: df deltas/gate vs ASSETS62, img census
15 stat 1564672, feeds 2+symlink, mu du unchanged, reclaim dirs present
(depth1 listdir+stat only), HEAD 81c31db both parent 8ae011a4 (PUSH147 may land).
Stdlib only. No hashing, no walks/du; out/ listdir+stat only.
--seed: flip df token in tmp audit copy under tmp/phase-assets63/ -> FAIL rc1.
"""
import argparse, os, stat as statmod, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "ASSETS63-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-assets63"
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
DF_TOKEN = "DF_FREE 8500813824"
DF_FLIPPED = "DF_FREE 8500813825"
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
        ("81c31db69e1547977e41dd4fb9ef935fbd3b32f3", "81c31db full HEAD token"), ("81c31db", "81c31db token"), ("81c31db6", "81c31db6 token"),
        ("8ae011a4b8514125334b00d241b5fa0be702be27", "8ae011a4 full token"), ("8ae011a4", "8ae011a4 token"),
        ("1012d9218b5cd65384d8b5bf00e735eff4133cba", "1012d921 full token"), ("1012d921", "1012d921 token"),
        ("7d50c6777875c35514fdb660418dac860ac672c1", "7d50c677 full token"), ("7d50c677", "7d50c677 token"),
        ("PUSH147 may land", "PUSH147 may land note"), ("PUSH146 may land", "PUSH146 may land note"), ("PUSH145 may land", "PUSH145 may land note"),
        ("8503005184", "ASSETS62 start token"), ("8500813824-8503005184=-2191360", "arithmetic ASSETS62 start"), ("-2191360", "delta ASSETS62 start"), ("1061085184", "ASSETS62 start margin"),
        ("8503967744", "ASSETS62 end token"), ("8500813824-8503967744=-3153920", "arithmetic ASSETS62 end"), ("-3153920", "delta ASSETS62 end"), ("1062047744", "ASSETS62 end margin"),
        ("8508985344", "ASSETS61 start token"), ("8500813824-8508985344=-8171520", "arithmetic ASSETS61 start"), ("-8171520", "delta ASSETS61 start"), ("1067065344", "ASSETS61 start margin"),
        ("8504598528", "ASSETS61 end token"), ("8500813824-8504598528=-3784704", "arithmetic ASSETS61 end"), ("-3784704", "delta ASSETS61 end"), ("1062678528", "ASSETS61 end margin"),
        ("8500531200", "TMPIMAGE55 probe token"), ("8500813824-8500531200=282624", "arithmetic TMPIMAGE55 probe"), ("1058611200", "TMPIMAGE55 margin"),
        ("8503881728", "TMPIMAGE54 probe token"), ("8500813824-8503881728=-3067904", "arithmetic TMPIMAGE54 probe"), ("1061961728", "TMPIMAGE54 margin"), ("-3067904", "TMPIMAGE54 delta"),
        ("8511963136", "TMPIMAGE53 probe token"), ("8500813824-8511963136=-11149312", "arithmetic TMPIMAGE53 probe"), ("1070043136", "TMPIMAGE53 margin"),
        ("8506040320", "STATUS57 start token"), ("8500813824-8506040320=-5226496", "arithmetic STATUS57 start"), ("-5226496", "STATUS57 delta"),
        ("7441920000", "gate token"), ("1058893824", "gate margin token"), ("8500813824-7441920000=1058893824", "arithmetic gate"), ("PASS", "gate PASS"),
        ("8499716096", "end DF token"), ("-1097728", "end delta token"), ("8499716096-8500813824=-1097728", "end arithmetic"),
        ("1057796096", "end gate margin token"), ("8499716096-7441920000=1057796096", "end arithmetic gate"),
        ("8499716096-8503005184=-3289088", "end vs ASSETS62 start arithmetic"),
        ("8499716096-8503967744=-4251648", "end vs ASSETS62 end arithmetic"),
        ("single snapshots not growth evidence", "volatility token"),
        ("356787644", "mu du token"), ("356787644-356787644=0", "mu du arithmetic"),
        ("1564672", "size 1564672 token"), ("5b82dc20", "boot12-fd12 sha token"),
        ("5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15", "boot12-fd12 sha full"),
        ("10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d", "r09rev sha full"),
        ("IMG_COUNT 15", "IMG_COUNT 15"), ("FEEDS_COUNT 2", "FEEDS_COUNT 2"),
        ("mu_basecore-8f10084c -> mu_basecore-89034cbb", "symlink readlink token"),
        ("Mu-a71-boot-r09rev.img` PRESENT", "r09rev PRESENT"), ("Mu-a71-boot12.img` PRESENT", "boot12 PRESENT"),
        ("Mu-a71-boot12-fd12.img` PRESENT", "boot12-fd12 PRESENT"),
        ("TMPIMAGE55-AUDIT.md` PRESENT", "TMPIMAGE55 PRESENT"),
        ("STATUS59-AUDIT.md` ABSENT", "STATUS59 ABSENT"),
        ("TMPIMAGE54-AUDIT.md` PRESENT", "TMPIMAGE54 PRESENT"),
        ("STATUS58-AUDIT.md` PRESENT", "STATUS58 PRESENT"),
        ("ASSETS62-AUDIT.md` PRESENT", "ASSETS62 PRESENT"),
        ("PUSH147-AUDIT.md` PRESENT", "PUSH147 PRESENT"),
        ("PUSH146-AUDIT.md` PRESENT", "PUSH146 PRESENT"),
        ("PUSH145-AUDIT.md` PRESENT", "PUSH145 PRESENT"),
        ("1366644356", "HOLD reclaim token"),
        ("2026-12-12T20:26:37+02:00", "fd10 crossing"), ("2026-12-12T21:56:52+02:00", "drivers2 crossing"), ("2026-12-12T20:26:51+02:00", "pack10 crossing"),
        ("16.416", "hours tmp55"), ("17.920", "drivers2 tmp55"), ("16.420", "pack10 tmp55"),
        ("16.425", "hours assets62"), ("17.929", "drivers2 assets62"), ("16.429", "pack10 assets62"),
        ("16.392", "hours now fd10"), ("17.896", "hours now drivers2"), ("16.395", "hours now pack10"),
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
    print(f"HEAD_SHORT_LIVE {h} (volatile, printed not asserted; PUSH147 may land)")
    print(f"TMPIMAGE55_LIVE present={os.path.lexists(ROOT / 'TMPIMAGE55-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"STATUS59_LIVE present={os.path.lexists(ROOT / 'STATUS59-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"PUSH146_LIVE present={os.path.lexists(ROOT / 'PUSH146-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"PUSH147_LIVE present={os.path.lexists(ROOT / 'PUSH147-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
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
    check("ASSETS63-AUDIT.md present", AUDIT.is_file())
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
