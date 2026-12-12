#!/usr/bin/env python3
"""ASSETS89 snapshot tokens: df deltas/gate vs ASSETS86, img census
15 stat 1564672, feeds 2+symlink, mu du unchanged, reclaim dirs present
(depth1 listdir+stat only), HEAD d6082534 parent 093a3aec (PUSH171 may land).
Stdlib only. No hashing, no walks/du; out/ listdir+stat only.
--seed: flip df token in tmp audit copy under tmp/phase-assets89/ -> FAIL rc1.
"""
import argparse, os, stat as statmod, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "ASSETS89-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-assets89"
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
DF_TOKEN = "DF_FREE 8309833728"
DF_FLIPPED = "DF_FREE 8309833729"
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
        ("d4e3dd061f59b11c9003feb315d0917d55b0ca76", "d4e3dd06 full HEAD token"), ("d4e3dd06", "d4e3dd06 token"), ("d4e3dd0", "d4e3dd0 token"),
        ("d6082534691f6b80a3ef6f6f07087d28ff6b56cb", "d6082534 full parent token"), ("d6082534", "d6082534 token"), ("d608253", "d608253 token"),
        ("093a3aec29c966d0f660da13fcca2df228e27078", "093a3aec full grandparent token"), ("093a3aec", "093a3aec token"), ("093a3ae", "093a3ae token"),
        ("be06d14c86055b5476bb9d2747a003d036633f9b", "be06d14 full token"), ("be06d14c", "be06d14c token"), ("be06d14", "be06d14 token"),
        ("833de04f4028ba68b1c5e0a9177dd7489f63cb5b", "833de04 full token"), ("833de04f", "833de04f token"), ("833de04", "833de04 token"),
        ("e2f0f378e48cb02227fdeff5a667e41b9a825358", "e2f0f378 full token"), ("e2f0f378", "e2f0f378 token"), ("e2f0f37", "e2f0f37 token"),
        ("091054c9523f6d7ae5a0162f50cc8c838f351d98", "091054c full token"), ("091054c9", "091054c9 token"), ("091054c", "091054c token"),
        ("36cbb9636f2256aaafe85f37249f2a323549e95e", "36cbb963 full token"), ("36cbb963", "36cbb963 token"), ("36cbb96", "36cbb96 token"),
        ("9c3d5ffa410b84f2a90885fe2502bff4c666758b", "9c3d5ffa full token"), ("9c3d5ffa", "9c3d5ffa token"), ("9c3d5ff", "9c3d5ff token"),
        ("cc38b5bb577b829aeac3ee33512d49beff0aa393", "cc38b5bb full token"), ("cc38b5bb", "cc38b5bb token"), ("cc38b5b", "cc38b5b token"),
        ("PUSH172 may land", "PUSH172 may land note"), ("PUSH171 may land", "PUSH171 may land note"), ("PUSH170 may land", "PUSH170 may land note"), ("PUSH169 may land", "PUSH169 may land note"), ("PUSH168 may land", "PUSH168 may land note"), ("PUSH167 may land", "PUSH167 may land note"), ("PUSH166 may land", "PUSH166 may land note"),
        ("8318758912", "ASSETS88 start token"), ("8309833728-8318758912=-8925184", "arithmetic ASSETS88 start"), ("-8925184", "delta ASSETS88 start"), ("876838912", "ASSETS88 start margin"),
        ("8316108800", "ASSETS88 end token"), ("8309833728-8316108800=-6275072", "arithmetic ASSETS88 end"), ("-6275072", "delta ASSETS88 end"), ("874188800", "ASSETS88 end margin"),
        ("8316583936", "ASSETS87 start token"), ("8309833728-8316583936=-6750208", "arithmetic ASSETS87 start"), ("-6750208", "delta ASSETS87 start"), ("874663936", "ASSETS87 start margin"),
        ("8316366848", "ASSETS87 end token"), ("8309833728-8316366848=-6533120", "arithmetic ASSETS87 end"), ("874446848", "ASSETS87 end margin"),
        ("8320053248", "STATUS78 live token"), ("8309833728-8320053248=-10219520", "arithmetic STATUS78 live"), ("-10219520", "STATUS78 delta"), ("878133248", "STATUS78 margin"),
        ("8324988928", "ASSETS86 start token"), ("8309833728-8324988928=-15155200", "arithmetic ASSETS86 start"), ("-15155200", "delta ASSETS86 start"), ("883068928", "ASSETS86 start margin"),
        ("8324661248", "ASSETS86 end token"), ("8309833728-8324661248=-14827520", "arithmetic ASSETS86 end"), ("-14827520", "delta ASSETS86 end"), ("882741248", "ASSETS86 end margin"),
        ("8326676480", "TMPIMAGE84 probe token"), ("8309833728-8326676480=-16842752", "arithmetic TMPIMAGE84 probe"), ("-16842752", "TMPIMAGE84 delta"), ("884756480", "TMPIMAGE84 margin"),
        ("8340336640", "ASSETS84 end token"), ("8309833728-8340336640=-30502912", "arithmetic ASSETS84 end"), ("898416640", "ASSETS84 end margin"),
        ("8352276480", "ASSETS83 start token"), ("8309833728-8352276480=-42442752", "arithmetic ASSETS83 start"), ("910356480", "ASSETS83 start margin"),
        ("8352006144", "ASSETS83 end token"), ("8309833728-8352006144=-42172416", "arithmetic ASSETS83 end"), ("910086144", "ASSETS83 end margin"),
        ("8327221248", "TMPIMAGE83 probe token"), ("8309833728-8327221248=-17387520", "arithmetic TMPIMAGE83 probe"), ("-17387520", "TMPIMAGE83 delta"), ("885301248", "TMPIMAGE83 margin"),
        ("8334594048", "TMPIMAGE82 probe token"), ("8309833728-8334594048=-24760320", "arithmetic TMPIMAGE82 probe"), ("892674048", "TMPIMAGE82 margin"),
        ("8339529728", "TMPIMAGE81 probe token"), ("8309833728-8339529728=-29696000", "arithmetic TMPIMAGE81 probe"), ("897609728", "TMPIMAGE81 margin"),
        ("8348786688", "TMPIMAGE80 probe token"), ("8309833728-8348786688=-38952960", "arithmetic TMPIMAGE80 probe"), ("906866688", "TMPIMAGE80 margin"),
        ("8350412800", "TMPIMAGE79 probe token"), ("8309833728-8350412800=-40579072", "arithmetic TMPIMAGE79 probe"), ("908492800", "TMPIMAGE79 margin"),
        ("8331321344", "STATUS77 start token"), ("8309833728-8331321344=-21487616", "arithmetic STATUS77 start"), ("889401344", "STATUS77 margin"),
        ("8331038720", "STATUS77 end token"), ("8309833728-8331038720=-21204992", "arithmetic STATUS77 end"), ("889118720", "STATUS77 end margin"),
        ("8340176896", "STATUS76 start token"), ("8309833728-8340176896=-30343168", "arithmetic STATUS76 start"), ("898256896", "STATUS76 margin"),
        ("8364343296", "STATUS74 live token"), ("8309833728-8364343296=-54509568", "arithmetic STATUS74 live"), ("-54509568", "STATUS74 delta"), ("922423296", "STATUS74 margin"),
        ("8369938432", "STATUS73 live token"), ("8309833728-8369938432=-60104704", "arithmetic STATUS73 live"), ("-60104704", "STATUS73 delta"), ("928018432", "STATUS73 margin"),
        ("7441920000", "gate token"), ("8309833728-7441920000=867913728", "arithmetic gate"), ("867913728", "gate margin token"), ("PASS", "gate PASS"),
        ("8309653504", "end DF token"), ("-180224", "end delta token"), ("8309653504-8309833728=-180224", "end arithmetic"),
        ("867733504", "end gate margin token"), ("8309653504-7441920000=867733504", "end arithmetic gate"),
        ("8309653504-8318758912=-9105408", "end vs ASSETS88 start arithmetic"),
        ("8309653504-8316108800=-6455296", "end vs ASSETS88 end arithmetic"),
        ("8309653504-8324988928=-15335424", "end vs ASSETS86 start arithmetic"),
        ("8309653504-8324661248=-15007744", "end vs ASSETS86 end arithmetic"),
        ("single snapshots not growth evidence", "volatility token"),
        ("356787644", "mu du token"), ("356787644-356787644=0", "mu du arithmetic"),
        ("1564672", "size 1564672 token"), ("5b82dc20", "boot12-fd12 sha token"),
        ("5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15", "boot12-fd12 sha full"),
        ("10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d", "r09rev sha full"),
        ("IMG_COUNT 15", "IMG_COUNT 15"), ("FEEDS_COUNT 2", "FEEDS_COUNT 2"),
        ("mu_basecore-8f10084c -> mu_basecore-89034cbb", "symlink readlink token"),
        ("Mu-a71-boot-r09rev.img` PRESENT", "r09rev PRESENT"), ("Mu-a71-boot12.img` PRESENT", "boot12 PRESENT"),
        ("Mu-a71-boot12-fd12.img` PRESENT", "boot12-fd12 PRESENT"),
        ("TMPIMAGE86-AUDIT.md` ABSENT", "TMPIMAGE86 ABSENT"),
        ("TMPIMAGE85-AUDIT.md` PRESENT", "TMPIMAGE85 PRESENT"),
        ("TMPIMAGE84-AUDIT.md` PRESENT", "TMPIMAGE84 PRESENT"),
        ("TMPIMAGE83-AUDIT.md` PRESENT", "TMPIMAGE83 PRESENT"),
        ("TMPIMAGE82-AUDIT.md` PRESENT", "TMPIMAGE82 PRESENT"),
        ("STATUS79-AUDIT.md` ABSENT", "STATUS79 ABSENT"),
        ("STATUS78-AUDIT.md` PRESENT", "STATUS78 PRESENT"),
        ("STATUS77-AUDIT.md` PRESENT", "STATUS77 PRESENT"),
        ("STATUS76-AUDIT.md` PRESENT", "STATUS76 PRESENT"),
        ("STATUS75-AUDIT.md` PRESENT", "STATUS75 PRESENT"),
        ("ASSETS87-AUDIT.md` PRESENT", "ASSETS87 PRESENT"),
        ("ASSETS88-AUDIT.md` PRESENT", "ASSETS88 PRESENT"),
        ("ASSETS86-AUDIT.md` PRESENT", "ASSETS86 PRESENT"),
        ("PUSH172-AUDIT.md` ABSENT", "PUSH172 ABSENT"),
        ("PUSH171-AUDIT.md` PRESENT", "PUSH171 PRESENT"),
        ("PUSH170-AUDIT.md` PRESENT", "PUSH170 PRESENT"),
        ("PUSH169-AUDIT.md` PRESENT", "PUSH169 PRESENT"),
        ("PUSH168-AUDIT.md` PRESENT", "PUSH168 PRESENT"),
        ("1366644356", "HOLD reclaim token"),
        ("2026-12-12T20:26:37+02:00", "fd10 crossing"), ("2026-12-12T21:56:52+02:00", "drivers2 crossing"), ("2026-12-12T20:26:51+02:00", "pack10 crossing"),
        ("15.609", "hours tmpimage81 fd10"), ("17.113", "hours tmpimage81 drivers2"), ("15.613", "hours tmpimage81 pack10"),
        ("15.614", "hours assets84 fd10"), ("17.118", "hours assets84 drivers2"), ("15.617", "hours assets84 pack10"),
        ("15.580", "hours assets85 fd10"), ("17.085", "hours assets85 drivers2"), ("15.584", "hours assets85 pack10"),
        ("15.57", "hours status77 fd10"), ("17.07", "hours status77 drivers2"),
        ("15.506", "hours assets88 fd10"), ("17.010", "hours assets88 drivers2"), ("15.510", "hours assets88 pack10"),
        ("15.487", "hours now fd10"), ("16.991", "hours now drivers2"), ("15.491", "hours now pack10"),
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
    print(f"HEAD_SHORT_LIVE {h} (volatile, printed not asserted; PUSH172 may land)")
    for sib in ["TMPIMAGE86-AUDIT.md","TMPIMAGE85-AUDIT.md","TMPIMAGE84-AUDIT.md","TMPIMAGE83-AUDIT.md","TMPIMAGE82-AUDIT.md","STATUS79-AUDIT.md","STATUS78-AUDIT.md","STATUS77-AUDIT.md","STATUS76-AUDIT.md","STATUS75-AUDIT.md","ASSETS87-AUDIT.md","ASSETS88-AUDIT.md","ASSETS86-AUDIT.md","PUSH172-AUDIT.md","PUSH171-AUDIT.md","PUSH170-AUDIT.md","PUSH169-AUDIT.md","PUSH168-AUDIT.md"]:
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
    check("ASSETS89-AUDIT.md present", AUDIT.is_file())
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
