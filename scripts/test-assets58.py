#!/usr/bin/env python3
"""ASSETS58 snapshot tokens: df deltas/gate vs ASSETS57, img census
15 stat 1564672, feeds 2+symlink, mu du unchanged, reclaim dirs present
(depth1 listdir+stat only), HEAD a1ac6c99 parent 8544b4bd (PUSH143 may land).
Stdlib only. No hashing, no walks/du; out/ listdir+stat only.
--seed: flip df token in tmp audit copy under tmp/phase-assets58/ -> FAIL rc1.
"""
import argparse, os, stat as statmod, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "ASSETS58-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-assets58"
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
DF_TOKEN = "DF_FREE 8520306688"
DF_FLIPPED = "DF_FREE 8520306689"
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
        ("a1ac6c99b64872cabd0f8de4dc9bfa31a1553161", "a1ac6c99 full HEAD token"), ("a1ac6c9", "a1ac6c9 HEADshort-as-found token"), ("a1ac6c99", "a1ac6c99 token"),
        ("8544b4bd45734b124bad122a0ddce7279c72b3f9", "8544b4bd full parent token"), ("8544b4b", "8544b4b token"), ("8544b4bd", "8544b4bd token"),
        ("e3180cbcbdeb660c7423fb1886c77937876f5751", "e3180cbc full grandparent token"), ("e3180cbc", "e3180cbc token"),
        ("81c8971ca81dbc9c36ba66bb6abccfe7f995abc1", "81c8971 full great-grandparent token"), ("81c8971", "81c8971 token"),
        ("64d04a4d", "64d04a4d carried token"), ("64d04a4", "64d04a4 token"),
        ("PUSH143 may land", "PUSH143 may land note"), ("PUSH142 may land", "PUSH142 may land note"), ("PUSH141 may land", "PUSH141 may land note"),
        ("8529702912", "ASSETS57 start token"), ("8520306688-8529702912=-9396224", "arithmetic ASSETS57 start"), ("-9396224", "delta ASSETS57 start"), ("1087782912", "ASSETS57 start margin"),
        ("8526704640", "ASSETS57 end token"), ("8520306688-8526704640=-6397952", "arithmetic ASSETS57 end"), ("-6397952", "delta ASSETS57 end"), ("1084784640", "ASSETS57 end margin"),
        ("8537591808", "ASSETS56 start token"), ("8520306688-8537591808=-17285120", "arithmetic ASSETS56 start"), ("1095671808", "ASSETS56 start margin"),
        ("8535408640", "ASSETS56 end token"), ("8520306688-8535408640=-15101952", "arithmetic ASSETS56 end"), ("1093488640", "ASSETS56 end margin"),
        ("8545660928", "ASSETS55 start token"), ("8520306688-8545660928=-25354240", "arithmetic ASSETS55 start"), ("1103740928", "ASSETS55 start margin"),
        ("8543604736", "ASSETS55 end token"), ("8520306688-8543604736=-23298048", "arithmetic ASSETS55 end"), ("1101684736", "ASSETS55 end margin"),
        ("8542076928", "STATUS53 start token"), ("8520306688-8542076928=-21770240", "arithmetic STATUS53 start"), ("1100156928", "STATUS53 start margin"),
        ("8542060544", "STATUS53 end token"), ("8520306688-8542060544=-21753856", "arithmetic STATUS53 end"), ("1100140544", "STATUS53 end margin"),
        ("8523534336", "TMPIMAGE50 probe token"), ("8520306688-8523534336=-3227648", "arithmetic TMPIMAGE50 probe"), ("1081614336", "TMPIMAGE50 margin token"), ("-3227648", "TMPIMAGE50 delta"),
        ("8529780736", "TMPIMAGE49 probe token"), ("1087860736", "TMPIMAGE49 margin token"), ("-9474048", "TMPIMAGE49 delta"),
        ("8533143552", "STATUS54 live token"), ("1091223552", "STATUS54 margin token"), ("-12836864", "STATUS54 delta"),
        ("8536588288", "TMPIMAGE48 probe token"), ("8520306688-8536588288=-16281600", "arithmetic TMPIMAGE48 probe"), ("1094668288", "TMPIMAGE48 margin token"),
        ("8544321536", "TMPIMAGE47 probe token"), ("8520306688-8544321536=-24014848", "arithmetic TMPIMAGE47 probe"), ("1102401536", "TMPIMAGE47 margin token"),
        ("8525123584", "ASSETS54 start token"), ("8520306688-8525123584=-4816896", "arithmetic ASSETS54 start"),
        ("8547790848", "ASSETS54 end token"), ("8520306688-8547790848=-27484160", "arithmetic ASSETS54 end"),
        ("7441920000", "gate token"), ("1078386688", "gate margin token"), ("8520306688-7441920000=1078386688", "arithmetic gate"), ("PASS", "gate PASS"),
        ("8520482816", "end DF token"), ("176128", "end delta token"), ("8520482816-8520306688=176128", "end arithmetic"),
        ("1078562816", "end gate margin token"), ("8520482816-7441920000=1078562816", "end arithmetic gate"),
        ("8520482816-8529702912=-9220096", "end vs ASSETS57 start arithmetic"), ("8520482816-8526704640=-6221824", "end vs ASSETS57 end arithmetic"),
        ("single snapshots not growth evidence", "volatility token"),
        ("356787644", "mu du token"), ("356787644-356787644=0", "mu du arithmetic"),
        ("1564672", "size 1564672 token"), ("5b82dc20", "boot12-fd12 sha token"),
        ("5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15", "boot12-fd12 sha full"),
        ("10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d", "r09rev sha full"),
        ("IMG_COUNT 15", "IMG_COUNT 15"), ("FEEDS_COUNT 2", "FEEDS_COUNT 2"),
        ("mu_basecore-8f10084c -> mu_basecore-89034cbb", "symlink readlink token"),
        ("Mu-a71-boot-r09rev.img` PRESENT", "r09rev PRESENT"), ("Mu-a71-boot12.img` PRESENT", "boot12 PRESENT"),
        ("Mu-a71-boot12-fd12.img` PRESENT", "boot12-fd12 PRESENT"),
        ("TMPIMAGE50-AUDIT.md` PRESENT", "TMPIMAGE50 PRESENT"),
        ("STATUS55-AUDIT.md` ABSENT at start", "STATUS55 ABSENT at start"),
        ("STATUS55-AUDIT.md` ABSENT at end", "STATUS55 ABSENT at end"),
        ("TMPIMAGE49-AUDIT.md` PRESENT", "TMPIMAGE49 PRESENT"),
        ("STATUS54-AUDIT.md` PRESENT", "STATUS54 PRESENT"),
        ("ASSETS57-AUDIT.md` PRESENT", "ASSETS57 PRESENT"),
        ("ASSETS56-AUDIT.md` PRESENT", "ASSETS56 PRESENT"),
        ("ASSETS55-AUDIT.md` PRESENT", "ASSETS55 PRESENT"),
        ("ASSETS54-AUDIT.md` PRESENT", "ASSETS54 PRESENT"),
        ("ASSETS53-AUDIT.md` PRESENT", "ASSETS53 PRESENT"),
        ("ASSETS52-AUDIT.md` PRESENT", "ASSETS52 PRESENT"),
        ("ASSETS51-AUDIT.md` PRESENT", "ASSETS51 PRESENT"),
        ("PUSH143-AUDIT.md` ABSENT", "PUSH143 ABSENT"),
        ("PUSH142-AUDIT.md` PRESENT", "PUSH142 PRESENT"),
        ("PUSH141-AUDIT.md` PRESENT", "PUSH141 PRESENT"),
        ("PUSH140-AUDIT.md` PRESENT", "PUSH140 PRESENT"),
        ("PUSH139-AUDIT.md` PRESENT", "PUSH139 PRESENT"),
        ("PUSH138-AUDIT.md` PRESENT", "PUSH138 PRESENT"),
        ("PUSH137-AUDIT.md` PRESENT", "PUSH137 PRESENT"),
        ("1366644356", "HOLD reclaim token"),
        ("2026-12-12T20:26:37+02:00", "fd10 crossing"), ("2026-12-12T21:56:52+02:00", "drivers2 crossing"), ("2026-12-12T20:26:51+02:00", "pack10 crossing"),
        ("16.671", "hours fd10 tmp47"), ("18.175", "hours drivers2 tmp47"), ("16.675", "hours pack10 tmp47"),
        ("16.656", "hours fd10 assets55"), ("18.161", "hours drivers2 assets55"), ("16.660", "hours pack10 assets55"),
        ("16.622", "hours fd10 assets56"), ("18.126", "hours drivers2 assets56"), ("16.626", "hours pack10 assets56"),
        ("16.595", "hours fd10 tmp49"), ("18.100", "hours drivers2 tmp49"), ("16.599", "hours pack10 tmp49"),
        ("16.590", "hours fd10 assets57"), ("18.094", "hours drivers2 assets57"), ("16.594", "hours pack10 assets57"),
        ("16.570", "hours fd10 tmp50"), ("18.074", "hours drivers2 tmp50"), ("16.574", "hours pack10 tmp50"),
        ("16.551", "hours fd10 now"), ("18.056", "hours drivers2 now"), ("16.555", "hours pack10 now"),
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
    print(f"HEAD_SHORT_LIVE {h} (volatile, printed not asserted; PUSH143 may land)")
    print(f"TMPIMAGE50_LIVE present={os.path.lexists(ROOT / 'TMPIMAGE50-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"STATUS55_LIVE present={os.path.lexists(ROOT / 'STATUS55-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"PUSH142_LIVE present={os.path.lexists(ROOT / 'PUSH142-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"PUSH143_LIVE present={os.path.lexists(ROOT / 'PUSH143-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"PUSH141_LIVE present={os.path.lexists(ROOT / 'PUSH141-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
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
    check("ASSETS58-AUDIT.md present", AUDIT.is_file())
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
