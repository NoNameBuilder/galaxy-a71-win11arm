#!/usr/bin/env python3
"""ASSETS56 snapshot tokens: df deltas/gate vs ASSETS55/STATUS53, img census
15 stat 1564672, feeds 2+symlink, mu du unchanged, reclaim dirs present
(depth1 listdir+stat only), HEAD 8544b4bd parent e3180cbc (PUSH141 may land).
Stdlib only. No hashing, no walks/du; out/ listdir+stat only.
--seed: flip df token in tmp audit copy under tmp/phase-assets56/ -> FAIL rc1.
"""
import argparse, os, stat as statmod, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "ASSETS56-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-assets56"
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
DF_TOKEN = "DF_FREE 8537591808"
DF_FLIPPED = "DF_FREE 8537591809"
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
        ("8544b4bd45734b124bad122a0ddce7279c72b3f9", "8544b4bd full HEAD token"), ("8544b4b", "8544b4b HEADshort token"), ("8544b4bd", "8544b4bd token"),
        ("e3180cbcbdeb660c7423fb1886c77937876f5751", "e3180cbc full parent token"), ("e3180cbc", "e3180cbc token"),
        ("81c8971ca81dbc9c36ba66bb6abccfe7f995abc1", "81c8971 full grandparent token"), ("81c8971", "81c8971 grandparent token"),
        ("64d04a4d8df5554e151c28472936edb837608dfd", "64d04a4d full carried token"), ("64d04a4d", "64d04a4d carried token"), ("64d04a4", "64d04a4 token"),
        ("d49afff77607e5071d812178de04157ae1e52f20", "d49afff7 full carried token"), ("d49afff7", "d49afff7 carried token"),
        ("PUSH141 may land", "PUSH141 may land note"), ("PUSH140 may land", "PUSH140 may land note"),
        ("8545660928", "ASSETS55 start token"), ("8537591808-8545660928=-8069120", "arithmetic ASSETS55 start"), ("-8069120", "delta ASSETS55 start"), ("1103740928", "ASSETS55 start margin"),
        ("8543604736", "ASSETS55 end token"), ("8537591808-8543604736=-6012928", "arithmetic ASSETS55 end"), ("-6012928", "delta ASSETS55 end"), ("1101684736", "ASSETS55 end margin"),
        ("8542076928", "STATUS53 start token"), ("8537591808-8542076928=-4485120", "arithmetic STATUS53 start"), ("-4485120", "delta STATUS53 start"), ("1100156928", "STATUS53 start margin"),
        ("8542060544", "STATUS53 end token"), ("8537591808-8542060544=-4468736", "arithmetic STATUS53 end"), ("-4468736", "delta STATUS53 end"), ("1100140544", "STATUS53 end margin"),
        ("8536588288", "TMPIMAGE48 probe token"), ("8537591808-8536588288=1003520", "arithmetic TMPIMAGE48 probe"), ("1003520", "delta TMPIMAGE48 probe"), ("1094668288", "TMPIMAGE48 margin token"),
        ("8544321536", "TMPIMAGE47 probe token"), ("8537591808-8544321536=-6729728", "arithmetic TMPIMAGE47 probe"), ("1102401536", "TMPIMAGE47 margin token"),
        ("8548651008", "TMPIMAGE46 probe token"), ("8537591808-8548651008=-11059200", "arithmetic TMPIMAGE46 probe"),
        ("8525123584", "ASSETS54 start token"), ("8537591808-8525123584=12468224", "arithmetic ASSETS54 start"),
        ("8547790848", "ASSETS54 end token"), ("8537591808-8547790848=-10199040", "arithmetic ASSETS54 end"),
        ("8957648896", "ASSETS53 start"), ("8957431808", "ASSETS53 end"), ("8959873024", "STATUS51 live"),
        ("7441920000", "gate token"), ("1095671808", "gate margin token"), ("8537591808-7441920000=1095671808", "arithmetic gate"), ("PASS", "gate PASS"),
        ("8535408640", "end DF token"), ("-2183168", "end delta token"), ("8535408640-8537591808=-2183168", "end arithmetic"),
        ("1093488640", "end gate margin token"), ("8535408640-7441920000=1093488640", "end arithmetic gate"),
        ("8535408640-8545660928=-10252288", "end vs ASSETS55 start arithmetic"), ("8535408640-8543604736=-8196096", "end vs ASSETS55 end arithmetic"),
        ("single snapshots not growth evidence", "volatility token"),
        ("356787644", "mu du token"), ("356787644-356787644=0", "mu du arithmetic"),
        ("1564672", "size 1564672 token"), ("5b82dc20", "boot12-fd12 sha token"),
        ("5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15", "boot12-fd12 sha full"),
        ("10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d", "r09rev sha full"),
        ("IMG_COUNT 15", "IMG_COUNT 15"), ("FEEDS_COUNT 2", "FEEDS_COUNT 2"),
        ("mu_basecore-8f10084c -> mu_basecore-89034cbb", "symlink readlink token"),
        ("Mu-a71-boot-r09rev.img` PRESENT", "r09rev PRESENT"), ("Mu-a71-boot12.img` PRESENT", "boot12 PRESENT"),
        ("Mu-a71-boot12-fd12.img` PRESENT", "boot12-fd12 PRESENT"),
        ("TMPIMAGE48-AUDIT.md` ABSENT at start", "TMPIMAGE48 ABSENT at start"),
        ("TMPIMAGE48-AUDIT.md` PRESENT at end", "TMPIMAGE48 PRESENT at end"),
        ("TMPIMAGE47-AUDIT.md` PRESENT", "TMPIMAGE47 PRESENT"),
        ("STATUS53-AUDIT.md` PRESENT at start", "STATUS53 PRESENT at start"),
        ("STATUS53-AUDIT.md` PRESENT at end", "STATUS53 PRESENT at end"),
        ("STATUS52-AUDIT.md` PRESENT", "STATUS52 PRESENT"),
        ("ASSETS55-AUDIT.md` PRESENT", "ASSETS55 PRESENT"),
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
        ("16.671", "hours fd10 tmp47"), ("18.175", "hours drivers2 tmp47"), ("16.675", "hours pack10 tmp47"),
        ("16.656", "hours fd10 assets55"), ("18.161", "hours drivers2 assets55"), ("16.660", "hours pack10 assets55"),
        ("16.622", "hours fd10 now"), ("18.126", "hours drivers2 now"), ("16.626", "hours pack10 now"),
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
    print(f"TMPIMAGE48_LIVE present={os.path.lexists(ROOT / 'TMPIMAGE48-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"STATUS53_LIVE present={os.path.lexists(ROOT / 'STATUS53-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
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
    check("ASSETS56-AUDIT.md present", AUDIT.is_file())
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
