#!/usr/bin/env python3
"""ASSETS38 snapshot tokens: df deltas/gate vs ASSETS37/STATUS41, img census
15 stat 1564672, feeds 2+symlink, mu du unchanged, reclaim dirs present
(depth1 listdir+stat only), HEAD 57fc992a (parent 7e0be3d9, PUSH122 may land).
Stdlib only. No hashing, no walks/du; out/ listdir+stat only.
--seed: flip df token in tmp audit copy under tmp/phase-assets38/ -> FAIL rc1.
"""
import argparse, os, stat as statmod, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "ASSETS38-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-assets38"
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
DF_TOKEN = "DF_FREE 9055846400"
DF_FLIPPED = "DF_FREE 9055846401"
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
        ("57fc992a", "57fc992a HEAD token"), ("57fc992", "57fc992 token"), ("57fc992a9e0eb7e0fd4a42033f3d180cce5ca3e9", "57fc992a full HEAD token"),
        ("7e0be3d9", "7e0be3d9 parent token"), ("7e0be3d9ba2eb95cd1dd5998d82441c3dded0982", "7e0be3d9 full parent token"),
        ("d588535f", "d588535f token"), ("d588535", "d588535 token"), ("d588535fab70649c2aecb8de506a7b6cf8a80d44", "d588535f full token"),
        ("7c05f15", "7c05f15 token"), ("7c05f151", "7c05f151 token"), ("7c05f151f2e9d278df7400ed230eb3ccae8faa78", "7c05f151 full token"),
        ("6623a28", "6623a28 token"), ("6623a28d", "6623a28d token"), ("6623a28dc3429570888c9027a68548c1d25acddb", "6623a28 full token"),
        ("3d2d196", "3d2d196 token"), ("3d2d196c", "3d2d196c token"), ("3d2d196c99ee5a6f044ef9824cc8a3eeb1e18263", "3d2d196 full token"),
        ("d70d53a", "d70d53a token"), ("d70d53af", "d70d53af token"), ("d70d53af101727418b31ff8ac7774d4b31f17714", "d70d53a full token"),
        ("77aab12", "77aab12 token"), ("77aab120", "77aab120 token"), ("77aab12020539101096e68872dcdd302ceebc2d6", "77aab12 full token"),
        ("379080ff", "379080ff token"), ("379080f", "379080f token"), ("379080ff2e25b7c17c1b809ffc3fecaefa3c7af5", "379080ff full token"),
        ("8985352", "8985352 token"), ("89853522", "89853522 token"), ("89853522153b77d73100e099cfa066f9b43da329", "8985352 full token"),
        ("PUSH121 may land", "PUSH121 may land note"), ("PUSH122 may land", "PUSH122 may land note"),
        ("PUSH120 may land", "PUSH120 may land note"), ("PUSH119 may land", "PUSH119 may land note"), ("PUSH118 may land", "PUSH118 may land note"),
        ("9059819520", "ASSETS37 start token"), ("9055846400-9059819520=-3973120", "arithmetic ASSETS37 start"), ("-3973120", "delta ASSETS37 start"), ("1617899520", "ASSETS37 start margin token"),
        ("9059614720", "ASSETS37 end token"), ("9055846400-9059614720=-3768320", "arithmetic ASSETS37 end"), ("-3768320", "delta ASSETS37 end"), ("1617694720", "ASSETS37 end margin token"),
        ("9066606592", "ASSETS36 start token"), ("9055846400-9066606592=-10760192", "arithmetic ASSETS36 start"), ("-10760192", "delta ASSETS36 start"),
        ("9066258432", "ASSETS36 end token"), ("9055846400-9066258432=-10412032", "arithmetic ASSETS36 end"),
        ("9063702528", "STATUS40 start token"), ("9055846400-9063702528=-7856128", "arithmetic STATUS40 start"), ("1621782528", "STATUS40 margin token"),
        ("9063690240", "STATUS40 end token"), ("9055846400-9063690240=-7843840", "arithmetic STATUS40 end"), ("1621770240", "STATUS40 end margin token"),
        ("9059377152", "STATUS41 live token"), ("9055846400-9059377152=-3530752", "arithmetic STATUS41 live"), ("-3530752", "delta STATUS41 live"), ("1617457152", "STATUS41 margin token"),
        ("8766464000", "ASSETS35 start token"), ("9055846400-8766464000=289382400", "arithmetic ASSETS35 start"), ("289382400", "delta ASSETS35 start"),
        ("8766185472", "ASSETS35 end token"), ("9055846400-8766185472=289660928", "arithmetic ASSETS35 end"),
        ("8768638976", "STATUS39 start token"), ("9055846400-8768638976=287207424", "arithmetic STATUS39 start"),
        ("8768151552", "STATUS39 end token"), ("9055846400-8768151552=287694848", "arithmetic STATUS39 end"),
        ("8775995392", "STATUS38 start token"), ("9055846400-8775995392=279851008", "arithmetic STATUS38 start"), ("279851008", "delta STATUS38 start"),
        ("7441920000", "gate token"), ("1613926400", "gate margin token"), ("9055846400-7441920000=1613926400", "arithmetic gate"), ("PASS", "gate PASS"),
        ("9055375360", "end DF token"), ("-471040", "end delta token"), ("9055375360-9055846400=-471040", "end arithmetic"),
        ("1613455360", "end gate margin token"), ("9055375360-7441920000=1613455360", "end arithmetic gate"),
        ("9055375360-9059819520=-4444160", "end vs ASSETS37 start arithmetic"), ("9055375360-9059614720=-4239360", "end vs ASSETS37 end arithmetic"), ("9055375360-9063702528=-8327168", "end vs STATUS40 start arithmetic"), ("9055375360-8775995392=279379968", "end vs STATUS38 start arithmetic"),
        ("356787644", "mu du token"), ("356787644-356787644=0", "mu du arithmetic"),
        ("1564672", "size 1564672 token"), ("5b82dc20", "boot12-fd12 sha token"),
        ("5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15", "boot12-fd12 sha full"),
        ("10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d", "r09rev sha full"),
        ("IMG_COUNT 15", "IMG_COUNT 15"), ("FEEDS_COUNT 2", "FEEDS_COUNT 2"),
        ("mu_basecore-8f10084c -> mu_basecore-89034cbb", "symlink readlink token"),
        ("Mu-a71-boot-r09rev.img` PRESENT", "r09rev PRESENT"), ("Mu-a71-boot12.img` PRESENT", "boot12 PRESENT"),
        ("Mu-a71-boot12-fd12.img` PRESENT", "boot12-fd12 PRESENT"),
        ("TMPIMAGE27-AUDIT.md` PRESENT", "TMPIMAGE27 PRESENT"),
        ("TMPIMAGE26-AUDIT.md` PRESENT", "TMPIMAGE26 PRESENT"),
        ("TMPIMAGE25-AUDIT.md` PRESENT", "TMPIMAGE25 PRESENT"),
        ("TMPIMAGE24-AUDIT.md` PRESENT", "TMPIMAGE24 PRESENT"),
        ("TMPIMAGE23-AUDIT.md` PRESENT", "TMPIMAGE23 PRESENT"),
        ("STATUS41-AUDIT.md` PRESENT", "STATUS41 PRESENT"),
        ("STATUS40-AUDIT.md` PRESENT", "STATUS40 PRESENT"),
        ("STATUS39-AUDIT.md` PRESENT", "STATUS39 PRESENT"),
        ("STATUS38-AUDIT.md` PRESENT", "STATUS38 PRESENT"),
        ("ASSETS37-AUDIT.md` PRESENT", "ASSETS37 PRESENT"),
        ("ASSETS36-AUDIT.md` PRESENT", "ASSETS36 PRESENT"),
        ("ASSETS35-AUDIT.md` PRESENT", "ASSETS35 PRESENT"),
        ("ASSETS34-AUDIT.md` PRESENT", "ASSETS34 PRESENT"),
        ("ASSETS33-AUDIT.md` PRESENT", "ASSETS33 PRESENT"),
        ("ASSETS32-AUDIT.md` PRESENT", "ASSETS32 PRESENT"),
        ("ASSETS31-AUDIT.md` PRESENT", "ASSETS31 PRESENT"),
        ("ASSETS30-AUDIT.md` PRESENT", "ASSETS30 PRESENT"),
        ("ASSETS29-AUDIT.md` PRESENT", "ASSETS29 PRESENT"),
        ("ASSETS28-AUDIT.md` PRESENT", "ASSETS28 PRESENT"),
        ("RELEASE31-AUDIT.md` PRESENT", "RELEASE31 PRESENT"),
        ("RELEASE30-AUDIT.md` PRESENT", "RELEASE30 PRESENT"),
        ("1366644356", "HOLD reclaim token"),
        ("2026-12-12T20:26:37+02:00", "fd10 crossing"), ("2026-12-12T21:56:52+02:00", "drivers2 crossing"), ("2026-12-12T20:26:51+02:00", "pack10 crossing"),
        ("17.539", "hours fd10 tmp24"), ("19.043", "hours drivers2 tmp24"), ("17.543", "hours pack10 tmp24"),
        ("17.519", "hours fd10 assets36"), ("19.023", "hours drivers2 assets36"), ("17.523", "hours pack10 assets36"),
        ("17.508", "hours fd10 tmp25"), ("19.012", "hours drivers2 tmp25"), ("17.512", "hours pack10 tmp25"),
        ("17.483", "hours fd10 assets37"), ("18.987", "hours drivers2 assets37"), ("17.487", "hours pack10 assets37"),
        ("17.486", "hours fd10 tmp26"), ("18.990", "hours drivers2 tmp26"), ("17.490", "hours pack10 tmp26"),
        ("17.461", "hours fd10 tmp27"), ("18.965", "hours drivers2 tmp27"), ("17.465", "hours pack10 tmp27"),
        ("17.447", "hours fd10 now"), ("18.951", "hours drivers2 now"), ("17.451", "hours pack10 now"),
        ("STALE_CANDIDATE_COUNT 0", "stale-0 token"), ("stale-0", "stale-0 word"),
        ("PUSH122-AUDIT.md` PRESENT", "PUSH122 PRESENT"), ("PUSH121-AUDIT.md` PRESENT", "PUSH121 PRESENT"),
        ("PUSH120-AUDIT.md` PRESENT", "PUSH120 PRESENT"), ("PUSH119-AUDIT.md` PRESENT", "PUSH119 PRESENT"),
        ("PUSH118-AUDIT.md` PRESENT", "PUSH118 PRESENT"),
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
    print(f"HEAD_SHORT_LIVE {h} (volatile, printed not asserted; PUSH122 may land)")
    print(f"TMPIMAGE27_LIVE present={os.path.lexists(ROOT / 'TMPIMAGE27-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"TMPIMAGE26_LIVE present={os.path.lexists(ROOT / 'TMPIMAGE26-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"STATUS41_LIVE present={os.path.lexists(ROOT / 'STATUS41-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"TMPIMAGE25_LIVE present={os.path.lexists(ROOT / 'TMPIMAGE25-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"STATUS40_LIVE present={os.path.lexists(ROOT / 'STATUS40-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"PUSH122_LIVE present={os.path.lexists(ROOT / 'PUSH122-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"PUSH121_LIVE present={os.path.lexists(ROOT / 'PUSH121-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"PUSH120_LIVE present={os.path.lexists(ROOT / 'PUSH120-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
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
    check("ASSETS38-AUDIT.md present", AUDIT.is_file())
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
