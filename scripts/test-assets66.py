#!/usr/bin/env python3
"""ASSETS65 snapshot tokens: df deltas/gate vs ASSETS64, img census
15 stat 1564672, feeds 2+symlink, mu du unchanged, reclaim dirs present
(depth1 listdir+stat only), HEAD f729b9c parent 81c31db6 (PUSH149 may land).
Stdlib only. No hashing, no walks/du; out/ listdir+stat only.
--seed: flip df token in tmp audit copy under tmp/phase-assets66/ -> FAIL rc1.
"""
import argparse, os, stat as statmod, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "ASSETS66-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-assets66"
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
DF_TOKEN = "DF_FREE 8472178688"
DF_FLIPPED = "DF_FREE 8472178689"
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
        ("5697ab052c771dddb8291590d781476292344283", "5697ab05 full HEAD token"), ("5697ab0", "5697ab0 token"), ("5697ab05", "5697ab05 token"),
        ("3188f0d043262e27b0ffe9d49d43cc076e34fbf2", "3188f0d full end HEAD token"), ("3188f0d", "3188f0d token"), ("3188f0d0", "3188f0d0 token"),
        ("f729b9ca40d202533dd0dbd9f7f6de445833b8fd", "f729b9ca full token"), ("f729b9ca", "f729b9ca token"),
        ("81c31db69e1547977e41dd4fb9ef935fbd3b32f3", "81c31db6 full token"), ("81c31db6", "81c31db6 token"),
        ("PUSH150 may land", "PUSH150 may land note"), ("PUSH149 may land", "PUSH149 may land note"), ("PUSH148 may land", "PUSH148 may land note"),
        ("8477016064", "ASSETS65 start token"), ("8472178688-8477016064=-4837376", "arithmetic ASSETS65 start"), ("-4837376", "delta ASSETS65 start"), ("1035096064", "ASSETS65 start margin"),
        ("8476454912", "ASSETS65 end token"), ("8472178688-8476454912=-4276224", "arithmetic ASSETS65 end"), ("-4276224", "delta ASSETS65 end"), ("1034534912", "ASSETS65 end margin"),
        ("8485138432", "ASSETS64 start token"), ("8472178688-8485138432=-12959744", "arithmetic ASSETS64 start"), ("1043218432", "ASSETS64 start margin"),
        ("8452988928", "ASSETS64 end token"), ("8472178688-8452988928=19189760", "arithmetic ASSETS64 end"), ("1011068928", "ASSETS64 end margin"),
        ("8473686016", "TMPIMAGE58 probe token"), ("8472178688-8473686016=-1507328", "arithmetic TMPIMAGE58 probe"), ("-1507328", "TMPIMAGE58 delta"), ("1031766016", "TMPIMAGE58 margin"),
        ("7441920000", "gate token"), ("1030258688", "gate margin token"), ("8472178688-7441920000=1030258688", "arithmetic gate"), ("PASS", "gate PASS"),
        ("8467398656", "end DF token"), ("-4780032", "end delta token"), ("8467398656-8472178688=-4780032", "end arithmetic"),
        ("1025478656", "end gate margin token"), ("8467398656-7441920000=1025478656", "end arithmetic gate"),
        ("8467398656-8477016064=-9617408", "end vs ASSETS65 start arithmetic"),
        ("8467398656-8476454912=-9056256", "end vs ASSETS65 end arithmetic"),
        ("8467398656-8473686016=-6287360", "end vs TMPIMAGE58 arithmetic"),
        ("single snapshots not growth evidence", "volatility token"),
        ("356787644", "mu du token"), ("356787644-356787644=0", "mu du arithmetic"),
        ("1564672", "size 1564672 token"), ("5b82dc20", "boot12-fd12 sha token"),
        ("5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15", "boot12-fd12 sha full"),
        ("10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d", "r09rev sha full"),
        ("IMG_COUNT 15", "IMG_COUNT 15"), ("FEEDS_COUNT 2", "FEEDS_COUNT 2"),
        ("mu_basecore-8f10084c -> mu_basecore-89034cbb", "symlink readlink token"),
        ("Mu-a71-boot-r09rev.img` PRESENT", "r09rev PRESENT"), ("Mu-a71-boot12.img` PRESENT", "boot12 PRESENT"),
        ("Mu-a71-boot12-fd12.img` PRESENT", "boot12-fd12 PRESENT"),
        ("TMPIMAGE58-AUDIT.md` PRESENT", "TMPIMAGE58 PRESENT"),
        ("STATUS60-AUDIT.md` PRESENT", "STATUS60 PRESENT"),
        ("ASSETS65-AUDIT.md` PRESENT", "ASSETS65 PRESENT"),
        ("PUSH150-AUDIT.md` PRESENT", "PUSH150 PRESENT end"),
        ("PUSH150-AUDIT.md` ABSENT", "PUSH150 ABSENT start"),
        ("PUSH149-AUDIT.md` PRESENT", "PUSH149 PRESENT"),
        ("PUSH148-AUDIT.md` PRESENT", "PUSH148 PRESENT"),
        ("PUSH147-AUDIT.md` PRESENT", "PUSH147 PRESENT"),
        ("PUSH146-AUDIT.md` PRESENT", "PUSH146 PRESENT"),
        ("1366644356", "HOLD reclaim token"),
        ("2026-12-12T20:26:37+02:00", "fd10 crossing"), ("2026-12-12T21:56:52+02:00", "drivers2 crossing"), ("2026-12-12T20:26:51+02:00", "pack10 crossing"),
        ("16.339", "hours assets65"), ("17.843", "drivers2 assets65"), ("16.343", "pack10 assets65"),
        ("16.308", "hours now fd10"), ("17.812", "hours now drivers2"), ("16.312", "hours now pack10"),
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
    print(f"HEAD_SHORT_LIVE {h} (volatile, printed not asserted; PUSH150 may land)")
    print(f"TMPIMAGE58_LIVE present={os.path.lexists(ROOT / 'TMPIMAGE58-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"STATUS60_LIVE present={os.path.lexists(ROOT / 'STATUS60-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"PUSH150_LIVE present={os.path.lexists(ROOT / 'PUSH150-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"PUSH149_LIVE present={os.path.lexists(ROOT / 'PUSH149-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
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
    check("ASSETS66-AUDIT.md present", AUDIT.is_file())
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
