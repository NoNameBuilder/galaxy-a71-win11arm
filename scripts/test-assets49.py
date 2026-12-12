#!/usr/bin/env python3
"""ASSETS49 snapshot tokens: df deltas/gate vs ASSETS48/TMPIMAGE39, img census
15 stat 1564672, feeds 2+symlink, mu du unchanged, reclaim dirs present
(depth1 listdir+stat only), HEAD 21f5222 (parent ce99d7d2 push133 record, PUSH136 may land).
Stdlib only. No hashing, no walks/du; out/ listdir+stat only.
--seed: flip df token in tmp audit copy under tmp/phase-assets49/ -> FAIL rc1.
"""
import argparse, os, stat as statmod, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "ASSETS49-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-assets49"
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
DF_TOKEN = "DF_FREE 8992010240"
DF_FLIPPED = "DF_FREE 8992010241"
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
        ("ce99d7d2", "ce99d7d2 parent token"), ("ce99d7d2c812f3ff5ee9bb6a31a156826d7b3618", "ce99d7d2 full parent token"),
        ("67ce7cfc", "67ce7cfc grandparent token"), ("67ce7cfc66987afd50232f12793205ddcb69a432", "67ce7cfc full grandparent token"),
        ("21f5222", "21f5222 HEADshort token"), ("21f52228", "21f52228 HEAD prefix token"), ("21f52228c47fe68576884334584304d372cc4968", "21f52228 full HEAD token"),
        ("PUSH136 may land", "PUSH136 may land note"), ("PUSH135 may land", "PUSH135 may land note"), ("PUSH134 may land", "PUSH134 may land note"),
        ("8990584832", "ASSETS48 start token"), ("8992010240-8990584832=1425408", "arithmetic ASSETS48 start"), ("1425408", "delta ASSETS48 start"), ("1548664832", "ASSETS48 start margin"),
        ("8990281728", "ASSETS48 end token"), ("8992010240-8990281728=1728512", "arithmetic ASSETS48 end"), ("1728512", "delta ASSETS48 end"), ("1519693824", "ASSETS47 end margin carried"),
        ("8989331456", "TMPIMAGE39 probe token"), ("8992010240-8989331456=2678784", "arithmetic TMPIMAGE39 probe"), ("2678784", "delta TMPIMAGE39"), ("1547411456", "TMPIMAGE39 margin token"),
        ("8993738752", "TMPIMAGE38 probe token"), ("8992010240-8993738752=-1728512", "arithmetic TMPIMAGE38 probe"), ("-1728512", "delta TMPIMAGE38"), ("1551818752", "TMPIMAGE38 margin token"),
        ("8996335616", "TMPIMAGE37 probe token"), ("8992010240-8996335616=-4325376", "arithmetic TMPIMAGE37 probe"), ("1554415616", "TMPIMAGE37 margin token"),
        ("9004142592", "TMPIMAGE36 probe token"), ("8992010240-9004142592=-12132352", "arithmetic TMPIMAGE36 probe"), ("1562222592", "TMPIMAGE36 margin token"),
        ("8999919616", "ASSETS47 start token"), ("8992010240-8999919616=-7909376", "arithmetic ASSETS47 start"),
        ("8961613824", "ASSETS47 end token"), ("8992010240-8961613824=30396416", "arithmetic ASSETS47 end"), ("30396416", "delta ASSETS47 end"),
        ("8989274112", "STATUS47 live token"), ("8992010240-8989274112=2736128", "arithmetic STATUS47 live"), ("1547354112", "STATUS47 margin token"),
        ("8989257728", "STATUS47 end token"), ("8992010240-8989257728=2752512", "arithmetic STATUS47 end"), ("1547337728", "STATUS47 end margin"),
        ("9015201792", "ASSETS44 start token"), ("8992010240-9015201792=-23191552", "arithmetic ASSETS44 start"),
        ("9012002816", "STATUS45 live token"), ("8992010240-9012002816=-19992576", "arithmetic STATUS45 live"), ("1570082816", "STATUS45 margin token"),
        ("9000046592", "STATUS46 live token"), ("8992010240-9000046592=-8036352", "arithmetic STATUS46 live"), ("1558126592", "STATUS46 margin token"),
        ("9004843008", "ASSETS45 start token"), ("8992010240-9004843008=-12832768", "arithmetic ASSETS45 start"),
        ("9005064192", "ASSETS45 end token"), ("8992010240-9005064192=-13053952", "arithmetic ASSETS45 end"),
        ("9002307584", "ASSETS46 start token"), ("8992010240-9002307584=-10297344", "arithmetic ASSETS46 start"),
        ("9001795584", "ASSETS46 end token"), ("8992010240-9001795584=-9785344", "arithmetic ASSETS46 end"),
        ("7441920000", "gate token"), ("1550090240", "gate margin token"), ("8992010240-7441920000=1550090240", "arithmetic gate"), ("PASS", "gate PASS"),
        ("8991600640", "end DF token"), ("-409600", "end delta token"), ("8991600640-8992010240=-409600", "end arithmetic"),
        ("1549680640", "end gate margin token"), ("8991600640-7441920000=1549680640", "end arithmetic gate"),
        ("8991600640-8990584832=1015808", "end vs ASSETS48 start arithmetic"), ("8991600640-8990281728=1318912", "end vs ASSETS48 end arithmetic"), ("8991600640-8989331456=2269184", "end vs TMPIMAGE39 arithmetic"), ("8991600640-8993738752=-2138112", "end vs TMPIMAGE38 arithmetic"),
        ("single snapshots not growth evidence", "volatility token"),
        ("356787644", "mu du token"), ("356787644-356787644=0", "mu du arithmetic"),
        ("1564672", "size 1564672 token"), ("5b82dc20", "boot12-fd12 sha token"),
        ("5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15", "boot12-fd12 sha full"),
        ("10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d", "r09rev sha full"),
        ("IMG_COUNT 15", "IMG_COUNT 15"), ("FEEDS_COUNT 2", "FEEDS_COUNT 2"),
        ("mu_basecore-8f10084c -> mu_basecore-89034cbb", "symlink readlink token"),
        ("Mu-a71-boot-r09rev.img` PRESENT", "r09rev PRESENT"), ("Mu-a71-boot12.img` PRESENT", "boot12 PRESENT"),
        ("Mu-a71-boot12-fd12.img` PRESENT", "boot12-fd12 PRESENT"),
        ("TMPIMAGE39-AUDIT.md` PRESENT", "TMPIMAGE39 PRESENT"),
        ("TMPIMAGE38-AUDIT.md` PRESENT", "TMPIMAGE38 PRESENT"),
        ("STATUS47-AUDIT.md` PRESENT", "STATUS47 PRESENT"),
        ("STATUS46-AUDIT.md` PRESENT", "STATUS46 PRESENT"),
        ("STATUS45-AUDIT.md` PRESENT", "STATUS45 PRESENT"),
        ("ASSETS48-AUDIT.md` PRESENT", "ASSETS48 PRESENT"),
        ("ASSETS47-AUDIT.md` PRESENT", "ASSETS47 PRESENT"),
        ("PUSH135-AUDIT.md` PRESENT", "PUSH135 PRESENT"),
        ("PUSH134-AUDIT.md` PRESENT", "PUSH134 PRESENT"),
        ("PUSH133-AUDIT.md` PRESENT", "PUSH133 PRESENT"),
        ("PUSH132-AUDIT.md` PRESENT", "PUSH132 PRESENT"),
        ("PUSH131-AUDIT.md` PRESENT", "PUSH131 PRESENT"), ("PUSH130-AUDIT.md` PRESENT", "PUSH130 PRESENT"),
        ("1366644356", "HOLD reclaim token"),
        ("2026-12-12T20:26:37+02:00", "fd10 crossing"), ("2026-12-12T21:56:52+02:00", "drivers2 crossing"), ("2026-12-12T20:26:51+02:00", "pack10 crossing"),
        ("17.040", "hours fd10 tmp38"), ("18.544", "hours drivers2 tmp38"), ("17.044", "hours pack10 tmp38"),
        ("17.012", "hours fd10 assets48"), ("18.516", "hours drivers2 assets48"), ("17.016", "hours pack10 assets48"),
        ("17.006", "hours fd10 tmp39"), ("18.511", "hours drivers2 tmp39"), ("17.010", "hours pack10 tmp39"),
        ("16.982", "hours fd10 now"), ("18.486", "hours drivers2 now"), ("16.986", "hours pack10 now"),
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
    print(f"HEAD_SHORT_LIVE {h} (volatile, printed not asserted; PUSH136 may land)")
    print(f"TMPIMAGE39_LIVE present={os.path.lexists(ROOT / 'TMPIMAGE39-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"STATUS47_LIVE present={os.path.lexists(ROOT / 'STATUS47-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"PUSH135_LIVE present={os.path.lexists(ROOT / 'PUSH135-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"PUSH134_LIVE present={os.path.lexists(ROOT / 'PUSH134-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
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
    check("ASSETS49-AUDIT.md present", AUDIT.is_file())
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
