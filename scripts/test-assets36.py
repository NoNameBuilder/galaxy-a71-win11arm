#!/usr/bin/env python3
"""ASSETS36 snapshot tokens: df deltas/gate vs ASSETS35/STATUS39, img census
15 stat 1564672, feeds 2+symlink, mu du unchanged, reclaim dirs present
(depth1 listdir+stat only), HEAD d588535 (parent 7c05f151 PUSH119,
PUSH120 may land).
Stdlib only. No hashing, no walks/du; out/ listdir+stat only.
--seed: flip df token in tmp audit copy under tmp/phase-assets36/ -> FAIL rc1.
"""
import argparse, os, stat as statmod, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "ASSETS36-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-assets36"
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
DF_TOKEN = "DF_FREE 9066606592"
DF_FLIPPED = "DF_FREE 9066606593"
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
        ("d588535", "d588535 HEAD token"), ("d588535fab70649c2aecb8de506a7b6cf8a80d44", "d588535 full HEAD token"),
        ("7c05f15", "7c05f15 parent token"), ("7c05f151", "7c05f151 token"), ("7c05f151f2e9d278df7400ed230eb3ccae8faa78", "7c05f15 full parent token"),
        ("6623a28", "6623a28 grandparent token"), ("6623a28d", "6623a28d token"), ("6623a28dc3429570888c9027a68548c1d25acddb", "6623a28 full token"),
        ("3d2d196", "3d2d196 token"), ("3d2d196c", "3d2d196c token"), ("3d2d196c99ee5a6f044ef9824cc8a3eeb1e18263", "3d2d196 full token"),
        ("d70d53a", "d70d53a token"), ("d70d53af", "d70d53af token"), ("d70d53af101727418b31ff8ac7774d4b31f17714", "d70d53a full token"),
        ("77aab12", "77aab12 token"), ("77aab120", "77aab120 token"), ("77aab12020539101096e68872dcdd302ceebc2d6", "77aab12 full token"),
        ("379080ff", "379080ff token"), ("379080f", "379080f token"), ("379080ff2e25b7c17c1b809ffc3fecaefa3c7af5", "379080ff full token"),
        ("8985352", "8985352 token"), ("89853522", "89853522 token"), ("89853522153b77d73100e099cfa066f9b43da329", "8985352 full token"),
        ("2bc972ca", "2bc972ca token"), ("2bc972ca1fc2d0df02424020ba29d56ebafee0e0", "2bc972ca full token"),
        ("b6042383", "b6042383 token"),
        ("PUSH108 may land", "PUSH108 may land note"), ("PUSH109 may land", "PUSH109 may land note"), ("PUSH110 may land", "PUSH110 may land note"), ("PUSH111 may land", "PUSH111 may land note"), ("PUSH112 may land", "PUSH112 may land note"), ("PUSH113 may land", "PUSH113 may land note"), ("PUSH114 may land", "PUSH114 may land note"), ("PUSH115 may land", "PUSH115 may land note"), ("PUSH116 may land", "PUSH116 may land note"), ("PUSH117 may land", "PUSH117 may land note"), ("PUSH118 may land", "PUSH118 may land note"), ("PUSH119 may land", "PUSH119 may land note"), ("PUSH120 may land", "PUSH120 may land note"),
        ("8766464000", "ASSETS35 start token"), ("9066606592-8766464000=300142592", "arithmetic ASSETS35 start"), ("300142592", "delta ASSETS35 start"), ("1324544000", "ASSETS35 start margin token"),
        ("8766185472", "ASSETS35 end token"), ("9066606592-8766185472=300421120", "arithmetic ASSETS35 end"), ("300421120", "delta ASSETS35 end"), ("1324265472", "ASSETS35 end margin token"),
        ("8768638976", "STATUS39 start token"), ("9066606592-8768638976=297967616", "arithmetic STATUS39 start"), ("297967616", "delta STATUS39 start"), ("1326718976", "STATUS39 margin token"),
        ("8768151552", "STATUS39 end token"), ("9066606592-8768151552=298455040", "arithmetic STATUS39 end"), ("298455040", "delta STATUS39 end"), ("1326231552", "STATUS39 end margin token"),
        ("8775995392", "STATUS38 start token"), ("9066606592-8775995392=290611200", "arithmetic STATUS38 start"), ("290611200", "delta STATUS38 start"), ("1334075392", "STATUS38 margin token"),
        ("8775974912", "STATUS38 end token"), ("9066606592-8775974912=290631680", "arithmetic STATUS38 end"), ("290631680", "delta STATUS38 end"), ("1334054912", "STATUS38 end margin token"),
        ("8777355264", "STATUS37 token"), ("9066606592-8777355264=289251328", "arithmetic STATUS37"), ("289251328", "delta STATUS37"), ("1335435264", "STATUS37 margin token"),
        ("8786837504", "STATUS36 token"), ("9066606592-8786837504=279769088", "arithmetic STATUS36"), ("279769088", "delta STATUS36"), ("1344917504", "STATUS36 margin token"),
        ("8794652672", "STATUS35 token"), ("9066606592-8794652672=271953920", "arithmetic STATUS35"), ("271953920", "delta STATUS35"), ("1352732672", "STATUS35 margin token"),
        ("8488845312", "STATUS34 token"), ("9066606592-8488845312=577761280", "arithmetic STATUS34"), ("577761280", "delta STATUS34"), ("1046925312", "STATUS34 margin token"),
        ("7441920000", "gate token"), ("1624686592", "gate margin token"), ("9066606592-7441920000=1624686592", "arithmetic gate"), ("PASS", "gate PASS"),
        ("9066258432", "end DF token"), ("-348160", "end delta token"), ("9066258432-9066606592=-348160", "end arithmetic"),
        ("1624338432", "end gate margin token"), ("9066258432-7441920000=1624338432", "end arithmetic gate"),
        ("9066258432-8766464000=299794432", "end vs ASSETS35 start arithmetic"), ("9066258432-8766185472=300072960", "end vs ASSETS35 end arithmetic"), ("9066258432-8768638976=297619456", "end vs STATUS39 start arithmetic"), ("9066258432-8775995392=290263040", "end vs STATUS38 start arithmetic"),
        ("356787644", "mu du token"), ("356787644-356787644=0", "mu du arithmetic"),
        ("1564672", "size 1564672 token"), ("5b82dc20", "boot12-fd12 sha token"),
        ("5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15", "boot12-fd12 sha full"),
        ("10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d", "r09rev sha full"),
        ("IMG_COUNT 15", "IMG_COUNT 15"), ("FEEDS_COUNT 2", "FEEDS_COUNT 2"),
        ("mu_basecore-8f10084c -> mu_basecore-89034cbb", "symlink readlink token"),
        ("Mu-a71-boot-r09rev.img` PRESENT", "r09rev PRESENT"), ("Mu-a71-boot12.img` PRESENT", "boot12 PRESENT"),
        ("Mu-a71-boot12-fd12.img` PRESENT", "boot12-fd12 PRESENT"),
        ("TMPIMAGE24-AUDIT.md` PRESENT", "TMPIMAGE24 PRESENT"),
        ("TMPIMAGE23-AUDIT.md` PRESENT", "TMPIMAGE23 PRESENT"),
        ("TMPIMAGE22-AUDIT.md` PRESENT", "TMPIMAGE22 PRESENT"),
        ("TMPIMAGE21-AUDIT.md` PRESENT", "TMPIMAGE21 PRESENT"),
        ("TMPIMAGE20-AUDIT.md` PRESENT", "TMPIMAGE20 PRESENT"),
        ("STATUS40-AUDIT.md` ABSENT", "STATUS40 ABSENT"),
        ("STATUS39-AUDIT.md` PRESENT", "STATUS39 PRESENT"),
        ("STATUS38-AUDIT.md` PRESENT", "STATUS38 PRESENT"),
        ("STATUS37-AUDIT.md` PRESENT", "STATUS37 PRESENT"),
        ("STATUS36-AUDIT.md` PRESENT", "STATUS36 PRESENT"),
        ("STATUS35-AUDIT.md` PRESENT", "STATUS35 PRESENT"),
        ("STATUS34-AUDIT.md` PRESENT", "STATUS34 PRESENT"),
        ("TMPIMAGE19-AUDIT.md` PRESENT", "TMPIMAGE19 PRESENT"),
        ("TMPIMAGE18-AUDIT.md` PRESENT", "TMPIMAGE18 PRESENT"),
        ("TMPIMAGE17-AUDIT.md` PRESENT", "TMPIMAGE17 PRESENT"),
        ("TMPIMAGE16-AUDIT.md` PRESENT", "TMPIMAGE16 PRESENT"),
        ("STATUS33-AUDIT.md` PRESENT", "STATUS33 PRESENT"),
        ("ASSETS35-AUDIT.md` PRESENT", "ASSETS35 PRESENT"),
        ("TMPIMAGE15-AUDIT.md` PRESENT", "TMPIMAGE15 PRESENT"),
        ("STATUS32-AUDIT.md` PRESENT", "STATUS32 PRESENT"),
        ("TMPIMAGE14-AUDIT.md` PRESENT", "TMPIMAGE14 PRESENT"),
        ("TMPIMAGE13-AUDIT.md` PRESENT", "TMPIMAGE13 PRESENT"),
        ("TMPIMAGE12-AUDIT.md` PRESENT", "TMPIMAGE12 PRESENT"), ("TMPIMAGE11-AUDIT.md` PRESENT", "TMPIMAGE11 PRESENT"), ("1366644356", "HOLD reclaim token"),
        ("2026-12-12T20:26:37+02:00", "fd10 crossing"), ("2026-12-12T21:56:52+02:00", "drivers2 crossing"), ("2026-12-12T20:26:51+02:00", "pack10 crossing"),
        ("17.780", "hours fd10 tmp17"), ("19.284", "hours drivers2 tmp17"), ("17.784", "hours pack10 tmp17"),
        ("17.794", "hours fd10 assets29"), ("19.298", "hours drivers2 assets29"), ("17.798", "hours pack10 assets29"),
        ("17.814", "hours fd10 tmp16"), ("19.318", "hours drivers2 tmp16"), ("17.818", "hours pack10 tmp16"),
        ("17.746", "hours fd10 assets30"), ("19.250", "hours drivers2 assets30"), ("17.750", "hours pack10 assets30"),
        ("17.717", "hours fd10 assets31"), ("19.221", "hours drivers2 assets31"), ("17.720", "hours pack10 assets31"),
        ("17.718", "hours fd10 tmp19"), ("19.222", "hours drivers2 tmp19"), ("17.722", "hours pack10 tmp19"),
        ("17.692", "hours fd10 assets32"), ("19.196", "hours drivers2 assets32"), ("17.696", "hours pack10 assets32"),
        ("17.649", "hours fd10 assets33"), ("19.153", "hours drivers2 assets33"), ("17.653", "hours pack10 assets33"),
        ("17.612", "hours fd10 assets34"), ("19.117", "hours drivers2 assets34"), ("17.616", "hours pack10 assets34"),
        ("17.562", "hours fd10 assets35"), ("19.067", "hours drivers2 assets35"), ("17.566", "hours pack10 assets35"),
        ("17.539", "hours fd10 tmp24"), ("19.043", "hours drivers2 tmp24"), ("17.543", "hours pack10 tmp24"),
        ("17.519", "hours fd10 now"), ("19.023", "hours drivers2 now"), ("17.523", "hours pack10 now"),
        ("STALE_CANDIDATE_COUNT 0", "stale-0 token"), ("stale-0", "stale-0 word"),
        ("STATUS31-AUDIT.md` PRESENT", "STATUS31 PRESENT"), ("STATUS30-AUDIT.md` PRESENT", "STATUS30 PRESENT"), ("STATUS29-AUDIT.md` PRESENT", "STATUS29 PRESENT"), ("STATUS28-AUDIT.md` PRESENT", "STATUS28 PRESENT"),
        ("STATUS27-AUDIT.md` PRESENT", "STATUS27 PRESENT"), ("STATUS26-AUDIT.md` PRESENT", "STATUS26 PRESENT"),
        ("ASSETS34-AUDIT.md` PRESENT", "ASSETS34 PRESENT"), ("ASSETS33-AUDIT.md` PRESENT", "ASSETS33 PRESENT"), ("ASSETS32-AUDIT.md` PRESENT", "ASSETS32 PRESENT"), ("ASSETS31-AUDIT.md` PRESENT", "ASSETS31 PRESENT"), ("ASSETS30-AUDIT.md` PRESENT", "ASSETS30 PRESENT"), ("ASSETS29-AUDIT.md` PRESENT", "ASSETS29 PRESENT"), ("ASSETS28-AUDIT.md` PRESENT", "ASSETS28 PRESENT"),
        ("TMPIMAGE10-AUDIT.md` PRESENT", "TMPIMAGE10 PRESENT"),
        ("PUSH120-AUDIT.md` ABSENT", "PUSH120 ABSENT"),
        ("PUSH119-AUDIT.md` PRESENT", "PUSH119 PRESENT"),
        ("PUSH118-AUDIT.md` PRESENT", "PUSH118 PRESENT"),
        ("PUSH117-AUDIT.md` PRESENT", "PUSH117 PRESENT"),
        ("PUSH116-AUDIT.md` PRESENT", "PUSH116 PRESENT"),
        ("PUSH115-AUDIT.md` PRESENT", "PUSH115 PRESENT"), ("PUSH114-AUDIT.md` PRESENT", "PUSH114 PRESENT"), ("PUSH113-AUDIT.md` PRESENT", "PUSH113 PRESENT"),
        ("PUSH112-AUDIT.md` PRESENT", "PUSH112 PRESENT"),
        ("PUSH111-AUDIT.md` PRESENT", "PUSH111 PRESENT"), ("PUSH110-AUDIT.md` PRESENT", "PUSH110 PRESENT"),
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
    print(f"HEAD_SHORT_LIVE {h} (volatile, printed not asserted; PUSH120 may land)")
    print(f"TMPIMAGE24_LIVE present={os.path.lexists(ROOT / 'TMPIMAGE24-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"TMPIMAGE23_LIVE present={os.path.lexists(ROOT / 'TMPIMAGE23-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"STATUS40_LIVE present={os.path.lexists(ROOT / 'STATUS40-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"STATUS39_LIVE present={os.path.lexists(ROOT / 'STATUS39-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"PUSH120_LIVE present={os.path.lexists(ROOT / 'PUSH120-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"PUSH119_LIVE present={os.path.lexists(ROOT / 'PUSH119-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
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
    check("ASSETS36-AUDIT.md present", AUDIT.is_file())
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
