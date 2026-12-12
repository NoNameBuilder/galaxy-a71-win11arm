#!/usr/bin/env python3
"""ASSETS102 snapshot tokens: df deltas/gate vs ASSETS101, img census
15 stat 1564672, feeds 2+symlink, mu du unchanged, reclaim dirs present
(depth1 listdir+stat only), HEAD de394836 parent 8f7c5182 (PUSH181 may land, PUSH181 PRESENT end).
Stdlib only. No hashing, no walks/du; out/ listdir+stat only.
--seed: flip df token in tmp audit copy under tmp/phase-assets102/ -> FAIL rc1.
"""
import argparse, os, stat as statmod, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "ASSETS102-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-assets102"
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
DF_TOKEN = "DF_FREE 8214323200"
DF_FLIPPED = "DF_FREE 8214323201"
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
        ("de3948362bd730439c2c831342b6714c22606d04", "de394836 full HEAD token"), ("de394836", "de394836 token"), ("de39483", "de39483 token"),
        ("8f7c5182865b59b64c8642c014e6b6817e86bc23", "8f7c5182 full parent token"), ("8f7c5182", "8f7c5182 token"), ("8f7c518", "8f7c518 token"),
        ("8f8701d67909d456afa73c868cc72b939420fab1", "8f8701d6 full grandparent token"), ("8f8701d6", "8f8701d6 token"), ("8f8701d", "8f8701d token"),
        ("edfd92234d65c254de5f243a84cb297ac6d8d1f9", "edfd9223 full grandparent/PUSH177 token"), ("edfd9223", "edfd9223 token"), ("edfd922", "edfd922 token"),
        ("a98e535f2469e7af21b3d5e37414e3c68392b586", "a98e535f full token"), ("a98e535f", "a98e535f token"), ("a98e535", "a98e535 token"),
        ("af53e403713e7e749e434890088656a83caba748", "af53e403 full token"), ("af53e403", "af53e403 token"), ("af53e40", "af53e40 token"),
        ("ee07a9ba0b0383d7fccb56ba4f691f6b29c7f25a", "ee07a9ba full token"), ("ee07a9ba", "ee07a9ba token"), ("ee07a9b", "ee07a9b token"),
        ("32c1a8d8a76c0588da8f17704df887df88386cb4", "32c1a8d8 full token"), ("32c1a8d8", "32c1a8d8 token"), ("32c1a8d", "32c1a8d token"),
        ("43107844183c2db253e5dc80dbba13461bbedc7f", "43107844 full token"), ("43107844", "43107844 token"), ("4310784", "4310784 token"),
        ("d658c63bb6397e1021b272e12fea61d62c19354b", "d658c63b full token"), ("d658c63b", "d658c63b token"), ("d658c63", "d658c63 token"),
        ("d4e3dd061f59b11c9003feb315d0917d55b0ca76", "d4e3dd06 full token"), ("d4e3dd06", "d4e3dd06 token"), ("d4e3dd0", "d4e3dd0 token"),
        ("PUSH181 may land", "PUSH181 may land note"), ("PUSH180 may land", "PUSH180 may land note"), ("PUSH179 may land", "PUSH179 may land note"),
        ("8226762752", "ASSETS101 start token"), ("8214323200-8226762752=-12439552", "arithmetic ASSETS101 start"), ("-12439552", "delta ASSETS101 start"), ("784842752", "ASSETS101 start margin"),
        ("8224411648", "ASSETS101 end token"), ("8214323200-8224411648=-10088448", "arithmetic ASSETS101 end"), ("-10088448", "delta ASSETS101 end"), ("782491648", "ASSETS101 end margin"),
        ("8238333952", "ASSETS100 start token"), ("8214323200-8238333952=-24010752", "arithmetic ASSETS100 start"), ("-24010752", "delta ASSETS100 start"), ("796413952", "ASSETS100 start margin"),
        ("8232910848", "ASSETS100 end token"), ("8214323200-8232910848=-18587648", "arithmetic ASSETS100 end"), ("-18587648", "delta ASSETS100 end"), ("790990848", "ASSETS100 end margin"),
        ("8245518336", "ASSETS99 start token"), ("8214323200-8245518336=-31195136", "arithmetic ASSETS99 start"),
        ("8241876992", "ASSETS99 end token"), ("8214323200-8241876992=-27553792", "arithmetic ASSETS99 end"),
        ("8247971840", "ASSETS98 start token"), ("8214323200-8247971840=-33648640", "arithmetic ASSETS98 start"),
        ("8245596160", "ASSETS98 end token"), ("8214323200-8245596160=-31272960", "arithmetic ASSETS98 end"),
        ("8225357824", "ASSETS97 start token"), ("8214323200-8225357824=-11034624", "arithmetic ASSETS97 start"),
        ("8256729088", "ASSETS97 end token"), ("8214323200-8256729088=-42405888", "arithmetic ASSETS97 end"),
        ("8269012992", "ASSETS96 start token"), ("8214323200-8269012992=-54689792", "arithmetic ASSETS96 start"),
        ("8262897664", "ASSETS96 end token"), ("8214323200-8262897664=-48574464", "arithmetic ASSETS96 end"),
        ("8267870208", "ASSETS95 start token"), ("8214323200-8267870208=-53547008", "arithmetic ASSETS95 start"),
        ("8267149312", "ASSETS95 end token"), ("8214323200-8267149312=-52826112", "arithmetic ASSETS95 end"),
        ("8272089088", "ASSETS94 start token"), ("8214323200-8272089088=-57765888", "arithmetic ASSETS94 start"),
        ("8271847424", "ASSETS94 end token"), ("8214323200-8271847424=-57524224", "arithmetic ASSETS94 end"),
        ("8273739776", "ASSETS93 start token"), ("8214323200-8273739776=-59416576", "arithmetic ASSETS93 start"),
        ("8273690624", "ASSETS93 end token"), ("8214323200-8273690624=-59367424", "arithmetic ASSETS93 end"),
        ("8288169984", "ASSETS92 start token"), ("8214323200-8288169984=-73846784", "arithmetic ASSETS92 start"),
        ("8288092160", "ASSETS92 end token"), ("8214323200-8288092160=-73768960", "arithmetic ASSETS92 end"),
        ("8293601280", "ASSETS91 start token"), ("8214323200-8293601280=-79278080", "arithmetic ASSETS91 start"),
        ("8260710400", "ASSETS91 end token"), ("8214323200-8260710400=-46387200", "arithmetic ASSETS91 end"),
        ("8227926016", "TMPIMAGE100 probe token"), ("8214323200-8227926016=-13602816", "arithmetic TMPIMAGE100 probe"),
        ("7441920000", "gate token"), ("8214323200-7441920000=772403200", "arithmetic gate"), ("772403200", "gate margin token"), ("PASS", "gate PASS"),
        ("8214110208", "end DF token"), ("-212992", "end delta token"), ("8214110208-8214323200=-212992", "end arithmetic"),
        ("772190208", "end gate margin token"), ("8214110208-7441920000=772190208", "end arithmetic gate"),
        ("8214110208-8226762752=-12652544", "end vs ASSETS101 start arithmetic"),
        ("8214110208-8224411648=-10301440", "end vs ASSETS101 end arithmetic"),
        ("single snapshots not growth evidence", "volatility token"),
        ("356787644", "mu du token"), ("356787644-356787644=0", "mu du arithmetic"),
        ("1564672", "size 1564672 token"), ("5b82dc20", "boot12-fd12 sha token"),
        ("5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15", "boot12-fd12 sha full"),
        ("10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d", "r09rev sha full"),
        ("IMG_COUNT 15", "IMG_COUNT 15"), ("FEEDS_COUNT 2", "FEEDS_COUNT 2"),
        ("mu_basecore-8f10084c -> mu_basecore-89034cbb", "symlink readlink token"),
        ("Mu-a71-boot-r09rev.img` PRESENT", "r09rev PRESENT"), ("Mu-a71-boot12.img` PRESENT", "boot12 PRESENT"),
        ("Mu-a71-boot12-fd12.img` PRESENT", "boot12-fd12 PRESENT"),
        ("TMPIMAGE101-AUDIT.md` PRESENT", "TMPIMAGE101 PRESENT"),
        ("TMPIMAGE100-AUDIT.md` PRESENT", "TMPIMAGE100 PRESENT"),
        ("TMPIMAGE99-AUDIT.md` PRESENT", "TMPIMAGE99 PRESENT"),
        ("TMPIMAGE98-AUDIT.md` PRESENT", "TMPIMAGE98 PRESENT"),
        ("TMPIMAGE97-AUDIT.md` PRESENT", "TMPIMAGE97 PRESENT"),
        ("TMPIMAGE96-AUDIT.md` PRESENT", "TMPIMAGE96 PRESENT"),
        ("TMPIMAGE95-AUDIT.md` PRESENT", "TMPIMAGE95 PRESENT"),
        ("TMPIMAGE94-AUDIT.md` PRESENT", "TMPIMAGE94 PRESENT"),
        ("TMPIMAGE93-AUDIT.md` PRESENT", "TMPIMAGE93 PRESENT"),
        ("TMPIMAGE92-AUDIT.md` PRESENT", "TMPIMAGE92 PRESENT"),
        ("STATUS88-AUDIT.md` ABSENT", "STATUS88 ABSENT"),
        ("STATUS87-AUDIT.md` PRESENT", "STATUS87 PRESENT"),
        ("STATUS86-AUDIT.md` PRESENT", "STATUS86 PRESENT"),
        ("STATUS85-AUDIT.md` PRESENT", "STATUS85 PRESENT"),
        ("STATUS84-AUDIT.md` PRESENT", "STATUS84 PRESENT"),
        ("STATUS83-AUDIT.md` PRESENT", "STATUS83 PRESENT"),
        ("STATUS82-AUDIT.md` PRESENT", "STATUS82 PRESENT"),
        ("STATUS81-AUDIT.md` PRESENT", "STATUS81 PRESENT"),
        ("ASSETS101-AUDIT.md` PRESENT", "ASSETS101 PRESENT"),
        ("ASSETS100-AUDIT.md` PRESENT", "ASSETS100 PRESENT"),
        ("ASSETS99-AUDIT.md` PRESENT", "ASSETS99 PRESENT"),
        ("ASSETS98-AUDIT.md` PRESENT", "ASSETS98 PRESENT"),
        ("ASSETS97-AUDIT.md` PRESENT", "ASSETS97 PRESENT"),
        ("ASSETS96-AUDIT.md` PRESENT", "ASSETS96 PRESENT"),
        ("ASSETS95-AUDIT.md` PRESENT", "ASSETS95 PRESENT"),
        ("ASSETS94-AUDIT.md` PRESENT", "ASSETS94 PRESENT"),
        ("ASSETS93-AUDIT.md` PRESENT", "ASSETS93 PRESENT"),
        ("PUSH181-AUDIT.md` ABSENT", "PUSH181 ABSENT start"), ("PUSH181-AUDIT.md` PRESENT", "PUSH181 PRESENT end"),
        ("PUSH180-AUDIT.md` PRESENT", "PUSH180 PRESENT"),
        ("PUSH179-AUDIT.md` PRESENT", "PUSH179 PRESENT"),
        ("PUSH178-AUDIT.md` PRESENT", "PUSH178 PRESENT"),
        ("PUSH177-AUDIT.md` PRESENT", "PUSH177 PRESENT"),
        ("PUSH176-AUDIT.md` PRESENT", "PUSH176 PRESENT"),
        ("PUSH175-AUDIT.md` PRESENT", "PUSH175 PRESENT"),
        ("PUSH174-AUDIT.md` PRESENT", "PUSH174 PRESENT"),
        ("HEALTH110-AUDIT.md` PRESENT", "HEALTH110 PRESENT"),
        ("HEALTH109-AUDIT.md` PRESENT", "HEALTH109 PRESENT"),
        ("HEALTH108-AUDIT.md` PRESENT", "HEALTH108 PRESENT"),
        ("HEALTH107-AUDIT.md` PRESENT", "HEALTH107 PRESENT"),
        ("HEALTH106-AUDIT.md` PRESENT", "HEALTH106 PRESENT"),
        ("HEALTH105-AUDIT.md` PRESENT", "HEALTH105 PRESENT"),
        ("HEALTH104-AUDIT.md` PRESENT", "HEALTH104 PRESENT"),
        ("HEALTH103-AUDIT.md` PRESENT", "HEALTH103 PRESENT"),
        ("RELEASE81-AUDIT.md` PRESENT", "RELEASE81 PRESENT"),
        ("RELEASE80-AUDIT.md` PRESENT", "RELEASE80 PRESENT"),
        ("RELEASE79-AUDIT.md` PRESENT", "RELEASE79 PRESENT"),
        ("RELEASE78-AUDIT.md` PRESENT", "RELEASE78 PRESENT"),
        ("RELEASE77-AUDIT.md` PRESENT", "RELEASE77 PRESENT"),
        ("RELEASE76-AUDIT.md` PRESENT", "RELEASE76 PRESENT"),
        ("RELEASE75-AUDIT.md` PRESENT", "RELEASE75 PRESENT"),
        ("RELEASE74-AUDIT.md` PRESENT", "RELEASE74 PRESENT"),
        ("1366644356", "HOLD reclaim token"),
        ("2026-12-12T20:26:37+02:00", "fd10 crossing"), ("2026-12-12T21:56:52+02:00", "drivers2 crossing"), ("2026-12-12T20:26:51+02:00", "pack10 crossing"),
        ("15.298", "hours tmpimage93 fd10"), ("16.802", "hours tmpimage93 drivers2"), ("15.302", "hours tmpimage93 pack10"),
        ("15.271", "hours tmpimage94 fd10"), ("16.775", "hours tmpimage94 drivers2"), ("15.275", "hours tmpimage94 pack10"),
        ("15.258", "hours assets96 fd10"), ("16.762", "hours assets96 drivers2"), ("15.262", "hours assets96 pack10"),
        ("15.244", "hours tmpimage95 fd10"), ("16.749", "hours tmpimage95 drivers2"), ("15.248", "hours tmpimage95 pack10"),
        ("15.228", "hours assets97 fd10"), ("16.732", "hours assets97 drivers2"), ("15.232", "hours assets97 pack10"),
        ("15.218", "hours tmpimage96 fd10"), ("16.722", "hours tmpimage96 drivers2"), ("15.222", "hours tmpimage96 pack10"),
        ("15.206", "hours assets98 fd10"), ("16.710", "hours assets98 drivers2"), ("15.210", "hours assets98 pack10"),
        ("15.199", "hours tmpimage97 fd10"), ("16.703", "hours tmpimage97 drivers2"), ("15.203", "hours tmpimage97 pack10"),
        ("15.181", "hours tmpimage98 fd10"), ("16.685", "hours tmpimage98 drivers2"), ("15.185", "hours tmpimage98 pack10"),
        ("15.173", "hours assets99 fd10"), ("16.677", "hours assets99 drivers2"), ("15.177", "hours assets99 pack10"),
        ("15.157", "hours tmpimage99 fd10"), ("16.661", "hours tmpimage99 drivers2"), ("15.161", "hours tmpimage99 pack10"),
        ("15.144", "hours assets100 fd10"), ("16.648", "hours assets100 drivers2"), ("15.148", "hours assets100 pack10"),
        ("15.132", "hours tmpimage100 fd10"), ("16.636", "hours tmpimage100 drivers2"), ("15.136", "hours tmpimage100 pack10"),
        ("15.116", "hours assets101 fd10"), ("16.620", "hours assets101 drivers2"), ("15.120", "hours assets101 pack10"),
        ("15.078", "hours now fd10"), ("16.583", "hours now drivers2"), ("15.082", "hours now pack10"),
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
    print(f"HEAD_SHORT_LIVE {h} (volatile, printed not asserted; PUSH181 may land)")
    for sib in ["TMPIMAGE101-AUDIT.md","TMPIMAGE100-AUDIT.md","TMPIMAGE99-AUDIT.md","TMPIMAGE98-AUDIT.md","TMPIMAGE97-AUDIT.md","TMPIMAGE96-AUDIT.md","TMPIMAGE95-AUDIT.md","TMPIMAGE94-AUDIT.md","TMPIMAGE93-AUDIT.md","TMPIMAGE92-AUDIT.md","STATUS88-AUDIT.md","STATUS87-AUDIT.md","STATUS86-AUDIT.md","STATUS85-AUDIT.md","STATUS84-AUDIT.md","STATUS83-AUDIT.md","STATUS82-AUDIT.md","STATUS81-AUDIT.md","ASSETS101-AUDIT.md","ASSETS100-AUDIT.md","ASSETS99-AUDIT.md","ASSETS98-AUDIT.md","ASSETS97-AUDIT.md","ASSETS96-AUDIT.md","ASSETS95-AUDIT.md","ASSETS94-AUDIT.md","ASSETS93-AUDIT.md","PUSH181-AUDIT.md","PUSH180-AUDIT.md","PUSH179-AUDIT.md","PUSH178-AUDIT.md","PUSH177-AUDIT.md","PUSH176-AUDIT.md","PUSH175-AUDIT.md","PUSH174-AUDIT.md","HEALTH110-AUDIT.md","HEALTH109-AUDIT.md","HEALTH108-AUDIT.md","HEALTH107-AUDIT.md","HEALTH106-AUDIT.md","HEALTH105-AUDIT.md","HEALTH104-AUDIT.md","HEALTH103-AUDIT.md","RELEASE81-AUDIT.md","RELEASE80-AUDIT.md","RELEASE79-AUDIT.md","RELEASE78-AUDIT.md","RELEASE77-AUDIT.md","RELEASE76-AUDIT.md","RELEASE75-AUDIT.md","RELEASE74-AUDIT.md"]:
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
    check("ASSETS102-AUDIT.md present", AUDIT.is_file())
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
