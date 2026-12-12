#!/usr/bin/env python3
"""ASSETS59 snapshot tokens: df deltas/gate vs ASSETS58, img census
15 stat 1564672, feeds 2+symlink, mu du unchanged, reclaim dirs present
(depth1 listdir+stat only), HEAD start a1ac6c99 end 4b9aa4e6 (PUSH143 may land).
Stdlib only. No hashing, no walks/du; out/ listdir+stat only.
--seed: flip df token in tmp audit copy under tmp/phase-assets60/ -> FAIL rc1.
"""
import argparse, os, stat as statmod, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "ASSETS60-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-assets60"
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
DF_TOKEN = "DF_FREE 8511623168"
DF_FLIPPED = "DF_FREE 8511623169"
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
        ("4b9aa4e6db3279c5b8bb3e5cb08f52ed2a922e26", "4b9aa4e6 full HEAD token"), ("4b9aa4e6", "4b9aa4e6 token"), ("4b9aa4e", "4b9aa4e token"),
        ("a1ac6c99b64872cabd0f8de4dc9bfa31a1553161", "a1ac6c99 full token"), ("a1ac6c99", "a1ac6c99 token"),
        ("8544b4bd45734b124bad122a0ddce7279c72b3f9", "8544b4bd full token"), ("8544b4bd", "8544b4bd token"),
        ("PUSH144 may land", "PUSH144 may land note"), ("PUSH143 may land", "PUSH143 may land note"), ("PUSH142 may land", "PUSH142 may land note"),
        ("8516841472", "ASSETS59 start token"), ("8511623168-8516841472=-5218304", "arithmetic ASSETS59 start"), ("-5218304", "delta ASSETS59 start"), ("1074921472", "ASSETS59 start margin"),
        ("8519208960", "ASSETS59 end token"), ("8511623168-8519208960=-7585792", "arithmetic ASSETS59 end"), ("-7585792", "delta ASSETS59 end"), ("1077288960", "ASSETS59 end margin"),
        ("8513777664", "TMPIMAGE52 probe token"), ("8511623168-8513777664=-2154496", "arithmetic TMPIMAGE52 probe"), ("1071857664", "TMPIMAGE52 margin"), ("-2154496", "TMPIMAGE52 delta"),
        ("8518135808", "TMPIMAGE51 probe token"), ("8511623168-8518135808=-6512640", "arithmetic TMPIMAGE51 probe"), ("1076215808", "TMPIMAGE51 margin"),
        ("8523534336", "TMPIMAGE50 probe token"), ("1081614336", "TMPIMAGE50 margin"),
        ("8523255808", "STATUS55 live token"), ("8511623168-8523255808=-11632640", "arithmetic STATUS55 live"), ("1081335808", "STATUS55 margin"),
        ("8520462336", "STATUS55 end token"), ("1078542336", "STATUS55 end margin"),
        ("8520306688", "ASSETS58 start token"), ("8511623168-8520306688=-8683520", "arithmetic ASSETS58 start"),
        ("8520482816", "ASSETS58 end token"),
        ("7441920000", "gate token"), ("1069703168", "gate margin token"), ("8511623168-7441920000=1069703168", "arithmetic gate"), ("PASS", "gate PASS"),
        ("8510844928", "end DF token"), ("-778240", "end delta token"), ("8510844928-8511623168=-778240", "end arithmetic"),
        ("1068924928", "end gate margin token"), ("8510844928-7441920000=1068924928", "end arithmetic gate"),
        ("8510844928-8516841472=-5996544", "end vs ASSETS59 start arithmetic"),
        ("8510844928-8519208960=-8364032", "end vs ASSETS59 end arithmetic"),
        ("single snapshots not growth evidence", "volatility token"),
        ("356787644", "mu du token"), ("356787644-356787644=0", "mu du arithmetic"),
        ("1564672", "size 1564672 token"), ("5b82dc20", "boot12-fd12 sha token"),
        ("5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15", "boot12-fd12 sha full"),
        ("10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d", "r09rev sha full"),
        ("IMG_COUNT 15", "IMG_COUNT 15"), ("FEEDS_COUNT 2", "FEEDS_COUNT 2"),
        ("mu_basecore-8f10084c -> mu_basecore-89034cbb", "symlink readlink token"),
        ("Mu-a71-boot-r09rev.img` PRESENT", "r09rev PRESENT"), ("Mu-a71-boot12.img` PRESENT", "boot12 PRESENT"),
        ("Mu-a71-boot12-fd12.img` PRESENT", "boot12-fd12 PRESENT"),
        ("TMPIMAGE52-AUDIT.md` PRESENT", "TMPIMAGE52 PRESENT"),
        ("STATUS56-AUDIT.md` PRESENT", "STATUS56 PRESENT"), ("STATUS56-AUDIT.md` ABSENT", "STATUS56 ABSENT"),
        ("TMPIMAGE51-AUDIT.md` PRESENT", "TMPIMAGE51 PRESENT"),
        ("STATUS55-AUDIT.md` PRESENT", "STATUS55 PRESENT"),
        ("ASSETS59-AUDIT.md` PRESENT", "ASSETS59 PRESENT"),
        ("ASSETS58-AUDIT.md` PRESENT", "ASSETS58 PRESENT"),
        ("PUSH144-AUDIT.md` ABSENT", "PUSH144 ABSENT"),
        ("PUSH143-AUDIT.md` PRESENT", "PUSH143 PRESENT"),
        ("PUSH142-AUDIT.md` PRESENT", "PUSH142 PRESENT"),
        ("1366644356", "HOLD reclaim token"),
        ("2026-12-12T20:26:37+02:00", "fd10 crossing"), ("2026-12-12T21:56:52+02:00", "drivers2 crossing"), ("2026-12-12T20:26:51+02:00", "pack10 crossing"),
        ("16.534", "hours tmp51"), ("18.038", "drivers2 tmp51"), ("16.538", "pack10 tmp51"),
        ("16.506", "hours tmp52"), ("18.010", "drivers2 tmp52"), ("16.510", "pack10 tmp52"),
        ("16.488", "hours now fd10"), ("17.992", "hours now drivers2"), ("16.492", "hours now pack10"),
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
    print(f"HEAD_SHORT_LIVE {h} (volatile, printed not asserted; PUSH144 may land)")
    print(f"TMPIMAGE52_LIVE present={os.path.lexists(ROOT / 'TMPIMAGE52-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"STATUS56_LIVE present={os.path.lexists(ROOT / 'STATUS56-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"PUSH143_LIVE present={os.path.lexists(ROOT / 'PUSH143-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"PUSH144_LIVE present={os.path.lexists(ROOT / 'PUSH144-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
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
    check("ASSETS60-AUDIT.md present", AUDIT.is_file())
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
