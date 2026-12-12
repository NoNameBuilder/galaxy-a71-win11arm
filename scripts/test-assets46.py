#!/usr/bin/env python3
"""ASSETS46 snapshot tokens: df deltas/gate vs ASSETS45/TMPIMAGE36, img census
15 stat 1564672, feeds 2+symlink, mu du unchanged, reclaim dirs present
(depth1 listdir+stat only), HEAD 79b8ffe (parent 6fddf1ff push130 record, PUSH132 may land).
Stdlib only. No hashing, no walks/du; out/ listdir+stat only.
--seed: flip df token in tmp audit copy under tmp/phase-assets46/ -> FAIL rc1.
"""
import argparse, os, stat as statmod, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "ASSETS46-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-assets46"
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
DF_TOKEN = "DF_FREE 9002307584"
DF_FLIPPED = "DF_FREE 9002307585"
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
        ("79b8ffe", "79b8ffe HEADshort-as-found token"), ("79b8ffe5996e591fda3bd304638d98c3d291a3cd", "79b8ffe full HEAD token"),
        ("6fddf1f", "6fddf1f parent token"), ("6fddf1ff67c655cfd2b5851734c6d0db7f347e01", "6fddf1f full parent token"),
        ("db1a2cbd", "db1a2cbd grandparent token"), ("db1a2cbdfe1d7bb3082b9ddee93f464afbf501fe", "db1a2cbd full token"),
        ("PUSH132 may land", "PUSH132 may land note"), ("PUSH131 may land", "PUSH131 may land note"), ("PUSH130 may land", "PUSH130 may land note"),
        ("9004843008", "ASSETS45 start token"), ("9002307584-9004843008=-2535424", "arithmetic ASSETS45 start"), ("-2535424", "delta ASSETS45 start"), ("1562923008", "ASSETS45 start margin token"),
        ("9005064192", "ASSETS45 end token"), ("9002307584-9005064192=-2756608", "arithmetic ASSETS45 end"), ("1563144192", "ASSETS45 end margin token"),
        ("9004142592", "TMPIMAGE36 probe token"), ("9002307584-9004142592=-1835008", "arithmetic TMPIMAGE36 probe"), ("1562222592", "TMPIMAGE36 margin token"),
        ("9011712000", "TMPIMAGE35 probe token"), ("9002307584-9011712000=-9404416", "arithmetic TMPIMAGE35 probe"), ("1569792000", "TMPIMAGE35 margin token"),
        ("9014657024", "TMPIMAGE34 probe token"), ("9002307584-9014657024=-12349440", "arithmetic TMPIMAGE34 probe"), ("1572737024", "TMPIMAGE34 margin token"),
        ("9017929728", "TMPIMAGE33 probe token"), ("9002307584-9017929728=-15622144", "arithmetic TMPIMAGE33 probe"),
        ("9012002816", "STATUS45 live token"), ("9002307584-9012002816=-9695232", "arithmetic STATUS45 live"), ("1570082816", "STATUS45 margin token"),
        ("9015201792", "ASSETS44 start token"), ("9002307584-9015201792=-12894208", "arithmetic ASSETS44 start"),
        ("9014599680", "ASSETS44 end token"), ("9002307584-9014599680=-12292096", "arithmetic ASSETS44 end"),
        ("9020731392", "ASSETS43 start token"), ("9002307584-9020731392=-18423808", "arithmetic ASSETS43 start"),
        ("9022808064", "STATUS44 live token"), ("9002307584-9022808064=-20500480", "arithmetic STATUS44 live"),
        ("9031389184", "ASSETS42 start token"), ("9002307584-9031389184=-29081600", "arithmetic ASSETS42 start"),
        ("9055846400", "ASSETS38 start token"), ("9002307584-9055846400=-53538816", "arithmetic ASSETS38 start"),
        ("7441920000", "gate token"), ("1560387584", "gate margin token"), ("9002307584-7441920000=1560387584", "arithmetic gate"), ("PASS", "gate PASS"),
        ("9001795584", "end DF token"), ("-512000", "end delta token"), ("9001795584-9002307584=-512000", "end arithmetic"),
        ("1559875584", "end gate margin token"), ("9001795584-7441920000=1559875584", "end arithmetic gate"),
        ("9001795584-9004843008=-3047424", "end vs ASSETS45 start arithmetic"), ("9001795584-9005064192=-3268608", "end vs ASSETS45 end arithmetic"), ("9001795584-9004142592=-2347008", "end vs TMPIMAGE36 arithmetic"),
        ("356787644", "mu du token"), ("356787644-356787644=0", "mu du arithmetic"),
        ("1564672", "size 1564672 token"), ("5b82dc20", "boot12-fd12 sha token"),
        ("5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15", "boot12-fd12 sha full"),
        ("10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d", "r09rev sha full"),
        ("IMG_COUNT 15", "IMG_COUNT 15"), ("FEEDS_COUNT 2", "FEEDS_COUNT 2"),
        ("mu_basecore-8f10084c -> mu_basecore-89034cbb", "symlink readlink token"),
        ("Mu-a71-boot-r09rev.img` PRESENT", "r09rev PRESENT"), ("Mu-a71-boot12.img` PRESENT", "boot12 PRESENT"),
        ("Mu-a71-boot12-fd12.img` PRESENT", "boot12-fd12 PRESENT"),
        ("TMPIMAGE36-AUDIT.md` PRESENT", "TMPIMAGE36 PRESENT"),
        ("TMPIMAGE35-AUDIT.md` PRESENT", "TMPIMAGE35 PRESENT"),
        ("TMPIMAGE34-AUDIT.md` PRESENT", "TMPIMAGE34 PRESENT"),
        ("STATUS45-AUDIT.md` PRESENT", "STATUS45 PRESENT"),
        ("ASSETS45-AUDIT.md` PRESENT", "ASSETS45 PRESENT"),
        ("PUSH131-AUDIT.md` PRESENT", "PUSH131 PRESENT"),
        ("PUSH130-AUDIT.md` PRESENT", "PUSH130 PRESENT"),
        ("PUSH129-AUDIT.md` PRESENT", "PUSH129 PRESENT"), ("PUSH128-AUDIT.md` PRESENT", "PUSH128 PRESENT"),
        ("PUSH132-AUDIT.md` ABSENT", "PUSH132 ABSENT"),
        ("1366644356", "HOLD reclaim token"),
        ("2026-12-12T20:26:37+02:00", "fd10 crossing"), ("2026-12-12T21:56:52+02:00", "drivers2 crossing"), ("2026-12-12T20:26:51+02:00", "pack10 crossing"),
        ("17.148", "hours fd10 tmp35"), ("18.652", "hours drivers2 tmp35"), ("17.151", "hours pack10 tmp35"),
        ("17.143", "hours fd10 assets45"), ("18.647", "hours drivers2 assets45"), ("17.147", "hours pack10 assets45"),
        ("17.115", "hours fd10 tmp36"), ("18.619", "hours drivers2 tmp36"), ("17.119", "hours pack10 tmp36"),
        ("17.104", "hours fd10 now"), ("18.608", "hours drivers2 now"), ("17.108", "hours pack10 now"),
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
    print(f"HEAD_SHORT_LIVE {h} (volatile, printed not asserted; PUSH132 may land)")
    print(f"TMPIMAGE36_LIVE present={os.path.lexists(ROOT / 'TMPIMAGE36-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"STATUS45_LIVE present={os.path.lexists(ROOT / 'STATUS45-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"PUSH131_LIVE present={os.path.lexists(ROOT / 'PUSH131-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"PUSH132_LIVE present={os.path.lexists(ROOT / 'PUSH132-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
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
    check("ASSETS46-AUDIT.md present", AUDIT.is_file())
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
