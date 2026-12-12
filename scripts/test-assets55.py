#!/usr/bin/env python3
"""ASSETS55 snapshot tokens: df deltas/gate vs ASSETS54/STATUS52, img census
15 stat 1564672, feeds 2+symlink, mu du unchanged, reclaim dirs present
(depth1 listdir+stat only), HEAD e3180cbc parent 81c8971 (PUSH141 may land).
Stdlib only. No hashing, no walks/du; out/ listdir+stat only.
--seed: flip df token in tmp audit copy under tmp/phase-assets55/ -> FAIL rc1.
"""
import argparse, os, stat as statmod, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "ASSETS55-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-assets55"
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
DF_TOKEN = "DF_FREE 8545660928"
DF_FLIPPED = "DF_FREE 8545660929"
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
        ("e3180cbcbdeb660c7423fb1886c77937876f5751", "e3180cbc full HEAD token"), ("e3180cb", "e3180cb HEADshort token"), ("e3180cbc", "e3180cbc token"),
        ("81c8971ca81dbc9c36ba66bb6abccfe7f995abc1", "81c8971 full parent token"), ("81c8971", "81c8971 parent token"),
        ("64d04a4d8df5554e151c28472936edb837608dfd", "64d04a4d full grandparent token"), ("64d04a4d", "64d04a4d grandparent token"), ("64d04a4", "64d04a4 token"),
        ("d49afff77607e5071d812178de04157ae1e52f20", "d49afff7 full carried token"), ("d49afff7", "d49afff7 carried token"),
        ("PUSH141 may land", "PUSH141 may land note"), ("PUSH140 may land", "PUSH140 may land note"),
        ("8525123584", "ASSETS54 start token"), ("8545660928-8525123584=20537344", "arithmetic ASSETS54 start"), ("20537344", "delta ASSETS54 start"), ("1083203584", "ASSETS54 start margin"),
        ("8547790848", "ASSETS54 end token"), ("8545660928-8547790848=-2129920", "arithmetic ASSETS54 end"), ("-2129920", "delta ASSETS54 end"), ("1105870848", "ASSETS54 end margin"),
        ("8957648896", "ASSETS53 start token"), ("8545660928-8957648896=-411987968", "arithmetic ASSETS53 start"), ("1515728896", "ASSETS53 start margin"),
        ("8957431808", "ASSETS53 end token"), ("8545660928-8957431808=-411770880", "arithmetic ASSETS53 end"), ("1515511808", "ASSETS53 end margin"),
        ("8547127296", "STATUS52 start token"), ("8545660928-8547127296=-1466368", "arithmetic STATUS52 start"), ("1105207296", "STATUS52 start margin"),
        ("8546234368", "STATUS52 end token"), ("8545660928-8546234368=-573440", "arithmetic STATUS52 end"), ("1104314368", "STATUS52 end margin"),
        ("8548651008", "TMPIMAGE46 probe token"), ("8545660928-8548651008=-2990080", "arithmetic TMPIMAGE46 probe"), ("1106731008", "TMPIMAGE46 margin token"),
        ("8544321536", "TMPIMAGE47 probe token"), ("8545660928-8544321536=1339392", "arithmetic TMPIMAGE47 probe"), ("1102401536", "TMPIMAGE47 margin token"),
        ("8959873024", "STATUS51 live token"), ("8545660928-8959873024=-414212096", "arithmetic STATUS51 live"), ("1517953024", "STATUS51 margin token"),
        ("7441920000", "gate token"), ("1103740928", "gate margin token"), ("8545660928-7441920000=1103740928", "arithmetic gate"), ("PASS", "gate PASS"),
        ("8543604736", "end DF token"), ("-2056192", "end delta token"), ("8543604736-8545660928=-2056192", "end arithmetic"),
        ("1101684736", "end gate margin token"), ("8543604736-7441920000=1101684736", "end arithmetic gate"),
        ("8543604736-8525123584=18481152", "end vs ASSETS54 start arithmetic"), ("8543604736-8547790848=-4186112", "end vs ASSETS54 end arithmetic"),
        ("single snapshots not growth evidence", "volatility token"),
        ("356787644", "mu du token"), ("356787644-356787644=0", "mu du arithmetic"),
        ("1564672", "size 1564672 token"), ("5b82dc20", "boot12-fd12 sha token"),
        ("5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15", "boot12-fd12 sha full"),
        ("10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d", "r09rev sha full"),
        ("IMG_COUNT 15", "IMG_COUNT 15"), ("FEEDS_COUNT 2", "FEEDS_COUNT 2"),
        ("mu_basecore-8f10084c -> mu_basecore-89034cbb", "symlink readlink token"),
        ("Mu-a71-boot-r09rev.img` PRESENT", "r09rev PRESENT"), ("Mu-a71-boot12.img` PRESENT", "boot12 PRESENT"),
        ("Mu-a71-boot12-fd12.img` PRESENT", "boot12-fd12 PRESENT"),
        ("TMPIMAGE47-AUDIT.md` ABSENT at start", "TMPIMAGE47 ABSENT at start"),
        ("TMPIMAGE47-AUDIT.md` PRESENT at end", "TMPIMAGE47 PRESENT at end"),
        ("TMPIMAGE46-AUDIT.md` PRESENT", "TMPIMAGE46 PRESENT"),
        ("STATUS52-AUDIT.md` PRESENT at start", "STATUS52 PRESENT at start"),
        ("STATUS52-AUDIT.md` PRESENT at end", "STATUS52 PRESENT at end"),
        ("STATUS51-AUDIT.md` PRESENT", "STATUS51 PRESENT"),
        ("ASSETS54-AUDIT.md` PRESENT", "ASSETS54 PRESENT"),
        ("ASSETS53-AUDIT.md` PRESENT", "ASSETS53 PRESENT"),
        ("ASSETS52-AUDIT.md` PRESENT", "ASSETS52 PRESENT"),
        ("ASSETS51-AUDIT.md` PRESENT", "ASSETS51 PRESENT"),
        ("PUSH141-AUDIT.md` ABSENT", "PUSH141 ABSENT"),
        ("PUSH140-AUDIT.md` PRESENT", "PUSH140 PRESENT"),
        ("PUSH139-AUDIT.md` PRESENT", "PUSH139 PRESENT"),
        ("PUSH138-AUDIT.md` PRESENT", "PUSH138 PRESENT"),
        ("PUSH137-AUDIT.md` PRESENT", "PUSH137 PRESENT"),
        ("1366644356", "HOLD reclaim token"),
        ("2026-12-12T20:26:37+02:00", "fd10 crossing"), ("2026-12-12T21:56:52+02:00", "drivers2 crossing"), ("2026-12-12T20:26:51+02:00", "pack10 crossing"),
        ("16.698", "hours fd10 assets54"), ("18.202", "hours drivers2 assets54"), ("16.702", "hours pack10 assets54"),
        ("16.704", "hours fd10 tmp46"), ("18.209", "hours drivers2 tmp46"), ("16.708", "hours pack10 tmp46"),
        ("16.656", "hours fd10 now"), ("18.161", "hours drivers2 now"), ("16.660", "hours pack10 now"),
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
    print(f"HEAD_SHORT_LIVE {h} (volatile, printed not asserted; PUSH141 may land)")
    print(f"TMPIMAGE47_LIVE present={os.path.lexists(ROOT / 'TMPIMAGE47-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"STATUS52_LIVE present={os.path.lexists(ROOT / 'STATUS52-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"PUSH140_LIVE present={os.path.lexists(ROOT / 'PUSH140-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"PUSH141_LIVE present={os.path.lexists(ROOT / 'PUSH141-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"PUSH139_LIVE present={os.path.lexists(ROOT / 'PUSH139-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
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
    check("ASSETS55-AUDIT.md present", AUDIT.is_file())
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True); seed_path = SCRATCH / "seed-audit.md"
        seed_path.write_text(audit_text.replace(DF_TOKEN, DF_FLIPPED))
        print(f"SEED audit copy={seed_path} flipped df token {DF_TOKEN}->{DF_FLIPPED} (all occurrences in copy)")
        try: verify(seed_path.read_text(errors="replace"))
        finally:
            seed_path.unlink(missing_ok=True)
            try: SCRATCH.rmdir()
            except OSError: pass
        print(f"RESULT {'PASS' if not FAILS else 'FAIL'} {CHECKS - len(FAILS)}/{CHECKS} seed rc1 expected={bool(FAILS)}")
        return 1 if FAILS else 0
    verify(audit_text); print(f"RESULT {'PASS' if not FAILS else 'FAIL'} {CHECKS - len(FAILS)}/{CHECKS}")
    return 0 if not FAILS else 1
if __name__ == "__main__": sys.exit(main())
