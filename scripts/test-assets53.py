#!/usr/bin/env python3
"""ASSETS53 snapshot tokens: df deltas/gate vs ASSETS52/STATUS50, img census
15 stat 1564672, feeds 2+symlink, mu du unchanged, reclaim dirs present
(depth1 listdir+stat only), HEAD 81c8971 (parent 64d04a4d push137 record, PUSH139 may land).
Stdlib only. No hashing, no walks/du; out/ listdir+stat only.
--seed: flip df token in tmp audit copy under tmp/phase-assets53/ -> FAIL rc1.
"""
import argparse, os, stat as statmod, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "ASSETS53-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-assets53"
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
DF_TOKEN = "DF_FREE 8957648896"
DF_FLIPPED = "DF_FREE 8957648897"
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
        ("81c8971ca81dbc9c36ba66bb6abccfe7f995abc1", "81c8971 full HEAD token"), ("81c8971", "81c8971 HEADshort token"),
        ("64d04a4d8df5554e151c28472936edb837608dfd", "64d04a4d full parent token"), ("64d04a4d", "64d04a4d parent token"), ("64d04a4", "64d04a4 token"),
        ("d49afff77607e5071d812178de04157ae1e52f20", "d49afff7 full grandparent token"), ("d49afff7", "d49afff7 grandparent token"),
        ("PUSH139 may land", "PUSH139 may land note"), ("PUSH138 may land", "PUSH138 may land note"),
        ("8961400832", "ASSETS52 start token"), ("8957648896-8961400832=-3751936", "arithmetic ASSETS52 start"), ("-3751936", "delta ASSETS52 start"), ("1519480832", "ASSETS52 start margin"),
        ("8960757760", "ASSETS52 end token"), ("8957648896-8960757760=-3108864", "arithmetic ASSETS52 end"), ("-3108864", "delta ASSETS52 end"), ("1518837760", "ASSETS52 end margin"),
        ("8976658432", "ASSETS51 start token"), ("8957648896-8976658432=-19009536", "arithmetic ASSETS51 start"), ("1534738432", "ASSETS51 start margin"),
        ("8969986048", "ASSETS51 end token"), ("8957648896-8969986048=-12337152", "arithmetic ASSETS51 end"), ("1528066048", "ASSETS51 end margin"),
        ("8995160064", "ASSETS50 start token"), ("8957648896-8995160064=-37511168", "arithmetic ASSETS50 start"), ("1553240064", "ASSETS50 start margin"),
        ("8991375360", "ASSETS50 end token"), ("8957648896-8991375360=-33726464", "arithmetic ASSETS50 end"), ("1549455360", "ASSETS50 end margin"),
        ("8992010240", "ASSETS49 start token"), ("8957648896-8992010240=-34361344", "arithmetic ASSETS49 start"), ("1550090240", "ASSETS49 start margin"),
        ("8964255744", "STATUS50 live token"), ("8957648896-8964255744=-6606848", "arithmetic STATUS50 live"), ("1522335744", "STATUS50 margin token"), ("-6606848", "delta STATUS50 live"),
        ("8962940928", "TMPIMAGE44 probe token"), ("8957648896-8962940928=-5292032", "arithmetic TMPIMAGE44 probe"), ("1521020928", "TMPIMAGE44 margin token"),
        ("8968187904", "TMPIMAGE43 probe token"), ("8957648896-8968187904=-10539008", "arithmetic TMPIMAGE43 probe"), ("1526267904", "TMPIMAGE43 margin token"),
        ("8974204928", "TMPIMAGE42 probe token"), ("8957648896-8974204928=-16556032", "arithmetic TMPIMAGE42 probe"), ("1532284928", "TMPIMAGE42 margin token"),
        ("8980123648", "STATUS49 live token"), ("8957648896-8980123648=-22474752", "arithmetic STATUS49 live"), ("1538203648", "STATUS49 margin token"),
        ("7441920000", "gate token"), ("1515728896", "gate margin token"), ("8957648896-7441920000=1515728896", "arithmetic gate"), ("PASS", "gate PASS"),
        ("8957431808", "end DF token"), ("-217088", "end delta token"), ("8957431808-8957648896=-217088", "end arithmetic"),
        ("1515511808", "end gate margin token"), ("8957431808-7441920000=1515511808", "end arithmetic gate"),
        ("8957431808-8961400832=-3969024", "end vs ASSETS52 start arithmetic"), ("8957431808-8960757760=-3325952", "end vs ASSETS52 end arithmetic"), ("8957431808-8964255744=-6823936", "end vs STATUS50 arithmetic"), ("8957431808-8962940928=-5509120", "end vs TMPIMAGE44 arithmetic"),
        ("single snapshots not growth evidence", "volatility token"),
        ("356787644", "mu du token"), ("356787644-356787644=0", "mu du arithmetic"),
        ("1564672", "size 1564672 token"), ("5b82dc20", "boot12-fd12 sha token"),
        ("5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15", "boot12-fd12 sha full"),
        ("10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d", "r09rev sha full"),
        ("IMG_COUNT 15", "IMG_COUNT 15"), ("FEEDS_COUNT 2", "FEEDS_COUNT 2"),
        ("mu_basecore-8f10084c -> mu_basecore-89034cbb", "symlink readlink token"),
        ("Mu-a71-boot-r09rev.img` PRESENT", "r09rev PRESENT"), ("Mu-a71-boot12.img` PRESENT", "boot12 PRESENT"),
        ("Mu-a71-boot12-fd12.img` PRESENT", "boot12-fd12 PRESENT"),
        ("TMPIMAGE45-AUDIT.md` ABSENT", "TMPIMAGE45 ABSENT"),
        ("TMPIMAGE44-AUDIT.md` PRESENT", "TMPIMAGE44 PRESENT"),
        ("TMPIMAGE43-AUDIT.md` PRESENT", "TMPIMAGE43 PRESENT"),
        ("STATUS51-AUDIT.md` ABSENT", "STATUS51 ABSENT"),
        ("STATUS50-AUDIT.md` PRESENT at start", "STATUS50 PRESENT at start"),
        ("STATUS50-AUDIT.md` PRESENT at end", "STATUS50 PRESENT at end"),
        ("STATUS49-AUDIT.md` PRESENT", "STATUS49 PRESENT"),
        ("ASSETS52-AUDIT.md` PRESENT", "ASSETS52 PRESENT"),
        ("ASSETS51-AUDIT.md` PRESENT", "ASSETS51 PRESENT"),
        ("ASSETS50-AUDIT.md` PRESENT", "ASSETS50 PRESENT"),
        ("ASSETS49-AUDIT.md` PRESENT", "ASSETS49 PRESENT"),
        ("PUSH139-AUDIT.md` ABSENT", "PUSH139 ABSENT"),
        ("PUSH138-AUDIT.md` PRESENT", "PUSH138 PRESENT"),
        ("PUSH137-AUDIT.md` PRESENT", "PUSH137 PRESENT"), ("PUSH136-AUDIT.md` PRESENT", "PUSH136 PRESENT"),
        ("1366644356", "HOLD reclaim token"),
        ("2026-12-12T20:26:37+02:00", "fd10 crossing"), ("2026-12-12T21:56:52+02:00", "drivers2 crossing"), ("2026-12-12T20:26:51+02:00", "pack10 crossing"),
        ("16.875", "hours fd10 assets51"), ("18.379", "hours drivers2 assets51"), ("16.879", "hours pack10 assets51"),
        ("16.826", "hours fd10 tmp43"), ("18.330", "hours drivers2 tmp43"), ("16.829", "hours pack10 tmp43"),
        ("16.81", "hours fd10 status50"), ("18.31", "hours drivers2 status50"),
        ("16.779", "hours fd10 assets52"), ("18.283", "hours drivers2 assets52"), ("16.783", "hours pack10 assets52"),
        ("16.735", "hours fd10 now"), ("18.239", "hours drivers2 now"), ("16.739", "hours pack10 now"),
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
    print(f"HEAD_SHORT_LIVE {h} (volatile, printed not asserted; PUSH139 may land)")
    print(f"TMPIMAGE45_LIVE present={os.path.lexists(ROOT / 'TMPIMAGE45-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"STATUS51_LIVE present={os.path.lexists(ROOT / 'STATUS51-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"PUSH139_LIVE present={os.path.lexists(ROOT / 'PUSH139-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"PUSH138_LIVE present={os.path.lexists(ROOT / 'PUSH138-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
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
    check("ASSETS53-AUDIT.md present", AUDIT.is_file())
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
