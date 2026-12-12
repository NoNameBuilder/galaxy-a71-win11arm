#!/usr/bin/env python3
"""ASSETS103 snapshot tokens: df deltas/gate vs ASSETS102, img census
15 stat 1564672, feeds 2+symlink, mu du unchanged, reclaim dirs present
(depth1 listdir+stat only), HEAD c10d4bc4 parent de394836 (PUSH182 may land).
Stdlib only. No hashing, no walks/du; out/ listdir+stat only.
--seed: flip df token in tmp audit copy under tmp/phase-assets103/ -> FAIL rc1.
"""
import argparse, os, stat as statmod, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "ASSETS103-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-assets103"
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
DF_TOKEN = "DF_FREE 8207802368"
DF_FLIPPED = "DF_FREE 8207802369"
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
        ("c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2", "c10d4bc4 full HEAD"), ("c10d4bc4", "c10d4bc4 token"), ("c10d4bc", "c10d4bc token"),
        ("de3948362bd730439c2c831342b6714c22606d04", "de394836 full parent"), ("de394836", "de394836 token"), ("de39483", "de39483 token"),
        ("8f7c5182865b59b64c8642c014e6b6817e86bc23", "8f7c5182 full grandparent"), ("8f7c5182", "8f7c5182 token"), ("8f7c518", "8f7c518 token"),
        ("8f8701d67909d456afa73c868cc72b939420fab1", "8f8701d6 full"), ("8f8701d6", "8f8701d6 token"),
        ("edfd92234d65c254de5f243a84cb297ac6d8d1f9", "edfd9223 full"), ("edfd9223", "edfd9223 token"),
        ("PUSH182 may land", "PUSH182 may land"), ("PUSH181 may land", "PUSH181 may land"), ("PUSH180 may land", "PUSH180 may land"),
        ("8214323200", "ASSETS102 start"), ("8207802368-8214323200=-6520832", "arith 102 start"), ("-6520832", "delta 102 start"), ("772403200", "102 start margin"),
        ("8214110208", "ASSETS102 end"), ("8207802368-8214110208=-6307840", "arith 102 end"), ("-6307840", "delta 102 end"), ("772190208", "102 end margin"),
        ("8226762752", "101 start"), ("8207802368-8226762752=-18960384", "arith 101 start"),
        ("8224411648", "101 end"), ("8207802368-8224411648=-16609280", "arith 101 end"),
        ("8238333952", "100 start"), ("8207802368-8238333952=-30531584", "arith 100 start"),
        ("8232910848", "100 end"), ("8207802368-8232910848=-25108480", "arith 100 end"),
        ("8245518336", "99 start"), ("8207802368-8245518336=-37715968", "arith 99 start"),
        ("8241876992", "99 end"), ("8207802368-8241876992=-34074624", "arith 99 end"),
        ("8247971840", "98 start"), ("8207802368-8247971840=-40169472", "arith 98 start"),
        ("8245596160", "98 end"), ("8207802368-8245596160=-37793792", "arith 98 end"),
        ("8225357824", "97 start"), ("8207802368-8225357824=-17555456", "arith 97 start"),
        ("8256729088", "97 end"), ("8207802368-8256729088=-48926720", "arith 97 end"),
        ("8269012992", "96 start"), ("8207802368-8269012992=-61210624", "arith 96 start"),
        ("8262897664", "96 end"), ("8207802368-8262897664=-55095296", "arith 96 end"),
        ("8267870208", "95 start"), ("8207802368-8267870208=-60067840", "arith 95 start"),
        ("8267149312", "95 end"), ("8207802368-8267149312=-59346944", "arith 95 end"),
        ("8272089088", "94 start"), ("8207802368-8272089088=-64286720", "arith 94 start"),
        ("8271847424", "94 end"), ("8207802368-8271847424=-64045056", "arith 94 end"),
        ("8273739776", "93 start"), ("8207802368-8273739776=-65937408", "arith 93 start"),
        ("8273690624", "93 end"), ("8207802368-8273690624=-65888256", "arith 93 end"),
        ("8288169984", "92 start"), ("8207802368-8288169984=-80367616", "arith 92 start"),
        ("8288092160", "92 end"), ("8207802368-8288092160=-80289792", "arith 92 end"),
        ("8293601280", "91 start"), ("8207802368-8293601280=-85798912", "arith 91 start"),
        ("8260710400", "91 end"), ("8207802368-8260710400=-52908032", "arith 91 end"),
        ("8227926016", "TMPIMAGE100 probe"), ("8207802368-8227926016=-20123648", "arith tmp100"),
        ("8211337216", "TMPIMAGE102 probe"), ("8207802368-8211337216=-3534848", "arith tmp102 probe"),
        ("7441920000", "gate"), ("8207802368-7441920000=765882368", "arith gate"), ("765882368", "gate margin"), ("PASS", "gate PASS"),
        ("8206319616", "end DF"), ("-1482752", "end delta"), ("8206319616-8207802368=-1482752", "end arith"),
        ("764399616", "end margin"), ("8206319616-7441920000=764399616", "end arith gate"),
        ("8206319616-8214323200=-8003584", "end vs 102 start"), ("8206319616-8214110208=-7790592", "end vs 102 end"),
        ("single snapshots not growth evidence", "volatility"),
        ("356787644", "mu du"), ("356787644-356787644=0", "mu du arith"),
        ("1564672", "size"), ("5b82dc20", "fd12 sha token"),
        ("5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15", "fd12 sha full"),
        ("10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d", "r09rev sha"),
        ("IMG_COUNT 15", "IMG_COUNT"), ("FEEDS_COUNT 2", "FEEDS_COUNT"),
        ("mu_basecore-8f10084c -> mu_basecore-89034cbb", "symlink token"),
        ("Mu-a71-boot-r09rev.img` PRESENT", "r09rev PRESENT"), ("Mu-a71-boot12.img` PRESENT", "boot12 PRESENT"),
        ("Mu-a71-boot12-fd12.img` PRESENT", "fd12 PRESENT"),
        ("TMPIMAGE102-AUDIT.md` PRESENT", "TMPIMAGE102 PRESENT"), ("TMPIMAGE101-AUDIT.md` PRESENT", "TMPIMAGE101 PRESENT"),
        ("STATUS89-AUDIT.md` ABSENT", "STATUS89 ABSENT"), ("STATUS88-AUDIT.md` PRESENT", "STATUS88 PRESENT"),
        ("ASSETS102-AUDIT.md` PRESENT", "ASSETS102 PRESENT"), ("ASSETS101-AUDIT.md` PRESENT", "ASSETS101 PRESENT"),
        ("PUSH182-AUDIT.md` PRESENT", "PUSH182 PRESENT"), ("PUSH181-AUDIT.md` PRESENT", "PUSH181 PRESENT"),
        ("PUSH180-AUDIT.md` PRESENT", "PUSH180 PRESENT"), ("HEALTH111-AUDIT.md` PRESENT", "HEALTH111 PRESENT"),
        ("RELEASE82-AUDIT.md` PRESENT", "RELEASE82 PRESENT"),
        ("1366644356", "HOLD reclaim"),
        ("2026-12-12T20:26:37+02:00", "fd10 crossing"), ("2026-12-12T21:56:52+02:00", "drivers2 crossing"), ("2026-12-12T20:26:51+02:00", "pack10 crossing"),
        ("15.078", "hours 102 fd10"), ("16.583", "hours 102 drivers2"), ("15.082", "hours 102 pack10"),
        ("15.026", "hours now fd10"), ("16.53", "hours now drivers2"), ("15.03", "hours now pack10"),
        ("STALE_CANDIDATE_COUNT 0", "stale-0"), ("depth1_file_sum=16173", "fd10 depth1"), ("depth1_file_sum=0", "depth1 zero"),
    ]
    for tok, name in pairs: check(f"{name} in audit", tok in t, f"missing {tok!r}")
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
    print(f"HEAD_SHORT_LIVE {h} (volatile, printed not asserted; PUSH182 may land)")
    for sib in ["TMPIMAGE102-AUDIT.md","TMPIMAGE101-AUDIT.md","STATUS89-AUDIT.md","STATUS88-AUDIT.md","ASSETS102-AUDIT.md","ASSETS101-AUDIT.md","PUSH182-AUDIT.md","PUSH181-AUDIT.md","HEALTH111-AUDIT.md","RELEASE82-AUDIT.md"]:
        print(f"{sib}_LIVE present={os.path.lexists(ROOT / sib)} (snapshot-or-absent, printed not asserted)")
    feed_names = sorted(os.listdir(FEEDS)) if FEEDS.is_dir() else None
    link = FEEDS / "mu_basecore-8f10084c"; rl = os.readlink(link) if link.is_symlink() else None
    print(f"FEEDS_LIVE names={feed_names} readlink_8f={rl}")
    check("feeds count 2 live", feed_names is not None and len(feed_names) == 2, f"names={feed_names}")
    check("mu dir-not-link live", (FEEDS / "mu_basecore-89034cbb").is_dir() and not (FEEDS / "mu_basecore-89034cbb").is_symlink())
    check("8f symlink readlink live", link.is_symlink() and rl == "mu_basecore-89034cbb", f"rl={rl}")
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
    check("ASSETS103-AUDIT.md present", AUDIT.is_file())
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True); seed_path = SCRATCH / "seed-audit.md"
        seed_path.write_text(audit_text.replace(DF_TOKEN, DF_FLIPPED))
        print(f"SEED audit copy={seed_path} flipped df token {DF_TOKEN}->{DF_FLIPPED} (all occurrences in copy)")
        try: verify(seed_path.read_text(errors="replace"))
        finally:
            seed_path.unlink(missing_ok=True)
    else:
        verify(audit_text)
    print(f"RESULT {'PASS' if not FAILS else 'FAIL'} {CHECKS - len(FAILS)}/{CHECKS}" + (" seed rc1 expected=1" if args.seed else ""))
    return 1 if FAILS else 0
if __name__ == "__main__": sys.exit(main())
