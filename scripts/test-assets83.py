#!/usr/bin/env python3
"""ASSETS83 snapshot tokens: df deltas/gate vs ASSETS82, img census
15 stat 1564672, feeds 2+symlink, mu du unchanged, reclaim dirs present
(depth1 listdir+stat only), HEAD 833de04f parent e2f0f378 (PUSH168 may land).
Stdlib only. No hashing, no walks/du; out/ listdir+stat only.
--seed: flip df token in tmp audit copy under tmp/phase-assets83/ -> FAIL rc1.
"""
import argparse, os, stat as statmod, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "ASSETS83-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-assets83"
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
DF_TOKEN = "DF_FREE 8352276480"
DF_FLIPPED = "DF_FREE 8352276481"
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
        ("be06d14c86055b5476bb9d2747a003d036633f9b", "be06d14 full HEAD token"), ("be06d14c", "be06d14c token"), ("be06d14", "be06d14 token"),
        ("833de04f4028ba68b1c5e0a9177dd7489f63cb5b", "833de04 full parent token"), ("833de04f", "833de04f token"), ("833de04", "833de04 token"),
        ("e2f0f378e48cb02227fdeff5a667e41b9a825358", "e2f0f378 full grandparent token"), ("e2f0f378", "e2f0f378 token"), ("e2f0f37", "e2f0f37 token"),
        ("091054c9523f6d7ae5a0162f50cc8c838f351d98", "091054c full token"), ("091054c9", "091054c9 token"), ("091054c", "091054c token"),
        ("36cbb9636f2256aaafe85f37249f2a323549e95e", "36cbb963 full token"), ("36cbb963", "36cbb963 token"), ("36cbb96", "36cbb96 token"),
        ("9c3d5ffa410b84f2a90885fe2502bff4c666758b", "9c3d5ff full token"), ("9c3d5ffa", "9c3d5ffa token"), ("9c3d5ff", "9c3d5ff token"),
        ("cc38b5bb577b829aeac3ee33512d49beff0aa393", "cc38b5b full token"), ("cc38b5bb", "cc38b5bb token"), ("cc38b5b", "cc38b5b token"),
        ("PUSH169 may land", "PUSH169 may land note"), ("PUSH168 may land", "PUSH168 may land note"), ("PUSH167 may land", "PUSH167 may land note"), ("PUSH166 may land", "PUSH166 may land note"),
        ("8361074688", "ASSETS82 start token"), ("8352276480-8361074688=-8798208", "arithmetic ASSETS82 start"), ("-8798208", "delta ASSETS82 start"), ("919154688", "ASSETS82 start margin"),
        ("8359256064", "ASSETS82 end token"), ("8352276480-8359256064=-6979584", "arithmetic ASSETS82 end"), ("-6979584", "delta ASSETS82 end"), ("917336064", "ASSETS82 end margin"),
        ("8364392448", "ASSETS81 start token"), ("8352276480-8364392448=-12115968", "arithmetic ASSETS81 start"), ("922472448", "ASSETS81 start margin"),
        ("8364212224", "ASSETS81 end token"), ("8352276480-8364212224=-11935744", "arithmetic ASSETS81 end"), ("922292224", "ASSETS81 end margin"),
        ("8369537024", "ASSETS80 start token"), ("8352276480-8369537024=-17260544", "arithmetic ASSETS80 start"), ("927617024", "ASSETS80 start margin"),
        ("8369258496", "ASSETS80 end token"), ("8352276480-8369258496=-16982016", "arithmetic ASSETS80 end"), ("927338496", "ASSETS80 end margin"),
        ("8362643456", "TMPIMAGE77 probe token"), ("8352276480-8362643456=-10366976", "arithmetic TMPIMAGE77 probe"), ("-10366976", "TMPIMAGE77 delta"), ("920723456", "TMPIMAGE77 margin"),
        ("8373923840", "TMPIMAGE76 probe token"), ("8352276480-8373923840=-21647360", "arithmetic TMPIMAGE76 probe"), ("932003840", "TMPIMAGE76 margin"),
        ("8364343296", "STATUS74 live token"), ("8352276480-8364343296=-12066816", "arithmetic STATUS74 live"), ("-12066816", "STATUS74 delta"), ("922423296", "STATUS74 margin"),
        ("8369938432", "STATUS73 live token"), ("8352276480-8369938432=-17661952", "arithmetic STATUS73 live"), ("928018432", "STATUS73 margin"),
        ("7441920000", "gate token"), ("910356480", "gate margin token"), ("8352276480-7441920000=910356480", "arithmetic gate"), ("PASS", "gate PASS"),
        ("8352006144", "end DF token"), ("-270336", "end delta token"), ("8352006144-8352276480=-270336", "end arithmetic"),
        ("910086144", "end gate margin token"), ("8352006144-7441920000=910086144", "end arithmetic gate"),
        ("8352006144-8361074688=-9068544", "end vs ASSETS82 start arithmetic"),
        ("8352006144-8359256064=-7249920", "end vs ASSETS82 end arithmetic"),
        ("single snapshots not growth evidence", "volatility token"),
        ("356787644", "mu du token"), ("356787644-356787644=0", "mu du arithmetic"),
        ("1564672", "size 1564672 token"), ("5b82dc20", "boot12-fd12 sha token"),
        ("5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15", "boot12-fd12 sha full"),
        ("10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d", "r09rev sha full"),
        ("IMG_COUNT 15", "IMG_COUNT 15"), ("FEEDS_COUNT 2", "FEEDS_COUNT 2"),
        ("mu_basecore-8f10084c -> mu_basecore-89034cbb", "symlink readlink token"),
        ("Mu-a71-boot-r09rev.img` PRESENT", "r09rev PRESENT"), ("Mu-a71-boot12.img` PRESENT", "boot12 PRESENT"),
        ("Mu-a71-boot12-fd12.img` PRESENT", "boot12-fd12 PRESENT"),
        ("TMPIMAGE79-AUDIT.md` ABSENT", "TMPIMAGE79 ABSENT"),
        ("TMPIMAGE78-AUDIT.md` PRESENT", "TMPIMAGE78 PRESENT"),
        ("TMPIMAGE77-AUDIT.md` PRESENT", "TMPIMAGE77 PRESENT"),
        ("TMPIMAGE76-AUDIT.md` PRESENT", "TMPIMAGE76 PRESENT"),
        ("STATUS75-AUDIT.md` ABSENT", "STATUS75 ABSENT"),
        ("STATUS74-AUDIT.md` PRESENT", "STATUS74 PRESENT"),
        ("STATUS73-AUDIT.md` PRESENT", "STATUS73 PRESENT"),
        ("ASSETS82-AUDIT.md` PRESENT", "ASSETS82 PRESENT"),
        ("ASSETS81-AUDIT.md` PRESENT", "ASSETS81 PRESENT"),
        ("PUSH168-AUDIT.md` PRESENT", "PUSH168 PRESENT"),
        ("PUSH167-AUDIT.md` PRESENT", "PUSH167 PRESENT"),
        ("PUSH166-AUDIT.md` PRESENT", "PUSH166 PRESENT"),
        ("1366644356", "HOLD reclaim token"),
        ("2026-12-12T20:26:37+02:00", "fd10 crossing"), ("2026-12-12T21:56:52+02:00", "drivers2 crossing"), ("2026-12-12T20:26:51+02:00", "pack10 crossing"),
        ("15.740", "hours tmpimage76 fd10"), ("17.244", "hours tmpimage76 drivers2"), ("15.744", "hours tmpimage76 pack10"),
        ("15.711", "hours tmpimage77 fd10"), ("17.215", "hours tmpimage77 drivers2"), ("15.715", "hours tmpimage77 pack10"),
        ("15.681", "hours assets82 fd10"), ("17.185", "hours assets82 drivers2"), ("15.685", "hours assets82 pack10"),
        ("15.660", "hours now fd10"), ("17.164", "hours now drivers2"), ("15.664", "hours now pack10"),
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
    print(f"HEAD_SHORT_LIVE {h} (volatile, printed not asserted; PUSH169 may land)")
    for sib in ["TMPIMAGE79-AUDIT.md","TMPIMAGE78-AUDIT.md","TMPIMAGE77-AUDIT.md","TMPIMAGE76-AUDIT.md","STATUS75-AUDIT.md","STATUS74-AUDIT.md","STATUS73-AUDIT.md","ASSETS82-AUDIT.md","ASSETS81-AUDIT.md","PUSH168-AUDIT.md","PUSH167-AUDIT.md","PUSH166-AUDIT.md"]:
        print(f"{sib.replace('-AUDIT.md','').replace('.md','')}_LIVE present={os.path.lexists(ROOT / sib)} (snapshot-or-absent, printed not asserted)")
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
    check("ASSETS83-AUDIT.md present", AUDIT.is_file())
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
