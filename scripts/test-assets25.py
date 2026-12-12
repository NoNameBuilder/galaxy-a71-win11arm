#!/usr/bin/env python3
"""ASSETS25 snapshot tokens: df deltas/gate vs ASSETS24/STATUS30, img census
15 stat 1564672, feeds 2+symlink, mu du unchanged, reclaim dirs present
(depth1 listdir+stat only), HEAD d70cea05 (parent cf0de379 PUSH109,
PUSH110 may land, PUSH111 may land).
Stdlib only. No hashing, no walks/du; out/ listdir+stat only.
--seed: flip df token in tmp audit copy under tmp/phase-assets25/ -> FAIL rc1.
"""
import argparse, os, stat as statmod, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "ASSETS25-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-assets25"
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
DF_TOKEN = "DF_FREE 8832724992"
DF_FLIPPED = "DF_FREE 8832724993"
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
        ("d70cea05", "d70cea05 HEAD token"), ("d70cea05a5043b663fe39578218da6fc434b43ac", "d70cea05 full HEAD token"),
        ("cf0de379", "cf0de379 token"), ("cf0de37932b7994cd2f2f56567ccb8eaa2ecd8cd", "cf0de379 full parent token"),
        ("a44c0df1", "a44c0df1 token"), ("a44c0df1e006649f9793c61c4b75dedd2299fe07", "a44c0df1 full grandparent token"),
        ("a44c0df", "a44c0df token"),
        ("049529e9523938a8b7847abbaa2f2c5e4d8ab500", "049529e full token"),
        ("9fec3005707ef52f2b2e74ff91ef5d7262f15b67", "9fec3005 full token"),
        ("cfaed56c3095fb202d6ed5aeda1cf3788b495ca4", "cfaed56c token"),
        ("PUSH108 may land", "PUSH108 may land note"), ("PUSH109 may land", "PUSH109 may land note"), ("PUSH110 may land", "PUSH110 may land note"), ("PUSH111 may land", "PUSH111 may land note"),
        ("8833503232", "ASSETS24 start token"), ("8832724992-8833503232=-778240", "arithmetic ASSETS24 start"), ("-778240", "delta ASSETS24 start"),
        ("8836542464", "ASSETS24 end token"), ("8832724992-8836542464=-3817472", "arithmetic ASSETS24 end"), ("-3817472", "delta ASSETS24 end"),
        ("8841973760", "ASSETS23 start token"), ("8832724992-8841973760=-9248768", "arithmetic ASSETS23 start"), ("-9248768", "delta ASSETS23 start"),
        ("8839720960", "ASSETS23 end token"), ("8832724992-8839720960=-6995968", "arithmetic ASSETS23 end"), ("-6995968", "delta ASSETS23 end"),
        ("8843567104", "ASSETS22 start token"), ("8832724992-8843567104=-10842112", "arithmetic ASSETS22 start"),
        ("8843415552", "ASSETS22 end token"), ("8832724992-8843415552=-10690560", "arithmetic ASSETS22 end"),
        ("8838713344", "STATUS30 token"), ("8832724992-8838713344=-5988352", "arithmetic STATUS30"), ("-5988352", "delta STATUS30"), ("1396793344", "STATUS30 margin token"),
        ("8842424320", "STATUS29 token"), ("8832724992-8842424320=-9699328", "arithmetic STATUS29"), ("-9699328", "delta STATUS29"),
        ("8831356928", "STATUS28 token"), ("8832724992-8831356928=1368064", "arithmetic STATUS28"), ("1368064", "delta STATUS28"),
        ("8863768576", "STATUS27 token"), ("8832724992-8863768576=-31043584", "arithmetic STATUS27"), ("-31043584", "delta STATUS27"),
        ("8769126400", "STATUS26 token"), ("8832724992-8769126400=63598592", "arithmetic STATUS26"), ("63598592", "delta STATUS26"),
        ("7441920000", "gate token"), ("1390804992", "gate margin token"), ("8832724992-7441920000=1390804992", "arithmetic gate"), ("PASS", "gate PASS"),
        ("8828764160", "end DF token"), ("-3960832", "end delta token"), ("8828764160-8832724992=-3960832", "end arithmetic"),
        ("1386844160", "end gate margin token"), ("8828764160-7441920000=1386844160", "end arithmetic gate"),
        ("356787644", "mu du token"), ("356787644-356787644=0", "mu du arithmetic"),
        ("1564672", "size 1564672 token"), ("5b82dc20", "boot12-fd12 sha token"),
        ("5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15", "boot12-fd12 sha full"),
        ("10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d", "r09rev sha full"),
        ("IMG_COUNT 15", "IMG_COUNT 15"), ("FEEDS_COUNT 2", "FEEDS_COUNT 2"),
        ("mu_basecore-8f10084c -> mu_basecore-89034cbb", "symlink readlink token"),
        ("Mu-a71-boot-r09rev.img` PRESENT", "r09rev PRESENT"), ("Mu-a71-boot12.img` PRESENT", "boot12 PRESENT"),
        ("Mu-a71-boot12-fd12.img` PRESENT", "boot12-fd12 PRESENT"),
        ("TMPIMAGE12-AUDIT.md` PRESENT", "TMPIMAGE12 PRESENT"),
        ("STATUS31-AUDIT.md` ABSENT", "STATUS31 ABSENT"),
        ("TMPIMAGE11-AUDIT.md` PRESENT", "TMPIMAGE11 PRESENT"), ("1366644356", "HOLD reclaim token"),
        ("2026-12-12T20:26:37+02:00", "fd10 crossing"), ("2026-12-12T21:56:52+02:00", "drivers2 crossing"), ("2026-12-12T20:26:51+02:00", "pack10 crossing"),
        ("18.047", "hours fd10 carried"), ("19.551", "hours drivers2 carried"), ("18.051", "hours pack10 carried"),
        ("17.925", "hours fd10 tmp12"), ("19.429", "hours drivers2 tmp12"), ("17.929", "hours pack10 tmp12"),
        ("17.907", "hours fd10 now"), ("19.412", "hours drivers2 now"), ("17.911", "hours pack10 now"),
        ("STALE_CANDIDATE_COUNT 0", "stale-0 token"), ("stale-0", "stale-0 word"),
        ("STATUS30-AUDIT.md` PRESENT", "STATUS30 PRESENT"), ("STATUS29-AUDIT.md` PRESENT", "STATUS29 PRESENT"), ("STATUS28-AUDIT.md` PRESENT", "STATUS28 PRESENT"),
        ("STATUS27-AUDIT.md` PRESENT", "STATUS27 PRESENT"), ("STATUS26-AUDIT.md` PRESENT", "STATUS26 PRESENT"),
        ("ASSETS24-AUDIT.md` PRESENT", "ASSETS24 PRESENT"), ("ASSETS23-AUDIT.md` PRESENT", "ASSETS23 PRESENT"), ("ASSETS22-AUDIT.md` PRESENT", "ASSETS22 PRESENT"), ("ASSETS21-AUDIT.md` PRESENT", "ASSETS21 PRESENT"), ("ASSETS20-AUDIT.md` PRESENT", "ASSETS20 PRESENT"),
        ("ASSETS19-AUDIT.md` PRESENT", "ASSETS19 PRESENT"), ("ASSETS18-AUDIT.md` PRESENT", "ASSETS18 PRESENT"),
        ("TMPIMAGE10-AUDIT.md` PRESENT", "TMPIMAGE10 PRESENT"),
        ("PUSH110-AUDIT.md` ABSENT", "PUSH110 ABSENT"),
        ("PUSH109-AUDIT.md` PRESENT", "PUSH109 PRESENT"), ("PUSH108-AUDIT.md` PRESENT", "PUSH108 PRESENT"), ("PUSH107-AUDIT.md` PRESENT", "PUSH107 PRESENT"),
        ("PUSH106-AUDIT.md` PRESENT", "PUSH106 PRESENT"), ("PUSH105-AUDIT.md` PRESENT", "PUSH105 PRESENT"),
        ("PUSH104-AUDIT.md` PRESENT", "PUSH104 PRESENT"),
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
    print(f"HEAD_SHORT_LIVE {h} (volatile, printed not asserted; PUSH111 may land)")
    print(f"TMPIMAGE12_LIVE present={os.path.lexists(ROOT / 'TMPIMAGE12-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"STATUS31_LIVE present={os.path.lexists(ROOT / 'STATUS31-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"STATUS30_LIVE present={os.path.lexists(ROOT / 'STATUS30-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"TMPIMAGE11_LIVE present={os.path.lexists(ROOT / 'TMPIMAGE11-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"PUSH110_LIVE present={os.path.lexists(ROOT / 'PUSH110-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"PUSH109_LIVE present={os.path.lexists(ROOT / 'PUSH109-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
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
    check("ASSETS25-AUDIT.md present", AUDIT.is_file())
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
