#!/usr/bin/env python3
"""ASSETS61 snapshot tokens: df deltas/gate vs ASSETS60, img census
15 stat 1564672, feeds 2+symlink, mu du unchanged, reclaim dirs present
(depth1 listdir+stat only), HEAD 7d50c67 both (PUSH145 may land).
Stdlib only. No hashing, no walks/du; out/ listdir+stat only.
--seed: flip df token in tmp audit copy under tmp/phase-assets61/ -> FAIL rc1.
"""
import argparse, os, stat as statmod, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "ASSETS61-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-assets61"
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
DF_TOKEN = "DF_FREE 8508985344"
DF_FLIPPED = "DF_FREE 8508985345"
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
        ("7d50c6777875c35514fdb660418dac860ac672c1", "7d50c67 full HEAD token"), ("7d50c67", "7d50c67 token"), ("7d50c677", "7d50c677 token"),
        ("4b9aa4e6db3279c5b8bb3e5cb08f52ed2a922e26", "4b9aa4e6 full token"), ("4b9aa4e6", "4b9aa4e6 token"),
        ("a1ac6c99b64872cabd0f8de4dc9bfa31a1553161", "a1ac6c99 full token"), ("a1ac6c99", "a1ac6c99 token"),
        ("PUSH145 may land", "PUSH145 may land note"), ("PUSH144 may land", "PUSH144 may land note"), ("PUSH143 may land", "PUSH143 may land note"),
        ("8511623168", "ASSETS60 start token"), ("8508985344-8511623168=-2637824", "arithmetic ASSETS60 start"), ("-2637824", "delta ASSETS60 start"), ("1069703168", "ASSETS60 start margin"),
        ("8510844928", "ASSETS60 end token"), ("8508985344-8510844928=-1859584", "arithmetic ASSETS60 end"), ("-1859584", "delta ASSETS60 end"), ("1068924928", "ASSETS60 end margin"),
        ("8511963136", "TMPIMAGE53 probe token"), ("8508985344-8511963136=-2977792", "arithmetic TMPIMAGE53 probe"), ("1070043136", "TMPIMAGE53 margin"), ("-2977792", "TMPIMAGE53 delta"),
        ("8513777664", "TMPIMAGE52 probe token"), ("8508985344-8513777664=-4792320", "arithmetic TMPIMAGE52 probe"), ("1071857664", "TMPIMAGE52 margin"),
        ("8518135808", "TMPIMAGE51 probe token"), ("8508985344-8518135808=-9150464", "arithmetic TMPIMAGE51 probe"), ("1076215808", "TMPIMAGE51 margin"),
        ("8516841472", "ASSETS59 start token"), ("8508985344-8516841472=-7856128", "arithmetic ASSETS59 start"),
        ("8519208960", "ASSETS59 end token"), ("8508985344-8519208960=-10223616", "arithmetic ASSETS59 end"),
        ("8506040320", "STATUS57 start token"), ("8508985344-8506040320=2945024", "arithmetic STATUS57 start"), ("2945024", "STATUS57 delta"),
        ("7441920000", "gate token"), ("1067065344", "gate margin token"), ("8508985344-7441920000=1067065344", "arithmetic gate"), ("PASS", "gate PASS"),
        ("8504598528", "end DF token"), ("-4386816", "end delta token"), ("8504598528-8508985344=-4386816", "end arithmetic"),
        ("1062678528", "end gate margin token"), ("8504598528-7441920000=1062678528", "end arithmetic gate"),
        ("8504598528-8511623168=-7024640", "end vs ASSETS60 start arithmetic"),
        ("8504598528-8510844928=-6246400", "end vs ASSETS60 end arithmetic"),
        ("single snapshots not growth evidence", "volatility token"),
        ("356787644", "mu du token"), ("356787644-356787644=0", "mu du arithmetic"),
        ("1564672", "size 1564672 token"), ("5b82dc20", "boot12-fd12 sha token"),
        ("5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15", "boot12-fd12 sha full"),
        ("10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d", "r09rev sha full"),
        ("IMG_COUNT 15", "IMG_COUNT 15"), ("FEEDS_COUNT 2", "FEEDS_COUNT 2"),
        ("mu_basecore-8f10084c -> mu_basecore-89034cbb", "symlink readlink token"),
        ("Mu-a71-boot-r09rev.img` PRESENT", "r09rev PRESENT"), ("Mu-a71-boot12.img` PRESENT", "boot12 PRESENT"),
        ("Mu-a71-boot12-fd12.img` PRESENT", "boot12-fd12 PRESENT"),
        ("TMPIMAGE53-AUDIT.md` PRESENT", "TMPIMAGE53 PRESENT"),
        ("STATUS57-AUDIT.md` PRESENT", "STATUS57 PRESENT"), ("STATUS57-AUDIT.md` ABSENT", "STATUS57 ABSENT"),
        ("TMPIMAGE52-AUDIT.md` PRESENT", "TMPIMAGE52 PRESENT"),
        ("STATUS56-AUDIT.md` PRESENT", "STATUS56 PRESENT"),
        ("ASSETS60-AUDIT.md` PRESENT", "ASSETS60 PRESENT"),
        ("PUSH145-AUDIT.md` ABSENT", "PUSH145 ABSENT"),
        ("PUSH144-AUDIT.md` PRESENT", "PUSH144 PRESENT"),
        ("PUSH143-AUDIT.md` PRESENT", "PUSH143 PRESENT"),
        ("1366644356", "HOLD reclaim token"),
        ("2026-12-12T20:26:37+02:00", "fd10 crossing"), ("2026-12-12T21:56:52+02:00", "drivers2 crossing"), ("2026-12-12T20:26:51+02:00", "pack10 crossing"),
        ("16.474", "hours tmp53"), ("17.978", "drivers2 tmp53"), ("16.478", "pack10 tmp53"),
        ("16.506", "hours tmp52"), ("18.010", "drivers2 tmp52"), ("16.510", "pack10 tmp52"),
        ("16.458", "hours now fd10"), ("17.962", "hours now drivers2"), ("16.462", "hours now pack10"),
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
    print(f"HEAD_SHORT_LIVE {h} (volatile, printed not asserted; PUSH145 may land)")
    print(f"TMPIMAGE53_LIVE present={os.path.lexists(ROOT / 'TMPIMAGE53-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"STATUS57_LIVE present={os.path.lexists(ROOT / 'STATUS57-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"PUSH144_LIVE present={os.path.lexists(ROOT / 'PUSH144-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"PUSH145_LIVE present={os.path.lexists(ROOT / 'PUSH145-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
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
    check("ASSETS61-AUDIT.md present", AUDIT.is_file())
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
