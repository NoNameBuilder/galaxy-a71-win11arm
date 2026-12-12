#!/usr/bin/env python3
"""ASSETS28 snapshot tokens: df deltas/gate vs ASSETS27/STATUS32, img census
15 stat 1564672, feeds 2+symlink, mu du unchanged, reclaim dirs present
(depth1 listdir+stat only), HEAD 2bc972c (parent b6042383 PUSH111,
PUSH112 may land).
Stdlib only. No hashing, no walks/du; out/ listdir+stat only.
--seed: flip df token in tmp audit copy under tmp/phase-assets28/ -> FAIL rc1.
"""
import argparse, os, stat as statmod, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "ASSETS28-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-assets28"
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
DF_TOKEN = "DF_FREE 8757039104"
DF_FLIPPED = "DF_FREE 8757039105"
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
        ("d70cea05", "d70cea05 HEAD token"), ("d70cea05a5043b663fe39578218da6fc434b43ac", "d70cea05 full grandparent token"),
        ("b6042383", "b6042383 token"), ("b604238", "b604238 token"), ("b6042383062a6455b8b85cbc05b0f2b918824f1a", "b604238 full parent token"),
        ("2bc972c", "2bc972c HEAD token"), ("2bc972ca1fc2d0df02424020ba29d56ebafee0e0", "2bc972c full HEAD token"),
        ("cf0de379", "cf0de379 token"), ("cf0de37932b7994cd2f2f56567ccb8eaa2ecd8cd", "cf0de379 full token"),
        ("a44c0df1", "a44c0df1 token"), ("a44c0df", "a44c0df token"),
        ("049529e9523938a8b7847abbaa2f2c5e4d8ab500", "049529e full token"),
        ("9fec3005707ef52f2b2e74ff91ef5d7262f15b67", "9fec3005 full token"),
        ("cfaed56c3095fb202d6ed5aeda1cf3788b495ca4", "cfaed56c token"),
        ("PUSH108 may land", "PUSH108 may land note"), ("PUSH109 may land", "PUSH109 may land note"), ("PUSH110 may land", "PUSH110 may land note"), ("PUSH111 may land", "PUSH111 may land note"), ("PUSH112 may land", "PUSH112 may land note"),
        ("8818053120", "ASSETS27 start token"), ("8757039104-8818053120=-61014016", "arithmetic ASSETS27 start"), ("-61014016", "delta ASSETS27 start"),
        ("8817434624", "ASSETS27 end token"), ("8757039104-8817434624=-60395520", "arithmetic ASSETS27 end"), ("-60395520", "delta ASSETS27 end"),
        ("8823496704", "ASSETS26 start token"), ("8757039104-8823496704=-66457600", "arithmetic ASSETS26 start"),
        ("8822689792", "ASSETS26 end token"), ("8757039104-8822689792=-65650688", "arithmetic ASSETS26 end"),
        ("8832724992", "ASSETS25 start token"), ("8757039104-8832724992=-75685888", "arithmetic ASSETS25 start"),
        ("8828764160", "ASSETS25 end token"), ("8757039104-8828764160=-71725056", "arithmetic ASSETS25 end"),
        ("8833503232", "ASSETS24 start token"), ("8757039104-8833503232=-76464128", "arithmetic ASSETS24 start"),
        ("8836542464", "ASSETS24 end token"), ("8757039104-8836542464=-79503360", "arithmetic ASSETS24 end"),
        ("8841973760", "ASSETS23 start token"), ("8757039104-8841973760=-84934656", "arithmetic ASSETS23 start"),
        ("8839720960", "ASSETS23 end token"), ("8757039104-8839720960=-82681856", "arithmetic ASSETS23 end"),
        ("8818298880", "STATUS32 token"), ("8757039104-8818298880=-61259776", "arithmetic STATUS32"), ("-61259776", "delta STATUS32"), ("1376378880", "STATUS32 margin token"),
        ("8832253952", "STATUS31 token"), ("8757039104-8832253952=-75214848", "arithmetic STATUS31"), ("-75214848", "delta STATUS31"), ("1390333952", "STATUS31 margin token"),
        ("8838713344", "STATUS30 token"), ("8757039104-8838713344=-81674240", "arithmetic STATUS30"), ("-81674240", "delta STATUS30"), ("1396793344", "STATUS30 margin token"),
        ("8842424320", "STATUS29 token"), ("8757039104-8842424320=-85385216", "arithmetic STATUS29"), ("-85385216", "delta STATUS29"),
        ("8831356928", "STATUS28 token"), ("8757039104-8831356928=-74317824", "arithmetic STATUS28"), ("-74317824", "delta STATUS28"),
        ("8863768576", "STATUS27 token"), ("8757039104-8863768576=-106729472", "arithmetic STATUS27"), ("-106729472", "delta STATUS27"),
        ("8769126400", "STATUS26 token"), ("8757039104-8769126400=-12087296", "arithmetic STATUS26"), ("-12087296", "delta STATUS26"),
        ("7441920000", "gate token"), ("1315119104", "gate margin token"), ("8757039104-7441920000=1315119104", "arithmetic gate"), ("PASS", "gate PASS"),
        ("8740265984", "end DF token"), ("-16773120", "end delta token"), ("8740265984-8757039104=-16773120", "end arithmetic"),
        ("1298345984", "end gate margin token"), ("8740265984-7441920000=1298345984", "end arithmetic gate"),
        ("356787644", "mu du token"), ("356787644-356787644=0", "mu du arithmetic"),
        ("1564672", "size 1564672 token"), ("5b82dc20", "boot12-fd12 sha token"),
        ("5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15", "boot12-fd12 sha full"),
        ("10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d", "r09rev sha full"),
        ("IMG_COUNT 15", "IMG_COUNT 15"), ("FEEDS_COUNT 2", "FEEDS_COUNT 2"),
        ("mu_basecore-8f10084c -> mu_basecore-89034cbb", "symlink readlink token"),
        ("Mu-a71-boot-r09rev.img` PRESENT", "r09rev PRESENT"), ("Mu-a71-boot12.img` PRESENT", "boot12 PRESENT"),
        ("Mu-a71-boot12-fd12.img` PRESENT", "boot12-fd12 PRESENT"),
        ("TMPIMAGE15-AUDIT.md` PRESENT", "TMPIMAGE15 PRESENT"),
        ("STATUS33-AUDIT.md` ABSENT", "STATUS33 ABSENT"),
        ("STATUS32-AUDIT.md` PRESENT", "STATUS32 PRESENT"),
        ("TMPIMAGE14-AUDIT.md` PRESENT", "TMPIMAGE14 PRESENT"),
        ("TMPIMAGE13-AUDIT.md` PRESENT", "TMPIMAGE13 PRESENT"),
        ("TMPIMAGE12-AUDIT.md` PRESENT", "TMPIMAGE12 PRESENT"), ("TMPIMAGE11-AUDIT.md` PRESENT", "TMPIMAGE11 PRESENT"), ("1366644356", "HOLD reclaim token"),
        ("2026-12-12T20:26:37+02:00", "fd10 crossing"), ("2026-12-12T21:56:52+02:00", "drivers2 crossing"), ("2026-12-12T20:26:51+02:00", "pack10 crossing"),
        ("17.925", "hours fd10 tmp12"), ("19.429", "hours drivers2 tmp12"), ("17.929", "hours pack10 tmp12"),
        ("17.907", "hours fd10 assets25"), ("19.412", "hours drivers2 assets25"), ("17.911", "hours pack10 assets25"),
        ("17.887", "hours fd10 tmp13"), ("19.391", "hours drivers2 tmp13"), ("17.891", "hours pack10 tmp13"),
        ("17.870", "hours fd10 assets26"), ("19.375", "hours drivers2 assets26"), ("17.874", "hours pack10 assets26"),
        ("17.858", "hours fd10 tmp14"), ("19.362", "hours drivers2 tmp14"), ("17.862", "hours pack10 tmp14"),
        ("17.846", "hours fd10 assets27"), ("19.350", "hours drivers2 assets27"), ("17.850", "hours pack10 assets27"),
        ("17.836", "hours fd10 tmp15"), ("19.340", "hours drivers2 tmp15"), ("17.840", "hours pack10 tmp15"),
        ("17.824", "hours fd10 now"), ("19.328", "hours drivers2 now"), ("17.828", "hours pack10 now"),
        ("STALE_CANDIDATE_COUNT 0", "stale-0 token"), ("stale-0", "stale-0 word"),
        ("STATUS31-AUDIT.md` PRESENT", "STATUS31 PRESENT"), ("STATUS30-AUDIT.md` PRESENT", "STATUS30 PRESENT"), ("STATUS29-AUDIT.md` PRESENT", "STATUS29 PRESENT"), ("STATUS28-AUDIT.md` PRESENT", "STATUS28 PRESENT"),
        ("STATUS27-AUDIT.md` PRESENT", "STATUS27 PRESENT"), ("STATUS26-AUDIT.md` PRESENT", "STATUS26 PRESENT"),
        ("ASSETS27-AUDIT.md` PRESENT", "ASSETS27 PRESENT"), ("ASSETS26-AUDIT.md` PRESENT", "ASSETS26 PRESENT"), ("ASSETS25-AUDIT.md` PRESENT", "ASSETS25 PRESENT"), ("ASSETS24-AUDIT.md` PRESENT", "ASSETS24 PRESENT"), ("ASSETS23-AUDIT.md` PRESENT", "ASSETS23 PRESENT"), ("ASSETS22-AUDIT.md` PRESENT", "ASSETS22 PRESENT"), ("ASSETS21-AUDIT.md` PRESENT", "ASSETS21 PRESENT"), ("ASSETS20-AUDIT.md` PRESENT", "ASSETS20 PRESENT"),
        ("ASSETS19-AUDIT.md` PRESENT", "ASSETS19 PRESENT"), ("ASSETS18-AUDIT.md` PRESENT", "ASSETS18 PRESENT"),
        ("TMPIMAGE10-AUDIT.md` PRESENT", "TMPIMAGE10 PRESENT"),
        ("PUSH112-AUDIT.md` ABSENT", "PUSH112 ABSENT"),
        ("PUSH111-AUDIT.md` PRESENT", "PUSH111 PRESENT"),
        ("PUSH110-AUDIT.md` PRESENT", "PUSH110 PRESENT"),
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
    print(f"HEAD_SHORT_LIVE {h} (volatile, printed not asserted; PUSH112 may land)")
    print(f"TMPIMAGE15_LIVE present={os.path.lexists(ROOT / 'TMPIMAGE15-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"STATUS33_LIVE present={os.path.lexists(ROOT / 'STATUS33-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"STATUS32_LIVE present={os.path.lexists(ROOT / 'STATUS32-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"TMPIMAGE14_LIVE present={os.path.lexists(ROOT / 'TMPIMAGE14-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"PUSH112_LIVE present={os.path.lexists(ROOT / 'PUSH112-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"PUSH111_LIVE present={os.path.lexists(ROOT / 'PUSH111-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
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
    check("ASSETS28-AUDIT.md present", AUDIT.is_file())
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
