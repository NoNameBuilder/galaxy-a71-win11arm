#!/usr/bin/env python3
"""ASSETS80 snapshot tokens: df deltas/gate vs ASSETS79, img census
15 stat 1564672, feeds 2+symlink, mu du unchanged, reclaim dirs present
(depth1 listdir+stat only), HEAD 091054c9 parent 36cbb963 (PUSH165 may land).
Stdlib only. No hashing, no walks/du; out/ listdir+stat only.
--seed: flip df token in tmp audit copy under tmp/phase-assets80/ -> FAIL rc1.
"""
import argparse, os, stat as statmod, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "ASSETS80-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-assets80"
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
DF_TOKEN = "DF_FREE 8369537024"
DF_FLIPPED = "DF_FREE 8369537025"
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
        ("091054c9523f6d7ae5a0162f50cc8c838f351d98", "091054c full HEAD token"), ("091054c9", "091054c9 token"), ("091054c", "091054c token"),
        ("36cbb9636f2256aaafe85f37249f2a323549e95e", "36cbb963 full parent token"), ("36cbb963", "36cbb963 token"), ("36cbb96", "36cbb96 token"),
        ("9c3d5ffa410b84f2a90885fe2502bff4c666758b", "9c3d5ff full grandparent token"), ("9c3d5ffa", "9c3d5ffa token"), ("9c3d5ff", "9c3d5ff token"),
        ("cc38b5bb577b829aeac3ee33512d49beff0aa393", "cc38b5b full token"), ("cc38b5bb", "cc38b5bb token"), ("cc38b5b", "cc38b5b token"),
        ("d8f87e528cec20dd158bd5cbac672e2c0bd57567", "d8f87e52 full token"), ("d8f87e52", "d8f87e52 token"), ("d8f87e5", "d8f87e5 token"),
        ("cfdbd53255a7923924e467483b7e52ccb9d1950f", "cfdbd532 full token"), ("cfdbd532", "cfdbd532 token"), ("cfdbd53", "cfdbd53 token"),
        ("88539c51d96bc075d0d8d3593b4fab2a32d5b63c", "88539c51 full token"), ("88539c51", "88539c51 token"), ("88539c5", "88539c5 token"),
        ("PUSH165 may land", "PUSH165 may land note"), ("PUSH164 may land", "PUSH164 may land note"), ("PUSH163 may land", "PUSH163 may land note"),
        ("8383721472", "ASSETS79 start token"), ("8369537024-8383721472=-14184448", "arithmetic ASSETS79 start"), ("-14184448", "delta ASSETS79 start"), ("941801472", "ASSETS79 start margin"),
        ("8383574016", "ASSETS79 end token"), ("8369537024-8383574016=-14036992", "arithmetic ASSETS79 end"), ("-14036992", "delta ASSETS79 end"), ("941654016", "ASSETS79 end margin"),
        ("8385081344", "ASSETS78 start token"), ("8369537024-8385081344=-15544320", "arithmetic ASSETS78 start"), ("943161344", "ASSETS78 start margin"),
        ("8383643648", "ASSETS78 end token"), ("8369537024-8383643648=-14106624", "arithmetic ASSETS78 end"), ("941723648", "ASSETS78 end margin"),
        ("8371216384", "TMPIMAGE75 probe token"), ("8369537024-8371216384=-1679360", "arithmetic TMPIMAGE75 probe"), ("-1679360", "TMPIMAGE75 delta"), ("929296384", "TMPIMAGE75 margin"),
        ("8383438848", "TMPIMAGE74 probe token"), ("8369537024-8383438848=-13901824", "arithmetic TMPIMAGE74 probe"), ("941518848", "TMPIMAGE74 margin"),
        ("8388829184", "TMPIMAGE73 probe token"), ("8369537024-8388829184=-19292160", "arithmetic TMPIMAGE73 probe"), ("946909184", "TMPIMAGE73 margin"),
        ("8394588160", "TMPIMAGE72 probe token"), ("8369537024-8394588160=-25051136", "arithmetic TMPIMAGE72 probe"), ("952668160", "TMPIMAGE72 margin"),
        ("8375595008", "STATUS72 live token"), ("8369537024-8375595008=-6057984", "arithmetic STATUS72 live"), ("-6057984", "STATUS72 delta"), ("933675008", "STATUS72 margin"),
        ("8388202496", "STATUS71 live token"), ("8369537024-8388202496=-18665472", "arithmetic STATUS71 live"), ("946282496", "STATUS71 margin"),
        ("8396296192", "STATUS70 live token"), ("8369537024-8396296192=-26759168", "arithmetic STATUS70 live"), ("954376192", "STATUS70 margin"),
        ("7441920000", "gate token"), ("927617024", "gate margin token"), ("8369537024-7441920000=927617024", "arithmetic gate"), ("PASS", "gate PASS"),
        ("8369258496", "end DF token"), ("-278528", "end delta token"), ("8369258496-8369537024=-278528", "end arithmetic"),
        ("927338496", "end gate margin token"), ("8369258496-7441920000=927338496", "end arithmetic gate"),
        ("8369258496-8383721472=-14462976", "end vs ASSETS79 start arithmetic"),
        ("8369258496-8383574016=-14315520", "end vs ASSETS79 end arithmetic"),
        ("8369258496-8371216384=-1957888", "end vs TMPIMAGE75 arithmetic"),
        ("8369258496-8388829184=-19570688", "end vs TMPIMAGE73 arithmetic"),
        ("single snapshots not growth evidence", "volatility token"),
        ("356787644", "mu du token"), ("356787644-356787644=0", "mu du arithmetic"),
        ("1564672", "size 1564672 token"), ("5b82dc20", "boot12-fd12 sha token"),
        ("5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15", "boot12-fd12 sha full"),
        ("10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d", "r09rev sha full"),
        ("IMG_COUNT 15", "IMG_COUNT 15"), ("FEEDS_COUNT 2", "FEEDS_COUNT 2"),
        ("mu_basecore-8f10084c -> mu_basecore-89034cbb", "symlink readlink token"),
        ("Mu-a71-boot-r09rev.img` PRESENT", "r09rev PRESENT"), ("Mu-a71-boot12.img` PRESENT", "boot12 PRESENT"),
        ("Mu-a71-boot12-fd12.img` PRESENT", "boot12-fd12 PRESENT"),
        ("TMPIMAGE75-AUDIT.md` PRESENT", "TMPIMAGE75 PRESENT"),
        ("TMPIMAGE74-AUDIT.md` PRESENT", "TMPIMAGE74 PRESENT"),
        ("TMPIMAGE73-AUDIT.md` PRESENT", "TMPIMAGE73 PRESENT"),
        ("STATUS73-AUDIT.md` ABSENT", "STATUS73 ABSENT"),
        ("STATUS72-AUDIT.md` PRESENT", "STATUS72 PRESENT"),
        ("STATUS71-AUDIT.md` PRESENT", "STATUS71 PRESENT"),
        ("STATUS70-AUDIT.md` PRESENT", "STATUS70 PRESENT"),
        ("ASSETS79-AUDIT.md` PRESENT", "ASSETS79 PRESENT"),
        ("ASSETS78-AUDIT.md` PRESENT", "ASSETS78 PRESENT"),
        ("PUSH165-AUDIT.md` PRESENT", "PUSH165 PRESENT"),
        ("PUSH164-AUDIT.md` PRESENT", "PUSH164 PRESENT"),
        ("PUSH163-AUDIT.md` PRESENT", "PUSH163 PRESENT"),
        ("PUSH162-AUDIT.md` PRESENT", "PUSH162 PRESENT"),
        ("PUSH161-AUDIT.md` PRESENT", "PUSH161 PRESENT"),
        ("PUSH160-AUDIT.md` PRESENT", "PUSH160 PRESENT"),
        ("1366644356", "HOLD reclaim token"),
        ("2026-12-12T20:26:37+02:00", "fd10 crossing"), ("2026-12-12T21:56:52+02:00", "drivers2 crossing"), ("2026-12-12T20:26:51+02:00", "pack10 crossing"),
        ("15.763", "hours tmpimage75 fd10"), ("17.267", "hours tmpimage75 drivers2"), ("15.767", "hours tmpimage75 pack10"),
        ("15.798", "hours tmpimage74 fd10"), ("17.302", "hours tmpimage74 drivers2"), ("15.802", "hours tmpimage74 pack10"),
        ("15.799", "hours assets79 fd10"), ("17.303", "hours assets79 drivers2"), ("15.803", "hours assets79 pack10"),
        ("15.746", "hours now fd10"), ("17.250", "hours now drivers2"), ("15.750", "hours now pack10"),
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
    print(f"HEAD_SHORT_LIVE {h} (volatile, printed not asserted; PUSH165 may land)")
    for sib in ["TMPIMAGE75-AUDIT.md","TMPIMAGE74-AUDIT.md","TMPIMAGE73-AUDIT.md","STATUS73-AUDIT.md","STATUS72-AUDIT.md","STATUS71-AUDIT.md","STATUS70-AUDIT.md","ASSETS79-AUDIT.md","ASSETS78-AUDIT.md","PUSH165-AUDIT.md","PUSH164-AUDIT.md","PUSH163-AUDIT.md","PUSH162-AUDIT.md","PUSH161-AUDIT.md"]:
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
    check("ASSETS80-AUDIT.md present", AUDIT.is_file())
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
