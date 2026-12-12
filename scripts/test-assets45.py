#!/usr/bin/env python3
"""ASSETS45 snapshot tokens: df deltas/gate vs ASSETS44/TMPIMAGE34, img census
15 stat 1564672, feeds 2+symlink, mu du unchanged, reclaim dirs present
(depth1 listdir+stat only), HEAD db1a2cb (parent ff56483d, PUSH130 landed, PUSH131 may land).
Stdlib only. No hashing, no walks/du; out/ listdir+stat only.
--seed: flip df token in tmp audit copy under tmp/phase-assets45/ -> FAIL rc1.
"""
import argparse, os, stat as statmod, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "ASSETS45-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-assets45"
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
DF_TOKEN = "DF_FREE 9004843008"
DF_FLIPPED = "DF_FREE 9004843009"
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
        ("db1a2cb", "db1a2cb HEAD token"), ("db1a2cbdfe1d7bb3082b9ddee93f464afbf501fe", "db1a2cb full HEAD token"),
        ("ff56483d", "ff56483d parent token"), ("ff56483d7290681bc24d6e169fa31a1ce10124b4", "ff56483d full parent token"),
        ("18c2c157", "18c2c157 grandparent token"), ("18c2c157e88fc3a32bead2d06fbc8dc8801627df", "18c2c157 full token"),
        ("PUSH131 may land", "PUSH131 may land note"), ("PUSH130 may land", "PUSH130 may land note"), ("PUSH129 may land", "PUSH129 may land note"),
        ("9015201792", "ASSETS44 start token"), ("9004843008-9015201792=-10358784", "arithmetic ASSETS44 start"), ("-10358784", "delta ASSETS44 start"), ("1573281792", "ASSETS44 start margin token"),
        ("9014599680", "ASSETS44 end token"), ("9004843008-9014599680=-9756672", "arithmetic ASSETS44 end"), ("1572679680", "ASSETS44 end margin token"),
        ("9014657024", "TMPIMAGE34 probe token"), ("9004843008-9014657024=-9814016", "arithmetic TMPIMAGE34 probe"), ("1572737024", "TMPIMAGE34 margin token"),
        ("9017929728", "TMPIMAGE33 probe token"), ("9004843008-9017929728=-13086720", "arithmetic TMPIMAGE33 probe"), ("1576009728", "TMPIMAGE33 margin token"),
        ("9012002816", "STATUS45 live token"), ("9004843008-9012002816=-7159808", "arithmetic STATUS45 live"), ("1570082816", "STATUS45 margin token"),
        ("9020731392", "ASSETS43 start token"), ("9004843008-9020731392=-15888384", "arithmetic ASSETS43 start"),
        ("9020936192", "ASSETS43 end token"), ("9004843008-9020936192=-16093184", "arithmetic ASSETS43 end"),
        ("9020645376", "TMPIMAGE32 probe token"), ("9004843008-9020645376=-15802368", "arithmetic TMPIMAGE32 probe"), ("1578725376", "TMPIMAGE32 margin token"),
        ("9029259264", "TMPIMAGE31 probe token"), ("9004843008-9029259264=-24416256", "arithmetic TMPIMAGE31 probe"),
        ("9022808064", "STATUS44 live token"), ("9004843008-9022808064=-17965056", "arithmetic STATUS44 live"), ("1580888064", "STATUS44 margin token"),
        ("9022689280", "STATUS44 end token"), ("9004843008-9022689280=-17846272", "arithmetic STATUS44 end"),
        ("9031389184", "ASSETS42 start token"), ("9004843008-9031389184=-26546176", "arithmetic ASSETS42 start"), ("1589469184", "ASSETS42 margin token"),
        ("9055846400", "ASSETS38 start token"), ("9004843008-9055846400=-51003392", "arithmetic ASSETS38 start"), ("1613926400", "ASSETS38 margin token"),
        ("7441920000", "gate token"), ("1562923008", "gate margin token"), ("9004843008-7441920000=1562923008", "arithmetic gate"), ("PASS", "gate PASS"),
        ("9005064192", "end DF token"), ("221184", "end delta token"), ("9005064192-9004843008=221184", "end arithmetic"),
        ("1563144192", "end gate margin token"), ("9005064192-7441920000=1563144192", "end arithmetic gate"),
        ("9005064192-9015201792=-10137600", "end vs ASSETS44 start arithmetic"), ("9005064192-9014657024=-9592832", "end vs TMPIMAGE34 arithmetic"),
        ("356787644", "mu du token"), ("356787644-356787644=0", "mu du arithmetic"),
        ("1564672", "size 1564672 token"), ("5b82dc20", "boot12-fd12 sha token"),
        ("5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15", "boot12-fd12 sha full"),
        ("10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d", "r09rev sha full"),
        ("IMG_COUNT 15", "IMG_COUNT 15"), ("FEEDS_COUNT 2", "FEEDS_COUNT 2"),
        ("mu_basecore-8f10084c -> mu_basecore-89034cbb", "symlink readlink token"),
        ("Mu-a71-boot-r09rev.img` PRESENT", "r09rev PRESENT"), ("Mu-a71-boot12.img` PRESENT", "boot12 PRESENT"),
        ("Mu-a71-boot12-fd12.img` PRESENT", "boot12-fd12 PRESENT"),
        ("TMPIMAGE34-AUDIT.md` PRESENT", "TMPIMAGE34 PRESENT"),
        ("TMPIMAGE33-AUDIT.md` PRESENT", "TMPIMAGE33 PRESENT"),
        ("STATUS45-AUDIT.md` PRESENT", "STATUS45 PRESENT"),
        ("STATUS44-AUDIT.md` PRESENT", "STATUS44 PRESENT"),
        ("ASSETS44-AUDIT.md` PRESENT", "ASSETS44 PRESENT"),
        ("PUSH130-AUDIT.md` PRESENT", "PUSH130 PRESENT"),
        ("PUSH129-AUDIT.md` PRESENT", "PUSH129 PRESENT"), ("PUSH128-AUDIT.md` PRESENT", "PUSH128 PRESENT"),
        ("1366644356", "HOLD reclaim token"),
        ("2026-12-12T20:26:37+02:00", "fd10 crossing"), ("2026-12-12T21:56:52+02:00", "drivers2 crossing"), ("2026-12-12T20:26:51+02:00", "pack10 crossing"),
        ("17.236", "hours fd10 tmp33"), ("18.740", "hours drivers2 tmp33"), ("17.240", "hours pack10 tmp33"),
        ("17.228", "hours fd10 assets44"), ("18.732", "hours drivers2 assets44"), ("17.232", "hours pack10 assets44"),
        ("17.207", "hours fd10 tmp34"), ("18.712", "hours drivers2 tmp34"), ("17.211", "hours pack10 tmp34"),
        ("17.143", "hours fd10 now"), ("18.647", "hours drivers2 now"), ("17.147", "hours pack10 now"),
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
    print(f"HEAD_SHORT_LIVE {h} (volatile, printed not asserted; PUSH131 may land)")
    print(f"TMPIMAGE34_LIVE present={os.path.lexists(ROOT / 'TMPIMAGE34-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"STATUS45_LIVE present={os.path.lexists(ROOT / 'STATUS45-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"PUSH130_LIVE present={os.path.lexists(ROOT / 'PUSH130-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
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
    check("ASSETS45-AUDIT.md present", AUDIT.is_file())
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
